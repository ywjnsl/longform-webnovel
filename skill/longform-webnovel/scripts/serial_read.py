#!/usr/bin/env python3
"""Show only a bounded excerpt of committed serial prose, without review metadata."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from webnovel_io import (
    ASCII_WORD_RE, CHAPTER_MD_RE, CHAPTER_TXT_RE, CJK_RE,
    load_json, story_mode, strip_markdown,
)

TOKEN = re.compile(f"{CJK_RE.pattern}|{ASCII_WORD_RE.pattern}")


def excerpt(root: Path, start: int, through: int, limit: int | None = None) -> str:
    project = load_json(root / "project.json")
    last = project.get("lastCommittedChapter")
    if story_mode(project) != "serial" or type(last) is not int:
        raise ValueError("Expected a committed serial project")
    if not 1 <= start <= through <= last or (limit is not None and limit < 1):
        raise ValueError("Choose a positive window within committed chapters")
    files = {}
    for path in (root / "chapters").iterdir():
        match = CHAPTER_TXT_RE.fullmatch(path.name) or CHAPTER_MD_RE.fullmatch(path.name)
        if match and start <= (number := int(match[1])) <= through:
            if number in files:
                raise ValueError(f"Duplicate chapter {number}")
            files[number] = path
    blocks = []
    for number in range(start, through + 1):
        path = files.get(number)
        if path is None:
            raise ValueError(f"Missing chapter {number}")
        body = strip_markdown(path.read_text(encoding="utf-8-sig")).strip()
        if not TOKEN.search(body):
            raise ValueError(f"Empty chapter {number}")
        if limit is not None:
            for match in TOKEN.finditer(body):
                limit -= 1
                if not limit:
                    blocks.append(body[:match.end()])
                    return "\n\n".join(blocks)
        blocks.append(body)
    return "\n\n".join(blocks)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--through", type=int, required=True)
    parser.add_argument("--limit", type=int, help="Maximum effective units from start")
    args = parser.parse_args()
    try:
        print(excerpt(args.project, args.start, args.through, args.limit))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
