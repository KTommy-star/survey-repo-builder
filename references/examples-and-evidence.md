# 优秀实例与实证库（合并版）

> 两部分：Part 1 是对 EAG / Zeyu / 同题竞品的深拆要点（数字与机制）；Part 2 是 16 个实例的分族速查（按仓库形态：综述 / 教程 / 清单 / 项目页）。快照 2026-12-16。

---

## Part 1 · 深拆要点

> 用途：给决策提供依据。需要完整拆解时读学习档案的 `01`–`03` 与 `assets/`。

## 1. Embodied-AI-Guide（陈天行 / Lumina）——"新人第一站"范式

- 数据：★17,240 · fork 1,108 · watchers 109 · open issues 7 · contributors 67 · created 2024-05-17 · pushed 2026-11-17 · license Non-Commercial · topics 7 个（embodied, embodied-ai, guide, robot, robotic, robotics, tutorial）。
- 体量：12 个文件；README 32 KB；`topics/algorithm.md` 80 KB、control 19 KB、hardware 21 KB、infrastructure 18 KB。
- 贡献：TianxingChen 326 commits；Metaphysicist0 43；ShijiaPeng03 30；zhuyf456 21；yimouwu 13；kaixuanwang2003 11。
- 节奏：前 300 条 commit 2025-01-31→2026-11-17；2025-03 峰值 69/月；之后长尾维护。
- 里程碑：2025-03-15 正式开源；2025-12-18 stars 破 10,000；2026-01-15 内容重组为「一条主线 + 一张全景图」。
- 可抄：居中标语 Logo（自绘吉祥物 + 双语字标）；锚点导航；4 枚 flat-square 徽章；News 只放里程碑；"三个问题"钩子（数据从哪来/动作怎么表示/效果怎么评测）；5 类背景学习路线表；`<details>` 折叠 20 术语 + 6 FAQ；5 天动手教程（带工期、命令、踩坑、榜单对齐）；章节拆文件 + 章首"怎么读这一章"；贡献规则 + contrib.rocks 贡献者墙 + 集体署名 BibTeX；许可证白话解释；star-history；赞助商致谢；Lumina 社区站 8 板块 + 二维码 + 微信备注规则。
- 状态：**没有独立项目官网**（用 GitHub + 社区站）；中文为主。

## 2. Zeyu Zhang（Steve）——"一作品一主张一入口"宣传流水线

- 身份：ANU 本科（导师 Hartley、Reid），北大 Hao Tang 组 RA；几何生成建模 → 世界模型/具身/AI for Health。GitHub 64 repos；X/YouTube/主页同名。
- 项目页（Nerfies `Academic-project-page-template` + Bulma + Google Sans/Noto Sans/Castoro + academicons）：
  - 顶部 `More Research` 下拉互链同类工作；标题 + 会议 + 作者上标（* 共同一作 / † 项目负责 / ✉ 通讯）+ 单位编号 + 一行按钮（Paper/Code/Data/Models/arXiv/HE/BibTeX）；
  - News 时间线（emoji）把"被 Daily Papers 收录 / CVer highlight / MarkTechPost / miHoYo 报告 / 接收"全部记下；
  - Abstract；并排对比视频网格（Motion Anything 按曲名分组）；FlashMo：Observation 1/2 → Architecture → Geometric Interpolants → Scalability → Efficiency → Poster → BibTeX；
  - `og:` / `twitter:` / `keywords` 元数据齐全。
- 仓库（FlashMo README，117 行）：居中 `<h1>` + 会议副标、作者带链接、徽章、斜体摘要（结尾硬数字 "−12.9% inference time, FID −34.1%"）、SVG teaser、Usage/Training/Inference/Citation/Acknowledgements。
- 仓库描述格式：`🔥 [NeurIPS 2025] FlashMo: ...`；MotionMamba 11 个 topics；homepage→项目页。
- HF Daily Papers 战绩：3D-R1 2025-08-04 17 upvotes #4/14（首周 40% 赞来自当天；416★）；Motion Anything 2025-03-13 35 upvotes #5/22（232★）；Motion Mamba 2024-03-13 被收录（News 记录）；Motion Mamba 2.0 234 upvotes。
- X 模板（原文）："Thanks @_akhaliq for sharing our …! All code, model weights, and data have been open-sourced. We spent 6 months refining this work. The core claim of our work is … 🎉 HF paper: …"；接收帖："🎉 X has been accepted to @NeurIPSConf 2025. 🎊Congratulations to the team!"
- 中文接力：52CV → Learn AI with us → AIxiv → AK → Deep Blue AI（一周内，3D-R1 README News 记录）；B站直播；高校 Talk。
- 反面：Motion Anything teaser 被 issue 质疑素材未署名（#4/#6）；FlashMo 页面完整但仓库 1★ → **页面是转化器，分发才是流量源**。

## 3. 同题竞品（公开清单/综述仓库）

| 仓库 | 创建 | ★ | 文件 | 形态 | 关键零件 |
| --- | --- | ---: | ---: | --- | --- |
| Prism-Shadow/awesome-rsi | 2026-08-13 | 713 | 133 | README(生成) + Vite/React 双语站 + 引用图 | `<picture>` 双主题 SVG；网站入口横幅；1 分钟 walkthrough；`<!-- BEGIN GENERATED COUNTS/CATALOG -->`；"Start here" 路由表；paper-map 树；scripts/generate-readme.mjs + node --test + CI `--check`；deploy.yml；site/src/data/*（methods/papers/taxonomies en+zh/citationGraph/institutions/blog）；WeChat QR；Back to top |
| wkqdzkd/Awesome-Reliable-Self-Evolving-Agents | 2026-08-06 | 640 | 17 | README + 单文件 index.html | 9 徽章条（works-564/PDF/Preprints/OpenReview/X/小红书/Website/stars/license）；快捷导航；What's New（含 X/小红书官宣日期）；邮箱；AI 深海隐喻主视觉（90% 宽）；L0–L4 彩色徽章表；2 张带图注论文图；living companion 口径（549+15）；CONTRIBUTING 收录标准 + 条目格式 + PR checklist；index.html Highwire `citation_*` 元数据 + OG/Twitter + 10 个 section |
| yennning/awesome-code-as-agent-harness-papers | 2026-05-07 | 788 | 11 | 纯 README + 5 figs | README 79 KB；CONTRIBUTING / TODO / MISSING_URLS；2 周活跃后长尾 |
| XMUDeepLIT/Awesome-Self-Evolving-Agents | 2026-02-09 | 507 | 6 | 纯 README + 5 figs | 极简 + PR 持续收录（134 commits / 43 forks） |
| RUCAIBox/LLMSurvey | 2023 | 12,230 | — | 综述官方仓库 | 长尾型：近期月增约 11–25★ |

**结论**：目录型与分层型的位置往往已被占；差异化必须来自你的论文独有资产（概念框架、数据层、评估设计、未决清单）。

## 4. 宣发机制事实

- X 学术策展人（AK / Komatsuzaki）推荐与引用量 2–3× 相关（arXiv:2401.13782，ICML 2024 Position；相关性证据，非铁律）。
- HF Daily Papers：arXiv 上线 14 天内可提交；作者需认领；首帧视频/GIF 作封面；模型/数据卡写 arXiv URL 自动关联；禁止拉票。
- 公众号：52CV（amos@52cv.net，36h 回，可自荐）；量子位（ai@qbitai.com，≤2000 字，不收 benchmark 类）；机器之心 AIxiv（liyazhou@jiqizhixin.com / zhaoyunfeng@jiqizhixin.com）；新智元/模智空间要首发；周期可达 1 个月+；不接受 AI 生成稿。
- 知乎：长尾背书 + 外溢（英文转 X），站内涨粉弱；挂论文卡/ORCID；作者"亲自答"。
- 小红书：搜索优先、封面 7–12 字、系列化、AI 标识、避免 AI 腔；对"清单/综述仓库"友好。
- B站：破圈最强、成本最高；简介 + 置顶评论双挂链接。
- 长期反向链接：HelloGitHub、阮一峰周刊、GitHubDaily、相关 awesome list PR。

---

## Part 2 · 16 个实例分族库

> 按"仓库形态"分四族。每个例子给：硬数据 → 结构抓手 → 何时抄 / 何时别抄。

## A 族 · 论文综述仓库（"论文的配套仓库"）

| 例子 | 数据 | 结构抓手 | 抄什么 / 别抄什么 |
| --- | --- | --- | --- |
| **RUCAIBox/LLMSurvey** | ★12,236 · fork 929 · 2023-03 建 · README 1010 行 93 KB · 0 徽章 · 无独立站 | H1 + 引用块直接挂论文与 HF Paper 官方徽章 + 邮箱 + BibTeX 紧跟其后 → "New：中文书发布 / Long CoT 更新" → 趋势图/演化图/实验表 → Table of Contents → Timeline / List / Paper List / Resources | 抄：**权威感前置**（论文 + BibTeX + 更新日志）；论文列表按综述章节组织。别抄：无视觉锚点、无首屏图；长尾期月增仅个位到几十星 |
| **Paitesanshi/LLM-Agent-Survey** | ★2,909 · 2023-08 建 · README 1490 行 | Update Records → ToC → Construction/Applications/Evaluation 三块 → Maintainers → Citation → How to Contribute | 抄：**Update Records**（比 News 更朴素）；三块式目录。别抄：过长、无图、无网站 |
| **Prism-Shadow/awesome-rsi** | ★713 · 133 文件 · 2026-08-13 建 · 104 commits | 双主题 SVG logo + 网站入口横幅 + "Our survey"（论文 + 总览图）+ 1 分钟 walkthrough 视频 + 路由表 + 自动计数 + paper-map 树 + GENERATED 目录 + 引用图/双语/博客（Vite/React） | 抄：几乎全部工程与交互（见 03 深拆）；注意它已有 170+34+3 数据库，别正面拼数量 |
| **wkqdzkd/Awesome-Reliable-Self-Evolving-Agents** | ★640 · 17 文件 · 2026-08-06 建 · 31 commits · 腾讯混元 | 9 徽章条 + 快捷导航 + What's New（含 X/小红书官宣）+ AI 深海主视觉 + L0–L4 彩色徽章表 + 两张图注图 + "living companion" 口径 + 收录标准 CONTRIBUTING + **单文件** index.html（139 KB，CSS+JS 全内联、零外部依赖；Highwire/OG 元数据；Möbius 主视觉 + 3D 倾斜 + 灯箱） | 抄：首屏信息密度、主视觉、单文件站、贡献规则；注意：Day1 曾尝试 `scripts/generate_docs.py` + `data/project_meta.json` + tests，当天又 commit "Simplify repository to static reading list"——小团队最终回归静态 |
| **yennning/awesome-code-as-agent-harness-papers** | ★788 · 11 文件 · 2026-05-09 首提交 · 32 commits/12 天 | 纯 README 79 KB + 5 张框架图 + CONTRIBUTING / TODO / MISSING_URLS；Day0 即含 LICENSE/CONTRIBUTING/overview 图；Day1 修 42 处误分类并写进提交信息 | 抄：**Day0 就带 CONTRIBUTING + 主图 + 缺口清单**；把数据修复写进 commit message。别抄：两周后停更（自然长尾） |
| **XMUDeepLIT/Awesome-Self-Evolving-Agents** | ★507 · 6 文件 · 2026-02-09 建 · 163 commits · 43 fork | README + 5 figs + `survey_reference.bib`；PR 持续合并 | 抄：极简 + 持续收 PR 也能到 500★。别抄：无网站、无交互，上限可见 |
| **Shiyao-Huang/awesome-agent-evolution** | ★71 · 站点 agent-evolution.com · 2026-05-22 建 | "Open survey + evidence graph + Evolve-AGI Index" 叙事；按问题组织；模型卡 | 参考其"证据图/成熟度索引"概念，但 71★ 说明概念先行 ≠ 传播成功 |

**A 族结论**：综述仓库已分化成三代——① 纯清单（LLMSurvey/LLM-Agent-Survey，靠论文引用长尾）② 清单 + 图 + 贡献流程（code-as-harness/XMU，靠首周冲量）③ 清单即数据库 + 交互站 + 双语 + 引用图（awesome-rsi / Reliable SE，靠产品化）。**我们要做第 ③ 代里"有独家交互（Evidence Matrix）"的那一个。**

## B 族 · 百科 / 教程 / 书（"知识产品"）

| 例子 | 数据 | 结构抓手 | 抄什么 |
| --- | --- | --- | --- |
| **Embodied-AI-Guide**（《动手学具身智能》） | ★17,240 · 67 contributors · 549 commits · 78 PRs · 12 文件 · 4 个 topics 长文 | 居中标语 Logo + "一条主线 + 一张全景图" + 背景路由表 + 20 术语/6 FAQ 折叠 + 5 天教程（工期/命令/坑）+ 章首"怎么读这一章" + 贡献规则 + 集体署名 BibTeX + 社区站 Lumina | 首屏使命、路由表、折叠小抄、章节定位、贡献者墙、社区化。注："动手学具身智能"是社区/教程层面对该指南的称呼（README 第 2 章即"动手学习具身智能操作"），未检索到独立出版物 |
| **datawhalechina/happy-llm** | ★35,330 · fork 3,368 · 2024-05 建 · 官网 + PDF/PPT | Banner 大图 + star/fork/语言徽章 + Trendshift 徽章 + 中英切换 + 在线阅读 → 项目介绍 → "你将收获什么"（清单）→ **内容导航表（章节 / 关键内容 / 状态 ✅）** → 如何学习 → 如何贡献 → 致谢/贡献者 → Star History → 关于 Datawhale → 协议 | "**状态列**"的课程表（一眼看到完成度）；在线阅读/PDF/PPT 三件套；组织形式（组织号背书） |
| **datawhalechina/self-llm** | ★32,992 · fork 3,194 | "项目意义 / 项目受众 / 项目规划及进展 / Example 系列 / 已支持模型（按 GPU 平台分区：NVIDIA/AMD/昇腾/摩尔线程/沐曦/Apple）/ 致谢 / 贡献者" | 按"平台/环境"分区的可用性表；"项目受众"显式声明 |
| **datawhalechina/every-embodied** | ★4,774 · fork 451 · 2024-12 建 | Banner + ASCII art 字标 + 一行链接（组队学习文档 / 学习地图 / 前沿复现 / 在线阅读 / AtomGit）+ for-the-badge 徽章 + 中英切换徽章 + **Supported By logo 墙**（D-Robotics、智元、Hugging Face、上海 AI Lab、达摩院…） | "合作/支持机构 logo 墙"做背书；多入口一行排开（文档/地图/在线/镜像） |
| **krahets/hello-algo** | ★133,267 · fork 15,600 · README 仅 94 行 | 头图 + typing SVG + 两个大按钮（在线阅读 / 下载 PDF-EPUB）+ 两张动图预览 + 语言徽章墙 + 关于本书/推荐语/贡献/License；内容全在 docs/ 与官网，Release 发 PDF/EPUB | **README = 海报 + 按钮**；Release 发电子书；动图（GIF）比静态图更能展示"活的产品" |

**B 族结论**：教程型仓库的核心不是 README 排版，而是 **"可完成的学习路径 + 状态可见 + 多形态交付（网页/PDF/PPT）+ 组织/社区背书"**。综述仓库可借：状态列、Release 附件（匿名版 PDF）、Supported By（接收后）、GIF 预览交互。

## C 族 · Awesome 清单

| 例子 | 数据 | 抓手 |
| --- | --- | --- |
| **Hannibal046/Awesome-LLM** | ★27,551 · fork 2,817 · 624 行 62 KB | `Awesome` 官方徽章 + ToC + Trending LLM Projects + Milestone Papers / Other Papers / Leaderboard / Open LLM / Data / Evaluation / Training / Inference / Applications / Tutorials / Books / Thoughts / Misc；纯列表、无图、无站 |
| 其他 | — | 靠"最全 + 分区稳定 + PR 友好"取胜；适合做**别人的上游**，不适合作为我们主形态 |

**C 族结论**：awesome 清单是"基础设施"，流量大但可替代性强；我们的仓库应兼容 awesome 的条目格式（便于被引用/被转抄），但主形态不能只是清单。

## D 族 · 论文项目页 / 模板（视觉与转化）

| 例子 | 数据/事实 | 抓手 |
| --- | --- | --- |
| **eliahuhorwitz/Academic-project-page-template**（Nerfies 系） | ★5,403 · fork 1,174 · 2022-11 建 | 事实标准：Bulma + Google Sans/Noto Sans + academicons；组件化 section（ teaser video / abstract / method / results / bibtex）；`Meta Tags` 章节教你怎么写 og/twitter；Zeyu 全部项目页基于它改 |
| **Zeyu 项目页 ×4** | MotionAnything / FlashMo / GeoWorld / MotionMamba | 统一模板 + `More Research` 互链 + News 时间线 + 并排对比视频 + Poster + BibTeX；`og:image` 是 3840×1920 的三联 3D 主视觉（T&M-to-Dance / Text-to-Motion / Music-to-Dance 三块 3D 小人阵列 + 底部 Text Queries / 中央 Motion Anything 字标卡 / Music 波形）——**"fashion 图"的范本** |
| **Reliable SE 主视觉** | `assets/teaser_web.png` | AI 生成的"深海潜水 L0→L4"隐喻插画 + 左标题文案 + 右侧 5 张彩色描边标签卡 + 底部说明条 |
| **Lumina 社区站** | 截图为证（`assets/screenshots/lumina-home.png`） | 左侧固定竖排菜单（9 项）+ 全幅社区合影暗色遮罩 + 左下大号字标 + 标语 + 访问计数；编辑杂志感 |
| **awesome-rsi 站点** | 截图 + CSS token（见 `visual-design.md`） | Serif 大标题 + 蓝色强调 + 右侧引用网络图 + 四个大数字；"最新收录"卡片流；方法页 = 左侧分面筛选 + 紧凑列表 |

**D 族结论**：转化页的胜负在**首屏 3 秒**：① 一句主张 ② 一张能单独传播的视觉 ③ 一排明确按钮 ④ 一组可信数字。Zeyu 的三联 3D 主视觉 + Reliable SE 的隐喻插画是"fashion 图片"的两条可行路线（3D diorama vs 编辑插画 + 标签卡）。

## 汇总：按目的选参照

| 你要做的 | 先看 |
| --- | --- |
| README 首屏 | Zeyu FlashMo README、Reliable SE、awesome-rsi |
| README 骨架（教程/百科） | Embodied-AI-Guide、happy-llm、every-embodied |
| 论文清单组织 | LLMSurvey（按章节）、awesome-rsi（按维度 + 生成）、code-as-harness（带年份/venue 标注） |
| 网站（叙事单页） | Reliable SE index.html、我们的 `templates/index.template.html` |
| 网站（交互数据库） | awesome-rsi（分面筛选/引用图/双语）、我们的 Evidence Matrix 方案 |
| 主视觉 / teaser | Zeyu MotionAnything og:image（3D 三联）、Reliable SE divers（AI 插画 + 标签卡）、FlashMo SVG（矢量图） |
| 社区站 | Lumina |
| 贡献与维护 | Reliable SE CONTRIBUTING、EAG PR 规则、XMU PR 记录 |
