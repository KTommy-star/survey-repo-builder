# README 手册（首屏七件套 + 模块 + 片段）

## 1. 首屏七件套（顺序固定）

| # | 元素 | 规则 |
| --- | --- | --- |
| 1 | Logo | `<div align="center">` + `<picture>`（亮/暗两版 SVG），显示宽 420–560 |
| 2 | 标题 | `<h1>`；可带状态副标（如 `Manuscript under review`，审稿期不要写会议名） |
| 3 | Tagline | 一行，说"是什么"；可再补一行斜体"贡献" |
| 4 | 徽章条 | ≤7 枚，全 `flat-square`；顺序：Status → Paper/PDF/arXiv → Website → Data/BibTeX → License → Stars；每枚都要链到真实目标 |
| 5 | 锚点导航 | `[Overview](#overview) · [Framework](#framework) · [#…] · [Cite](#citation) · [Contribute](#contributing)` |
| 6 | Teaser | 全宽一张：`![Teaser](assets/teaser/teaser.svg)`；alt 写完整一句话，不要写"teaser image" |
| 7 | TL;DR + 三数字 | 3 条 bullet（每条 ≤ 25 词）+ `<N1> <unit1> · <N2> <unit2> · <N3> <unit3>` |

> 自检：把仓库页缩到手机宽度，**折叠线以上**必须同时看到 1/2/3/6/7。

## 2. 正文模块顺序（缺则删，不增花活）

```
## 📢 News / What's New          ← 3–6 条里程碑；日期**加粗** + 事件 + 链接
## 🧭 Why this survey            ← 与最近邻 2–3 个工作各一句差异
## 📐 The framework              ← 一张框架图 + 3 个概念卡（或表）
## 📊 Evidence at a glance       ← 3 数字表 + 一张"能单独传播"的表/图
## 🔬 Worked examples            ← 2–4 个案例，各 3–5 行，配图
## 🧩 Designing the missing comparison  ← 可操作的对照设计（如有）
## ❓ What remains unresolved     ← 诚实清单（信任来源）
## 🗂️ Contents / Catalog         ← <details> 折叠，或 GENERATED 标记块
## 👍 Citation                   ← BibTeX + CITATION.cff 链接
## 🤝 Contributing               ← 3 条规则 + CONTRIBUTING.md 链接
## 🏷️ License                    ← 白话写允许/禁止
## ⭐ Star History / 🙏 Acknowledgements  ← 接收后加；审稿期删
```

## 3. 片段库

**双主题 Logo**

```html
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/logo-dark.svg">
    <img src="assets/logo/logo.svg" alt="__TITLE__" width="520">
  </picture>
</div>
```

**徽章（shields.io，flat-square）**

```markdown
[![Status](https://img.shields.io/badge/status-manuscript%20under%20review-yellow?style=flat-square)](#)
[![Reports](https://img.shields.io/badge/reports-19-2f6feb?style=flat-square)](#evidence-at-a-glance)
[![Website](https://img.shields.io/badge/website-open-1f883d?style=flat-square)](https://example.github.io/repo/)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-lightgrey?style=flat-square)](#license)
[![Stars](https://img.shields.io/github/stars/ORG/REPO?style=flat-square)](https://github.com/ORG/REPO)
```

**自动计数块（脚本只改两行之间）**

```markdown
<!-- BEGIN GENERATED COUNTS -->
**<N1> <unit1> · <N2> <unit2> · <N3> <unit3>**
<!-- END GENERATED COUNTS -->
```

**折叠块（术语/FAQ/全量目录）**

```html
<details>
<summary><b>Expand: 20-term glossary</b></summary>

| Term | One-line meaning |
| --- | --- |
| … | … |

</details>
```

**目录锚点**：GitHub 会把标题转小写并用 `-` 连接；带 emoji/标点的标题锚点不可预测 → **给要链的标题显式加 `<a id="..."></a>`**（EAG 的做法）。

**BibTeX + 一键复制**：仓库内直接给 `@misc{…}`；网站用 `<pre><code>` + `navigator.clipboard` 按钮。

**Star History（接收后）**

```markdown
[![Star History Chart](https://star-history.com/#ORG/REPO&Date)](https://star-history.com/#ORG/REPO&Date)
```

## 4. 写作规则

- 表 > 段落；`<details>` > 长列表；代码块 > 描述。
- 每节一个 emoji，全篇统一；标题不超过 2 行。
- 每个链接有描述性锚文本（"the evidence archive"，不是"here"）。
- 数字后尽量带单位/范围；关键数字可在表里重复出现一次。
- 句子 ≤ 25 词；一段 ≤ 4 行；一个 bullet 只讲一件事。
- **禁用词（审稿期）**：accepted、to appear、we thank、our previous work、`@*.edu`、真实姓名/机构。
- **禁用词（任何时期）**：TODO / TBD / XXX / lorem / placeholder / coming soon（除非确实计划中并写日期）。
- 长度：README ≤ 350 行（约 25–35 KB）；超了就拆 `docs/`。

## 5. 维护

- 新工作补录格式固定：`**`Venue Year`** Title. [[paper](URL)] [[code](URL)]`（或你的表列）；按时间倒序。
- 每次更新在 News/What's New 留一行；目录更新与稿件不同步时写明 "catalog additions precede the next manuscript revision"。
- 贡献者：`contrib.rocks` 墙 + BibTeX 集体署名；PR 首响 ≤72 小时。


## 6. 双语 README（Bilingual）

- 规范：`README.md`（English，canonical）+ `README.zh-CN.md`（简体中文）；两份都放主视觉、图注、目录表、`<details>` 清单与 BibTeX。
- **切换条**放在首屏居中区（logo/标题/tagline 下方）：英文版写 `**English** · [简体中文](README.zh-CN.md)`；中文版写 `[English](README.md) · **简体中文**`。
- 保留不译：论文名、方法名、编码（按你的数据字典）、列 id、BibTeX、图内文字。可译：支柱名首次出现给英文原词并附中文；其余叙事全译。
- 生成的计数块（`<!-- BEGIN GENERATED COUNTS -->`）只放在 canonical `README.md`，避免两个语言版本与 `blocks.json` 打架；中文版同位置写等价静态行即可。
- 两个版本共用同一套 `assets/`；不要把图片复制两份；`check_links` 可只跑 `README.md`，中文版链接复用同一批 URL。
- 术语表保持一一对应（三支柱、evidence matrix、witness passage、locator 等，各用你论文里的固定译名）。

## 7. 与论文插图同色的 README（矢量卡片 + 亮暗双主题）

- 先采样论文图的纸底 / 线色 / 软底（常见：近白纸底 `#FEFEFE`、米色卡片 `#FFF7E7`、墨蓝描边 `#172444`、海绿/赭黄/陶红软底）。README 里的 Markdown 表格无法着色，所以用**自带纸底与墨蓝描边的 SVG 卡片**（`<img>` 或 `<picture>` 嵌入）承载视觉。
- 每张卡片做成两个版本：`name.svg`（浅色：米色卡片 + 墨蓝边）与 `name-dark.svg`（深色：深蓝色卡片 + 米色边 + 亮色强调），README 用 `<picture><source media="(prefers-color-scheme: dark)" srcset="…-dark.svg"><img src="…"></picture>` 切换，保证 GitHub 亮/暗主题都好看。
- 建议卡片集：`masthead`（刊头：survey 标记 + 关键数字）、`stats`（4 个巨型数字 + 色条）、`board-decisions`（三支柱速览：软底三卡 + 小图标）、`quote-card`（结论引语）、`divider`（透明底三色菱形虚线）。文字细节仍留在 Markdown 表格/段落里，卡片只做"一眼"的视觉摘要。
- SVG 里字体用 `Georgia, 'Times New Roman', serif`（展示）+ `Helvetica, Arial`（标签）+ `Menlo/Consolas`（等宽）；不要依赖外链字体，GitHub 以 `<img>` 渲染时不会加载外部字体。
- 同色站点的图片来源图版不用加粗白框：纸底一致时图版直接融进页面；若站点的纸底与图底不同（如米色 Teaser vs 白色图版），用 2–2.5px 墨蓝描边 + 轻微错位阴影 + 圆角把它框成"图版卡片"。

## 8. 全站一套字体（实战教训 · 2026-12-17）

**症状**：读者说"字体不统一、看不清"。通常是三件事叠在一起：
1. SVG 看板里写的是**活字** `<text font-family="Georgia, Helvetica, 'SF Mono'">` —— GitHub 以 `<img>` 渲染，外部字体加载不了，每台机器各替换成 Times / Arial / DejaVu，同一张图在不同系统长得不一样；
2. 每块看板各用一套族 + 一堆零碎字号（实测 9.8 / 10.4 / 10.6 / 11 / 11.2 / 12.8 / 13 / 13.2 / 13.5 / 14 …）；
3. 栅格主视觉（teaser / social card）还停在另一套粗黑体，字号按 1280 画布只有 11–15 px —— README 栏宽 ~880，实际缩到 **0.73×**，等于 8–11 px。

**处方**
- 全站的"字"只有三种脸：**display serif（Fraunces，可变 opsz；别用太窄的 Instrument Serif）+ 标签/正文无衬线（Inter）+ 微文案等宽（JetBrains Mono）**。看板、teaser、social card、站点、logo 全部同一套；CJK 只加 fallback，不另起炉灶。
- 所有 SVG 看板用 `fontTools` 把文字转 `<path>`（`SVGPathPen` + `TransformPen`），文件里 **0 个 `<text>`、0 个 `font-family`**；生成脚本放进归档，改字号一键重出。
- 定一个**固定字号刻度**，同类元素跨看板同字号（1200 宽画布实测可用）：
  `kicker / meta 13.5–14 mono600 · section label 15 Inter600 caps · pill 14.5 Inter700 caps · code chip 15 mono700 · card copy 26–27 serif · board title 34–40 serif · big numeral 78 serif · quote 38 serif italic`。
- 大小按 **GitHub 栏宽折算**验算：`显示 px = 画布 px × 0.73`，正文类 ≥ 10 px 显示（≥ 14 画布），脚注 ≥ 8.5 px（≥ 12）。凡是原来看板里 9.8–11 px 的，一律升到 13–15。
- 每块看板写一个 `print` 宽度体检：`x_end + 8 ≤ 右边距`，溢出直接报 warning（实测 matrix 脚注曾整行冲出画布右边）。
- 版式上"左右等重"：masthead 这类横条不要左边两个小字号、右边一个大字号；改成左右各两行、同字号（14 / 13.5），视觉立刻齐。

**验收**：`grep -c "<text" assets/**/*.svg` 必须为 0；把看板按 880 px 宽贴进模拟 README 看一遍；浅/深两套各看一次；`aria-label` 保留。

---

## 9. 单篇论文 README 增补（v2.5）

- **生成表**：从 `results.json` 生成主表、误差表、消融表、迁移表与计数块；所有表由脚本写入，表格单元格里的 `|` 必须转义（`\|`）。
- **正文加粗规则**：凡本文方法的正向数字（主结果、最优值、显著改善项）全部 `**…**`；回归/负向不抢戏。
- **公式**：GitHub 原生 `$…$`；表格里禁止裸 `|` → `\lvert\Delta_t\rvert`；贡献/局限里保持论文口径，不升级成 first/SOTA。
- **代码快照段**：Resources 加 `Code snapshot` 行、导航加 `Code`、加一段 + `<details>` 代码地图表（path | contents），列出 `code/README.md` 与“不含数据集/权重”。
- **长度**：≤350 行；`<details>` 折叠让长表不占屏。
- **单篇 README 骨架**：Mismatch → Method → Components → 主结果账本 → 条件浏览器 → Errors & timing → Ablations → Transfer → Protocol audit & limits → Citation / Code / Contributing / License。

### 8.1 终版口径（通用刻度表）

- **口径**：`text-transform:uppercase` 目标 0；等宽大写只允许 ≤4 词 kicker（画布 ≥14.5px、tracking ≤.06em）；长句一律 Inter 500/600 句式大小写 15–16.5 画布 px。读数：`显示 px = 画布 px × 0.73`。
- **终版刻度（1200 宽画布）**：masthead kicker mono600 15.5 / 副行 Inter500 16.5 / 计数 Inter700 16.5（2×2 等重）；kicker 药丸 mono600 14.5；meta Inter500 15；统计标签 Inter600 15.5；药丸 Inter700 14.5；卡片正文 Fraunces 27/31；看板标题 Fraunces 34/40；数字 Fraunces 72 + 斜体尾 36；引语 Fraunces Italic 38；出处 Inter600 14.5；代码 chip mono700 15；列头/图例 Inter 14.5；脚注 Inter 13–13.5（URL 可用 mono）。表见 `revision-rounds-playbook.md` §4。
- **只看三件事就能过体检**：① `grep -c "<text" assets/**/*.svg` = 0；② 看板贴进 880px 容器 1:1 看（不是放大截图）；③ 生成脚本 `print` 每段宽度不溢出（≤ 右边距）。
- **换 display 字体**（"太窄"）：先 fit 宽度测试 → 选 Fraunces → 按 `revision-rounds-playbook.md` §3 全链重算（logo 锁格、数字 78→72、tail 40→36、teaser h1 56/57、站点 clamp 6.4→5.5vw、colophon 字体名、docs、三张截图）。

## 10. 学术口吻与去工程日志（v2.7）

- **README 里不要 `### News` / `v0.x` / `deployed` / `typeset` / `AI base` / `rounded ink frame`**：版本流水账留在 git 历史。
- **先识别后形容**：开头 1–2 句写清对象与判定条件，再展开；只有口号没有定义的段 = 未完成。
- **给理论构件起名**：核心概念/估计量/设计起短名，命名后可交叉引用、可复述。
- **案例/设计加一列 Identification Limit**：What varies · What is held fixed · What the comparison identifies · What remains unidentified。
- **数字三件套**：点估计 + 区间 + 分母/配对 + 对比名；`pp` 与 `%` 分清；hedge 保留（descriptive / under the stated protocol / not identified）；禁 `proves / novel / first / SOTA`。
- **表列与手稿对齐**：catalog 与表列按论文里的名字；表头 Title Case。
- 完整骨架、句式模板与 before/after 对照：`academic-copywriting.md`；体检：`python3 scripts/copy_lint.py README.md CONTRIBUTING.md CITATION.cff site/index.html` → 0 error。

### 10.1 与站点同步（v2.8）

- 徽章写**一行**（5 枚徽章各占一行会把首屏拉到 5 行高）：`[![A](…)] [![B](…)] …`。
- 目录/导航列全 10 节（01–10 都要有锚点：`#01--…` 用 GitHub 生成的 slug）；别只列 7 节漏 06/07/09/10。
- 构建说明指向 `python3 site/src/build_site.py`（不是 /tmp 里的脚本）。


## 11. 编辑式 SVG + 论文原图双轨（v2.9）

- **选风格是可选项（仅 V2）**：只接论文原图（V0）或沿用既有/用户指定方向（V1）时**跳过选型、不写 brief**。只有需要新视觉方向时才查 `style-library.md`：先用 §2 家族表 + 选型矩阵收窄到 1–3 个族、挑 3 个候选，再定 `1 主 + 1 对比`，写 `templates/docs/style-brief.template.md`（纸鹤工坊 C12 只是案例之一）；不要逐条遍历 140 条，也不要给每篇论文套同一角色。
- **证据层（L0）零改造**：`assets/figures/` 只做 300dpi/WebP 忠实导出；不改色、不重绘、不裁剪轴/图例/误差线、不反转深色；深色下给浅纸卡（`editorial.css` 的 `.evidence-figure`）。重绘只在 `assets/editorial/`，并标 `Schematic · adapted from Fig. X / §Y`、经作者核对。登记 `templates/docs/figure-integrity.template.md`。
- **编辑层（L1/L2）手写 SVG**：1200 宽、描边 2.6–3.4、**所有生成素材透明底（含 hero；画布四角/边缘 alpha=0，不铺全画布不透明背景矩形，卡片/底板内缩留透明边）**、浅/深成对；文字转轮廓（0 活字、0 外部字体）；`<picture>` + `prefers-color-scheme`；每 2–3 个内容块最多 1 张；首屏只有 1 个 hero。
- **内容不减**：美化前后用章节/链接/代码块/表格/BibTeX 清单 diff；插画只增不减；安装步骤与核心数字不被艺术图挤走；长清单优先 `<details>` 或 `docs/`。
- **README 沙箱坑**：GitHub 会把自定义锚点加 `user-content-` 前缀（目录 href 写 `#user-content-…`）；行尾 `<br>` + 换行会变两个 `<br>`；外链 SVG 不继承页面 CSS/currentColor。
- **验收**：真实 GitHub 浅/深截图（`currentSrc` 切到 `-dark.svg`、图片全部加载）+ 390 宽无横向溢出 + `grep '<text\|font-family' assets/*.svg` = 0。完整流程、SVG 工程配方、动效与案例见 `illustration-playbook.md`。
