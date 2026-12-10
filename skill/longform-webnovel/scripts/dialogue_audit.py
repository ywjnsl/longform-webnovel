#!/usr/bin/env python3
"""Line-level dialogue risk signals for the dialogue rewrite pipeline.

Reports editing-risk signals, not AI-authorship detection or pass/fail quotas.
Use the numbers to locate evidence, not as targets to optimize.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from webnovel_io import content_char_count, strip_markdown, write_json_atomic


DIALOGUE_RE = re.compile(r"[“\"]([^”\"]+)[”\"]")
SPEECH_TAG_RE = re.compile(r"[\u3400-\u9fff]{1,4}(?:说道|问道|笑道|冷声道|沉声道|回答道|开口道|低吼道|喊道|骂道)")
SENTENCE_SPLIT_RE = re.compile(r"[。！？!?]+")
OFFICIAL_TERMS = ("归档", "假别", "待核", "工号", "区域", "提交", "流程", "系统", "备案", "台账", "审批")


def line_metrics(text: str) -> dict:
    body = strip_markdown(text)
    lines = [match.strip() for match in DIALOGUE_RE.findall(body) if match.strip()]
    lengths = [content_char_count(line) for line in lines]
    total_chars = content_char_count(body)

    long_lines = [line for line, n in zip(lines, lengths) if n > 30]
    multi_period = [line for line in lines if len(SENTENCE_SPLIT_RE.findall(line)) >= 3 and content_char_count(line) > 30]
    questions = [line for line in lines if "？" in line or "?" in line]
    official = [line for line in lines if any(term in line for term in OFFICIAL_TERMS)]
    tags = SPEECH_TAG_RE.findall(body)

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    longest_paragraph = max((content_char_count(p) for p in paragraphs), default=0)

    return {
        "contentChars": total_chars,
        "dialogueLines": len(lines),
        "dialogueChars": sum(lengths),
        "dialogueRatio": round(sum(lengths) / total_chars, 3) if total_chars else 0.0,
        "longLinesOver30": len(long_lines),
        "longLineSamples": long_lines[:3],
        "linesWith3PlusPeriods": len(multi_period),
        "multiPeriodSamples": multi_period[:3],
        "questionLines": len(questions),
        "questionLineSamples": questions[:3],
        "officialTermLines": len(official),
        "officialTermSamples": official[:3],
        "speechTagCount": len(tags),
        "speechTagSamples": list(dict.fromkeys(tags))[:5],
        "longestParagraphChars": longest_paragraph,
    }


def analyze(text: str, baseline_text: str | None = None) -> dict:
    metrics = line_metrics(text)
    result = {
        "status": "review",
        "claim": "editorial-risk-signals-not-authorship-detection",
        "metrics": metrics,
        "findings": [],
    }
    if baseline_text is not None:
        base = line_metrics(baseline_text)
        keys = (
            "longLinesOver30",
            "linesWith3PlusPeriods",
            "questionLines",
            "officialTermLines",
            "speechTagCount",
            "longestParagraphChars",
            "dialogueRatio",
        )
        result["baseline"] = {key: base[key] for key in keys}
        result["delta"] = {
            key: (
                round(metrics[key] - base[key], 3)
                if key == "dialogueRatio"
                else metrics[key] - base[key]
            )
            for key in keys
        }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", type=Path)
    parser.add_argument("--baseline", type=Path, help="Earlier draft for before/after comparison")
    parser.add_argument("--output", type=Path, help="Write JSON atomically instead of stdout only")
    args = parser.parse_args()

    chapter_path = args.chapter.expanduser().resolve()
    text = chapter_path.read_text(encoding="utf-8")
    baseline_text = args.baseline.expanduser().resolve().read_text(encoding="utf-8") if args.baseline else None

    result = {
        "schemaVersion": 1,
        "reviewedTextSha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "baselineFile": args.baseline.name if args.baseline else None,
        **analyze(text, baseline_text),
    }
    if args.output:
        write_json_atomic(args.output.expanduser().resolve(), result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
