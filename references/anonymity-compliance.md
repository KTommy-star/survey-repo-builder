# 匿名、许可与事实纪律

## 1. 匿名审稿期红线（稿件为 Anonymous Author(s) 时）

**不得出现**：作者姓名 / 缩写 / 单位 / 实验室 / 邮箱 / 个人主页 / GitHub 用户名（真实身份）/ 微信 / ORCID / 致谢 / 资助号 / "our previous work" 式自引暴露 / "accepted / to appear" / 会议或期刊名（除非公开政策允许）/ 文件名里的姓名 / 图片 EXIF 里的设备或作者信息。

**可以出现**：论文标题、摘要口径、匿名 PDF（若期刊允许）、数据与代码（确认不与匿名政策冲突）、GitHub Issues 反馈、`Anonymous Author(s)` 的 `CITATION.cff` 占位。

**占位写法**：

```cff
cff-version: 1.2.0
message: "If you use this software, please cite it as below."
title: "<Full Title>"
authors:
  - name: "Anonymous Author(s)"
version: 0.1.0
date-released: "YYYY-MM-DD"
```

**发布前扫描（必须跑）**：

```bash
# 1) 真实身份关键词（按实际填写）
grep -rniE "yourname|yourname|youruni|@[a-z0-9.-]+\.(edu|cn|com)" README.md docs site assets 2>/dev/null
# 2) 接收/夸大词
grep -rniE "accepted|to appear|published at|camera-ready|our (previous|prior) work" README.md site 2>/dev/null
# 3) 未完成占位
grep -rniE "TODO|TBD|XXX|lorem|placeholder|coming soon" README.md site 2>/dev/null
# 4) 图片 EXIF
for f in $(find assets site -type f \( -name "*.png" -o -name "*.jpg" -o -name "*.jpeg" \)); do
  mdls -name kMDItemAuthors -name kMDItemCreator "$f" 2>/dev/null | grep -v "(null)" && echo "  ^ $f"
done
# 5) git 提交作者（推送前设匿名 identity 或使用 org 账号）
git log --format="%an <%ae>" | sort -u
```

> 提示：PDF 元数据（`\author`、hyperref `pdfauthor`、`pdfinfo`）可用 `exiftool -a file.pdf` 查看；LaTeX 编译时 `\hypersetup{pdfauthor={},pdftitle={...}}`。

## 2. 接收后切换清单

- [ ] README：作者/单位/致谢/个人链接；徽章加 `arXiv` / `Venue` / `HF Paper` / `X`
- [ ] `CITATION.cff` 更新真名、ORCID、日期、版本
- [ ] `site/index.html`：`citation_author` × N、`citation_publication_date`、`citation_conference_title`/`citation_doi`；作者区链接
- [ ] `docs/` 换终版 PDF；文件名去掉 "anonymous"
- [ ] git 历史无敏感内容（必要时重新初始化仓库推送干净历史）
- [ ] 个人主页/实验室页挂 News；X/公众号按 `promotion.md` 执行

## 3. 许可选择

| 对象 | 建议 | 备注 |
| --- | --- | --- |
| 代码 / 脚本 | MIT | 最省事 |
| 数据（JSON） | CC BY 4.0 | 要求署名 |
| 文本（README/网站文案） | CC BY 4.0 或 "© authors, all rights reserved until publication" | 按出版社政策（ACM 作者可自存档，但需核对） |
| 图（论文 Figure） | 随论文版权；仓库注明出处 | 第三方素材另议 |
| 字体 | 只用开源/可商用（Google Sans 需核对许可；Noto Sans / Inter / 系统字体稳妥） | 记录到 provenance |

## 4. 事实纪律（口径检查表）

- 每个数字能指回 `main.tex` 的节/表/宏。
- 论文说 "editorial checks / unresolved / remains open"，页面也照写；不把 "editorial" 升级为 "verified"。
- 不写 "first / only / state-of-the-art" 除非论文原句有。
- 图注只描述图上有的东西；图号与正文一致。
- 目录/新闻里的时间线要真实：写过的"被报道"必须有链接或截图存档。
- 任何"预告"（coming soon）必须给日期或删除。

---

## 5. 实战踩坑（v2.5）

1. **文件名撞邮箱正则**：`teaser@2x.png` 被 `repo_audit` 的 `email_re` 判成邮箱（FAIL）→ 命名避免 `@`（`teaser-2x.png`）；同理避免 `xxx@yyy.png` 形态。
2. **文档里逐字列禁用词**：`docs/constraints.md` 的 "Forbidden phrasings: accepted, to appear, published at…" 会触发 `--anonymous` WARN → 改写成"任何发表状态或 venue 声明 / 不写 first、only、state-of-the-art（这类词本身不逐字列出时改用自然语言描述）"。
3. **占位 Initial commit 带真名**：GitHub 建库时网页端生成的 "Initial commit" 作者是个人真名 —— 用 `git init -b main` + `Anonymous Author(s) <anonymous@users.noreply.github.com>` 重建历史后 `git push --force origin main`（并在交付说明里写明改写过历史）。
4. **字体/素材不落库**：`build/fonts/*.ttf`（OFL）只用于转轮廓，不入仓库；provenance 写明"仅 SVG 轮廓/PNG，不再分发字体文件"。
5. **代码快照匿名扫描**：`code/` 入库前 grep `guest5|10\.120\.|/Users/|/home/|@.*\.(edu|cn|com)|password|token|ssh `（实验代码常带服务器地址/内网 IP）；`code/README.md` 不写集群路径。
6. **截图/图片**：自绘 PNG 用 Chrome/PIL 生成，无 EXIF；`paper/figures/*.pdf` 来自稿件、无作者元数据。
7. 匿名期 release 不放 PDF；`CITATION.cff` 占位 `Anonymous Author(s)`；接受后再做 `promotion.md` 的去匿名清单。

## 6. 语言版本清理（v2.6）

- 双语版是维护负担、也是信息泄露面（中文稿常带人名/机构）。**先问用户要单语还是双语**；若做双语，把 `ZH` 字典 / 切换按钮 / 检测做成可整块删除，不要去动正文 DOM 结构。
- 用户说“删掉中文”时：删 `README.zh-CN.md`、README 的 `**English** · [简体中文]` 行、站点 `.lang` / `ZH` / `ZH_MULTI` / `EN_HTML` / `applyStaticLang` / 语言检测（`?lang=`、`localStorage`、`navigator.language`）/ `html[lang="zh-CN"]` CSS / CJK 字体 fallback / `docs/screenshots/hero-zh.png`，再重拍 `hero.png`；**顺手清理 `docs/` 里的中文文件名**（如 `figure-notes.txt`）。
- 全仓 CJK 扫描（`.git` 跳过）：`python3 -c "import re,os;[print(p) for r,d,fs in os.walk('.') if '.git' not in r for f in fs for p in [os.path.join(r,f)] if os.path.getsize(p)<4_000_000 and re.search(r'[一-鿿]', open(p,'rb').read().decode('utf-8','ignore'))]"` → 0。
- 不要删用户的个人中文笔记/学习档案（除非点名），并告知一句。
