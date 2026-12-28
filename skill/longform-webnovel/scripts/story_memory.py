"""Build a reproducible reading list from committed serial prose and its source records."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path

import draft_checkpoint as dc
from webnovel_io import (CHAPTER_TXT_RE, load_json, story_mode, utc_now,
                         write_json_atomic, write_text_atomic)

VERSION = 1
PERMANENT = ['story-contract', 'laws', 'world', 'style-profile', 'characters']
WORLD_PAGES = ('factions', 'geography', 'history', 'society', 'mysteries')
PLANS = ['current-arc', 'rolling-outline', 'current-volume']


def digest(text):
    return hashlib.sha256(text.encode('utf8')).hexdigest()


def fingerprint(obj):
    return digest(json.dumps(obj, ensure_ascii=False, sort_keys=True))


def folder(root):
    p = root / '.webnovel/memory'
    if not p.resolve().is_relative_to(root.resolve()):
        raise ValueError('前情目录必须位于本项目内')
    return p


def timeline_entries(text):
    """Keep both old chapter headings and the project's time/chapter/event/impact table."""
    table = False
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('|'):
            cells = [cell.strip() for cell in line.strip('|').split('|')]
            if len(cells) >= 4 and cells[1] == '章号':
                table = True
            elif table and len(cells) >= 4:
                match = re.fullmatch(r'第?(\d+|一)章?', cells[1])
                if match:
                    yield int(match[1].replace('一', '1')), ' · '.join([cells[0], *cells[2:]])
            continue
        table = False
        match = re.match(r'^(?:#+\s*)?第(\d+|一)章', line)
        if match:
            yield int(match[1].replace('一', '1')), line


def collect(root, world=()):
    """Snapshot only published-in-project sources. No staging, drafts, or repair trees."""
    inputs = {}

    def read(relative, required=False):
        p = root / relative
        if not p.resolve().is_relative_to(root.resolve()):
            raise ValueError(f'项目外的资料路径 {relative}')
        if not required and not p.is_file():
            return ''
        text = p.read_text('utf-8-sig')
        inputs[relative] = digest(text)
        return text

    pr = json.loads(read('project.json', True))
    last = pr['lastCommittedChapter']
    if story_mode(pr) != 'serial' or not last:
        raise ValueError('仅用于有已提交正文的长篇续写')
    settings = json.loads(read('.webnovel/memory/settings.json') or '{}')
    state = {k: json.loads(read(f'state/{k}.json', True)) for k in
             ('story-state', 'threads', 'cast-arcs', 'rewards', 'decisions')}
    for k, data in state.items():
        if data.get('asOfChapter', last) != last:
            raise ValueError(f'{k} 的进度与已提交章节不一致')
    canon = {k: read(f'canon/{k}.md', k in ('story-contract', 'laws')) for k in PERMANENT}
    # Opt-in author notes are versioned but never indexed as published evidence.
    pages = {}
    for name in world:
        if name not in WORLD_PAGES:
            raise ValueError(f'未知世界分册：{name}')
        pages[name] = read(f'canon/world/{name}.md', True)
    plans = {k: read(f'planning/{k}.md') for k in PLANS}
    timeline = {}
    for n, line in timeline_entries(read('canon/timeline.md')):
        if 1 <= n <= last:
            timeline.setdefault(n, []).append(line.strip())
    cast = {}
    for path in sorted((root / 'cast').glob('*/state.json')):
        who = path.parent.name
        cast[who] = json.loads(read(path.relative_to(root).as_posix(), True))
        read(f'cast/{who}/SKILL.md')
    paths = {}
    for path in (root / 'chapters').glob('*.txt'):
        match = CHAPTER_TXT_RE.fullmatch(path.name)
        if match and 1 <= int(match[1]) <= last:
            n = int(match[1])
            if n in paths:
                raise ValueError(f'第{n}章有多个正式版本')
            paths[n] = path.relative_to(root).as_posix()
    books = {}
    for n in range(1, last + 1):
        if n not in paths:
            raise ValueError(f'缺少第{n}章正文')
        body = read(paths[n], True)
        session = read(f'sessions/chapter-{n:04d}.md')
        contract = json.loads(read(f'contracts/chapter-{n:04d}.json') or '{}')
        if n >= last - 4:
            read(f'reviews/第{n:04d}章-review.json')
        books[n] = dict(path=paths[n], text=body, title=Path(paths[n]).stem.split('-', 1)[1],
                        summary='\n'.join(timeline.get(n, [])) or session.strip() or body[:160],
                        source='时间线' if n in timeline else ('交接记录' if session else '开头节选'),
                        session=session, onStage=contract.get('onStage', []))
    prev = f'drafts/continuations/after-{last:04d}/'
    tail = read(prev + 'tail-working.md', True)
    from chapter_join import require_clean
    require_clean(tail, '工作尾稿')
    record = json.loads(read(prev + 'checkpoint.json', True))
    current = dc.body_sha(books[last]['text'].encode())
    check = (record.get('checks') or [{}])[-1]
    tail_sha = dc.sha((root / (prev + 'tail-working.md')).read_bytes())
    if not ((record.get('headBodySha256') == current and record.get('tailSha256') == tail_sha) or
            (check.get('predecessorBodySha256') == current and check.get('workingTailSha256') == tail_sha)):
        raise ValueError('前章或尾稿已改动，请先复核衔接并确认保存点')
    return dict(inputs=inputs, project=pr, settings=settings, state=state, cast=cast,
                books=books, canon=canon, pages=pages, plans=plans, tail=tail, last=last)


def vocabulary(data, focus):
    config = data['settings']
    state = data['state']
    names = {c['id']: c.get('name') for key in ['cast-arcs', 'story-state']
             for c in state[key].get('characters', []) if c.get('name')}
    terms = {}
    default_id = data['project'].get('ensemble', {}).get('protagonistId')
    match = re.search(r'姓名[：:]\s*([^\r\n]+)', data['canon']['characters'])
    if default_id and match:
        names.setdefault(default_id, match[1].strip())
    for who, c in data['cast'].items():
        aliases = config.get('aliases', {}).get(who, [])
        label = c.get('name') or names.get(who) or next(iter(aliases), who)
        terms['人物/' + who] = list(dict.fromkeys([label, *aliases]))
    for category, entries in config.get('topics', {}).items():
        for label, aliases in entries.items():
            terms[f'{category}/{label}'] = [label, *aliases]
    # In projects without a glossary, mine recurring terms from attributed records.
    # These are search hints, never independent claims about people or items.
    from collections import Counter
    labels = Counter()
    stop = ('不知','一声','突然','没有','孩子','朝着','他们','她的','自己','那个','有人','这是','一个','什么','原来','这一','第一次','他的','出来','一下','时候','我们','已经')
    for book in data['books'].values():
        if config.get('topics'):
            break
        parts = re.findall(r'[一-鿿]{2,}', book['title']+' '+book['summary'][:360])
        labels.update({part[i:i+size] for part in parts for size in range(2,6) for i in range(len(part)-size+1)})
    if not config.get('topics'):
        seen = [word for group in terms.values() for word in group]
        for word, freq in sorted(labels.items(), key=lambda kv: (-len(kv[0]), -kv[1], kv[0])):
            if freq < 2 or any(k in word for k in stop) or any(word in v for v in seen):
                continue
            if word.endswith(('村','镇','府','坡','城','桥','街','坊','殿','岛','谷','寺','渡','县','楼','院','山','港','巷')):
                kind = '地点候选'
            elif word.endswith(('剑','刀','牌','环','书','印','灯','玉','镜','钱','符','锁','碗','绳','簪','契','钉','衣','石','枪','铃')):
                kind = '物件候选'
            elif len(word) >= 3:
                kind = '线索候选'
            else:
                continue
            terms[kind+'/'+word] = [word]
            seen.append(word)
            if len(terms) >= 240:
                break
    for word in focus:
        terms['检索/' + word] = [word]
    if any(not isinstance(w, str) or not w.strip() for group in terms.values() for w in group):
        raise ValueError('检索词或别名不能为空')
    return terms


def excerpts(body, keys, vocab, limit=2):
    lines = body.splitlines()
    choices = []
    for i, text in enumerate(lines):
        hits = [key for key in keys if any(w in text for w in vocab[key])]
        if hits:
            choices.append((sum(6 if k.startswith('检索/') else 2 if not k.startswith('人物/') else 1 for k in hits), i, hits))
    found = []
    for score, i, hits in sorted(choices, key=lambda x: (-x[0], x[1])):
        if any(abs(i - x['line'] + 1) <= 4 for x in found):
            continue
        start, end = max(i - 2, 0), i + 3
        found.append(dict(line=i+1, terms=hits, quote='\n'.join(lines[start:end]).strip()))
        if len(found) == limit:
            break
    return found


def make_index(data, vocab):
    """Index mentions separately from plans and from attributed state changes."""
    state = data['state']
    index = {'chapters': {}, 'postings': {k: [] for k in vocab}, 'terms': vocab}
    for n, book in data['books'].items():
        body = book['text']
        hits = {}
        for k, words in vocab.items():
            if any(w in body for w in words):
                index['postings'][k].append(n)
                hits[k] = [w for w in words if w in body]
        # Location of the first and last mention provides a checkable object trail.
        positions = {}
        for k, words in hits.items():
            if k.startswith(('物件','地点','事件','检索','线索')):
                first = min(body.index(word) for word in words)
                final = max(body.rindex(word) for word in words)
                positions[k] = [dict(line=body.count('\n',0,pos)+1,
                    quote=body[body.rfind('\n',0,pos)+1:(body.find('\n',pos) if '\n' in body[pos:] else len(body))].strip())
                    for pos in sorted({first,final})]
        quotes = re.findall('“[^“”\\n]{2,110}”', body)
        index['chapters'][str(n)] = dict(path=book['path'], title=book['title'], sha256=digest(body),
            summary=book['summary'], handoff=book['session'], source=book['source'], mentions=hits, evidence=positions, onStage=book['onStage'],
            dialogue=list(dict.fromkeys(quotes[:2]+quotes[-2:])), changes=[], events=[], rewards=[])
    for key in ('relationships','worldChanges','readerKnowledge'):
        for row in state['story-state'].get(key, []):
            if isinstance(row,str):
                match = re.match(r'第0*(\d+)章', row)
                if match and match[1] in index['chapters']:
                    index['chapters'][match[1]].setdefault(key, []).append(row)
    for key, rows, category in [('cast-arcs', 'characters', 'changes'), ('threads', 'threads', 'events')]:
        for row in state[key].get(rows, []):
            for event in row.get('history', []):
                chapter = index['chapters'].get(str(event.get('chapter')))
                if chapter is not None:
                    chapter[category].append(dict(event, id=row['id']))
    for b in state['rewards'].get('beats', []):
        chapter = index['chapters'].get(str(b.get('chapter')))
        if chapter is not None and b.get('status') == 'delivered':
            chapter['rewards'].append(b)
    # Archive descriptions can name an event even when prose uses indirect speech.
    # Keep them distinct from literal occurrences, so they never serve as quotations.
    index['recordPostings'] = {k: [] for k in vocab}
    for number, row in index['chapters'].items():
        records = [row.get(key, '') for key in ('summary', 'handoff', 'events', 'changes',
                   'relationships', 'worldChanges', 'readerKnowledge','rewards')]
        records_text = json.dumps(records,ensure_ascii=False)
        for key, words in vocab.items():
            if any(word in records_text for word in words):
                index['recordPostings'][key].append(int(number))
    return index


def sourced_memories(card, books):
    """Group recollections by committed chapter, without treating them as evidence."""
    by_chapter = {}
    for item in card.get('memory') or []:
        chapter = item.get('chapter') if isinstance(item, dict) else None
        if type(chapter) is not int or chapter not in books:
            continue
        events = by_chapter.setdefault(chapter, [])
        event = item.get('event')
        if isinstance(event, str) and event.strip() and event not in events:
            events.append(event)
    return by_chapter


def rank(data, index, request):
    vocab, posting = index['terms'], index['postings']
    last, books = data['last'], data['books']
    recent = list(range(max(1, last-request['recent']+1), last+1))
    scene = '\n'.join([data['plans']['current-arc'], data['plans']['rolling-outline'],
                       books[last]['text'][-700:], data['tail'][:700], *request['focus']])
    active = {k for k, words in vocab.items() if any(w in scene for w in words)}
    cast = set(books[last]['onStage']) | set(request['cast'])
    cast.update(k.split('/',1)[1] for k in active if k.startswith('人物/'))
    hero = data['project'].get('ensemble', {}).get('protagonistId')
    if hero:
        cast.add(hero)
    active.update('人物/' + who for who in cast if '人物/'+who in vocab)
    scores, reasons = {}, {}
    def add(n, weight, reason):
        if n in books and n < recent[0]:
            scores[n] = scores.get(n, 0) + weight
            reasons.setdefault(n, []).append(reason)
    for key in sorted(active):
        matches = posting[key]
        weight = 1 + math.log((last+1)/(len(matches)+1))
        for n in matches:
            add(n, 30 if key.startswith('检索/') else weight, vocab[key][0])
        if not key.startswith('人物/'):
            for n in index['recordPostings'][key]:
                if n not in matches:
                    add(n, 9 if key.startswith('检索/') else 0.7, '档案提及'+vocab[key][0])
    for who in sorted(cast):
        card = data['cast'].get(who, {})
        memory = sourced_memories(card, books)
        if memory:
            name = vocab['人物/'+who][0]
            for chapter in memory:
                add(chapter, 1.7, f'{name}的个人记忆')
            add(min(memory), 2, '人物早期经历')
    for t in data['state']['threads'].get('threads', []):
        if t.get('status') in ('resolved','closed','abandoned'):
            continue
        if t.get('lastAdvancedChapter') in recent:
            add(t.get('openedChapter'), 2.5, t.get('question') or t['id'])
    for b in data['state']['rewards'].get('beats', []):
        if b.get('status') == 'delivered' and b.get('chapter') in recent:
            for before in b.get('setupChapters', []):
                add(before, 1.0, f"第{b['chapter']}章兑现的铺垫")
    for n in request['include']:
        if n not in books:
            raise ValueError(f'第{n}章尚未入库')
        add(n, 10000, '指定回查')
    history = []
    for n in sorted(scores, key=lambda j: (-scores[j], -j))[:max(request['limit'],len(request['include']))]:
        book = books[n]
        hits = excerpts(book['text'], sorted(active), vocab)
        if not hits:
            hits = [dict(line=1, terms=[], quote=book['text'][:260])]
        history.append(dict(chapter=n, reasons=list(dict.fromkeys(reasons[n])), passages=hits))
    return recent, history, sorted(cast), sorted(active)


def flatten(value):
    if isinstance(value, list):
        return '、'.join(map(flatten, value))
    if isinstance(value, dict):
        return '，'.join(f'{k} {flatten(v)}' for k, v in value.items())
    return str(value)


def render(data, index, request):
    recent, history, cast, active = rank(data, index, request)
    last, books, state = data['last'], data['books'], data['state']
    now = state['story-state']
    def source(n):
        b = books[n]
        return f"[第{n}章《{b['title']}》](../../{b['path']})"
    def quote(text):
        return '\n'.join('> '+line for line in text.splitlines())
    excerpt = books[last]['text'].rstrip()
    if len(excerpt) > 430:
        boundary = excerpt.rfind('\n', 0, len(excerpt)-430)
        excerpt = excerpt[boundary+1:] if boundary>=0 else excerpt
    entry = [f'# 第{last+1}章写作前情',
             f"《{data['project']['title']}》 · 第{data['project'].get('currentVolume',1)}卷 · 正式正文截至第{last}章",
             '## 前章原文断点', quote(excerpt.strip()),
             '## 工作尾稿（尚未入库）', quote(data['tail']) if data['tail'].strip() else '无，直接承接上面的断点。',
             '## 近期必读原文', '　'.join(map(source,recent)),
             '## 时间、位置和限制', '　'.join(str(now.get(k) or '未记') for k in ('storyTime','location'))]
    hero = now.get('protagonist', {})
    for k,label in [('condition','当前状态'),('resources','资源'),('constraints','限制')]:
        if hero.get(k):
            value = hero[k]
            lines = '\n'.join('- '+flatten(x) for x in value) if isinstance(value, list) else flatten(value)
            entry.append('**'+label+'**\n\n'+lines)
    entry.append('## 物件、地点与事件的原文索引')
    for key in active:
        if key.startswith('人物/'):
            continue
        hits = index['postings'][key]
        display = hits if len(hits)<=8 else hits[:2]+hits[-6:]
        if hits:
            chapter_links = '、'.join(f"[{n}](../../{books[n]['path']})" for n in display)
            entry.append(f'- {key.replace("/"," · ")}　{chapter_links}'+('（仅列最早两章及最近六章）' if len(hits)>8 else ''))
        more = [n for n in index['recordPostings'][key] if n not in hits]
        if more:
            entry.append(f"- {key.split('/',1)[1]}（仅档案提及，需回读）　"+'、'.join(source(n) for n in more[-4:]))
    entry.append('## 近期需要核实的说法与限制')
    flags = ('未证','未明','未知','未定','不确定','未确认','自称','据说','疑似','暂时','只据','声称','尚未')
    caution = []
    for n in reversed(recent):
        record = index['chapters'][str(n)]
        lines = [*record.get('readerKnowledge',[]), *books[n]['session'].splitlines()]
        for line in lines:
            if any(mark in line for mark in flags):
                line = re.sub('^第[0-9]+章，','',line.strip())
                if line not in caution:
                    caution.append(line)
                    entry.append(f'- 第{n}章　{line}')
    if not caution:
        entry.append('未检出带不确定措辞的记录，仍须核对人物见闻。')
    selected = set(recent) | {item['chapter'] for item in history}
    for field, label in [('worldChanges', '已记录的局势变化'), ('readerKnowledge', '读者看到的线索与说法')]:
        rows = [f'- {source(n)}　{row}' for n in sorted(selected)
                for row in index['chapters'][str(n)].get(field, [])]
        if rows:
            entry.extend([f'## {label}（档案转述，不等于人物知情）', *rows])
    entry.append('## 人物知情范围与意图')
    arcs = {x['id']:x for x in state['cast-arcs'].get('characters', [])}
    for who in cast:
        card = data['cast'].get(who)
        if card is None:
            entry.append(f'- {who} 缺少既有人物档案，须核实是否首次出场。')
            continue
        name = index['terms']['人物/'+who][0]
        entry.append(f'### [{name}](../../cast/{who}/state.json)')
        parts = []
        for key,label in [('location','所在'),('condition','状态'),('wantNow','意图'),('knownFacts','本人所知'),
                          ('secrets','本人私密，不能直接交给旁人'),('relationships','关系')]:
            if card.get(key):
                value = card[key]
                if key=='relationships' and isinstance(value, dict):
                    value = {index['terms'].get('人物/'+k,[k])[0]:v for k,v in value.items()}
                parts.append(f'- {label}　{flatten(value)}')
        memory = sourced_memories(card, books)
        for n in sorted(selected.intersection(memory)):
            if memory[n]:
                parts.append(f'- 个人记忆（仅本人理解，非正文引文）　{source(n)}　{flatten(memory[n])}')
        if arcs.get(who,{}).get('privateConstraint'):
            parts.append('- 个人限制　'+flatten(arcs[who]['privateConstraint']))
        if not card.get('knownFacts'):
            parts.append('- 未记录本人所知，需从原文核实。')
        entry.append('\n'.join(parts))
    entry.append('## 仍未解决的事')
    for t in state['threads'].get('threads', []):
        if t.get('status') not in ('resolved','closed','abandoned'):
            latest = (t.get('history') or [{}])[-1]
            entry.append(f"- {t.get('question',t['id'])}　最近记录第{latest.get('chapter','?')}章　{latest.get('event','')}")
    entry.append('## 已兑现或已付出的代价')
    for b in state['rewards'].get('beats', []):
        if b.get('status')=='delivered' and b.get('chapter') in selected:
            entry.append(f"- 第{b['chapter']}章　{b.get('payoff','')}　代价或限制　{b.get('cost','未记')}")
    entry.append('## 已结束的关联线索')
    for t in state['threads'].get('threads', []):
        if t.get('status') in ('resolved','closed') and t.get('lastAdvancedChapter') in selected:
            final = (t.get('history') or [{}])[-1]
            entry.append(f"- 第{t['lastAdvancedChapter']}章　{t.get('question',t['id'])}　{final.get('event','已结束')}")
    entry.append('## 旧章回查')
    entry.append('检索依据为正文用词、人物经历和线索来源。提到某人不代表他在场，人物说法仍需核实。')
    for k in active:
        if k.startswith('检索/') and not index['postings'][k]:
            entry.append(f'- 全书正文未命中指定词“{k[3:]}”，需核实别称或查阅其他原文。')
    if not history:
        entry.append('未找到近期范围之外的关联章节。')
    for item in history:
        n = item['chapter']
        entry.extend(['### '+source(n), '关联依据　'+'、'.join(item['reasons']),
                      books[n]['source']+'　'+books[n]['summary']])
        for passage in item['passages']:
            entry.extend([f"原文定位　第{passage['line']}行附近", quote(passage['quote'])])
    entry.extend(['## 已确认的作者决定'])
    for d in state['decisions'].get('decisions', []):
        if d.get('status')=='confirmed':
            entry.append('- '+str(d.get('decision',d.get('id',''))))
    entry.extend(['## 长期设定与创作约定',
        '[故事约定](../../canon/story-contract.md) · [世界正史](../../canon/world.md) · [世界规则](../../canon/laws.md) · [人物正史](../../canon/characters.md) · [时间线](../../canon/timeline.md) · [叙述风格](../../canon/style-profile.md)'])
    if data['pages']:
        entry.append('本次世界分册（仅供筹备，非正文证据）：' + '、'.join(data['pages']))
    entry.extend(['## 上章交接与后续意向（不作为已发生的事实）', books[last]['session'], data['plans']['rolling-outline']])
    return '\n\n'.join(entry).strip()+'\n', recent, history, cast, active


def prepare(root, *, focus=(), cast=(), include=(), world=(), recent=5, limit=6):
    if recent not in (3,4,5) or not 1 <= limit <= 20:
        raise ValueError('近期原文取3至5章，关联旧章取1至20章')
    world = sorted(set(world))
    data = collect(root, world)
    status = dc.inspect(root)[0]['status']
    if status not in ('ready','awaiting-commit'):
        raise ValueError('无法安全接续，请核对前章保存点')
    request = dict(focus=sorted(set(focus)), cast=sorted(set(cast)), include=sorted(set(include)), recent=recent, limit=limit)
    if world:
        request['world'] = world
    index = make_index(data, vocabulary(data, focus))
    text, near, old, people, active = render(data, index, request)
    dest = folder(root)
    manifest = dict(version=VERSION, chapter=data['last']+1, request=request, recent=near,
                    related=[x['chapter'] for x in old], cast=people, active=active,
                    inputs=data['inputs'], briefHash=digest(text), indexHash=fingerprint(index))
    write_json_atomic(dest/'index.json', index)
    write_text_atomic(dest/'brief.md', text)
    write_json_atomic(dest/'context.json', manifest)
    return dict(chapter=manifest['chapter'], recent=near, related=manifest['related'], cast=people,
                brief=str(dest/'brief.md'), checkpoint=status, context=fingerprint(manifest))


def current(root):
    dest = folder(root)
    if not (dest/'context.json').is_file():
        raise ValueError('未准备前情，请先运行 story_memory.py prepare')
    m = load_json(dest/'context.json')
    idx = load_json(dest/'index.json')
    data = collect(root, m['request'].get('world', ()))
    if (m.get('version') != VERSION or m['chapter'] != data['last']+1 or m['inputs'] != data['inputs']
        or digest((dest/'brief.md').read_text('utf8')) != m['briefHash']
        or fingerprint(idx) != m['indexHash']):
        raise ValueError('前情已失效。重新生成资料、回读并核对后再继续。')
    # A hand-edited reading list cannot suppress earlier evidence or existing cast.
    near, old, people, active = rank(data, idx, m['request'])
    if (m['recent'],m['related'],m['cast'],m['active']) != (near,[x['chapter'] for x in old],people,active):
        raise ValueError('前情清单不匹配，请重新生成')
    return m, data


def reading(root, chapter=None, rules=False, world=None):
    m, data = current(root)
    if world is not None:
        if world not in data['pages']:
            raise ValueError('分册未纳入本次前情，请先用 prepare --world 指定')
        return data['pages'][world]
    if rules:
        return '\n\n'.join(data['canon'].values())
    numbers = m['recent'] if chapter is None else [chapter]
    if any(n not in data['books'] for n in numbers):
        raise ValueError('只能回读已入库章节')
    return '\n\n'.join(f"第{n}章《{data['books'][n]['title']}》\n\n{data['books'][n]['text']}" for n in numbers)


def validate_notes(manifest, data, notes):
    if notes.get('chapter') != manifest['chapter'] or notes.get('context') != fingerprint(manifest):
        raise ValueError('前情或检索范围已变化，请重新回读并核对')
    if len(notes.get('note','').strip()) < 6:
        raise ValueError('请记录具体的接续条件、知情边界或待核实问题')
    quote = notes.get('lastQuote','').strip()
    if len(quote)<min(4,len(data['books'][data['last']]['text'].strip())) or quote not in data['books'][data['last']]['text'][-700:]:
        raise ValueError('接续引文须逐字取自前章末段，至少4个字符')
    if manifest['related']:
        n, old = notes.get('oldChapter'), notes.get('oldQuote','').strip()
        if n not in manifest['related'] or len(old)<4 or old not in data['books'][n]['text']:
            raise ValueError('须从关联旧章中选一处实际回查的原文，至少4个字符')


def confirm(root, note, last_quote, old_chapter=None, old_quote=''):
    m, data = current(root)
    record = dict(context=fingerprint(m), chapter=m['chapter'], checkedAt=utc_now(), note=note,
                  lastQuote=last_quote, oldChapter=old_chapter, oldQuote=old_quote,
                  recent=m['recent'], related=m['related'])
    validate_notes(m, data, record)
    write_json_atomic(folder(root)/f"checked-{m['chapter']:04d}.json", record)
    return dict(status='checked', chapter=m['chapter'])


def require_context(root, number, on_stage=()):
    pr = load_json(root/'project.json')
    if story_mode(pr) != 'serial' or number <= max(1, pr['lastCommittedChapter']):
        return
    m, data = current(root)
    if m['chapter'] != number:
        raise ValueError('前情不属于当前章节')
    missing = (set(on_stage) & set(data['cast'])) - set(m['cast'])
    if missing:
        raise ValueError('前情缺少已登场人物，请用 --cast 补入 ' + ', '.join(sorted(missing)))
    receipt = folder(root)/f'checked-{number:04d}.json'
    if not receipt.is_file():
        raise ValueError('尚未记录前情回查，请运行 story_memory.py confirm')
    validate_notes(m, data, load_json(receipt))


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest='action', required=True)
    commands = {k:sub.add_parser(k) for k in ['prepare','read','confirm','check']}
    for op in commands.values():
        op.add_argument('--project',type=Path,default=Path.cwd())
    prep = commands['prepare']
    prep.add_argument('--world', action='append', choices=WORLD_PAGES, default=[], help='纳入本次回查的已有世界分册，可重复')
    for field in ('focus','cast','include'):
        prep.add_argument('--'+field, action='append', type=int if field=='include' else str, default=[])
    prep.add_argument('--recent',type=int,default=5)
    prep.add_argument('--limit',type=int,default=6)
    group=commands['read'].add_mutually_exclusive_group()
    group.add_argument('--chapter',type=int)
    group.add_argument('--rules',action='store_true')
    group.add_argument('--world', choices=WORLD_PAGES, help='单独查阅已选世界分册，仅供筹备')
    for key in ['note','last-quote','old-chapter','old-quote']:
        commands['confirm'].add_argument('--'+key,required=key in ('note','last-quote'),
             type=int if key=='old-chapter' else str,default=None if key=='old-chapter' else '')
    args=vars(cli.parse_args(argv));root=args.pop('project').resolve();action=args.pop('action')
    try:
        if action=='read':
            print(reading(root,**args));return 0
        if action=='check':
            n=load_json(root/'project.json')['lastCommittedChapter']+1
            require_context(root,n);result=dict(status='checked',chapter=n)
        else:
            result=(prepare if action=='prepare' else confirm)(root,**args)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError) as exc:
        cli.error(str(exc))


if __name__=='__main__':
    raise SystemExit(main())
