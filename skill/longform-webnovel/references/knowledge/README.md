# 番茄专家资料库存档（本地镜像）

本目录是番茄爆款小说专家知识库三份资料的**本地存档**，2026-09 口径，供 `serial`、`novella`、`fanqie-short-story` 三种模式按需取用。原文逐字保留，每份前面附一段「与本项目规则的关系」，说明哪些可直接用、哪些已被项目规则收紧或改写。

## 来源

| 文件 | 原编号与标题 | 原始用途 |
|---|---|---|
| [fanqie-dialogue-engineering.md](fanqie-dialogue-engineering.md) | 15 · 对话工程与人设反差库 | 对白功能、口癖、反差、主角四问、对手阶梯 |
| [fanqie-quotable-lines.md](fanqie-quotable-lines.md) | 14 · 名场面、金句与高光时刻工程 | 名场面三条件、五拍、金句四结构、记忆点 |
| [fanqie-ai-flavor.md](fanqie-ai-flavor.md) | 20 · 去 AI 味与人类质感改造手册 | AI 味指纹、六类改写、质感注入点 |

对白成段要改时，编辑走 [dialogue-rewrite-pipeline.md](../review/dialogue-rewrite-pipeline.md)。那五步的手法在 [dialogue-craft.md](../writing/dialogue-craft.md)，本目录不参与。这里只在需要手法池，或对照下面的口径差异时打开。

## 优先级（三模式通用，冲突时按此裁决）

1. **作者已确认的声音、故事合同、篇幅模式合同**最高。三份资料里任何条目与此冲突，以此为准。
2. 其次是本项目现行规则：[writer-context.md](../writing/writer-context.md)、[dialogue-craft.md](../writing/dialogue-craft.md)、[dialogue-rewrite-pipeline.md](../review/dialogue-rewrite-pipeline.md)、[prose-naturalization.md](../writing/prose-naturalization.md)、[chapter-polisher.md](../review/chapter-polisher.md)、[length-modes.md](../workflow/length-modes.md)。这些是本项目实测调过的更严口径。对白手法以 dialogue-craft 为准，流水线只排顺序。
3. 本目录三份资料是**手法池与另一种视角**，用来补视角、找词、诊断，**不是验收配额，不覆盖上面两层**。

一句话：**拿这里的词和方法去诊断、去开思路；判该不该改、改多大，回项目规则。**

## 已识别的口径差异（先看再读原文）

| 资料条目 | 项目现行口径 | 怎么用 |
|---|---|---|
| 15 号「一人一句不超 30 字」「口癖四件套：每个重要角色发一个口头禅」 | 允许长句；`dialogue-craft.md` 明写"不靠机械分配一个口头禅区分人物""遮住名字已分得清就别加" | 作为**体检信号**：超 30 字台词扎堆、遮名字认不出人，才按 dialogue-craft 定向改；不逐句卡 30 字，不人人发口头禅 |
| 15 号「功能配比 40/30/20/10」 | `dialogue-craft.md`：不是每句对白的验收配额 | 只用来判断一场交锋是不是只剩运信息；不按比例派活 |
| 15 号「对手阶梯按 1–10/10–30/30–100 章出现」 | `task-workflows.md`：兑现按贯穿线段序，不锁第 3/5/15 章 | 阶梯当作**强度递进**的参考，章号一概不采 |
| 14 号「每章最多 1 句金句」「主角为「我」的宣言型 ≤5 句」 | `writer-context.md`、`chapter-polisher.md` 把"主题金句封口""换人复读标题隐喻"列为问题 | 金句只在高光释放处自然出现；项目规则优先，宁可没有，不用金句替读者下结论 |
| 14 号「高光每 N 章一次」 | 兑现按贯穿线段序，不按章号排 | 同上，只取"有反差/有见证/有代价"三条件 |
| 20 号「无脏话/无口头语 = AI 味」「句长标准差≥8、段落标准差≥15」「对话占比 30%–50%」 | `task-workflows.md`：不得为降分人为增加错误、含混、口语、断句、闲聊；`writer-context.md`：对白 30%–55%，超 45% 删不改变下一步的回合；AI 味分数只记主观感知，不当检测结果 | 指纹清单**只作诊断线索**；`prose_lint.py` / `chapter_metrics.py` 的分数是编辑风险信号，不是达标线；不为凑区间注水或造口癖 |
| 20 号「AI 出结构，人出语言」「每章必过一遍人类改写」 | 项目的永久润色节点在 `chapter-polisher.md`：只改有逐字证据和读者代价的问题，无问题不重写，最多一轮定向改稿 | 精神一致：**不把所有章都机器润一遍**。仅对新写/授权修订、且有证据的段执行 |

## 三模式怎么取用

对白改写落在哪，见 [dialogue-rewrite-pipeline.md](../review/dialogue-rewrite-pipeline.md) 的「三模式的落点」。这里只说明打开存档时怎么对位置：

- `serial`：对白按本章实际阶段看；名场面看当前卷贯穿线，不看章号。
- `novella`：按全书阶段看（见 [novella.md](../workflow/novella.md)），不按章号分配高光或兑现。
- `fanqie-short-story`：按已写字数占目标字数的位置看（开篇/中段/翻转/收尾，见 [chapter-polisher.md](../review/chapter-polisher.md)）。对话占比和标点以 [length-modes.md](../workflow/length-modes.md)、[fanqie-signing-quality.md](../fanqie/fanqie-signing-quality.md) 为准。

资料库口径：2026-09。平台规则与门槛以番茄作者后台当月公告为准。
