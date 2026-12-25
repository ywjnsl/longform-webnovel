# 角色 skill、意图与按需生成

新角色从 `templates/character/` 复制到 `cast/{id}/`。已有项目沿用原卡，不拿新模板覆盖作者设定。`SKILL.md` 存长期倾向；当下情绪、关系、记忆和打算写在 `state.json`。

## 长篇角色接续

主角与核心人物按需要保留让人认得出的生活经验、偏爱和处事方式；常驻配角记住自己的诉求和重要交情，过场人物能说清当下行为即可。没有依据就留空，不给人人配怪癖、秘密或创伤。

稳定倾向不是每场必演的动作。旧卡说他从不求人，前文却写了他第一次把后背交给同伴，先看今天求的是不是那个人、托付的是否同一件事。可以只对一个人破例，也可以在压力下退回旧习惯。人物确有长期变化时，先在状态里保留转折及依据；涉及作者确认的核心设定，按原授权处理，不为眼前剧情改卡。

## 意图 JSON

写入 `intents/chapter-NNNN/{id}.json`（多拍用数组）。同一事件跨章可按 [ensemble.md](ensemble.md) 复制仍有效的意图快照并更新 `chapter`；章号变化本身不触发新的欲望、情绪或行动提案。必须含 `emotion.trigger`、`wantNow`、`wouldDo`、`wouldSay`、`wouldNeverSay`。

```json
{
  "characterId": "lin-qiao",
  "chapter": 4,
  "beat": 1,
  "emotion": {
    "from": "戒备",
    "to": "忌妒里夹着不安",
    "trigger": "看见主角靠近藏经阁侧门",
    "shown": "冷淡",
    "hidden": true
  },
  "wantNow": "抢先确认残卷是否还在三层",
  "wouldDo": "假装巡夜从侧翼跟上",
  "wouldSay": ["这么晚还练剑？"],
  "wouldNeverSay": ["我也在找残卷"],
  "misread": "以为主角来偷自己的钥匙",
  "offstageIfAbsent": "独自收买守阁弟子",
  "costWilling": "被记过一次",
  "costUnwilling": "养母身份曝光"
}
```

`wouldSay` 提供可能的口气，不是必念台词。沉默时用 `[]`，在 `wouldDo` 写他实际会做什么，等候也可以。`wouldNeverSay` 是此刻对这个对象的表达边界，没有就用 `[]`；当前意图有效时不能换个说法泄露同一件事。若后来知情、信任或在场者改变，足以让他改口，先重估受影响的意图，再写新选择。不能因切章解禁，也不能把旧快照当终身禁令。

长篇里，最先做决定的未必是主角。若已经有人有理由、有条件先行动，就从他的打算推演后果。主角没收到消息之前不能提前应对。照旧走裁定，不为证明配角独立给每人分一场戏。

番茄短故事写节时，关键选择还要按 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md) 能从经历、性格、欲望、当场处境解释；实际发生的代价记入 `cost` / `state.json`，没有就不补。

## state.json

章末更新上场或刚离开的角色：`emotion`、`wantNow`、`knownFacts`、`memory`、`relationships`、`presence`。`secrets` 仅自己与作者可见。`presence` 用 `onstage`，或 `offline` 并写明之后还会回到哪条线、哪一卷，或这条线已经结束。见 [supporting-cast.md](supporting-cast.md) 的「在场状态」。

长篇只记仍影响判断的经历。`knownFacts` 写本人能确认的内容，例如“听见店主说信已寄出”，不是“信已寄出”。`memory` 可用 `{"chapter": 23, "event": "见他把信退回来，我以为他不愿再来往"}`。章号指本人获得这段经历或消息的正文，未必是事情发生的章节；个人解释用本人视角标明，不替对方认定动机。若后来得知实情，按新来源更新理解，不抹掉当年据此做过的选择。没有依据不编章号，旧记录可保留。

压缩记忆时，近期琐事可以合并，久远但仍起作用的转折要留。`relationships` 沿用既有结构，描述已成立的信任、戒备或依赖及其依据；正式加入、受到照顾和被信任不必同时成立。一次情绪不写成稳定人设，角色自述和他人评价不写成已证实事实。具体取舍见 [narrative-continuity.md](../writing/narrative-continuity.md)，不增加字段或逐章关系变化配额。

`cast-arcs.json` 仍按 [supporting-cast.md](supporting-cast.md) 记录选择与后果。两边都要有的是 `anchor`/`recurring`：账本记弧光和在场状态，这里记此刻知道什么、情绪是什么。同一角色的 `presence` 两边保持一致。

## 按需生成

默认不预写路人百科。闸门：

1. 本章合同或已有意图需要一个尚不存在的人；
2. 此人由已发生后果或公开世界结构长出来；
3. `onStage` 只列本次需独立推演和裁定的人，仍遵守项目上限。普通露面不等于进入推演名单；需要裁定的人不能漏列。

| 层 | 何时 | 最低要求 |
|---|---|---|
| `cameo` | 一次性功能 | 行为符合现场；纳入正式推演才按合同建卡 |
| `recurring` | 第二次上场或留下跨章把柄 | 独立诉求 + state.json + `cast-arcs.json` |
| `anchor` | 其选择会改变主弧 | 完整欲望/约束；尽量问作者 |

同一场可自然引入多名常驻人物。按接续需要建卡，不为少建卡拆开登场；新增核心人物涉及重大决策时先按[审批边界](../workflow/approval-policy.md)确认。场外 `anchor`/`recurring` 只在即将回归、被当前事件波及、可能改变局势或阶段回看确有疑问时按需推演，不逐章遍历。`offstageIfAbsent` 是可能的打算；确实影响接续时再裁定并记入 `ruling.offstage`，不直接当成已经发生的事实。
