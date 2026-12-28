# survey-repo-builder 项目主页

静态站，部署在 GitHub Pages：<https://ktommy-star.github.io/survey-repo-builder/>

## 形态

- 主页保留内嵌样式与交互，插画从同源 art/ 目录按主题和视口加载。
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

## 浏览器工具

[在线使用](https://ktommy-star.github.io/survey-repo-builder/tool/)

导入 PDF、TeX、BibTeX 或表格后，请核对摘要、证据和授权。匿名模式会排除作者、图片和外链，文字中的身份提示仍需复查。预览运行在独立的沙箱内。

文件在浏览器中处理。页面和运行依赖由本站提供。工具源码在 `tool/`，构建脚本按锁文件生成 `tool/vendor/` 和组件许可。建议用 Node.js 24，从仓库根目录运行。

## 构建

```bash
npm ci --prefix site/src --ignore-scripts
npm run build --prefix site/src
node --test site/src/tool.test.mjs
python3 site/src/build_site.py            # 写入 site/index.html
python3 site/src/build_site.py --check    # 校验产物与源一致
python3 site/src/make_og.py               # 重新导出 site/og-cover.png（需 rsvg-convert）
```

构建脚本从项目的原始素材生成同源插画和主页。请在修改页面源文件后重新生成。

## 部署

`.github/workflows/pages.yml` 在 `site/**` 变更时把 `site/`（去掉 `src/` 与 `README.md`）推到 `gh-pages` 分支；GitHub Pages 以该分支根目录发布。
