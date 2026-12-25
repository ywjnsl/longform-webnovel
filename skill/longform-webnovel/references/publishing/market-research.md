# 公开市场研究

## 边界

市场研究是可选的定位输入，不是写正文、定书名或提交章节的前置许可。仅研究公开可访问页面，记录访问日期和 URL。观察读者承诺、品类密度、包装方式与差异化空间，不复制样本作品的书名、人设、专有机制、表达或情节组合。

研究结果有时效性。只写当前样本能支持的结论，严格分开可观察事实与推断；每条推断标记 `low`、`medium` 或 `high` 置信度。无法访问实时页面时明确说明，不凭记忆伪造榜单。扫榜按下一节取第三方公开榜，不把静态题材公式或某一次起点月票数字写成当天热度。

扫榜或拆书后，有可迁移的发现再按[经验回写](performance-feedback.md#每次复盘后怎样更新共享经验)整理。明确实际读到哪里；只见标题、简介就不评价全文，榜位不能证明哪种写法有效。

## 最小样本

- 至少 2 个公开来源，可以是平台公开榜单、分类页或可靠的公开行业材料。
- 至少 5 部可核查作品；记录样本标题、来源 URL、标签与可观察信号。
- 保存受众、题材、榜单范围和抽样窗口。
- 至少 3 条事实观察、2 条推断、2 个差异化机会和 2 条创作隔离线。

样本量只保证基本可追溯性，不代表统计显著。不要把一个时间切片写成长期定律。

### 短故事样本边界

`fanqie-short-story` 项目必须使用短故事专属页面、短故事频道、短故事活动或作者明确提供的后台“热门故事”观察作为主要选题证据。长篇原创榜、长篇阅读榜和长篇在读人数只能作为邻近题材旁证，不能据此声称“这是当前短故事热门题材”。

快照的 `scope.contentForm` 必须标明 `short-story`、`longform` 或 `mixed`。短故事项目归档时必须为 `short-story`；每个样本所引用来源也必须标明 `contentForm: short-story`。`scope.ranking` 或至少一条来源标题里要出现「短故事」或「短篇」，`market_brief.py` 会拒绝只有长篇榜名的短故事快照。无法获得至少 5 个可核查短故事样本时，明确报告证据不足，先给探索性候选，不制造“热门”结论。

## 扫榜

用户要求扫榜、看什么火，或题材竞争不明时读本节。扫榜仍是可选定位，不阻断写作。本技能不自带爬虫。取数用下面的第三方公开工具，把输出落成带日期的快照，再按「快照结构」归档。工具没跑通就写证据不足，不用记忆、内置比例表或长篇榜补成「当前热门」。

公开榜单页没有付费转化率、开头原句、结局是 HE 还是 BE、对话占比。这些字段不要补。字体没解开的书名（页面上是方框或私有区字符）不计入那 5 部样本。

### 长篇

`serial`、`novella`，以及按番茄长篇投稿时，用长篇榜。

番茄优先用能解开字体的工具，三选一：

- [fanqie-rank-scout](https://github.com/xiaomomini/fanqie-rank-scout)：零依赖命令扫男频/女频的阅读榜和新书榜，书名从书籍详情页补回。也可作为 MCP。页面只给前 10。阅读榜是 30 万字以上，新书榜是 30 万字以下。
- [fanqie-radar](https://github.com/WindXRan/fanqie-radar)：同一组四个榜、约 74 个分类，大约一分钟扫完。
- 番茄公开接口 `/api/rank/category/list`。 [fanqie-novel-rank](https://jindage.com/skills/fanqie-novel-rank) 和 [novel-workbench](https://github.com/comeding/novel-workbench) 已封装。请求必须带 `gender` 和 `rankMold`。少了这两个参数时接口仍返回成功，内容却是阅读榜。

起点、七猫、晋江、刺猬猫的长篇榜用 [oh-story-claudecode](https://github.com/worldwonderer/oh-story-claudecode) 的 `story-long-scan`。起点月票和畅销是付费长篇口径。

[fanqie-rank-scout 每日页](http://byaway.cc.cd/rank/) 上的 14 天在读、收藏率等整数，来自仓库外的签名采集，本地那条零依赖命令复现不了。引用这些列时，来源写成该每日页，不要写成 CLI 扫出来的。

### 短故事

`fanqie-short-story` 的主要证据只来自短故事频道。

- [FanqieRankTracker](https://github.com/wen1701/FanqieRankTracker) 的短篇推荐：按题材标签实时读短故事，有封面、摘要、阅读时长和互动数。这是打开页面时的标签列表，不落盘，也没有多日名次。快照写访问日期和标签名。
- fanqie-rank-scout 每日页里的「短篇」TOP50。本地 CLI 默认的四个榜不是这个短篇榜。

作者贴来的短故事后台或榜单截图可以当来源，逐条记下书名、标签和页面上看得见的数字。

下面这些不能单独支撑「当前短故事热门」：番茄阅读榜、番茄新书榜、起点月票、七猫长篇榜。`story-short-scan` 写明番茄短篇、七猫短篇和知乎盐言没有采集脚本；点众和黑岩采的是在架书目，不是热度榜，黑岩还要登录。它们只能作旁证，`contentForm` 标 `longform` 或 `mixed`，并且不能替代上面的短故事样本。

### 落进快照

每条样本保留工具给出的书名、榜单名、名次或在读、字数、抓取时间和来源 URL。`observedSignals` 只写这些看得见的字段。同一天的切片不能写成长期定律。

## 快照结构

准备 JSON 输入。若正式项目尚未初始化，先将它放在项目外的临时工作目录；书名、风格和第一卷方向确认并初始化项目后，再用脚本归档，不把候选方案提前写成正史：

```json
{
  "schemaVersion": 1,
  "asOfDate": "2026-08-21",
  "platform": "番茄小说",
  "scope": {
    "audience": "目标读者",
    "genre": "题材范围",
    "ranking": "公开榜单或页面范围",
    "sampleWindow": "抽样方式",
    "contentForm": "short-story"
  },
  "sources": [
    {"title": "来源名", "url": "https://...", "accessedAt": "2026-08-21", "contentForm": "short-story"}
  ],
  "samples": [
    {
      "title": "样本作品",
      "sourceUrl": "https://...",
      "tags": ["公开标签"],
      "observedSignals": ["页面上可直接观察的事实"]
    }
  ],
  "observations": ["不掺推断的观察事实"],
  "hypotheses": [
    {"claim": "有限推断", "confidence": "medium", "evidenceTitles": ["样本作品"]}
  ],
  "opportunities": ["与故事合同相容的差异化机会"],
  "avoidCopying": ["明确不复制的边界"]
}
```

实际数组数量必须满足最小样本要求。保存前可预检：

```bash
python3 <skill-dir>/scripts/market_brief.py \
  --project <项目目录> \
  --snapshot <快照.json> \
  --dry-run
```

确认后移除 `--dry-run`。脚本会原子更新 `project.json.marketResearch`、`canon/market-brief.md` 和 `research/market-snapshots/YYYY-MM-DD-platform.json`，并先创建备份。

## 如何使用

把机会翻译为本项目自己的故事承诺、冲突发动机和包装选择。若市场信号与已经确认的作品方向冲突，把是否转向作为重大决策交给作者；不能用“市场如此”擅自改写故事合同。章节审稿优先判断本书对自身承诺是否兑现，不要求追逐每次榜单波动。

新书设定按 [fanqie-new-book.md](../fanqie/fanqie-new-book.md) 核对：样本里已密的期待线必须换成可观察的微创新；读者若能预判后文每一拍，差异化失败。作者已确认的热爱点不被热门赛道覆盖。自检节奏时只比相近篇幅的推进密度与主支线落点，不搬样本情节，见 [fanqie-revision.md](../fanqie/fanqie-revision.md)。

短故事生成候选后，运行 `story_overlap.py` 对同一作品库中的历史项目做相似度检查。重复人名、关系结构、核心危机、关键物件和解决机制不能只靠换标题掩盖；高风险候选应重做故事发动机，除非作者明确要求同世界观续作。
