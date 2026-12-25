#!/usr/bin/env python3
"""Read-only file checks for a complete Fanqie short story; not an editorial verdict."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

from webnovel_io import SECTION_MARK_LINE_RE, SHORT_STORY_MIN_CHARS, content_char_count


MARKERS = re.compile(r'^\s*(?:```|#{1,6}\s|(?:作者备注|写作提示|审稿意见|待补|TODO)[:：]|【(?:待补|待写|此处插入))')
# Only flag an isolated Western stop after Han text; leave URLs, numbers and ellipses alone.
ASCII_STOP = re.compile(r'[\u3400-\u9fff]\.(?=[”’）】]*$)')
CLOSING = {'”': '“', '’': '‘'}


def check(raw: bytes, minimum: int = SHORT_STORY_MIN_CHARS, maximum: int | None = None,
          skip_title: bool = False, reviewed: str | None = None, *,
          delivery: bool = False) -> dict:
    if minimum < SHORT_STORY_MIN_CHARS or (maximum is not None and maximum < minimum):
        raise ValueError(f'最低有效字数不得低于 {SHORT_STORY_MIN_CHARS}，且上限不小于下限')
    digest = hashlib.sha256(raw).hexdigest()
    errors, warnings = [], []
    if delivery and reviewed is None:
        errors.append('独立整篇交稿缺少读前摘要；先记录摘要并顺读同版全文')
    if reviewed is not None and reviewed.lower() != digest:
        errors.append('文件与顺读版本不一致，需重新核对全文')
    lines = raw.decode('utf-8-sig').splitlines()
    offset = int(skip_title)
    if skip_title and (not lines or not lines[0].strip()):
        errors.append('首行无独立书名，请核实 --skip-title')
    body = lines[offset:]
    count = content_char_count('\n'.join(body))
    if count < minimum or (maximum is not None and count > maximum):
        errors.append(f'正文有效字数 {count} 不在约定范围')
    seen, stack = {}, []
    sections = 0
    has_text = False
    for number, line in enumerate(body, start=offset + 1):
        text = line.strip()
        if not text:
            continue
        if SECTION_MARK_LINE_RE.fullmatch(text):
            sections += 1
            if text != f'{sections}、':
                errors.append(f'第{number}行：应为 {sections}、')
            if not has_text:
                errors.append(f'第{number}行：节号前缺开篇或正文')
            has_text = False
            continue
        has_text = True
        if ASCII_STOP.search(text):
            warnings.append(f'第{number}行：中文句末疑似英文句点，请核实')
        if MARKERS.search(text):
            warnings.append(f'第{number}行：疑似备注、格式残留或占位符')
        if text in seen and len(text) >= 24:
            warnings.append(f'第{seen[text]}、{number}行：相同长段，核实是否有意')
        seen[text] = number
        if '……' in text or '——' in text or any(c in text for c in '「」『』'):
            errors.append(f'第{number}行：存在禁用标点')
        if len(stack) == 1 and stack[0][0] == '“' and text.startswith('“'):
            warnings.append(f'第{number}行：核实跨段引语或上段漏闭合')
            stack.clear()
        for c in text:
            if c in '“‘':
                if c == '“' and stack:
                    warnings.append(f'第{number}行：核实跨段引语或嵌套引号')
                elif c == '‘' and not stack:
                    warnings.append(f'第{number}行：核实外层单引号')
                stack.append((c, number))
            elif c in CLOSING:
                if not stack or stack[-1][0] != CLOSING[c]:
                    errors.append(f'第{number}行：{c} 缺少匹配的起引号')
                else:
                    stack.pop()
    for symbol, number in stack:
        errors.append(f'第{number}行：{symbol} 未闭合')
    if sections and not has_text:
        errors.append('最后节号后缺正文')
    if not sections:
        warnings.append('未发现独占一行的数字节号，请核对分节约定')
    return {'ok': not errors, 'scope': 'format-and-version' if reviewed is not None else 'format-only',
            'sha256': digest, 'versionChecked': reviewed is not None,
            'contentChars': count, 'sectionMarkers': sections, 'errors': errors, 'warnings': warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--min', type=int, default=SHORT_STORY_MIN_CHARS, help='最低有效字数（默认 %(default)s）')
    parser.add_argument('--max', type=int)
    parser.add_argument('--skip-title', action='store_true', help='Exclude a standalone title on line 1')
    parser.add_argument('--delivery', action='store_true', help='Require a pre-read digest for standalone delivery')
    parser.add_argument('--reviewed-sha256', help='Raw file digest recorded before reading')
    args = parser.parse_args()
    try:
        result = check(args.file.read_bytes(), args.min, args.max, args.skip_title, args.reviewed_sha256,
                       delivery=args.delivery)
    except (OSError, ValueError) as exc:
        result = {'ok': False, 'errors': [str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
