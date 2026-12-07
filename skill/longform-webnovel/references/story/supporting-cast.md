# 配角弧光与关系网络

## 分层管理

不是每个出场人物都需要完整弧光。按叙事投入分三层：

| 层级 | 用途 | 最低要求 |
|---|---|---|
| `anchor` | 2–5 名真正影响主线的核心配角 | 独立目标、私人约束、关键选择、后果和可见变化 |
| `recurring` | 反复出现的同伴、对手、家人、同事 | 自己的诉求、独立行动、下一次转折窗口 |
| `cameo` | 一次性证人、顾客、守卫、邻居等 | 功能清楚、行为合理，不强开支线；第一次出场仍要让读者知道他是谁、跟谁有关、此刻为什么重要 |

番茄短故事人物立体、情绪硬喊、无代价胜利的检查见 [fanqie-character-craft.md](../fanqie/fanqie-character-craft.md)。长篇前 20 章、短故事前两节先稳住核心角色，不要一上来砸一串人名。中后期配角不得变成只会吹捧主角的背景板，见 [fanqie-consistency.md](../fanqie/fanqie-consistency.md)。

`anchor` 不等于永远站主角一边。核心配角可以帮助、利用、背叛、误解或超越主角；其选择由自己的欲望、信息和代价驱动。写章时按 [ensemble-character.md](ensemble-character.md) 为上场配角加载项目内 skill，隔离输出意图；不要用作者代拟代替独立意志。

配角弧光不等于配角爱情线。事业成败、技艺传承、信仰动摇、家庭责任、友情决裂、师徒传承、阵营忠诚、债务偿还、复仇、求生、身份认同和寻找归属，都可以独立构成弧光。即使删去主角或所有恋爱内容，`anchor` 的核心欲望仍应成立。

## 弧光最小闭环

配角弧光使用五步：

1. **欲望**：他不依附主角也想得到什么？
2. **压力**：主线事件如何逼迫他在两种代价之间选择？
3. **选择**：他主动做了什么，而不是被主角安排做什么？
4. **后果**：选择改变了关系、资源、身份、认知或道德位置中的什么？
5. **变化**：他坚持、修正、放弃还是扭曲了原来的信念？

弧光不必都向善。配角可以变坚定、变冷酷、认清自我、承担责任、走向反派，或带着代价离开。重要的是变化由选择挣得。

为每名 `anchor` 确定一个主要驱动力和至多两个次要驱动力，并落实到 `ownWant`、`independentGoal` 与 `privateConstraint`，不用另造空泛标签。主要驱动力可以是：

- **事业/技艺**：完成作品、证明理论、守住职业伦理、传下手艺；
- **信仰/理念**：维护或质疑制度、宗教、家国、正义观和人生原则；
- **责任/债务**：履行承诺、照料家人、偿还恩情、承担曾经选择的后果；
- **身份/归属**：获得承认、摆脱标签、重建家园、决定自己属于哪里；
- **竞争/复仇/求生**：超越对手、讨回代价、保住自由或活下去；
- **关系**：亲情、友情、师徒、同袍、爱情或其他具体联结。

关系可以推动弧光，但不是弧光的必需条件；人物也可以因为事业、信念或责任发生完整变化。

长篇约每5章检查一次核心配角能动性；15章仍未见 `anchor` 的选择或后果时复核相关事件和出场安排。这些章窗是编辑提示，不是新增核心配角或制造转折的提交配额。短故事通常只保留 1–3 名核心配角，不执行 5/15 章配额；只要求影响主要矛盾或结局代价的人物拥有真实选择。不要为满足检查硬插独立番外，优先让配角的决定改变主线局势。

## 关系网络

`relationships` 从当前配角指向其关系目标。`targetId: "protagonist"` 表示主角；反派和其他配角使用各自在 `cast-arcs.json` 中的稳定 ID。它可以记录亲情、友情、师徒、忠诚、竞争、债务、职责、理念共同体、利益、恐惧或爱情；没有爱情线完全正常。

- 忠诚不是服从。角色可以忠于组织、原则或共同记忆，同时反对具体领袖。
- 亲情、友情和师徒关系不自动带来原谅、牺牲或同一立场。
- 债务与职责要有可偿还、拒绝或转化的条件，不能成为无限调用配角的理由。
- 理念相同不代表利益一致；利益一致也不代表彼此信任。
- 当一种关系实际驱动关键选择时，记录其形成依据、角色承担的代价和正文证据。

爱情只按下列额外边界处理：

- 爱情不是奖品。被爱不证明主角或反派正确，也不自动带来回应。
- 爱反派不等于替反派洗白。保留伤害、立场冲突和知情后的选择后果。
- 爱主角的配角仍需拥有恋爱以外的目标、关系和退出权。
- 单恋、旧情、隐瞒、拒绝、互相利用和关系转化都可以成立，但必须有行为证据。
- 不用突发强吻、嫉妒降智或牺牲女性角色作为廉价推进器；关系变化服从人物边界和作品内容约定。

`kind: "love"` 至少记录：为何产生感情的 `basis`、这段关系要求角色承担什么 `cost`、发生或变化的证据章号。若互相爱，可在双方各记一条，或在状态中标记 `reciprocated`；不要默认单向记录代表双向成立。爱情关系不得覆盖人物原有的事业、信念、责任或退出权。

## 状态结构

`state/cast-arcs.json` 中的核心配角示例：

- `tier`：`anchor`、`recurring`、`cameo`
- `narrativeRole`：`ally`、`rival`、`antagonist`、`foil`、`mentor`、`family`、`romantic`、`civilian`、`other`
- `status`：`active`、`deferred`、`resolved`、`departed`、`dead`
- `arcPhase`：`none`、`setup`、`pressure`、`choice`、`consequence`、`changed`、`closed`；非 `cameo` 不使用 `none`
- `relationships[].kind`：`love`、`loyalty`、`rivalry`、`debt`、`family`、`friendship`、`mentorship`、`duty`、`ideology`、`belonging`、`fear`、`interest`、`other`
- `relationships[].status`：通用状态可用 `latent`、`active`、`strained`、`mutual`、`hostile`、`broken`、`ended`、`transformed`；爱情兼容 `hidden`、`expressed`、`reciprocated`、`rejected`、`complicated`

枚举只负责机器校验，不要求牺牲人物细度。无法精确归类时使用 `other`，把具体含义写入目标、约束、关系依据和历史事件，不自行创造校验器未知标签。

```json
{
  "id": "lin-qiao",
  "name": "林乔",
  "tier": "anchor",
  "narrativeRole": "rival",
  "status": "active",
  "introducedChapter": 1,
  "lastAdvancedChapter": 6,
  "ownWant": "查清父亲被定罪的原始证据",
  "independentGoal": "抢在主角之前进入封存档案室",
  "privateConstraint": "公开翻案会让养母失去现有身份",
  "arcPhase": "choice",
  "nextTurnWindow": [8, 10],
  "history": [
    {
      "chapter": 6,
      "choice": "隐瞒主角需要的钥匙，独自与档案官交易",
      "delta": "从竞争盟友转为拥有独立筹码的潜在对手"
    }
  ],
  "relationships": [
    {
      "targetId": "director-xu",
      "kind": "mentorship",
      "status": "strained",
      "sinceChapter": 4,
      "basis": "对方教会她辨认伪造档案，也曾为保住制度而隐瞒旧案",
      "cost": "继续追查意味着公开否定恩师一生坚持的制度",
      "evidenceChapters": [4, 6]
    }
  ]
}
```

`history` 只记录真正推进弧光的选择与结果，不记录每次露面。`lastAdvancedChapter` 必须有同章 `history` 证据；普通出场不算弧光推进。

## 在场状态

`presence` 记这个人此刻在不在当前故事上，和上面的弧光 `status` 分开。弧光仍可以是 `active`，人已经不在场。角色卡 `cast/{id}/state.json` 与 `state/cast-arcs.json` 使用同一份：

- `state: onstage`：当前这段还在场。
- `state: offline`，`return: continues`：当前下线，本卷之后还会出现。必须写 `returnWhen`（哪件事之后）和 `returnThread`（回到哪条线）。
- `state: offline`，`return: later-volume`：本卷不再出场，留给后面某一卷。必须写 `returnVolume`。
- `state: offline`，`return: closed`：这条线已经说完。必须写 `closedBecause`。

人离开当前这段之前先改卡。卡上是 `closed` 或 `later-volume` 的，本卷正文不再让他上场，除非先改卡并写明为什么提前回来。卡上是 `continues` 的，到了 `returnWhen` 还没回来，就按原来的线让他回来，或改时间并写原因。不能把人忘掉，也不能无故再拉回来。

## 写章检查

涉及配角的场景至少回答三个问题：他进场前想完成什么；如果主角不在，他会怎么做；离场时他的可选项发生了什么变化。若答案始终只是“帮助主角、爱慕主角、夸主角、向主角解释”，该角色仍是工具人。

对手的计划打在一群人、一条规矩或一块地方上，主角是被卷进去的。计划用一句话能说清他要保住什么、毁掉什么。读者可以比主角先知道这一部分；知道的内容必须是已经发生的安排，不是谜语。主角还没被读者认出之前，不把对手写成可怜。

配角高光不能靠临时夺走主角智商。让不同角色凭各自职业、关系、风险承受能力和信息位置解决不同问题。
