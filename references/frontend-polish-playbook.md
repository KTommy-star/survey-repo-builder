# 前端精修手册（阅读感 · 对齐 · 状态 · 可复现构建 · v2.8 新增）

> 来源：某项目站点的三个前端精修提交——阅读精修 + 构建可复现、两栏对齐与平衡、矩阵可复位 + 两处对齐；每次提交都跑了 `repo_audit --anonymous`、交互冒烟与线上字节比对。
> 读法：改版/返工时按 §1 表对症状；布局对齐抄 §2 的 CSS；交互状态查 §3；构建与发布看 §4；收尾跑 §7。
> 配套：`website-cookbook.md` §11/§12；`single-paper-repo-playbook.md` 的 QA 配方。

---

## 1. 精修从"量"开始：症状 → 数值 → 修法 → 新数值

| 症状（用户/自检看到的） | 量出来的数（改前） | 修法 | 改后 |
| --- | --- | --- | --- |
| 点目录跳过去，标题被固定顶栏盖住 | `section{scroll-margin-top:56px}`，顶栏 64px → sectionTop 56 < headerBottom 65 | `scroll-margin-top: 顶栏高 + 28~32px`（96px） | sectionTop 96 > headerBottom 65 |
| 图版图注窄得像小号字 | `.figure-plate` 两栏 `.45fr` → 行宽 ≈30ch | 网格改 `minmax(0,1.38fr) minmax(0,.62fr)`；`.cap p{max-width:36ch}` | 行宽 ≈42ch（36ch 上限） |
| 敏感性卡片右半空着、按钮挤在左边 | 单栏堆叠：问题 + 5 个按钮 + 结论卡 | `.sens{grid-template-columns: minmax(0,1.06fr) minmax(0,.94fr)}`：左问句，右（按钮 + 结论卡）；≤980px 单列 | 两栏填满；结论卡 6.4em 定高 |
| 矩阵 sticky 首列和数字"粘"在一起 | 无分隔 | `th[scope=row], thead th:first-child{border-right:1.4px solid var(--line-strong)}` | 可读出列边界 |
| 矩阵表要么太矮要么太高 | `max-height:76vh` | `max-height: min(82vh, 1180px)` | 大屏不无限拉、小屏仍可滚 |
| 小屏 kicker 折成两行不居中；hero 图注挤 | 左对齐、两段文字 | `@media(max-width:560px){ .kicker{text-align:center} .plate figcaption span:last-child{display:none} }` | 折行居中、次图注隐藏 |
| 打印/存 PDF 一片界面外壳、表格被裁 | 无 `@media print` | 见 §5 的 print 块 | 可直接打印成论文散文稿 |
| D2/D3 estimand 写成字面 `Y_K / Δ_probe` | 下划线假下标 | 真 `<sub>`；且 `.dmeta sub{font-size:.86em;line-height:0;vertical-align:-.18em}` 不让下标把 pill 撑高 | 排版正确 |
| record 的 dt/dd 两栏把每个值折成三行 | `grid-template-columns: 112px .62fr` → dd ≈25ch | 把 record 抽出来做整宽三栏规格条（`grid-column:1/-1; repeat(3,minmax(0,1fr))`；dt/dd 上下排） | 值一行放下 |

**原则**：每一处都用数字说话（px、ch、vh、高度差）。提交信息里写「505px → 11px」比「优化了对齐」有用十倍。

---

## 2. 两栏等高 / 对齐的三种配方（可直接抄）

### 2.1 面板两栏高度差：把"规格"抽成整宽横条，把"注释 + 按钮"做成页脚行

症状：左图右文，图列比文列短 505px。做法：把 record 从右列里挪出来，`grid-column:1/-1` 占满两栏；divergence + stage-links 合成 `.stage-foot` 页脚行（也是 1/-1）。

```css
.stage-panel{gap:clamp(26px,2.6vw,38px) clamp(24px,3.6vw,54px)}
.stage-left{min-width:0}
.record{grid-column:1/-1;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));
        gap:0 clamp(20px,2.6vw,40px);border-top:1.6px solid var(--line-strong);border-bottom:1px solid var(--line)}
.record div{display:block;padding:15px 0 17px}
.record dt{display:block;margin-bottom:7px}
.record dd{font-size:17.5px;line-height:1.4}
.stage-foot{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) auto;
            gap:clamp(20px,3vw,44px);align-items:end}
.stage-foot .divergence{margin-top:0;max-width:66ch}
.stage-foot .stage-links{margin-top:0;justify-content:flex-end}
@media (max-width:900px){ .record{grid-template-columns:1fr} .stage-foot{grid-template-columns:1fr} }
```

效果：三块面板高度差 505 → **11 / 16 / 92 px**（验收线：< 100px，最好 < 24px）。

### 2.2 两栏等宽 + 底对齐（引用区）

```css
.cite-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr); align-items:stretch}
.cite-grid > div{display:flex;flex-direction:column;min-width:0}
.cite-note{margin-top:auto;padding-top:14px}     /* 注脚钉底 */
.colophon{display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(20px,2.4vw,34px);flex-grow:1}
.cite-grid .kicker{align-self:flex-start}          /* flex 列会把药丸拉宽 */
.codeblock pre{font-size:11.4px;line-height:1.7;white-space:pre-wrap;overflow-wrap:anywhere}  /* 不再横向滚 */
@media (max-width:640px){ .codeblock{padding-top:48px} }   /* 给右上角 COPY 药丸让位 */
@media (max-width:900px){ .cite-grid{grid-template-columns:1fr} }
```

效果：两栏 523/483 → **503/503**；高度差 252 → **0**。

### 2.3 不要越界（对齐的隐形杀手）

- **负 margin 会让整行漂出去**：目录项原来 `margin:0 -8px; padding:16px 8px`，卡片比容器左右各宽 8px → 改成 `margin:0; padding:16px 0`，回到 130/1310 基线。
- **标签列太窄**：设计行 `.design{grid-template-columns:minmax(0,.56fr) minmax(0,1.44fr)}`（221 → 296px），标题 3–4 行 → 2 行；正文 `p{max-width:70ch}`。
- **折行的"小尾巴"**：分数（如 `12 / 34`）折成两行导致下面 label 错位 → `.st b i{font-size:.5em;white-space:nowrap}` 一行；图例 6+2 → `grid-template-columns:repeat(4,minmax(0,1fr))`（≤820px 变 2 列）。
- **验收**：`getBoundingClientRect()` 量各列 bottom，差 < 24px；文本行宽 36–70ch。

---

## 3. 状态与可逆：每个筛选都要有出口

**症状**（用户报的 bug）：点 "Locate in matrix" 后表格被过滤到一行，此时 "All" 只清 code 滤镜、不清搜索；"Clear" 只存在于空态——有行时**没有出口**。

**修法**：
- `Reset filters` 药丸：`hidden = !(mxState.code || mxState.query)`，一次清 code + query + aria-pressed，复用 `resetMatrix()`（空态的 Clear 也调它）。
- 搜索框自绘 × 清除钮：先隐藏浏览器原生 `input[type=search]::-webkit-search-cancel-button{-webkit-appearance:none;display:none}`，再加 `.mx-clear{position:absolute;right:0;top:50%;…width:22px;height:22px;border-radius:50%}`；`mxClear.hidden = !mxState.query`；点击后 `mxSearch.focus()`。
- 状态栏回显**用户原样输入**（保留大小写）：读 `rawQuery = mxSearch.value.trim()`，别用已被小写化的 `mxState.query`。
- 教训：**空态里的"清除"不算出口**（只有 0 行时才出现）；过滤/高亮/定位/搜索 ≥2 种状态叠加时，必须有一个"总复位"。

**验收**：点 Locate → 只剩 1 行 + Reset 出现 → 点 Reset → 行数回 19、chips 回 All、状态栏清空；输入搜词 → × 出现 → 点 × → 恢复。

---

## 4. 可复现构建：源码入仓 + 一键 build + 不发布 src

1. **别把 `/tmp` 当唯一副本**：把 `build_site.py` 与四个源（head / css / body / js）放进 `repo/site/src/`（`site_head.html` · `site_css.css` · `site_body.html` · `site_js.js`）。
2. `site/src/build_site.py`：`assemble()` 读四源拼成 index → 写 `site/index.html` → 调 `scripts/bind_site_data.py` → 调 `scripts/inline_site_assets.py`；`--check` 在内存里拼好并与 `site/index.html` 字节比较（不一致 → `out of date: run python3 site/src/build_site.py`，exit 1）。
3. `pages.yml`：`cp -R site/. /tmp/ghp/` 后 **`rm -rf /tmp/ghp/src`**（`find /tmp/ghp -name .DS_Store -delete`）；gh-pages 上不出现源码。触发路径 `site/**` 依旧覆盖 src 改动。
4. README 的构建说明改成 `python3 site/src/build_site.py`；资源表里说明"one-command rebuild"。
5. 校验：build 后 `src="assets/` 计数 = 0、`data:image` 数量不变（14）；可把 `--check` 加进 CI 的 Repo checks。
6. 坑：改了 `site/src/*` 忘 build → 线上还是旧页。习惯：**改源 → build → `--check` → 看 diff → 提交**。

---

## 5. 打印与小屏

```css
@media print{
  .site-head,.mnav,#progress,.marquee,.hero-cta,.hero .wires,.hero .glow,.mx-tools,.sens-btns,
  .drawer,.drawer-veil,.lightbox,.skip{display:none!important}
  .reveal{opacity:1!important;transform:none!important;transition:none!important}  /* 否则滚动前打印是空白 */
  .band{padding:22px 0}
  .hero{min-height:0;padding-top:24px}
  .mx-table-shell{max-height:none;overflow:visible;box-shadow:none}                /* 展开滚动表 */
  .dec,.design,.finding,.open-item,.cat-item,.sens{break-inside:avoid}              /* 卡片不跨页 */
  body{font-size:11pt;background:#fff}
  a{text-decoration:none;color:#000}
}
```

验证：`chrome --headless=new --print-to-pdf=/tmp/site.pdf file:///…/site/index.html`（无界面外壳、表格全展开）。小屏细节见 §1 的 560px 规则。

---

## 6. README 要跟着改的三件小事（这次顺带）

- **徽章写一行**：5 枚徽章原来各占一行（首屏被拉到 5 行高）→ 用空格连成一行。
- **导航灯全**：目录行原来只列 7 节，06/07/09/10 到不了 → 补成 10 节（`[06 Open]`、`[07 Catalog]`、`[09 Contributing]`、`[10 License]`，锚点用 GitHub 生成的 `#06--…` 形式）。
- **构建入口**：README 的 Rebuilding 句子里加 `python3 site/src/build_site.py`（见 §4）。

---

## 7. QA 命令（每次前端提交都跑）

```bash
python3 site/src/build_site.py --check            # 源与产物一致
python3 scripts/repo_audit.py . --anonymous --strict   # 23 PASS / 0 FAIL
# 交互冒烟（headless 打开 + 点击后）：JS console error 数为 0
# 截图：1280 全页 + 真 390 iframe 壳；打印：--print-to-pdf
git fetch -q origin gh-pages && git ls-tree -r origin/gh-pages   # 与本地 site/ hash-object 比对
```

- **量锚点**：`document.querySelector('#matrix').getBoundingClientRect().top - document.querySelector('.site-head').getBoundingClientRect().bottom` 应 > 0（实测 96 − 65 = 31）。
- **量两栏高度差**：各列 `getBoundingClientRect().bottom` 相减，目标 < 24px。
- **量行宽**：图注/正文 `max-width` 用 `ch`（36–70ch），别让 caption 掉到 30ch 以下。

---

## 8. 验收清单（10 条）

1. 目录随便点三条：标题没被顶栏盖住（`scroll-margin-top ≥ 顶栏 + 28`）。
2. 所有两栏区块：左右高度差 < 24px；两栏等宽（如引用区）。
3. 没有元素因负 margin / 长行漂出容器（看左右边线是否与其它区块一致）。
4. 每个筛选/定位/搜索都有**可逆出口**（Reset 药丸 + × 清除钮），状态栏回显原样输入。
5. 空态、无结果态、有结果态三种截图各看一次。
6. 小屏 560px：kicker 居中、图注次段隐藏、record 单列。
7. print 模式：无 header/marquee/tools，矩阵全展开，无卡片断页。
8. `build_site.py --check` 通过；`src="assets/` = 0；`data:image` 数不变；gh-pages 上无 `src/`。
9. `repo_audit --anonymous --strict` 23 PASS / 0 FAIL；交互冒烟 0 error。
10. 三次提交各自单独一个主题、且每条 commit message 里有量化前后值。

---

## 9. 好提交长什么样（从这 3 个 commit 里学）

- **按主题拆三个提交**：`9870d02` 阅读精修+可复现构建 → `6676306` 两栏对齐 → `6004c52` 矩阵复位+对齐；每个提交都能单独回滚。
- **第一行写用户可见的收益**（"the table could not be un-filtered"），而不是 "update css"。
- **body 里写数字**：505px→11/16/92px；523/483→503/503；252→0；221→296px；22 个测试/检查全绿。
- **带验证**：每次提交后 `repo_audit --anonymous 23 PASS / 0 FAIL`、交互冒烟 0 error、gh-pages 与本地 blob sha 一致。
