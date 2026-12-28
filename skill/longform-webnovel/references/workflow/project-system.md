# 项目系统

## 目录

```text
作品目录/
├── project.json
├── canon/
│   ├── story-contract.md
│   ├── characters.md
│   ├── world.md
│   ├── world/                # 长篇资料过多再拆分，非必需
│   ├── laws.md               # 力量/信息法则，群像裁判只认这里
│   ├── style-profile.md
│   ├── publishing-package.md
│   ├── market-brief.md
│   └── timeline.md
├── planning/
│   ├── series-map.md
│   ├── current-volume.md
│   ├── rolling-outline.md
│   └── current-arc.md        # 未完成弧：目标可跨多章
├── cast/                     # 角色 skill + 情绪状态，按需加载
│   └── {id}/
│       ├── SKILL.md
│       └── state.json
├── contracts/                # 本章未完成合同
├── intents/                  # 角色意图与法则裁判
├── state/
│   ├── story-state.json
│   ├── threads.json
│   ├── rewards.json
│   ├── cast-arcs.json
│   └── decisions.json
├── chapters/                 # 正文章节只放 第NNNN章-标题.txt，不生成章节 Markdown
├── reviews/
├── research/
│   ├── market-snapshots/
│   └── reference-adaptations/
├── performance/
│   ├── snapshots/
│   └── latest-diagnosis.md
└── sessions/
```

## 信息所有权

- `story-contract.md`：作品不能轻易改变的承诺、边界和核心体验。
- `characters.md`：相对稳定的人设、欲望、恐惧、能力边界、语言特征。
- `world.md`：背景、制度、地域和已经成立的后果。长篇按[世界观与演化](../story/worldbuilding.md)区分事实、传闻和幕后设想；必要时再加主题分册，既有项目无需迁移。
- `laws.md`：修炼/力量/信息法则与冲突裁定；群像裁判只认这里，细节见 [ensemble.md](../story/ensemble.md)。
- `style-profile.md`：已确认的语言风格参数、作者手法转译、项目定制和禁用倾向。
- `publishing-package.md`：确认书名、公开检索记录、封面提示词、负面提示词和排版说明。
- `market-brief.md`：可选的公开市场观察、事实、推断、置信度和创作隔离线。
- `timeline.md`：已发生事件的时间顺序，沿用建项的“故事时间、章号、事件、影响”表格；尚未发生的推演不入表。
- `series-map.md`：长篇保存可收束主线与远期选择；短故事保存单一主承诺和结局边界。
- `current-volume.md`：长篇保存当前卷；短故事保存全文有限结构。
- `rolling-outline.md`：长篇保留接下来几个事件与因果顺序，约5–10章只估计工作量；短故事只记还没写完的事和还剩多少字。
- `current-arc.md`：当前未完成弧的目标、估计章窗和还差什么；章不是收束单位。
- `cast/{id}/`：角色稳定人设与隔离情绪状态。主角用 `ensemble.protagonistId`，不要占用 `cast-arcs` 保留 id `protagonist`。
- `story-state.json`：当前章结束时的机器可读快照。
- `threads.json`：主线、支线、悬念、伏笔和承诺的生命周期。
- `rewards.json`：长篇按贯穿线段序保存兑现计划与实际正文证据；短故事按全文结构锚点记录回报，不把3/5段误作章号。
- `cast-arcs.json`：核心/常驻配角的独立目标、弧光阶段、选择证据、转折窗口与关系网络。
- `decisions.json`：重大决策的待确认、已确认和否决记录。
- `reviews/`：每章绑定最终正文哈希的语言风险扫描、网文自然度审稿、编辑诊断和目标读者模拟。
- `research/market-snapshots/`：带日期、来源 URL 和样本窗口的公开市场快照。
- `research/reference-adaptations/`：参考短故事的来源说明、抽象机制卡、必须替换清单和复用检查结果；默认不保存参考全文。
- `performance/snapshots/`：作者提供的发布后原始统计窗口；`latest-diagnosis.md` 只做漏斗定位，不把本地阈值伪装成平台标准。
- `sessions/`：跨会话交接，不替代正史文件。

每个正式提交章必须新增包含 `chapter-NNNN` 的 Markdown 交接文件，例如 `sessions/2026-08-21-chapter-0016.md`。它记录本章已同步的状态和下一会话入口，不保存尚未发生的计划为正史。

## 状态规则

`project.json` 是提交索引。`storyMode` 使用 `serial`、`fanqie-short-story` 或 `novella`；旧项目缺失时按 `serial`。`targetChapterChars` 在长篇与短中篇中是正文切分阈值，不是单章创作目标。`ensemble` 保存群像仿真开关、主角ID、同时上场上限和合同强制起点；探索拍数字段保留兼容，不限定正文拍数或章尾。短故事以 `shortStory` 保存目标总字符数、创作状态和结尾类型，详见 [length-modes.md](length-modes.md)。新建短故事默认保存 `anchorMode: content`。旧合同保留 `plannedSections` 和对应校验。短中篇以 `finiteStory` 保存全书目标、可选最低字数、状态和结尾类型，详见 [novella.md](novella.md)，不设置必须写满的章节数。`lastCommittedChapter` 只能指向正文和状态都已完成的章。`latestDraftChapter` 可以领先，表示存在未提交正文。

短中篇沿用这些目录：`series-map.md` 存全书终点、副线与人物归宿，`current-volume.md` 存全书阶段，`rolling-outline.md` 保留剩余阶段并只细化当前事件。阶段不绑定章号，不执行长篇 3/5 段周期，也不把短故事按分节编号派戏；结局交付才允许完结。完成状态和全文终审的公共检查在有限篇幅模式间共用，旧短故事字段保持兼容。

`chapters/` 里的正文章节只使用 `第NNNN章-标题.txt`。正文是纯文本，不加 Markdown 标题；需要章名时，首行写成 `第NNNN章 标题`。不要再生成章节 `.md`。审稿说明、交接和设定文档仍用 Markdown。

`totalContentChars` 必须等于全部已提交正文的有效字符总数，口径与 `chapter_metrics.py` 一致：忽略 Markdown 标题、首行章名和代码块，中文按字、连续英文或数字按词计数。正式提交后，故事合同、人物、世界、语言风格、当前卷和滚动章纲不得仍残留初始化模板中的“待填写”“待确认”“待规划”。

`project.json.styleProfile` 保存主风格、辅风格、状态和更新时间；它必须与 `canon/style-profile.md` 的选择区一致。预设、自定义手法卡和换风格规则见 [style-system.md](../writing/style-system.md)。

`project.json.publishingPackage` 保存定名、唯一性检查和封面提示词状态。创作期间可保留 `unconfirmed`，校验提示发布包装未完成；整套发布包装完成并确认后才标记 `active`。旧项目迁移可为 `legacy`。完整流程见 [publishing-package.md](../publishing/publishing-package.md)。

`project.json.marketResearch` 保存可选研究状态、截止日期和来源/样本数，必须与 `canon/market-brief.md` 和对应快照一致。`unrequested` 不阻止创作。格式与边界见 [market-research.md](../publishing/market-research.md)。

`project.json.performanceFeedback` 保存最新统计窗口、诊断阶段和快照数。发布数据不是正文提交门槛；只有作者提供数据时才更新，格式和样本边界见 [performance-feedback.md](../publishing/performance-feedback.md)。

`project.json.reviewGate` 保存普通审稿开始强制执行的章号，以及编辑、读者模拟和语言扫描开关。`naturalnessRequired` 在 v7 必须为 `true`，`naturalnessEnforceFromChapter` 保存其独立生效章号。新项目从第 1 章执行；迁移到 v7 的旧项目只从下一未提交章强制自然度审稿，但历史章一经修订也必须补做，不伪造历史报告。完整格式见 [review-system.md](../review/review-system.md)。

`story-state.json` 只保存当前有效状态和最近变化，不复制整部小说。每项重要事实包含来源章号；推测必须标成 `uncertain`，不能伪装成正史。`canon/timeline.md` 只记推动故事的节点（时间/地点跳跃、伤势、钱与关键物变化），不记无信息量的过渡；写章前后按 [fanqie-consistency.md](../fanqie/fanqie-consistency.md) 与法则库核对，避免战力、金钱、规则和人设对不上。

长篇用 `project.json.rewardCadence` 保存贯穿线段序：`smallEvery: 3`、`majorEvery: 5`、`supercycle: 15`。这两个间隔只数贯穿线段，支流不计入，除非该段付的是贯穿线的账。不按文件章号强制第 3 章或第 5 章兑现。短故事保留该字段以兼容项目工具，但不执行这段序，默认按正文记录主回报，比例仅供回读。改变模式或节拍属于故事合同级决定，必须由作者确认。

`rewards.json` 的结构和证据规则见 [reward-system.md](../story/reward-system.md)。长篇按贯穿线段序回看，不按章号分派。默认正文锚点短故事完结只必记 `climax`，其余节点可选；已记的兑现仍核对顺序和原文。

`cast-arcs.json` 不复制人物正史。稳定人设放在 `characters.md`；当前弧光与关系变化按 [supporting-cast.md](../story/supporting-cast.md) 记录。迁移前旧章可标记为未审计，新章必须随章节快照同步。

### 状态 JSON 的枚举硬约束（校验器强校验）

三个状态快照的枚举值写错会被 `validate_project.py` 直接判错，手工构造时按下面的合法集合填写：

- `threads.json`：`kind` 用 `main`/`subplot`/`promise`/`foreshadow`；`status` 用 `open`/`advanced`/`deferred`/`resolved`/`transformed`；`dueWindow` 是整数 `[起, 止]` 且起≤止，活跃线不能缺。字段细则见上文。
- `rewards.json`：`level` 用 `small`/`major`；`status` 用 `planned`/`delivered`/`needs-review`；`rewardType` 用 `power`/`status`/`relationship`/`truth`/`resource`/`revenge`/`emotional`/`escape`/`achievement`/`other`（未完成计划可 `unassigned`）。`small` 至少一项 `stateDeltas`，`major` 至少两项且必须有具体 `cost`。
- `cast-arcs.json`：`tier` 用 `anchor`/`recurring`/`cameo`；`narrativeRole` 用 `ally`/`rival`/`antagonist`/`foil`/`mentor`/`family`/`romantic`/`civilian`/`other`；`status` 用 `active`/`deferred`/`resolved`/`departed`/`dead`；`arcPhase` 用 `none`/`setup`/`pressure`/`choice`/`consequence`/`changed`/`closed`，非 cameo 角色必须有活跃 `arcPhase`。`presence` 的 `state` 用 `onstage`/`offline`，`return` 用 `continues`/`later-volume`/`closed`。

**证据逐字约束**：`rewards.beats[].evidence` 与审稿报告里的 `evidence` 必须是对应章节正文的逐字子串，校验器会在正文里核对。写成概括、加章号标注或用指标字符串替代都会判错。证据取正文里的真实句子。短故事的节号是开篇之后独占一行的 `N、`，证据引文不要把节号行写进去。

`threads.json` 中每条线索至少包含：

- `id`：稳定且唯一；
- `kind`：`main`、`subplot`、`promise`、`foreshadow`；
- `status`：`open`、`advanced`、`deferred`、`resolved`、`transformed`；
- `openedChapter`、`lastAdvancedChapter`；
- `dueWindow`：建议兑现或推进的章号区间；
- `question`：读者等待什么答案；
- `payoff`：预计如何形成回报，可留空但不能永久含糊；
- `history`：重要推进记录。

## 导入旧稿

1. 不直接猜测完整正史。按章节顺序读取已有正文。
2. 先抽取明确事实，再标记矛盾、未知和可能设定。
3. 建立故事合同草案、人物卡、时间线和开放剧情线。长篇复用这次顺读做[旧稿世界观回溯](../story/worldbuilding.md#旧稿世界观回溯)，不另扫一遍。
4. 只有无法从正文确定、影响当前续写且超出授权的问题才交给作者确认。留白可以保留。
5. 生成近景滚动章纲后再续写。

导入旧格式项目或发现缺失 v5 文件时，不手工猜测字段；按 [operations.md](operations.md) 运行迁移脚本。

## 会话恢复

长篇新会话按 [前情回查](story-memory.md) 读取最近3至5章（默认5章）、历史关联段落、故事合同、语言风格、当前卷、滚动章纲、五个状态文件和最新交接记录。遇到旧承诺、能力代价或关系转折，主动查对应原文。
