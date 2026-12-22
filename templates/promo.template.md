# 宣发文案模板（接收后使用）

> 所有 `__PLACEHOLDER__` 都从 `paper-brief.md` 与 `docs/constraints.md` 取，不要新造数字。

## 1. X thread（5–7 条，链接放自回复）

```
1/ __HOOK_QUESTION__
   New survey: __FULL_TITLE__ (__VENUE__).
   __TEASER_IMAGE_OR_GIF__

2/ We audit __N1__ __UNIT1__ and synthesize __N2__ __UNIT2__ from __N3__ __UNIT3__.

3/ The framework has three parts: __P1__ · __P2__ · __P3__.

4/ Example 1 — __EXAMPLE_1_ONE_LINER__

5/ Example 2 — __EXAMPLE_2_ONE_LINER__

6/ Example 3 — __EXAMPLE_3_ONE_LINER__
   What remains unresolved: __OPEN_CLAIM__.

7/ Paper: __ARXIV__ · Code & data: __REPO__ · Website: __SITE__
   Thanks to __COLLABORATORS__
```
（链接放第 1 条的回复里；hashtag 0–1 个；首条配主视觉/GIF。）

## 2. 被学术博主转发后的引用回复

> Thanks @__HANDLE__ for sharing our work! All code, data and the interactive evidence matrix are open. The core claim of our work is __ONE_SENTENCE_CLAIM__. HF paper: __HF_LINK__

## 3. HF Daily Papers 提交笔记

- 认领作者 → `huggingface.co/papers/submit` 填 arXiv ID → 上传首帧视频/GIF（15–30s，主视觉动效或矩阵交互录屏）→ 开评论区帖子（"Ask us anything about the evidence coding / matrix"）→ 模型/数据/Space README 写 arXiv URL。
- 不要请人互投。

## 4. 公众号投稿邮件（≤150 字）

```
主题：【投稿】__TITLE__（__AFFILIATION_OR_ANONYMOUS__）
编辑老师好：
附上综述解读稿（约 __3000__ 字 + __2__ 张图）。核心问题：__ONE_LINER__
主要发现：__THREE_FINDINGS__
论文与项目链接：__LINKS__
是否首发：__是/否__　投稿人：__NAME__
```

## 5. 小红书 4 张图文卡

1. 封面：大字「__7–12字钩子__」+ 主视觉；副标「__N1__ __UNIT1__ · __N2__ __UNIT2__ · __N3__ __UNIT3__」
2. 概念卡：三支柱各一句白话 + 图标
3. 反直觉卡：矩阵中最反直觉的一格（如 __EXAMPLE_CELL__）
4. 收藏卡：「仓库 + 交互矩阵已公开」+ 一句"哪类比较其实没人做过"

## 6. 知乎长文提纲

1. 为什么写这篇综述：现有综述回答了什么、没回答什么
2. 方法：怎么筛选 __N1__ 份工作；怎么做编码；关键概念怎么定义
3. 三个反直觉结论（__FINDING_1__ / __FINDING_2__ / __FINDING_3__）
4. 哪些结论我们不敢下（未决清单）
5. 如果你要做实验：哪几类评估设计最值得补
6. 链接与致谢
