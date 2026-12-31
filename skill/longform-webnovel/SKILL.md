---
name: longform-webnovel
description: 创建、规划、续写和修订中文长篇网文、短中篇及番茄短故事。支持扫榜找素材、筛选短故事脑洞、设计情绪回报、书名封面和发布数据复盘，以及原创再创作、人物与群像、个人声音、自然化改稿、跨会话正史和编辑审稿。不用于洗稿、逐段同义改写或规避内容检测。
---

# 长期网文连载

按当前任务和阶段加载资料。**让故事从已经发生的事里长出来。** 先顺着人物的处境和这个世界的规则想下去。奇幻设定改变了什么，就让它的影响发生；没改变的地方，生活仍有自己的道理。若人物照自己的心思行动就会打乱原计划，可以改掉暂拟的情节甚至结局。教程里的方法不必每场都用。

## 先选工作范围

- **试写、审读或局部修改候选**：直接使用用户材料和必要前后文，按 [task-workflows.md](references/workflow/task-workflows.md) 的轻流程交付。不要求先建项目、定书名或做封面；候选不进入正史。
- **正式入库**：新章或修订稿写入正式项目时，执行角色与正史核对、完整审稿和提交事务。未完成的发布包装可以保留 `unconfirmed`，不能伪造检索或作者确认。
- **发布准备**：用户要定名、封面或投稿包时，再完成对应包装。仅请求其中一项就交付该项；发布前核对整套包装与正文是否一致。

任务已明确授权的选择直接沿用，不因切换流程重复询问。具体写法优先服从作者确认的声音、叙述权限和当前场景；参考中的方法不自动成为全书禁令。

**写作指导分层使用**：作者明确要求、项目正史与交付约束是硬边界；创作原则用于判断，不是逐项验收表；具体技巧按当前问题按需读取。不要把一次改写有效的解法推广成每篇规则，也不要为了证明遵循 Skill 而强加悬念、反转、人物缺点、反派苦衷、成长、温情或物件回扣。若正文没有可指出的读者代价，允许保留。对较弱模型，优先给短而直接的任务目标和必要边界；不要用层层检查表替代写作，详细诊断留在写后审读。

审读或涉及正文的复盘先[顺读，再回查](references/review/story-read.md)，其余准备放在阅读记录之后。只统计账号数据时不要求原稿，也不由数字推断具体文字问题。长篇沿用[正文初读](references/review/review-system.md#长篇初读)。

**旧稿先审后改**：按[旧稿审查范围](references/review/story-read.md#旧稿审查范围)区分定向修改、全面审稿和深度审改。全面审查先读完约定范围，再决定改哪里。读者能自己发现的，不替他讲破；修好一处不代表其余都审过。

**经验读写**：新作策划、试写、续写、改稿和复盘都先读[共享创作经验](references/writing/shared-experience.md)的使用边界与作者偏好，按问题选读笔记。涉及旧稿时放在正文初读之后、动笔之前。工作区若有 `创作稿/创作经验.md` 再核对私人偏好，接续时按需看本作同版 `复盘.md`。同一会话连续写同一作品且资料未变可沿用；换会话或资料变化时重读。经验可以一条不用，不能覆盖本作事实、作者决定和既有声音，也不替代逐章前情回查。

改写对读、作者反馈、扫榜拆书或发布复盘有新发现时，按[经验回写](references/publishing/performance-feedback.md#每次复盘后怎样更新共享经验)区分可共享的写法与私人假设。没有新发现不写，不给作者增加逐章汇报。

## 番茄短故事：按任务进入

- **扫榜、找素材**：按[短故事取样](references/publishing/market-research.md#短故事)区分授权后台、公开样本与素材来源。只问市场就止于分析；要灵感再进入筛选。未要求扫榜的普通创作不强制联网。
- **给灵感或自主选题**：先核对本次偏好和可用旧作，按[商业选题](references/story/short-story-ideation.md)比较候选，推演开场之后的选择与后果，再交付所需数量。作者指定脑洞时直接沿用，不重选、不擅改结局。
- **构思与审稿**：按[类型与情绪回报](references/story/short-story-emotion.md)找本篇最值得等的场面。写手只带走人物处境与已确认的约束；写后顺读，再核对[标题与追读](references/fanqie/short-story-information-flow.md#从点击到继续读)和[交稿复核](references/review/story-read.md#短故事交稿复核)。换标题也须重新对读。
- **低展示或发布复盘**：先看[账号与单篇分流](references/publishing/performance-feedback.md#账号复盘)，只把有证据的观察用于下一轮测试。账号数据、偏好与作品记录留在工作区，不写进共享规则。

## 长篇前情检索

正式长篇从第2章起，每次续写按 [前情回查](references/workflow/story-memory.md) 先运行 `scripts/story_memory.py prepare --project <项目目录>`。先回读前章断点和最近3至5章完整正文（默认5章，已有不足时全读），再对照前情资料、关联旧章原文及规则。写作者用 `confirm` 留下实际回查的引文和具体接续判断，变更资料后重新回读。首章、原号修订与其他篇幅模式沿用本来的流程。无须作者代查或逐章确认。

## 写作底线

长篇和短中篇用 `content_char_count` 计有效字。普通连续稿达到 `targetChapterChars`（默认2500）才可切，取前后100字内完整句段，切片后保存原稿、前片和尾稿，审完再测定稿，默认低于2400字拒绝入库。`--final` 不豁免短稿。确为卷末或全书收尾，切片和保存两步都须提供 `--ending volume` 或 `--ending book` 及 `--closing-reason` 的实际原因。按项目运行 `prose_lint.py`、`repetition_audit.py --project`，禁止手填。批量写作逐片同检。

- **不得凑字数**：不足就继续写人物正在做的事，不补语气词、孤字或重复收尾。切前读原稿，切后分别看前片和工作尾稿，碎行不准带入下一章。定稿后按[接缝复核](references/workflow/task-workflows.md#接缝复核)并读前章末与本章首各300有效字，用两处引文和具体判断确认。工具能拦文本残片，不能代替判断剧情是否接得上。
- 尊重作者确认的故事合同、篇幅模式、人物选择、叙述权限与个人声音。参考作品只提炼可迁移手法，不搬专名、剧情链或标志性表达。
- `serial` 与 `novella` 以事件为写作单位：先明确接下去发生的这一件事，连续写并实测字数，到约2500个有效字在已写文本中切下一章。2500是切分阈值，不是“写一章约2500字”的创作目标；不预分每章的剧情、拍数或收尾。切点可以在同一场面中途，下一章从断处接续；标题按切出的内容后定。不把细纲逐条扩写成段落。
- 番茄短故事[整篇交付](references/workflow/length-modes.md)最低 8000 个有效字，默认不定总长。按故事需要写到主线完整，作者另定的篇幅要求照办；长篇按卷规划，[大兑现后从它改变的局面接着写](references/story/continuation-engine.md)；短中篇按 [全书终点与阶段](references/workflow/novella.md) 倒查中段和副线。
- 角色是项目内 `cast/{id}/` skill。筹备先对齐正史、角色意图与法则裁定；正文之后才抽取事实更新状态，计划与推断不能提前写成正史。
- 允许人物没想明白、感受矛盾、关系暂不变化。推进可以跨章落定，不为每场补成长、误判、损失、回报或主题总结。
- 规则交涉与职业场面保留会改变人物选择的细节，叙述重心由题材和故事合同决定。
- 正文对白用中文双引号“”。不要用直角引号「」『』。话里再套一句，用单引号‘’。单据、公告和照念出来的原句同样用双引号。
- **标点分流**（本地交稿约定，不是平台明令禁用）：面向番茄投稿时，省略号 `……` 与破折号 `——` 一律清零，包括对白被打断、高潮长句和单处停顿，改用句号、逗号、下一拍动作或直接截断对白；其他平台沿用各参考里“按人物声音和局部节奏保留”的规则。这条优先级高于 `chapter-craft.md`、`writer-context.md` 与 `prose-naturalization.md` 中所有允许保留破折号或省略号的例外。面向番茄的正文在交稿前必须做一次全文标点清零自检。
- 叙述、心理、场景和对白都能让故事成立。先顺读，确有阅读损失再选改法，不按词表、句长或检测分数塑造文风。正文阶段按 [writer-context.md](references/writing/writer-context.md) 核对接续、叙述声音和实际阅读问题；定向改稿按 [prose-naturalization.md](references/writing/prose-naturalization.md)。对白像在递话、同声或像在对条款，按任务表「对白」那一行：写手只用 [dialogue-craft.md](references/writing/dialogue-craft.md)。
- **番茄短故事**先读[动笔这一节](references/writing/short-story-craft.md#从最想讲的那一刻动笔)。写手接着人物的处境往下讲，保留作者约定和必要前因；读者反应、节奏和收口留给写后通读。开篇前几百字连续写，不加节号；这一段写完、场面一转，才用独占一行的 `N、` 分节。
- 重大方向与既有正史修订按 [approval-policy.md](references/workflow/approval-policy.md) 判断，其余在已授权范围自主完成。

## 按阶段使用

下表用于正式入库。轻流程只取当前任务需要的材料和检查，不预先完成全部阶段。

| 阶段 | 读取与产出 | 交接边界 |
| --- | --- | --- |
| 筹备 | 对齐项目状态、当前事件与角色；按任务选下面的参考；写明接续点及事件完成条件 | 把抽象机制转成当前事实、人物诉求与具体限制；沿用现有合同和四句前卡，不增加必填卡片 |
| 正文 | **先读 [writer-context.md](references/writing/writer-context.md)**，再读其中要求的相关正文和声音依据 | 写手使用当前事件需要的材料；不接收整份教程、评分表或长篇修订记录，不把意图JSON逐句翻译成台词 |
| 编辑与提交 | 先留本轮正文的阅读反应，再读 [chapter-polisher.md](references/review/chapter-polisher.md)，再读 [prose-naturalization.md](references/writing/prose-naturalization.md)、[webnovel-naturalness-review.md](references/review/webnovel-naturalness-review.md)、[review-system.md](references/review/review-system.md)；按 [task-workflows.md](references/workflow/task-workflows.md) 提交 | 必须检查新写或修改的正文；只因具体问题改文，保留有效原段，再从最终正文更新正史 |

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
| 长篇世界观、地域、势力、社会生活与隐藏真相 | [世界观与演化](references/story/worldbuilding.md)；接手旧稿按需[回溯补录](references/story/worldbuilding.md#旧稿世界观回溯)，重访旧地、跨时或换卷时[回查前情](references/workflow/story-memory.md)，不逐章推演整个世界 |
| 战力、合作、利益与误判诊断 | [conflict-and-inference.md](references/writing/conflict-and-inference.md)、[fanqie-consistency.md](references/fanqie/fanqie-consistency.md) |
| 场面只剩台词报进展、动作像点缀，或空间与过程难懂 | 按需看[场景观察与自然叙事](references/writing/scene-craft.md#场景观察与自然叙事)；其他正文问题按 [chapter-craft.md](references/writing/chapter-craft.md) 选节 |
| 对白只为过渡剧情、人物同声、像在对条款、语体错位，或要成段改对白 | 写手读 [dialogue-craft.md](references/writing/dialogue-craft.md)，按症状只改眼前几句。编辑在润色节点确认问题成立且需成段改写后，走 [dialogue-rewrite-pipeline.md](references/review/dialogue-rewrite-pipeline.md)；`scripts/dialogue_audit.py <正文> --baseline <改前稿>` 用于第⑤步与第①步基线比较。`knowledge/` 不参与这几步 |
| 选文风、参考作者、提炼写法 | [style-system.md](references/writing/style-system.md)；建立个人声音或诊断AI味读prose-naturalization，不以检测分数决定文笔 |
| 仿写、参考故事再创作 | [reference-adaptation.md](references/publishing/reference-adaptation.md)，使用 `reference_guard.py` 与 `story_overlap.py` 核查复用风险 |
| 修订旧稿、自检或改乱了 | [fanqie-revision.md](references/fanqie/fanqie-revision.md)，按阅读损失决定保留、局改、重写场景或请示重构 |
| 短故事分类、标签或投稿简介 | 依据当前稿件，按[短故事交稿信息](references/publishing/publishing-package.md#短故事交稿信息)只答所问 |
| 扫榜、市场、书名、封面 | [market-research.md](references/publishing/market-research.md)、[publishing-package.md](references/publishing/publishing-package.md)、[cover-typography.md](references/publishing/cover-typography.md) |
| 发布数据与入口诊断 | [performance-feedback.md](references/publishing/performance-feedback.md)、[short-story-information-flow.md](references/fanqie/short-story-information-flow.md) |

题材判断按需读 [genre-routing.md](references/story/genre-routing.md)。追妻追夫、火葬场或旧爱追悔为主承诺时读 [relationship-regret.md](references/story/relationship-regret.md)，不因出现前任就套用。

投番茄的长篇、短故事等在选题和交稿时按[平台发布与内容边界](references/fanqie/fanqie-content-compliance.md)核对相关风险，区别于以下质量建议。

番茄短故事在写后顺读再用 [签约质量](references/fanqie/fanqie-signing-quality.md)、[人物刻画](references/fanqie/fanqie-character-craft.md) 和 [新书入口](references/fanqie/fanqie-new-book.md) 复核。专门做选题、定名或入口设计时可提前查相关小节，信息流入口再读 short-story-information-flow。长篇投番茄仍在筹备、前三章及编辑时核对相应要求。质量建议不作为写手的逐场任务。

## 编辑与交付边界

**长篇连载**：大兑现或阶段收束时按[长篇阶段回看](references/review/review-system.md#长篇阶段回看)连读这段事件，区分自然转向与无意丢失原有吸引力。跨过较长篇幅或出现中期疲软时，合并做[长跨度复盘](references/review/review-system.md#长跨度复盘)，不按字数停笔。久未登场的配角回来时检查他自己的处境。

**番茄短故事整篇交付**（含独立正稿）：构思前按[短故事避重](references/workflow/task-workflows.md#短故事避重)核对可用旧作。写时服从人物，审时放下创作意图。交付前必须对最终全文执行[短故事交稿复核](references/review/story-read.md#短故事交稿复核)，先实际顺读，再反查人物关系、事实和收尾，最后核对交付文件。独立整篇交稿用 `--delivery` 核对读前版本。轻流程省管理文件，不省通读；格式与版本通过不能替代对主线结果的核实。局部试写、只看构思不要求全文。

番茄短故事整篇交稿默认给完整正文文件，并在正文外附[短故事交稿信息](references/publishing/publishing-package.md#短故事交稿信息)：标题、主分类与备选、推荐标签、一句话卖点、投稿简介和正文有效字数。用户只要正文时省略附加信息。

自然化只修有原文证据和读者代价的问题。保留必要心理、背景与叙述口气；允许原稿检查通过。语言改写记录前后字数，低于改前90%时复核有效内容是否损失；比例不决定采用或恢复，误删才从原稿恢复。朱雀逐段标红时冻结未标红段；作者确认当前版本后停止自然化循环。

先按[顺读与回查](references/review/story-read.md)分开记录读者感受与编辑判断，正文变过就重读。正式入库的新写或修改正文须执行 `repetition_audit.py`、语言扫描、自然度审稿、编辑与读者模拟；正式报告绑定最终正文哈希。试写和修改候选按轻流程检查，采用入库时再完成全套门禁，不能把候选称为已提交稿。局部修改只给修订者相关原段、必要前后文、具体问题和范围，最多一次自动定向修订后重审，仍有阻断则报告。按task-workflows执行staging与 `commit_chapter.py`，不绕过正史、备份和提交校验。

面向作者以正文为主，简报篇幅、必要的实际变化和未解决事项。没有发生的成长、收益或情绪转折无需逐项报告；校验问题区分阻断与警告，不展示内部长清单。

长篇与短中篇的切片原稿和尾稿按 [operations.md](references/workflow/operations.md) 保存在项目内；恢复时优先接续工作尾稿。前章审稿有改动时核对接续，尾稿不提前进入正史。正文章节只写 `chapters/第NNNN章-标题.txt`，用纯文本，不加 Markdown 标题，不生成章节 `.md`。长篇与短中篇按已提交章节交付，不生成合成稿。只有番茄短故事在标记 `complete` 且项目校验通过后，才用 `merge_chapters.py` 生成 `{书名}-合成稿.txt`。
