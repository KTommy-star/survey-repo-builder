# 学术文案重写手册（论文口吻与识别叙事）

> 适用：学术项目的 README / 站点文案从“工程日志/宣传腔”重写为“论文的延伸”。规则与具体论文无关；示例用占位符。

## 1. 六病六解

| 病 | 症状 | 解 |
| --- | --- | --- |
| 1 工程日志腔 | `v0.x`、`### News`、`deployed`、`typeset`、`AI base` | 只留读者需要的事实；版本流水账交给 git |
| 2 形容词堆砌 | “novel / powerful / state-of-the-art” | 先给定义与识别，再给证据 |
| 3 口号没有定义 | 开头只有一句大词 | 先写“对象是什么、判定条件是什么” |
| 4 数字裸奔 | 只有点估计 | 点估计 + 区间/分母 + 对比名 |
| 5 概念没名字 | 反复描述同一构件 | 起名（E1…/D1…/组件名），之后可交叉引用 |
| 6 只讲结论不讲限度 | 隐藏 unresolved | 每节保留 `What remains unidentified` / 限制 |

## 2. 触发条件

- 页面读起来像“项目周报”或“营销页”；
- 审稿人/同行说“不知道你到底识别了什么”；
- 同一术语在 README / 站点 / 摘要里三种写法。

## 3. 重写骨架（12 段）

1. Title + tagline（一句话问题）。
2. TL;DR：对象 → 方法 → 范围 → 核心发现（带口径）。
3. Why / scope：与最近邻 2–3 个工作各一句差异。
4. Framework：一张框架图 + 三个概念的 operational definition。
5. Evidence at a glance：三个关键数字 + 一张可单传的表。
6. Worked examples：2–4 个案例。
7. Limitations / what remains unidentified。
8. Design implications（如适用）。
9. Catalog / resources。
10. Citation（BibTeX）。
11. Contributing + license。
12. Acknowledgements（接收后）。

## 4. 句式模板

- **定义**：`X is ...; at a checkpoint, it is identified by ... .`
- **识别四拍**：`What varies · What is held fixed · What the comparison identifies · What remains unidentified.`
- **限度**：`Under the stated protocol, this comparison does not identify ... .`
- **估计量**：`E1 (name): target estimand; symbol; what it requires.`
- **数字**：`+2.36 points (95% CI [1.05, 3.68]; 9/10 pairs)`；`pp` 与 `%` 分清。
- **贡献**：每条 ≤20 词，动词开头，不用“first/only”。
- **开放问题**：`Whether X remains open because Y is not identified.`

## 5. 数字与统计写法

- 点估计 + 区间 + 分母/配对 + 对比名：`<estimate> (<CI>; <n>/<N> pairs)`。
- 百分比与百分点分开；负号用 `−`（U+2212）；`±` 前后空格；同一数字全站同一格式。
- hedge 保留：`descriptive` / `under the stated protocol` / `not identified`。
- 禁用：`proves`、`novel`、`first`、`SOTA`、`significantly better`（除非有检验）。

## 6. Before → After（通用示意）

| 场景 | Before | After |
| --- | --- | --- |
| 主张 | “This is the first and best survey.” | “We scope <object> and report which comparisons the included evidence can support (§3).” |
| 数字 | “Huge improvement.” | “<metric> changes from <baseline> to <method> (−<delta>%; <n>/<N> settings).” |
| 方法 | “Our novel framework.” | “The method has three components: <A>, <B>, <C>; each is defined in §2.” |
| 限制 | （删掉） | “What remains unidentified: <one sentence>.” |

## 7. 重写 SOP

1. 建 claim ledger：每条 claim ↔ 稿件 §/表/图 ↔ 数字字符串（`paper_brief.py`）。
2. 按 §3 骨架重写 README；站点同步同一套术语与数字。
3. 跑 `copy_lint.py`，清掉 dev-log / 营销词 / 感叹号 / 占位符。
4. 让同领域读者 30 秒复述：问题、对象、三条发现、一条限制。

## 8. 反模式

- `### News` 里写版本号；正文写 `deployed to ...`、`typeset`、`AI base`。
- 用 `E1`–`E5` 等命名却不给 definition；用缩写堆当指标说明。
- 把 `editorial` 写成 `verified`；把 `exploratory` 当主结果。
- 一个数字三种写法；百分比与百分点混用。
- 页面里出现“TODO / TBD / coming soon”（除非带日期）。

## 9. 验收 10 条

1. `copy_lint.py` 0 error。
2. 开头 2 句能说出对象与范围。
3. 每个术语只有一种拼写。
4. 每个关键数字带口径/分母/区间。
5. 每个案例有 identification limit。
6. 每个估计量/设计有定义或交叉引用。
7. 没有 `proves / novel / first / SOTA`。
8. 没有工程日志/实现黑话。
9. README、站点、CITATION 数字一致。
10. 同领域读者能复述三条发现 + 一条限制。
