"""Length checks for long prose, independent of the writer and the review report."""
from pathlib import Path
import hashlib
from chapter_cut import suggest_cut, END_RE, PARAGRAPH_RE
from webnovel_io import load_json, story_mode, content_char_count as count


def threshold(project):
    n = project.get('targetChapterChars', 2500)
    if type(n) is not int or n <= 0:
        raise ValueError('Invalid targetChapterChars')
    return n, min(100, n // 5)


def is_ending(ending, reason):
    if ending is None and not reason:
        return False
    if ending not in ('volume', 'book') or not isinstance(reason, str) or not reason.strip():
        raise ValueError('An exceptional ending needs volume/book and an explicit reason')
    return True


def validate_slice(project, source, head, tail, ending=None, reason='', *, historical=False):
    # Never make an immutable old snapshot unrepairable. Validate the revised body separately.
    if not historical:
        from chapter_join import require_clean
        for label, part in [('连续稿', source), ('前片', head), ('尾稿', tail)]:
            require_clean(part, label)
    target, window = threshold(project)
    closing = is_ending(ending, reason)
    if head + tail != source or not head.strip():
        raise ValueError('Invalid draft slices')
    if closing and tail.strip():
        raise ValueError('An ending cannot have a remaining draft')
    report = suggest_cut(source, target, window, ending=ending, reason=reason)
    if report['status'] != 'ready':
        raise ValueError(f"{report['status']}: {count(source)}/{target} effective characters, no cut allowed")
    n = count(head)
    if n > target + window or (n < target - window and not closing):
        raise ValueError(f'Cut outside {target-window}..{target+window}: {n}')
    if not n or n + count(tail) != count(source):
        raise ValueError('Cut changes effective character count')
    if len(head) != report['cutPoint']['offset'] and not closing:
        if not (any(m.end() == len(head.rstrip()) for m in END_RE.finditer(head)) or
                any(m.end() == len(head) for m in PARAGRAPH_RE.finditer(head))):
            raise ValueError('Cut must be at a complete sentence or paragraph')


def check_chapter(root, project, number, path, *, fresh=False):
    if story_mode(project) not in ('serial', 'novella'):
        return
    from draft_checkpoint import checkpoint_dir, sha, body_sha, require_working_tail
    target, window = threshold(project)
    text = path.read_text('utf-8')
    actual = count(text)
    folder = checkpoint_dir(root, number)
    record = load_json(folder/'checkpoint.json') if (folder/'checkpoint.json').is_file() else {}
    closing = is_ending(record.get('ending'), record.get('closingReason',''))
    if not actual or (actual < target-window and not closing):
        raise ValueError(f'Chapter {number}: final length {actual}, minimum {target-window}')
    if not record:
        raise ValueError(f'Chapter {number}: missing draft checkpoint')
    if record.get('afterChapter') != number or record.get('schemaVersion') != 1:
        raise ValueError(f'Chapter {number}: wrong checkpoint')
    raw = []
    for part in ['source','head','tail']:
        data = (folder / (part+'.md')).read_bytes()
        if sha(data) != record.get(part+'Sha256'):
            raise ValueError(f'Chapter {number}: corrupt {part} snapshot')
        raw.append(data)
    if body_sha(raw[1]) != record.get('headBodySha256') or not (folder/'tail-working.md').is_file():
        raise ValueError(f'Chapter {number}: incomplete checkpoint')
    validate_slice(project, *(b.decode('utf-8') for b in raw), record.get('ending'), record.get('closingReason',''), historical=not fresh)
    if fresh:
        from chapter_join import require_clean
        require_clean(text, f'第{number}章定稿')
        working = (folder/'tail-working.md').read_bytes()
        require_clean(working.decode('utf-8-sig'), '待入库工作尾稿')
        if working != raw[2]:
            require_working_tail(root, number)
    if fresh and number > 1:
        prior = checkpoint_dir(root, number - 1)/'tail-working.md'
        if prior.is_file():
            require_working_tail(root, number-1)
            tail = prior.read_text('utf-8-sig').strip()
            if tail and not raw[0].decode('utf-8-sig').replace('\r\n','\n').strip().startswith(tail):
                raise ValueError(f'Chapter {number}: missing working tail from preceding chapter')
    gate = project.get('reviewGate', {})
    if not gate.get('lintRequired',True) or number < gate.get('enforceFromChapter',1):
        return
    lint = load_json(root/'reviews'/f'第{number:04d}章-lint.json')
    from prose_lint import analyze
    if lint.get('metrics') != analyze(text, [])['metrics']:
        raise ValueError(f'Chapter {number}: rerun prose_lint on final text ({actual} effective characters)')
    if fresh:
        review = load_json(root/'reviews'/f'第{number:04d}章-review.json')
        if body_sha(path.read_bytes()) != body_sha(raw[1]):
            rev = review.get('naturalness',{}).get('revision',{})
            if rev.get('action')!='revised' or rev.get('beforeTextSha256') not in {sha(raw[1]),sha(raw[1].decode().replace('\r\n','\n').encode())}:
                raise ValueError(f'Chapter {number}: bind revision to the saved head')
        if gate.get('repetitionRequired',True) and number >= gate.get('repetitionEnforceFromChapter',1):
            from repetition_audit import analyze_paths, project_comparisons
            rep = load_json(root/'reviews'/f'第{number:04d}章-repetition.json')
            if rep != analyze_paths(path, project_comparisons(path,root)):
                raise ValueError(f'Chapter {number}: rerun repetition_audit with --project on the final text')
