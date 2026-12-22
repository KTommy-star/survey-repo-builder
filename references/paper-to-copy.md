# 从论文到文案（paper-to-copy）

> 目的：把 `main.tex` 变成仓库/网站/teaser 的“故事原子”，保证每个字都能指回论文。工具：`scripts/paper_brief.py main.tex --out paper-brief.md`。

## 1. 抽取（自动 + 人工核对）

```bash
python3 scripts/paper_brief.py main.tex --out docs/paper-brief.md
```

输出：标题、作者行与匿名标记、摘要、关键词、**Contributions 编号列表**、章节大纲、**全部图注 + alt**、数字/短串宏表（事实账本）、矩阵统计（若 `extract_matrix.py` 可解析）。

人工核对清单：
- [ ] 摘要里的宏是否已解析为数字；
- [ ] 贡献条目里的 `(Table~\ref{…})` 被剥掉后语句是否仍通顺（若不通，手写一句）；
- [ ] 图注与正文图号一致；匿名标记（`Anonymous Author(s)` → 审稿期不得实名）；
- [ ] 宏表里每个数字只在这张表里维护。

## 2. 故事原子表（每个项目先填这张表）

| 原子 | 取值规则 | 你的项目（示例占位） |
| --- | --- | --- |
| Title | 论文正题（可另取短名） | `<Full Title>`；短名 `<Short Title>` |
| One-liner（≤120 字符） | 用论文的“问题句”，不要自创口号 | `<One-liner>` |
| Tagline | “是什么”一句 | `<Tagline>` |
| 三个数字 | 摘要/宏表中最硬的三个 | `<N1> <unit1> · <N2> <unit2> · <N3> <unit3>` |
| 三根支柱 | 论文的顶层分类（原文名词） | `<Pillar 1> · <Pillar 2> · <Pillar 3>` |
| 三条贡献 | 直接改写 Contributions 三条（各 ≤20 词） | `<Contribution 1> / <Contribution 2> / <Contribution 3>` |
| 一个框架图 | 图 1 或总览图 | `<Figure 1 caption>` |
| 2–4 个 worked example | 论文的案例节 | `<Example 1> · <Example 2> · <Example 3>` |
| 3 个“能改变决策的比较” | 论文结论/讨论中的动词句 | `<Comparison 1> · <Comparison 2> · <Comparison 3>` |
| 未决清单 | Limitations 原句 | `<Open question 1> · <Open question 2>` |
| 诚实声明 | 论文原句照抄 | `<Honesty statement from the manuscript>` |
| 术语表 | 关键词 + 论文自造词 | `<term 1>, <term 2>, ...` |

## 3. 文案阶梯（同一个 claim 的 5 种长度）

1. **标签（≤4 词）**：`<Pillar 1>` / `<Pillar 2>` / `<Pillar 3>`；
2. **一句话（≤25 词）**：`<One-liner>`；
3. **TL;DR（3 条 × ≤25 词）**：`<Claim 1>` / `<Claim 2>` / `<Claim 3>`；
4. **摘要段（论文 abstract 原文，不改写数字）**；
5. **长文（博客/知乎）**：问题 → 为什么现有工作没回答 → 怎么分析 → 三个反例 → 哪些不敢下结论 → 设计清单。

**一致性检查**：这 5 层里的 claim、数字、术语必须与 `paper-brief.md` 一致；同一术语全站拼写统一。

## 4. 矩阵图例（示例：如何把论文表格注释变成网站 legend）

论文表注里凡有编码解释（如 `T = ...`、`C = ...`），都搬到网站 legend，不要只留在 PDF 里。图例条数 = 论文表注里的编码数；dash 也要解释（例如“no located witness”）。

## 5. 图注 → 网站卡片的转写规则

| 论文图注 | 网站卡片 |
| --- | --- |
| 一句结论（第一句） | 卡片标题（≤6 词） |
| 面板说明（a/b/c） | 3 条 bullet 或交互 hover 态 |
| 长解释 | 折叠的 `<figcaption>` / 图下方两行 |

绝不把整段图注贴成卡片正文；保留 `**Figure N.**` 编号与跳回论文的引用。

## 6. 禁止

- 把 abstract 里的 "we examine / we show" 改成 "we prove / state-of-the-art"；
- 把 "unresolved" 删掉只留正面结论；
- 在匿名期把 "Anonymous Author(s)" 换成一个无署名的团队名（除非期刊允许）；
- 用模型改写数字或单位；数字只从宏表取。

---

## 7. 单篇论文事实账本与源版本核对

1. **先钉源版本**：多个 Overleaf 导出并存时，用 `pdftotext 投稿.pdf - | grep <头条数字>` 对齐到唯一 `full.tex`；`docs/constraints.md` 写明“唯一事实源”并列出被取代旧版（公开仓库里不要写旧数字）。**绝不从旧版抄数字。**
2. **表格抽取而非手抄**：`scripts/extract_results.py`（模板见 `single-paper-repo-playbook.md` §2）按 `\label{tab:…}` 解析 `table`/`longtable`（longtable 先切 `\endlastfoot`），带 headline 断言与 `FACTS` 原文 proof 断言，`--check` 进 CI。
3. **标量事实 proof 表**：每个写进 JSON 的常量都带 `proof`（稿件里的字面串，可多个），抽取时断言存在。
4. **协议分层**：primary 与 exploratory/archive 严格分开；逐条件/逐参与者明细若仅来自附录，必须带 archive 标签；摘要级数字只用主协议。
5. **口径句**：照抄论文的 hedging，不升级成 verified/proves。
6. 同一数字全站同格式：`<baseline> → <method> ± <sd> (−<delta>%)`；`±` 前后空格；负号用 `−`（U+2212）。

## 8. 论文口吻改写

1. **先建 claim ledger**：每条 claim ↔ 稿件 §/表/图 ↔ 数字字符串。改写时逐条回查，不许新造数字或升级口径。
2. **把“口号”改写成“可检验的识别命题”**：`<Question>?` + 一句 scope；正文先给 definition，再给 evidence。
3. **命名估计量与设计**：给核心构件起短名（E1… / D1… 或组件名），每个带 target estimand 与 what remains unidentified。
4. **数字写法**：点估计 + 区间 + 分母/配对 + 对比名；保留 `descriptive`、`editorial`、`not identified`。
5. **表列对齐手稿**：catalog 加论文里的关键对象列；合成与设计表加 `Identification Limit` / `Target Estimand` 列。
6. 完整细则见 `academic-copywriting.md`；站点同步改源后重建，再跑 `copy_lint.py`。
