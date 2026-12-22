# Figure integrity register — `__REPO_NAME__`

> Paper figures, tables, videos and 3D renders are the **evidence layer (L0)**.
> Default operation is **untouched, faithful export**. Any re-drawn diagram is a non-evidence *schematic* and must be labelled.
> Used with `references/illustration-playbook.md` §2.

## 1. Evidence manifest

| ID | Source (file, page, Fig./Tab.) | Export file(s) | Operation | SHA-256 source → export | Integrity checks | Caption / alt | Placement | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `fig01` | `main.tex` p.`__` · Fig. `__` | `assets/figures/fig01-__` (`.png` 300dpi + `.webp` 2000 / site 1800) | direct export · pad/crop bbox = `__` | `__` → `__` | axes ☐ legend ☐ labels ☐ units ☐ colors unchanged ☐ | `__` | README §`__` · site §`__` | verified |
| `fig02` | `__` | `__` | `__` | `__` | `__` | `__` | `__` | verified / pending |
| `fig03` | `__` | `assets/figures/fig03-__` | crop empty margin only | `__` | aspect preserved ☐ no label cut ☐ | `__` | `__` | verified |
| `video01` | `__` | `assets/figures/video01-__` (+ poster) | transcode only | `__` | fps/resolution/colors ☐ no trimmed claim ☐ | `__` | `__` | verified |
| `schematic01` | redrawn from Fig. `__` / §`__` | `assets/editorial/schematic01-__` | **schematic (non-evidence)** | — | author checked modules/arrows/terms ☐ | `__` | method section only | schematic |

Status values: `verified` (faithful evidence) · `pending` · `schematic` (redrawn, non-evidence, labelled) · `retired`.

## 2. Integrity rules (tick before publishing)

- [ ] No recolouring, filters, AI upscaling / generative restyle, or stylistic redraw of evidence figures.
- [ ] Crops remove empty margins only; sub-panel labels, axes, legends, error bars, significance marks and scale bars are intact.
- [ ] Export preserves aspect ratio; PNG 300dpi kept for zoom; WebP only for inline display; full-size link kept.
- [ ] Dark mode shows evidence figures on a **light paper card** (`#FFFDF8`), never inverted; caption remains readable.
- [ ] Results plots / heatmaps / qualitative comparisons are **never** replaced by icons, illustrations or generated images.
- [ ] Any re-drawn method schematic is labelled `Schematic · adapted from Fig. __ / §__`, linked to the original, and not placed in Results.
- [ ] Privacy: EXIF/metadata stripped, identities/affiliations masked for anonymous review; filenames contain no author identifiers or `@`.
- [ ] Every figure has a descriptive alt (`type + subject + takeaway`) and a caption preserving the manuscript's claim ceiling.
- [ ] `docs/asset-provenance.md` records licence/source for every L0 file; L2 editorial files live under `assets/editorial/` and never share names.

## 3. Commands

```bash
# hash source & export (repeat per row)
shasum -a 256 <source.pdf> assets/figures/<export>.png assets/figures/<export>.webp

# faithful export helper (vector PDF -> 300dpi PNG + WebP)
python3 scripts/export_figures.py <pdf_dir> <out_dir> --map "01=fig01-overview,02=fig02-results"

# quick evidence vs editorial separation check
find assets -maxdepth 2 -type f | grep -E 'figures/|editorial/' | sort
```

## 4. Sign-off

- Evidence layer checked by: `__` · date: `__`
- Schematic (if any) checked by paper author: `__` · date: `__`
- Notes / open issues: `__`
