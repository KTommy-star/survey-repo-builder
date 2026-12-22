# 插画与编辑系统手册 · 从风格库到 README / 网站（v2.9）

> 解决的问题：论文已经有图，README/网站还要好看；既不能动论文的图，又要把自绘 SVG 和文字、证据图、站点动效组织成同一个设计系统。
>
> 三句话：**风格是可选项——沿用既有/指定方向（V1）或只接论文原图（V0）就跳过选型；只有要新方向（V2）才从 `style-library.md` 收窄到 3 个候选，纸鹤工坊只是案例之一。** **论文原图是证据层，默认零改造；自绘 SVG 是编辑层，补叙事不抢证据。**

---

## 0. 三层模型（先记住这张表）

| 层 | 内容 | 归属目录 | 允许的操作 | 禁止的操作 |
| --- | --- | --- | --- | --- |
| **L0 证据层** | 论文原始图、表、视频、3D、定性样例、补充材料图 | `assets/figures/`、`site/assets/figures/` | 忠实导出（矢量 PDF → 300dpi PNG + WebP）、等比缩放、裁空边（经确认）、懒加载、原样 caption、深色模式放浅色纸卡、链接到原图/PDF | 改色/滤镜、AI 重绘/超分/生成替代、裁剪坐标轴/图例/误差线/样本、反转深色、覆盖装饰贴纸、把结果图换成插画、隐藏不利结果 |
| **L1 解释层** | 方法 pipeline、系统结构、概念示意、流程分镜、交互式概念图 | `assets/editorial/`（与 L0 分开） | 自绘 SVG/HTML 流程图；重绘**必须**标 `Schematic · adapted from Fig. X / §Y`；逐项核对标签、箭头、因果；不新增数字或结论 | 冒充论文原图、放进 Results 里替代数据图、画错模块关系、用「更好看」的示意图替换原始方法图 |
| **L2 编辑层** | 主视觉 hero、章节开场插画、角色/道具、分隔线、引语卡、结尾图、社媒卡 | `assets/editorial/` + `assets/src/` | 手写几何 SVG；**透明画布（含 hero）**；浅/深双主题；同一角色/母题贯穿；轻动效（站点内联） | 任何生成素材铺满画布的不透明背景板（hero 也不例外）、挡住首屏证据、每节都塞图、用 emoji/库存图凑数、把插画当结果证据 |
| **L3 交互层** | 站点里的 hover/滚动/微动效、demo 控件、toggle、可暂停动画 | `site/` 代码 | 只动编辑层与 UI 反馈；`prefers-reduced-motion` 降级；键盘可达；动效不承担唯一信息 | 动证据图/数据图、自动无限循环且不可暂停、用动画延迟正文显示、靠动效才能看懂 |

**硬顺序**：先放 L0 并保证完整可读 → 再放 L1/L2 做导览与叙事 → 最后才加 L3 动效。任何一步与「内容完整、证据准确」冲突，删掉装饰。

---

## 1. 风格不是皮肤：选型与 brief（仅 V2 档；V0/V1 跳过）

**先看档位**：V0（只接 L0 原图）与 V1（沿用既有或用户指定方向）**直接跳到 §2，不打开风格库、不写 style brief**。只有用户明确要新方向（V2）才走下面六步：

1. **只读家族表，不翻 140 条**：打开 `references/style-library.md` §2 的 10 行家族表 + 选型矩阵，按仓库类型收窄到 **1–3 个族**，再从对应族里挑 **3 个候选**（2 主 + 1 对比，或 1 主 + 2 对比）。**纸鹤工坊 = C12，只是案例之一。**
2. 用六步选型法对这 3 个候选打分（读者匹配 / 证据匹配 / 场合匹配 / 差异化 / 可行性 / 深色无障碍 / 维护成本），不凭个人喜好，不临时扩候选。
3. 定 `1 主 + 1 对比`，填 `templates/docs/style-brief.template.md`：写死主/对比风格、token、不可改的证据清单、编辑层图位、动效与验收。
4. 用一句话锁定 art direction（不要写「高级感」）：
   - ❌「做一个高级、现代、有设计感的页面」
   - ✅「A02 会议专著做骨架 + C11 蓝图做方法节：白底单衬线，蓝图只出现在 pipeline 带，论文原图最大宽度 1100px 不动。」
   - ✅「A14 榜单优先 + B02 报纸表：首屏直接给 Top-5 表和版本日期，插画只用于标题旁的小报头。」
5. 先画**纸面线框**：首屏只允许 1 个视觉焦点。把原图、标题、一句话、主按钮、论文链接放在 390px 高度的真首屏里先排一遍；插画的位置与大小后定。
6. **去惯性测试**：遮住页面标题，只留视觉风格，问「这更像哪篇论文的页面？」如果答案永远是「像上次那个纸鹤/孔版/玻璃风」，说明风格在绑架内容，回第 2 步重选。

---

## 2. L0 证据层：论文原图完整性守则

### 2.1 允许 / 禁止清单

| 场景 | 允许 | 禁止 |
| --- | --- | --- |
| 导出 | 矢量 PDF 用 `pdftoppm -r 300` 导出；保留原比例；PNG 供点开放大、WebP 供页面内联（2000 / 1800 宽，q84–88） | 为「统一风格」调色、加渐变、加圆角裁掉轴标签、拉伸变形、锐化过度、AI 超分 |
| 裁切 | 只裁纯白/空白边，且不改变图中信息；记录 `crop bbox` | 裁掉 (a)(b) 子图编号、图例、坐标轴、误差条、显著性星号、脚注、比例尺 |
| 深色模式 | 证据图放**浅色纸卡**（`#FFFFFF` 或 `#FFFDF8`）上；边框用中性灰；图注随页面主题 | 用 `filter: invert()`、`mix-blend-mode` 之类反色；把黑字图直接放在深色底上 |
| 压缩 | 保持宽高比，按容器上限输出 1×/2×；保留 alt 与 caption；懒加载 | 把 10MB 视频/GIF 首屏自动播；为压缩把关键文字压糊 |
| 示意重绘 | 经作者核对的 pipeline/架构示意图，标注 `Schematic · adapted from Fig. X / §Y`；保留原图链接 | 把结果/实验图、热图、散点图、定性对比图重画成「插画版」；在重绘里改数字、颜色含义、模块顺序 |
| 生成式工具 | 只做 **L2 编辑层**的封面/氛围（登记工具、prompt、候选与许可）；不接触 L0 | 用生图模型「重做」论文图；用 AI 生成的图当实验证据/演示数据；把 AI 图放在 Results |
| 视频 / 3D | 原视频转码保留帧率、尺寸与颜色；提供 poster；3D 用原资产/原渲染 | 重渲染时改相机/颜色/参数却不说明；把片段剪成误导性对比 |
| 隐私 / 匿名 | 去掉 EXIF/元数据（不改像素）；人物/机构标识按审稿要求打码；文件名脱离身份线索 | 为了「排版好看」露出作者/单位/致谢；保留截图里的账号/路径 |

### 2.2 重绘示意（L1）的唯一安全路径

只有同时满足以下 6 条才允许把论文方法图重绘成 SVG：

1. 原图信息不完整或分辨率不足，**且**作者要求重绘；
2. 新图只表达结构/流程，不表达实验数值；
3. 与原图逐项核对：模块名、箭头方向、输入输出、公式符号、颜色语义、caption；
4. 标注 `Schematic · adapted from Fig. X / §Y`，并保留原图或链接；
5. 不放进 Results/结论位置；正文的说法以论文为准；
6. 登记进 `docs/figure-integrity.md`，状态为 `schematic (non-evidence)`。

**默认答案永远是「不重绘」。** 若只是想让方法图「更融入版式」：包一个同色系 `figure` 容器、给统一边距和 caption、保持图不动即可。

### 2.3 目录、命名与登记

```text
assets/
├── figures/                  ← L0 证据层（只进不改；来源可追溯）
│   ├── fig01-overview.png
│   ├── fig01-overview.webp
│   ├── fig02-results.webp
│   └── manifest.json         ← 源文件/校验和/caption/放哪
├── editorial/                ← L1 + L2 自绘 SVG（透明底；浅/深成对）
│   ├── atelier.svg
│   ├── atelier-dark.svg
│   └── ...
└── src/                      ← 生成脚本（确定性可重建）
```

- 文件名用 `figNN-<slug>`，不用 `@2x`（会被反匿名扫描误判为邮箱）；不要用 `final-final`。
- 证据图与编辑图**不得同名混放**；构建脚本只压缩 `figures/`，不重绘它；编辑图可随时重建。
- `docs/figure-integrity.md` 每行至少：`figure id | source path/page | export file(s) | operation (direct/crop) | hash source/export | 标注/图例/颜色核对 | alt | 放置位置 | 状态`。模板见 `templates/docs/figure-integrity.template.md`。

### 2.4 深色模式：给证据图一张纸

```css
/* 深色下不反色，给论文图一张浅色纸卡 */
@media (prefers-color-scheme: dark) {
  .evidence-figure {
    background: #fffdf8;
    color: #172444;
    padding: clamp(10px, 1.6vw, 18px);
    border-radius: 10px;
    box-shadow: 0 0 0 1px rgba(243, 230, 206, .22);
  }
  .evidence-figure img { display: block; max-width: 100%; height: auto; }
  .evidence-figure figcaption { color: #f0e6d2; padding: 10px 2px 0; }
}
```

README 里无法写 CSS：直接把证据图放在 Markdown 图片位，不要给它套深色背景图；若用 HTML 容器，浅底卡片也应为浅色，不随主题变深。编辑层 SVG 才使用 `<picture>` 双主题。

### 2.5 内容完整性的「前后对照」

美化 / 重构 README 或站点前，先机械抽取一份清单，完成后逐项比对：

```bash
# README 内容清单：章节、链接、代码块、表格、图片
grep -E '^(#{1,4} |```|\| |<img|<a href)' README.md > /tmp/readme.before
# 完成后
grep -E '^(#{1,4} |```|\| |<img|<a href)' README.md > /tmp/readme.after
diff -u /tmp/readme.before /tmp/readme.after
```

**删减规则**：压缩重复措辞可以；删除事实、链接、图注、代码块、表格、BibTeX、许可、限制说明不可以——除非用户明确要求。插画只增不减。代码/仓库计数变化必须有真实文件对应（v2.9 在本仓库就修过「脚本表列了不存在的文件」）。

### 2.6 图注与 alt

- **caption**（图上/下方）：保留原编号与学术口径；补充一句「读者该看什么」，不写实现词（不写 `AI base` / `typeset` / `hand-inked`）。
- **alt**：`图形类型 + 主体 + 关键关系/结论`，不写「image of」。证据图 alt 示例：`柱状图：在 19 个条件中的 14 个上，本方法（青色）低于基线（灰色），误差线为 95% CI。` 编辑插画 alt 写画面与寓意，例：`纸鹤裁缝在工坊把稿件缝成网站窗口（编辑插画，非实验数据）`。
- 装饰纯图 `alt=""` 或 `aria-hidden="true"`；SVG 内部 `<title>` 与外部 alt 不重复堆砌。

---

## 3. L1/L2 编辑层：插画该出现在哪里

| 位置 | 允许的图 | 目的 | 约束 |
| --- | --- | --- | --- |
| README 顶部 | 1 张 masthead / hero（长条或方形 1200×240–360） | 定调 + 标题/一句话/3 个数字 | 永远只有 1 张；深/浅成对；不写只有图里才有的关键信息 |
| 章节开场 | 1 张透明底场景（1100–1200×300–420） | 把抽象流程/规则/工具变成可记忆画面 | 每 2–3 个内容块 ≤1 张；不隔断「论点→证据」 |
| 方法/流程 | L1 示意或 L2 流程插画（编号对应下方表格） | 让读者一眼知道步骤顺序 | 编号与表一一对应；不冒充原图；核对语义 |
| 证据区 | **不放**编辑插画；只放 L0 原图/表 | 可信 | 唯一例外：图与图之间的细线/编号等不遮挡的导视 |
| 安装/结尾 | 小场景或动效（站点） | 情绪落点、引导下一步 | 不延误安装命令；站点动效可暂停 |

**频率与重量**：README 首屏之后，每 60–90 行一个视觉停顿即可；总 SVG 体积建议 < 500 KB（本仓库 6 组共 ~590 KB，其中 banner 占 278 KB，其余 5 组约 300 KB；若做论文仓库可把 banner 压到 100 KB 内）。**一个页面只允许一个 signature moment**，其余退到排版。

---

## 4. 从 brief 到画面：七步法

1. **内容盘点**：列出「读者必须带走」的 3–5 件事（是什么 / 有什么不同 / 数字 / 怎么用 / 限制）；把必须保留的模块做成清单（见 §2.5）。
2. **定方向（按档位）**：V0/V1 沿用「仅证据层」或既有/指定方向，直接到第 3 步；仅 V2 走 §1：家族表 + 选型矩阵收窄到 3 个候选 → 1 主 + 1 对比，写 style brief。
3. **艺术方向一句话**：主语是论文，不是装饰（例：「把论文的『反事实分支』画成一座三岔站台：左=观测、右=干预、中间虚线=不可识别」）。
4. **叙事转译表**：把论文动作/规则/资产映射成可画的对象，**每个对象必须能解释为什么在那里**。示例（v2.8 纸鹤工坊；只作方法演示）：

   | 内容 | 画面里的对象 | 为什么成立 |
   | --- | --- | --- |
   | 稿件 → 事实源 | 画架上的手稿 + 放大镜 | 量体前先读稿 |
   | 五步流水线 | 缝纫机 + 拼布带 + 网站窗口 | 把纸「缝」成发布物 |
   | 七条铁律 | 衣架上的 7 张挂签，各有图标 | 规则像样衣标签一样被挂出来检查 |
   | 手册/脚本/模板 | 摊开的手册 + 清单纸带 + 蓝图叠页 | 三个工具对应三种工作台面 |
   | 安装与触发 | 纸鹤挥手 + 线团飞向纸飞机与终端卡 | 从工坊出发、上线 |
   | 配色参考图 | 奶油纸 + 墨蓝线 + 橄榄/珊瑚/藏蓝/赭黄 | 只借用气质，不照搬版式 |

   换成另一篇论文时，这张表全部重写——不要沿用纸鹤、缝纫机或任何旧道具。
5. **场景清单与节拍**：4–6 个场景（hero + 3–5 个叙事节拍）；每场只讲一件事、只放 1 个主角、1 个主动作、≤3 个辅助道具、1 个情绪落点；用一条**连续动线**（线/缝线/路径/色带）把场景串起来。
6. **token 定死**：色（语义角色，非「蓝色 1/蓝色 2」）、字体（display / text / mono，最多 3 个，注明许可）、线宽（2.6–3.4）、圆角、间距、人物比例、阴影规则、可用动作（如翅膀 3 态）。
7. **制作顺序**：纸面线框 → 灰度剪影（10 秒能认出主角？）→ 平涂加色（3 色先够）→ 细节（≤2 层）→ 双主题 → 放到真实 880px 栏宽与 390px 下看 → 不成立的画面回炉，不靠加元素抢救。

**不同风格的一句话翻译示例**（防止只会画一种）：

- A05 证据优先 + G10 矩阵：`一条白色窄栏，右侧只有一张 divergent 矩阵和一条海军蓝链接，没有任何装饰插画；章节间用 1px 发丝线。`
- A14 榜单 + B02 报纸：`首屏左侧是 Top-5 表，右侧是双线 masthead 的报头与日期章；插画只有报头旁一枚小号票根。`
- C11 蓝图 + A02 专著：`浅蓝 CAD 网格只铺在 pipeline 带内，白线箭头 + 等宽标注；其余全部是干净的单栏论文排版。`
- E07 像素桌面：`用 16-bit 调色板画一扇 320×200 的桌面窗口，内放真实 leaderboard 截图；像素只做窗框和图标，数字用系统字体。`

---

## 5. 手写 SVG 的工程配方

> 目标：**可版本管理、可重建、无字体依赖、不泄露外部请求、在 GitHub 图片沙箱里稳定显示。** 参考实现：本仓库 `assets/src/{artlib,motifs,scenes,build_art}.py`。

### 5.1 画布与尺度

- 画布基准 **1200 宽**（banner 312 高；场景 360–420 高；结尾小景可 1000×264）。留 40–60px 安全边，视觉不要贴边。
- GitHub 桌面栏宽约 800–880px（×0.67–0.73）；390px 手机约 ×0.33。**关键信息永远放在 Markdown 文字里**，图里的字只做氛围/编号；若必须有字（banner 标题），display 用 ≥70 units、标签 ≥14.5 units、不要全大写小字长句。
- 通用尺度：主轮廓 3.0–3.4；内线 1.8–2.4；圆角 8–18（节点/标签）、24–36（卡片）；角色高度约画布 55–75%；留白 ≥25%。

### 5.2 零 `<text>`：字体转轮廓

- 外部 SVG 作为 `<img>` 不加载页面字体；不要写 `font-family` 赌系统字体。用 fontTools 把每一行转成 `<path d="…">`，输出 0 `<text>`、0 `font-family`。
- 字体只选 **SIL OFL / Apache** 等可嵌入许可，并登记（本仓库用 Fraunces Display/Italic、Inter、JetBrains Mono）。字体文件不进仓库，生成时传 `--fonts <dir>`。
- 关键实现点（`assets/src/artlib.py` 的 `Outliner`）：
  - `fontTools.pens.svgPathPen.SVGPathPen(glyphSet, ntos=rounder)` 收集命令；每个字形套 `TransformPen(pen, (scale, 0, 0, -scale, cursor, y))`（字体 y 向上，SVG y 向下）。
  - 手动 tracking：`adv = hmtx[glyph] * size / upem + tracking * size`。
  - `anchor=middle/end` **必须回写起点 x0** 再画，否则居中/右对齐会偏移（v2.8 踩过：编号 01/02 被截断、ok 贴边）。
  - 一个文本行输出一条 path；同色可合并，减少节点。检查 `grep -c '<text\|font-family' assets/*.svg` 必须为 0。

### 5.3 Token 与双主题

- 角色化 token，不叫「颜色 1/2」：`paper`（纸/图底）、`ink`（轮廓/标题）、`detail`（纸上内线）、`olive / coral / saffron / periwinkle / butter / gold`（语义强调）。
- **深色不是反色**：
  - 背景/卡片：light `#FFF8E8` 奶油 → dark `#121B2D` 墨蓝；轮廓 `#172444` → 暖米 `#F3E6CE`。
  - 纸面对象：填色仍为亮纸（`#F7ECD7` 等），外轮廓可随主题变米色，**内部铅笔线固定深墨 `#172444`**（否则深色下纸面内线消失，v2.8 踩过）。
  - 强调色整体提亮 8–15%（如 coral `#F09B82` → `#F39C83`），不要机械加滤镜；同一几何，两套 token 重新渲染，几何/布局保持一致。
- 双主题文件成对命名：`name.svg` / `name-dark.svg`；README 用 `<picture>`：

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/name-dark.svg">
  <img src="assets/editorial/name.svg" alt="画面描述" width="100%">
</picture>
```

> 实测提醒：在 GitHub「auto」主题下，`prefers-color-scheme` 会把页面 UI 和 `<picture>` 一起切到深色；但已有实验指出图片主要跟随浏览器/系统配色，读者若手动固定页面主题可能与图片不一致（[README Lab EXP-004](https://github.com/zeevolker/readme-lab/tree/main/experiments/004-environmental-adaptation)）。所以**两套图都要独立可读**，并检查图与文字对比，不要把文字做成「只在深/浅某一底上可见」。

### 5.4 画一只可复用的角色（以纸鹤为例，但不是模板）

- **局部坐标系**：以脚底中心为原点 `(0,0)`，面向右；头顶约 `-300`，尾尖约 `-150`，喙尖约 `+190`。场景中只做 `translate + rotate + scale(±s)`，不重算坐标。
- **分层**：远翅 → 围巾尾/尾巴 → 腿与靴 → 身体 → 脖子与头 → 眼镜/贝雷帽 → 围巾结 → 近翅 → 地面断线阴影。深色下轮廓反转、纸面内线保持深墨。
- **轮廓技巧**：脖子 = 先画 25.5px 深墨描边，再叠 16.5px 纸色描边（得到均匀 4.5px 外轮廓的带状体）；圆头、椭圆镜头、尖喙用 3–5 个控制点概括，不追写实。
- **状态而不是重画**：定义 `wing=up/half/back/folded`、`flip`、`tilt`、`legs=stand/walk/sit` 与换色参数；同一套几何在不同场景换动作/道具/颜色，既省代码又天然统一。角色是「编辑层叙述者」，不是论文结果的一部分。
- **道具库**：每个道具只保留最有识别度的 3–4 个特征（浏览器窗口=圆角框+三点+地址条；缝纫机=拱形机身+飞轮+线轴+针脚；挂签=圆角+吊绳+一个图标）。**只画与论文工作流对应的道具**；不要把通用「灯泡/齿轮/火箭」撒满。
- **动线**：一个连续动作/线把场景串起来（本仓库用珊瑚色缝线/轨迹）；线条本身可以是一条有明确语义的路径，而不是随机丝带。

### 5.5 SVG 卫生与可访问性

- 根元素：`xmlns`、`viewBox`、`width/height`、`role="img"`、`aria-label`，内部 `<title>`；装饰性小图可 `aria-hidden`。
- 不用 `<foreignObject>`、`<script>`、外链 `<image>`、外链字体/CSS；README 用 SVG 不要依赖 `var(--x)`（img 沙箱拿不到页面变量；需要主题变量时改用成对文件或站点内联 SVG）。
- `clipPath`/渐变 id 加前缀（如 `ribbon1`、`hero2`）并校验唯一；不要重复 id。
- 生成脚本输出确定：同输入 md5 不变；二次运行 `cmp` 通过。输出后跑校验：
  - XML 可解析；0 `<text>` / `font-family` / `xlink:href` / 外链；
  - **所有生成素材透明底（含 hero）**：画布四角/边缘 alpha=0、统计透明覆盖比例（本仓库场景约 30–40% 像素被绘制、无整块底板）；禁止全画布不透明背景矩形——需要卡片/底板就内缩并留透明边距；
  - 文件体积：hero ≤ 160KB、场景 15–45KB；总预算见 §3；
  - 双主题除颜色/文案 token 外结构相同。

### 5.6 Banner / 数字与版本同步

- 如果 hero 里嵌入「16 份手册 / 13 个脚本 / 9 套模板」这类计数或版本号：**生成脚本是唯一渲染源**，但计数事实来自仓库文件；改文件数量/版本时，同时更新 `assets/src/build_art.py`、`README.md`、`SKILL.md`、`assets/README.md` 与 GitHub description，并重新生成 `banner*.svg`，不能只手改 SVG。
- v2.9.2 已同步为 16 / 13 / 9、`V2.9.2`；后续维护照此清单同步。

---

## 6. 把插画编进 README（不伤内容）

### 6.1 推荐骨架（可在 v2.9 本仓库 README 看实例）

1. `<picture>` masthead（唯一 hero，宽 100%）
2. 3–5 个事实徽章（颜色属于同一色板；badge 的 labelColor 统一）
3. 一句话中文 + 一行英文 sub（3 秒读完成立）
4. 6 个以内的目录锚点（`工坊 · 流水线 · 铁律 · 安装 · 工具箱 · 版本`）
5. 分节：短导语 → 透明底编辑插画（1 张/节，非每节必有）→ 真正承载信息的表/代码/图 → 不超过 2 句的过渡
6. 安装与用法靠前（读者不必翻到底）→ 资源清单/版本/许可
7. 若必须缩短：把长清单放 `<details>` 或分隔到 `docs/`，**首屏与安装步骤永不被艺术图挤走**

### 6.2 GitHub 沙箱实操坑（v2.8 实测）

- **自定义锚点会被加前缀**：`<a name="atelier" id="atelier"></a>` 经 GitHub 渲染后变成 `user-content-atelier`；目录链接要写 `href="#user-content-atelier"`。用 `gh api -X POST /markdown -F text=@README.md -f mode=gfm -f context=owner/repo` 可预先确认实际 DOM。
- **单个 `<br>` 别接软换行**：行尾 `<br>` + 换行会被渲染成两个 `<br>`（多出空行）；把两行写在同一源行，或用一个容器 `<p>`。
- 表格首列表头 2 个汉字有时会被窄列挤换行：改短表头（如 `#`）或加宽内容。
- `<picture>` 外层会被 GitHub 包成 `<themed-picture>`：不要依赖它的 display 做精确布局；外面套 `<div align="center">`、img 设 `width="100%"` 即可。
- 外链 SVG 不会执行页面 CSS，也拿不到 `currentColor`；需要跟主题走就用成对文件。`#gh-dark-mode-only` 旧写法已弃用，不要再用。
- 校验时别只看设计稿：用 **真实 GitHub 页面**（不登录也能看公开仓库）在 `prefers-color-scheme: light/dark` 下各截一张，确认 `currentSrc` 切到了 `-dark.svg`，且 6 张图 `naturalWidth>0`。

### 6.3 文案与图片的分工

- 图负责**记忆与顺序**（5 步、7 条、1 套工具），文字负责**事实与限定**（条件、数字、分母、区间、许可、限制）。图里的图标/编号在下方表格必须有对应文字，不能让读者只靠图猜。
- 保留原有学术口吻：README 不写 `typeset / AI base / hand-drawn SVG process` 这类实现词；本仓库把实现说明放 `assets/README.md`，README 只在工具箱末尾留一行指路。
- 用 `copy_lint.py`（历史/版本表等有意保留的除外，按需 `--allow`）；人工再查加粗数字、链接、引用块完整性。

### 6.4 反模式（看见就停）

- 首屏 2 张以上大图 / 10+ 徽章 / 满屏 emoji / 渐变字整段
- 每节都放一张全宽插画，把 14 行表格推到第 4 屏
- 为了让图「融入」而调暗/改色/重画论文原图
- SVG 里活字依赖系统字体、文字 <14px、黑底透明 PNG 出一圈白边
- 只做浅色，深色下用 CSS 反色或直接消失
- 目录锚点不工作、图片相对路径写错、`width=100%` 漏写导致小图居中缩成一条

---

## 7. 延伸到网站：同一套编辑系统 + 轻动效

### 7.1 共享，而不是「另做一套」

- **同一份 token**：`templates/editorial/editorial-tokens.template.json` 同时导出 CSS 变量与 SVG 调色板（浅/深各一套）；README 与站点用同一色值、线宽、圆角、字体。
- **同一套母题**：README 里的角色/道具/线条在站点只换构图与尺寸（hero 横排→竖排/方形），不换画风；页面 `colophon` 写明字体与素材许可。
- **同一套小节名与数字**：README 的「工坊 / 流水线 / 铁律 / 工具箱」与站点导航同名同序；数字来自同一数据源，不一边 13 一边 14。
- **双轨 DOM**：站点里证据图用 `<figure class="evidence-figure">`（深色自动浅纸卡），编辑 SVG 用 `<figure class="editorial-figure">`（透明底、可动效）；CSS 选择器与文件名都不混。README 的 SVG 可直接复制到站点 `assets/editorial/`，站点用 `<picture>` 或内联 SVG（内联才能吃到 `currentColor`/CSS 变量/页面暂停控制）。

### 7.2 站点结构（论文项目页）

```text
Hero（编辑层：标题 + 一句话 + 链接 + 1 个动效/插画）
  → 3 个事实数字（真实数据；数字排版跟 hero 同一字体系统）
  → Teaser（L0 原图/视频，原样；深色浅纸卡）
  → Abstract / TL;DR（可读正文，不被卡片包住）
  → Method｜L1 示意图（标 Schematic）+ L0 原方法图（链接）
  → Results / 交互 demo（L0 表格/图/控件；动效只在 UI 反馈）
  → 限制 / 伦理 / 可复现（保留文字，不拿插画装饰）
  → Citation / License / Colophon（字体、插画生成方式与许可）
```

### 7.3 动效配方（只动编辑层与 UI 反馈）

| 名称 | 用在哪 | 实现（纯 CSS / SVG） | 时长/缓动 | 降级 |
| --- | --- | --- | --- | --- |
| `thread-draw` 缝线/轨迹绘制 | hero 的缝线、分节引导线 | inline SVG `<path>` + `stroke-dasharray: var(--len); stroke-dashoffset: var(--len); animation: draw 1.2s ease-out forwards` | 1.0–1.6s ease-out，只播 1 次 | reduced-motion 直接 `stroke-dashoffset:0` |
| `float-soft` 轻浮动 | 装饰纸片/小星/角色道具 | `transform: translateY(-4px)` 交替 | 5–8s ease-in-out infinite alternate | 静止；off-screen 暂停 |
| `cursor-blink` 光标 | 终端卡/输入提示 | `steps(2, start)` 切换 opacity | 1–1.2s infinite | 常亮 |
| `tag-sway` 挂签微摆 | 规则挂签/吊牌 | `rotate(±1.2–1.8deg)`，`transform-origin: top center` | 4–6s ease-in-out alternate | 静止 |
| `reveal-up` 入场 | 章节/卡片（不遮正文） | `opacity 0→1; translateY(8px→0)` | 300–500ms； stagger ≤60ms | 直接显示 |
| `demo-pulse` 结果高亮 | 交互 demo 的「Ours」按钮/柱 | 仅 hover/focus/click 时变化 | ≤200ms | 无动画，仅颜色/边框变化 |
| `pause` 暂停 | 任何 >5s 的循环动画 | 页面按钮切 `animation-play-state: paused`（或暂停 SVG SMIL） | — | 默认尊重 `prefers-reduced-motion` |

**规则**：一个视口最多 1 个运动焦点；动效只改 `transform/opacity/stroke-dashoffset/filter` 等合成属性，不触发布局；不自动播放带声音/长视频；装饰 SVG 加 `aria-hidden="true"`，有信息的 SVG 用 `role="img"` + `<title>/<desc>`；键盘焦点可见；>5s 循环动画提供暂停；`prefers-reduced-motion: reduce` 时必须全部静态（见 `templates/editorial/svg-motion.template.svg` 与 `editorial.css`）。**README 外链 SVG 默认静态**；站点才用内联 SVG 做动效。证据图、数据表、论文结果永不做动效。

### 7.4 可直接复制的内联 SVG 动效骨架

```html
<svg class="ed-motion" viewBox="0 0 260 160" role="img" aria-labelledby="edTitle edDesc">
  <title id="edTitle">纸飞机与缝线</title>
  <desc id="edDesc">一条珊瑚色缝线向右延伸，纸飞机轻轻浮动；装饰插图，非实验数据。</desc>
  <path class="ed-thread" d="M12 118 C 70 130 110 80 170 96 C 200 104 220 86 246 72"
        fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"
        stroke-dasharray="260" stroke-dashoffset="260"/>
  <g class="ed-plane"><path d="M120 80 L190 58 L152 92 L142 82 Z" fill="#F7ECD7" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/></g>
</svg>
<style>
  .ed-thread { animation: ed-draw 1.4s ease-out .2s forwards; }
  .ed-plane  { animation: ed-float 5.5s ease-in-out infinite alternate; }
  @keyframes ed-draw  { to { stroke-dashoffset: 0; } }
  @keyframes ed-float { from { transform: translateY(0); } to { transform: translateY(-5px); } }
  @media (prefers-reduced-motion: reduce) {
    .ed-thread, .ed-plane { animation: none !important; }
    .ed-thread { stroke-dashoffset: 0; }
  }
</style>
```

> 生产实现见 `templates/editorial/svg-motion.template.svg`（自包含、带暂停友好的类名与 reduced-motion 媒体查询）。循环动画很多，务必在站点加「暂停动效」按钮或跟随 `prefers-reduced-motion` 默认关闭。

---

## 8. 验收清单（按顺序跑，不跳）

> **先看档位**：V0/V1 **不要求 `style-brief`**，交付说明写明「仅证据层 / 沿用既有或用户指定方向」即可；B 组（证据图）只要有论文原图就适用；C 组（SVG 技术）与 D 组的双主题检查仅在做编辑层插画时适用。

**A. 内容完整**
- [ ] 美化前后清单 diff：章节、链接、代码块、表格、BibTeX、许可、限制说明无丢失（用户要求删的除外）
- [ ] 关键数字与论文/数据层一致；插画文字/表格中的数字没有新增未证实结论
- [ ] 图片 alt 与 caption 可独立读懂；证据图编号/caption/PDF 链接保留

**B. 证据图完整**
- [ ] `assets/figures/` 与 `assets/editorial/` 分离；`manifest` 有来源与校验
- [ ] 300dpi 导出/裁剪未伤及轴标签、图例、误差线、子图编号；色彩未被调整
- [ ] 深色模式下证据图在浅纸卡上，未反色（真实截图检查）
- [ ] 没有任何 Results 图被重绘/生成替代；L1 重绘均标 `Schematic` 且作者核对

**C. SVG 技术**
- [ ] 全部 SVG XML 合法；0 `<text>`、0 `font-family`、0 外链 `<image>`/`script`/`foreignObject`、0 `xlink:href`；id 唯一
- [ ] **所有生成素材（含 hero）透明底**：四角/边缘 alpha=0、0 个全画布不透明背景矩形（卡片/底板内缩留透明边）；浅/深成对且几何一致
- [ ] 生成脚本可重复运行且 md5 相同；文件体积在预算内；字体许可登记
- [ ] hero 的版本/统计数字与 README/SKILL/仓库实际文件一致

**D. README 真实渲染**
- [ ] GitHub 渲染 HTML 检查：`<picture>`、`srcset`、锚点（`user-content-*`）正确
- [ ] 1280px 浅/深整页截图 + 真 390px 截图（非只设 window-size）+ 无横向滚动
- [ ] **真实 GitHub 页面**浅/深各一张：图片全部 `naturalWidth>0`，`currentSrc` 切换正确
- [ ] 目录锚点可跳转；徽章加载；代码块/表格对齐；首屏 ≤600px 有标题 + 一句话 + 徽章 + 关键视觉

**E. 站点（若做）**
- [ ] 站点与 README 同 token/同母题/同数字；证据图与编辑图 DOM 分开
- [ ] 动效仅作用于编辑层与 UI 反馈；>5s 循环可暂停；`prefers-reduced-motion` 全部静态
- [ ] 键盘可达、焦点可见、对比达标；无 CLS 由图片宽高缺失引起；3D/大图懒加载
- [ ] 匿名期：截图/插画/alt/文件名/HTML 注释无姓名、单位、账号路径

---

## 9. 案例研究：v2.8 纸鹤工坊是怎么做出来的（C12，仅案例）

**起点**：一个没有论文图的 skill 仓库，需要把「16 份手册 / 13 个脚本 / 9 套模板」这类抽象库存讲得可亲；用户指定参考图：奶油纸底、墨蓝圆角描边、衬线大标题 + 斜体副标、右侧大数字、下方徽章行。
**决策链**：不是「画几只鸟」，而是先把工作流翻译成工坊——纸=稿件；裁缝=整理与生成；缝纫机=流水线；挂签=铁律；平铺=工具箱；纸飞机=上线。角色选纸鹤（纸 → 折出生命）并给固定配饰（圆眼镜、贝雷帽、蓝围巾、小绿靴）作识别锚点。
**产出**：6 组 × 浅/深 = 12 个 SVG（banner 1200×312、atelier 1200×410、pipeline 1200×408、rules 1200×378、toolkit 1200×384、start 1000×264），全部路径文字、无活字、无外链；`assets/src/` 四个 Python 文件可重建。
**踩过并修掉的坑**：
1. Outliner `anchor` 未回写起点 → 流水线 01–05 编号偏移/截断、终端 `ok` 贴边被裁。
2. 深色下用轮廓色画纸面内线 → 浏览器标题条/图表在奶油纸上「消失」；改为纸面内线固定深墨。
3. 卡片外框误传 token 名 `edge` 而非色值 → 主视觉没有描边；用 token 校验与截图发现。
4. 自定义锚点被 GitHub 加 `user-content-` 前缀 → 目录链接全部改对。
5. README 原脚本表列了不存在的 `inline_site_assets.py` → v2.9 按真实 13 个脚本重列。
6. 部分场景加底板 → 改为全透明 + 断线地影，在真实 GitHub 深色页验证无接缝。
**验证**：本地 GitHub CSS 1280 浅/深整页 + 390 宽 + 锚点点击；真实 GitHub 页面 `prefers-color-scheme` 切换（`auto/light/dark`）下 6 张图全部加载且 `currentSrc` 切到 `-dark.svg`；`grep '<text\|font-family'` 为 0；生成 md5 可复现。
**给下一篇论文的提醒**：这套方法可复制，**这套画风不要复制**。下一篇如果有既有/指定方向就沿用（V1），没有视觉需求就只接论文原图（V0）；需要新方向（V2）时再按 `style-library.md` 的家族表 + 选型矩阵收窄到 3 个候选选型。论文已经有图时，永远先按 §2 原样接入，再决定是否需要编辑插画。

---

## 10. 参考与延伸

- 风格库与样本来源：`references/style-library.md` §7
- 现有视觉手册：`references/visual-design.md`（品牌 token、Logo、teaser、像标、排版/对齐铁律）
- README 结构手册：`references/readme-cookbook.md`；网站手册：`references/website-cookbook.md`
- 本仓库实物：`assets/README.md`、`assets/src/build_art.py`、`assets/src/artlib.py`、`assets/src/motifs.py`、`assets/src/scenes.py`
- 模板：`templates/docs/style-brief.template.md`、`templates/docs/figure-integrity.template.md`、`templates/editorial/`
- GitHub 官方双主题写法：[GitHub Blog](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/) · [GitHub Docs](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) · 主题跟随差异实测：[README Lab EXP-004](https://github.com/zeevolker/readme-lab/tree/main/experiments/004-environmental-adaptation)
- 科学图像保护边界：Nature/Cell 封面与图形摘要原则见 `style-library.md` §7（Journal Cover / Scientific Illustrations 来源）；论文图的可复现导出见 `scripts/export_figures.py` 与 `references/revision-rounds-playbook.md` §5
