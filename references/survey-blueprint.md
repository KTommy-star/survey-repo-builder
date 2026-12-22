# 综述仓库落地蓝图（通用模板）

> 这是 `runbook.md` 的配套速查：把一份综述稿件变成「README + 项目主页 + 证据数据层」的落地清单。所有值都从你的 `main.tex` 填写，不要照抄示例。

## 1. 先钉死事实源

- 文件：`paper/main.tex`（写明路径与版本；如用 Overleaf，记录 commit）。
- 标题、摘要口径、章节结构、图注：直接从稿件抽取，别手抄。
- 关键数字：用 `paper_brief.py` 提取宏，或从摘要/表中逐项核对；每个数字只维护一份。
- 诚实声明：照抄论文里的 evidence status / limitations 原句。

## 2. 定位卡（占位符）

| 项 | 值 |
| --- | --- |
| 仓库名 | `<lowercase-hyphenated-name>` |
| 全名 | `<Full Title>` |
| One-liner | `<一句话问题或主张，≤120 字符>` |
| Tagline | `<一句话说明它是什么>` |
| 三个数字 | `<N1> <unit1> · <N2> <unit2> · <N3> <unit3>` |
| 三根支柱 | `<Pillar 1> · <Pillar 2> · <Pillar 3>` |
| Topics | `<field terms>, <method terms>, <object terms>, survey, evidence-synthesis` |

## 3. 仓库结构

```
<repo-name>/
├── README.md · LICENSE · CITATION.cff · CONTRIBUTING.md
├── docs/{constraints.md, asset-provenance.md, data-dictionary.md, paper-brief.md}
├── assets/{figures/, teaser/, logo/}
├── site/{index.html, data/{matrix.json, blocks.json}}
├── scripts/{extract_matrix.py, generate_readme.py, paper_brief.py, repo_audit.py, check_links.py}
└── .github/{workflows/, ISSUE_TEMPLATE/}
```

## 4. README 首屏草稿

```markdown
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/logo-dark.svg">
    <img src="assets/logo/logo.svg" width="520" alt="<Short title>">
  </picture>

  # <Short title>

  **<One-liner>**
  *<Tagline>*

  [![Status](https://img.shields.io/badge/status-manuscript%20under%20review-yellow?style=flat-square)](#)
  [![<N1>](https://img.shields.io/badge/<unit1>-<N1>-2f6feb?style=flat-square)](#evidence-at-a-glance)
  [![Website](https://img.shields.io/badge/website-open-1f883d?style=flat-square)](<WEBSITE>)

  [Overview](#overview) · [Framework](#framework) · [Evidence](#evidence-at-a-glance) · [Cite](#citation) · [Contribute](#contributing)
</div>

![Teaser](assets/teaser/teaser.svg)

> **TL;DR** — <2–3 句：问题、对象、范围、核心发现；数字带口径。>
```

## 5. 证据矩阵数据抽取

`extract_matrix.py` 的输入约定（按你的稿件格式调整，必要时改脚本）：

- 矩阵块：`\newcommand{\EvidenceMatrixRows}{ ... }`，每行 `Name~\cite{key} & \hyperlink{cell-key-col-CODE}{CODE} & ... \\`。
- 附录见证：`\section{Primary Witnesses for the Evidence Matrix}`，每段 `\hypertarget{cell-key-col-CODE}{\textbf{Label.}} Description \href{URL}{Locator} [\textsf{mech-id}].`
- 校验：行数、列数、每个 `\hyperlink` 都能在附录找到对应 `\hypertarget`；`--check` 进 CI。

输出 JSON schema（按实际列替换 `dim1..dim7`）：

```json
{
  "schema_version": 1,
  "generated_from": "main.tex",
  "columns": ["dim1", "dim2", "dim3"],
  "reports": [{
    "key": "item01",
    "name": "Example Method",
    "cells": {
      "dim1": [{"code": "A", "label": "Label.", "desc": "One-sentence description.", "locator": "App. B.1", "url": "https://example.org/paper"}]
    }
  }]
}
```

## 6. 网站 section 骨架

Hero（logo/title/tagline/authors/buttons/teaser/metrics）→ TL;DR + 诚实声明 → 框架（三卡 + 图）→ Worked examples → Evidence matrix（交互）→ 结论与敏感性 → 设计/缺口 → What remains unresolved → Catalog → Cite / Contribute / Footer。

## 7. 里程碑（按项目替换）

| 阶段 | 交付 | 判据 |
| --- | --- | --- |
| M0 | `constraints.md`、`asset-provenance.md`、数字账本 | 数字与 `main.tex` 一致 |
| M1 | README 首屏 + LICENSE + CITATION.cff + CONTRIBUTING + Issue 模板 | `repo_audit.py --anonymous` 0 FAIL |
| M2 | Logo、teaser、social preview | 手机 3 秒读懂主题；暗色可读 |
| M3 | `site/index.html`（静态矩阵） | 移动端/暗色/OG 通过 |
| M4 | 矩阵抽取 + 交互矩阵 | 每格可溯源；深链可用 |
| M5 | scripts + CI + Pages 上线 | CI 绿、线上一致 |
| M6 | 接收后实名切换 | 匿名痕迹 0 |
| M7 | 宣发物料 | 按 `promotion.md` 执行 |

## 8. Teaser 方向

- A 三岔路口：一个共同起点分三条轨道，标签卡后贴。
- B 递归/层级树：同节点分叉，用颜色区分三种状态。
- C 信息图：把论文最核心的流程图重绘成编辑插画。
- 统一要求：左 1/3 留白给标题；标签 ≤6 个、每个 ≤4 词；文字后贴，不让生图模型写长句。
