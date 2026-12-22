---
name: survey-repo-builder
description: |
  综述 / 长文 / 单篇论文的研究项目 GitHub 仓库与项目主页建设：README 首屏与全文、项目网站、teaser 主视觉与 Logo、视觉特效与动效、仓库元数据、数据驱动自动化（README 生成 / LaTeX 证据矩阵或结果表抽取 / 论文文案抽取 / 断链体检）、贡献流程、匿名/合规与宣发节奏。v2.5 新增单篇论文配套仓库 playbook、内容驱动的像标工程（专家评审流程）、LaTeX 公式编译（MathJax SVG）、积极数据强调与可读性/对齐铁律。v2.6 新增多轮返工手册（teaser 保留原则、换 display 字体 playbook、矢量图件替换管线、英文-only 拆除、gh-pages 树比对验证）与 `export_figures.py`。v2.7 新增学术文案重写手册（去工程日志腔、识别叙事、估计量与设计命名、数字写法规范）与 `copy_lint.py`。v2.8 新增前端精修手册（阅读感 / 等高对齐 / 可逆筛选 / 可复现构建 / print）。v2.9 新增风格库（10 族 140 种视觉语言，取自顶会项目页、机构发布页、设计画廊与交互文化真实样本，含选型矩阵与 14 个组合示例）、插画与编辑系统手册（论文原图证据层零改造 + 手写双主题 SVG + README/网站统一 + 站点轻动效）与 editorial 模板；纸鹤工坊为案例之一。v2.9.1 明确风格库是可选菜单：视觉按 V0 仅证据层 / V1 沿用既有或指定方向 / V2 新选方向三档按需进入，仅 V2 查风格库并收窄到 3 个候选，不逐条遍历 140 条，V0/V1 不写 style-brief。v2.9.2 明确：所有生成的插画/编辑层素材（含 hero）必须透明底——画布四角/边缘 alpha=0，不铺全画布不透明背景矩形；卡片/底板内缩并留透明边。
  触发词：综述仓库、单篇论文仓库、论文仓库、companion repo、GitHub 仓库建设、项目主页、project page、README 美化、README 排版、teaser、主视觉、social preview、logo、视觉特效、动效、论文宣传、HF Daily Papers、survey repo、repo audit、仓库体检、Evidence Matrix、证据矩阵、build order、返工、字体太窄、看不清、全大写、删中文、换图、矢量图、gh-pages、学术化润色、文案重写、去工程日志、口吻、copywriting、前端精修、对齐、等高、锚点、scroll-margin、print、筛选复位、build_site、风格库、视觉风格、moodboard、art direction、插画、插画风、手写 SVG、双主题、深色模式图、prefers-color-scheme、论文原图、figure integrity、编辑系统、README 插画、网站动效、动态 SVG、Risograph、Bento、Distill、blueprint、Style Library、系统卡、model card、Tufte、PRISMA、Solarpunk、Cassette Futurism、visionOS、Blue Note、New Wave、桌游规则书、视觉小说、互动教材、数据营养标签。
description_en: |
  Build and polish GitHub repositories and project pages for surveys, long-form papers and single-paper companion repos: README anatomy, project website, teaser and visual effects, identity/logo engineering, repo metadata, data-driven automation (generated README blocks, LaTeX table/evidence-matrix extraction, paper-brief extraction, audit/link-check scripts), LaTeX-to-SVG formula typesetting, positive-result emphasis and readability rules, revision-round playbook (teaser retention, display-font swap, vector-figure pipeline, language removal, deploy verification), academic copywriting/rewriting (dev-log removal, identification framing, quantitative style), copy linter, frontend polish (anchor offsets, equal-height columns, reversible filters, reproducible site builds, print styles), a 140-style visual library across ten families (academic project pages, editorial print, illustration media, digital product, retro web, cultural craft, data/scientific visuals, experimental motion, academic publishing/institutions, games & interactive culture), an illustration & editorial systems playbook (evidence-layer figure integrity, hand-built dual-theme SVG, unified README/site system, motion recipes and QA), editorial starter templates, contribution workflow, anonymity/compliance, and launch promotion. Since v2.9.1 the style library is an optional menu: pick a visual tier first (V0 evidence-only, V1 keep the existing or user-specified direction, V2 choose a new direction); only V2 consults the library, narrows to three candidates and writes a style brief; never walk all 140 styles in one task. Since v2.9.2 every generated illustration / editorial asset (hero included) must use a transparent canvas: alpha 0 at corners and edges, no full-canvas opaque background rect; cards and panels are inset with transparent margins.
---

# Survey Repo Builder（综述 / 长文 / 单篇论文仓库建设）· v2.9.2

把“一篇综述或一篇论文的配套仓库 + 网站 + 视觉 + 宣发”做成一条可复用流水线。规则来自对多个真实研究仓库、项目主页与设计样本的拆解，以及多轮视觉返工与文案重写复盘。**不要凭感觉重造；每页只允许 1 个 signature moment。** 手册覆盖：单篇论文 playbook、像标工程、多轮返工、学术文案重写、前端精修、风格库（可选）与插画/编辑系统；详见 `references/`。

> v2.3 更新：`visual-design.md` §2 Logo / 字标重写为「实战修订版」（字标优先、真字体转轮廓、单墨一色、活到 16px）。
> v2.4 更新：`readme-cookbook.md` §8「全站一套字体」（SVG 看板全部转轮廓、0 个 `<text>`、0.73× 字号折算）。
> **v2.5 更新**：新增单篇论文配套仓库 playbook、内容驱动的像标工程（Part 4）、LaTeX 公式编译与表格抽取脚本。
> **v2.6 更新**：新增多轮返工手册（teaser 保留、换 display 字体、矢量图管线、语言版本清理、部署验证）与 `export_figures.py`。
> **v2.7 更新**：新增学术文案重写手册（去工程日志、识别叙事、数字规范）与 `copy_lint.py`。
> **v2.8 更新**：新增前端精修手册（锚点、等高对齐、可逆筛选、可复现构建、print）。

> **v2.9 更新（2026-12-19，风格库 + 插画/编辑系统）**：
> 1. 新增 `references/style-library.md` —— **10 族 140 种视觉语言**（A 学术项目页 15 / B 编辑印刷 15 / C 插画媒介 17 / D 数字产品 14 / E 复古亚文化 14 / F 文化工艺 14 / G 数据科学 14 / H 混合动效 14 / I 学术出版·机构·技术文档 12 / J 游戏·互动·屏幕文化 11），每条含配方（色/字/形/动）、真实样本、最适合与边界；附六步选型法、14 个组合示例、风格提取配方与 50+ 来源（两轮检索，宁缺毋滥）。样本来自 Look et al. 学术网页设计库（186 项目页 + 50 研究者主页 + 45 README，2025–2026）、NASA Graphics Standards Manual、Anthropic/OpenAI/DeepMind 模型页、Tufte、PRISMA、Quarto/Observable、Awwwards / SiteInspire、GitSkins、Blue Note / New Wave 档案等；**纸鹤工坊只是 C12 案例之一**。
> 2. 新增 `references/illustration-playbook.md` —— 三层模型（L0 证据层论文原图 / L1 解释层 / L2 编辑层 / L3 交互层）；**论文原图零改造守则**（不改色、不重绘、不反转深色、不裁轴/图例/误差线；深色放浅纸卡；重绘只做 Schematic 并登记）；七步法；手写 SVG 工程配方（1200 画布、文字转轮廓、双主题 token、角色/道具/动线、透明底、卫生与预算）；README 集成与 GitHub 沙箱坑（`user-content-*` 锚点、`<br>`、`<picture>`）；网站统一编辑系统与动效配方（暂停、reduced-motion、只动编辑层）；验收清单；v2.8 README 案例复盘。
> 3. 新增 `templates/docs/style-brief.template.md`、`templates/docs/figure-integrity.template.md` 与 `templates/editorial/`（`editorial-tokens.template.json`、`adaptive-picture.template.html`、`svg-scene.template.svg`、`svg-motion.template.svg`、`editorial.css`）；references 14→16，templates 8→9 套，scripts 13 不变。
> 4. `readme-cookbook.md` §11、`website-cookbook.md` §14、`visual-design.md` 顶部接入 v2.9；本仓库 README 与 banner 仅同步 v2.9 的版本号、计数（16 / 13 / 9）、140 风格说明与 v2.9 版本日志，保留原有纸鹤工坊（C12，案例之一）视觉设计不变。

> **v2.9.1 更新（2026-12-19，风格可选修订）**：
> 1. 风格库明确为**可选菜单**：视觉按「V0 仅证据层 / V1 沿用既有或指定方向 / V2 新选方向」三档按需进入；**只有 V2** 才读 `style-library.md`，且只看 §2 家族表 + 选型矩阵，收窄到 1–3 个族、3 个候选，不逐条遍历 140 条。
> 2. V0/V1 **不要求写 `docs/style-brief.md`**，交付说明写明档位与方向来源即可；论文原图 L0 保护与 `docs/figure-integrity.md` 登记在所有档位都适用，编辑层 SVG 工艺与验收只在做编辑层时适用。
> 3. 同步修订：工作流 Phase 4、任务路由（新增「跳过选型」行）、5d 自检、反模式，以及 `style-library.md` / `illustration-playbook.md` / `visual-design.md` / `readme-cookbook.md` / `website-cookbook.md` / `style-brief` 模板的入口措辞；功能模块与文档计数不变。

> **v2.9.2 更新（2026-12-20，生成素材透明底规范）**：
> 1. 明确铁律：**所有生成插画 / 编辑层素材必须透明底**——hero、章节插画、spot、动效 SVG、示意图一律如此；画布四角/边缘 alpha=0，不铺全画布不透明背景矩形。需要卡片/底板时内缩为圆角卡片并留透明边距，让页面白 / `#0D1117` 透出。
> 2. 升级：`illustration-playbook.md` §0/§5.5/§8、`readme-cookbook.md` §11、`website-cookbook.md` §14、`templates/editorial/*` 注释与 `assets/README.md` 同步；`selftest.sh` 增加生成素材透明画布检查（全画布不透明背景矩形直接失败）。
> 3. 本仓库纸鹤工坊 6 组素材保持既有设计（整组都在透明画布上，banner 是内缩圆角卡）；banner/README 版本号与说明同步 v2.9.2，文档计数 16 / 13 / 9 不变。

## 何时使用

- 为综述 / 长文 / **单篇论文** 新建或翻新 GitHub 仓库、README、项目主页、teaser / Logo / social preview；
- 设计"看得进去"的视觉效果：Hero 范式、配色/字体 token、微交互、数据图、**teaser 主视觉**、**内容驱动的 Logo**；
- （可选，仅当需要新视觉方向时）给论文仓库/网站**选视觉风格**——从 140 种风格库的家族表 + 选型矩阵收窄到 3 个候选，写选型 brief；以及**手写双主题 SVG 插画**并把 README/网站做成同一套编辑系统（含站点轻动效）；
- **保护论文原图**：把已有 Figure/表/视频放进仓库与网站，只做忠实导出，不被风格化改写；
- 设计证据矩阵 / 结果账本的数据层与生成脚本；
- 为论文页面编译 LaTeX 公式、给积极数据加粗、做可读性与对齐返工；
- 准备上线与宣发物料（HF Daily Papers、X、公众号、知乎、小红书、B站）；
- 复盘竞品"抄什么、不抄什么"、排建设顺序、做仓库体检。

## 七条铁律

1. **单一事实源**：数字、结论、图注只能来自论文源文件（`main.tex`）或其生成的数据层；拿不准写"see §X"，不新造数字。**多份稿件导出并存时先对齐投稿 PDF 再抽数**（单篇必做，见 playbook §1）。
2. **口径不高于论文**：论文写 "editorial checks only / unresolved"，仓库和网站也照写；禁止"first / only / accepted"；主协议与附录归档（exploratory）严格分层并逐处标注。
3. **匿名红线**：稿件为 `Anonymous Author(s)` 时，全仓库/网站/图片/元数据不得出现姓名、单位、邮箱、致谢、个人主页、微信、ORCID、"accepted"；发布前 `repo_audit.py --anonymous` + grep 双扫；文件名别用 `@`（会被当邮箱）。
4. **素材可溯源 / 证据图优先**：每张图/字体/截图登记来源与许可；AI 图留 prompt 记录；第三方素材必须署名；**图中文字一律后贴**，不让生图模型写长句；Logo 的几何留在生成脚本里。**论文原图默认只做忠实导出，不改色、不重绘、不反转深色**；自绘 SVG 只进编辑层（`illustration-playbook.md` §2）。
5. **生成而非手写**：会变的数字/目录/矩阵/表/公式用脚本从数据层生成，`<!-- BEGIN/END -->` 标记 + CI `--check`；下游（README 表、看板 SVG、teaser、站点 JS 与静态表）全读同一份 JSON。
6. **首屏定生死**：手机首屏（≈600px）必须出现 Logo/标题、一句话、徽章、teaser、TL;DR 与 3 个数字；任何改动先过这一条；固定顶栏 + 二级目录会吃掉 ≥110px，记得给 hero 加 padding。
7. **不作弊、不空转**：不买星/互投/群发/双盲期宣传；不为"数据驱动"而数据驱动——条目 <150 且团队 <3 人时，静态 README + 单文件站更优（单篇论文一律先 A 档单文件站）。

## 排版与强调铁律（v2.5 新增，用户返工最多）

1. **零全大写小字**：交付页 `text-transform:uppercase` 计数 = 0；标签/说明/导航/表头全部句式大小写 Inter 500/600（12–14.5px），等宽只给数字/代码/公式，衬线只给大标题/大数字/引语。顶栏导航 ≥14px（移动端 ≥13.5px），正文 16.5–16.8px，lede 18–19px。
   > 例外（同一项目内保持一致）：允许 ≤4 个词的等宽大写 kicker 作为品牌语气，但画布 ≥14.5px（css ≥11px）、tracking ≤.06em；**长于 4 个词的句子一律 Inter 句式大小写 15–16.5px**（画布）——masthead 第二行、统计标签、脚注、引用出处都属于长句。画布 1200 在 GitHub 栏宽 880 下是 ×0.73，画布 14px ≈ 屏显 10.3px。
2. **积极数据必须加粗抓眼**：属于本文方法、优于基线的数字一律加粗并着色（站点 `.win` 青绿 / `.win-b` 蓝 / `.bad` 仅回归；README `**…**`）；账本加 `Δ vs baseline` 列、主方法行加底色 + `Proposed` 徽标；生成表主方法整行 + 各列最优加粗；JS 与 `<noscript>` 静态表两条路径都改。
3. **公式必须 LaTeX 编译**：不要 `<sub>/<sup>` 手搓；`formulas.json` → MathJax SVG（`currentColor`、id 唯一）内联；README 用 `$…$`（表内禁裸 `|`）；嵌进手写 SVG 时 `xlink:href`→`href`；行内公式外不要套裸括号。
4. **对齐按块验收**：主图通栏上下排（≥2× 半栏宽），不要塞半栏；卡片组用等高栅格（`stretch` + `height:100%` + `.grow`）；两栏引用/资源区用 `flex:1` + `grid-auto-rows:1fr` 顶底同线；同排公式盒固定高度；图廊 `stretch`；`two-col` 图文 `align-items:center`；窄屏单列。
5. **像标从论文母题长出来**：先写一句设计命题 → 6–10 个候选渲染 16–120px 一张表 → 品牌 / 领域 / 字体三专家并行两轮 → 单墨 + 单点缀色锁格（tile = 1.18×cap，gap = 0.30×tile，tile 底压基线）；像标必须"一个想法 + 活到 16px"，域内专家抓概念性错误（如把论文里的维度/结构画错）。

## 写作与学术口吻铁律（v2.7 新增）

1. **README / 站点是论文的延伸，不是工程日志或宣传页**：删 `### News`、`v0.x`、`deployed`、`typeset`、`AI base`、`rounded ink frame`、`shipped`、感叹号、emoji 堆砌；提交历史/Release 才是 changelog。图片说明写读者视角（`Click to inspect`），不写实现。
2. **先给识别（identification）再给形容**：开头用 1–2 句讲清对象与判定（对象是什么、判定条件是什么、比较的边界在哪），再展开。只有口号没有定义的段落 = 未完成。
3. **给理论构件起名字**：估计量、设计、概念各自起短名，并为每个给出 operational definition 与 target estimand。命名 → 可交叉引用 → 读者能复述。
4. **每个案例/设计都要写 "Identification Limit / What remains unidentified"**：四拍句式 —— What varies · What is held fixed · What the comparison identifies · What remains unidentified。
5. **数字三件套**：点估计 + 区间 + 分母/配对 + 对比名（`<estimate> (<CI>; <n>/<N> pairs)`）；`pp` 与 `%` 分清；hedge 保留（descriptive / under the stated protocol / not identified）；禁用 proves、novel、first、SOTA。
6. **结构可检索**：编号 01–10 保留；表列与手稿表一致；表头 Title Case；README / 站点 / CONTRIBUTING / CITATION 用同一套术语与数字（站点 kicker 与 README 小节名对齐）。
7. **收尾**：`python3 scripts/copy_lint.py README.md CONTRIBUTING.md CITATION.cff site/index.html` → 0 error；改站点文案改 `assets/derived/site-v3/` 源再 `build_site.py`，不要手改单文件。

## 风格与图像铁律（v2.9 新增；v2.9.1 明确「风格可选」）

**先定视觉档位——不是每个任务都要选风格**：

| 档位 | 何时进入 | 是否查 `style-library.md` / 写 `docs/style-brief.md` |
| --- | --- | --- |
| **V0 仅证据层**（默认最低档） | 没有视觉需求、论文图本身够用、赶投稿 | **不查、不写**；只做 L0 原图忠实导出 + 干净排版，编辑层插画 0 张也成立 |
| **V1 沿用既有方向** | 用户给了参考图/指定画风，或项目已有视觉 | **不查、不写**；直接沿用既有方向，不重新选型 |
| **V2 新选方向** | 用户明确要「选风格/换风格/做视觉识别/重设计」，或现有视觉确实不够用且用户同意 | **才查、才写**；只看 §2 家族表 + 选型矩阵，收窄到 1–3 个族、3 个候选，定 `1 主 + 1 对比` |

1. **风格可选，选型要窄（仅 V2）**：默认落在 V1（有既有方向）或 V0（没有视觉需求），**不选型不扣分、不强制 style-brief**。只有 V2 才读 `style-library.md`：先按仓库类型看 10 行家族表 + 选型矩阵，收窄到 1–3 个族，只挑 **3 个候选**（2 主 + 1 对比，或 1 主 + 2 对比）打分，再写 `docs/style-brief.md`。**不逐条遍历 140 条、不把全库清单倒给用户、不在每个任务里重做选型**。纸鹤工坊只是 C12 案例之一，不把任何一套画风/角色当固定皮肤；有新方向时检验：遮住标题只留视觉，像不像「上一篇的熟面孔」。
2. **证据层（L0）零改造**：论文 Figure/表/视频只做 300dpi PNG + WebP 忠实导出；不改色、不生成重绘/超分、不裁坐标轴/图例/误差线/子图编号、不反转深色、不用插画替代 Results 图。深色下证据图放浅纸卡（`#FFFDF8`），caption 保留原文口径。
3. **三层分轨**：`assets/figures/`（L0 证据）与 `assets/editorial/`（L1/L2 自绘）分离、不同名；L1 重绘必须标 `Schematic · adapted from Fig. X / §Y`、经作者核对、不进 Results，默认不做重绘；登记 `docs/figure-integrity.md`。
4. **编辑层手写 SVG，所有生成素材必须透明底**：1200 宽、描边 2.6–3.4；**画布四角/边缘 alpha=0，绝不铺满全画布的不透明背景矩形（hero 也不例外）**；需要卡片/色板/衬线卡时内缩并留透明边距，让页面白/`#0D1117` 透出；浅/深成对（独立色板，不做反色）；全部文字转轮廓（0 活字、0 `font-family`）、无外链图片/脚本/字体；`<picture>` + `prefers-color-scheme`；一页 1 个 hero，每 2–3 个内容块 ≤1 张，总预算见 playbook。
5. **README 美化不伤内容**：先抽「章节/链接/代码块/表格/图片」清单，完成后 diff；插画只增不减，事实、图注、数字、代码块、BibTeX、许可、限制说明不得被删；首屏 ≤600px 有标题 + 一句话 + 徽章 + 关键视觉，安装步骤不被艺术图挤走。
6. **网站与 README 同一套编辑系统**：同 token、同母题、同章节名与数字；证据图 `.evidence-figure`（浅纸卡）/ 编辑图 `.editorial-figure` 分 DOM；只在站点用内联 SVG 做轻动效，只动编辑层与 UI 反馈；动效不承担唯一信息，`prefers-reduced-motion` 全静态、>5s 循环可暂停。
7. **真实渲染验收**：GitHub 会把自定义锚点加 `user-content-` 前缀（目录 href 对齐）；`<br>` 行尾别接软换行；必须用真实 GitHub 页面浅/深各截一次并核对 `currentSrc` 与全部图片 `naturalWidth>0`，另看真 390 宽无横向溢出。

## 工作流（Phase 0 → 8）

| Phase | 做什么 | 产出 | 手册 |
| --- | --- | --- | --- |
| 0 约束底账 | 匿名/署名状态、可公开物、口径上限、**唯一事实源（对齐投稿 PDF）**、素材许可、分工；填数字账本 | `docs/constraints.md`、`asset-provenance.md`、`data-dictionary.md` | `anonymity-compliance.md`、`templates/docs/` |
| 1 定位命名 | 仓库名、one-liner（≤120 字符）、tagline、3 个数字、3 根支柱（单篇：三机制）、10–15 topics | 定位卡 | `paper-to-copy.md`、`readme-cookbook.md` |
| 2 README | 首屏七件套 → 正文模块 → 尾部；≤350 行；长文拆 `docs/`；单篇：5 张生成表 + 代码地图；可选编辑层插画不挤证据 | `README.md` | `readme-cookbook.md`、`templates/README.template.md` |
| 3 网站 | 档 A 单文件页 / 档 B 数据驱动交互站；head 元数据、无障碍、Pages；单篇：两份账本 + 公式 | `site/index.html` 等 | `website-cookbook.md`、`single-paper-repo-playbook.md`、`templates/index.template.html` |
| 4 视觉与插画（按需，先定 V0/V1/V2） | **所有档位**：先接论文原图（L0 零改造，登记 `docs/figure-integrity.md`）→ **按档位**：V0 不加编辑层；V1 沿用用户/既有方向（不查风格库）；V2 才读 `style-library.md` 的家族表 + 选型矩阵、收窄到 3 个候选、选 1 主 + 1 对比并写 `docs/style-brief.md` → 需要编辑层时手写双主题 SVG（0 活字/**所有素材透明底、卡片内缩**/`<picture>`）→ 1 个 signature moment → teaser/Logo/social preview → 10 秒自检；**Logo 按 Part 4 走候选表 + 专家评审** | `assets/figures/*`（证据）、`assets/editorial/*` + `assets/src/*`（编辑层，可选）、`docs/style-brief.md`（仅 V2）、`docs/figure-integrity.md` | `illustration-playbook.md`、`visual-design.md`；`style-library.md` 与 `templates/editorial/` 仅 V2 / 做编辑层时用 |
| 5 元数据卫生 | Description、Topics、Homepage、Social preview、LICENSE、CITATION.cff、CONTRIBUTING、Issue/PR 模板、Release | 仓库设置 + 文件 | `templates/`、`anonymity-compliance.md` |
| 6 自动化 | generate_readme / extract_matrix 或 extract_results / paper_brief / bind_site_data / check_links / repo_audit + CI + Pages | `scripts/*`、`.github/workflows/*` | `website-cookbook.md` §6、`templates/workflows/` |
| 7 发布宣发 | 匿名→实名切换、HF Daily Papers、X、公众号、知乎/小红书/B站、awesome PR | 发布包 | `promotion.md`、`templates/promo.template.md` |
| 8 维护 | 2–4 周：收 PR、回 issue（≤72h）、更 News/计数、季度断链巡检 | 维护记录 | `build-sequence.md` |

> 需要"从空目录一路做到 Release"的逐步清单，直接读 `references/runbook.md`（附录 F 是单篇变体）；单篇论文从 Phase 0 起读 `references/single-paper-repo-playbook.md`。

**门禁**：每阶段收尾跑 `bash scripts/selftest.sh` 与 `python3 scripts/repo_audit.py <repo> [--anonymous] [--strict]`，有 FAIL 不进下一阶段。视觉门禁另跑 `illustration-playbook.md` §8（证据图完整性 + SVG 技术 + 真实 GitHub 双主题截图）。

## 实证建设顺序（7 天节奏，详见 `references/build-sequence.md`）

| 天 | 产出 | 依据 |
| --- | --- | --- |
| D0 | 数字账本 + README 首屏 + LICENSE/CITATION/CONTRIBUTING + Issue/PR 模板 | Reliable SE D0 带 Issue/PR 模板；code-as-harness D0 带 CONTRIBUTING+主图 |
| D1 | Teaser 主视觉 + Logo + social preview | 可先出 2 版 teaser 比较；Logo 走「候选表 + 三专家两轮」 |
| D2–3 | 单页站（叙事 + 元数据 + Pages + 无障碍） | 先用单文件站；数据量与维护人力够再上数据驱动站 |
| D3–4 | 数据层 + 生成脚本 + `--check` CI | LaTeX 表 → JSON；生成脚本与 CI 同步进仓库 |
| D4–5 | 交互 v1 或 walkthrough；走一遍 PR→CI→merge | 先做主结果账本/矩阵浏览；再补筛选与深链 |
| D6 | 全套检查 + Release `v0.1` | `repo_audit.py --anonymous --strict` 0 FAIL |

## 任务路由

| 诉求 | 先读 | 动作 |
| --- | --- | --- |
| **从零建仓库（综述/总流程）** | `references/runbook.md` | 按 Phase 0→10 逐步执行；`scripts/new_repo.py` 一键脚手架 |
| **单篇论文配套仓库** | `references/single-paper-repo-playbook.md` | 源版本核对 → `extract_results.py` → 账本/浏览器 → `code/` → 公式 → 对齐 → 交付自检 |
| 建/改 README | `references/readme-cookbook.md` | 首屏七件套；生成表（单篇带 Δ 列）；`$…$` 公式；≤350 行 |
| 做网站 | `references/website-cookbook.md` + `visual-design.md` | 选档 A/B；套 token 与组件；补 head 元数据；公式/对齐/QA 看 §10 与 Part 4 |
| 做视觉 / teaser / 动效 | `references/visual-design.md`（**需要新方向才加 `style-library.md`**） | 先定档：V0 只接证据层；V1 沿用既有/指定方向（不查风格库）；V2 才按选型矩阵收窄到 3 个候选并写 brief（纸鹤工坊 = C12 案例之一）→ Hero 5 范式选 1 → 证据图先原样接入 → teaser 原型 A/B/C/D → 文字后贴 → 动效预算 → 10 秒自检 |
| **选风格 / 定视觉方向 / 风格库（仅 V2）** | `references/style-library.md` + `templates/docs/style-brief.template.md` | 不遍历 140 条：先按仓库类型看 §2 家族表，收窄到 1–3 个族，只挑 3 个候选 → 7 项打分 → 选 1 主 + 1 对比 → 写 `docs/style-brief.md`；纸鹤工坊只是 C12 案例之一 |
| **只接论文原图 / 沿用现有视觉 / 没提风格** | `illustration-playbook.md` §2 + `visual-design.md` | **跳过风格选型（V0/V1）**：不读 `style-library.md`、不写 style brief；只登记 `figure-integrity`，沿用既有或用户指定视觉，除非用户明确要新方向 |
| **美化 README / 手写 SVG 插画 / 双主题图** | `references/illustration-playbook.md` §3–§6 + `templates/editorial/` | 盘点内容（before 清单）→ 保护 L0 原图 → 画布/描边/透明底/文字转轮廓 → 浅深成对 + `<picture>` → 真实 GitHub 浅/深 + 390 验收；纸鹤工坊仅案例 |
| **论文原图入库 / 怕破坏原图 / 深色图发白** | `illustration-playbook.md` §2 + `templates/docs/figure-integrity.template.md` | L0 忠实导出（300dpi PNG + WebP）；不改色/不重绘/不反转；深色放 `#FFFDF8` 浅纸卡；`assets/figures/` 与 `assets/editorial/` 分离；登记 manifest |
| **站点动效 / README→网站编辑系统** | `illustration-playbook.md` §7 + `website-cookbook.md` §14 + `templates/editorial/svg-motion.template.svg` | 同 token/母题/章节名/数字；证据图浅纸卡不反色；站点内联 SVG 轻动效（draw/float/blink），只动编辑层与 UI；reduced-motion 全静态、>5s 可暂停；无 CLS |
| **重做 Logo / 像标被否** | `references/visual-design.md` Part 4 | 抽论文母题 → 写设计命题 → `logo_lab` 候选表（16–120px）→ 三专家并行两轮 → 单墨 + 单点缀锁格（tile 1.18×cap、gap 0.30×tile、底压基线） |
| **公式编译** | `single-paper-repo-playbook.md` §6 + `scripts/tex2svg.js` | `formulas.json` → MathJax SVG（`currentColor`、id 唯一）→ `{{TEX:key}}` 替换；README `$…$`；手写 SVG 嵌公式用 `href` |
| **加粗/可读性/对齐返工** | `visual-design.md` Part 4 §4.2–4.4 | 零 uppercase；Inter 句式标签 + 字号下限；`.win/.bad`；等高 bento/通栏主图/双栏同底 |
| **多轮返工 / 用户说丑 / 太窄 / 看不清** | `references/revision-rounds-playbook.md` §1–§4 | 按 §1 表对症状；先回滚到上一版被接受的版本，只改被点名的元素；“统一风格”≠换媒介（保留吉祥物/插画） |
| **文案学术化 / 去工程日志 / 润色** | `references/academic-copywriting.md` + `scripts/copy_lint.py` | 删 News / v0.x / deployed / typeset / AI base；按 §3 骨架重写（TL;DR → Contributions → 核心概念/估计量 → 案例的 Identification Limit → 设计 → catalog）；数字带区间与分母；跑 `copy_lint.py` 0 error |
| **前端精修（锚点 / 等高 / 筛选 / print / 构建）** | `references/frontend-polish-playbook.md` | 用数字说话：scroll-margin ≥ 顶栏+28；两栏高度差 < 24px；可逆筛选（Reset + ×，空态 Clear 不算出口）；record 抽整宽 + stage-foot；负 margin 去掉；`site/src` 入仓 + `build_site.py --check` + pages 不发布 src |
| **论文图更新（矢量 PDF 替换图件）** | `references/revision-rounds-playbook.md` §5 + `scripts/export_figures.py` | 先 diff `paper_brief` / `extract_matrix`；`pdftoppm -r 300` → 裁 bbox+26px → PNG + webp 2000（README）/ 1800（站点内联）；文件名不变 |
| **删语言版本（英文-only）** | `references/revision-rounds-playbook.md` §6 | 删 `README.zh-CN.md` + 切换行；站点删 `.lang` / `ZH` 字典 / `applyStaticLang` / 语言检测 / CJK CSS；CJK 扫描 = 0；重拍 hero |
| 找参照 / 抄什么 | `references/examples-and-evidence.md` | Part 1 深拆要点（EAG/Zeyu/竞品）；Part 2 16 实例分族表 |
| 从论文抽文案 | `references/paper-to-copy.md`、`scripts/paper_brief.py` | 跑 `paper_brief.py main.tex --out docs/paper-brief.md`；核对摘要宏解析；按故事原子表填 5 层文案 |
| 排建设顺序 | `references/build-sequence.md` | 7 天节奏；小团队静态优先 |
| 数据层 / 自动化 | `website-cookbook.md` §5–6、`single-paper-repo-playbook.md` §2、`scripts/` | JSON schema → 生成脚本 → `--check`；`extract_matrix.py`（综述）/ `latex_tables.py`（通用表 dump）/ `extract_results.py`（单篇实例）；站点绑定 `bind_site_data.py` |
| 审稿期上线 | `references/anonymity-compliance.md` | 匿名扫描、占位作者、去身份线索；`@` 文件名、禁用词字面量、占位 commit 三坑 |
| 准备宣发 | `references/promotion.md` | 平台机制（HF 14 天/首帧视频、X 链接放回复、公众号首发、小红书权重、arXiv 月额度）+ T-7→T+14 文案 |
| 继续某个综述项目 | `references/survey-blueprint.md` | 按 M0→M5 推进（结构、首屏草稿、矩阵抽取、色板、里程碑） |
| 体检 / 断链 | `scripts/repo_audit.py`、`scripts/check_links.py` | 修到 0 FAIL / 0 WARN |
| 验证 skill | `bash scripts/selftest.sh` | 模板拼装临时仓库 → 脚本全跑通 → `SELFTEST OK` |

## 反模式（看到就停）

- ❌ 与成熟清单比条目数；小团队硬上数据驱动；单篇论文上 Vite/React。
- ❌ 首屏 3 张图 / 2 个视频 / 10+ 徽章；营销紫渐变 + 满屏 emoji；渐变字整段；粒子 + 3D 倾斜 + 扫光叠加。
- ❌ 未署名第三方素材、未授权字体、带 EXIF 的身份信息；hover 放大导致布局跳动。
- ❌ 只做页面不做分发；双盲期宣传；买星/互投；匿名期放 PDF。
- ❌ 把"目录更新"写成"论文已更新"；把 editorial check 写成 verified；把 exploratory 当主结果。
- ❌ 手写计数、手写长目录；生图模型写长句；从旧版导出抄数字。
- ❌ **全大写小字 mono 标签**（"很丑、可读性差"）；导航 <14px；积极数据不加粗（"一点没有看头"）。
- ❌ **公式用 `<sub>/<sup>` 手搓**或纯文本；`{{TEX:}}` 残留、`MJX-` id 重复、SVG 里 `xlink:href` 没改 `href`。
- ❌ **主图塞半栏**；1+3 高低列 bento；Citation 两栏底不齐；公式盒不等高；靠 `nowrap` 硬挤溢出。
- ❌ **抽象分叉/门框/圆环/写实骨架当 Logo**（非读成盆栽禁止就是 24px 糊掉）；锁格三色以上；蓝斜体字标；eyebrow 比字标宽。
- ❌ 文件名 `@2x.png`；docs 里逐字列禁用词；占位 Initial commit 带真名。
- ❌ **为“统一风格/色块不一致”把已交付的插画/吉祥物重画成扁平矢量**（用户原话：“太丑了，我的 Agent 小人呢？”）→ 只加外框 + 轻校正；删已接受资产前先问。
- ❌ **display 衬线选得过窄**（Instrument Serif 类）→ 标题又瘦又窄；先做“按栏宽 fit”的宽度测试再定（Fraunces 优先）。
- ❌ 换字体/换图/换 teaser 漏改 **alt、hero figcaption、JS 图注、colophon 字体名、docs**；或把看板做成活字 `<text>`。
- ❌ 把 `--window-size=390` 的 headless 截图当真 390；`curl` 60s 超时当站点挂了（用 `--compressed` + 100s + 重试，或 `git fetch gh-pages` 树比对）；只等 Deploy 不等 `pages-build-deployment` 就下结论。
- ❌ 用户说“这个不要”却把它“美化保留”；说“删中文”却只删 README、留着站点的 ZH 字典。
- ❌ **工程日志腔**：README 里 `### News`、`v0.9 — teaser restored…`、`deployed to GitHub Pages`；图注 `AI base · typeset`；正文写 `rounded ink frame / cream grade`。
- ❌ **只有口号没有识别**：没有定义、没有符号、没有 "what the comparison identifies / what remains unidentified"；案例/设计不写识别限度；估计量/设计不起名。
- ❌ **数字裸奔**（无对比名 / 分母 / 区间，`pp` 与 `%` 混用）；把 descriptive 写成 `proves`；`novel / first / SOTA` 营销词。
- ❌ **站点与 README 两套说法**（kicker、标题、数字不一致）；直接手改 `repo/site/index.html` 覆盖构建源。
- ❌ **固定顶栏但 `scroll-margin-top` 还是 56px**（锚点跳过去被盖住）；两栏区块高度差几百 px 不修；`margin:0 -8px` 让整行比容器宽 8px。
- ❌ **筛选/定位/搜索只有一个"空态里的 Clear"** → 有行时没有出口；搜索框不隐藏浏览器原生 cancel；状态栏显示被小写化的 query。
- ❌ **构建源只存在 `/tmp`**（重启即失）；`pages.yml` 把 `site/src/` 也发布到 gh-pages；改了 `site/src/*` 忘了 `build_site.py` 就提交。
- ❌ 没有 print 样式（打印出一堆界面外壳、滚动表被截）；下标写成字面 `Y_K`；pill 里的 `<sub>` 把胶囊撑高。

- ❌ **把风格库当必经流程**：每个任务从 140 条逐族过一遍、把全部风格清单倒给用户选、没有视觉需求也强制选 1 主 + 1 对比或必写 style-brief；V0/V1 本该直接跳过选型。
- ❌ **把纸鹤工坊（C12）或任何一套风格当固定皮肤**：每篇论文都套同一个角色/画风，不按论文的图、动作、读者与场合重新选型。
- ❌ **改论文原图来迁就设计**：为统一风格给 Figure 调色/加渐变/生成重绘/超分，裁掉轴标签、图例、误差线、子图编号，深色模式 `filter: invert()`，或用插画替代 Results 图。
- ❌ 证据图与编辑 SVG 混放/同名；重绘示意图不标 `Schematic`、不经作者核对、放进 Results。
- ❌ 美化 README 时删事实、图注、代码块、表格、BibTeX、限制说明；首屏塞 2+ 大图 / 10+ 徽章；安装步骤被艺术图挤到第 4 屏。
- ❌ 自绘 SVG 留有活字/系统字体依赖、外链字体/图片/脚本、整块铺满画布的不透明背景板与页面割裂（hero 也不例外）；双主题只做反色；外链 SVG 里用 `currentColor`/页面 CSS 变量。
- ❌ 站点动效全屏无限循环且不可暂停、不尊重 `prefers-reduced-motion`、动证据图/结果表/数字，或动效成为唯一信息通道。

## 交付自检

1. `bash scripts/selftest.sh` → `SELFTEST OK`（改过脚本/模板时）。
2. `python3 scripts/repo_audit.py <repo> --anonymous --strict`：0 FAIL / 0 WARN（WARN 解释或修掉）。
3. `python3 scripts/check_links.py README.md site/index.html`：无 4xx/5xx（badge 域默认跳过）。
4. 数据层 `--check` 全绿：综述 `extract_matrix --check`；单篇 `extract_results --check`；`generate_readme --check`；站点单文件构建的资产内联检查由站点自身 `build_site.py --check` 负责。
5. **排版体检**：`grep -c "text-transform:uppercase" site/index.html` = 0；nav 字号 ≥14px；积极数字在 README/站点/静态表三处都加粗；公式 `{{TEX:` 0 残留、`MJX-` id 无重复、README `$…$` 无裸 `|`。
5b. **文案体检**：`python3 scripts/copy_lint.py README.md CONTRIBUTING.md CITATION.cff site/index.html` → 0 error（dev-log 词、版本号、News 标题、typeset / AI base、感叹号、营销词、占位符）；关键数字抽查 5 个是否都带分母/区间/对比名。
5c. **前端体检**（`references/frontend-polish-playbook.md` §8）：锚点不被顶栏遮（scroll-margin ≥ header+28）；两栏区块高度差 < 24px；筛选/定位有 Reset 出口；小屏 560 规则；`--print-to-pdf` 看打印；`python3 site/src/build_site.py --check` 通过、gh-pages 无 `src/`。
5d. **风格与插画体检**（`illustration-playbook.md` §8）：先写明本轮档位——**V0/V1 不要求 `docs/style-brief.md`**（交付说明写「沿用既有/用户指定/仅证据层」即可）；仅 V2 要求 `docs/style-brief.md` 记录 1 主 + 1 对比 ID（纸鹤工坊只是 C12 案例之一）。只要有论文原图：`docs/figure-integrity.md` 已登记 L0 证据图且无改色/重绘/关键区裁切。有编辑层时：`assets/figures/` 与 `assets/editorial/` 分离；SVG XML 合法、0 `<text>`/`font-family`/外链、id 唯一、**所有生成素材透明底（含 hero；四角/边缘 alpha=0、0 个全画布不透明背景矩形，卡片内缩留透明边）**、浅/深成对、生成 md5 可复现；README 美化前后内容清单 diff 无丢失；真实 GitHub 浅/深截图（`currentSrc` 切换、图片全加载）+ 真 390 宽无横向溢出 + `user-content-*` 锚点可跳。
5e. **站点编辑/动效体检**：站点与 README 同 token/母题/章节名/数字；证据图 `.evidence-figure` 深色浅纸卡未反色；编辑图 `.editorial-figure` 独立；动效只动编辑层/UI，`prefers-reduced-motion` 全静态、>5s 循环可暂停、键盘可达、无 CLS；内联 SVG 预算达标。
6. **视觉体检**：所有生成 SVG `<text>` = 0、`font-family` = 0；截图 1280 全页浅/深（`--force-prefers-reduced-motion`）+ 真 390（iframe 壳）+ reduced-motion 各看一眼；过 `visual-design.md` 10 秒自检与 Part 4 对齐清单。
7. **匿名 grep**（`references/anonymity-compliance.md` §1/§5）；文件名无 `@`；`docs/` 无禁用词字面量；历史作者匿名。
8. **线上一致**：`curl -s --compressed --max-time 120 <pages-url> | cmp - site/index.html`；Pages 干净 URL；`/data/results.json` 与 `og:image` 200；CI（Repo checks / Deploy site / pages-build-deployment）绿。
9. 交付目录根 `README.md` 追加本轮"改了什么 / 怎么验证 / 待确认"时间线。
10. 多轮返工后按 `references/revision-rounds-playbook.md` §9 收尾：provenance（版本 + retired）、News、`assets/derived/<name>-vN/`、`build_site.py` 指向的 CSS 文件名、gh-pages 树 / 字节比对、workspace 日志。

## 文件地图

**references/**（16 份）
- `runbook.md` — 从零到上线的全流程手册（Phase 0–10、Gate 门禁、命令速查、坑 1–34、占位模板、**附录 F 单篇变体**）
- `revision-rounds-playbook.md` — **v2.6 新增**：多轮视觉返工复盘（§1 类型学 19 条、§2 teaser 保留原则 + 外框/奶油校正 CSS、§3 换 display 字体 playbook、§4 刻度与大小写例外、§5 矢量图件替换管线、§6 英文-only 拆除、§7 单文件站与 headless 验证、§8 交接提示词、§9 每轮收尾）
- `academic-copywriting.md` — **v2.7 新增**：学术文案重写手册（§1 六病六解、§2 触发条件、§3 12 段骨架、§4 句式模板、§5 数字规范、§6 before/after 对照、§7 SOP、§8 反模式、§9 验收 10 条）
- `frontend-polish-playbook.md` — **v2.8 新增**：前端精修手册（§1 症状→数值表、§2 等高/对齐 CSS 配方、§3 可逆筛选、§4 可复现构建 src 入仓、§5 print/小屏、§6 README 同步、§7 QA、§8 验收、§9 好提交）
- `style-library.md` — **v2.9 新增**：10 族 140 种视觉语言（学术项目页 15 / 编辑印刷 15 / 插画媒介 17 / 数字产品 14 / 复古亚文化 14 / 文化工艺 14 / 数据科学 14 / 混合动效 14 / 学术出版·机构·技术文档 12 / 游戏·互动·屏幕文化 11）+ 六步选型 + 14 个组合示例 + 提取配方 + 50+ 来源（**可选菜单**：仅 V2 才查；先看家族表 + 选型矩阵收窄到 3 个候选，不逐条遍历；纸鹤工坊 = C12 案例之一）
- `illustration-playbook.md` — **v2.9 新增**：插画与编辑系统手册（L0/L1/L2/L3 三层模型、论文原图完整性守则与深色浅纸卡、七步法、手写 SVG 工程配方、双主题、README 集成与 GitHub 坑、站点动效、验收 5 组、v2.8 案例复盘）
- `single-paper-repo-playbook.md` — **v2.5 新增**：单篇论文配套仓库 playbook（源版本核对、LaTeX 表→JSON、账本/浏览器、代码快照、公式编译、加粗、可读性、对齐清单、QA 命令、交付自检）
- `visual-design.md` — Part 1–3 品牌/teaser/token/特效；**Part 4（v2.5）**：内容驱动像标工程（三专家两轮、锁格配方）+ 可读性/强调/对齐铁律
- `readme-cookbook.md` — 首屏七件套、模块、片段、写作规则、§8 全站一套字体、**§9 单篇生成表与代码地图**
- `website-cookbook.md` — 两档方案、head 元数据、无障碍、部署、数据层、自动化、**§10 单篇论文站增补（公式/真 390 截图/Pages 坑）**
- `paper-to-copy.md` — 论文→故事原子→5 层文案；**§7 单篇事实账本与源版本核对**
- `anonymity-compliance.md` — 匿名红线、许可、署名、事实纪律、**§5 实战踩坑**
- `promotion.md` — 平台机制与 T-7→T+14 时间线文案
- `survey-blueprint.md` — 综述仓库通用结构、首屏草稿、矩阵抽取、色板、里程碑
- `examples-and-evidence.md` — 案例深拆与 16 实例分族
- `build-sequence.md` — commit 级建设顺序与 7 天节奏

**templates/**（9 套）：`README.template.md` · `CONTRIBUTING.template.md` · `CITATION.template.cff` · `index.template.html` · `issue_*.md` · `promo.template.md` · `docs/`（constraints / asset-provenance / data-dictionary / **style-brief** / **figure-integrity**）· `workflows/`（repo-checks / pages / links）· **`editorial/`（`editorial-tokens.template.json` · `adaptive-picture.template.html` · `svg-scene.template.svg` · `svg-motion.template.svg` · `editorial.css`）**

**assets/**：本 README 的 6 组浅/深 SVG（`banner*`、`atelier*`、`pipeline*`、`rules*`、`toolkit*`、`start*`）+ 生成器 `assets/src/{artlib,motifs,scenes,build_art}.py` + `assets/README.md`

**scripts/**：`new_repo.py` · `bind_site_data.py` · `repo_audit.py` · `generate_readme.py` · `extract_matrix.py` · `paper_brief.py`（v2.5：单篇稿补丁）· **`latex_tables.py`（v2.5：LaTeX 表 → 行 JSON，按 label 输出）** · **`tex2svg.js` + `math_svgs.py`（v2.5：LaTeX → MathJax SVG 内联管线）** · `check_links.py` · **`export_figures.py`（v2.6）** · **`copy_lint.py`（v2.7：公共文案 lint —— dev-log / 实现黑话 / 营销词 / 感叹号 / 占位符）** · `selftest.sh` · `fixtures/sample_matrix.tex`
