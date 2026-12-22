# 项目网站手册（两档方案 + head 元数据 + 数据层 + 自动化）

## 1. 两档方案

| 档 | 何时用 | 形态 | 工期 |
| --- | --- | --- | --- |
| **A 单文件论文站** | 首版、审稿期、人手少 | `site/index.html` + `styles.css` + 可选 `app.js`；无构建；GitHub Pages 直接托管 | 半天 |
| **B 数据驱动交互站** | 有结构化数据（论文库/矩阵/图谱）且持续更新 | Vite/React（或原生 JS）+ `data/*.json`；`npm run build` → Pages | 2–3 天 |

> 先 A 后 B：A 上线再迭代，别等 B。

## 2. `<head>` 必填清单（缺一项 Google/社交分享就残）

```html
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SHORT TITLE</title>
<meta name="description" content="ONE-LINER">
<link rel="canonical" href="https://ORG.github.io/REPO/">
<meta name="theme-color" content="#ffffff">

<!-- Open Graph / Twitter -->
<meta property="og:type" content="article">
<meta property="og:title" content="FULL TITLE">
<meta property="og:description" content="ONE-LINER">
<meta property="og:url" content="https://ORG.github.io/REPO/">
<meta property="og:image" content="https://ORG.github.io/REPO/assets/teaser/social-preview-1280x640.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="SHORT TITLE">
<meta name="twitter:description" content="ONE-LINER">
<meta name="twitter:image" content="https://ORG.github.io/REPO/assets/teaser/social-preview-1280x640.png">

<!-- Highwire Press：让 Google Scholar 抓取在线论文 -->
<meta name="citation_title" content="FULL TITLE">
<meta name="citation_author" content="Last, First">   <!-- 每位作者一行；审稿期放 Anonymous -->
<meta name="citation_publication_date" content="2026/12/16">
<meta name="citation_pdf_url" content="https://ORG.github.io/REPO/docs/paper.pdf">
<meta name="citation_abstract_html_url" content="https://ORG.github.io/REPO/">
<meta name="citation_keywords" content="<keyword 1>; <keyword 2>; <keyword 3>">
<!-- 接收后：citation_conference_title / citation_journal_title / citation_doi -->

<link rel="icon" href="assets/logo/favicon.svg" type="image/svg+xml">
```

可选：`application/ld+json`（`@type: ScholarlyArticle`，字段 name/author/abstractURL/sameAs）。

## 3. 叙事单页的 section 顺序（论文站）

```
header(粘性导航) → hero(teaser + 标题 + 作者 + 按钮 + 3 数字)
→ tldr(3 bullets + 诚实声明条)
→ framework(3 概念卡 + 框架图)
→ worked-examples(2–4 卡)
→ matrix / explorer（静态表或交互）
→ evidence(结论卡 + 敏感性)
→ designs(对照设计卡)
→ unresolved(清单)
→ catalog(表/折叠)
→ citation(BibTeX + copy 按钮) → footer(reset: license + 声明)
```

**设计 token**：`--bg`, `--fg`, `--muted`, `--accent`（≤3 色）；`@media (prefers-color-scheme: dark)` 覆盖；字体 `system-ui` 优先，Google Fonts 用 `display=swap`；正文 16–18px，行高 1.6；内容最大宽 960–1080px；移动端单列（`@media (max-width: 768px)`）。

## 4. 交互式证据浏览器（矩阵/论文库）最小实现

- 数据：`site/data/*.json`；页面加载后渲染 `<table>`；筛选 chips（多选组合 AND/OR 明示）+ 搜索框 + 排序；
- 详情：`<dialog>` 抽屉展示 desc / locator / 外链 / mechanism id；
- 深链：`#cell-<key>-<col>-<CODE>` 与论文 PDF 超链接同构，打开时自动定位并弹出；
- 可访问性：表头 `scope="col"`、`aria-label`、键盘 Esc 关抽屉、`prefers-reduced-motion` 时禁用过渡；
- 无 JS 降级：静态表格仍在 HTML 里（或 `<noscript>` 提示）。
- B 档（React）顺序抄 awesome-rsi：**搜索 → 多维标签 → 展开详情 → 排序 → 引用图**。

## 5. 数据层约定

- **唯一数据源** `site/data/`（或 `site/src/data/`）；README 计数、网站、图表都从它生成。
- JSON 必填：`schema_version`、`generated_at`、`items`；每条有稳定 `id`（与论文 cite key 一致优先）。
- 校验脚本：字段类型、id 唯一、外链格式、计数与数组长度一致；CI 必跑。
- 能从论文源文件抽取的（如 `main.tex` 的 `\hyperlink` + `\hypertarget`），**写抽取脚本而不是手抄**；加 `--check` 模式对比现有 JSON 是否过期。
- `<!-- BEGIN GENERATED X --> … <!-- END GENERATED X -->` 标记块由生成脚本替换，人工不改块内。

## 6. GitHub Actions

> skill 自带可直接复制的模板：`templates/workflows/repo-checks.yml`（生成块/矩阵/体检三项 `--check`）、`pages.yml`（静态站部署）、`links.yml`（每周断链巡检开 issue）；配套脚本：`scripts/generate_readme.py`、`scripts/extract_matrix.py`、`scripts/check_links.py`、`scripts/repo_audit.py`，以及一键自测 `scripts/selftest.sh`。

**readme 校验（PR）**

```yaml
name: Check README catalog
on:
  pull_request:
    paths: ['README.md', 'scripts/**', 'site/data/**']
permissions: { contents: read }
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: node scripts/generate-readme.mjs --check
```

**部署 Pages**

```yaml
name: Deploy site
on:
  push: { branches: [main], paths: ['site/**', '.github/workflows/pages.yml'] }
  workflow_dispatch:
permissions: { contents: read, pages: write, id-token: write }
concurrency: { group: pages, cancel-in-progress: true }
jobs:
  deploy:
    environment: { name: github-pages, url: "${{ steps.deployment.outputs.page_url }}" }
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with: { path: site }          # B 档改为先 npm ci && npm run build，再 path: site/dist
      - id: deployment
        uses: actions/deploy-pages@v4
```

> 部署后检查：仓库 Settings → Pages → Source = GitHub Actions；等待 1–2 分钟；子路径站点所有链接用相对路径（`./assets/...`）或带 `base`。

## 7. 验收清单

- [ ] 首屏 3 秒看懂；手机不横向滚动；暗色正常
- [ ] 图片有 `alt`；字体 `display=swap`；脚本 `defer`
- [ ] Lighthouse 性能/无障碍 ≥90；无控制台错误；所有按钮有真实去处
- [ ] 分享卡（og:image 1280×640）在 X/微信预览正常
- [ ] `citation_*` 标签与论文一致（Google Scholar 抓取）
- [ ] `sitemap.xml`、`robots.txt`、`404.html`（Pages 支持）
- [ ] README 里网站入口链到 Pages，无 404；Pages 里 Paper 按钮链到 PDF


## 8. 双语站点（EN / 中文切换）

- 入口：header 右侧放一个 `EN | 中文` pill 切换（`data-lang-btn="en|zh"`），**不随窄屏隐藏**；`html lang` 随切换改为 `en` / `zh-CN`。
- 状态：初始语言 = `?lang=zh|en` > `localStorage['site-lang']` > 浏览器语言（`navigator.language` 以 zh 开头取中文）> 默认 en；切换时写回 localStorage。
- 文案组织（单文件站推荐）：英文在 HTML 里做默认；中文放一个 `ZH = { "css选择器": "中文 innerHTML" }` 映射 + `ZH_MULTI = [[selector,[...按序替换...]]]`（用于导航、统计标签等重复元素）。首次应用前把英文 `innerHTML` 存进 `Map`，切回英文时还原。JS 动态文案（矩阵状态、抽屉、灯箱、敏感性、空态、复制按钮、catalog）走 `t()` 字符串表。
- 动态组件：切语言时重渲染矩阵表体 / catalog，刷新已打开的抽屉与灯箱，重算 `aria-label`、搜索 `placeholder`、`document.title` 与 `meta description`、`og:description`。
- 字体：CJK 回退写进变量：serif 栈加 `"Noto Serif SC","Songti SC","Source Han Serif SC"`；sans 栈加 `"PingFang SC","Noto Sans SC"`；zh 下把 display 字重调到 600、`letter-spacing:0`、`em {font-style:normal}`（避免中文伪斜体），并放宽正文行高到 1.75–1.8。
- 不译项：报告名/方法名、编码字母、列 id、BibTeX、图内文字（图注在图下另译即可）。首次出现给英文原词并附中文。
- QA：`?lang=en` / `?lang=zh` 各截一张 hero；切换探针检查 h1、nav、矩阵状态、抽屉、灯箱、敏感性文案；切回英文后断言 `innerHTML` 与初始英文完全一致。


## 9. 单文件自包含（图片内联 data URI）

- **教训**：单文件站如果 `<img src="assets/…">` 仍指向外部文件，遇到"只注入 HTML、不提供同目录素材"的预览环境（srcdoc / 沙箱预览 / 单独拷走 index.html）就会全部变成破图，即使 `http://…/assets/…` 单独访问是 200。
- 做法：`scripts/inline_site_assets.py site/index.html` 把每个 `<img src="assets/…">` 与 favicon 换成 base64 data URI；`<a href="assets/…">` 保留相对路径（灯箱/放大改用已加载的 DOM 图片源：`FIG_SRC = [...document.querySelectorAll('.plates .plate-btn img')].map(i => i.src)`）。
- 体积控制：图版先压到 1280 px WebP（每张 80–120 KB），7 图 + Teaser 内联后 HTML ≈ 2 MB，可接受；若重复引用同一图（图 1 同时出现在正文与图廊），HTML 内会出现两次 base64，能接受。
- 数据下载：把 `data/*.json` 链接改写成 `URL.createObjectURL(new Blob([JSON.stringify(DEMO)]))` + `download`，孤立文件下也能下载。
- 验证：`cp site/index.html /tmp/iso/index.html` 后在孤立目录打开，探针检查 `[...document.images].filter(i => i.getAttribute('src') && (!i.complete || i.naturalWidth === 0)).length === 0`；并确认灯箱 `lbImg.naturalWidth > 0`。灯箱占位 `<img id="lbImg">` 不要写 `src=""`（空 src 会被计为破图）。

---

## 10. 单篇论文站增补（v2.5）

> 完整清单见 `single-paper-repo-playbook.md`；这里只列网站手册里新增的"怎么做"。

### 10.1 结构：静态正文 + 两份交互账本
- 单篇站仍是一份自包含 `site/index.html`：正文与"无 JS 也能看"的表由 `build/build_site.py` 在构建时从 `results.json` 渲染进 HTML；JS 只负责替换成可筛选/排序的交互版（`#ledgerBody`、`#condBody`）+ 灯箱 + 主题切换 + 复制/下载。
- 账本列：`主结果账本` = 方法/设置 / 主指标（均值 + SD + 种子点）/ **Δ vs baseline** / 子集指标；`条件浏览器` = 条件 + seen/held-out 标签 + 双点图（baseline 空心、method 实心 ± SD）+ Δ 条。
- 静态表 helper 允许原始 HTML 单元格（`cell.startswith("<")` 不转义），`<b class="win">` 才能进 `<noscript>` 表。
- 数据下载：`a[download]` 点击时 `Blob([#results-data.textContent])` → `URL.createObjectURL` → 20s 后 revoke；孤立单文件也能下载。

### 10.2 公式编译（MathJax SVG 内联，不引 CDN）
见 `single-paper-repo-playbook.md` §6 与 `scripts/tex2svg.js` / `scripts/math_svgs.py`。要点：MathJax 3 `fontCache:'local'` 顺序 convert → id 唯一；重复 key 第 n 次出现把 `MJX-` 换 `MJX{n}-`；嵌套进手写 SVG 时 `xlink:href` → `href`；`currentColor` 自动随明暗主题。构建后断言：`{{TEX:` 0 残留、`MJX-` id 无重复。

### 10.3 移动端与 QA 配方
- headless 直接 `--window-size=390` 会按桌面最小窗宽布局并裁切 → 用 **390px 宽 iframe 壳**再截，验证 `scrollWidth === 390`。
- 全页截图加 `--force-prefers-reduced-motion`（reveal 过渡会截到半透明）。
- 固定顶栏 64px + 移动端二级目录 ≈48px → `@media(max-width:900px){.hero{padding-top:136px}}`，否则首屏 eyebrow 被挡。
- 探针（iframe 里执行）：`imgs broken`（排除未设 src 的 `#lbImg`）、tab 切换后的行数、排序首行、`dialog[open]` 与 `lbImg.naturalWidth`、`themeBtn` 切换。
- CSS 优先级：移动端覆盖要写足权重（`.explorer .crow{...}` 而非 `.crow{...}`）。

### 10.4 部署收尾（v2.5 实测）
- Pages：`gh-pages` 分支 + legacy build（`POST /repos/{o}/{r}/pages -f source[branch]=gh-pages -f source[path]=/`）；workflow 用 `git init -b gh-pages` 强制推送。
- 新建仓库第一次 push 归档可能不触发 Actions → `repo-checks.yml` 加 `workflow_dispatch` 手动触发一次；之后 push 正常。
- 线上一致性用 `curl --compressed --max-time 120`（CDN 慢时无压缩会截断）；`cmp` 与本地 `site/index.html` 比字节。
- `repo_audit` 误报：文件名含 `@`（`teaser@2x.png`）会被当邮箱 → 命名避免 `@`。

## 11. 单文件站的验证与 headless 配方（v2.6）

- **线上一致两法**：① `curl -sSL --compressed --max-time 100 "URL/?v=$(date +%s)" -o /tmp/live.html && cmp /tmp/live.html site/index.html`（必须 `--compressed`；2.6 MB 单文件网络慢时 60 s 会截断并误判）；② 更稳：`git fetch -q origin gh-pages`，把 `git ls-tree -r origin/gh-pages` 与本地 `site/` 的 `git hash-object` 逐文件比（忽略 `.nojekyll`/`.DS_Store`）。等 workflow 两步都完（Deploy 10–20 s + pages build 25–40 s）再比。
- **单文件体积预算**：teaser 带 alpha webp ≈ 76 KB（矢量款）或 180 KB（插画款）；7 图 1800px q84 ≈ 100–165 KB/张 → 全站 ≈ 2.5–2.6 MB。
- **headless 真 390**：macOS 的 `--window-size=390` 实际 `innerWidth=500`（最小窗宽），别拿来判溢出；用 iframe 壳（§10）或注入 `document.title = scrollWidth + ' ' + innerWidth` 做前后对比（数值不变即无新增溢出）。
- **隔离截某节**：注入脚本 `display:none` 掉其它 section（只留 `#main` 与目标），并加 `*{opacity:1!important;transform:none!important;animation:none!important}` 压掉 reveal 动画；否则截到空白。
- **count-up / 动画**：`--virtual-time-budget=12000` 常停在中途（数字 12/34），拉到 20000 或注入 CSS 停动画；截完检查数字是不是终值。
- **透明圆角 PNG**（teaser）：`--default-background-color=00000000`；`dsf=2` 偶发右下角未绘制（alpha=0）→ 断言 interior alpha == 255，失败重渲染。
- **删 i18n**：`.lang` 切换块 + `.lang` CSS + `ZH` 字典 + `applyStaticLang` + 语言检测 + `html[lang=zh-CN]` 块 + 字体栈 CJK fallback 一起删；把 `syncLangUi` 收成 `syncUi`；JS 60→29 KB；CJK 扫描 = 0（`revision-rounds-playbook.md` §6）。

## 12. 站点文案：不写实现、与 README 同一套说法（v2.7）

- hero 的 `figcaption` / `alt` 不写实现（`AI base · typeset` ✗ → `Click to inspect` ✓）；hero copy 用 README TL;DR 的压缩版，保留三数字（`<N1> <unit1> · <N2> <unit2> · <N3> <unit3>`）。
- **kicker 与 README 小节名逐一对齐**：同一概念、同一标题用词；不要在站点另起一套说法。
- 改站点文案改 `site/src/` 源文件，跑 `build_site.py`（含 bind + inline），**不要手改 `site/index.html`**（下次构建会被覆盖）。
- 站点文案体检：`python3 scripts/copy_lint.py site/index.html` → 0 error（HTML 自动去 script/style/tag 后匹配）；同时抽查 `src="assets/` = 0 与内联 `data:image` 数量未变。
- 改写前后必查：`git show HEAD -- site/index.html | grep -E "^[-+].*(img src="data:)"` 只看文本变化，确认没有误改内联图片。

## 13. 精修清单（v2.8）

1. 锚点：`section{scroll-margin-top: 顶栏高 + 28~32px}`（64px 头 → 96px）；验收：sectionTop − headerBottom > 0。
2. 两栏等高：把 record 抽成 `grid-column:1/-1` 整宽条、divergence + 按钮做成 `stage-foot` 页脚行；引用区 `grid-template-columns:1fr 1fr; align-items:stretch` + 注脚 `margin-top:auto`；目标高度差 < 24px。
3. 负 margin 去掉（目录 `margin:0 -8px` 会漂出容器 8px）；标签列别太窄（design 行 221→296px）；caption 行宽 36ch、正文 ≤70ch。
4. 筛选/定位/搜索必须可逆：`Reset filters`（hidden = !(code||query)，一次清两者）+ 搜索框自绘 ×（隐藏 `::-webkit-search-cancel-button`）+ 状态栏回显 `rawQuery` 原样大小写；空态 Clear 不算出口。
5. `@media print`：隐藏 chrome、`.reveal{opacity:1!important}`、`.mx-table-shell{max-height:none}`、卡片 `break-inside:avoid`、11pt。
6. 构建：源进 `site/src/`（head/css/body/js + `build_site.py --check`），`pages.yml` `rm -rf /tmp/ghp/src`；改源必 build。
7. 细节：分数分母用 `.5em + nowrap` 保持一行；图例 `repeat(4,minmax(0,1fr))`；pill 里的 `<sub>` 用 `.86em / line-height:0 / -.18em`。
8. 细表与 QA 命令见 `frontend-polish-playbook.md`。


## 14. 编辑式 SVG、证据图与站点动效（v2.9）

- **同一套编辑系统（做编辑层时）**：README 与站点共享 `templates/editorial/editorial-tokens.template.json` 的 token、母题与章节名；站点 `colophon` 写字体与素材许可。**选型按需（仅 V2）**：V0/V1 沿用既有或指定视觉，不查风格库；只有要新方向时才从 `style-library.md` 的家族表 + 选型矩阵收窄到 3 个候选、定 1 主 + 1 对比（纸鹤工坊只是案例之一），流程见 `illustration-playbook.md`。
- **证据层与编辑层分 DOM**：论文原图/表/视频用 `<figure class="evidence-figure">`：原样导出；深色下由 `editorial.css` 自动放到 `#FFFDF8` 浅纸卡上，**绝不反色**；只在 `assets/figures/`。自绘 SVG 用 `.editorial-figure` / `assets/editorial/`，**所有生成素材透明底（含 hero；画布四角/边缘 alpha=0，不铺全画布不透明背景矩形，卡片/底板内缩留透明边）**、双主题、可加动效。
- **站点用内联 SVG 做动效**：外链 `<img>` 的 SVG 拿不到页面 CSS 变量、也不方便暂停；内联后可吃 `currentColor`、主题变量、`.motion-paused` 与 `prefers-reduced-motion`。脚手架：`templates/editorial/svg-motion.template.svg`（sticky 线程绘制、纸飞机浮动、光标闪烁、星点呼吸）。
- **动效边界**：只动编辑层与 UI 反馈；一个视口 ≤1 个运动焦点；时长 300ms–8s；>5s 循环提供暂停；`prefers-reduced-motion: reduce` 全静态；证据图/结果表/数字/正文列永不动；只改 transform/opacity/stroke-dashoffset，避免 CLS。
- **验收**：站点 390/1280 截图、浅/深 inspection、键盘与暂停按钮手测；与 README 数字/锚点/标题一致；动效不承担唯一信息。
