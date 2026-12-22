#!/usr/bin/env python3
"""Build the adaptive light/dark SVG art used in the README.

Usage:
    python3 assets/src/build_art.py --fonts assets/src/fonts

The fonts directory needs the six SIL OFL files listed in assets/README.md.
Every illustration is hand-composed here; typography is outlined so the SVGs
contain no <text> nodes and no font-family dependencies.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from artlib import Art, PALETTES, Outliner
from motifs import crane
from scenes import scene_atelier, scene_pipeline, scene_rules, scene_start, scene_toolkit

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent


def draw_text(art: Art, font: Outliner, text: str, size: float, x: float, y: float, fill: str,
              *, tracking: float = 0.0, anchor: str = "start", opacity: float | None = None) -> None:
    d, _ = font.path(text, size, x, y, tracking, anchor)
    art.path(d, fill, None, 0, opacity=opacity)


def hero(theme: str, fonts: dict[str, Outliner]) -> str:
    p = PALETTES[theme]
    a = Art(1200, 312, p, "Survey Repo Builder — a reusable skill, version 2.9.2. Sixteen reference manuals, thirteen runnable scripts and nine template sets, with a paper crane in glasses, a beret and a blue scarf standing at the right.")
    disp, ital, inter = fonts["disp"], fonts["ital"], fonts["inter"]

    # soft offset backing + framed cream / ink card (the reference look)
    a.rect(10, 15, 1180, 290, 36, p["card_shadow"], None)
    a.rect(8, 8, 1184, 288, 36, p["card"], p["edge"], 2.8)

    # kicker
    a.star4(48, 58, 5.5, p["kicker"])
    draw_text(a, inter, "A REUSABLE SKILL  ·  V2.9.2", 13, 62, 63, p["kicker"], tracking=0.11)

    # title + tagline
    draw_text(a, disp, "Survey Repo Builder", 82, 60, 143, p["ink"], tracking=-0.015)
    draw_text(a, ital, "Repositories, websites, figures and visual identity for surveys and papers", 23, 63, 191, p["ink"], opacity=0.92)

    # hand-drawn swash + four palette chips
    a.path("M 63 213 C 150 221 290 219 420 213", "none", "ink", 2.4, opacity=0.35)
    a.path("M 63 213 C 80 214 96 215 112 215", "none", p["coral"], 4.4)
    for i, col in enumerate(["coral", "saffron", "olive", "periwinkle"]):
        a.circle(460 + i * 20, 214, 5.2, p[col])

    # dotted divider
    a.line(756, 52, 756, 250, "ink", 1.8, dash="1 9", opacity=0.38)

    # three counts (mirrors the repository inventory: 16 manuals, 13 scripts, 9 template sets)
    stats = [("16", "reference manuals", "olive"), ("13", "runnable scripts", "coral"), ("9", "templates", "periwinkle_deep")]
    for i, (num, label, col) in enumerate(stats):
        y = 107 + i * 58
        draw_text(a, disp, num, 48, 782, y, p["ink"])
        draw_text(a, inter, label, 14.5, 838, y - 5, p["muted"])
        a.line(838, y + 8, 856 + i * 4, y + 8, p[col], 3.2)

    # atelier crane mascot
    crane(a, 1068, 272, 0.60, wing="up", beret=True)

    # sparkles
    a.star4(972, 62, 8, p["saffron"])
    a.star4(1146, 90, 5, p["coral"])
    a.plus(942, 224, 5, p["olive"], 2.2)
    return a.render()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fonts", default=str(ROOT / "fonts"), help="directory containing Fraunces, Inter-VF and JetBrainsMono-VF")
    args = ap.parse_args()
    fdir = Path(args.fonts)
    required = ["Fraunces-Display.ttf", "Fraunces-Display-Italic.ttf", "Inter-VF.ttf", "JetBrainsMono-VF.ttf"]
    missing = [f for f in required if not (fdir / f).exists()]
    if missing:
        raise SystemExit("Missing font files in %s: %s" % (fdir, ", ".join(missing)))

    fonts = {
        "disp": Outliner(fdir / "Fraunces-Display.ttf"),
        "ital": Outliner(fdir / "Fraunces-Display-Italic.ttf"),
        "inter": Outliner(fdir / "Inter-VF.ttf", wght=590),
    }
    mono = Outliner(fdir / "JetBrainsMono-VF.ttf", wght=650)

    builders = {
        "banner": lambda th: hero(th, fonts),
        "atelier": scene_atelier,
        "pipeline": lambda th: scene_pipeline(th, fonts["disp"]),
        "rules": lambda th: scene_rules(th, fonts["disp"]),
        "toolkit": lambda th: scene_toolkit(th, mono),
        "start": lambda th: scene_start(th, mono),
    }

    for name, fn in builders.items():
        for theme, suffix in (("light", ".svg"), ("dark", "-dark.svg")):
            out = ASSETS / f"{name}{suffix}"
            svg = fn(theme)
            out.write_text(svg, encoding="utf-8")
            print(f"wrote {out.relative_to(ASSETS.parent)}  ({len(svg):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
