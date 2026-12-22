# 单篇论文配套仓库与项目页 · Playbook

> 适用对象：一篇论文（1 篇稿件 + 结果表 + 可能带 supplement 代码）的 companion repo 与项目主页。综述 / 多报告场景读 `runbook.md` + `survey-blueprint.md`。以下所有示例值都是占位符，请替换为你稿件里的事实。

## 0. 什么时候用哪本

| 场景 | 用哪本 |
| --- | --- |
| 综述 / 多报告（多篇工作 × N 列） | `runbook.md` + `survey-blueprint.md`，矩阵用 `extract_matrix.py` |
| **单篇论文**（1 篇稿子、若干结果表、可能带 supplement 代码） | **本篇**；`paper_brief.py`、`repo_audit.py`、`generate_readme.py`、`check_links.py` 照用 |

单篇论文的仓库三件套：**README（论文的“展板”）+ 单文件项目站（可交互账本）+ 代码/数据附件**。仓库默认 private、站点用 GitHub Pages。

## 1. Phase 0 · 先钉死“哪份 tex 才是投稿版”

**坑**：同一项目目录里往往有多个 Overleaf 导出（`_v1`、`_v2`、`_final`、`manuscript_old`…）。**照旧版写，全站数字全错。**

**核对流程（必做）**

```bash
pdfinfo submitted.pdf | grep Pages
pdftotext submitted.pdf - | grep -nE "<headline numbers>" | head   # 抽取投稿版真实数字
for d in ../*v1* ../*v2* ../*final*; do echo "== $d"; head -30 "$d/main.tex" | grep -E "\\\\title|\\author"; done
diff <(tr -s ' \n' ' ' < A/full.tex) <(tr -s ' \n' ' ' < B/full.tex) | wc -l
```

- 以 `full.tex`（扁平化版）为 `paper/main.tex`，`paper/figures/*.pdf` 一并入库；
- `docs/constraints.md` 第 1 节写死：**Source of truth = `<目录>/full.tex`（= 投稿 PDF）**，并记录被取代的旧版本（不要写进公开页面）；
- 顺手扫身份：`grep -niE "yourname|youruni|@[a-z0-9.-]+\.(edu|cn|com)|acknowledg|thank" paper/main.tex`，确认 `\author{Anonymous Author(s)}`、PDF 无 Author 元数据。

### 1.1 `paper_brief.py` 对单篇稿的补丁

1. `clean()` 先替换数学宏再删命令：`\method{}`、`\tau`、`\Delta`、`\mathcal{E}`、`\ne`、`\in`、`\textbf/\textcolor/\color{black}` 等；否则摘要会变成残渣。
2. `find_contributions()` 兜底：单篇稿常写 "The main contributions are: \begin{itemize}…"（没有 `\subsection{Contributions}`）；匹配后要把 `\end{itemize}` 补回去再按 `\item` 切。
3. `find_figures()` 取 `\Description{…}` 当 alt 文本。
4. 输出仍是“草稿”，`docs/constraints.md` 才是人工核对过的事实账本。

## 2. 数据层：LaTeX 表 → `results.json`

**不要手抄表格。** 新写 `scripts/extract_results.py`（或先用 `scripts/latex_tables.py` 把所有带 `\label{tab:…}` 的表 dump 成行再写映射）：

```text
python3 scripts/latex_tables.py paper/main.tex          # 列出全部 tab 标签与行数
python3 scripts/extract_results.py paper/main.tex --out site/data/results.json
python3 scripts/extract_results.py paper/main.tex --out site/data/results.json --check   # CI
```

**解析器 7 个要点**

1. 用 `\label{tab:xxx}` 定位 `table` / `longtable` 环境；**longtable 必须先 `split(r"\endlastfoot")`** 再找 `\bottomrule`。
2. 行切分：按 `\\` 切，再去掉 `\toprule/\midrule/\cmidrule/\addlinespace/\endhead/\caption/\label`；只保留含 `&` 且含数字的块；`\multicolumn` 分组行跳过。
3. 值解析器：`mean ± sd (seeds)` → `{mean, sd, seeds}`；`—` → `None`；各类型各一个函数。
4. **断言 headline**：从 `main.tex` 的摘要/主表读出关键数字，写成断言；任一不满足直接 `SystemExit`——宁可不发布也不要发错表。断言值放 `docs/constraints.md`，不要写进公开脚本。
5. **标量事实也进 JSON**：`FACTS = [{key, value, source, proof}]`，`proof` 是稿件里的原文子串（可多个），抽取时 `assert proof in tex`。
6. schema 加 `schema_version / generated_from / generated_at / source`；`docs/data-dictionary.md` 逐字段写来源列。
7. **所有下游只读 JSON**：README 生成块、站点的 JS 与静态表、README 看板、teaser 里的数字——任何地方都不许再手敲一遍。

## 3. 故事原子（单篇版）

| 原子 | 取法 |
| --- | --- |
| Title / 短名 | 论文正题；短名用于站点/README 标题 |
| One-liner（≤120 字符） | 用论文的问题句改写，不要自创口号 |
| Tagline | “是什么”一句 + 机制名 |
| 三个数字 | 从摘要/宏表取最硬的三个：主结果、方法体量、评测覆盖 |
| 三个机制 | 用论文里的三个组件名，各一句定义 |
| 三条 claim | 直接改写 contributions，逐条带数字 |
| 三个比较 | 主表里的三组对照 |
| 未决清单 | 照论文 Limitations |
| 诚实声明 | 保留论文原句口径 |

**协议分层纪律**：论文常同时有主协议与附录归档。规则：① 摘要级数字只用主协议；② 逐条件/逐参与者明细若只来自附录，必须带 archive 标签；③ `constraints.md` 的 claim ceiling 写清不能把 exploratory 当主结果。

## 4. 站点：节序 + 两个账本

**通用节序（单篇）**：01 The mismatch（问题/图 1）→ 02 Method（机制三步 + 图 2）→ 03 Components / 变体 → 04 主结果账本 → 05 条件/场景浏览器 → 06 误差与延迟 → 07 消融 → 08 跨骨干/跨数据集迁移 → 09 协议审计与局限 → 10 Citation & code → 附录：图版廊。

**签名交互 = 可溯源账本**：

- **主结果账本**：每行 1 条策略/设置；条 = 均值、误差棒 = SD、空圈 = 种子值；列 = 指标 / Δ vs baseline / 各子集指标；筛选 chips + 排序；主方法行加行底色 + `Proposed` 徽标。
- **条件浏览器**：每行 条件名 + 标签 + 双点图 + Δ 条；tabs 与排序；默认只展示有数据的协议并标注。
- **降级**：构建时把同一 JSON 渲染出 `<noscript>` 静态表；JS 只是替换增强；下载 JSON 用 `URL.createObjectURL(Blob)`。
- 其它：图片灯箱用已内联的 `img.src`；`Copy BibTeX` 带 textarea 兜底；明暗主题写成 CSS 变量；header 内联 SVG 自动反色。

## 5. 代码快照入库（只收“自洽”的）

1. 先在用户目录找现成的代码包（`*_supplement.zip` → `code/`；`release/code`、`*_patch/` 多为更早版本）。以用户点名的 zip 为准。
2. `repo/code/` **原样**拷贝，不放进 `site/`，不进静态站；加一份 `code/README.md`：目录角色表 / 包含与不包含（数据集、权重、轨迹不在内）/ 环境 / 已跑校验。
3. 必过扫描：`grep -rnE "name|email|10\.120\.|/Users/|/home/|password|secret|ssh "`；`python3 -m py_compile` 全量；能跑的就跑 torch-free 冒烟，**跑不了的如实写“未执行”**。
4. README：Resources 加 `Code snapshot` 行、导航加 `Code`、加一段 + `<details>` 代码地图表。
5. 文档只描述、不夸大："research code snapshot; datasets/checkpoints not included; scripts accept `--help`"。

## 6. 公式：LaTeX 正确编译，不要 `<sub>` 手搓

1. `formulas.json`：`{key: {tex, display, label}}`（label 写自然语言读法，供 `aria-label`）。
2. `node scripts/tex2svg.js formulas.json out.json`：`mathjax-full@3`，`TeX(AllPackages)` + `SVG({fontCache:'local'})`；同一 document 顺序 convert（id 自动全局唯一）。
3. 模板写 `{{TEX:key}}`，构建脚本替换成 `<span class="math[ is-display]" role="img" aria-label="…">svg</span>`；**同一个 key 多次出现**时把第 n 次的 `MJX-` 改成 `MJX{n}-`（id 与 `href="#…"` 同时改）。
4. CSS：`.math svg{max-width:100%;height:auto}`；字随父级 `font-size` 缩放。
5. **嵌进手写 SVG**：用嵌套 `<svg x y width height viewBox>`；**把 `xlink:href=` 换成 `href=`**；生成后 `minidom.parse` 一遍。
6. README 用 GitHub 原生 `$...$`；表格里的数学**不能有裸 `|`** → 用 `\lvert\Delta_t\rvert`。
7. 行内公式两侧不要再套裸括号。

## 7. 积极数据必须“抓眼”

- **规则**：正文/列表/表格里属于本文方法、优于基线的数字，一律加粗（README `**…**`；站点用强调 token）；静态表与 JS 渲染表两条路径都要加；`<noscript>` 表也要。
- **站点 token**：`.win`（青绿加粗，正向）/ `.win-b`（蓝，中性亮点）/ `.bad`（珊瑚，仅回归对比项）；不要满屏红绿。
- **README 生成表**：主表加 `Δ vs baseline` 列（负值全部 `**加粗**`）；主方法行整行数值加粗；误差表每列最优值加粗；迁移表降幅列加粗。
- **站点账本**：主方法行 = 行底色 + `Proposed` 徽标 + 数值 `<b>` 按优劣着色；Δ 单独成列，不要塞进窄列。

## 8. 可读性细则

- 全站 `text-transform:uppercase` 计数为 0；HTML/JS 里的硬编码大写标签也要改成句子大小写。
- 字样分工：句式大小写 Inter 500/600 承担所有标签与说明（12–14.5px）；等宽只给数字/代码/公式/序号；衬线只给大标题、数字、引语。
- 导航 ≥14px；正文 16.5–16.8px；注释 ≥12px。
- 主图通栏上下排；卡片等高；两栏引用/资源区顶底同线；窄屏单列。

## 9. QA 与交付自检

1. `bash scripts/selftest.sh`（若改过技能脚本）。
2. `python3 scripts/repo_audit.py <repo> --anonymous --strict` → 0 FAIL。
3. `python3 scripts/check_links.py README.md site/index.html` → 无 4xx/5xx。
4. `extract_results --check`、`generate_readme --check`、`build_site.py --check` 全绿。
5. `python3 scripts/copy_lint.py README.md CONTRIBUTING.md CITATION.cff site/index.html` → 0 error。
6. 真实 GitHub 浅/深截图 + 390px 宽无横滑；交互、筛选、灯箱、复制按钮、Esc 关闭都手测一遍。
