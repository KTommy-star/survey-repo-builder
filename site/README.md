# survey-repo-builder 项目主页

单文件静态站，部署在 GitHub Pages：<https://ktommy-star.github.io/survey-repo-builder/>

## 形态

- `index.html` — 唯一产物：CSS、JS、7 组插画（浅 / 深）与 favicon 全部内联，运行时不请求任何外部资源，只保留指向 GitHub 的链接。
- `og-cover.png` — 1280 × 640 社交分享卡（`og:image` / `twitter:image`），由深色 banner 居中放在深色页面底上导出。
- `src/` — 构建源：`style.css`、`body.html`、`app.js`、`build_site.py`、`make_og.py`（不随站点发布）。

## 页面内容

| 区块 | 内容 |
| --- | --- |
| 顶栏 | 品牌标（Tomphie 字标对）、页内导航、动效开关、主题切换（自动 / 浅色 / 深色）、GitHub 入口 |
| Hero | README 同款 banner（浅 / 深成对）+ 一句话 + 3 个按钮 + 3 个关键数字（16 份手册 / 13 个脚本 / 9 套模板） |
| `01` 工坊 | atelier 插画 + 适合 / 不适合 + 视觉档位选择器（V0 仅证据层 / V1 沿用既有或指定方向 / V2 新选方向） |
| `02` 流水线 | pipeline 插画 + 五站工位卡（01–05）+ 贯穿全流程的数据层流 + 三条版本要点（v2.9 / v2.9.1 / v2.9.2） |
| `03` 铁律 | rules 插画 + 七条铁律卡 + 五组硬规则（排版与强调 / 像标工程 / 写作与学术口吻 / 返工与前端精修 / 风格与图像） |
| `04` 工具箱 | toolkit 插画 + 三个可切换面板：16 份手册 / 13 个脚本 / 9 套模板 |
| `05` 安装 | start 插画 + 安装与自检代码卡（可复制）、依赖 chips、七条自然语言触发示例（可复制） |
| `06` 版本 | v2.9.2 → v2.2 十条版本记录 |
| `07` 许可与引用 | License / Citation / Issues 三张等高卡 |
| 页脚 | Tomphie 字标对、链接与许可说明 |

## 交互与无障碍

- 主题：`自动 → 浅色 → 深色` 循环，写入 `localStorage['srb-theme']`；无 JS 时按 `prefers-color-scheme` 显示。
- 动效：2px 顶部滚动进度线、卡片错峰 reveal（10px / 0.5s，最多 4 级延迟）、hover 轻抬、导航 scrollspy；顶栏「动效」按钮可暂停，`prefers-reduced-motion: reduce` 全静态且内容可见。
- 工具箱面板无 JS 时三栏全部展开；有 JS 时按 `aria-pressed` 切换并隐藏非当前面板。视觉档位选择器用 `aria-live` 更新面板。
- 菜单锚点 `scroll-margin-top: 96px` 不被 66 px 粘性顶栏遮挡；`skip link`、`aria-pressed`、键盘可达的关注样式。
- 390 px 真视口 `scrollWidth = 390`，无横向溢出；窄屏 Hero 显示可见的 H1（桌面端由 banner 承担标题）；打印隐藏顶栏、按钮并展开全部面板。

## 构建

```bash
python3 site/src/build_site.py            # 写入 site/index.html
python3 site/src/build_site.py --check    # 校验产物与源一致
python3 site/src/make_og.py               # 重新导出 site/og-cover.png（需 rsvg-convert）
```

`body.html` 用 `{{ART:hero}}` / `{{ART:atelier}}` / `{{ART:pipeline}}` / `{{ART:rules}}` / `{{ART:toolkit}}` / `{{ART:start}}` / `{{ART:logo}}` / `{{ART:mark}}` 占位，构建时从 `assets/` 读入浅 / 深 SVG 并内联。改了 `assets/src/` 的插画后依次运行 `python3 assets/src/build_art.py` 与 `python3 site/src/build_site.py`。

## 部署

`.github/workflows/pages.yml` 在 `site/**` 变更时把 `site/`（去掉 `src/` 与 `README.md`）推到 `gh-pages` 分支；GitHub Pages 以该分支根目录发布。
