#!/usr/bin/env python3
"""Shared safe file operations for longform-webnovel scripts."""

from __future__ import annotations

import json
import os
import re
import shutil
import tempfile
import uuid
import math
from datetime import datetime, timezone
from pathlib import Path


CURRENT_PROJECT_SCHEMA = 8
CURRENT_REWARD_SCHEMA = 2
CURRENT_CAST_SCHEMA = 1
VALID_STORY_MODES = {"serial", "fanqie-short-story", "novella"}
FINITE_STORY_MODES = {"fanqie-short-story", "novella"}
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
ASCII_WORD_RE = re.compile(r"[A-Za-z0-9]+")
CHAPTER_TITLE_LINE_RE = re.compile(r"^第\d{4,}章(?:\s+.*)?$")
SECTION_MARK_LINE_RE = re.compile(r"^\d+、$")
CHAPTER_TXT_RE = re.compile(r"^第(\d{4,})章-.+\.txt$")
CHAPTER_MD_RE = re.compile(r"^第(\d{4,})章-.+\.md$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def strip_markdown(text: str) -> str:
    lines = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        stripped = line.strip()
        if in_fence or stripped.startswith("#") or CHAPTER_TITLE_LINE_RE.match(stripped) or SECTION_MARK_LINE_RE.match(stripped):
            continue
        lines.append(re.sub(r"!?(?:\[([^]]*)\])\([^)]*\)", r"\1", line))
    return "\n".join(lines)


def content_char_count(text: str) -> int:
    body = strip_markdown(text)
    return len(CJK_RE.findall(body)) + len(ASCII_WORD_RE.findall(body))


def load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def copy_file_atomic(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", dir=destination.parent)
    os.close(fd)
    temp_path = Path(temporary)
    try:
        shutil.copy2(source, temp_path)
        os.replace(temp_path, destination)
    finally:
        temp_path.unlink(missing_ok=True)


def write_json_atomic(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent, text=True)
    temp_path = Path(temporary)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def write_text_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent, text=True)
    temp_path = Path(temporary)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def backup_files(root: Path, relative_paths: list[Path], label: str) -> Path:
    backup_root = root / ".webnovel" / "backups"
    backup_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = backup_root / f"{label}-{stamp}-{uuid.uuid4().hex[:8]}"
    files_root = backup / "files"
    files_root.mkdir(parents=True)

    records = []
    for relative in sorted(set(relative_paths), key=lambda item: item.as_posix()):
        source = root / relative
        existed = source.is_file()
        records.append({"path": relative.as_posix(), "existed": existed})
        if existed:
            destination = files_root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)

    write_json_atomic(
        backup / "manifest.json",
        {"schemaVersion": 1, "createdAt": utc_now(), "label": label, "files": records},
    )
    return backup


def restore_backup(root: Path, backup: Path) -> None:
    backup = backup.resolve()
    allowed = (root / ".webnovel" / "backups").resolve()
    try:
        backup.relative_to(allowed)
    except ValueError as exc:
        raise ValueError("Backup must be inside the project's .webnovel/backups directory") from exc

    manifest = load_json(backup / "manifest.json")
    records = manifest.get("files")
    if not isinstance(records, list):
        raise ValueError("Invalid backup manifest")

    for record in records:
        relative = Path(record["path"])
        destination = root / relative
        if record.get("existed"):
            copy_file_atomic(backup / "files" / relative, destination)
        else:
            destination.unlink(missing_ok=True)


def chapter_role(chapter: int) -> str:
    roles = {
        1: "起势，建立当轮目标",
        2: "加压，制造明确缺口",
        3: "第一次小兑现",
        4: "扩大代价，为大兑现蓄力",
        5: "第一次阶段大兑现",
        6: "承接胜利余波，交付新筹码或关系收益",
        7: "打开由旧后果导致的新局面",
        8: "二次加压",
        9: "第二次小兑现",
        10: "第二次阶段大兑现",
        11: "承担胜利后果",
        12: "第三次小兑现",
        13: "多线汇合",
        14: "高潮蓄力，锁定不可回避的选择",
        15: "超级循环高潮，同时吸收小爽点职责",
    }
    return roles[(chapter - 1) % 15 + 1]


def story_mode(project: dict) -> str:
    """Treat pre-mode projects as serial projects for backward compatibility."""
    return project.get("storyMode", "serial")


def finite_story_settings(project: dict) -> dict:
    """Read finite-work settings without migrating legacy short-story projects."""
    if story_mode(project) not in FINITE_STORY_MODES:
        return {}
    key = "shortStory" if story_mode(project) == "fanqie-short-story" else "finiteStory"
    value = project.get(key)
    return value if isinstance(value, dict) else {}


def novella_stages() -> list[dict]:
    """Story stages are causal responsibilities, never chapter assignments."""
    return [
        {"id": "entry", "role": "困境与进入：欲望、关系和现实压力迫使主角行动"},
        {"id": "commitment", "role": "不可逆投入：主动选择带来第一笔代价，必要副线进入主线"},
        {"id": "reversal", "role": "局势改写：新事实或选择改变目标、关系或胜负条件"},
        {"id": "confrontation", "role": "决定性对抗：此前选择和副线汇入最终代价"},
        {"id": "ending", "role": "结局与归宿：兑现主承诺，交代副线、人物归宿与可见后果"},
    ]


def short_story_payoffs(target_chars: int) -> list[tuple[str, float, str, str]]:
    """Ordered manuscript milestones, independent of chapter storage."""
    payoffs = [
        ("preview", 0.25, "试读回报", "small"),
        ("midpoint", 0.50, "中点反转", "small"),
    ]
    if target_chars >= 15000:
        payoffs.append(("second-payoff", 0.65, "中段再兑现", "small"))
    payoffs.append(("climax", 0.80, "连爆", "major"))
    return payoffs


def short_story_anchors(total_sections: int, target_total_chars: int | None = None) -> dict[int, dict]:
    """Map short-story word-ratio turns onto a finite section count.

    Section numbers are storage slots for projects that still commit by chapter.
    Writing follows the ratios in length-modes.md. A target of at least 15000
    adds one more payoff between the midpoint and the final burst.
    """
    markers = [
        (0.10, "开局：冲突已经发生，会失去的东西能指出来", None),
        (0.25, "试读回报：一次小兑现，改变对方下一步，动作不同于终局连爆", "small"),
        (0.50, "中点反转：局面换一层含义，情绪压到一处最低", "small"),
    ]
    if isinstance(target_total_chars, int) and not isinstance(target_total_chars, bool) and target_total_chars >= 15000:
        markers.append((0.65, "中段再兑现：另一类回报，终局底牌仍在", "small"))
    markers.extend(
        (
            (0.80, "连爆：绝境、亲手做完、对方失败、结果当场看得见", "major"),
            (1.00, "结局收束：人、关系和失去的东西写清楚，停在人身上", "major"),
        )
    )
    anchors: dict[int, dict] = {}
    for ratio, role, reward in markers:
        section = max(1, min(total_sections, math.ceil(total_sections * ratio)))
        anchor = anchors.setdefault(section, {"roles": [], "reward": None})
        anchor["roles"].append(role)
        if reward == "major" or (reward == "small" and anchor["reward"] is None):
            anchor["reward"] = reward
    return anchors


def required_reward(chapter: int, cadence: dict) -> str | None:
    small = cadence["smallEvery"]
    major = cadence["majorEvery"]
    if chapter % major == 0:
        return "major"
    if chapter % small == 0:
        return "small"
    return None


def blank_beat(chapter: int, level: str, role: str | None = None) -> dict:
    return {
        "chapter": chapter,
        "level": level,
        "status": "planned",
        "role": role or chapter_role(chapter),
        "rewardType": "unassigned",
        "payoff": "待规划",
        "setupChapters": [],
        "evidence": [],
        "cost": "",
        "stateDeltas": [],
        "sourceThreadIds": [],
        "conflictType": "",
        "solutionType": "",
    }
