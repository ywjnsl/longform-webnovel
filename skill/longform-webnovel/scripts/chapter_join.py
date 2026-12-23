"""Detect broken prose and require a version-bound reading of chapter joins."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

from chapter_cut import content_end_positions, masked_prose
from webnovel_io import content_char_count, load_json, write_json_atomic

PUNCT = re.compile(r'[。！？!?、，,；;：:.“”‘’]+')
SINGLE = re.compile(r'([\u3400-\u9fff])[。！？!?、，,；;：:]*')
PARTICLES = set('嗯哦唔呃啊呀哎哼吧呢吗了着嘛噢哈')


def findings(text: str, *, edges=True) -> list[dict]:
    """Blank lines do not break a run. Quoted dialogue is not bare debris."""
    issues = []
    run = []
    prose, _ = masked_prose(text.lstrip('\ufeff'))
    lines = [(n, raw.strip()) for n, raw in enumerate(prose.splitlines(), 1) if raw.strip()]
    if edges and lines:
        for line, token in dict([lines[0], lines[-1]]).items():
            if SINGLE.fullmatch(token) and (len(token) == 1 or token[0] in PARTICLES or token == '好。'):
                issues.append(dict(code='single-edge', line=line, evidence=token,
                                   severity='block' if len(token) == 1 else 'review'))
    for line, raw in [*lines, (0, 'END')]:
        token = raw
        if re.fullmatch(r'[嗯哦唔呃啊呀哎哼吧呢吗了着嘛噢哈](?:[。！？!?，,、 ]+[嗯哦唔呃啊呀哎哼吧呢吗了着嘛噢哈]){2,}[。！？!?]*', token):
            issues.append(dict(code='particle-stack', line=line, severity='block', evidence=token[:60]))
        if SINGLE.fullmatch(token):
            run.append((line, token))
            continue
        if len(run) >= 3:
            # Repeated onomatopoeia and counted beats need a reader, not blanket deletion.
            suspicious = any(t[0] in PARTICLES or len(t) == 1 for _, t in run)
            issues.append(dict(code='single-line-run', line=run[0][0], end=run[-1][0],
                               severity='block' if suspicious else 'review',
                               evidence=' / '.join(t for _, t in run[:10])))
        run.clear()
        if PUNCT.fullmatch(token) and token != '...':
            issues.append(dict(code='orphan-punctuation', line=line, severity='block', evidence=token))
    return issues


def require_clean(text, label, *, edges=True):
    for item in findings(text, edges=edges):
        if item['severity'] == 'block':
            raise ValueError(f"{label} L{item['line']} {item['code']}: {item['evidence']}；请回读修正文段，不得补碎字凑数")


def chapter(root, number, staging=None):
    for base in (staging, root):
        if base is None:
            continue
        matches = list((base / 'chapters').glob(f'第{number:04d}章-*.txt'))
        if len(matches) == 1:
            return matches[0].read_text('utf-8-sig')
        if matches:
            break
    raise ValueError(f'第{number}章缺失或不唯一')


def window(text, *, last):
    ends = content_end_positions(text)
    if len(ends) <= 300:
        return text.strip()
    if last:
        # Do not create an orphan full stop at the left edge of a clipped sentence.
        return text[ends[-301]:].lstrip('。！？!?、，,；;：:.”’ \r\n\t').rstrip()
    return text[:ends[299]] + re.match(r'[。！？!?、，,；;：:.”’]*', text[ends[299]:])[0]


def pair(root, number, staging=None):
    if number < 2:
        raise ValueError('接缝从第2章开始')
    before = chapter(root, number-1, staging)
    after = chapter(root, number, staging)
    return dict(chapter=number, previous=window(before, last=True), opening=window(after, last=False),
                hashes=[hashlib.sha256(t.encode()).hexdigest() for t in (before, after)])


def receipt_path(base, number):
    return base / 'reviews' / f'第{number:04d}章-join.json'


def check_reading(view, receipt):
    if any(receipt.get(key) != view[key] for key in ('chapter', 'hashes')):
        raise ValueError('接缝版本已变，请重读前后章')
    for key in ('previous', 'opening'):
        quote = receipt.get(key)
        if not isinstance(quote, str) or not quote.strip() or quote not in view[key] or content_char_count(quote) < min(4, content_char_count(view[key])):
            raise ValueError(f'{key} 需逐字引用相应窗口的原文')
    note = receipt.get('note')
    if not isinstance(note, str) or content_char_count(note) < 12 or note.strip() in (receipt['previous'], receipt['opening']):
        raise ValueError('说明动作、物件或时空状态如何承接；不能仅写通过')
    require_clean(view['previous'] + '\n' + view['opening'], f"第{view['chapter']}章接缝", edges=False)


def confirm(root, staging, number, previous, opening, note):
    if staging.resolve() == root.resolve():
        raise ValueError('复核记录须写到 staging')
    view = pair(root, number, staging)
    receipt = dict(chapter=number, hashes=view['hashes'], previous=previous, opening=opening, note=note)
    check_reading(view, receipt)
    write_json_atomic(receipt_path(staging, number), receipt)
    return receipt


def check_staged(root, chapters, last):
    for n in chapters:
        require_clean(chapter(root, n), f'第{n}章定稿')
    for n in sorted({j for i in chapters for j in (i, i+1) if 2 <= j <= last}):
        path = receipt_path(root, n)
        if not path.is_file():
            raise ValueError(f'第{n}章缺少接缝回读，请运行 chapter_join.py show / confirm')
        check_reading(pair(root, n), load_json(path))


def audit(root):
    last = load_json(root / 'project.json')['lastCommittedChapter']
    results = []
    previous = ''
    for n in range(1, last + 1):
        text = chapter(root, n)
        item = dict(chapter=n, chars=content_char_count(text), findings=findings(text))
        if n > 1:
            opening = window(text, last=False)
            item.update(previous=previous, opening=opening, joinFindings=findings(previous+'\n'+opening, edges=False))
        folder = root / 'drafts' / 'continuations' / f'after-{n:04d}'
        for name in ('head', 'tail', 'tail-working'):
            path = folder / (name+'.md')
            if path.is_file():
                item[name] = findings(path.read_text('utf-8-sig'))
        results.append(item)
        previous = window(text, last=True)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    for action in ('audit', 'show', 'confirm'):
        p = sub.add_parser(action)
        p.add_argument('--project', type=Path, default=Path('.'))
        if action != 'audit':
            p.add_argument('--staging', type=Path, required=True)
            p.add_argument('--chapter', type=int, required=True)
        if action == 'confirm':
            for name in ('previous', 'opening', 'note'):
                p.add_argument('--'+name, required=True)
    a = parser.parse_args()
    try:
        if a.action == 'audit':
            result = audit(a.project)
        elif a.action == 'show':
            result = pair(a.project, a.chapter, a.staging)
        else:
            result = confirm(a.project, a.staging, a.chapter, a.previous, a.opening, a.note)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
