# 长篇续写的前情回查

适用于长篇从第2章起的正式续写。首章、同号修订、试读、短中篇和番茄短故事沿用各自流程。每一步由写作者执行，无须把核对工作交给作者。

## 先读，再判断

1. 先读上章原文断点，检查 `draft_checkpoint.py check`。有工作尾稿时先核对它与定稿之间的衔接。若已有下一章切片，恢复该章的审改和提交，不要重复写。
2. 在项目目录运行以下命令。下文以仓内技能路径为例。使用其他安装位置时替换脚本路径即可。

```powershell
$memory = '.webnovel/skills/longform-webnovel/scripts/story_memory.py'
python -B -X utf8 $memory prepare --project .
python -B -X utf8 $memory read --project .
Get-Content -Encoding utf8 .webnovel/memory/brief.md
python -B -X utf8 $memory read --project . --rules
```

3. `read` 默认按顺序显示最近五章完整正文，少于五章时全读。输出较长就按 `read --chapter 章号` 分次读取，确认读到最后一句。`prepare --recent 3` 或 `--recent 4` 可缩小近期范围。批量续写时，已读完且版本未变的正文可以沿用。核对最新交接、对应审稿、当前卷、五个状态文件及角色档案。`read --rules` 显示故事约定、法则、世界、风格和人物记录。作者已确认的决定单列在前情资料里。
4. 核对资料中每个相关旧章的原文摘录与来源。遇到称呼变化、债务、物件交接、能力边界、未结承诺和关系转折，查清原句以及后来的变化。检索遗漏时重新运行 `prepare`，可重复加 `--focus 关键词`、`--cast 角色编号` 或 `--include 已入库章号`。默认回查最多六章，`--limit` 支持1至20章，指定章节优先。补查结果仍不足时直接按章节读正文。不可只凭摘要或命中词推定事实。
5. 写作者在动笔前记录实际核对到的衔接条件。把下面占位文字换成自己刚读到的原句和判断，旧章号填资料中列出的关联章。无关联章时省去最后两项。若本书调用 `serial.py prep` 新增了人物或更改检索范围，请先回读新增资料再确认。

```powershell
python -B -X utf8 $memory confirm --note '本场景具体约束与仍待核实的事实' --last-quote '上章末尾七百字符内的原句' --old-chapter 章号 --old-quote '关联旧章内的原句'
python -B -X utf8 $memory check
```

每处引文至少四个字符，核对说明至少六个字符。原句应能说明这次选择的依据。写作者核对完成后进入正常的连续草稿、切片、审稿和提交。`serial.py memory` 可代替上述脚本路径，命令参数相同。直接调用 `commit_chapter.py` 也检查新章前情，预检和正式提交都生效。已有角色漏查、前文和角色资料变化、尾稿改动或依据不符时，应重新生成并核对。新章暂存区的拟更新档案不作为前情依据。

首次接续旧长篇，若资料不足，在第4步按[旧稿世界观回溯](../story/worldbuilding.md#旧稿世界观回溯)补查，原章可用 `read --chapter 章号` 回读。补录若已改变正式资料，重新 `prepare`、回读并 `confirm`；仅暂存的补录不能替代原章证据。

## 重访旧地或势力

`read --rules` 包含 `canon/world.md` 和 `canon/laws.md`，不展开任何可选分册。先查主题索引；若本次重回旧渡口，只有地理和势力资料相关，可这样替换本轮 `prepare`，其余正文阅读、核对与确认照常：

```powershell
python -B -X utf8 $memory prepare --project . --focus 旧渡口 --world geography --world factions
python -B -X utf8 $memory read --project . --world geography
python -B -X utf8 $memory read --project . --world factions
```

`--world` 只选已有的 `canon/world/` [主题分册](../story/worldbuilding.md#资料放哪儿)，没有就省略。补查时保留本次仍需使用的 `--focus`、`--cast`、`--include` 和 `--world`。选中的分册随来源一起核对版本，改动后重新准备；不相关分册不读。`mysteries` 只在筹备需要核对幕后信息时单独选读。分册内容不进入正文检索、引文或默认简报，不能代替回读旧章。未定的可能性不要交给角色。

时间线支持“第12章……”旧式行和建项表格（第二列 `章号`，例如 `12`、`第0012章`）。简报分列近期和相关旧章的 `worldChanges` 与 `readerKnowledge`，用“第12章，……”注明来源即可。这里只是回查线索，确认传言流传并不等于确认传言为真。若遗漏中间变化，按地点、势力别名或章号补查。

## 查阅与维护

- `.webnovel/memory/brief.md` 是当前接续资料。前章末段、工作尾稿、人物个人所知与私密、已兑现事项、未解问题和后续意向分别列出。资料中标作未证的事项要回到角色见闻，猜测不直接升级为事实。
- [个人记忆](../story/ensemble-character.md#statejson)按人物列在简报里，仅展示本次近期与关联章节中有出处的条目。回查按已入库章号定位，优先参考最早的有效来源，不取决于列表顺序。无章号的旧记忆仍可查看原卡；需要时用 `--include` 补查。链接是回查线索，不能拿记忆转述代替正文引文，也不要把整份简报交给单个角色。
- `index.json` 分章保存摘要来源、交接记录、对白样本、角色变化、事件历史、奖励证据，以及物件、地点和事件用词的首末出现原句及行号。`postings` 对应正文实际命中，`recordPostings` 另列交接、时间线和状态记录提及的章号。词条命中表示提及，不能用来推断在场、归属或谁知道了什么。
- `settings.json` 为可选的项目词表。`aliases` 用角色编号对应常用称呼，`topics` 用类别、词条和别称维护物件、地点与事件。新角色从人物档案发现，新增专名可补进词表。没有项目词表时也可按人物档案、重复出现的摘要词和指定关键词查找。词表只用于查找，不写入人物事实。
- `context.json` 绑定本次来源、检索范围和资料版本。`checked-NNNN.json` 保存核对说明和引文。前文、设定或检索输入变化时重新生成，不直接改这几份派生文件。读取和核对仅使用正式章节，工作尾稿单独展示，备份和旧章目录不参与检索。
- 程序核对资料版本和引文出处，无法判断写作者是否理解每一章，也不能自动消除所有剧情冲突。需要核实的事由写作者对照正文判断，发现设定与原文矛盾时按既有正史流程处理。
