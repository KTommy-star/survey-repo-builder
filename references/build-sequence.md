# 建设顺序与增长复盘（从真实 commit 还原）

> 数据来自 GitHub API（2026-12-16）抓取的提交历史与文件列表，原始文件：学习档案 `assets/build-order-commits.json`、`assets/competitor-star-timestamps.json`（stargazers 列表现已不可用，增长曲线改用公开里程碑）。

## 1. 某公开领域清单（104 commits，2026-08-13 → 2026-12-15）

| 日期 | 提交 | 含义 |
| --- | --- | --- |
| 08-13 | `Add initial README for a public field list`（仅 README.md） | **Day0 只发 README**，当天改两次标题 |
| 08-19 | PR #1：`site/` 整个 Vite+React 站（package.json、App.jsx、data、sync-citation-graph） | 第 6 天才上网站；站点一上来就带数据层与引用图脚本 |
| 08-21 | PR #2：博客导论（BlogTab、blogPosts.js）；`deploy.yml`；README 顶部放网站入口横幅；调整字号/脚注 | **先有站，再把站"塞进" README 首屏** |
| 08-31 | PR #4：双语界面 + Methods & Systems explorer；#6 细化 taxonomy | 第 18 天做双语与筛选器 |
| 09-01 | #7：引用图导航 + 节点搜索 | 交互完再打磨 |
| 09-02 | #8/#9：补 P²O、Proteus（含数据 + SystemCard + 样式） | 之后进入"加条目"日常 |
| 09-04 | #11：双语领域导论长文（含 10+ 图） | 内容营销（SEO/拉新）在网站稳定后 |

**顺序公式**：`README → 站点骨架 + 部署 + 引用图 → README 横幅导流 → 双语 + 筛选 → 图谱交互 → 持续补条目/长文`。
> 注意：CI（`readme.yml` 的 `--check`）与测试是随脚本一起进来的，不是事后补的。

## 2. Awesome Reliable Self-Evolving Agents（31 commits，2026-08-06 → 2026-12-02）

| 日期 | 提交 | 含义 |
| --- | --- | --- |
| 08-06 | `Initial commit`（README）→ `Publish reliable self-evolving agents catalog`（Issue 模板：broken_link / paper_suggestion / config；PR 模板） | **Day0 就带 Issue/PR 模板** |
| 08-07 | `Unify repository under MIT license`（LICENSE、CONTRIBUTING、`LICENSES/CC-BY-4.0.txt`、`data/project_meta.json`、`scripts/generate_docs.py`、`tests/test_catalog.py`） | 第 1 天尝试"数据驱动 + 测试" |
| 08-07 | `Keep only manuscript-cited papers` → **`Simplify repository to static reading list`**（删回静态） | **当天主动放弃自动化**：17 个文件、零脚本、零数据文件 |
| 08-07 | 更新 teaser（`assets/banner.jpg`、`teaser_rounded.png`）、`Add paper and project badges`、`Polish README navigation and labels`、`Hide README star history and contributors sections` | 同一天完成主视觉 + 徽章 + 导航；**主动隐藏 star-history 与 contributors** |
| 08-09 | `Add project website with blue theme`、卡片交互、`Improve website layout and accessibility` | 第 3 天：单文件站 + 无障碍 |
| 08-10 | `Add survey PDF`、`Add OpenReview paper link` | PDF 与 OpenReview 上线 |
| 08-11 | README 导航加 project link、`Add citation section with BibTeX entry` | 引用区补齐 |
| 08-12 | `Add social links and update project homepage` | X / 小红书入口进首页 |
| 09-11 | `Add preprint links and project milestones` | 月度更新 |
| 11-30 / 12-02 | `Add curated September-November 2026 research updates`（PR #4 合并） | 3 个月后首批增量，用 PR 流程 |

**顺序公式**：`README + 目录 + Issue/PR 模板（Day0）→ 许可/贡献规范 → 主视觉 + 徽章 + 导航（Day1）→ 单文件站 + 无障碍（Day3）→ PDF/OpenReview（Day4）→ 引用 + 社交入口（Day5-6）→ 季度增量 PR`。
**关键教训**：Day1 的数据驱动尝试在**同一天被回滚**。对 <5 人的团队，**静态 README + 单文件站**的维护成本最低；要不要上数据驱动，取决于"清单规模是否已经大到人工改不动"（条目规模大、需双语与筛选时才值得）。

## 3. code-as-agent-harness（32 commits，2026-05-09 → 2026-05-20）

| 日期 | 提交 |
| --- | --- |
| 05-09 | `init`：README + CONTRIBUTING + LICENSE + MISSING_URLS.md + figs/overview.png |
| 05-10 | `Annotate venue/year for all paper rows; fix 42 mis-classifications`；`update arxiv papers`；`Create TODO.md`；`verification done`；`Fix venue labels, arXiv IDs, URLs`；陆续加 Execution Agents 等条目 |
| 05-11~20 | 持续修正 arXiv id、标题、分类 |

**启示**：**Day0 即含治理文件**（CONTRIBUTING / LICENSE / MISSING_URLS）与主图；第 2 天完成一次全量校验，把"修正 42 处"写进 commit——公开的质量动作本身建立信任。

## 4. XMUDeepLIT/Awesome-Self-Evolving-Agents（163 commits，2026-02-09 → 2026-12-11）

- 02-09 `Initial commit`(README) → 02-12 `project init`（README + 5 figs + `survey_reference.bib`）→ 02-14 换图并补论文 → 之后几乎每 1–3 天一条 `add papers`/`update README`，直到 12 月；10 月有 PR #41 合并。
- **启示**：极简形态的护城河是**持续 10 个月的细水长流**；163 commits、43 fork 换来 507★。

## 5. Embodied-AI-Guide（549 commits，78 PRs，67 contributors）

- 仓库创建 2024-05-17；**可见 git 历史从 2024-12-27 起**（此前历史被改写/压缩过）；2024-12 的镜像显示当时是 6 位署名贡献者（带学历/机构）+ 传统 awesome 分区（RL / IL / LLM for Robotics / 3D Vision / Control / Benchmarks / Useful Info / Communities / Companies）。
- 2025-01~03：高速迭代（前 300 条 commit 中 2025-03 占 69 条）；README 记载 2025-03-15「正式开源」。
- 2025-12-18：Stars > 10,000（写进 News）；2026-01-15：内容重组为「一条主线 + 一张全景图」，README 瘦身、章节拆 `topics/*.md`。
- 2026：进入 PR 维护期（#76–#99：补条目、统一术语、居中 header、修断链、添加 RoboSimStudio/Alloy 等）；2026-11 平均周增约 113★（Upstar 第三方追踪）。
- **启示**：先有"清单版"占位 → 再重构出"教程主线 + 百科"结构 → 用 News 里程碑记账 → 靠贡献者制度长跑。**两次结构性转身**（2024 清单 → 2025 教程化 → 2026 主线+全景图）都发生在星数跃升之前或同期。

## 6. 综合：仓库冷启动的 7 天节奏（推荐模板）

| 天 | 产出 | 判据 |
| --- | --- | --- |
| D0 | `constraints.md`、数字账本、README 首屏（标题/一句话/徽章/TL;DR/3 数字）、LICENSE、CITATION.cff、CONTRIBUTING、Issue/PR 模板 | 仓库可公开、匿名扫描 0 FAIL；**首屏没有图先放占位图也先上线** |
| D1 | Teaser 主视觉 v1（画面 + 后贴标签）、Logo/字标、social preview 1280×640 | 手机 3 秒读懂主张；遮住文字也成立 |
| D2 | 单页站 v1（叙事 8–10 节，复用论文图）、`og:/twitter:/citation_*` 元数据 | 移动端/暗色/分享卡过；Pages 部署成功 |
| D3 | 数据层 v1（JSON）+ 生成脚本（计数/目录）+ `--check` CI | README 数字不再手写 |
| D4 | 交互 v1（矩阵/筛选 demo）或 1 分钟 walkthrough 视频 | 核心交互可点、可深链 |
| D5 | 贡献者流程演练（自己提一个 PR 走一遍模板/CI/合并）、断链巡检 | PR 模板 → CI → review → merge 全通 |
| D6 | 发布检查（匿名/事实/许可/手机/暗色/Lighthouse）+ Release `v0.1`（匿名 PDF 附件） | `repo_audit.py --anonymous --strict` 0 FAIL；可发上线公告 |

> 若团队 >3 人且数据 >150 条：D3/D4 可升级为数据驱动站；否则坚持 Reliable SE 的单文件站。
