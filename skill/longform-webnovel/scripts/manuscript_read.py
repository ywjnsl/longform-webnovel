#!/usr/bin/env python3
"""Read a UTF-8 manuscript by source line or locate exact single-line quotes after reading."""

from __future__ import annotations

import argparse
import json
import sys
from itertools import islice
from pathlib import Path
from typing import Iterable


def window(lines: Iterable[str], start: int, through: int) -> str:
    """Return a 1-based inclusive window without requesting the next line."""
    if not 1 <= start <= through:
        raise ValueError("Expected 1 <= start <= through")
    selected = islice(lines, start - 1, through)
    result = [f"{n}\t{line}".rstrip("\r\n") for n, line in enumerate(selected, start)]
    if not result:
        raise ValueError("No lines in the requested window")
    return "\n".join(result)


def locate(lines: Iterable[str], quotes: list[str]) -> dict[str, list[tuple[int, int]]]:
    """Keep every match, including overlaps. Columns count Unicode characters from 1."""
    if not quotes or any(not q.strip() or '\n' in q or '\r' in q for q in quotes):
        raise ValueError("Expected non-blank single-line quotes")
    hits = {q: [] for q in quotes}
    for number, line in enumerate(lines, 1):
        for quote, positions in hits.items():
            pos = line.find(quote)
            while pos >= 0:
                positions.append((number, pos + 1))
                pos = line.find(quote, pos + 1)
    return hits


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--through", type=int, help="Last source line to show (inclusive)")
    mode.add_argument("--locate", nargs="+", help="Search entire file; report [line, column] for each quote")
    parser.add_argument("--start", type=int, help="First line to show (default: 1)")
    args = parser.parse_args()
    if args.locate and args.start is not None:
        parser.error("--start requires --through")
    try:
        with args.manuscript.open(encoding="utf-8-sig") as lines:
            if args.locate:
                hits = locate(lines, args.locate)
                print(json.dumps(hits, ensure_ascii=False))
                return 0 if all(hits.values()) else 1
            print(window(lines, 1 if args.start is None else args.start, args.through))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
