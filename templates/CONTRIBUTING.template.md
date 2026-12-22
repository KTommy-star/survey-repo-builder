# Contributing to __REPO_NAME__

Thanks for helping improve this companion repository for **_TITLE_**.

## What belongs here

- **Corrections** to a claim, number, citation, figure caption, or link — include the section / table / figure / page and, when possible, the exact source passage.
- **Missing primary sources** that change or challenge a claim in the survey — one entry per PR, with a canonical link (arXiv `abs/`, DOI, OpenReview, or official proceedings).
- **Typos and broken links** — small PRs are welcome.

Out of scope: promotional links, unverifiable claims, and works whose only overlap is a shared keyword.

## Entry format

Match the surrounding entries exactly:

```markdown
| **Venue Year** | Title | Pillar | [[paper](URL)] [[code](URL)] |
```

- Prefer canonical paper pages; label preprints as `arXiv Year` unless a venue is verified.
- One work per row; keep chronological order inside each section.
- Update any affected totals and generated blocks (`<!-- BEGIN … -->`) by running the generation script; do not hand-edit generated blocks.

## Pull request checklist

- [ ] The change is backed by a primary source and stays within the survey's claims.
- [ ] Entry follows the existing format and sits in the right section.
- [ ] Local links/anchors and images resolve; `python3 scripts/repo_audit.py .` passes.
- [ ] Generated counts/catalog are in sync (`--check` passes in CI).
- [ ] No author-identifying information added while the manuscript is under anonymous review.

## Review

We aim to reply to every issue and PR within 72 hours. By contributing you agree that your contribution is released under the repository licence.
