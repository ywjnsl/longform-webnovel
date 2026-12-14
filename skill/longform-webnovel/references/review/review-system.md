# 章节审稿与提交门禁

## 目的

`novella` 短中篇正式入库时同样逐章执行本文件的检查、按问题定向改稿和提交门禁；试写及未采用候选走轻流程。阶段转折按实际发生判断，不要求每章收束或机械安排 3/5 章高潮。完结细则见 [novella.md](../workflow/novella.md)。

每章在正式提交前完成五种互补检查：确定性重复审计、语言风险扫描、网文自然度审稿、编辑诊断、目标读者体验模拟。扫描只发现值得复核的模式，不能判断作者身份，也不能输出“AI 概率”。项目已确认正文和 `canon/style-profile.md` 始终是声音基线。

网文自然度审稿按 [webnovel-naturalness-review.md](webnovel-naturalness-review.md) 执行。它对所有正式入库的新写或修改过的章节强制生效，不因 lint 无 finding、普通审稿已通过、作者要求停止润色或正文只改一句而省略。

## 审稿方式与证据边界

试写、审读与修改候选按 [task-workflows.md](../workflow/task-workflows.md) 的轻流程处理。采用入库时才执行本文件的完整门禁；正式正文即使只改一句，也须让所有报告重新绑定最终版本。

有可用且获准使用的独立上下文时，可以让自然度、编辑与读者视角分别读取正文、必要正史和风格档案，不传先前审稿结论。独立上下文降低相互锚定，仍不等同真实读者或外部编辑。

在同一会话完成时，明确称为“同会话多视角复核”：依次检查自然度、因果与结构、阅读体验。角色切换不会清除已知信息，不能声称实现上下文隔离或独立投票。审稿方式记入现有 session 或过程记录，不新增必填 JSON 字段。读者视角只报告体验，编辑负责诊断与修改建议。

- 编辑检查：读者承诺、因果、结构、人物、声音、连续性、行文执行。番茄短故事的 `character` 还要覆盖人设漂移、无代价胜利、情绪硬喊、新人难认；细则见 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md)。
- 自然度审稿：回声重复、副词过密、工整修辞、机械节拍、解释过满、纠正式骨架、对白播设定、人物同声、因果过度装配、通用反应和主题封口。
- 读者模拟：以具体目标读者 persona 记录逐点反应、继续阅读意愿、好奇与卡顿位置。作者看不出章节问题时，冷读者至少能回答：他叫什么、他想干什么、他正在做什么；答不上来记入入口或本章目标问题。细则见 [fanqie-revision.md](../fanqie/fanqie-revision.md)。
- 三者可以意见不同。保留分歧，不用平均分消解它。

涉及关系、成长、集体行动或阶段转换时，编辑按 [narrative-continuity.md](../writing/narrative-continuity.md) 检查前事与当前感受、选择的联系，必要时查角色状态指向的更早正文。区分个人战果、任务结果与其他人的后果，区分加入组织与获得信任；不要求每章都有牺牲、成长或情绪反转。断点写入现有 `character`、`causality` 或 `continuity` finding，引用正文说明读者为何无法相信当前反应；没有实质问题不新增 finding 或门禁。`serial` 在阶段审查或下一事件已有文本时核对大兑现的实际结果与它是否改变后续选择；`novella` 在阶段审查与终审时倒查中段如何支撑最终选择、主要副线如何影响或闭合，不把未写事件判成缺失，也不加审稿字段。直接心理与旁白评论先按已确认的叙述权限和功能判断，不以出现总结句为自动失败。

## 执行顺序

进入下列正式审稿前，完成 [prose-naturalization.md](../writing/prose-naturalization.md) 的“正式入库前的自然度检查与定向改稿”：先检查初稿结构，按原授权处理有证据的问题并留存版本，再定位证据簇与具体读者代价；问题成立时才保存改稿基线、冻结事实并做一轮局部改写。按同一阅读问题逐处选择原段或候选，核验事实、阅读连贯性及原有声音，保存采用或恢复的依据。无问题直接保留原稿，不为留下修改痕迹强行改句。该前置阶段仅适用于正式入库的新写正文和授权修订；作者明确停止润色时不再改写，但正式审稿仍执行。审稿只读取最终正文，过程记录不代替审稿结论。

1. 运行 `chapter_metrics.py`。
2. 对每个新写或修改过的章节运行确定性重复审计。番茄短故事比较全部较早已提交分节；长篇默认比较最近 5 章：

```bash
python3 <skill-dir>/scripts/repetition_audit.py <章节文件> \
  --project <项目目录> \
  --output <staging>/reviews/第NNNN章-repetition.json
```

3. 用最近 2–5 章已确认正文作为可选基线，运行：

```bash
python3 <skill-dir>/scripts/prose_lint.py <章节文件> \
  --baseline <已确认章节> \
  --output <staging>/reviews/第NNNN章-lint.json
```

4. 依据 [webnovel-naturalness-review.md](webnovel-naturalness-review.md)，按上述实际审稿方式完成自然度审稿，再依次完成编辑诊断与读者模拟，统一写入 `第NNNN章-review.json`。涉及证据缺口、人物记错或后置揭示时，另查前文旁白与正史是否已把该事实提前写死，并确认早期争议与后期兑现之间存在可追溯的因果。
5. 优先修因果、人物和结构，再处理行文。普通警告不要求机械修改；自然度修订只改有逐字证据的段落，不能把全文重新生成成另一套统一腔调。
6. 每轮最多自动修订一次；正文变化后必须重跑指标、重复审计、语言扫描、自然度审稿、编辑诊断和读者模拟，因为旧哈希、finding ID、例外和证据已经失效。执行过自然度修改时，在最终报告保存修改前哈希和处理类别；最终 finding 只引用修改后正文仍存在的逐字证据。
7. 重复报告中每个仍保留的 exact/near finding 都必须在 `naturalness.repetitionExceptions` 中按 finding ID 和最终正文哈希记录具体编辑理由，否则阻断提交。自然度 `needs-revision`、自然度或编辑未解决的 `high` 问题、编辑 `blocked`、读者 `drop-risk` 或 `stop` 也会阻断提交。若作者明确接受自然度风险，先把确认写入 `state/decisions.json`，其中 `kind` 为 `naturalness-exception`，并绑定具体 `chapter` 与最终正文 `reviewedTextSha256`；再使用 `author-approved` 和对应 `decisionId`。

长篇或短中篇已有下一片尾稿时，本片修改还需核对接续影响。本片正式提交后、下一片续写前，按 [operations.md](../workflow/operations.md) 检查保存点；前章与工作尾稿版本不一致时，先读相关改动、最终结尾和尾稿原段，只修受影响的接续，再记录核对。该步骤不重切已审稿章节，也不把尾稿提前并入本章审稿或正史。

番茄短故事开篇在第 2 步后另运行 `opening_audit.py --window 200`。目标读者先只看脚本截出的前 200 字，复述谁和谁对着、会失去什么，并指出前三行有没有看点、哪句想滑走；再读到约 400 字，确认主角已经选择或拒绝。编辑核对这两段，以及开篇花活是否进入主线。前 200 字还没有冲突、风险只有抽象情绪、约 400 字仍无主动选择，或下一问无法由后文回答时，至少记为 `high` 入口问题并阻断提交，修订后重新生成窗口。长篇仍用 `--window 300`。脚本指标本身不形成通过或阻断结论。细则见 [fanqie-new-book.md](../fanqie/fanqie-new-book.md)。

番茄短故事的写节审稿与最后一节全文终审，按 [篇幅模式](../workflow/length-modes.md) 与 [短故事写法](../writing/short-story-craft.md) 核对已到与已过的结构锚点；不把尚未写到的回报当成缺失。读者视角按[短故事写法](../writing/short-story-craft.md) 做三处冷读：第一次觉得值了、第一次想跳读、高潮后谁不能照旧。引用实际读到的结果，不卡就不强填，未读到记“未到”，不拿大纲当正文。编辑回到原文核对试读小兑现是否区别于终局、反转后旧路是否变了、终局因果是否成立、人物及关系是否落地；目标不少于 15000 字须核对另一次兑现。到点却只有揭露或喊话、重复拉扯已造成弃读、或主承诺未交付，引用正文和读者代价，按现有 `promise`、`structure` 或 `padding` 等维度记录；结构问题成立时标记 `needs-revision`，不因字数窗口、对白比例、没写公开改口或没用某种道具判阻断。规则反噬型另验先前建立的利益依赖有没有产生可见后果。人物选择、情绪表达、对白区分与胜利代价按 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md)，机械扩写和收口按 [fanqie-signing-quality.md](../fanqie/fanqie-signing-quality.md)。第一节与长篇前三章另按 [fanqie-new-book.md](../fanqie/fanqie-new-book.md) 检查设定微创新、首屏看点和无效开篇花活。写章还要按 [fanqie-consistency.md](../fanqie/fanqie-consistency.md) 检查战力/金钱/规则前后一致、时空不瞬移、不为爽点降智。最后一节终审：核对单一主承诺是否兑现、主要线索是否闭合、关键铺垫是否回收、配角选择是否产生后果、结局是否同时具备因果必然性与初读意外感；结尾既不能在矛盾解决后继续替读者概括主题，也不能把最后一场已起手的动作切成半句。对于后文保留未知或纠正主角判断的事实，从揭示点回查首次陈述：前文只能确认当时可知的路径和结果，不能由叙述者提前给出与后文疑点冲突的确定答案。这里的外部读者视角不是把正文改成第三人称，而是暂时放下作者身份，按普通读者顺序通读全文。开放结尾只允许保留作者已确认的余韵，不能遗漏已经写过的冲突在连爆里的处理；去除总结句也不能牺牲结局因果。

若采用规则反噬型现实爽文，编辑还要核对让步、反咬、合法退出和依赖链是否逐步出现；对方的最终损失必须由其先前享受的资源、客户、租户、信誉或便利传导而来，不能只靠作者宣判或凭空降罚。


终审必须写入 `reviews/final-review.json`，并绑定按章节顺序计算的全文 SHA-256。最小结构如下：

```json
{
  "schemaVersion": 1,
  "storyMode": "fanqie-short-story",
  "reviewedThroughChapter": 5,
  "reviewedTextSha256": "章节文件名和正文按章顺序计算的 SHA-256",
  "perspective": "external-reader",
  "editorStatus": "pass",
  "readerStatus": "engaged",
  "completionIntent": "complete",
  "checks": {
    "promise": "pass",
    "causality": "pass",
    "continuity": "pass",
    "setupPayoff": "pass",
    "characterConsequences": "pass",
    "titleResonance": "pass",
    "endingBoundary": "pass"
  },
  "resolution": "具体说明通读后如何处理问题"
}
```

只有全部 `checks` 为 `pass`、哈希覆盖所有已提交章节且 `completionIntent` 为 `complete` 时，才可把 `shortStory.status` 改为 `complete`。

终审哈希用校验器的 `chapter_bundle_digest`，不是把全文拼接后直接哈希。算法：从第 1 章到 `lastCommittedChapter` 按章号升序，每章先写入 UTF-8 字节 `chapter:NNNN:文件名\n`（章号四位补零，文件名含 `.txt`），紧接着写入该章文件的原始字节（`read_bytes()`，不做任何规范化），逐章累进 SHA-256。缺号章跳过。改过任何一章正文、章名或章数后必须重算。短故事最后一节与绑定全书的终审、`shortStory.status = complete` 一同暂存并提交；若最后一节已经入库，可用正式修订事务完成终审。

`novella` 复用以上全文终审结构，`storyMode` 改为 `novella`，并在 `checks` 增加 `subplots`（副线闭合）、`characterDestinations`（人物归宿）及 `lengthContract`（篇幅合同）三项。通过后更新 `finiteStory.status`，与最后一章一起暂存终审。章数不作为完结配额；明确字数下限、线程闭合和最后一章的结局级 `major` 回报仍须满足。

## 审稿文件

`reviews/第NNNN章-review.json` 使用以下结构：

```json
{
  "schemaVersion": 1,
  "chapter": 16,
  "reviewedTextSha256": "正文 UTF-8 字节的 SHA-256",
  "naturalness": {
    "status": "pass",
    "diagnosis": "未发现影响沉浸的自然度问题簇。",
    "reviewedTextSha256": "正文 UTF-8 字节的 SHA-256",
    "findings": [],
    "repetitionExceptions": [],
    "revision": {
      "action": "not-needed",
      "notes": "没有证据支持额外修改。"
    }
  },
  "externalNaturalness": {
    "provider": "zhuque",
    "checkedAt": "送检时间",
    "reviewedTextSha256": "送检正文 SHA-256",
    "overallSignal": "原报告总体信号",
    "sourceArtifacts": ["reviews/evidence/截图.png"],
    "flaggedPassages": []
  },
  "editor": {
    "status": "pass-with-notes",
    "diagnosis": "本章的主要判断",
    "strengths": ["已经有效的部分"],
    "findings": [
      {
        "priority": "medium",
        "dimension": "causality",
        "evidence": "正文中的逐字片段",
        "readerCost": "对读者造成的具体代价",
        "direction": "修订方向，不代写整段",
        "resolved": true
      }
    ]
  },
  "reader": {
    "status": "engaged",
    "persona": "本次模拟的具体目标读者",
    "completionIntent": "continue",
    "moments": [
      {
        "evidence": "正文中的逐字片段",
        "reaction": "此处实际产生的反应",
        "channel": "curiosity",
        "valence": "positive"
      }
    ],
    "openQuestions": ["读者自然带走的问题"]
  },
  "resolution": {
    "action": "revised",
    "notes": "如何处理审稿结果"
  }
}
```

枚举值：

- 自然度状态：`pass`、`pass-with-notes`、`needs-revision`。
- 自然度类别：`echo-repetition`、`modifier-overuse`、`rhetorical-symmetry`、`cadence-packaging`、`over-explanation`、`corrective-syntax`、`expository-dialogue`、`same-voice`、`over-engineered-causality`、`generic-reaction`、`theme-closure`、`padding-expansion`、`truncated-ending`。
- 自然度处理：`not-needed`、`revised`、`author-approved`。`revised` 必须记录与最终哈希不同的 `beforeTextSha256` 和非空 `changedCategories`；`author-approved` 必须关联已确认的 `naturalness-exception` 决策，该决策的 `chapter` 和 `reviewedTextSha256` 必须与本次最终正文一致。
- 编辑状态：`pass`、`pass-with-notes`、`blocked`。
- 优先级：`high`、`medium`、`low`。
- 编辑维度：`promise`、`causality`、`structure`、`character`、`voice`、`continuity`、`line`、`originality`、`padding`、`ending`。`character` 在番茄短故事中至少覆盖：选择能否从角色卡解释、重要胜利有无真实代价、情绪表达是否可信且符合声音、对白能否辨认说话人。`continuity` 至少覆盖战力/金钱/规则是否对上法则库、时间地点是否接上时间线、有没有为爽点降智；细则见 [fanqie-consistency.md](../fanqie/fanqie-consistency.md)。
- 读者状态：`engaged`、`mixed`、`drop-risk`；完成意愿：`continue`、`uncertain`、`stop`。
- 体验通道：`transportation`、`aesthetic`、`social`、`curiosity`、`flow`；倾向：`positive`、`negative`、`mixed`。
- 处理结果：`accepted`、`revised`、`author-approved`。最后一种还需 `decisionId`。

所有 `evidence` 必须是当前最终章节正文的逐字子串。不要把概括、推测、修改前已删除的句子或改写后的句子伪装成证据。`externalNaturalness` 是作者提供朱雀逐段报告时的可选顶层对象；过期哈希、缺失截图和无法对应正文的标红只告警，不替代内部审稿，也不按总体百分比自动触发修订。逐段 `action` 只允许 `kept`、`revised`、`deleted`、`rejected`：`revised` 指就地改写，`deleted` 指删段，禁止理解成扩写。

### 外部报告与最终审稿的版本边界

导入和复测流程见 [prose-naturalization.md](../writing/prose-naturalization.md) 的“朱雀分段报告的使用”。PDF 可以替代截图作为 `sourceArtifacts`，路径仍须在 `reviews/evidence/`。`checkedAt` 记录可核实的检测时间；仅有打印时间时明确标注“报告显示时间，检测时间未知”。`overallSignal` 保留原报告的指标名与值，不由本地扫描生成。

`externalNaturalness.reviewedTextSha256` 始终属于实际送检版本，不改成新正文哈希来消除告警。正文已改而尚未复测时，保留旧哈希及其版本不一致告警，并在过程记录注明未复测；找不到送检原稿时只保存外部过程记录，不编造该对象。`flaggedPassages[].text` 仍需是最终正文逐字子串；被删除的原句、旧版摘文与跨版映射放到过程记录，不能为填 `deleted` 动作把旧句塞进最终证据。

过程记录最少包含：

| 项目 | 记录要求 |
|---|---|
| 报告来源 | 原始文件相对路径、SHA-256、报告编号、显示时间及时间类型 |
| 送检版本 | 原稿路径、SHA-256、核对方式；无法核实则写未知 |
| 分段索引 | 原片段编号、页码、原标签与 AIGC 值、首尾锚点、原稿段落范围 |
| 编辑决定 | 逐字原句、具体阅读代价、保留/就地改写/删除及理由；没有问题也记录保留 |
| 改后核验 | 新正文 SHA-256、改前/改后有效字数与变化比例、字数变化与有效内容复核结论、因果与事实核对、情绪回报 |
| 复测对照 | 新报告与送检版本、片段对齐依据、可比范围、原始结果、阅读结论；无报告写未复测 |

过程记录用于人工复核，目前项目校验器只检查既有 `externalNaturalness` 字段、路径和版本告警，不校验分段值、报告哈希或跨版对齐。不要声称这些扩展记录已被脚本验证。

## 语言风险解释

`repetition_audit.py` 对长句逐字重复和高相似复述提供哈希绑定证据。`prose_lint.py` 检查高频通用微动作、解释连接词、上帝预告、对白标签密度、经典三段式、破折号揭晓链、比喻密度、总结式收尾、副词簇、工整修辞、机械三拍、过于整齐的句段节奏、长短语重复和相对项目基线的漂移。命中只表示“值得编辑检查”：悬疑复沓、刻意排比、角色口癖、古风里偶尔的「道」和场景节奏都可能是合理原因。外壳清单与保留边界见 [prose-naturalization.md](../writing/prose-naturalization.md)。

纠正式句型或重复句首只有成组出现才报告。编辑必须回到上下文判断它们是在塑造人物、制造节奏，还是反复替读者校正结论。人物对白中的自然口癖、法庭质询和刻意复沓可以保留。

不得单凭词表、句长或扫描结果删除项目声音，也不得一刀切删除副词、强加迟疑或无功能细节、追求更大的句长方差。不得把结果表述为抄袭、机器生成或作者身份鉴定。
