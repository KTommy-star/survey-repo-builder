# README art · The Repo Atelier

> Style library note: this atelier is one worked case from the 140-style library in `references/style-library.md` (entry `C12`). The library is an optional menu: only a task that needs a new visual direction (V2) shortlists three candidates from the family table + selection matrix; otherwise keep the existing / user-specified direction (V1) or stay evidence-only (V0).

The README is illustrated by one small fictional atelier: a paper-crane couturier in round glasses, a beret, a cornflower scarf and little green boots, turning manuscripts into well-tailored repositories. Everything here was drawn for this README as SVG geometry; none of it is a paper figure or a stock illustration.

All pairs are theme-aware. In `README.md` they are swapped with `<picture>` + `prefers-color-scheme`, so GitHub picks the light or dark version.

| Pair | Role | Canvas | Background |
| --- | --- | --- | --- |
| `banner.svg` / `banner-dark.svg` | Masthead: title, tagline, 16 / 13 / 9 inventory, crane | 1200 × 312 | Framed card (cream in light, ink in dark) |
| `atelier.svg` / `atelier-dark.svg` | The Atelier: manuscript on an easel, sewing table, patchwork site window | 1200 × 410 | Transparent |
| `pipeline.svg` / `pipeline-dark.svg` | Five numbered stations, linked by one stitched thread | 1200 × 408 | Transparent |
| `rules.svg` / `rules-dark.svg` | Seven swing tags on a brass atelier rack, one pictogram each | 1200 × 378 | Transparent |
| `toolkit.svg` / `toolkit-dark.svg` | Flat-lay: open handbook, ticker checklist, page blueprints, spools, quill | 1200 × 384 | Transparent |
| `start.svg` / `start-dark.svg` | Send-off: waving crane, looping thread, paper plane, terminal card | 1000 × 264 | Transparent |
| `tomphie.png` / `tomphie-dark.png` | Tomphie signature lockup + paper-crane atelier mascot | 780 × 336 | Transparent |
| `tomphie-icon.png` / `tomphie-icon-dark.png` | Tomphie monogram icon (T + o + speed dashes) | 480 × 480 | Transparent |

The two **Tomphie** brand lockups are **raster PNG exports only** (vector sources are not included); they show the owner's signature lockup in the atelier palette: the T bar and i-dot take coral, the letters stay ink, and the three speed dashes take olive / saffron / periwinkle. A small paper-crane atelier mascot and a few editorial sparkles sit beside the signature. The PNGs are pre-rendered and committed on a transparent canvas; the vector sources and their generator are not included in this repository.

## Palette

| Token | Light | Dark | Used for |
| --- | --- | --- | --- |
| cream / card | `#FFF8E8` | `#121B2D` | Hero card, paper warmth |
| ink | `#172444` | `#F3E6CE` | Silhouettes, display type |
| paper | `#FFFCF4` | `#F7ECD7` | Manuscripts, windows, cards |
| olive | `#3F8068` | `#79C2A5` | Machine, book cover, 01 / 07 tags |
| coral | `#F09B82` | `#F39C83` | Scarf tails, seal, accents |
| saffron | `#E9AD4F` | `#F2BD62` | Wings, brass, thread |
| periwinkle | `#AFC2E2` | `#9DB4E0` | Scarf, table, 03 / 06 tags |
| butter | `#F6DFA2` | `#EFD28D` | 04 tags, highlights |

The cream, navy, ochre, green and slate family is shared with the reference masthead. Accents are deliberately limited: coral for motion and thread, olive for craft and approval, periwinkle for the scarf and web surfaces.

## Illustration rules

- **No plates; transparent canvas always (v2.9.2).** Every generated asset — banner included — sits on a transparent canvas: alpha 0 at the corners/edges and no full-canvas opaque background rect. Cards/panels are inset (the masthead is an inset rounded card inside an 8px transparent margin), and scenes use broken ground strokes instead of a background panel, so everything continues the page background in both themes.
- **Outlined type only.** All lettering is converted to paths: no `<text>` nodes, no `font-family`, no external requests. The hero uses Fraunces Display + Italic and Inter; the terminal ticker uses JetBrains Mono. All three are SIL OFL 1.1.
- **One ink line.** Silhouettes use a single 2.6–3.4 px rounded stroke; inner pencil marks stay on `#172444` so paper stays legible in dark mode after the outlines invert to cream.
- **One recurring character.** The crane changes wings, head tilt and props, but keeps its round glasses, beret, scarf and boots so the five scenes read as one collection.
- **Counts stay in sync.** Inventory values (16 / 13 / 9, v2.9) appear only in `banner*.svg`, `README.md` and the repository itself; the five scene pairs carry no hard-coded counts.

## Regenerate

The generator is pure Python + `fontTools`. Font binaries are not committed; place these files in `assets/src/fonts/` (or pass `--fonts <dir>`):

```text
Fraunces-Display.ttf
Fraunces-Display-Italic.ttf
Inter-VF.ttf
JetBrainsMono-VF.ttf
```

```bash
python3 assets/src/build_art.py --fonts assets/src/fonts
```

`assets/src/build_art.py` composes the masthead; `scenes.py` holds the five scenes; `motifs.py` holds the crane; `artlib.py` holds the path/typography helpers.

## License

Illustration assets: CC BY 4.0 (same as the handbooks), **excluding** the Tomphie brand lockups and monogram icon (`assets/tomphie*.png`, `assets/tomphie-icon*.png`), which are the author's brand assets with all rights reserved. Generator source: MIT.
