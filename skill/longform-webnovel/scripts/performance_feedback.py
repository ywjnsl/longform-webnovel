#!/usr/bin/env python3
"""Diagnose one publication, or summarize an account window or cumulative work list read-only."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import date, datetime, time
from pathlib import Path
from statistics import median

from webnovel_io import (
    CURRENT_PROJECT_SCHEMA,
    backup_files,
    load_json,
    restore_backup,
    utc_now,
    write_json_atomic,
    write_text_atomic,
)


STATUSES = {"unknown", "initial", "initial-complete", "normal", "limited"}
TIME_FIELDS = ("readers15s", "readers30s", "readers60s")
MILESTONES = {"readers15s": "15 秒", "readers30s": "30 秒", "readers60s": "60 秒", "bottomReaders": "触底"}
COUNT_FIELDS = ("impressions", "reads", "completedReads", "unlocks", "likes", "comments", "bookshelves", *MILESTONES)
STORY_LABELS = {"genre": "题材", "coreEmotion": "核心情绪", "centralConflict": "主要冲突",
                "titleType": "标题类型", "openingType": "开头类型"}


def validate(data: dict) -> list[str]:
    errors = []
    if data.get("schemaVersion") != 1:
        errors.append("schemaVersion must be 1")
    if not isinstance(data.get("platform"), str) or not data["platform"].strip():
        errors.append("platform must be a non-empty string")
    dates = {}
    for field in ("windowStart", "windowEnd"):
        try:
            dates[field] = date.fromisoformat(data.get(field))
        except (TypeError, ValueError):
            errors.append(f"{field} must be YYYY-MM-DD")
    if len(dates) == 2 and dates["windowStart"] > dates["windowEnd"]:
        errors.append("windowStart cannot be after windowEnd")
    if not isinstance(data.get("recommendationStatus"), str) or data["recommendationStatus"] not in STATUSES:
        errors.append("recommendationStatus must be unknown, initial, initial-complete, normal, or limited")
    for field in STORY_LABELS:
        value = data.get(field)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            errors.append(f"{field} must be a non-empty string or null")
    # Use the platform's local clock, not the machine's timezone. A date alone has day precision.
    cutoff = data.get("cutoffTime")
    try:
        end = time.max if cutoff in (None, "24:00") else datetime.strptime(cutoff, "%H:%M").time()
    except (TypeError, ValueError):
        errors.append("cutoffTime must be HH:MM or 24:00")
        end = None
    if data.get("publishedAt") is not None:
        try:
            published = datetime.fromisoformat(data["publishedAt"])
            if published.tzinfo is not None:
                raise ValueError
        except (TypeError, ValueError):
            errors.append("publishedAt must be a local ISO date or date-time")
        else:
            if end is not None and "windowEnd" in dates and published > datetime.combine(dates["windowEnd"], end):
                errors.append("publishedAt is after the data cutoff; do not record this work as zero")
    for field in COUNT_FIELDS:
        value = data.get(field)
        if field in {"impressions", "reads"} and value is None:
            errors.append(f"{field} is required")
        elif value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 0):
            errors.append(f"{field} must be a non-negative integer or null")
    impressions = data.get("impressions")
    reads = data.get("reads")
    if isinstance(impressions, int) and isinstance(reads, int) and reads > impressions:
        errors.append("reads cannot exceed impressions")
    # Time counts are cumulative among the same readers. Reaching the bottom is independent.
    previous = "reads"
    for field in TIME_FIELDS:
        if isinstance(data.get(field), int):
            if isinstance(data.get(previous), int) and data[field] > data[previous]:
                errors.append(f"{field} cannot exceed {previous}")
            previous = field
    for field in ("completedReads", "bottomReaders"):
        if isinstance(data.get(field), int) and isinstance(reads, int) and data[field] > reads:
            errors.append(f"{field} cannot exceed reads")
    return errors


def percentage(part: int | None, whole: int | None) -> float | None:
    if part is None or whole in (None, 0):
        return None
    return round(part / whole, 4)


def milestones(data: dict) -> dict:
    return {key: {"count": data[key], "shareOfReads": percentage(data[key], data["reads"])}
            for key in MILESTONES if key in data}


def account_works(path: Path, as_of: date, min_impressions: int) -> dict:
    """Summarize a single cumulative export, not an account's rolling time window."""
    required = {"发布日期", "标题", "累计展示", "累计阅读"}
    seen = set()
    exposures = []
    reads = outside = unavailable = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        headers = rows.fieldnames or []
        if not required.issubset(headers) or len(set(headers)) != len(headers):
            raise ValueError("CSV 需要不重复的列名：发布日期、标题、累计展示、累计阅读")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"第 {rows.line_num} 行列数不符")
            title = row["标题"].strip()
            published = date.fromisoformat(row["发布日期"].strip())
            key = (published, title)
            if not title or key in seen:
                raise ValueError(f"第 {rows.line_num} 行标题为空或与同日作品重复，请先核对版本")
            seen.add(key)
            if published > as_of:
                outside += 1
                continue
            x, y = row["累计展示"].strip(), row["累计阅读"].strip()
            status = row.get("数据状态", "")
            if not x or not y or "暂不置信" in status or "暂不可信" in status:
                unavailable += 1
                continue
            if not x.isdecimal() or not y.isdecimal() or int(y) > int(x):
                raise ValueError(f"第 {rows.line_num} 行累计展示或阅读有误")
            exposures.append(int(x))
            reads += int(y)
    total = sum(exposures) if exposures else None
    return {"scope": "works-cumulative", "asOf": as_of.isoformat(), "totalWorks": len(seen),
            "measurableWorks": len(exposures), "afterCutoff": outside, "unavailable": unavailable,
            "impressions": total, "reads": reads if exposures else None, "readRate": percentage(reads, total),
            "medianImpressions": median(exposures) if exposures else None, "minImpressions": min_impressions,
            "belowMinImpressions": sum(x < min_impressions for x in exposures)}


def diagnose(data: dict, min_impressions: int, min_reads: int, click_rate: float, completion_rate: float) -> dict:
    impressions = data["impressions"]
    reads = data["reads"]
    completed = data.get("completedReads")
    read_rate = percentage(reads, impressions)
    finish_rate = percentage(completed, reads)
    if impressions < min_impressions:
        stage = "insufficient-exposure"
        action = "核对签约和初期推荐状态、分类标签及数据更新时间；样本不足，不据此改正文或判断包装成败。"
    elif data.get("recommendationStatus") in {"initial", "limited"}:
        stage = "check-recommendation"
        action = "先核实后台推荐状态、统计窗口和数据是否可信，暂不按点击或停留判断作品。"
    elif read_rate is not None and read_rate < click_rate:
        stage = "entry-conversion"
        action = "优先检查书名、封面、简介和推荐标题是否承诺同一件事；一次只改一个入口变量。"
    elif reads < min_reads:
        stage = "insufficient-reading-sample"
        action = "入口已有阅读但样本仍不足，继续积累可比窗口，不用互动为零判断结局质量。"
    elif finish_rate is not None and finish_rate < completion_rate:
        stage = "reading-retention"
        action = "对读标题、开头、第一次回报与试读节点；时间档位不能定位具体退出段落。"
    elif completed is not None and all(data.get(field) == 0 for field in ("likes", "comments", "bookshelves")):
        stage = "payoff-expression"
        action = "检查结局回报和情绪表达是否清楚，保留自然可表态的位置，不添加求互动文案。"
    else:
        stage = "no-demonstrated-bottleneck"
        action = "当前字段没有显示明确瓶颈；继续收集相同推荐状态下的可比窗口。"
    result = {"stage": stage, "readRate": read_rate, "completionRate": finish_rate, "recommendedAction": action}
    if points := milestones(data):
        result["milestones"] = points
    return result


def render(data: dict, result: dict, thresholds: dict) -> str:
    def show_rate(value: float | None) -> str:
        return "未提供" if value is None else f"{value * 100:.2f}%"

    details = [f"- {label}：{data[key]}" for key, label in
               {"publishedAt": "发布时间", "cutoffTime": "截止时刻", **STORY_LABELS}.items() if data.get(key) is not None]
    if result.get("milestones"):
        for key, point in result["milestones"].items():
            count, share = point["count"], point["shareOfReads"]
            value = "未提供" if count is None else f"{count} 人"
            if share is not None:
                value += f"（占阅读 {show_rate(share)}）"
            details.append(f"- {MILESTONES[key]}：{value}")
        details.append("\n时间档位不对应固定段落；触底不等于完读或解锁。")
    extra = "\n".join(details)
    return f"""# 发布后数据诊断

- 平台：{data['platform']}
- 统计窗口：{data['windowStart']} 至 {data['windowEnd']}
- 推荐状态：`{data['recommendationStatus']}`
- 展现：{data['impressions']}
- 阅读：{data['reads']}
- 阅读率：{show_rate(result['readRate'])}
- 完读率：{show_rate(result['completionRate'])}
- 当前诊断：`{result['stage']}`
{extra}

## 下一步

{result['recommendedAction']}

## 口径

诊断线为展现 {thresholds['minImpressions']}、阅读 {thresholds['minReads']}、阅读率 {thresholds['clickRate'] * 100:.2f}%、完读率 {thresholds['completionRate'] * 100:.2f}%。这些是本地编辑诊断参数，不是番茄官方流量标准；平台不保证持续给量，单日小样本不能证明永久限流。
"""


def save_story(story: Path, data: dict, result: dict, thresholds: dict, dry_run: bool) -> dict:
    """Keep independent, portable observations alongside an unregistered manuscript."""
    story = story.expanduser().resolve()
    if story.suffix.lower() != '.txt' or not story.is_file():
        raise SystemExit('--story requires an existing UTF-8 .txt manuscript')
    text = story.read_text(encoding='utf-8-sig')
    if not text.strip():
        raise SystemExit('Empty manuscript')
    digest = hashlib.sha256(text.encode('utf-8')).hexdigest()
    record = {'schemaVersion': 1, 'story': story.name, 'textSha256': digest,
              'data': data, 'thresholds': thresholds, 'diagnosis': result}
    # Keep revised figures for the same window without duplicating identical imports.
    fingerprint = hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()[:16]
    window = f"{data['windowStart']}-to-{data['windowEnd']}"
    relative = Path('performance') / (story.stem + '-复盘') / f'{window}-{fingerprint}.json'
    target = story.parent / relative
    if target.is_file():
        if load_json(target) != record:
            raise SystemExit('Conflicting observation at ' + str(target))
    elif not dry_run:
        write_json_atomic(target, record)
    return {'ok': True, 'dryRun': dry_run, **result, 'snapshot': relative.as_posix(), 'textSha256': digest}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--project", type=Path)
    source.add_argument("--story", type=Path, help="Standalone UTF-8 story .txt, no project required")
    source.add_argument("--account", action="store_true", help="Read-only: one account window JSON or cumulative works CSV")
    parser.add_argument("--as-of", type=date.fromisoformat, help="Inclusive data cutoff YYYY-MM-DD for account CSV only")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--min-impressions", type=int, default=100)
    parser.add_argument("--min-reads", type=int, default=30)
    parser.add_argument("--click-rate", type=float, default=0.05)
    parser.add_argument("--completion-rate", type=float, default=0.50)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.min_impressions <= 0 or args.min_reads <= 0 or not 0 <= args.click_rate <= 1 or not 0 <= args.completion_rate <= 1:
        raise SystemExit("Thresholds must be positive counts and rates between 0 and 1")

    path = args.input.expanduser().resolve()
    works_csv = args.account and path.suffix.lower() == ".csv"
    if works_csv != (args.as_of is not None):
        parser.error("--as-of YYYY-MM-DD is required for and only accepted with --account --input <works.csv>")
    try:
        if works_csv:
            summary = account_works(path, args.as_of, args.min_impressions)
            print(json.dumps({"ok": True, **summary}, ensure_ascii=False, indent=2))
            return 0
        data = load_json(path)
        errors = validate(data)
    except (OSError, ValueError, csv.Error) as exc:
        errors = [str(exc)]
    if errors:
        print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False, indent=2))
        return 1

    if args.account:
        # An account's pooled readership is not a diagnostic sample for any one work.
        fields = ("platform", "windowStart", "windowEnd", "cutoffTime", "recommendationStatus", *COUNT_FIELDS)
        summary = {key: data[key] for key in fields if key in data}
        print(json.dumps({"ok": True, "scope": "account-window", **summary, "milestones": milestones(data),
                          "readRate": percentage(data["reads"], data["impressions"]),
                          "completionRate": percentage(data.get("completedReads"), data["reads"])},
                         ensure_ascii=False, indent=2))
        return 0

    thresholds = {
        "minImpressions": args.min_impressions,
        "minReads": args.min_reads,
        "clickRate": args.click_rate,
        "completionRate": args.completion_rate,
    }
    result = diagnose(data, args.min_impressions, args.min_reads, args.click_rate, args.completion_rate)
    if args.story:
        print(json.dumps(save_story(args.story, data, result, thresholds, args.dry_run), ensure_ascii=False, indent=2))
        return 0

    root = args.project.expanduser().resolve()
    project_path = root / "project.json"
    project = load_json(project_path)
    if project.get("schemaVersion") != CURRENT_PROJECT_SCHEMA:
        raise SystemExit("Project schema is not current; run migrate_project.py first")
    relative = Path("performance/snapshots") / f"{data['windowStart']}-to-{data['windowEnd']}.json"
    diagnosis_path = Path("performance/latest-diagnosis.md")
    now = utc_now()
    proposed = dict(project)
    previous_feedback = project.get("performanceFeedback")
    if not isinstance(previous_feedback, dict):
        previous_feedback = {}
    proposed["performanceFeedback"] = {
        "status": "active",
        "latestWindowEnd": data["windowEnd"],
        "latestStage": result["stage"],
        "snapshotCount": previous_feedback.get("snapshotCount", 0) + (0 if (root / relative).exists() else 1),
        "updatedAt": now,
    }
    proposed["updatedAt"] = now
    output = {"ok": True, "dryRun": args.dry_run, **result, "snapshot": relative.as_posix()}
    if not args.dry_run:
        backup = backup_files(root, [Path("project.json"), relative, diagnosis_path], "performance-feedback")
        try:
            write_json_atomic(project_path, proposed)
            write_json_atomic(root / relative, data)
            write_text_atomic(root / diagnosis_path, render(data, result, thresholds))
        except Exception:
            restore_backup(root, backup)
            raise
        output["backup"] = str(backup)
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
