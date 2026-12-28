# 群像仿真（与连载同一套正史）

长篇网文仍是一份项目：合同、卷纲、爽点、审稿、提交事务不变。群像仿真只改**章是怎么长出来的**：先依据角色各自的知情范围给出意图，法则裁判否决非法，写手再成章。

角色意图与法则决定接下来发生什么；`serial`、`novella` 的章由连续正文的实测字数决定切点。**章不是收束单位，弧才是。** 失败、改路、暴露和正在进行的尝试都能推进事件，不为给一章结局强制制造变化。短故事按事件接续写成一篇。开篇前几百字不分节，其后用 `N、` 标场面，不按分节派戏。

角色 skill 活在 `cast/{id}/`，不要注册成全局 Cursor skill。`cast-arcs.json` 仍是配角弧光账本；`cast/*/state.json` 保存情绪与知情边界。主角不要写入 `cast-arcs.json`（id `protagonist` 已保留给关系目标）。

## 何时读

筹备下一章、发合同、扮演角色、按需生成配角时读本文和 [ensemble-character.md](ensemble-character.md)。兑现设计按需读 [reward-system.md](reward-system.md)，正式审稿读 [review-system.md](../review/review-system.md)；正文阶段改用 [writer-context.md](../writing/writer-context.md)，写法有具体问题才补读 [chapter-craft.md](../writing/chapter-craft.md)。番茄短故事写后的编辑按 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md) 核对选择、代价和声音。法则裁判按 [fanqie-consistency.md](../fanqie/fanqie-consistency.md) 核对战力、金钱与规则，不得对主角免费豁免。

## 三层

| 层 | 管什么 | 多长 |
|---|---|---|
| 拍 | 意图、情绪、一次行动 | 随行动发生，不按章预分数量 |
| 章 | 长篇与短中篇是连续文本的切片和提交单位；短故事按整篇交付 | 长篇约2500有效字切片，事件可跨片；短故事不按节切 |
| 弧 | `planning/current-arc.md` 的目标兑现或彻底失败 | 多章 |

合同用 `progress` / `setback` / `reroute` / `expose` / `pause-with-scar` 描述实际推进，不预先当作每章必须演出的结局。行动仍在进行、尚未产生最终结果时可记为 `progress`，不必在切点新增转折。短故事写完再看落到哪，不在写前用 `eventStage` 的 `opening` / `middle` / `turn` / `closing` 派戏。旧合同里若已有这些字段，只当作已写正文的事后标记。`endingType` 仍记结局是收束还是开放。`pause-with-scar` 必须已有不可撤销痕迹；`status-quo` 指无效空转，不指场面尚未结束。弧默认保持 `open`。

## 未完成合同

每章写入 `contracts/chapter-NNNN.json`：

```json
{
  "chapter": 4,
  "arcId": "steal-fragment",
  "arcGoal": "拿到残卷",
  "arcStatus": "open",
  "eventId": "theft-at-dock",
  "estimatedChapters": [4, 9],
  "thisChapterMust": "接续侧门行动，按实测字数切片，不要求本片拿到残卷",
  "legalOutcomes": ["progress", "setback", "reroute", "expose", "pause-with-scar"],
  "illegalOutcomes": ["status-quo"],
  "explorationBeats": 3,
  "onStage": ["main", "lin-qiao"],
  "payoffLevel": "none",
  "publicFactsForCast": ["夜雨", "侧门两人巡逻"]
}
```

`payoffLevel` 按贯穿线实际兑现填写：`none` | `small` | `major`。支流默认不占用 small/major 位置，除非它付的是贯穿线的账。`small`/`major` 可以是失败。`onStage` 人数 ≤ `project.json.ensemble.maxOnStage`。`explorationBeats` 与 `explorationBeatsDefault` 保留兼容旧数据，不能用作正文拍数、章长或强制转折的配额；不要因达到这个数而结束章节或制造二选一。`estimatedChapters` 也只是排程参考，不绑定情节与切点。上例为长篇合同；`sectionDelivery`、`eventStage`、`endingType` 是短故事分节规划所用，长篇不为填字段预设本片结果，旧合同有这些字段时按已写正文理解。

## 写章循环

在「继续连载」读完正史、通过校验、确认无阻断决策之后：

1. 读 `canon/laws.md`、`planning/current-arc.md`、上场角色的 `cast/{id}/SKILL.md` 与 `state.json`。
2. 新事件写合同，弧默认 `open`；同一事件跨章复用上一片仍有效的合同、前卡、角色意图与裁定快照，先核对已提交正文中的新情况。`thisChapterMust` 写正在接续的行动，不预定本章结局；跨章沿用该事件，阶段与回报在切片后按正文核实；短故事不按 `sectionDelivery` 派戏，写完后连读正文，看兴趣从哪里加深或消退。
3. 新事件或影响选择的新情况才重新收取意图，按相关人物各自的处境提案。主角的打算不预设别人配合或袖手旁观，提案顺序不决定谁先行动。若有人会抢先办成、拒绝或打断，照实裁定，让未定的安排让路，不为保住原方案反复改他的意图。有独立上下文时只向相关角色提供公开事实、此人会知道的法则、自己的 skill/state、合同里的 `publicFactsForCast`。同会话模拟时按文末知情边界核对，不声称真实隔离。角色只输出意图 JSON，写入 `intents/chapter-NNNN/{id}.json`；新情况改变选择时再取意图，不按预设拍数反复发起。
   若成败依赖别人配合、人物明显伤害自己的目标，或刚吃过亏又照做，先按[换到当事人一边](../writing/conflict-and-inference.md#换到当事人一边)核对意图。理由落在已有处境和 `wouldDo`，不另造字段。
4. 行动合法性或相关规则条件变化时重做裁定；条件未变沿用有效裁定。法则裁判以 `canon/laws.md` 为准，具体人手、资源、地点、制度执行和消息路径查世界正史与当前状态，裁定写入 `ruling.json`。长篇涉及[势力](worldbuilding.md)时，区分组织的打算、能行动的人与此人所知；不把内部推演、传闻或幕后答案直接放进 `publicFactsForCast`。被否决的意图记为试图失败，不得改写成成功。
5. 将裁定后的意图、当前事实、相关正文与声音依据按 [writer-context.md](../writing/writer-context.md) 交给写手。不传整份筹备教程，不发明角色没打算做的关键选择；被否决的意图写成试图失败。几个人说话时，旁人原本在做的事可以继续、停下或先有了结果。沿用各人的 `wouldDo` 和裁定，不按意图顺序轮流发言，也不为没说话的人逐一安排反应。对打、追逐或破境需让人看懂决定结果的过程；确有缺失时再查 [scene-craft.md](../writing/scene-craft.md)，不按回合加厚。
6. 达到切分阈值时先切文本，再走原有审稿与章节提交事务。提交时同步合同、意图、ruling、上场角色 `state.json`、`planning/current-arc.md`。正文没发生的事不能进正史；提交完成后从断处接着未完事件，不因章号改变重置意图或补造新高潮。

## 同一事件跨章归档

每章仍提交合同、意图和裁定，作为该片的审计快照。复用时将上一章仍有效的 `precard.md`、各角色意图及 `ruling.json` 复制到 staging 的本章目录；合同与意图中的 `chapter` 更新为当前章号，角色诉求、知情边界和裁定理由保持原意。`onStage` 按当前片实际出场核对，阶段、回报与正史只按该片正文更新；不能把上一片的结果当作这一片再次发生。

在已有 `sessions/` 记录中说明沿用哪一章的材料及其仍有效的依据，不将复制说成新提案或新裁定。新伤势、公开信息、资源或人物反应会改变当前选择或合法性时，只更新相关角色与裁定；事件结束、转入新事件时重新筹备。无需新增必填卡片或数据字段。

## 角色知情边界与实际隔离

有独立且获准使用的上下文时，角色输入只含自己的 skill/state、公开事实和此人可知规则，不传其他角色私密状态、完整卷纲、作者备注或读者专属信息。前情简报汇集了多人的个人记忆和秘密，不能整份作为任一角色的输入。

同一会话已经读过全局材料时，无法清除这些信息。此时是按角色知情边界模拟意图，不能称为真正隔离；检查每项判断能否追溯到此人已知事实，仅在人物有依据却误判时用 `misread`，未知可以保持未知，不从作者计划倒推角色决定。在现有 session 中如实记录执行方式，无需为隔离表述另建角色代理。
