# Style brief — `__REPO_NAME__` (v2.9.1 · V2 only)

> **Only fill this when choosing a new visual direction (tier V2).** One page.
> If the task keeps an existing / user-specified direction (V1) or only ingests paper figures (V0), **skip this file** and state the tier in the delivery note.
> The style IDs come from `references/style-library.md` — read the family table + selection matrix first, narrow to 1–3 families and shortlist three candidates; do not walk all 140 entries.
> The production workflow is `references/illustration-playbook.md`.
> Keep the evidence layer untouched: this brief is about **adding** editorial clarity, not restyling paper figures.

## 1. Paper & readers

- Title / venue / year: `__TITLE__` · `__VENUE__` · `__YEAR__`
- One-sentence claim (from the manuscript, no new claims): `__CLAIM__`
- Primary readers & their jobs (rank 2–3): `__JOB_1__` · `__JOB_2__` · `__JOB_3__`
- Occasion & constraints: `__VENUE_CULTURE__` · anonymous? `__YES/NO__` · dark mode needed? `__YES/NO__`

## 2. Evidence layer (L0) — must stay intact

| ID | Source (file, page, Fig./Tab.) | Export plan | Never change | Placement |
| --- | --- | --- | --- | --- |
| `fig01` | `main.tex` / p.`__` / Fig. `__` | 300dpi PNG + WebP 2000 / site 1800 | axes, legend, colors, labels, crop = `__` | README §`__`, site §`__` |
| `fig02` | `__` | direct export | `__` | `__` |
| `tab01` | `__` | generated from data layer | numbers, units, denominators | `__` |

- Are any original figures being re-drawn? `No` (default) / `Schematic only` (list + author check):
- Evidence dark-mode treatment: light paper card `#FFFDF8`, never invert. Owner: `__`
- Content inventory diff saved at: `__` (see playbook §2.5)

## 3. Style decision

| Role | Style ID + name | Why this paper (evidence, not taste) | Rejected alternative & why |
| --- | --- | --- | --- |
| Primary (structure) | `__` | `__` | `__` |
| Contrast (editorial accent) | `__` | `__` | `__` |
| Semantic colors (optional) | `__` | `__` | `__` |

- 去惯性测试：遮住标题，这套视觉会像「上一套熟面孔」吗？`__`（若是，回候选矩阵重选）
- Style reference(s) consulted (not copied): `__`

## 4. Art direction

- One-sentence direction: `__` (who/what/action/metaphor; no "premium modern")
- 3 must-keep content blocks: `__` · `__` · `__`
- One signature moment only: `__`

## 5. Tokens

| Token | Light | Dark | Used for |
| --- | --- | --- | --- |
| paper / card | `#__` | `#__` | page or hero card |
| ink | `#__` | `#__` | outline, display type |
| detail | `#__` | `#__` | inner pencil lines on paper |
| accent A / B / C | `#__` | `#__` | semantic emphasis (max 3) |
| muted | `#__` | `#__` | captions, metadata |

- Stroke: outline `__`px round join/cap · inner `__`px · corner radius `__`px · spacing step `__`
- Display font / text font / mono: `__` / `__` / `__` (licenses: `__`)
- Outline policy: all SVG text converted to paths (`0 <text>`, `0 font-family`) ☐ or live HTML text ☐

## 6. Editorial system (L1 / L2)

- Recurring motif / character (only if it serves the paper): `__`
- Props (must map to a real workflow step): `__`
- Continuity device (thread, route, ribbon, timeline): `__`
- Palette limits: `__` colors + paper/ink; no gradients unless `__`

| Slot | Narrative beat | Objects / action | Assets (light/dark) | Motion (site only) |
| --- | --- | --- | --- | --- |
| README hero | `__` | `__` | `assets/editorial/__` | static |
| Section opener | `__` | `__` | `__` | `__` |
| Process / rules | `__` | `__` | `__` | `__` |
| Closing / install | `__` | `__` | `__` | `__` |

- README frequency cap: 1 illustration per `__` content blocks; total editorial weight ≤ `__` KB
- Site reuse: same tokens + motifs; inline SVG for animation; evidence figures stay `<figure class="evidence-figure">`

## 7. Motion spec (site only)

- Allowed to move: `__` (editorial layer + UI feedback only)
- Durations: draw `__`s · float `__`s · reveal `__`ms · stagger `__`ms
- Pause control: `__` (>5s loops must pause) · `prefers-reduced-motion`: all static
- Never animate: evidence figures, result tables, measured numbers, reading columns

## 8. Acceptance

- [ ] Before/after inventory diff: no facts, links, captions, code, tables, BibTeX, licence lost
- [ ] Evidence manifest complete; dark mode uses light paper card; no inversion; no re-drawn result plots
- [ ] `0 <text>` / `0 font-family` / 0 external image/script/font in external SVGs; unique IDs; deterministic rebuild
- [ ] (V2 only) primary + contrast IDs recorded after shortlisting three candidates; (V0/V1) tier stated in the delivery note instead of a brief; nothing borrowed without licence / credit
- [ ] Real GitHub (or site) light + dark screenshot; 390px true viewport; no horizontal overflow; anchors work
- [ ] README/SKILL/hero counts & version consistent; alt text reviewed
- [ ] Site: pause + reduced-motion tested; keyboard focus visible; no CLS from missing dimensions
- [ ] Signed off by: `__` · date: `__`
