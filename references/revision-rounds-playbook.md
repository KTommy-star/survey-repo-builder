# 多轮返工手册（视觉与文案的迭代方法）

> 适用：项目已有一版页面/README/视觉，用户连续反馈“丑、太窄、看不清、统一风格、删语言、换图”等情况。按症状查表，先恢复再改进。

## 1. 返工类型学（症状 → 根因 → 处方 → 验收）

| # | 症状 | 根因 | 处方 | 验收 |
| --- | --- | --- | --- | --- |
| 1 | “图太丑，不够专业” | 手绘图块 + 细彩线 = 剪贴画 | 换矢量看板 + 真字体轮廓 | 16–96px 各看一次 |
| 2 | “网页不够有设计感” | 只有信息没有 signature moment | 1 个 signature（teaser 或大数字）+ figure-native 主题 | 10 秒自检 |
| 3 | “要中英切换”后又“全删中文” | 双语是 2 倍维护面 | **先问语言**；若做双语，把 ZH 字典/切换做成可整块删除的结构 | `grep 中文 = 0`；`text-transform`/`lang-btn` = 0 |
| 4 | “跟论文图割裂” | 站/README 底色不是论文纸色 | 从稿件插图取样建 token（figure-native） | 截图与原图并排看 |
| 5 | “图片点不开 / 矩阵字太小” | 无 lightbox；看板字体 <11px | 图包 `<a>` → 大图 PNG；矩阵字号翻倍 | 点击可开；20px 可读 |
| 6 | “网站图片看不到” | 单 HTML 相对路径在预览里失效 | 全部资产 data URI 内联 | 浏览器打开无 404 |
| 7 | “能不能免费部署” | Pages 部署失败 | `gh-pages` 分支 legacy build 或 Actions artifact | 干净 URL 200 |
| 8 | “字不统一 / 链接蓝得难看” | 各行样式不同；裸链接 | 统一字号体系 + 链接进资源表 | 同角色同字号 |
| 9 | “Logo 太丑” ×3 | 图块内画分支/多色细线/系统衬线字标 | 锁格 + 单墨 + 轮廓字标 | 30px 笑脸检查 |
| 10 | “字体不统一” | 看板是活字 + 多字号 | 全部转轮廓（`<text>`=0）+ 固定刻度 | `grep -c "<text"` = 0 |
| 11 | “左右不一样大” | 左右两半字体/字号不同 | 同字体同字号，只靠颜色/位置分层 | 880px 宽看一次 |
| 12 | “字体太窄了” | display 衬线选窄 | 换更饱满的 display serif（§3）+ 重算全链字号 | 拟合 px 测试 |
| 13 | “全大写完全看不懂” | 全大写 + 宽字距 + 小字号 | 长句改句式大小写并放大（§4） | 880 栏宽 1:1 看 |
| 14 | “这个不要” | 多余 meta | **直接删元素** | 重出看板 |
| 15 | “不够清晰、色块不一致” | 插画是位图 + 纸色偏深 | 保留插画，加圆角墨线框 + 轻校正（§2） | 与看板并排看 |
| 16 | “我的吉祥物/插画呢？” | 把插画换成了扁平矢量海报 | 恢复插画，只保留框与校正 | 见 §2 |
| 17 | “图更新了，用新的” | 新稿图是矢量 PDF | `pdftoppm` → 裁 bbox → 三套尺寸（§5） | 与原 PDF 拼看 |
| 18 | “总结成交接提示词” | 换项目要复用 | §8 模板（不变项/可变项分开写） | 新会话能读懂 |
| 19 | “总结进 skill” | — | 本文件 | `selftest.sh` OK |

**四条元规则**

1. **先恢复，再改进**：用户说“丑”，先回滚到上一个被接受的版本，只保留点名要改的东西。
2. **“统一风格”的下限是外框/底色/字体，不是换媒介。** 删掉已接受的吉祥物/插画前必须明确提示并给替代方案。
3. **用户点名哪个元素，就只动哪个元素。**
4. **每轮落账**：一条主题一个 commit、`asset-provenance.md` 记版本与 retired 状态、生成器归档到 `assets/derived/<name>-vN/`。

## 2. Teaser 保留原则与外框 / 校正配方

**场景**：teaser 是插画底图 + HTML/CSS 叠字；用户嫌“不够清晰 + 底色跟看板不一致”。把它重画成扁平矢量卡片通常会被否；恢复插画后只加两样即可：

```
① 外框：border-radius 30px；border 2.8px solid #172444；PNG 导出透明圆角
② 轻校正：filter: brightness(1.03) saturate(.96) + rgba(255,248,233,.12) 叠加
```

```css
.stage{position:relative;width:1280px;height:720px;overflow:hidden;
       border-radius:30px;border:2.8px solid #172444;background:#FFF8E9}
.bg{position:absolute;inset:0;background:url(teaser-base.jpg) center/cover no-repeat;
    filter:brightness(1.03) saturate(.96)}
.grade{position:absolute;inset:0;background:rgba(255,248,233,.12)}
```

**导出**：`chrome --headless=new … --default-background-color=00000000 --screenshot=teaser.png`；`--force-device-scale-factor=2` 出 2×；WebP 用 2× 缩到 1600px（保留 alpha）。

**两个必检**

- **alpha 断言**：`dsf=2` 时 headless 偶发右下角未绘制（alpha=0）→ 检查 interior alpha == 255，失败就重渲染一次。
- **换图必须同步的 5 处文字**：README `alt`、站点 hero `img alt`、hero `figcaption`、JS 里 lightbox 的 caption、`docs/asset-provenance.md`。

**何时才该重画**：只有当用户明确说“不要插画/换媒介”。

## 3. 换 display 字体 playbook

1. **先量再选**：把标题句对目标栏宽自动 fit（加载本地候选，二分 font-size 到 `scrollWidth ≤ 栏宽`），记录 fit 出来的 px；同一句在窄字里需要更大字号才塞满，说明它显瘦。
2. **候选**：优先可变 serif（如 Fraunces、Newsreader、Playfair Display、DM Serif Display、Bodoni Moda），检查许可（OFL）与斜体。
3. **实例化 + 转轮廓**：`fontTools.varLib.instancer` 固定坐标 → `outline.py` 指向新文件；`capH` 要重读。
4. **全链重算清单**：logo 锁格、README 看板数字与刻度、teaser/social overlay、站点 `--serif` 栈与 `clamp()`、colophon 字体名、docs 叙述、截图重拍。
5. **验收**：`grep` 旧字体名 = 0；新字体名 > 0；看板 880px 下逐块看。

## 4. 字号刻度与大小写

- 交付页 `text-transform:uppercase` 目标 = 0。若保留等宽大写 kicker 作为品牌语气，只允许 **≤4 个词**、**画布 ≥14.5px（css ≥11px）**、**tracking ≤ .06em**；长句一律 Inter 500/600 句式大小写 15–16.5px。
- **通用刻度（1200×H 画布，README 显示宽度 880 → ×0.73）**：kicker 15–15.5 mono600；副行/计数 16–16.5 Inter；标签 14–15 Inter；卡片正文 26–28 serif；看板标题 34–40 serif；大数字 72–78 serif；引语 37–38 serif italic；脚注 13–13.5 Inter。
- 验收：生成时打印每段文字宽度 → 不溢出；贴到 880px 容器 1:1 看；浅/深各一次；`docs/asset-provenance.md` 写清角色 px。

## 5. 矢量图件替换管线

源：`<figure-dir>/*.pdf`（论文导出的矢量图，A4 或自定义画布）。

```bash
pdftoppm -r 300 -png -singlefile fig01.pdf fig01.png
# 用 PIL 求非白 bbox（阈值 8/255）→ 加 26px pad 裁切
# PNG（点击看大图，保留）/ WebP 2000px q88（README）/ WebP 1800px q84（站点内联）
```

- **先核对稿件**：`paper_brief.py main.tex --out /tmp/new.md && diff docs/paper-brief.md /tmp/new.md`；`extract_matrix.py` 输出与 `site/data/evidence-matrix.json` 比 → 都相同才说明 caption/数字没变，可原样替换文件。
- 文件名保持不变，README/站点/JS 引用零改动。
- 归档源 PDF + `NOTES.md`（导出命令 + bbox 数值）。
- 别把 PDF 里的内嵌位图抽出来放大；先查 `pdfimages -list`。

## 6. 英文-only 拆除清单

1. 删 `README.zh-CN.md`；README 里的语言切换行、正文里的双语括号。
2. 站点源码：删 `.lang` 切换块与 CSS、`ZH` 静态覆盖表、`applyStaticLang()`、`S.zh`、语言检测（`?lang=`、`localStorage`、`navigator.language`）、CJK 调校 CSS 与字体 fallback。
3. 删中文截图、重拍 hero。
4. 文档里的中文文件名 → 英文描述；`docs/asset-provenance.md` 去掉 `hero-zh.png`。
5. 全仓 CJK 扫描 → 0 命中（`.git` 跳过）。
6. 校验：`grep -c "data-lang-btn\|中文" site/index.html` = 0；重建后体积应减小。

## 7. 单文件站验证与 headless 配方

- **线上一致**：`curl -sSL --compressed --max-time 100 "URL/?v=$(date +%s)" -o /tmp/live.html` 后 `cmp`；更稳是对 `gh-pages` 分支做树比对。
- **Pages 流程**：`pages.yml` 在 push 到 `main` 时发布；等待两步（Deploy + pages build）再 fetch。
- **headless Chrome**：`--window-size=390` 在 macOS 最小窗宽是 500 → 用真 390 的 iframe 壳，或注入 `document.title` 对比 `scrollWidth`；截某块时隐藏其它 section 并加 `*{opacity:1!important;transform:none!important;animation:none!important}`；count-up 动画给足 `--virtual-time-budget` 或停动画。
- 截图宽度 1280（桌面）+ 390 壳（手机）各一张，存 `docs/screenshots/`。

## 8. 交接提示词模板

写一段可粘贴的 prompt：**技能位置 → 先读什么 → 需要的输入 → 不变项 → 可变项 → 协作偏好 → 开始前先回复什么**。

- 技能路径：`~/.workbuddy/skills/survey-repo-builder/`。
- **不变项**：事实源与可溯源、匿名红线、figure-native 取色、SVG 字转轮廓、全站一套字、display serif 先做宽度 fit、图可点开、单文件站、gh-pages 部署、上线校验。
- **可变项**：配色/主题（取自论文插图）、display 字体、章节与栏目、矩阵维度、语言、数字量级、命名、teaser 构图。
- 结尾：让新会话先回「读了哪些文件 / 阶段怎么排 / 还需要我补什么输入」。

## 9. 每轮收尾清单

1. 改了哪些文件（`git status` 应只有本轮主题）；commit 信息用 `fix(type)/feat(teaser)/docs(...)` + 一行“为什么”。
2. 重新生成：看板、teaser、logo、站点（确认 `build_site.py` 指向当前 CSS 文件名）。
3. 截图：hero、矩阵等。
4. 文档：`docs/asset-provenance.md`（版本号 + `retired` 标记 + typography notes）、README News 一条。
5. 归档：`assets/derived/<name>-vN/`（生成器 + 输入 + 输出 + `NOTES.md`）。
6. 推送 → 等 workflows → `git fetch origin gh-pages` 树比对 / curl 字节比对。
7. workspace 日志一条（含 commit hash 与验证方式）。
