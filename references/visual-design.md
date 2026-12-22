# 视觉设计手册（合并版）

> 三部分：Part 1 品牌与 teaser 工艺（生图 + 排字 + social preview）；Part 2 真实站点的色彩/字体/版式 token 与组件配方；Part 3 特效预算与五种 Hero 范式。核心规则：**1 个 signature moment + 3 个辅助细节 + 其余克制；文字永远后贴。**
>
> **v2.9 入口（v2.9.1 修订：风格可选）**：视觉按需分三档——V0 只接论文原图、V1 沿用既有/用户指定方向、V2 才需要新选方向。**只有 V2** 才查 `references/style-library.md`：先看 §2 家族表 + 选型矩阵，收窄到 1–3 个族、3 个候选，选 1 主 + 1 对比并写 `docs/style-brief.md`（纸鹤工坊 = C12，只是案例之一）；**V0/V1 跳过选型，不写 style-brief**。无论哪档，论文原图不动 + 编辑层自绘 SVG 的双轨落地不变；流程/双主题/动效/验收见 `references/illustration-playbook.md`，本文件 Part 1–4 在需要做视觉时按需取用。

---

## Part 1 · 品牌与 Teaser 工艺

## 1. 品牌 token（先定死，后面全部复用）

| Token | 建议 | 说明 |
| --- | --- | --- |
| 主色 | 1 个（如深靛蓝 `#1F3A8A`） | Logo、链接、强调 |
| 辅色 | 2–3 个（三支柱各一色） | 如青绿 / 琥珀 / 赭红，全站一致；从论文插图取样 |
| 中性色 | 墨黑 / 灰 / 纸白 | 文字与背景 |
| 字体 | 无衬线（Google Sans / Noto Sans / Inter，或系统字体） | 记录许可 |
| 线条 | 2px 圆角/等宽描边 | 插画与图标统一 |

## 2. Logo / 字标（v2 · 实战修订：连续三轮被否后总结）

**结论先行：论文仓库的 logo，九成靠字标，一成像标。** 字标排得好，整体就像"一个真品牌"；像标画得用力过猛，反而像剪贴画。三条硬教训：

1. **不要把"分支/三色细线"画进图块里。** 米色圆角方块 + 墨线描边 + 三根彩色细弧 = App 图标感 + 毛毛虫感，缩到 30px 直接糊成一团。彩色 ≥3 色的 mark 也一定显廉价：**单墨一色 + 最多一个点缀色**。
2. **文字必须用"真身份字体"的轮廓，不要用系统衬线（Georgia）凑。** 站点的 display 字体是什么，字标就用什么。用 `fontTools` 把 text 转成 `<path>`（`SVGPathPen` + `TransformPen`），这样 `<img>`/GitHub 里不依赖任何网络字体，也不会被替换成 Times。
3. **"一体感"来自混排，不是装饰。** 实测最耐看的一招：标题里**一个词换成同族斜体**（标题里的一个字词用正体、另一个用同族斜体，显示衬线），上面一行等宽小字 eyebrow（全大写 + tracking .17em + 辅色），下面一行无衬线全大写小字（Inter 600，13px，tracking .12em，灰）。层次立刻出来。

**可直接复用的锁格（100 单位制）**

| 部件 | 规格（ts=46 标题字号时） | 备注 |
| --- | --- | --- |
| 像标盒 | 66 × 66，左对齐 x=0 | 垂直对齐到标题 cap-height 中线（`capH≈0.72em`） |
| 间距 | 像标 → 文字 = 0.27 × 像标盒 | 光学间距，不是字框间距 |
| eyebrow | JetBrains Mono 600, 0.205·ts, tracking 0.175em | 基线 = cap 顶 − 0.36·ts，x 比标题 +1.5 做光学对齐。按 v2.5/v2.6 可读性铁律：默认改 Inter 600 句式大小写；保留等宽大写 kicker 时画布 ≥14.5px、tracking ≤.06em（`revision-rounds-playbook.md` §4） |
| 标题 | display serif, ts, tracking −0.5 | 斜体词 tracking 再 −0.2，基线不变；capH≈0.70 时 ts 43 / 像标盒 64 |
| 副标 | Inter 600, 约 0.29·ts, tracking 0.12em, 全大写 | 基线 = 标题基线 + 2.15 × 副标字号 |
| 色 | 墨 `#172444` / 辅 `#2F7A63` / 灰 `#5A6378`；暗色 墨→`#F6EFDF`、辅→`#7CC7A8`、灰→`#B9B2A2` | 同一几何，两套色 |

**像标怎么选（按"能不能活到 16px"筛）**

- ❌ 三根细弧从一点发散（trident / fork）→ 像胡须/鱼骨，任何尺寸都难看。
- ❌ 三色圆点三角（∴ 上色）→ 像信号灯/玩具；三墨点则太轻，只配当花饰。
- ❌ 实心圆饼开槽 → 像齿轮/扑克筹码。
- ✅ **单环开三缺 + 中心珠**：一个环被切成三段（对应论文的三支柱），中心一颗辅色珠。3 重对称 → 几何稳；缺口朝向文字。**缺口别放正上方**——90° 朝向在 30px 会读成笑脸。⚠️
- 圆头端帽用**显式 `<circle>`** 画（别指望 `stroke-linecap` 在所有渲染器里生效），弧仍走 `A` 命令；favicon 单独"重切"：加粗描边、放大缺口、奶白圆角底（透明底在深色标签栏会消失）。

**验收清单**：16 / 20 / 28 / 30（页头）/ 96px 各看一次，浅底与深底各一次；与标题并排看是否"一个整体"；灰度打印是否仍能认出；SVG 用 `<img>` 打开一次（确认无活字）；文件只留 `logo.svg` `logo-dark.svg` `mark.svg` `favicon.svg`，并在 `docs/asset-provenance.md` 记明版本与字体许可（OFL，仅轮廓）。
- 生成器留在归档（如 `assets/derived/logo-v4/make_logo.py` + `outline.py`），改字号/间距能一键重出，不要手改 path。

**显示衬线怎么挑（2026-12-17 修订）**：别只用"漂亮"判断，先看**宽度与 x-height**。Instrument Serif 骨架窄、x-height 小，大标题在 560px 栏里 77px 才塞满，看着"瘦、窄、轻"，用户会直说"太窄"。实测更饱满的替换：**Fraunces**（可变字，`opsz 96` 做 display、`opsz 14` 做正文小字，wght 400，SOFT 0，WONK 0，OFL；同字号下宽 ~15%、字面明显更大，斜体漂亮）；备选 Newsreader（更中性）、Playfair Display、DM Serif Display。换字后要重算的：所有 clamp() 的 vw 系数、看板里依赖宽度的字号（如 78→72）、以及 SVG 轮廓（重新 instantiate + outline）。判断法：把标题按目标栏宽自动 fit 一遍，看 fit 出来的 px —— 越大说明字越窄（Instrument 77 vs Fraunces 77 但后者肉眼看大一号）。

## 3. Teaser（主视觉）

> **保留铁律（v2.6）**：已经交付并被接受的插画 / 吉祥物是资产。用户说“色块和看板底色不一致 / 不够清晰”时，**加圆角墨线框（r 30、边 2.8px）+ 轻奶油校正（brightness 1.03 / saturate .96 / cream 12%）**就够了；把它重画成扁平矢量卡片会被当场否掉（用户原话：“我的插画/吉祥物呢？”）。完整配方 + 导出命令见 `revision-rounds-playbook.md` §2。
>
> **不是把插画丢掉**。只有当用户明确说“换媒介 / 不要插画”时才考虑矢量海报；换完仍是插画优先。

**构图公式**：

```
[一个隐喻场景：与论文核心概念同构] 
+ [3 个分岔 / 层级 / 回路，与三支柱一一对应]
+ [统一色板 3–4 色，扁平或 3D 黏土或编辑插画风]
+ [左 1/3 或上 1/4 留白给标题]
+ [每个元素旁留白给标签卡]
+ [画面中不出现长文字]
```

**制作两步走（文字绝不交给生图模型）**：

1. 生图：只用画面；同风格多出 2–3 张挑 1 张；保留 prompt 与种子到 `docs/asset-provenance.md`。
2. 排字：Figma / PPT / HTML 叠加真实文字（标题 1 句、标签 ≤6 个、每张标签 ≤4 个词）；导出 `teaser.svg`（文字转曲）+ `teaser@2x.png`（≥2560×1440）。

**内容自检**：遮住文字只看画面，能否感到"三个选择/一个分岔"？遮住画面只看文字，能否说出论文问题？两者都过才算合格。

**导出物清单**：

| 文件 | 规格 | 用途 |
| --- | --- | --- |
| `assets/teaser/teaser.svg` | 16:9，矢量，文字转曲 | README、项目页 hero |
| `assets/teaser/teaser@2x.png` | ≥2560×1440 | 网站/PPT 备份 |
| `assets/teaser/social-preview-1280x640.png` | **1280×640** | GitHub Social preview、og:image、X 分享卡 |
| `assets/teaser/teaser-dark.svg`（可选） | 暗色底版本 | 暗色 README |

## 4. 图件（论文 Figure → 网站/README）

- 论文 PDF 图（`figure-*.pdf`）是权威版；插画版 PNG 仅作视觉增强，**不得早于正文修正**（逐条核对配图说明里的待修订项）。
- 每张图必须：编号 + 一句结论式图注（`**Figure 3.** …`）+ `alt` 文本 + 出处（论文 fig 编号）。
- 网页用 PNG/WebP（宽 ≤1600px，压到 ≤300KB）；README 用相对路径；暗色页面给图加浅色卡片底。
- 可交互升级：时间线/分岔图可做 hover 高亮（如某个关键机制先于下游步骤），但必须有静态降级。

## 5. 生图提示词骨架（可直接改用）

```
Editorial 3D clay illustration, [metaphor scene], three clearly separated lanes branching from one glowing checkpoint capsule,
lane A: a conveyor printing candidate cards; lane B: a microscope/probe illuminating a black box; lane C: memory capsules loaded onto another rail,
clean white or deep navy background with generous negative space on the left for a title, small blank label plates next to each lane,
palette: indigo #1F3A8A, teal #2A9D8F, amber #E9A23B, warm white #F7F5F0, soft studio lighting, high detail, 16:9, no text, no watermark
```

> 生成后检查：有没有乱码文字/水印/多余手指/不一致的图标；有就重生成。最终图注与标签全部手工叠加。

## 6. 资产溯源表（`docs/asset-provenance.md` 模板）

| 文件 | 类型 | 来源 / 工具 | Prompt 或原始链接 | 许可 | 使用位置 | 核对状态 |
| --- | --- | --- | --- | --- | --- | --- |
| `teaser.svg` | 合成（AI + 排字） | 工具 X + Figma | `prompts/teaser.txt` | 自有 | README/网站 | 待核 |
| `fig03.png` | 论文插画 | 论文 Fig. 3 | `main.tex` | 同论文 | Worked example 1 | 与正文一致 |

---

## Part 2 · 设计 token 与组件配方

> 来源：awesome-rsi 构建 CSS、Reliable SE 单页站内联 CSS、Zeyu 项目页 `index.css`、以及 2026-12-16 的无头 Chrome 截图（学习档案 `assets/screenshots/`、`assets/site-sources/`）。

## 1. 三套真实配色（可直接借用结构，换成自己的主色）

**awesome-rsi（"Google 清爽蓝" · 学术工具感）**

```css
--sans: "Inter","Noto Sans SC",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
--serif: "Newsreader","Noto Serif SC",Georgia,serif;
--mono: "JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
--bg:#ffffff; --band:#f8fbff; --surface:#ffffff; --surface-2:#f8fbff;
--ink:#101828; --body:#364153; --muted:#6a7282; --faint:#99a1af;
--line:#e5e7eb; --line-2:#d1d5dc;
--accent:#0b57d0; --accent-2:#1a73e8; --accent-ink:#0842a0; --accent-soft:#e8f0fe; --accent-wash:#f3f7fe;
--amber:#b45309; --amber-soft:#fff4e5; --blue:#315f8f; --blue-soft:#e8eef6;
--purple:#5b5f97; --purple-soft:#eceefd; --teal:#0f766e; --teal-soft:#e3f5f2; --gold:#8a5a12;
```

**Reliable SE-Agents（"天空蓝渐变" · 品牌发布感；单文件内联 CSS+JS，零外部依赖）**

```css
--bg:#f6f8fc; --bg-2:#eef3fb; --surface:#ffffff;
--ink:#111a2e; --ink-2:#2b3551; --muted:#5f6b7e; --line:#e1e8f3;
--brand:#0061b3; --brand-2:#0063ca; --brand-3:#005098; --brand-soft:#e4f5ff;
--gradient: linear-gradient(120deg,#2496e8 0%,#0061b3 56%,#005098 100%);
--green:#57a969; --cyan:#08a4b7; --blue:#268fe0; --violet:#777fd6; --pink:#c45b95; /* L0–L4 五级色 */
--radius:20px; --max-width:1160px;
--shadow-sm:0 1px 2px rgba(17,26,46,.05),0 5px 16px rgba(17,26,46,.05);
--shadow-md:0 10px 32px rgba(17,26,46,.09);
font: "Inter" (body) · "Sora" (display) · "PingFang SC" (中文) · "JetBrains Mono" (code)
```

**Zeyu 项目页（Nerfies 模板 · 学术极简）**

```css
/* Bulma + index.css */
body{font-family:'Noto Sans',sans-serif}
.heading{font-family:'Google Sans',sans-serif}     /* 标题 */
a{color:#4286f4}                                    /* 链接/强调蓝 */
/* 圆角 10px；三栏 Bulma columns；按钮用 Bulma .button 定制色 */
/* og:image 3840×1920 三联 3D 主视觉（见 §4） */
```

**项目 token 示例（从论文插图取样）**

```css
:root{
  --bg:#f7f5f0; --panel:#ffffff; --ink:#14181f; --muted:#5b6472; --line:#e3ded4;
  --indigo:#1f3a8a; --teal:#2f7a63; --amber:#b07a2a; --violet:#9a4f45;  /* 三支柱 + 主色：从论文插图取样 */
  --radius:14px; --wrap:1040px;
}
@media (prefers-color-scheme: dark){ :root{ --bg:#0e1219; --panel:#161c26; --ink:#e8edf5; --muted:#9aa6b8; --line:#26303f; } }
```
（已写入 `templates/index.template.html`，可直接沿用；三支柱色分别给三个语义维度。）

## 2. 字体与字号刻度

| 角色 | 栈 | 说明 |
| --- | --- | --- |
| Display / H1 | `"Newsreader", Georgia, serif`（编辑感）或 `"Sora"/"Google Sans", sans-serif`（产品感） | 二选一，全站统一；中文回退 `"Noto Serif SC"` / `"PingFang SC"` |
| Body | `"Inter","Noto Sans SC",system-ui` | 16–17px / 1.6–1.65 |
| Mono | `"JetBrains Mono", ui-monospace, Menlo` | 代码、locator、矩阵 code chip |
| 刻度 | H1 `clamp(30px,5vw,52px)`；H2 `clamp(22px,3vw,30px)`；H3 18px；small 13–14px；eyebrow 12–13px 大写 + 字距 .04em | 行宽 ≤ 72ch；段落 ≤ 4 行 |

## 3. 布局与节奏（截图共有的规律）

- **容器**：1040–1160px；两/三栏 grid，gap 16–24px；移动端 ≤ 820px 单列。
- **首屏公式**：`顶部粘性药丸导航` → `小徽标 eyebrow（状态/venue）` → `H1 一句话主张` → `副标题 1–2 行` → `按钮排（主按钮 1 个 + 次按钮 2–4 个）` → `数字条（3–4 个 metric）` → `主视觉/图`。
- **章节公式**：`编号徽标（01 · OVERVIEW）` → `H2` → `一行 lede` → 内容（卡片/表/图）。
- **卡片**：`background: var(--panel); border:1px solid var(--line); border-radius:16–20px; padding:20–24px; box-shadow: 0 1px 2px rgba(…,.05)`；标题 18px；正文 muted。
- **数字条**：3–4 格等宽，数字 28–34px 粗体，标签 13px muted（用论文摘要里最硬的三个数字）。
- **导航**：两个流派——顶部药丸条（awesome-rsi / Reliable SE）与固定侧栏（Lumina、LMSYS 式 docs）；论文站选药丸条。
- **表格**：`border-collapse`，表头 sticky，12px 大写字距，行 hover 高亮，code chip 可点（见模板）。
- **分面筛选页**（awesome-rsi/methods）：左侧 facets（分组 + 计数）→ 中间结果条（共 173 条 + 排序）→ 卡片流（标题、作者+机构、摘要、tags、外链）。

## 4. Teaser 的三种"fashion"原型（实测截图）

| 原型 | 真实样本 | 做法 | 适合 |
| --- | --- | --- | --- |
| **A 三联 3D diorama** | Zeyu MotionAnything `og:image`（3840×1920） | 三个圆角面板并排（每块一个任务/分支）+ 底部一排输入物（木块=文本查询、波形=音乐）+ 中央描边字标卡；纯色背景；每个元素旁**圆角描边小标签**（T&M-to-Dance / Text-to-Motion / Music-to-Dance）；全图只有 5–6 个短标签 | 有 2–3 个并列概念、想要"贵气、产品发布感" |
| **B AI 隐喻插画 + 标签卡** | Reliable SE `teaser_web.png` | 一个隐喻场景（潜水员下潜=演化深度 L0→L4）；左侧留白放 2 行大标题 + 3 句说明；每个隐喻对象右侧拉一张**彩色描边白底标签卡**；底部一条半透明说明条 | 概念抽象（分级/流程/决策），想要"传播力、被截图转发" |
| **C 矢量信息图** | FlashMo `teaser.svg`、awesome-rsi paper-map | 纯矢量、无背景图；几何线条 + 少量色块 + 精准文字；文件小、Retina 锐利、暗色可换色 | 工程量大但最"学术可信"；适合做 README 里的结构图 |

**通用规则（三原型都成立）**
1. 画面里**不写长句**：标题 1 句（≤8 词）+ 标签 ≤6 个（每个 ≤4 词）。
2. 标签是**后贴的**：圆角矩形、1.5px 描边、白底/半透明底、无衬线 600 字重；不用生图模型写文字。
3. 色板 3–4 色（1 主色 + 2–3 语义色 + 中性底）；与论文插图同源。
4. 画幅：README/网站 hero 用 16:9 或 2:1；社交卡 1280×640 另出一张（同构图，裁掉次要元素、放大标题）。
5. 导出：主图 SVG（文字转曲）+ PNG 2x（≥2560×1440）；检查 390px 宽手机上的标签可读性。
6. 生图 prompt 骨架：`[场景] + [3 个一一对应的对象] + [留白区] + [空白标签牌] + [色板] + [风格: editorial 3D clay / isometric / flat editorial illustration] + [16:9] + no text, no watermark`。

**Teaser 隐喻**：从论文的核心机制里找一个可视觉化的场景（一个起点分三路 / 一个流程三阶段 / 一个层级系统）；选 A（三联 3D diorama）或 B（插画 + 标签卡）；模板里的内联 SVG 是 C 型占位。

## 5. 组件配方（可直接粘贴）

**药丸导航**

```html
<nav class="top"><div class="wrap">
  <a class="brand" href="#top">Project</a>
  <a href="#decisions">Decisions</a><a href="#matrix">Matrix</a><a href="#cite">Cite</a>
</div></nav>
```
```css
nav.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 86%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav.top .wrap{display:flex;gap:18px;height:56px;align-items:center;overflow-x:auto;white-space:nowrap}
```

**章节 eyebrow + 标题**

```html
<span class="eyebrow">01 · Three decisions</span><h2>…</h2>
```
```css
.eyebrow{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--amber)}
```

**Metric 条**

```html
<div class="metrics"><div><b>__N1__</b><span>__UNIT1__</span></div>…</div>
```
```css
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.metrics>div{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px;text-align:center}
.metrics b{display:block;font-size:30px;letter-spacing:-.02em}
```

**三支柱卡片 / 编号 pill**

```css
.pill.cont{color:var(--teal);background:color-mix(in srgb,var(--teal) 14%,transparent)}
.pill.inv{color:var(--amber);background:color-mix(in srgb,var(--amber) 16%,transparent)}
.pill.red{color:var(--violet);background:color-mix(in srgb,var(--violet) 16%,transparent)}
```

**矩阵 code chip + 详情抽屉**：见 `templates/index.template.html`（`<dialog>` + `history.replaceState` 深链 `#cell-key-col-CODE`）。

**运行/引用按钮**

```html
<a class="btn primary" href="docs/manuscript.pdf">Paper (PDF)</a>
<a class="btn" href="#matrix">Evidence matrix</a>
```
```css
.btn{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink);font-weight:600;font-size:14px;text-decoration:none}
.btn.primary{background:var(--indigo);border-color:var(--indigo);color:#fff}
```

## 6. 无障碍与性能底线

- 对比度：正文 ≥ 4.5:1；muted 文字不要低于 `#6a7282`（白底）。
- 焦点：`:focus-visible{outline:2px solid var(--indigo);outline-offset:2px}`；抽屉关闭按钮 `aria-label`。
- 动效：`@media (prefers-reduced-motion: reduce){ *{transition:none!important;animation:none!important} }`。
- 图片：`alt` 写完整句子；hero 图 `role="img" aria-label`；宽 ≤1600px 的 WebP/PNG ≤300KB；SVG 体积 <1MB。
- 字体：`display=swap`；只加载 2–3 个字重；不引未授权字体。
- 脚本：`defer`；无 JS 时静态表格仍在（`<noscript>` 或服务端渲染 HTML）。
- 暗色：CSS 变量覆盖即可；暗色下重截一次首屏检查对比度。

## 7. 视觉反模式

- 首屏同时出现 3 张图 / 2 个视频 / 10+ 徽章 → 视线失焦。
- 全套渐变紫 + emoji 标题 → 像营销页，削弱学术可信度（Zeyu/awesome-rsi 都极克制）。
- 生图模型直接写中文/长英文标签 → 乱码；坚持后贴。
- 页面字体超过 3 种、颜色超过 6 种、圆角半径混用（10/14/20 同时出现）。
- 只做亮色，不做暗色；或暗色下把论文白底 PNG 直接贴上去不加深色卡片底。

---

## Part 3 · 特效预算与 Hero 五范式（快查）

| Hero 范式 | 样本 | 关键实现 | 适合 |
| --- | --- | --- | --- |
| ① 编辑部大字 + 数据图 | awesome-rsi | 衬线双色标题 + 4 大数字 + 力导向引用网络（节点脉冲 `node-pulse`）；`radial-gradient` 角光 + 点阵底 | 有结构数据可当视觉 |
| ② 渐变天空 + 3D 标题 | Reliable SE | 天空渐变 + 方格纸底（`rgba(0,97,179,.052)` 1px 线）+ 标题 Möbius 环 3D 倾斜（`--title-rotate-x/y`）+ 首屏 `nth-child` 错峰入场 + 按钮 `shine` 扫光 | 品牌发布感 |
| ③ 全幅插画地图 | hello-algo | 全屏插画，每颗星球旁直接标章节名（元素即入口）+ 2 枚玻璃胶囊按钮 | 知识版图清晰可画 |
| ④ 经典学术居中 + Teaser | Nerfies / Zeyu 项目页 | Google Sans 标题 + 作者/单位 + 按钮排 + 全宽 teaser 视频 + 并排对比 | 单篇论文项目页 |
| ⑤ 编辑杂志侧栏 | Lumina | 左 116px 固定竖栏 + 全幅照片黑色渐变遮罩 + 左下大号字标 + 标语 | 社区/About |

**可用背景配方**：微点阵 `radial-gradient(var(--dots) 1px, transparent 1px)`（22px 网格）；方格纸（横竖 1px 线、透明度 ≤6%）；角落柔光 `radial-gradient(ellipse 60% 80% at 75% 50%, var(--accent-wash), transparent 70%)`；文字渐变只给标题 1 个词；玻璃导航 `backdrop-filter: blur(10px)`（每页 ≤2 处）。

**微交互清单（按 ROI）**：矩阵 chip → `<dialog>` 抽屉 + `#cell-` 深链（最高）；图片灯箱（`<dialog>` + Esc）；BibTeX/链接复制按钮；粘性毛玻璃导航 + 当前节高亮；首屏错峰入场；卡片指针聚光（`--card-pointer-x/y` + `radial-gradient(250px circle at …)`）；数据图节点脉冲；数字 count-up。**不做**：同屏粒子 + 3D 倾斜 + 扫光 + 视差叠加。

**动效总闸（必做）**：`@media (prefers-reduced-motion: reduce){ *{animation:none!important;transition:none!important} html{scroll-behavior:auto} }`；交互是增强：正文/表格/图注必须在静态 HTML 里；无外部 JS 库（单页站原生 JS ≤30KB）。

**预算**：hero 图 ≤300KB（WebP/SVG）；单页 CSS ≤60KB；`backdrop-filter` ≤2 处；390px 无横向滚动；对比度 ≥4.5:1；焦点可见。

**10 秒自检**：眯眼看首屏第一眼是否落在标题？强效果是否只有一个？配色 ≤6、字体 ≤3、圆角/阴影一套刻度？390px 与暗色模式正常？reduced-motion 下无动画？**

**反模式**：营销紫渐变/满屏 emoji；两个 3D 元素抢戏；渐变字用于整段；hover 放大引发布局跳动；生图模型写中文长句；7MB PNG 当 og:image。

## 补充 · 与论文插图同底色的网站（figure-native）

- 当论文图版是"白纸底 + 米色卡片 + 墨蓝 2px 描边 + 三色软底"的插画风时，网站**不要**用大面积深色 hero/band 与白底图版硬拼；直接把页面底色对齐图版纸底（近白 `#FEFDFB`，或按采样值），让图版"浮"在同一张纸上。
- 组件语言沿用图版：卡片用米色 `#FFF8E9` + 2px 墨蓝描边 + 圆角 20–24 + 错位阴影 `4px 5px 0 rgba(ink,.12)`；pill 用彩色软底 + 深色字 + 同色描边；章节 kicker 做成白底墨蓝描边药丸；大块深色只作为页面里的**单个 navy 面板**（如 Cite 卡）出现，而不是整段背景。
- 图版容器：白底 + 2px 墨蓝描边 + 圆角；若图底与页面底色略有色差（米色插画 vs 白纸），用描边卡片框成"plate"即可消除割裂。
- README 同理：用 `<picture>` 的亮/暗双主题 SVG 卡片复刻同一套色彩与描边（见 readme-cookbook §7）。

---

# Part 4 · v2.5 增补：内容驱动的像标工程 + 可读性 / 强调铁律

> 来源：多次 Logo 被否后的复盘——用「候选表 + 三专家两轮评审」重做，以及排版返工（全大写、加粗、对齐、主图上下排）沉淀的硬规则。

## 4.1 当字标够了、像标被否：从论文内容里长出来的迭代法

**先问：论文里最独特的“视觉母题”是什么？** 不是学科通用符号（手、脑、盾、芯片），而是论文插图里反复出现的几何/对象——把它抽象成一个可缩到 16px 的标记。

**四步流水线（半天内可跑完，全部代码化）**

1. **抽母题** → 写成一句话设计命题：`<一个对象/动作/关系 → 一个几何标记>`。
2. **候选表**：一批 6–10 个，覆盖 3 类容器（裸像标 / 墨色 squircle tile 镂空 / 带框架或计数点）；**不要先精修**，靠 24px 与 16px 的存活率淘汰。
3. **三专家并行评审 × 2 轮**（各给图路径 + 命题 + 现稿，限 400 词）：
   - 品牌识别设计师：排名、16px/单概念检验、几何微调、锁格栅格、对标一个真实身份；
   - 领域研究者：第一眼读成什么？概念是否准确？有没有把论文里的结构画错？
   - 字体/编辑设计批评：字标斜体与否、颜色纪律、eyebrow 不得宽于字标、tile 与 cap-height 比例。
4. **收敛到 1 墨 + 1 点缀色**：几何全部写进生成脚本；暗色版自动反色，点缀色不变。

**被否方案的类型学（别再走一遍）**

| 方案 | 为什么死 |
| --- | --- |
| 抽象分叉 + 圆点 | 不像论文对象；三色混杂；锁格头重脚轻 |
| 写实骨架/器官/器件（裸标） | 24px 以下糊成树枝；概念也不一定对 |
| 门线 / 门框 / 计数点行列 | 读成盆栽、货架、上传图标；两个想法互相削弱 |
| 大圆环里放对象 | 容易读成“禁止”或无障碍标识 |

**锁格配方（通用）**

- tile 高 = 1.18 × cap height；间距 = 0.30 × tile；tile 底边压在字标基线上；eyebrow 与 tile 左缘齐，副标与字标左缘齐。
- 字标一行 display serif、墨色；eyebrow 用 mono 小字但受可读性铁律约束；副标句式大小写。
- 交付物：`assets/logo/{logo,logo-dark,mark,favicon}.svg`、masthead、divider 小图标（同 tile 缩小）、评审图 `out/logo_review.png`；几何写进 `make_logo.py`。

## 4.2 可读性铁律（用户原话："纯大写很丑，可读性很差"）

1. **全站零 `text-transform:uppercase`**（含 HTML/JS 里写死的大写串 `'SEEN'`）。交付前 `grep -c "text-transform:uppercase" site/index.html` 必须为 0。
2. 字样分工：句式大小写 **Inter 500/600** 承担标签/说明/导航/表头（12–14.5px）；**等宽只给** 数字/代码/公式/序号；衬线只给大标题、大数字、引语。
3. 字号下限：顶栏导航 **14px**、移动端目录 13.5px；hero 指标说明 13.2px；章节 kicker = 药丸（mono 蓝序号 + Inter 600 14px 句子标签）；表头 12px；图例 12–12.6px；正文 16.5–16.8/1.7；lede 18–19px。
4. 指标说明写完整短语（指标名 + 基线 → 方法值），不写缩写堆；TL;DR 数字改三格指标条，不用 mono caps 长句。

## 4.3 积极数据强调铁律（用户原话："积极的数据一定要加粗重点标记"）

- 语义 token：`.win`（青绿加粗，正向）/ `.win-b`（蓝，中性亮点）/ `.bad`（珊瑚，仅回归对比）；负向结果不加粗。
- 覆盖：README 正文 + 全部生成表（Δ 列负值加粗、主方法整行、各列最优）；站点正文/列表/洞见卡/转移卡/消融卡（good=青绿、warn=珊瑚）/ 账本数值（`<b>` 着色 + 行底色 + `Proposed` 徽标）/ `<noscript>` 静态表。
- 优先级：`.prose b` 会盖掉 `.win`，必须写 `.prose b.win{color:var(--defer)}`。

## 4.4 对齐与图文比例铁律（每块都要过）

- 并排的"主图"永远不要塞进半栏：**主图通栏上下排**（Figure 1 用 `figure-wide`，宽 ≈ 1140px，是半栏的 2.1×），图注贴图左缘；其下再 `setup-block` 双栏（文字左 / 要点右，`align-items:center`）。
- 卡片组尽量 **等高栅格**：`align-items:stretch` + 卡片 `height:100%` + flex column + `.grow{flex:1;min-height:12px}` 把底栏推底；短卡补有信息量的内容（阈值 chip / 选择顺序 / Stage-1→2 结果条），不要留白。
- 两栏文本+列表（Citation / 资源）用 `flex:1`（左面板）与 `grid-auto-rows:1fr`（右列表）做到**顶底同线**。
- 同排多张公式卡：公式盒固定高（64px）居中，文字基线才齐。
- 行内公式不要套裸括号；`({{TEX:x}})` 会撑出大空隙，写成 `with {{TEX:x}}`。
- 图片廊用 `stretch` 行等高，别用 `start` 的瀑布流。
