#!/usr/bin/env python3
"""Create an original, durable project skeleton for a webnovel or short story."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from webnovel_io import (
    CURRENT_CAST_SCHEMA, CURRENT_PROJECT_SCHEMA, CURRENT_REWARD_SCHEMA,
    LEGACY_SECTION_TARGET, SHORT_STORY_MIN_CHARS, novella_stages,
)
from webnovel_style import PRESETS, render_profile, render_unselected_profile


TEXT_FILES = {
    "canon/story-contract.md": """# 故事合同

## 一句话承诺

待填写。

## 核心阅读体验

- 主要回报：待填写
- 情绪基调：待填写
- 目标读者：待填写

## 主角发动机

- 当下欲望：待填写
- 长期欲望：待填写
- 核心缺陷：待填写
- 不能轻易跨越的边界：待填写

## 核心矛盾与独特机制

待填写。

## 内容边界

待填写。
""",
    "canon/characters.md": """# 人物正史

只记录相对稳定的人设与已经发生的变化。重要事实标注来源章号。

## 主角

待填写。

## 核心角色

待填写。
""",
    "canon/world.md": """# 世界正史

记录会约束剧情的规则、制度和已展示后果，不写无用百科。

待填写。
""",
    "canon/laws.md": """# 法则

法则裁判只认本文。写手和角色不得另造例外。新增规则必须随正文实例化后再写入。

## 力量

待填写。

## 信息

- 谁能知道机密：待填写
- 侦查/感知边界：待填写
- 角色不得因读者知道而知道

## 冲突裁定

意图互斥时：先看谁在场、谁的信息更真、谁愿意付的代价更高；再看法则谁先被违反。被否决的意图记为试图失败，不得改写成成功。
""",
    "canon/timeline.md": """# 正史时间线

| 故事时间 | 章号 | 事件 | 影响 |
|---|---:|---|---|
""",
    "planning/series-map.md": """# 长线地图

## 当前可收束路径

待填写：核心矛盾如何在有限卷数内结束。

## 可选远期阶段

只保留 2–4 个由既有后果触发的方向，不写死。
""",
    "planning/current-volume.md": """# 当前卷

## 本卷承诺

待确认。

## 本卷贯穿线

用一句话记本卷贯穿线和卷末应兑现的承诺。保留余波的空间。

待确认。

## 支流与伏笔

支流可以交织，也可以只写相处和生活。暂离时留下接续点。真正的伏笔记下埋设处、读者能看见的事实和预计回收范围。

待确认。

## 卷初与卷末的状态差

先写卷末谁的状态不可逆地变了，再倒推必须先发生的选择。升级、调查、经营是做法，不是主线。

待确认。

## 主要对抗与代价

待确认。

## 小篇章

这里写贯穿线上的转折，不预占章号。支流写在「支流与伏笔」里，开的时候再生。

待规划。

## 卷末重大决策

待确认。
""",
    "planning/rolling-outline.md": """# 滚动章纲

只细化近期事件，记住各线停在哪里、正在发生什么、何时算完结。用贯穿或支流定位，不预排章号和场景拍。按 `references/writing/chapter-outline.md` 连续写，接近 `targetChapterChars` 时实测切片，标题按实际内容后定。卷末核对主承诺，不自动写下一卷。

兑现间隔仅供回读。支流不占段序，除非它兑现了贯穿线的承诺。记下真实改变的机会、限制或关系，没有代价不补。

待规划。
""",
    "planning/current-arc.md": """# 当前弧

- id: 待填写
- 目标: 待填写
- 状态: open
- 估计章窗: 待填写
- 成功长什么样: 待填写
- 失败长什么样: 待填写
- 本章之前已发生:
- 还差什么: 待填写
- 由什么后果开启: 待填写
""",
}

SERIAL_WORLD = """# 世界正史

记录有助于接续的背景、制度、地方风俗与势力，注明来源。传闻与事实分开，未知可以留白。区分客观限制、制度执行和角色理解。行动裁定看 laws.md，局势变化看时间线和当前状态。

资料多时才在此按主题指向 canon/world/ 下的分册，不抄幕后答案。

待填写。
"""


SHORT_STORY_PLANNING_FILES = {
    "planning/series-map.md": """# 短故事收束地图

## 主承诺

待填写。最想讲哪个瞬间？谁来讲，会在意什么旁人不提的小事？沿用作者确认的声音，记下读者在等的事即可。

## 冲突

当事人各自在意什么？只记已定的结果和不能改的事，其他随人物选择发展。

## 开放结尾边界

默认完整收束。作者选择开放结尾时记下允许保留的未知。人物还在惦记或没有想通，也可以是一个完整的结局。
""",
    "planning/current-volume.md": """# 短故事全文结构

写前只记眼下的处境和已约定的方向。以下留给编辑顺读后回看，不预填剧情。

## 开局

先读前 200 字，再读到约 400 字。什么事让人想听下去？主角如何回应？

## 试读与中段

读者为什么愿意往下读？也许逐渐看懂一个人，也许更想知道真相。有独立进展再记，不为节点加戏。

## 主回报与收口

读者一直等的事怎样落定？保留讲述者的口气和人物真实的余味，无需替他想通。
""",
    "planning/rolling-outline.md": """# 尚未写完的事件

记下前文停在哪儿，人物各自还有什么放不下、没办完。按事件接着写，正文存成几份可在写完后决定。

待规划。
""",
}

NOVELLA_PLANNING_FILES = {
    "planning/series-map.md": """# 短中篇全书终点

## 主承诺与主要矛盾

待确认。

## 最终选择、代价与人物归宿

先锁定结局，再倒推必须发生的选择。开放结尾也要完成主行动。

待确认。

## 必要副线与回收

每条副线写明如何改变主线选择、信息或代价，以及在哪里闭合；不为续作留坑。

待规划。
""",
    "planning/current-volume.md": "# 短中篇全书阶段\n\n阶段不绑定章号，可跨章；不要求每章反转或结案。\n\n"
    + "\n".join(f"## {stage['role']}\n\n待确认。\n" for stage in novella_stages()),
    "planning/rolling-outline.md": """# 短中篇滚动事件纲

保留全书结局和剩余阶段，只细化接下来这件事：从哪里接起、发生什么、怎样才算结束、服务哪个阶段或副线。倒查哪件中段事件让终局选择、代价或关系发生变化；没作用的副线优先合并或缩写。阶段不平均分配字数，不预排每章事件。

正文顺着因果连续写并实测字数；`targetChapterChars`（默认2500）是文本切分阈值，不是单章创作目标。接近阈值就在完整句子或段落间切开，不等事件或动作结束；标题按切出的内容后定，下一章从断处直接承接。事情未完不为章末收尾；普通事件结束须接着写，只有卷末或全书结尾才可注明理由保留短章。阶段完成后，在任务范围内继续其后果，不自动把阶段边界当成任务结束。全书终点落地才完结。

待规划。
""",
}

PUBLISHING_TEMPLATE = """# 书名与封面包装

## 状态

- 包装状态：`unconfirmed`
- 定名状态：待确认
- 唯一性检查：待确认
- 封面提示词状态：待确认

## 书名排版与字体说明

待确认：书名位置、断行、字体家族与字重、字号层级、字色、描边/阴影，以及作者名和平台角标的避让规则。

可先使用暂定书名创作。发布前按 `references/publishing/publishing-package.md` 确认书名、公开检索记录、封面提示词和书名排版说明；未完成时保留 `unconfirmed`，不阻断正文入库。
"""

MARKET_BRIEF_TEMPLATE = """# 市场观察

## 状态

- 研究状态：`unrequested`

市场研究是可选输入，不是正文许可。需要研究时按 `references/publishing/market-research.md` 保存带日期、来源和样本的快照；不从榜单作品复制书名、人设或情节。
"""


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


SKILL_ROOT = Path(__file__).resolve().parent.parent


def write_character(root: Path, character_id: str, name: str) -> None:
    """写入项目内角色 skill；情绪与记忆走 state.json，不写进 SKILL.md。"""
    dest = root / "cast" / character_id
    dest.mkdir(parents=True, exist_ok=True)
    skill = (SKILL_ROOT / "templates" / "character" / "SKILL.md").read_text(encoding="utf-8")
    skill = skill.replace("character-{id}", f"character-{character_id}")
    skill = skill.replace("{id}", character_id)
    skill = skill.replace("{姓名}", name)
    (dest / "SKILL.md").write_text(skill, encoding="utf-8")
    state = json.loads((SKILL_ROOT / "templates" / "character" / "state.json").read_text(encoding="utf-8"))
    state["id"] = character_id
    write_json(dest / "state.json", state)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", required=True, help="Project directory to create")
    parser.add_argument("--title", required=True, help="Novel title")
    parser.add_argument("--style", choices=sorted(PRESETS), help="Optional initial language style preset")
    parser.add_argument("--mode", choices=("serial", "fanqie-short-story", "novella"), default="serial")
    parser.add_argument("--target-total-chars", type=int, help="Optional length budget; short stories default to no target, novellas to 50000")
    parser.add_argument("--min-total-chars", type=int, help="Explicit novella minimum, enforced at completion")
    parser.add_argument("--sections", type=int, help="Opt into legacy fixed-section short-story planning")
    parser.add_argument("--force-empty", action="store_true", help="Allow an existing empty directory")
    parser.add_argument("--protagonist-id", default="main", help="Protagonist cast id (not the reserved cast-arcs id protagonist)")
    parser.add_argument("--protagonist-name", default="主角")
    args = parser.parse_args()
    if args.protagonist_id.strip() in {"", "protagonist"}:
        raise SystemExit("--protagonist-id cannot be empty or 'protagonist'")

    if args.mode == "serial" and args.target_total_chars is not None:
        raise SystemExit("--target-total-chars is only valid with a finite-work mode")
    if args.target_total_chars is not None and args.target_total_chars <= 0:
        raise SystemExit("--target-total-chars must be positive")
    if args.mode == "fanqie-short-story":
        if args.target_total_chars is None and args.sections is not None:
            args.target_total_chars = LEGACY_SECTION_TARGET
        if args.target_total_chars is not None and args.target_total_chars < SHORT_STORY_MIN_CHARS:
            raise SystemExit(f"--target-total-chars for fanqie-short-story must be at least {SHORT_STORY_MIN_CHARS}")
    if args.sections is not None and not 1 <= args.sections <= 300:
        raise SystemExit("--sections must be between 1 and 300")
    if args.mode == "novella" and args.sections is not None:
        raise SystemExit("--sections is not valid for novella; chapters emerge from continuous writing")
    if args.min_total_chars is not None:
        if args.mode != "novella" or args.min_total_chars <= 0:
            raise SystemExit("--min-total-chars requires novella and a positive value")
        if args.min_total_chars > (args.target_total_chars or 50000):
            raise SystemExit("--min-total-chars cannot exceed --target-total-chars")

    root = Path(args.path).expanduser().resolve()
    if root.exists():
        if any(root.iterdir()):
            raise SystemExit(f"Refusing to initialize non-empty directory: {root}")
        if not args.force_empty:
            raise SystemExit("Directory already exists; pass --force-empty only if it is intentionally empty")

    for name in (
        "canon",
        "planning",
        "state",
        "chapters",
        "reviews",
        "research/market-snapshots",
        "research/reference-adaptations",
        "performance/snapshots",
        "sessions",
        "cast",
        "contracts",
        "intents",
        ".webnovel/backups",
        ".webnovel/staging",
    ):
        (root / name).mkdir(parents=True, exist_ok=True)

    now = datetime.now(timezone.utc).isoformat()
    project = {
        "schemaVersion": CURRENT_PROJECT_SCHEMA,
        "title": args.title,
        "platformStyle": "fanqie",
        "storyMode": args.mode,
        "targetChapterChars": 2500,
        "rewardCadence": {
            "smallEvery": 3,
            "majorEvery": 5,
            "supercycle": 15,
            "overlapPolicy": "major-absorbs-small",
            "enforceFromChapter": 1,
        },
        "styleProfile": {
            "primary": args.style or "unselected",
            "secondary": None,
            "status": "active" if args.style else "unconfirmed",
            "updatedAt": now,
        },
        "publishingPackage": {
            "status": "unconfirmed",
            "titleStatus": "unconfirmed",
            "uniquenessStatus": "unconfirmed",
            "coverPromptStatus": "unconfirmed",
            "updatedAt": now,
        },
        "marketResearch": {
            "status": "unrequested",
            "asOfDate": None,
            "sourceCount": 0,
            "sampleCount": 0,
            "updatedAt": now,
        },
        "performanceFeedback": {
            "status": "unrequested",
            "latestWindowEnd": None,
            "latestStage": None,
            "snapshotCount": 0,
            "updatedAt": now,
        },
        "reviewGate": {
            "enforceFromChapter": 1,
            "editorRequired": True,
            "readerRequired": True,
            "lintRequired": True,
            "naturalnessRequired": True,
            "naturalnessEnforceFromChapter": 1,
            "repetitionRequired": True,
            "repetitionEnforceFromChapter": 1,
        },
        "ensemble": {
            "enabled": True,
            "protagonistId": args.protagonist_id.strip(),
            "explorationBeatsDefault": 3,
            "maxOnStage": 4,
            "enforceFromChapter": 1,
        },
        "currentVolume": 1,
        "latestDraftChapter": 0,
        "lastCommittedChapter": 0,
        "totalContentChars": 0,
        "createdAt": now,
        "updatedAt": now,
    }
    if args.mode == "fanqie-short-story":
        project["shortStory"] = {
            "targetTotalChars": args.target_total_chars,
            "status": "planning",
            "endingType": "closed",
        }
        if args.sections is None:
            project["shortStory"]["anchorMode"] = "content"
        else:
            project["shortStory"]["plannedSections"] = args.sections
    elif args.mode == "novella":
        project["finiteStory"] = {
            "targetTotalChars": args.target_total_chars or 50000,
            "minTotalChars": args.min_total_chars,
            "status": "planning",
            "endingType": "closed",
        }
    state = {
        "schemaVersion": 1,
        "asOfChapter": 0,
        "storyTime": "待填写",
        "location": "待填写",
        "protagonist": {"goal": "待填写", "condition": "待填写", "resources": [], "constraints": []},
        "characters": [],
        "relationships": [],
        "worldChanges": [],
        "readerKnowledge": [],
        "recentDeltas": [],
    }
    threads = {"schemaVersion": 1, "asOfChapter": 0, "threads": []}
    rewards = {"schemaVersion": CURRENT_REWARD_SCHEMA, "asOfChapter": 0, "legacyUnauditedThrough": 0, "beats": []}
    cast_arcs = {"schemaVersion": CURRENT_CAST_SCHEMA, "asOfChapter": 0, "legacyUnauditedThrough": 0, "characters": []}
    decisions = {"schemaVersion": 1, "decisions": []}

    write_json(root / "project.json", project)
    write_json(root / "state/story-state.json", state)
    write_json(root / "state/threads.json", threads)
    write_json(root / "state/rewards.json", rewards)
    write_json(root / "state/cast-arcs.json", cast_arcs)
    write_json(root / "state/decisions.json", decisions)
    text_files = dict(TEXT_FILES)
    if args.mode == "serial":
        text_files["canon/world.md"] = SERIAL_WORLD
    elif args.mode == "fanqie-short-story":
        text_files.update(SHORT_STORY_PLANNING_FILES)
    elif args.mode == "novella":
        text_files.update(NOVELLA_PLANNING_FILES)
    for relative, content in text_files.items():
        (root / relative).write_text(content, encoding="utf-8")
    style_content = render_profile(args.style) if args.style else render_unselected_profile()
    (root / "canon/style-profile.md").write_text(style_content, encoding="utf-8")
    (root / "canon/publishing-package.md").write_text(PUBLISHING_TEMPLATE, encoding="utf-8")
    (root / "canon/market-brief.md").write_text(MARKET_BRIEF_TEMPLATE, encoding="utf-8")
    write_character(root, args.protagonist_id.strip(), args.protagonist_name.strip() or "主角")
    characters_path = root / "canon/characters.md"
    characters_text = characters_path.read_text(encoding="utf-8")
    characters_path.write_text(
        characters_text.replace(
            "## 主角\n\n待填写。",
            f"## 主角\n\n- id: `{args.protagonist_id.strip()}`\n- 姓名: {args.protagonist_name.strip() or '主角'}\n- 人设: 待填写。",
        ),
        encoding="utf-8",
    )

    print(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
