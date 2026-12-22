# 13 · 从零构建顶级综述/研究工作仓库 · 全流程 Runbook

> 这份手册把前 12 篇学习（标杆拆解、16 实例、commit 级建设顺序、真实 CSS token、论文故事原子、渠道机制、视觉特效）压缩成**一条从空目录到上线发布的可执行流水线**：每个 Phase 有目标、动作（命令/模板）、产出、验收门禁（Gate）。配套 `skill/survey-repo-builder/`（脚本 + 模板 + 手册）直接调用。
> 默认周期：**D0–D6 共 7 天**搭出匿名版仓库 + 单页站 + 真实证据矩阵；接收后 T 日执行宣发。单人可做，2–3 人更快。

---

## 0. 总览

### 0.1 什么叫"顶级仓库"（6 条验收）

1. **3 秒看懂**：手机首屏出现 Logo/标题、一句话、徽章、teaser、TL;DR、3 个数字。
2. **事实可溯源**：每个数字/结论指回论文节/表/宏；口径不高于论文（保留 editorial / unresolved）。
3. **1 个签名交互**：别人抄不走的东西（例如可交互的 Evidence Matrix，可点击到 witness 原文）。
4. **视觉成体系**：≤6 色、≤3 字体、1 套圆角/阴影；1 个 signature moment；teaser 与论文插图同家族。
5. **可复现的工程**：数据/README/矩阵由脚本生成，CI `--check` 守门；断链/首屏/匿名有体检脚本。
6. **可传播、合规**：匿名期零身份泄露；接收后有清晰的 T-7→T+14 宣发节奏与文案。

### 0.2 角色（可兼任）

| 角色 | 负责 | 产出 |
| --- | --- | --- |
| Maintainer | 定位、README、发版、PR 合并、宣发 | README / Release / 渠道 |
| Data | `site/data/*`、抽取/生成脚本、CI | `evidence-matrix.json`、`blocks.json` |
| Visual | Logo、teaser、色板、页面样式、截图 QA | `assets/teaser/*`、`site/index.html` 视觉 |
| Reviewer | 匿名/事实/许可/无障碍复核 | Gate 检查记录 |

### 0.3 时间线总表

| 时点 | Phase | 产出 | 门禁 |
| --- | --- | --- | --- |
| **D0**（1–2h） | 0 立项与约束 | `docs/constraints.md`、事实账本、`asset-provenance.md` | Gate 0：数字账本与 `main.tex` 一致 |
| **D0**（2–3h） | 1 定位 + 2 骨架 | 故事原子表、仓库骨架（README/治理文件/Issue 模板） | Gate 1–2：`repo_audit --anonymous` 0 FAIL |
| **D1**（4h） | 3 README | 首屏七件套 + 模块 + 生成块 | Gate 3：≤350 行、手机首屏合格 |
| **D1**（4–6h） | 4 视觉 | 色板/Logo/Teaser/Social preview | Gate 4：10 秒自检 + 390px 可读 |
| **D2–D3**（0.5–1.5d） | 5 网站 | `site/index.html` + Pages 部署 | Gate 5：移动/暗色/分享卡/Lighthouse |
| **D3–D4**（3–6h） | 6 数据层与自动化 | 矩阵 JSON、blocks、CI、Pages workflow | Gate 6：`--check` 全绿 |
| **D4–D5**（0.5–1d） | 7 签名交互 | 真实矩阵接入 + 深链 + GIF | Gate 7：无溢出、可点击、可溯源 |
| **D6**（2–3h） | 8 QA + Release | `v0.1-anonymous`、全套检查通过 | Gate 8：0 FAIL + 人工清单 |
| **T-7 → T+14** | 9 实名与宣发 | 实名版、HF/X/公众号/知乎/小红书 | Gate 9：匿名痕迹 0、T 日清单打勾 |
| 长期 | 10 维护 | PR/issue、断链、增量更新 | 每 2–4 周 / 每季度 |

### 0.4 目标目录树（最终仓库）

```
my-survey-repo/
├── README.md                 # 首屏七件套 + 模块 + 生成块（≤350 行）
├── LICENSE · CITATION.cff · CONTRIBUTING.md
├── docs/
│   ├── constraints.md · asset-provenance.md · data-dictionary.md
│   ├── paper-brief.md        # paper_brief.py 生成
│   └── manuscript-anonymous.pdf   # 若期刊允许公开的匿名版
├── assets/
│   ├── logo/{logo.svg, logo-dark.svg, favicon.svg}
│   ├── teaser/{teaser.svg, teaser@2x.png, social-preview-1280x640.png}
│   └── figures/fig01…fig07.(png|svg)
├── site/
│   ├── index.html            # 单文件站（由模板 + bind_site_data.py 生成）
│   └── data/{reports.json, evidence-matrix.json, blocks.json, designs.json}
├── scripts/                  # 从 skill 复制：repo_audit / extract_matrix / paper_brief /
│                             # generate_readme / bind_site_data / check_links
└── .github/
    ├── workflows/{repo-checks.yml, pages.yml, links.yml}
    └── ISSUE_TEMPLATE/{correction.md, suggestion.md}
```

### 0.5 两档网站（先 A 后 B）

| 档 | 形态 | 何时用 | 工期 |
| --- | --- | --- | --- |
| **A 单文件站** | 一个 `index.html`（内联 CSS/JS，零外部依赖）；GitHub Pages 直接托管 | 首版、匿名期、条目 <150、人 <3 | 半天–1 天 |
| **B 数据驱动站** | Vite/React + `data/*` + 双语 + 筛选 + 引用图 | 条目 >150 且有 ≥2 人维护 | 2–3 天 |

> 依据：单文件站可在数天内完成发布；只有条目规模大到手工维护成本过高时才值得上 Vite。**不要倒过来。**

---

## Phase 0 · 立项与约束（Day 0 · 1–2h）

**目标**：把"绝对不能错"的事写在最前面。所有后续物料只从这份底账取数。

### Step 0.1 立项卡（10 项，10 分钟）

| 项 | 填什么 | 示例（占位） |
| --- | --- | --- |
| 论文短名 / 全名 | 见 `main.tex` `\title` | `<Short Title>` / `<Full Title>` |
| 状态 | under review / accepted / arXiv / published | manuscript under review（Anonymous Author(s)） |
| 可公开物 | PDF? 代码? 数据? | 匿名 PDF（视期刊）/ 数据层可公开 / 实名信息禁止 |
| 三个数字 | 摘要/宏表最硬的 3 个 | `<N1> <unit1> · <N2> <unit2> · <N3> <unit3>` |
| 三根支柱 | 论文顶层分类 | `<Pillar 1> · <Pillar 2> · <Pillar 3>` |
| 目标读者 | 谁 30 秒会 Star | <领域内研究者、硕博、工业研究员> |
| 差异点 | 与最近邻 2–3 个工作各一句 | <与最近邻的差异，用自己的话写> |
| 视觉隐喻 | 与论文插图一致的场景 | <与论文插图一致的场景> |
| 姓名/日期 | 今天 | YYYY-MM-DD |

### Step 0.2 匿名/署名判定（写进 `docs/constraints.md`）

| 稿件状态 | README/网站 | PDF | 个人主页/X/公众号 | 社区群 |
| --- | --- | --- | --- | --- |
| **Anonymous（我们）** | `Anonymous Author(s)`、无单位/邮箱/致谢/主页 | 只放匿名版（如允许） | **全部禁止** | 禁止 |
| Accepted / arXiv | 真名/单位/致谢/CITATION 真实 | 终版 + arXiv | T 日启动 | 可建 |

### Step 0.3 事实账本（事实唯一来源）

```bash
SK="$HOME/.workbuddy/skills/survey-repo-builder"      # 或本档案 skill/survey-repo-builder
cp "$SK/scripts/"{paper_brief,extract_matrix,generate_readme,bind_site_data,repo_audit,check_links}.py scripts/
python3 scripts/paper_brief.py paper/main.tex --out docs/paper-brief.md
```
- `docs/paper-brief.md` 自动给出：标题、匿名标记、摘要（宏解析）、Contributions、章节大纲、全部图注+alt、数字宏表、矩阵统计。
- 人工核对：① 摘要里的宏是否换成数字；② 贡献条目语句是否通顺；③ 是否匿名；④ 数字宏表与 `constraints.md` 互抄。

### Step 0.4 素材许可

建 `docs/asset-provenance.md`（模板 `templates/docs/asset-provenance.template.md`）：每张图/字体/截图登记 `文件｜类型｜来源/工具｜prompt/原链接｜许可｜用在哪｜核对`。第三方图必须署名；AI 图留 prompt 文件。

### Step 0.5 一键脚手架（把骨架一次生成）

```bash
python3 "$SK/scripts/new_repo.py" ./my-survey-repo \
  --title "Short Survey Title" \
  --full-title "Short Survey Title: A Subtitle" \
  --one-liner "<One-liner: the question or claim, <=120 chars>" \
  --tagline "<One sentence: what this survey is>" \
  --status "manuscript under review" \
  --website "https://ORG.github.io/my-survey-repo/" \
  --repo-url "https://github.com/ORG/my-survey-repo" \
  --authors "Anonymous Author(s)" --year 2026 --slug my-survey-repo \
  --n1 <N1> --n2 <N2> --n3 <N3> --u1 <unit1> --u2 "<unit2>" --u3 "<unit3>"
```
生成：README、CONTRIBUTING、CITATION.cff、LICENSE、`docs/` 三份底账、Issue 模板、3 个 workflow、6 个脚本、占位 Logo/Teaser、`site/index.html`（模板）、`site/data/blocks.json`。脚本会列出剩余 `__PLACEHOLDER__` 待你填。

**Gate 0**：`docs/constraints.md` 存在且已填；`docs/paper-brief.md` 数字与 `main.tex` 宏一致；`docs/asset-provenance.md` 已建。

---

## Phase 1 · 定位与故事原子（2h）

### Step 1.1 填故事原子表（9 项，来源 `references/paper-to-copy.md`）

`Title → One-liner(≤120 字符) → Tagline → 3 数字 → 3 支柱 → 3 贡献(各≤20 词) → 3 个 worked example → 3 个"能改变决策的比较" → 未决清单 + 诚实声明`。
- 贡献直接改自 `paper-brief.md` 的 Contributions 三条；
- **同一术语全站统一**：同一概念只用一种拼写；三支柱首字母大写。

### Step 1.2 命名与 topics（10 分钟）

- 仓库名：`小写-连字符`、能搜、不带版本号 → `my-survey-repo`；
- 站点 URL：`https://<org>.github.io/<repo>/`；
- Topics（10–15 个）：领域词 + 方法词 + 对象词 + 形式词，例如：`<field>, <method>, <object>, survey, evidence-synthesis`；
- Description 格式：`[Under review] Short title: one-liner.`（接收后换 `[Venue Year]`）。

### Step 1.3 五层文案（一次写全，处处复用）

1. 标签（≤4 词）：`<Pillar 1>` / `<Pillar 2>` / `<Pillar 3>`；
2. 一句话（≤25 词）；
3. TL;DR（3 条 × ≤25 词）；
4. 摘要段（论文 abstract 原句，不改数字）；
5. 长文提纲（博客/知乎/公众号）。

**Gate 1**：故事原子表填满；one-liner ≤120 字符；拿给同领域外人读，能说出"这篇综述回答什么问题"。

---

## Phase 2 · 仓库骨架与治理（Day 0 · 2–3h）

### Step 2.1 本地初始化（匿名期用中性提交身份）

```bash
cd my-survey-repo
git init -b main
git config user.name  "Survey Authors"                 # 匿名期：不要用真名/学校邮箱
git config user.email "anonymous@users.noreply.github.com"
git add . && git commit -m "chore: initialize anonymous survey repository"
```

### Step 2.2 在 GitHub 建库并推送

```bash
gh repo create ORG/my-survey-repo --public \
  --description "[Under review] <Short Title>: <one-liner>." \
  --homepage "https://ORG.github.io/my-survey-repo/"
git remote add origin git@github.com:ORG/my-survey-repo.git
git push -u origin main
gh repo edit --add-topic survey,research,evidence-synthesis
gh repo edit --enable-discussions
```

### Step 2.3 治理文件清单（都已由脚手架生成，逐个填）

| 文件 | 关键点 |
| --- | --- |
| `LICENSE` | 代码 MIT；文本/图 CC BY 4.0（或按出版社要求写清） |
| `CITATION.cff` | 匿名期 `Anonymous Author(s)`；接收后换真名/DOI |
| `CONTRIBUTING.md` | 收录/纠错标准 + 条目格式 + PR checklist + 匿名期禁项 |
| `.github/ISSUE_TEMPLATE/` | `correction.md`（章节/图表/原文引文）、`suggestion.md`（一手链接 + 相关性） |
| `docs/constraints.md` | 状态/匿名规则/事实账本/许可/分工 |
| `docs/asset-provenance.md` | 素材来源与许可 |
| `docs/data-dictionary.md` | `site/data/*` 字段说明 |

### Step 2.4 仓库页面设置（网页里 5 分钟）

- **About**：Description（见 1.2）、Website、Topics；勾选 Discussions；
- **Social preview**：上传 1280×640 图（Phase 4 产出后回来补）；
- **Pages**：Source = GitHub Actions（Phase 5 用）；
- **Features**：Issues、Discussions 开；Wiki 关（避免分裂信息）。

**Gate 2**：`python3 scripts/repo_audit.py . --anonymous` 0 FAIL（WARN 是待填占位，逐条消）。

---

## Phase 3 · README（Day 1 · 4h）

### Step 3.1 首屏七件套（顺序固定）

```
[1] <picture> 双主题 Logo（宽 420–560）
[2] # 标题（审稿期不写会议）
[3] **One-liner** + *Tagline*
[4] 徽章条 ≤7 枚（flat-square）：Status · Reports · Contrasts · Families · Website · License
[5] 锚点导航：Overview · Three decisions · Evidence matrix · Designs · Cite · Contribute
[6] Teaser（全宽 SVG/PNG，alt 写整句）
[7] TL;DR 3 条 + 三数字
```
示例见学习档案 `10` §10.1，模板 `templates/README.template.md`。

### Step 3.2 正文模块（按序，缺则删）

`📢 News（3–6 条里程碑）→ 🧭 Why this survey（与最近邻各一句）→ 📐 Framework（框架图 + 三卡）→ 📊 Evidence at a glance（数字 + 一张可单传的表/图）→ 🔬 Worked examples（2–4 个）→ 🧩 Designing the missing comparison → ❓ What remains unresolved → 🗂️ Catalog（<details> 或生成块）→ 👍 Citation → 🤝 Contributing → 🏷️ License`（接收后补 ⭐ Star History / 🙏 Acknowledgements）。

### Step 3.3 生成块（数字不手写）

`README.md` 中放：
```markdown
<!-- BEGIN GENERATED COUNTS -->
**<N1> <unit1> · <N2> <unit2> · <N3> <unit3>**
<!-- END GENERATED COUNTS -->
```
`site/data/blocks.json` → `{"GENERATED COUNTS": "**<N1> <unit1> · <N2> <unit2> · <N3> <unit3>**", "CATALOG": "| … |"}`
```bash
python3 scripts/generate_readme.py README.md site/data/blocks.json          # 写入
python3 scripts/generate_readme.py README.md site/data/blocks.json --check  # CI 用
```

### Step 3.4 写作规则（硬约束）

- 表 > 段落；`<details>` > 长列表；代码块 > 描述；每节 1 个 emoji，全篇统一。
- 每个链接有描述性锚文本；图必有 alt；要链的标题加 `<a id="..."></a>`。
- 一段 ≤4 行；一句 ≤25 词；**禁用词（审稿期）**：accepted / to appear / we thank / our previous work / 邮箱 / 真名；**任何时期**：TODO / TBD / lorem / placeholder（未完成的素材用明确日期或删）。
- 长度 ≤350 行（约 25–35 KB）；超了拆 `docs/`。

**Gate 3**：`repo_audit` README 项全 PASS（title/badges/teaser/TL;DR/citation/contributing）；本地链接/图片全部存在；手机宽 390px 首屏（折叠线≈600px 高）含标题+一句话+teaser+按钮。

---

## Phase 4 · 视觉与 Teaser（Day 1 · 4–6h）

### Step 4.1 先定 token（30 分钟，决定 40% 高级感）

```css
:root{ --bg:#f7f5f0; --panel:#fff; --ink:#14181f; --muted:#5b6472; --line:#e3ded4;
       --indigo:#1f3a8a; --teal:#2f7a63; --amber:#b07a2a; --violet:#9a4f45; /* accent colors sampled from the manuscript figures */
       --radius:14px; --wrap:1040px; }
```
- 色 ≤6；字体 ≤3（Inter/Sora/Noto Sans SC 或系统字体；衬线标题只选一种）；圆角/阴影各 1 套；
- 语义色与内容维度一一对应：三支柱色必须 = 论文插画/图内色（从你的插图取样，写进 `docs/asset-provenance.md`）。

### Step 4.2 Logo/字标（1–2h）

- 符号 + 英文全称；`logo.svg`（亮）+ `logo-dark.svg`（暗）+ `favicon.svg`（32px 可辨）；
- 与论文插画同家族（暖纸底 + 深蓝描边）；缩到 32px 不糊、单色可印。

### Step 4.3 选 Hero 范式（5 选 1，见 `12` §1）

① 大字 + 数据图（公开清单站点）｜② 渐变天空 + 3D 标题（Reliable SE）｜③ 全幅插画地图（hello-algo）｜④ 学术居中 + teaser（Nerfies）｜⑤ 编辑侧栏（Lumina）。
**推荐**：优先选与论文插图同风格的居中 hero——标题 + 按钮 + 3 数字 + 主视觉。

### Step 4.4 Teaser 制作（核心交付，2–3h）

1. **选原型**：A 三联 3D diorama｜B AI 隐喻插画 + 标签卡｜C 矢量信息图｜D 全幅插画地图。按论文插图的风格选原型。
2. **写分镜**（模板见学习档案 `10` §10.6）：画面元素、标签词（≤6 个、每个 ≤4 词）、色板、留白、底部图例条、社交卡裁法。
3. **生图只出画面**（`12` §5 prompt 骨架）：暖纸底 + 深蓝手绘描边 + 机器人 + 检查点卡 + 三色轨道 + 空白标签牌 + `16:9` + `no text, no watermark`；同风格出 2–3 张挑 1 张。
4. **后贴文字**：Figma / PPT / HTML 叠真实文字（标题药丸、标签卡、底部图例条），**绝不让生图模型写长句**。
5. **导出**：`teaser.svg`（文字转曲）+ `teaser@2x.png`（≥2560×1440）+ `social-preview-1280x640.png`（另构图：放大标题、砍次要标签）。
6. **登记**：`docs/asset-provenance.md`（工具、prompt 文件、候选图、许可）。

### Step 4.5 视觉自检（10 秒，`12` §8）

眯眼看首屏落点是否标题；强效果是否只有 1 个；遮住文字画面是否成立；390px 宽三个词标签可读；与论文 01 图并排像同一家出品。

**Gate 4**：`assets/teaser/` 三件套 + `assets/logo/` 三件套齐全；`asset-provenance.md` 已登记；首屏 10 秒自检通过；social preview 已上传 GitHub。

---

## Phase 5 · 项目网站（Day 2–3 · 4h–1.5d）

### Step 5.1 选择档位（见 0.5）

先做档 A（单文件）；数据/人力上来后再评估档 B。

### Step 5.2 套模板 + 填真实数据

```bash
cp "$SK/templates/index.template.html" site/index.html
# 绑入真实矩阵（若已有 site/data/evidence-matrix.json）：
python3 scripts/bind_site_data.py --template "$SK/templates/index.template.html" \
    --data site/data/evidence-matrix.json --out site/index.html
```
模板已含：10 个 section（Hero/TL;DR/Three decisions/Examples/Matrix/Designs/Unresolved/Catalog/Cite + footer）、明暗双主题、矩阵 legend、`<dialog>` 抽屉、`#cell-<key>-<col>-<CODE>` 深链、复制按钮。
替换清单：`<title>`/description/canonical/og/twitter 的标题与 URL；`citation_title/author/date/pdf_url`；Hero 文案（用 10 §10.1）；`docs/manuscript.pdf` 链接；`data/evidence-matrix.json` 下载链接；footer 许可；`ORG/REPO`。

### Step 5.3 `<head>` 元数据（缺一项分享/检索就残）

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="ONE-LINER">
<link rel="canonical" href="https://ORG.github.io/REPO/">
<meta property="og:type" content="article"><meta property="og:title" content="TITLE">
<meta property="og:description" content="ONE-LINER"><meta property="og:url" content="…">
<meta property="og:image" content="https://ORG.github.io/REPO/assets/teaser/social-preview-1280x640.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="…"><meta name="twitter:image" content="…">
<!-- Highwire Press（Google Scholar） -->
<meta name="citation_title" content="FULL TITLE"><meta name="citation_author" content="Anonymous">
<meta name="citation_publication_date" content="2026/12/16"><meta name="citation_pdf_url" content="…">
<meta name="citation_abstract_html_url" content="https://ORG.github.io/REPO/">
<meta name="citation_keywords" content="<keyword 1>; <keyword 2>; <keyword 3>">
```

### Step 5.4 页面纪律

- 10 节顺序不改；每节：`eyebrow 编号 + H2 + 一行 lede + 内容`；
- 卡片 `radius 14–20 + 1px line + 轻阴影`；主色只用于链接/当前项/强调词；
- 交互是增强：正文/表格/图注在静态 HTML；`<noscript>` 或降级提示；
- 无障碍：`alt`/`aria-label`/`:focus-visible`/Esc 关抽屉/`prefers-reduced-motion` 关动画；
- 性能：hero 图 ≤300KB；单页 CSS ≤60KB；`backdrop-filter` ≤2 处；脚本 `defer`。

### Step 5.5 部署 Pages（workflow 已在仓库）

`.github/workflows/pages.yml` → push `site/**` 自动构建；Settings → Pages → Source = GitHub Actions。
```bash
git add site && git commit -m "feat(site): publish single-page project site" && git push
gh run watch    # 等部署完成；打不开先看 Pages 设置与相对路径
```

**Gate 5**：`gh run` 绿；手机 390px 无横滑；暗色可读；分享卡（og:image）预览正常；无控制台错误；Lighthouse 性能/无障碍 ≥90；`/repo/` 下所有相对链接可用。

---

## Phase 6 · 数据层与自动化（Day 3–4 · 3–6h）

### Step 6.1 抽取 Evidence Matrix（论文锚点 → JSON）

```bash
python3 scripts/extract_matrix.py paper/main.tex --out site/data/evidence-matrix.json
# 期望统计：reports=<N> cells=<M> witnesses=<M> orphans=0 missing_url=0 missing_locator=0
```
- 校验规则：行=19、列=7、每个 `\hyperlink{cell-…}` 都有 `\hypertarget`；失败会直接报错；
- schema 见 `docs/data-dictionary.md`；`--check` 进 CI；论文改 → 重跑（`--check` 会报 out of date）。

### Step 6.2 把 README 数字/目录变成生成块

见 Phase 3 Step 3.3；`blocks.json` 的 key 必须与 README 的 `<!-- BEGIN KEY -->` 成对出现（脚本会报缺失/多余）。

### Step 6.3 论文 brief 保鲜

`python3 scripts/paper_brief.py paper/main.tex --out docs/paper-brief.md`，提交进仓库；论文改动时重跑并 diff。

### Step 6.4 CI（三件套已在 `.github/workflows/`）

| workflow | 触发 | 检查 |
| --- | --- | --- |
| `repo-checks.yml` | PR/push 改 README/site/scripts/docs | `generate_readme --check`、`extract_matrix --check`、`repo_audit --anonymous` |
| `pages.yml` | push `site/**` | 部署 Pages |
| `links.yml` | 每周一 + 手动 | `check_links.py` 失败自动开 issue（label link-check） |

### Step 6.5 本地全套验收命令

```bash
python3 scripts/generate_readme.py README.md site/data/blocks.json --check
python3 scripts/extract_matrix.py paper/main.tex --out site/data/evidence-matrix.json --check
python3 scripts/repo_audit.py . --anonymous
python3 scripts/check_links.py README.md site/index.html
```

**Gate 6**：四条命令 0 FAIL；CI 绿；`docs/data-dictionary.md` 与实际字段一致。

---

## Phase 7 · 签名交互：Evidence Matrix 浏览器（Day 4–5 · 0.5–1d）

### Step 7.1 功能规格（模板已内置，按此验收）

| 功能 | 规格 |
| --- | --- |
| 表 | 19 行报告 × 7 列（round/branch/operation/buy/content/adopt/rule）；sticky 表头；`overflow-x:auto`；空列显示 `–` |
| chip | 每格 1–3 个 code chip（T/C/S/A/E/H/V/X）；可点击、`:focus-visible` |
| legend | 8 个编码 + "dash = no located witness" 常驻表下（文案见 `10` §4） |
| 抽屉 | `<dialog>`：标题（报告 · 列 · 编码）、witness 句子、locator、mechanism id、`Open primary source ↗`（如有 url） |
| 深链 | 点击写 `history.replaceState('#cell-<key>-<col>-<CODE>')`；带 hash 打开自动弹抽屉（与 PDF 超链接同构） |
| 关闭 | 点遮罩 / × / Esc 均可 |
| 筛选（可选） | chips 按 code 或列过滤，未匹配行 opacity .25；搜索框按报告名 |
| 降级 | 无 JS 时至少能看到静态表与论文图/图注 |

### Step 7.2 接入真实数据

```bash
python3 scripts/bind_site_data.py --template "$SK/templates/index.template.html" \
    --data site/data/evidence-matrix.json --out site/index.html
# 本地渲染检查（有 Chrome 时）：
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-sandbox --disable-gpu \
  --window-size=1280,4300 --screenshot=/tmp/site.png "file://$PWD/site/index.html"
```
（若继续用模板做骨架，改版后重跑 `bind_site_data.py` 即可，数据与视图不耦合。）

### Step 7.3 验收

19 行全部渲染、无横向溢出（1280px）；点任意 chip 能弹出 witness；控制台无错；hash 深链刷新后能自动打开；键盘 Tab 能走到每个 chip；弹窗可 Esc 关。

### Step 7.4 15–30 秒演示 GIF/录屏（可选，宣发用）

分镜：① 标题 + 三数字（3s）→ ② 三支柱卡（4s）→ ③ 矩阵：点任意一格 → 弹窗展示 witness 与 locator（8s）→ ④ 切到 "unresolved" 清单（3s）→ ⑤ 仓库/网站地址（2s）。用系统录屏 + `ffmpeg` 转 GIF/MP4，≤5MB，**务必带字幕**。

**Gate 7**：Step 7.3 全过；`assets/derived` 或仓库里留一张真实矩阵截图（docs/screenshots/matrix.png）备宣发。

---

## Phase 8 · 发布前 QA 与 v0.1 Release（Day 6 · 2–3h）

### Step 8.1 自动门禁（一条条跑，必须全绿）

```bash
python3 scripts/repo_audit.py . --anonymous --strict       # 0 FAIL / 0 WARN（或逐条解释）
python3 scripts/generate_readme.py README.md site/data/blocks.json --check
python3 scripts/extract_matrix.py paper/main.tex --out site/data/evidence-matrix.json --check
python3 scripts/check_links.py README.md site/index.html
git grep -nE "yourname|yourname|youruni|@[a-z0-9.-]+\.(edu|cn|com)|accepted|to appear" -- . ':!docs/paper-brief.md' || true
```
另：`pdfinfo docs/manuscript-anonymous.pdf` / `exiftool` 确认 PDF 元数据无作者；图片无 EXIF。

### Step 8.2 人工门禁（10 分钟）

- [ ] 匿名：README/网站/CITATION/issue 模板/工作流/图片/PDF 元数据 0 身份线索；
- [ ] 事实：每个数字都能指回 `main.tex` 节/表/宏；`editorial / unresolved` 至少各出现一次；
- [ ] 图：7 张图 alt/图注与 `10` §8 一致；插画风两条待核已改；
- [ ] 视觉：`12` §8 十秒自检；390px 首屏；暗色；`prefers-reduced-motion`；
- [ ] 交互：矩阵点击、弹窗、深链、键盘；
- [ ] 链接：网站按钮/PDF/BibTeX/复制按钮都有真实去处（无 `href="#"`）。

### Step 8.3 打 Release

```bash
gh release create v0.1-anonymous docs/manuscript-anonymous.pdf \
  --title "v0.1 · anonymous manuscript & companion repository" \
  --notes "Anonymous survey manuscript (if permitted), evidence matrix data, and single-page site. Source checks were editorial; independent readings remain outstanding."
```
（若期刊不允许公开 PDF，则只打 tag + 不放附件。）

### Step 8.4 Definition of Done（v0.1）

- [ ] 六条"顶级仓库"验收（§0.1）全部满足
- [ ] Gate 0–7 全部记录在 `docs/` 或 issue（可追溯）
- [ ] Release 已发布；Pages 在线；CI 绿
- [ ] News 写 2–3 条里程碑（如：v0.1 anonymous release / site online）

**Gate 8**：以上全勾。**此时仓库已达"可公开、可被引用、可被转发"状态，只等接收。**

---

## Phase 9 · 接收后：实名切换与宣发（T-7 → T+14）

### Step 9.1 T-7~T-1：匿名 → 实名切换清单

| 位置 | 改什么 |
| --- | --- |
| README | 作者/单位/致谢/个人链接；徽章加 `arXiv`/`Venue`/`HF Paper`/`X`；News 加接收消息 |
| `CITATION.cff` | 真名、ORCID、版本、日期、`preferred-citation`（journal/doi） |
| `site/index.html` | `citation_author` × N、`citation_publication_date`、`citation_conference_title`/`citation_doi`；作者区链接；按钮加 arXiv/HF |
| `docs/` | 终版 PDF（去 `anonymous` 文件名）；`UNRESOLVED` 清单仍保留 |
| `LICENSE` | 确认与出版社一致 |
| git | **建议新建干净历史或用组织账号推送**（避免旧 commit 作者邮箱泄露——若之前用了匿名邮箱无妨） |
| 素材 | 新增实名版 Logo/teaser 如需 |

### Step 9.2 T 日 Timeline（按小时）

| 时点 | 动作 |
| --- | --- |
| T-1 晚 | 写好 X thread（5–7 条）、HF 首帧 GIF/视频（15–30s）、公众号 3000 字稿 + ≤2000 字版、知乎提纲、小红书 4 卡；确认 arXiv 月额度（2026 新规：每人每月 ≤2 篇、active ≤3） |
| T 日 上午（UTC） | arXiv 上线 → HF **claim 作者** → `papers/submit` 提交（14 天窗口；首帧视频必传；模型/数据卡写 arXiv URL；评论区开帖）→ X thread（外链放自回复；hashtag ≤1；@ 合作者 ≤3）→ 主页/项目页 News → 通知合作者 |
| T+1~3 | 52CV 自荐（amos@52cv.net，附 200 字+链接）→ 机器之心 AIxiv（liyazhou@jiqizhixin.com）→ 量子位（ai@qbitai.com，≤2000 字，不收 benchmark）→ 知乎长文（作者本人） |
| T+3~7 | 小红书 4 卡（封面 7–12 字、AI 标识、前 2 小时回评）→ B站（可选）→ 收录报道记入 News（带链接） |
| T+7~14 | 英文博客/回推；awesome list PR；HelloGitHub/周刊自荐；HF 窗口关闭后复盘 |
| 之后 | 2–4 周维护；季度断链巡检；**只记可核实报道** |

> 首发排他：新智元/模智空间要求首发 → 先定"谁首发"再投其他；52CV/知乎/小红书不要求首发可同步铺。

### Step 9.3 度量表（每周记一次）

| 周 | stars | forks | 网站 UV | HF upvotes | 渠道动作 | 24h star 增量 |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| W1 | | | | | HF + X + 52CV | |

**Gate 9**：匿名痕迹 grep 0 命中；HF/X/公众号/知乎/小红书按上表至少完成 3 个渠道；News 记录真实链接。

---

## Phase 10 · 长期维护

| 频率 | 动作 |
| --- | --- |
| 每 2–4 周（30 分钟） | 收 PR / 回 issue（首响 ≤72h）；更新 News/计数；`generate_readme --check` |
| 论文每次改版 | 重跑 `extract_matrix` / `paper_brief` / `blocks` → diff → 提交；图注/数字同步复核 |
| 每季度 | `check_links.py` 全量巡检；`repo_audit --strict`；更新 `CITATION.cff` 版本与 tag |
| 口径纪律 | 目录更新先于稿件修订时写明 "catalog additions precede the next manuscript revision" |

**原则**：任何"需要记得同步"的数字都不手写；任何"看似完成"的步骤都要有 Gate 记录。

---

## 附录 A · 命令速查

```bash
SK="$HOME/.workbuddy/skills/survey-repo-builder"
# 0. 脚手架
python3 "$SK/scripts/new_repo.py" ./repo --title "…" --one-liner "…" --slug repo --n1 19 --n2 33 --n3 25
# 1. 论文 → brief / 矩阵
python3 scripts/paper_brief.py paper/main.tex --out docs/paper-brief.md
python3 scripts/extract_matrix.py paper/main.tex --out site/data/evidence-matrix.json
# 2. README 生成块
python3 scripts/generate_readme.py README.md site/data/blocks.json [--check]
# 3. 站点绑定数据
python3 scripts/bind_site_data.py --template "$SK/templates/index.template.html" --data site/data/evidence-matrix.json --out site/index.html
# 4. 体检
python3 scripts/repo_audit.py . --anonymous [--strict]
python3 scripts/check_links.py README.md site/index.html
# 5. 自测 skill 自身
bash "$SK/scripts/selftest.sh"
# 6. 截图验收（有 Chrome）
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-sandbox --disable-gpu \
  --hide-scrollbars --virtual-time-budget=3000 --window-size=1280,4300 --screenshot=/tmp/site.png "file://$PWD/site/index.html"
```

## 附录 B · 模板 / 脚本对照

| 需要 | 用 |
| --- | --- |
| 一键生成骨架 | `scripts/new_repo.py` |
| README 骨架 | `templates/README.template.md` |
| 贡献规则 / 引用 / 许可 | `templates/CONTRIBUTING.template.md` · `CITATION.template.cff` · 脚手架 LICENSE |
| 底账文档 | `templates/docs/{constraints,asset-provenance,data-dictionary}.template.md` |
| 单页站（含矩阵 legend/抽屉/深链/暗色） | `templates/index.template.html` + `scripts/bind_site_data.py` |
| Issue 模板 / 宣发文案 | `templates/issue_*.md` · `templates/promo.template.md` |
| CI | `templates/workflows/{repo-checks,pages,links}.yml` |
| 体检 / 断链 / 自测 | `scripts/repo_audit.py` · `check_links.py` · `selftest.sh` |

## 附录 C · 25 个常见坑

1. 首屏没有图 → 不会被转发；占位图也要先上。
2. 徽章超过 7 枚 / 混用圆角 → 廉价感。
3. 手写计数 → 必坏；用 BEGIN/END + 脚本。
4. 长目录塞进 README → 手机不可读；用 `<details>` 或生成块。
5. 匿名期用了真实 git 邮箱 / PDF 元数据带作者 / 图片 EXIF。
6. 生图模型写中文长句 → 乱码；文字一律后贴。
7. 首屏同时两个强效果（粒子 + 3D 倾斜 + 扫光叠加）。
8. 三支柱色与论文插图不一致 → 看起来像拼凑。
9. 引用第三方 teaser 素材不署名 → issue 被质疑（Zeyu 前车之鉴）。
10. hover 放大 1.1 引发布局跳动。
11. `backdrop-filter` 滥用导致滚动掉帧。
12. 忘记 `prefers-reduced-motion` 与 `:focus-visible`。
13. 网站部署在子路径，链接写成绝对 `/assets/...` → 404。
14. `og:image` 用了 7MB PNG → 分享卡加载失败；压到 1280×640 ≤300KB。
15. 忘记 `citation_*` 元数据 → Google Scholar 抓不到。
16. 矩阵 hyperlink 与 hypertarget 不一致 → 抽取脚本报错（好事，别绕过）。
17. 网站改版后忘了重跑 `bind_site_data.py` → 页面还是旧数据。
18. `href="#"` 假按钮 → 体检 WARN。
19. 把 "unresolved" 删掉只留正面结论 → 违背口径。
20. 把 "editorial checks" 写成 "verified"。
21. 双盲期发推 / 投稿 / 认领 HF。
22. 公众号首发顺序没排 → 被拒后无处可投。
23. 把链接放 X 主贴正文 → 降权；hashtag 一堆。
24. 买星 / 互投 / 请朋友刷 HF 票。
25. 只做仓库不做分发（FlashMo 页面完整却 1★）。

## 附录 D · 质量门禁卡（可打印）

```
[ ] Gate 0  数字账本 / 匿名判定 / 素材 provenance
[ ] Gate 1  故事原子 9 项 + one-liner ≤120 字符 + topics 10+
[ ] Gate 2  repo_audit --anonymous 0 FAIL；治理文件齐；About/Discussions/Pages 设好
[ ] Gate 3  README ≤350 行；首屏七件套；手机 390px 折叠线以上含标题/一句话/teaser/按钮
[ ] Gate 4  Logo×3 + Teaser×3 + social preview 上传；色 ≤6 字 ≤3；10 秒自检过
[ ] Gate 5  Pages 绿；暗色/移动/分享卡/Lighthouse；无 console error
[ ] Gate 6  extract --check / generate --check / audit / links 全过；CI 绿
[ ] Gate 7  真实矩阵渲染无溢出；chip→抽屉；#cell- 深链；Esc 可关
[ ] Gate 8  strict audit 0 FAIL/WARN；匿名 grep 0；Release v0.1 已发
[ ] Gate 9  实名切换清单全勾；T 日 HF/X/公众号/知乎/小红书 至少 3 渠道；度量表建立
```

## 附录 E · 定位卡占位模板（直接填）

| 项 | 值 |
| --- | --- |
| 仓库名 / 站点 | `<repo-slug>` / `https://<org>.github.io/<repo-slug>/` |
| 全名 | `<Full Title>` |
| One-liner | `<问题句或主张，≤120 字符>` |
| Tagline | `<一句话说明它是什么>` |
| 状态 / 作者 | `manuscript under review · Anonymous Author(s)` |
| 数字 | `<N1> <unit1> · <N2> <unit2> · <N3> <unit3>` |
| 三支柱 / 色板 | `<Pillar 1> <hex1> · <Pillar 2> <hex2> · <Pillar 3> <hex3>`（从论文插图取样） |
| 图件 | `<fig01-slug> · <fig02-slug> · ...` |
| 论文源 | `paper/main.tex` |

---

## 附录 F · 单篇论文变体（v2.5 增补）

当对象不是综述而是**单篇论文**（1 篇稿件 + 结果表 + 可能的 supplement 代码）时，主流程 Phase 0–8 不变，替换以下环节，细节全在 `references/single-paper-repo-playbook.md`：

| 环节 | 综述做法 | 单篇做法 |
| --- | --- | --- |
| Phase 0 事实源 | `main.tex` 唯一 | **先对齐投稿 PDF**：多份 Overleaf 导出时 `pdftotext submitted.pdf - | grep 头条数字` 锁定 `full.tex`；`constraints.md` 写下被取代旧版的"死数字" |
| Phase 0 数据层 | `extract_matrix.py` → evidence-matrix | 新写 `extract_results.py`：`\label{tab:…}` → 行 → JSON（longtable 先切 `\endlastfoot`；headline 断言；`FACTS` proof 断言；`--check`） |
| Phase 1 定位 | 三支柱（论文顶层分类） | 三机制（论文里的三个组件）+ 三数字（主结果 / 方法体量 / 评测覆盖） |
| Phase 3 README | 目录表 / 矩阵 | 生成表（主表带 Δ vs baseline 列）+ 积极数字加粗 + `$…$` 公式 + 代码地图 `<details>` |
| Phase 4 视觉 | 三色语义 | 两色（墨 + 单一点缀色）；像标走「论文母题 → 候选表 → 三专家两轮」；全站 0 个大写标签 |
| Phase 5 网站 | 单文件站 + 矩阵浏览 | 单文件站 + 两份账本（主结果账本 / 条件浏览器）+ MathJax SVG 公式 + 等高 bento 对齐 |
| Phase 6 自动化 | generate_readme / extract_matrix | generate_readme（blocks.json）/ extract_results / inline_site_assets / repo_audit / check_links |
| Phase 7 交付 | Release | 另加：`code/` 代码快照 + `code/README.md`；交付目录根 `README.md` 追加时间线 |

**v2.5 新增 9 个坑（接附录 C 编号）**

26. 多份 Overleaf 导出不看日期/PDF 就抄数字 → 全站数字来自旧版；先对齐投稿 PDF，并在 `docs/constraints.md` 记下旧版已作废。
27. longtable 解析不切 `\endlastfoot` → 行数为 0 或截断。
28. 表格/README 里的数学含裸 `|`（`|Δ|`）→ 断表；用 `\lvert…\rvert`（README）或转义（md 表）。
29. 公式用 `<sub>/<sup>` 手搓或纯 mono 文本 → 用户要求"LaTeX 正确编译"；走 MathJax SVG；嵌手写 SVG 时 `xlink:href` 不换 `href` 直接破图。
30. 同公式 key 复用不重编 id → 页面出现重复 `MJX-*` id；重复时 `MJX-` → `MJX{n}-`。
31. 文件名 `xxx@2x.png` 被审计当邮箱 FAIL；`docs/` 逐字列禁用词触发 WARN。
32. 全大写小字标签（mono caps 9–11px）→ 被批"丑、可读性差"；导航 <14px 被批"太小"；一律句式大小写 Inter + 字号下限。
33. "积极数据"没加粗 → 页面"没看头"；建立 `.win/.win-b/.bad` + 账本 Δ 列 + Proposed 徽标 + 生成表加粗。
34. 主图塞半栏（≈530px）显小且不齐 → 主图通栏上下排；1+3 bento 一边空 → 2×2 等高；Citation 两栏底不齐 → `flex:1` + `grid-auto-rows:1fr`；390px 截图用 headless 直出会被最小窗宽骗 → 用 390px iframe 壳；全页截图要 `--force-prefers-reduced-motion`。
