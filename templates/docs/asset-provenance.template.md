# Asset provenance — `__REPO_NAME__`

> One row per visual/text asset. If you cannot fill "Source / licence", do not publish the asset.

| File | Type | Source / tool | Prompt / original URL | Licence | Used in | Checked |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/logo/logo.svg` | vector logo | self-drawn / __TOOL__ | — | original | README, site | ☐ |
| `assets/logo/logo-dark.svg` | dark logo | derived | — | original | README `<picture>` | ☐ |
| `assets/teaser/teaser.svg` | teaser | AI frame + manual typography | `prompts/teaser.txt` | original | README, hero | ☐ |
| `assets/teaser/social-preview-1280x640.png` | social card | crop of teaser | — | original | GitHub settings, `og:image` | ☐ |
| `assets/figures/fig01.*` | paper figure | manuscript `fig:…` | — | as paper | site §… | ☐ |
| `assets/screenshots/…` | screenshot | third-party site | URL | fair use / cite | — | ☐ |

## Teaser generation record

- Tool & version: `__TOOL__`
- Prompt file: `prompts/teaser.txt`
- Candidate frames kept: `prompts/candidates/` (2–3); chosen: `__FILE__`
- Typography added in: `__FIGMA_PPT_HTML__`; exported via `__METHOD__`
- QA: text legible at 390px width ☐ · no garbled text ☐ · no watermark ☐ · labels match manuscript terms ☐

## Third-party assets

| Asset | Author / owner | Licence | Attribution shown where |
| --- | --- | --- | --- |
| `__ASSET__` | `__OWNER__` | `__LICENCE__` | README footer / figure caption |


## v2.9 分轨提示（证据层 vs 编辑层）

- **L0 证据图**（`assets/figures/`）：本表登记来源/许可，同时在 `docs/figure-integrity.md` 登记源文件、导出文件、哈希与完整性核对；默认只做忠实导出。
- **L1/L2 自绘 SVG**（`assets/editorial/`）：本表来源写 `original / <generator>`，登记生成脚本路径与字体许可；与 L0 不同目录、不同名。重绘示意图必须标 `Schematic · adapted from Fig. __ / §__` 并经作者核对。
- **AI 生成图**：只能用于 L2 编辑层氛围/封面，保留 prompt 与候选记录；绝不替论文原图、结果图或实验证据。
