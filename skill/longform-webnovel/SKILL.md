---
name: longform-webnovel
description: 创建、规划、续写和修订中文长篇网文、短中篇及番茄短故事；支持参考故事机制提炼与原创再创作、人物与群像、语言风格和个人声音、自然化改稿、跨会话正史、编辑审稿、公开榜单扫榜、市场定位及书名封面。适用于开新书、继续连载、修订诊断和提炼小说写法；不用于洗稿、逐段同义改写或规避内容检测。
---

# 长期网文连载

按当前任务和阶段加载资料。故事是持续演化的状态，正文顺着具体人物正在经历的事写。教程中的机制用于帮助选择与诊断，不是每场必须展示的内容。

## 先选工作范围

- **试写、审读或局部修改候选**：直接使用用户材料和必要前后文，按 [task-workflows.md](references/workflow/task-workflows.md) 的轻流程交付。不要求先建项目、定书名或做封面；候选不进入正史。
- **正式入库**：新章或修订稿写入正式项目时，执行角色与正史核对、完整审稿和提交事务。未完成的发布包装可以保留 `unconfirmed`，不能伪造检索或作者确认。
- **发布准备**：用户要定名、封面或投稿包时，再完成对应包装。仅请求其中一项就交付该项；发布前核对整套包装与正文是否一致。

任务已明确授权的选择直接沿用，不因切换流程重复询问。具体写法优先服从作者确认的声音、叙述权限和当前场景；参考中的方法不自动成为全书禁令。

## 写作底线

- 尊重作者确认的故事合同、篇幅模式、人物选择、叙述权限与个人声音。参考作品只提炼可迁移手法，不搬专名、剧情链或标志性表达。
- `serial` 与 `novella` 以事件为写作单位：先明确接下去发生的这一件事，连续写并实测字数，到约2500个有效字在已写文本中切下一章。2500是切分阈值，不是“写一章约2500字”的创作目标；不预分每章的剧情、拍数或收尾。切点可以在同一场面中途，下一章从断处接续；标题按切出的内容后定。不把细纲逐条扩写成段落。
- **严禁“先写 4000 字全篇梗概初稿，再回头往中间插段扩写”**：单次输出一口气从开篇写到大结局，必然会把实时交锋压缩成“他说……她说……”的摘要流水账（直接对白跌破 20%、一件事两百字顺滑办完），而事后往定型骨架里插段扩写又会100%变成“加一段工种流程+加一段旧事+加一句金句”的注水块（朱雀实测飙至 `0.7969`）。目标至少一万字的短故事（含轻流程单文件 `.txt`）必须**按事件进程拆成 3–4 次顺序接续直写**（每次写透 1–2 个实时场面，约 2500–3500 字）：第一块写到试读回报落地，停在事情还没办完的地方；下一块写中点反转；再下一块才写连爆；最后一块把答应过的人和关系写清楚。前几次绝不提前写结局；短篇靠不铺：冲突可以有多条，字数来自局面一次次改写，以及情绪压到最低再释放，不靠加对白回合铺场面。直接对白不低于 **30%**。超过 45% 时删掉不改变下一步的回合，已经改变决定的交锋留着。连爆那一下用叙述落一笔。每约 300 字要有新信息、新动作或新情绪。这几次只是起草，不是小节。成稿是一整篇。目标至少一万字，在目标字数左右收尾，也不能低于一万字：前 200 字冲突已经发生，约 25%–30% 有一次不同于终局的小兑现，反转在中段，约五分之四处一次连爆，人已经到达答应过的地方，标题那一下由主角亲手做完。目标不少于 15000 字时，反转和连爆之间再加一次不同类型的兑现。蓄爆不是把同一只手的拿起放下再演几轮；最低处只留一轮，省下的字堆到绝境之后一次释放。连爆之后把这篇答应过的人和关系写清楚：人在哪，关系落到哪一步，失去的东西是否已经失去。可以收死，也可以留白；留白只留没答应的下一程。读者还得猜主角有没有做成、人留不留，就是断得不清不楚。最后停在主角的话或她亲手做完的选择上，不解释各层含义，不宣布从此怎样，也不改成物件还在响的空镜。不要为了把连爆卡在五分之四，把收尾删成三句道具清单。人还在车上、门口或半路，答应的地方还没到，不算完结。字数远没到就停，或把同一强度的场面匀速铺满，也不算按短篇写完。
- `serial` 每卷一条贯穿线，可有支流；卷末状态差落地后不自动写下一卷。兑现按贯穿线段序，不锁在第 3、5、15 章；`novella` 按全书阶段。`fanqie-short-story` 按目标字数写一整篇，下限一万字。冲突可以有多条，试读结束前一次小兑现，中段压到一处最低，约五分之四处一次连爆，连爆后把答应过的人和关系写清楚，可收死可留白，不能断得不清不楚，最后停在人身上。对白不低于 30%。细则见 [length-modes.md](references/workflow/length-modes.md)。
- 角色是项目内 `cast/{id}/` skill。筹备先对齐正史、角色意图与法则裁定；正文之后才抽取事实更新状态，计划与推断不能提前写成正史。
- 允许人物没想明白、感受矛盾、关系暂不变化。推进可以跨章落定，不为每场补成长、误判、损失、回报或主题总结。
- 主线是人和人之间的处境、欲望与关系，不是单据、过磅单、合同条款、公证或窗口流程。物件和规则只替冲突背书；不能拿核账、跑手续、签字和锁门当整篇主戏，也不能把结局写成流程办结。
- 正文对白用中文双引号“”。不要用直角引号「」『』。话里再套一句，用单引号‘’。单据、公告和照念出来的原句同样用双引号。
- **标点分流**：面向番茄投稿时，省略号 `……` 与破折号 `——` 一律清零，包括对白被打断、高潮长句和单处停顿，改用句号、逗号、下一拍动作或直接截断对白；其他平台沿用各参考里“按人物声音和局部节奏保留”的规则。这条优先级高于 `chapter-craft.md`、`writer-context.md` 与 `prose-naturalization.md` 中所有允许保留破折号或省略号的例外。面向番茄的正文在交稿前必须做一次全文标点清零自检。
- 正文把判断写成当场看得见的证据。套词清零不算过关：节拍器、母题磨钝、兑现落点和人物腔调仍要改。正文阶段按 [writer-context.md](references/writing/writer-context.md) 执行四层扫稿和三个自检；定向改稿按 [prose-naturalization.md](references/writing/prose-naturalization.md)。对白同声或像在对条款，按任务表「对白」那一行：写手只用 [dialogue-craft.md](references/writing/dialogue-craft.md)。番茄短故事另按 [fanqie-signing-quality.md](references/fanqie/fanqie-signing-quality.md) 看前约 3000 字是否还在同一口小事实上拉锯、试读结束前是否已有一次不同于连爆的小兑现、爆点是否全堆在后段。
- 重大方向与既有正史修订按 [approval-policy.md](references/workflow/approval-policy.md) 判断，其余在已授权范围自主完成。

## 按阶段使用

下表用于正式入库。轻流程只取当前任务需要的材料和检查，不预先完成全部阶段。

| 阶段 | 读取与产出 | 交接边界 |
| --- | --- | --- |
| 筹备 | 对齐项目状态、当前事件与角色；按任务选下面的参考；写明接续点及事件完成条件 | 把抽象机制转成当前事实、人物诉求与具体限制；沿用现有合同和四句前卡，不增加必填卡片 |
| 正文 | **先读 [writer-context.md](references/writing/writer-context.md)**，再读其中要求的相关正文和声音依据 | 写手使用当前事件需要的材料；不接收整份教程、评分表或长篇修订记录，不把意图JSON逐句翻译成台词 |
| 编辑与提交 | 先读 [chapter-polisher.md](references/review/chapter-polisher.md)，再读 [prose-naturalization.md](references/writing/prose-naturalization.md)、[webnovel-naturalness-review.md](references/review/webnovel-naturalness-review.md)、[review-system.md](references/review/review-system.md)；按 [task-workflows.md](references/workflow/task-workflows.md) 提交 | 必须检查新写或修改的正文；只因具体问题改文，保留有效原段，再从最终正文更新正史 |

这些是工作阶段，不要求增加代理或更换模型。有独立写作上下文时只传递精简材料；同一会话无法清除已读规则时，避免重复加载，转入正文后以短指南和已确认事实为当前依据。精简上下文不能删掉关键限制、未决冲突或角色必须知道的前因。

## 按任务读取

参考按职责分目录，只打开表里点名的文件：`workflow` 管流程和项目，`writing` 管正文与改稿，`story` 管人物、延伸和兑现，`fanqie` 管番茄检查，`review` 管审稿，`publishing` 管市场和发布，`knowledge` 是番茄专家资料库的本地存档（15 对话工程、14 金句工程、20 去AI味手册），只作手法池和诊断线索，冲突时以项目现行规则为准，入口见 [knowledge/README.md](references/knowledge/README.md)。

详细操作见 [task-workflows.md](references/workflow/task-workflows.md) 的对应小节，常用脚本也在该文件末尾。只读当前任务需要的部分。

正式入库走提交事务前，先读 [operations.md](references/workflow/operations.md) 的「提交门禁的实现门槛」——那份清单记录了 staging 必带文件、正史占位符、章号对齐、逐字证据、字数口径、终审哈希和陈旧锁这些由脚本强制、手工构造时最易漏的硬门槛；对应字段枚举见 [project-system.md](references/workflow/project-system.md)，短故事锚点校验见 [reward-system.md](references/story/reward-system.md)，终审哈希算法见 [review-system.md](references/review/review-system.md)。先 `--dry-run`，0 错误再正式提交。

| 任务 | 参考入口 |
| --- | --- |
| 新建、恢复或导入项目 | [project-system.md](references/workflow/project-system.md)、[length-modes.md](references/workflow/length-modes.md)；迁移与提交读 [operations.md](references/workflow/operations.md) |
| 短中篇完整小说 | [novella.md](references/workflow/novella.md)，其阶段、篇幅和完结规则优先 |
| 继续连载、角色意图与裁定 | task-workflows的“继续连载”、[ensemble.md](references/story/ensemble.md)、[chapter-outline.md](references/writing/chapter-outline.md)；随后切换正文阶段 |
| 卷纲、扩展、兑现设计 | [continuation-engine.md](references/story/continuation-engine.md)、[reward-system.md](references/story/reward-system.md)；写手只接收当前已选定的事实与限制 |
| 人物、群像、关系设计 | [supporting-cast.md](references/story/supporting-cast.md)、[ensemble-character.md](references/story/ensemble-character.md)；关系转折或连续性问题再读 [narrative-continuity.md](references/writing/narrative-continuity.md) |
| 战力、合作、利益与误判诊断 | [conflict-and-inference.md](references/writing/conflict-and-inference.md)、[fanqie-consistency.md](references/fanqie/fanqie-consistency.md) |
| 正文出现具体写法问题 | [chapter-craft.md](references/writing/chapter-craft.md)按问题选节；空间或动作难懂读 [scene-craft.md](references/writing/scene-craft.md)；问题明确后才补读 |
| 对白同声、像在对条款、语体错位，或要成段改对白 | 写手读 [dialogue-craft.md](references/writing/dialogue-craft.md)，对上「吵架写成核对」就改眼前几句。编辑在润色节点确认问题成立后，走 [dialogue-rewrite-pipeline.md](references/review/dialogue-rewrite-pipeline.md)；`scripts/dialogue_audit.py <正文> --baseline <改前稿>` 只在流水线第①步使用。`knowledge/` 不参与这几步 |
| 选文风、参考作者、提炼写法 | [style-system.md](references/writing/style-system.md)；建立个人声音或诊断AI味读prose-naturalization，不以检测分数决定文笔 |
| 仿写、参考故事再创作 | [reference-adaptation.md](references/publishing/reference-adaptation.md)，使用 `reference_guard.py` 与 `story_overlap.py` 核查复用风险 |
| 修订旧稿、自检或改乱了 | [fanqie-revision.md](references/fanqie/fanqie-revision.md)，先定问题与范围，再选择不改、小改或请示大改 |
| 扫榜、市场、书名、封面 | [market-research.md](references/publishing/market-research.md)、[publishing-package.md](references/publishing/publishing-package.md)、[cover-typography.md](references/publishing/cover-typography.md) |
| 发布数据与入口诊断 | [performance-feedback.md](references/publishing/performance-feedback.md)、[short-story-information-flow.md](references/fanqie/short-story-information-flow.md) |

题材判断按需读 [genre-routing.md](references/story/genre-routing.md)。追妻追夫、火葬场或旧爱追悔为主承诺时读 [relationship-regret.md](references/story/relationship-regret.md)，不因出现前任就套用。

番茄短故事的筹备与编辑还须按 [fanqie-signing-quality.md](references/fanqie/fanqie-signing-quality.md)、[fanqie-character-craft.md](references/fanqie/fanqie-character-craft.md) 核对职责；长篇按番茄投稿时同样使用。面向番茄投稿时，新建、定名、短故事第一节和长篇前三章读 [fanqie-new-book.md](references/fanqie/fanqie-new-book.md)；入口设计再读short-story-information-flow。将选定的近期目标与必要条件交给写手，不把整份课堂检查表放进正文任务。

## 编辑与交付边界

自然化只修有原文证据和读者代价的问题。保留必要心理、背景与叙述口气；允许原稿检查通过。语言改写记录前后字数，低于改前90%时复核有效内容是否损失；比例不决定采用或恢复，误删才从原稿恢复。朱雀逐段标红时冻结未标红段；作者确认当前版本后停止自然化循环。

正式入库的新写或修改正文须执行 `repetition_audit.py`、语言扫描、自然度审稿、编辑与读者模拟；正式报告绑定最终正文哈希。试写和修改候选按轻流程检查，采用入库时再完成全套门禁，不能把候选称为已提交稿。局部修改只给修订者相关原段、必要前后文、具体问题和范围，最多一次自动定向修订后重审，仍有阻断则报告。按task-workflows执行staging与 `commit_chapter.py`，不绕过正史、备份和提交校验。

面向作者以正文为主，简报篇幅、必要的实际变化和未解决事项。没有发生的成长、收益或情绪转折无需逐项报告；校验问题区分阻断与警告，不展示内部长清单。

长篇与短中篇的切片原稿和尾稿按 [operations.md](references/workflow/operations.md) 保存在项目内；恢复时优先接续工作尾稿。前章审稿有改动时核对接续，尾稿不提前进入正史。正文章节只写 `chapters/第NNNN章-标题.txt`，用纯文本，不加 Markdown 标题，不生成章节 `.md`。长篇与短中篇按已提交章节交付，不生成合成稿。只有番茄短故事在标记 `complete` 且项目校验通过后，才用 `merge_chapters.py` 生成 `{书名}-合成稿.txt`。
