# 章节审稿与提交门禁

## 目的

`novella` 短中篇正式入库时同样逐章执行本文件的检查、按问题定向改稿和提交门禁；试写及未采用候选走轻流程。阶段转折按实际发生判断，不要求每章收束或机械安排 3/5 章高潮。完结细则见 [novella.md](../workflow/novella.md)。

每章在正式提交前完成五种互补检查：确定性重复审计、语言风险扫描、网文自然度审稿、编辑诊断、目标读者体验模拟。扫描只发现值得复核的模式，不能判断作者身份，也不能输出“AI 概率”。项目已确认正文和 `canon/style-profile.md` 始终是声音基线。

网文自然度审稿按 [webnovel-naturalness-review.md](webnovel-naturalness-review.md) 执行。它对所有正式入库的新写或修改过的章节强制生效，不因 lint 无 finding、普通审稿已通过、作者要求停止润色或正文只改一句而省略。

## 审稿方式与证据边界

试写、审读与修改候选按 [task-workflows.md](../workflow/task-workflows.md) 的轻流程处理。采用入库时才执行本文件的完整门禁；正式正文即使只改一句，也须让所有报告重新绑定最终版本。

有可用且获准使用的独立上下文时，可以让自然度、编辑与读者视角分别读取正文、必要正史和风格档案，不传先前审稿结论。独立上下文降低相互锚定，仍不等同真实读者或外部编辑。

在同一会话完成时，明确称为“同会话多视角复核”：各模式都先按[顺读与回查](story-read.md)留下读者反应，再核自然度、因果与结构。角色切换不会清除已知信息，不能声称实现上下文隔离或独立投票。审稿方式记入现有 session 或过程记录，不新增必填 JSON 字段。读者视角只报告体验，编辑负责诊断与修改建议。

- 编辑检查：读者承诺、因果、结构、人物、声音、连续性、行文执行。番茄短故事的 `character` 还要覆盖人设漂移、无来由的胜利、情绪硬喊、新人难认；细则见 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md)。
- 自然度审稿：回声重复、副词过密、工整修辞、机械节拍、解释过满、纠正式骨架、对白播设定、人物同声、因果过度装配、通用反应和主题封口。
- 读者模拟：以具体目标读者 persona 记录逐点反应、继续阅读意愿、好奇与卡顿位置。作者看不出章节问题时，冷读者至少能回答：他叫什么、他想干什么、他正在做什么；答不上来记入入口或本章目标问题。细则见 [fanqie-revision.md](../fanqie/fanqie-revision.md)。
- 三者可以意见不同。保留分歧，不用平均分消解它。

涉及关系、成长、集体行动或阶段转换时，编辑按 [narrative-continuity.md](../writing/narrative-continuity.md) 检查前事与当前感受、选择的联系，必要时查角色状态指向的更早正文。区分个人战果、任务结果与其他人的后果，区分加入组织与获得信任；不要求每章都有牺牲、成长或情绪反转。断点写入现有 `character`、`causality` 或 `continuity` finding，引用正文说明读者为何无法相信当前反应；没有实质问题不新增 finding 或门禁。`serial` 在阶段审查或下一事件已有文本时核对大兑现的实际结果与它是否改变后续选择；`novella` 在阶段审查与终审时倒查中段如何支撑最终选择、主要副线如何影响或闭合，不把未写事件判成缺失，也不加审稿字段。直接心理与旁白评论先按已确认的叙述权限和功能判断，不以出现总结句为自动失败。

## 长篇阶段回看

仅 `serial`。沿用既有大兑现、阶段收束或作者指定的连读节点，不按切章次数增设审稿。先按下节顺读本段实际正文，跨度大就分段接读，必要时回翻上一次相似事件。只读片段须说明边界；不用逐章通过代替连读，也不要求每次重读全书。

- **最初吸引人的地方现在在哪儿？** 顺读后再对照作者最近确认的故事合同、当前卷安排和早期代表场面。暂离原地点、换了搭档，原有乐趣可能还在；旧承诺已兑现后的自然转向或作者确认的新方向，也不必拉回旧纲。若核心承诺仍悬着，却被一轮轮相似冲突挤掉，对照早期和近期的具体场面说明丢了什么，把必要的接续点留在现有滚动纲。方向不明且涉及重大变更时请作者决定，不强求下一章立刻回主线。
- **是否还想回来。** 读者此前最惦记什么，现在哪个具体变化值得追下去？若逐章都顺、连读却倦，试跳过一件事再接读。指出失去的因果、期待、人物趣味或喘息空间。确有空转才建议删并，不拿正常收束、未到期伏笔当漏写，不给每章强补悬念。
- **是否只换了对手。** 去掉人名、金额和等级，对照两次冲突的起因、可选办法、决定结果的一步和后果。若读者凭上一回就能猜中全过程，且新的代价、关系或乐趣都没有出现，定位重复的那一步。升级、收获、偏爱等熟悉体验本身可以值得等，不强拗反转。
- **老搭档还像老搭档吗。** 若连读几场发现同一个人只剩替主角递话，回看他上次在意什么、已经知道什么。能指出哪句追问让人忘了两人的交情或前情，再按[对白只剩递话](../writing/dialogue-craft.md#对白只剩递话)处理。熟人惯有的接茬、打趣或省话仍有意思就留，不要求关系每次都变。
- **上回的成果还在不在。** 找上次改变能力、声望、资源或信任的那段，再看本次本应受影响的选择。若又从零开始，查正文有没有权限、知情范围、失去资源等依据。没有就让旧成果发挥作用，或提出接续缺口，别为了添难度凭空收回奖励。成功可以只带来便利，不必次次追罚。

只把真正改变下一事件的事实、读者仍在等的事和必要的接续限制交给后续，复用滚动纲与原审稿记录；未发生的推演不写入正史。需要改旧章先按授权边界处理，卷末不自动续写。

## 长篇初读

仅 `serial`。先给书名、已知简介和截至此刻的正文。不要提前解释本来要写什么。新稿直接读，已入库长篇可用 `python scripts/serial_read.py <项目> --through 3`。加 `--limit 300` 只看自起点起最多300个有效字，末尾可能截在句中，不据此判断句。用 `--start 8 --through 9` 读一个连续区间。工具不隔离上下文，不写文件，不替人下判断。

先在已有工作记录留一句实感，定位第一次想跳或愿意等的原句，没发生就照实写。接着读下一场，分开记下后来改变了什么。不要反改初判。正式审稿把对最终版的真实反应放进 `reader.moments`，证据逐字取自本章，跨章出处留在 session。修订后重读，初稿记录不能冒充最终判断。不得预填正向状态，或把规划里的下一件事当作读者自发提问。首读、编辑意见和处置可以相同，分别写清感受、原因和决定。无需凑负面。

创意先看能否再生出一件值得等的事。首章与前三章看许诺和第一次结果。长批次可在约一、二、五、八万字附近或事件收束时连读，邻近的合并，出现疲劳就提前看，不另填表。这些是可选回读点。遇到熟悉的解法，回找上一次原段，即便隔了几十章。若省掉过程，后果与牵挂都没变，试一次跳接。若同一动作让人越来越怕或越来越盼，保留时间。原先做不到的事突然能做，先找第一次例外，别拿后来设定补空白。

例如前一回等末班车，是怕迟到。这回他让空车开走，想让来接他的人多陪一站。连读后仍想看那辆车走，就不因重复删掉。若只换车号已能猜中全过程，可在 `resolution.notes` 建议合并。编辑可以建议继续、局改、重写开头、换卖点、推翻方向、暂停或放弃。重大改动遵守原授权，有弃读风险照实标记，按下文处理。

## 执行顺序

长篇先读切片和相关上文，短中篇和短故事按本次范围顺读。已有同版记录直接沿用。进入下列正式审稿前，完成 [prose-naturalization.md](../writing/prose-naturalization.md) 的“正式入库前的自然度检查与定向改稿”：先检查初稿结构，按原授权处理有证据的问题并留存版本，再定位证据簇与具体读者代价；问题成立时才保存改稿基线、冻结事实并做一轮局部改写。按同一阅读问题逐处选择原段或候选，核验事实、阅读连贯性及原有声音，保存采用或恢复的依据。无问题直接保留原稿，不为留下修改痕迹强行改句。该前置阶段仅适用于正式入库的新写正文和授权修订；作者明确停止润色时不再改写，但正式审稿仍执行。审稿只读取最终正文，过程记录不代替审稿结论。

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

4. 依据 [webnovel-naturalness-review.md](webnovel-naturalness-review.md)，按上述实际审稿方式完成自然度审稿，再完成编辑诊断与读者记录（用此前留存的最终稿反应；有改动先重读并区分版本），统一写入 `第NNNN章-review.json`。对影响选择的疑点和关键结果按[正文回查](story-read.md#从结果倒查事实)核对前提、变化与后果，尤其留意角色知情越界。即便没有字面重复，也要核实疑似空转的两场能否跳接。
5. 优先修因果、人物和结构，再处理行文。普通警告不要求机械修改；自然度修订只改有逐字证据的段落，不能把全文重新生成成另一套统一腔调。
6. 每轮最多自动修订一次；正文变化后必须重跑指标、重复审计、语言扫描、自然度审稿、编辑诊断和读者模拟，因为旧哈希、finding ID、例外和证据已经失效。执行过自然度修改时，在最终报告保存修改前哈希和处理类别；最终 finding 只引用修改后正文仍存在的逐字证据。
7. 重复报告中每个仍保留的 exact/near finding 都必须在 `naturalness.repetitionExceptions` 中按 finding ID 和最终正文哈希记录具体编辑理由，否则阻断提交。自然度 `needs-revision`、自然度或编辑未解决的 `high` 问题、编辑 `blocked`、读者 `drop-risk` 或 `stop` 也会阻断提交。若作者明确接受自然度风险，先把确认写入 `state/decisions.json`，其中 `kind` 为 `naturalness-exception`，并绑定具体 `chapter` 与最终正文 `reviewedTextSha256`；再使用 `author-approved` 和对应 `decisionId`。

长篇或短中篇已有下一片尾稿时，本片修改还需核对接续影响。本片正式提交后、下一片续写前，按 [operations.md](../workflow/operations.md) 检查保存点；前章与工作尾稿版本不一致时，先读相关改动、最终结尾和尾稿原段，只修受影响的接续，再记录核对。该步骤不重切已审稿章节，也不把尾稿提前并入本章审稿或正史。

番茄短故事开篇在第 2 步后另运行 `opening_audit.py --window 200`。先只读前 200 字，看能否说出谁遇到了什么、为什么还想听。再读到约 400 字，看看主角怎样回应、读者在等什么。读者已经被回忆里的偏心、关系里的反常或讲述者的口气带进当下，就不用为凑行数补发难、损失和拒绝。若读完开场仍不知所云、标题承诺迟迟没进入故事或已明显想弃读，引用导致问题的原句，按实际严重度处理。修改后重新截取。长篇仍用 `--window 300`。见 [新书开篇](../fanqie/fanqie-new-book.md)。

番茄短故事的写节审稿与全文终审按 [篇幅模式](../workflow/length-modes.md) 核对已经写到的内容。局部稿未到的结果不判缺失。

- **读者先读正文。** 按 [短故事写法](../writing/short-story-craft.md) 找第一次觉得值了、第一次想跳读、读完还记得什么。沿用 `moments`，能指出舍不得删的口气、闲笔或人物反应就引用，找不到不用凑。比较删改时把下一段一起读，若只快了一点，却把讲述者换成谁都行，就保留原句或只剪重复部分。
- **编辑再查因果。** 试读回报是否独立，中段是否带来新的感受、理解或处境，主回报能否追溯到前文？目标不少于 15000 字还要核对另一次回报。反击要查实际得失，释疑要查线索，关系故事要查两人的选择。人物非最优的决定能从当时的处境和心思读懂就成立。只重复喊话、无效拉扯已拖住阅读或主承诺未兑现，用原文和阅读代价记录 `promise`、`structure` 或 `padding`。结构问题成立时标 `needs-revision`。没有低谷、没有人落败、没有突然反转或偏离参考字数，都不能单独判失败。
- **最后一节通读全篇。** 答应的结果和主要线索有没有交代，关键选择的后果是否站得住？人物可以没释怀，叙述者可以仍然偏心。要分清当事人的误解和正文中的事实矛盾。对于后文纠正的判断，回查前文是否把它越权写成了客观定论。开放结尾按作者确认的边界执行，不能用余味代替尚未完成的关键行动。外部读者视角指放下作者意图顺读，遵守上文的审稿方式与证据边界。

人物和口气见 [人物刻画](../fanqie/fanqie-character-craft.md)，机械扩写与收口见 [签约质量](../fanqie/fanqie-signing-quality.md)。第一节与长篇前三章另按 [新书开篇](../fanqie/fanqie-new-book.md) 检查设定辨识度和首屏看点。写章按 [一致性](../fanqie/fanqie-consistency.md) 检查战力、金钱、时空和规则，不为爽点降智。

若采用规则反噬型现实爽文，编辑还要核对让步、反咬、合法退出和依赖链是否逐步出现；对方的最终损失必须由其先前享受的资源、客户、租户、信誉或便利传导而来，不能只靠作者宣判或凭空降罚。


短故事与短中篇完结时，按[顺读与回查](story-read.md)核对整部最终正文，不能拼接各章结论代替通读。终审必须写入 `reviews/final-review.json`，并绑定按章节顺序计算的全文 SHA-256。最小结构如下：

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
  "resolution": "结合前后原文位置说明关键承诺如何兑现、疑点如何处置"
}
```

只有全部 `checks` 为 `pass`、哈希覆盖所有已提交章节且 `completionIntent` 为 `complete` 时，才可把 `shortStory.status` 改为 `complete`。

终审哈希用校验器的 `chapter_bundle_digest`，不是把全文拼接后直接哈希。算法：从第 1 章到 `lastCommittedChapter` 按章号升序，每章先写入 UTF-8 字节 `chapter:NNNN:文件名\n`（章号四位补零，文件名含 `.txt`），紧接着写入该章文件的原始字节（`read_bytes()`，不做任何规范化），逐章累进 SHA-256。缺号章跳过。改过任何一章正文、章名或章数后必须重算。短故事最后一节与绑定全书的终审、`shortStory.status = complete` 一同暂存并提交；若最后一节已经入库，可用正式修订事务完成终审。

`novella` 复用以上全文终审结构，`storyMode` 改为 `novella`，并在 `checks` 增加 `subplots`（副线闭合）、`characterDestinations`（人物归宿）及 `lengthContract`（篇幅合同）三项。通过后更新 `finiteStory.status`，与最后一章一起暂存终审。章数不作为完结配额；明确字数下限、线程闭合和最后一章的结局级 `major` 回报仍须满足。

## 长篇报告复用检查

长篇项目校验会汇总旧档中 `metricLocations` 和多栏同文的线索。若本次提交的长篇正文中，所有读者反应、唯一编辑优点、自然度诊断和处置备注逐字相同，预览和提交均退回该报告。回读原稿再决定，勿用同义改写凑过关。历史章不会因这条检查失效。此检查无法识别全部预填结论。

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
- 编辑维度：`promise`、`causality`、`structure`、`character`、`voice`、`continuity`、`line`、`originality`、`padding`、`ending`。`character` 在番茄短故事中至少覆盖：选择能否从角色卡解释、重要结果是否有铺垫、约定的代价是否兑现、情绪表达是否可信且符合声音、对白能否辨认说话人。`continuity` 至少覆盖战力/金钱/规则是否对上法则库、时间地点是否接上时间线、有没有为爽点降智；细则见 [fanqie-consistency.md](../fanqie/fanqie-consistency.md)。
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
