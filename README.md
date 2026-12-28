<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner.svg" alt="Survey Repo Builder — a reusable skill, v2.9.2: 16 reference manuals, 13 runnable scripts and 9 template sets, with a paper-crane atelier mascot" width="100%">
  </picture>
</div>

<p align="center">
  <a href="https://ktommy-star.github.io/survey-repo-builder/"><img alt="project website: ktommy-star.github.io/survey-repo-builder" src="https://img.shields.io/badge/website-survey--repo--builder-2F7A63?style=flat-square&amp;labelColor=343B4F"></a>
  <img alt="version 2.9.2" src="https://img.shields.io/badge/version-2.9.2-2F7A63?style=flat-square&amp;labelColor=343B4F">
  <img alt="license MIT + CC BY 4.0" src="https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-172444?style=flat-square&amp;labelColor=343B4F">
  <img alt="format SKILL.md + 16 references" src="https://img.shields.io/badge/format-SKILL.md%20%2B%2016%20references-B57A2C?style=flat-square&amp;labelColor=343B4F">
  <img alt="scripts 13, stdlib only" src="https://img.shields.io/badge/scripts-13%2C%20stdlib%20only-7C8AA5?style=flat-square&amp;labelColor=343B4F">
  <img alt="selftest SELFTEST OK" src="https://img.shields.io/badge/selftest-SELFTEST%20OK-2F7A63?style=flat-square&amp;labelColor=343B4F">
</p>

<p align="center">
  给综述、长文与单篇论文，搭一套像论文一样严谨的 GitHub 仓库与项目主页。<br>
  <sub>A reusable skill for companion repositories, project pages, figures and visual identity around papers.</sub>
</p>

<p align="center">
  <a href="https://ktommy-star.github.io/survey-repo-builder/"><b>项目主页</b></a> · <a href="#user-content-atelier">工坊</a> · <a href="#user-content-pipeline">流水线</a> · <a href="#user-content-rules">铁律</a> · <a href="#user-content-start">安装与使用</a> · <a href="#user-content-toolkit">工具箱</a> · <a href="#user-content-editions">版本</a> · <a href="#user-content-contribute">参与和引用</a>
</p>

---

<a name="atelier" id="atelier"></a>

**[在浏览器中在线生成仓库 →](https://ktommy-star.github.io/survey-repo-builder/tool/)**　从论文和文献记录生成可直接托管的项目主页、README 与证据表。文件由当前设备处理，无需登录。

## The Atelier · 这是什么

把一篇论文做成一套体面的线上居所——README、项目主页、图件、视觉识别与上线体检——靠的不是模板皮肤，而是一条从事实源出发的编辑流程。这份 skill 装在本地 Agent 里：先把**论文原图原样接入**；视觉方向按需分三档——沿用既有/指定方向（V1）、只保证据层（V0），或需要时再从 **10 族 140 种风格库**里按家族表与选型矩阵收窄出 3 个候选、定 1 主 + 1 对比（V2）；要做编辑层时，再用手写双主题 SVG 把 README 与网站编成同一套编辑系统。页面里的纸鹤工坊（`C12`）是风格库中的一个案例——下一篇论文可以沿用，也可以完全换一种气质。

**适合**：ACM/IEEE 类综述与长文、单篇论文的 companion repo（含匿名审稿期）。<br>**不适合**：纯产品落地页、没有稿件事实源的内容页、非学术项目。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/atelier-dark.svg">
    <img src="assets/atelier.svg" alt="纸鹤裁缝在工坊里把稿件缝成项目主页：稿件画架、老式缝纫机、拼布网站窗口与一杯咖啡" width="100%">
  </picture>
</div>

<a name="pipeline" id="pipeline"></a>

## The Pipeline · 五站流水线

从一份 LaTeX / PDF 稿件、图件与补充材料出发，依次经过五个工位。每一站都有对应的手册、脚本与验收口径；插画里的编号 `01`–`05` 与下表一一对应。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
    <img src="assets/pipeline.svg" alt="五站流水线插画：稿件、README、浏览器与手机、图表与色卡、检查清单与纸飞机，由一根珊瑚色线串联" width="100%">
  </picture>
</div>

| # | 产出 | 这一站做什么 |
| :--: | --- | --- |
| `01` | **单一事实源** · `paper-brief.md`、数字账本 | 对齐投稿 PDF，抽取标题、摘要、贡献、图注与数字宏；多份导出并存时以投稿版为准。 |
| `02` | **README** | 首屏七件套、精简模块、生成表、目录、引用与贡献；删工程日志腔，关键数字带分母与区间。 |
| `03` | **项目主页** | 单文件自包含 HTML → GitHub Pages；证据矩阵 / 结果账本浏览器、公式、lightbox、深链与可复现构建；同一套编辑 SVG 可延伸到站点轻动效。 |
| `04` | **图件与视觉识别** | **论文原图零改造**（300dpi PNG / WebP + 深色浅纸卡）；自绘双主题 SVG 只做编辑层；从论文母题长出配色、字体、teaser、像标、看板与 social preview。 |
| `05` | **上线与宣发** | 匿名合规扫描、断链与文案 lint、交互冒烟、`--check` 构建、线上与本地逐字节比对，再准备宣发包。 |

贯穿全流程的数据层把 LaTeX 矩阵 / 表抽成 JSON，再绑定到 README 与项目页；会变的数字与目录由脚本生成，`--check` 可直接进 CI。

**v2.9 起**，第 `04` 站按 `illustration-playbook.md` 执行：证据图（`assets/figures/`）与自绘 SVG（`assets/editorial/`）分目录、分 DOM，风格永远不拿论文原图开刀。**v2.9.1 起风格选型改为可选**：V0 只接原图、V1 沿用既有/指定方向，都不查风格库也不写 brief；只有 V2 需要新视觉方向时，才读 `style-library.md` 的家族表 + 选型矩阵，收窄到 3 个候选并写 `docs/style-brief.md`——不逐条遍历 140 条。

**v2.9.2 起，所有生成的插画 / 编辑层素材（含 hero）必须透明底**：画布四角/边缘 alpha=0，不铺全画布不透明背景矩形；需要卡片/底板时内缩并留透明边距，让页面白 / 深色背景自然透出。

<a name="rules" id="rules"></a>

## House Rules · 七条铁律

规则不是拍脑袋。它们来自对 **16 个真实研究仓库、7 张项目主页、3 套站点 CSS** 的拆解，以及两篇论文从空仓库到上线、再到 **25+ 轮返工**（Logo 被否 3 次、字体被否 3 次、teaser 重画、双语拆除、矢量图替换、文案学术化重写、三轮前端精修）的全过程复盘。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/rules-dark.svg">
    <img src="assets/rules.svg" alt="七张编号 01 到 07 的彩色挂签挂在黄铜衣架上，每张挂签有一个图标；一只戴贝雷帽的纸鹤正在查看最后一张" width="100%">
  </picture>
</div>

| 铁律 | 落地是什么意思 |
| --- | --- |
| **单一事实源** | 数字、结论、图注只来自稿件或其生成的数据层；多份导出并存时先对齐投稿 PDF。 |
| **口径不高于论文** | 论文写 editorial check / unresolved，仓库和网站照写；不写 first / only / accepted。 |
| **匿名红线** | 审稿期：仓库 private、匿名提交者；文件名、元数据与图片不带身份；`repo_audit.py --anonymous` 零 FAIL。 |
| **素材可溯源** | 每张图、字体、截图登记来源与许可；生成图留 prompt；图中文字一律后贴。 |
| **生成而非手写** | 会变的数字、目录、矩阵与表格由脚本从数据层生成，`<!-- BEGIN/END -->` 与 `--check` 进 CI。 |
| **首屏定生死** | 手机首屏（约 600px）内出现标题、一句话、徽章、teaser、TL;DR 与 3 个关键数字。 |
| **不作弊、不空转** | 不买星、不互投、不群发；条目少、人少时先用静态 README + 单文件站，别上框架。 |

另有五组写进 `SKILL.md` 与手册的硬规则：

- **排版与强调** — 零全大写小字；积极数据必须加粗；公式用 LaTeX 编译成 SVG；对齐按块验收。
- **像标工程** — 从论文母题出发，先出 16–120px 候选表，再经专家两轮评审；单墨加单点缀色，活到 16px。
- **写作与学术口吻** — 删工程日志；先给识别再形容；给估计量起名；数字带区间、分母与对比名。
- **返工与前端精修** — 先恢复再改进，保留已接受的插画媒介；修锚点遮挡、两栏等高、可逆筛选与可复现构建，补打印样式。
- **风格与图像** — 风格按需选型，不是每个任务的必经流程（V0 仅证据层 / V1 沿用既有或指定方向 / V2 才查 140 种风格库，收窄到 3 个候选、1 主 + 1 对比）；论文原图只做忠实导出，重绘必须标 `Schematic`；**所有生成素材（含 hero）透明底、不铺全画布背景板，卡片/底板内缩留透明边**，文字转轮廓、浅深成对；站点动效只动编辑层并可暂停。

<a name="start" id="start"></a>

## Start Here · 安装与使用

### 安装

```bash
# WorkBuddy（或任何读取 ~/.workbuddy/skills/ 的 Agent）
git clone https://github.com/KTommy-star/survey-repo-builder.git ~/.workbuddy/skills/survey-repo-builder

# 其他支持 SKILL.md 的 Agent：放进它的 skills 目录即可（如 ~/.claude/skills/）

# 自检
bash ~/.workbuddy/skills/survey-repo-builder/scripts/selftest.sh   # → SELFTEST OK
```

**依赖**：Python 3.9+（脚本只用标准库）、`git`、`gh`（可选）；图件导出需要 `poppler`（`pdftoppm`）与 Pillow；公式编译需要 Node（`tex2svg.js` + 自备 MathJax）。

### 直接用自然语言触发

```text
用 survey-repo-builder 给这篇论文建仓库和项目主页，论文在 <稿件/目录>，全部产出放到 <交付目录>。
把 README 改成论文的口吻：删掉 News 和版本号，先讲 identification，再给数字（带区间和分母）。
这个页面的锚点被顶栏挡住了、两栏高度差了 500px、筛选后回不去——按前端精修手册修一下。
把这张矢量图换成 300dpi 的图件，README 用 webp、站点内联——按图件替换管线来。
重做 logo：从论文母题出发，先出 16–120px 候选表再评审，不要直接画图块。
沿用现在的视觉方向，只把论文原图原样接入并补图注；不要改风格，也不要重新选型。
按风格库给这篇论文选 1 个主风格 + 1 个对比风格（先收窄到 3 个候选，别把 140 种全列给我），再把论文原图原样入库；需要编辑层时画一套 README 与主页共用的浅/深色 SVG 插画，站点加可暂停的轻动效。
```

开工前它会先读 `SKILL.md` → 按论文类型读 `single-paper-repo-playbook.md`（单篇）或 `runbook.md`（综述）→ 建一份**单一事实源**，再动文字、视觉与代码；交付前自动跑 `repo_audit.py --anonymous`、断链检查、`copy_lint.py`、构建 `--check` 与线上比对。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/start-dark.svg">
    <img src="assets/start.svg" alt="纸鹤挥手，一根珊瑚色线绕过它飞向纸飞机和写着 build --check 的终端卡片" width="100%">
  </picture>
</div>

<a name="toolkit" id="toolkit"></a>

## The Toolkit · 工具箱

一只打开的工具箱：**16 份手册、13 个可运行脚本、9 套模板**。手册讲清为什么与怎么做，脚本把易错环节变成可复现命令，模板给出可以直接改造的起点——包括 v2.9 的风格 brief（仅 V2 选型时用）、原图完整性登记表与可运行的编辑 SVG 脚手架。

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/toolkit-dark.svg">
    <img src="assets/toolkit.svg" alt="工坊平铺图：摊开的手册、打印 selftest 检查清单的纸带终端、夹着蓝图模板的纸张、线轴、剪刀、直尺、咖啡与蘸水笔" width="100%">
  </picture>
</div>

```text
survey-repo-builder/
├── SKILL.md          入口：铁律、Phase 0–8、任务路由、反模式、交付自检
├── references/       16 份手册（含 10 族 140 种风格库、插画/编辑系统手册）
├── scripts/          13 个可运行脚本（默认标准库；图件 / 公式依赖见「安装」）
├── templates/        9 套模板（README / 站点 / 文档 / workflows / editorial）
└── assets/           本 README 的 6 组浅 / 深色插画、生成脚本与说明
```

### `references/` · 16 份手册

| 手册 | 讲什么 |
| --- | --- |
| `runbook.md` | 从零到上线的全流程 Runbook：Phase 0–10、门禁、命令速查、坑 1–34、单篇变体附录 |
| `single-paper-repo-playbook.md` | 单篇论文配套仓库：源版本核对 → LaTeX 表转 JSON → 账本 / 条件浏览器 → 代码快照 → 公式 → 对齐 → QA |
| `readme-cookbook.md` | README 首屏七件套、模块顺序、片段库、写作规则、全站一套字体、单篇生成表、学术口吻 |
| `website-cookbook.md` | 两档建站方案、head 元数据、数据层、自动化、公式、可复现构建、headless 验证、站点文案 |
| `visual-design.md` | 品牌 token、Logo / 字标锁格、teaser 原型、像标工程（Part 4）、可读性 / 强调 / 对齐铁律 |
| `style-library.md` | **10 族 140 种视觉语言（可选菜单，仅 V2 选型时查）**：A 学术 15 / B 编辑 15 / C 插画 17 / D 数字 14 / E 复古 14 / F 文化 14 / G 数据 14 / H 实验 14 / I 出版·机构 12 / J 游戏·交互 11；先看家族表 + 选型矩阵收窄到 3 个候选，不逐条遍历；六步选型、14 个组合示例、50+ 来源（纸鹤工坊 = `C12` 案例之一） |
| `illustration-playbook.md` | 插画与编辑系统手册：L0 论文原图零改造 / L1 示意图 / L2 自绘 SVG / L3 动效；手写 SVG 工程配方、双主题、README 集成与 GitHub 坑、站点动效、验收 5 组、案例复盘 |
| `academic-copywriting.md` | 学术文案重写：六病六解、12 段骨架、识别四拍句式、数字写法规范、before / after 对照 |
| `revision-rounds-playbook.md` | 多轮视觉返工类型学 19 条、teaser 保留原则、换 display 字体、矢量图管线、英文-only 拆除 |
| `frontend-polish-playbook.md` | 前端精修：锚点偏移、两栏等高、可逆筛选、print、可复现构建、QA 命令与验收 10 条 |
| `paper-to-copy.md` | 论文 → 故事原子 → 5 层文案；单篇事实账本与源版本核对；论文口吻改写 |
| `anonymity-compliance.md` | 匿名红线、许可、署名、事实纪律、实战踩坑、语言版本清理 |
| `promotion.md` | 宣发平台机制（HF Daily Papers / X / 公众号 / 知乎 / 小红书 / B站）与 T-7 → T+14 时间线 |
| `build-sequence.md` | 从真实 commit 还原的建设顺序与 7 天节奏 |
| `examples-and-evidence.md` | 案例深拆与 16 个实例分族：抄什么、不抄什么 |
| `survey-blueprint.md` | 综述仓库通用落地蓝图：结构、首屏草稿、矩阵抽取、色板、里程碑 |

### `scripts/` · 13 个可运行脚本（Python 3.9+）

| 脚本 | 做什么 |
| --- | --- |
| `new_repo.py` | 一条命令从模板脚手架一个新仓库（`--title --slug --n1 --n2 --n3 …`） |
| `paper_brief.py` | 从 LaTeX 稿件抽标题 / 摘要 / 贡献 / 图注 / 数字宏 → `paper-brief.md`（综述与单篇稿都支持） |
| `extract_matrix.py` | 综述：从 `\hyperlink{cell-…}` 锚点抽证据矩阵 → `evidence-matrix.json`（带 `--check`） |
| `latex_tables.py` | 任意 LaTeX `table` / `longtable` → 按 `\label{tab:…}` 导出行 JSON（处理 `\endlastfoot`） |
| `bind_site_data.py` | 把矩阵 / 数据 JSON 注入单页站模板 |
| `generate_readme.py` | 让 README 的 `<!-- BEGIN/END -->` 生成块与 JSON 源保持同步（`--check`） |
| `export_figures.py` | 矢量 PDF → 300dpi 裁 bbox → PNG + README WebP 2000 + 站点 WebP 1800 |
| `math_svgs.py` | LaTeX → MathJax SVG 的 compile / check / render / embed 管道（也支持嵌入手写 SVG 看板） |
| `tex2svg.js` | 用一条 MathJax 文档把公式批量编译成 SVG（`currentColor`、id 唯一），供 `math_svgs.py` 调用 |
| `copy_lint.py` | 公共文案 lint：工程日志词、版本号、News 标题、实现黑话、营销词、感叹号、占位符 |
| `repo_audit.py` | 仓库体检（匿名 / 元信息 / 链接 / 结构），`--anonymous --strict` 可进 CI |
| `check_links.py` | 并发外部链接检查（默认跳过 badge 域） |
| `selftest.sh` | 用模板拼一个临时仓库，把上面的脚本全跑一遍 → `SELFTEST OK` |

多数脚本只依赖标准库；`export_figures.py`、`math_svgs.py` 与 `tex2svg.js` 另需 `poppler`、Pillow、Node 与 MathJax（见上方「安装」）。

### `templates/` · 9 套可直接改造的模板

| 模板 | 用途 |
| --- | --- |
| `README.template.md` | 仓库首屏与正文骨架 |
| `CONTRIBUTING.template.md` | 贡献流程与本地校验 |
| `CITATION.template.cff` | 引用元数据 |
| `index.template.html` | 单文件项目主页 |
| `issue_*.md`（2 个） | 纠错与建议 Issue 表单 |
| `promo.template.md` | 上线宣发包 |
| `docs/`（5 份） | constraints / asset-provenance / data-dictionary / style-brief / figure-integrity |
| `workflows/`（3 条） | repo-checks / pages / links |
| `editorial/`（5 份） | light/dark tokens、`<picture>` 片段、静态/动态 SVG 脚手架、证据图浅纸卡与 reduced-motion CSS |

`assets/` 里还有本 README 使用的 6 组浅 / 深色插画（纸鹤工坊 = `C12` 案例之一）、生成脚本与[插画说明](assets/README.md)：全部为手写 SVG 几何、透明底、文字转轮廓，不依赖外部字体或图片。

<a name="editions" id="editions"></a>

## Editions · 版本记录

| 版本 | 新增 |
| --- | --- |
| v2.9.2 | 生成素材透明底规范：所有生成的插画 / 编辑层 SVG（含 hero）必须透明画布——四角/边缘 alpha=0，禁止全画布不透明背景矩形，卡片/底板内缩留透明边；SKILL、插画手册 §0/§5.5/§8、README/网站手册、editorial 模板与 selftest 透明底检查同步 |
| v2.9.1 | 风格库改为**可选菜单**：视觉分 V0 仅证据层 / V1 沿用既有或指定方向 / V2 新选方向；仅 V2 才查 `style-library.md`（按家族表 + 选型矩阵收窄到 3 个候选、1 主 + 1 对比），V0/V1 跳过选型、不写 `style-brief`；同步 SKILL、手册入口与模板 |
| v2.9 | `style-library.md`（10 族 140 种视觉语言 + 选型矩阵 + 14 个组合示例 + 50+ 来源）、`illustration-playbook.md`（论文原图证据层保护 + 手写双主题 SVG + README/网站编辑系统 + 站点轻动效）、`style-brief` / `figure-integrity` 模板、`templates/editorial/`；论文原图与编辑 SVG 分轨；纸鹤工坊列为 `C12` 案例之一 |
| v2.8 | `frontend-polish-playbook.md`：锚点 / 等高对齐配方、可逆筛选、可复现构建（src 入仓 + `--check` + Pages 排除 src）、print 样式 |
| v2.7 | `academic-copywriting.md` + `copy_lint.py`：学术口吻重写、去工程日志、识别叙事、数字三件套规范 |
| v2.6 | `revision-rounds-playbook.md`、`export_figures.py`：19 条返工类型学、teaser 保留原则、换字体 playbook、矢量图管线、英文-only 拆除、gh-pages 字节验证 |
| v2.5 | 单篇论文 `single-paper-repo-playbook.md`、像标工程（Part 4）、`latex_tables.py`、`tex2svg.js` + `math_svgs.py`、零全大写小字 / 积极数据加粗 / 对齐铁律 |
| v2.4 | 「全站一套字体」：SVG 看板全转轮廓（0 `<text>`）、固定刻度、按 0.73× 折算可读性 |
| v2.3 | Logo / 字标「实战修订版」：字标优先、真字体轮廓、单墨 + 单点缀、活到 16px |
| v2.2 | 初版：10 份手册 + 模板 + 脚本 + selftest |

<a name="license" id="license"></a>

## License · 许可

- **代码与脚本**：MIT
- **手册文本与原创插图**：CC BY 4.0（引用或改编请注明出处；Tomphie 品牌标志除外，详见 [NOTICE.md](NOTICE.md)）

<a name="contribute" id="contribute"></a>

## Contributing & citation · 参与和引用

- **欢迎提 Issue**：发现脚本 bug、模板或手册中的错误、断链，或想补充新的视觉方向、论文案例和改进建议，直接到 [Issues](https://github.com/KTommy-star/survey-repo-builder/issues) 开一条即可——写清现象、复现步骤（或截图）与期望，不用讲究格式。有想法直接说，维护者会评估和实现。
- **引用（Citation）**：如果这个 Skill 对你的论文仓库或项目主页有帮助，欢迎在论文、报告或文章中注明项目名 `survey-repo-builder`、作者 `KTommy-star`、年份 `2026` 与仓库链接 [github.com/KTommy-star/survey-repo-builder](https://github.com/KTommy-star/survey-repo-builder)。正式条目可直接使用：

  > KTommy-star. (2026). survey-repo-builder: companion repositories and project pages for surveys and papers (v2.9.2) [Computer software]. https://github.com/KTommy-star/survey-repo-builder

- **许可与再分发**：代码与脚本按 **MIT** 使用；手册文本与原创插画按 **CC BY 4.0** 许可，转载、改编或二次分发请保留署名 `survey-repo-builder · KTommy-star` 并附仓库链接；**Tomphie 品牌标志与签名除外，保留所有权利**。

## 说明

- 手册中的案例、数字与截图来自真实项目的复盘，已抹去个人路径与可识别信息；规则面向「综述 / 长文 / 单篇论文」的配套仓库，遇到具体会议模板差异，请以 `SKILL.md` 的原则与当前稿件为准。
- 每个项目的视觉（配色、字体、构图）都应从**该论文的插图与内容**里长出来——这里给的是方法与约束，不是模板皮肤；本 README 的纸鹤工坊是风格库里的 `C12` 案例之一。下一篇论文沿用既有视觉或只接原图都可以；需要新方向时，再从 140 种风格里收窄到 3 个候选选型。

---

<div align="center">
  <a href="https://github.com/KTommy-star" title="Tomphie · KTommy-star">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/tomphie-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/tomphie.png">
      <img src="assets/tomphie.png" alt="Tomphie — 纸鹤工坊风格签名 logo，旁边是戴圆眼镜、贝雷帽和蓝围巾的纸鹤插画师" width="300">
    </picture>
  </a>
  <br>
  <sub>设计与维护 · <a href="https://github.com/KTommy-star">Tomphie（KTommy-star）</a></sub>
</div>
