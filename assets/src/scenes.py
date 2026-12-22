"""Illustrated README scenes for Survey Repo Builder.

Each scene is composed in a 1200-wide (or 1120-wide) transparent canvas so it
sits directly on GitHub's light / dark page without a second background plate.
"""
from __future__ import annotations

from artlib import Art, PALETTES, Outliner, n
from motifs import crane

KICKER_PAPER = "#A96928"


def ground(art: Art, y: float, segments, sw: float = 2.3, opacity: float = 0.3) -> None:
    for x1, x2 in segments:
        art.path(f"M {n(x1)} {n(y)} C {n(x1 + (x2 - x1) * 0.3)} {n(y + 4)} {n(x1 + (x2 - x1) * 0.7)} {n(y - 3)} {n(x2)} {n(y + 1)}",
                 "none", "ink", sw, opacity=opacity)


def pin(art: Art, x, y, color, rot=0, s=1.0) -> None:
    p = art.p
    with art.g(f"translate({n(x)} {n(y)}) rotate({n(rot)}) scale({n(s)})"):
        art.circle(4, 6, 7.5, p["ink"], None, 0, opacity=0.18)
        art.circle(0, 0, 7.5, color, "ink", 2.4)
        art.circle(-2.2, -2.2, 2.0, "#FFFFFF", None, 0, opacity=0.65)


def sprig(art: Art, x, y, s=1.0, flip=False, color: str = "olive") -> None:
    """A small leafy branch, anchored at its stem base."""
    p = art.p
    sx = -s if flip else s
    with art.g(f"translate({n(x)} {n(y)}) scale({n(sx)} {n(s)})"):
        art.path("M 0 0 C 8 -28 -2 -54 6 -84", "none", "ink", 2.8)
        leaves = [
            ("M 2 -22 C 16 -24 22 -36 22 -46 C 10 -44 2 -36 2 -22 Z", False),
            ("M 1 -36 C -14 -38 -22 -48 -24 -60 C -10 -58 -2 -50 1 -36 Z", True),
            ("M 2 -50 C 16 -54 22 -64 24 -76 C 12 -72 4 -64 2 -50 Z", False),
            ("M 4 -64 C -8 -70 -12 -82 -12 -94 C -2 -88 4 -78 4 -64 Z", True),
            ("M 6 -80 C 12 -92 12 -102 10 -110 C 2 -102 0 -90 6 -80 Z", False),
        ]
        for d, _ in leaves:
            art.path(d, p[color], "ink", 2.4)


# ---------------------------------------------------------------------------
# 01 · THE ATELIER
# ---------------------------------------------------------------------------

def scene_atelier(theme: str) -> str:
    p = PALETTES[theme]
    detail = "#172444"
    a = Art(1200, 410, p, "The Repo Atelier: a paper crane in glasses and a beret stitches manuscript pages into a project website at a vintage sewing table, with a coffee cup, thread and measuring tape alongside.")

    ground(a, 380, [(26, 148), (146, 232), (340, 600), (690, 850), (1010, 1176)])

    # ---- easel with manuscript ------------------------------------------
    with a.g("translate(36 110) rotate(-2)"):
        # legs
        a.path("M 42 178 L 26 254", "none", "ink", 5.0)
        a.path("M 104 178 L 120 254", "none", "ink", 5.0)
        a.path("M 74 184 L 74 242", "none", "ink", 4.6)
        # board + sheet
        a.rect(8, 8, 132, 178, 10, p["ochre"], "ink", 3.2)
        a.path("M 20 18 L 96 16 L 126 46 L 126 172 C 126 176 122 178 118 178 L 24 176 C 20 176 18 173 18 168 L 16 24 C 16 20 17 18 20 18 Z",
               p["paper"], "ink", 2.8)
        a.path("M 96 16 L 96 46 L 126 46 Z", p["paper2"], "ink", 2.4)
        # kicker + title
        a.line(28, 30, 62, 30, KICKER_PAPER, 4.0)
        a.rect(28, 42, 56, 9, 3, p["detail"], None)
        a.rect(28, 56, 40, 9, 3, p["detail"], None)
        a.path("M 28 76 L 112 76 M 28 84 L 100 84 M 28 92 L 108 92", "none", "detail", 2.0, opacity=0.42)
        # figure panel
        a.rect(28, 104, 80, 42, 6, p["butter"], p["detail"], 2.2)
        a.line(36, 140, 100, 140, p["detail"], 2.0)
        bars = [(40, 22, "coral"), (52, 30, "olive"), (64, 16, "periwinkle_deep"), (76, 27, "coral"), (88, 20, "olive")]
        for bx, bh, col in bars:
            a.path(f"M {bx} 139 L {bx} {139 - bh} L {bx + 7} {139 - bh} L {bx + 7} 139 Z", p[col], p["detail"], 1.8)
        a.path("M 28 158 L 104 158 M 28 166 L 88 166", "none", "detail", 2.0, opacity=0.42)
        # bookmark ribbon + bulldog clip
        a.path("M 54 6 L 66 6 L 66 30 L 60 25 L 54 30 Z", p["coral"], "ink", 2.4)
        a.rect(46, -4, 42, 13, 4, p["periwinkle"], "ink", 2.6)
        a.circle(57, 2, 2.0, "none", "ink", 1.8)
        # tray
        a.rect(-4, 184, 146, 9, 4, p["saffron"], "ink", 3.0)
        a.line(20, 195, 122, 195, detail, 2.2, opacity=0.35)

    # ---- coffee + two books (left foreground) ----------------------------
    a.rect(150, 356, 74, 14, 4, p["coral"], "ink", 2.8)
    a.line(160, 363, 188, 363, detail, 1.8, opacity=0.45)
    a.rect(158, 344, 62, 14, 4, p["periwinkle"], "ink", 2.8)
    a.line(168, 351, 198, 351, detail, 1.8, opacity=0.45)
    a.ellipse(189, 342, 25, 6.5, p["butter"], "ink", 2.6)
    a.path("M 171 307 L 207 307 L 201 333 C 199 339 179 339 177 333 Z", p["paper"], "ink", 2.8)
    a.path("M 207 313 C 222 311 223 327 204 327", "none", "ink", 2.8)
    a.ellipse(189, 307, 18, 5.4, p["ochre"], "ink", 2.4)
    a.path("M 182 299 C 174 288 190 281 184 268", "none", "ink", 2.0, opacity=0.55)
    a.path("M 197 298 C 190 287 206 280 198 266", "none", "ink", 2.0, opacity=0.55)

    # measuring tape curling on the floor
    tape = "M 24 371 C 54 350 82 389 118 364 C 142 348 164 356 184 366"
    a.path(tape, "none", "ink", 12.0)
    a.path(tape, "none", p["butter"], 7.2)
    for tx, ty, ang in [(38, 361, 28), (54, 358, 8), (72, 361, -18), (91, 366, -32), (110, 364, -18), (128, 355, 10), (146, 352, 14), (164, 356, 26)]:
        with a.g(f"translate({tx} {ty}) rotate({ang})"):
            a.line(0, -3.5, 0, 3.5, p["detail"], 1.8)

    # ---- table -----------------------------------------------------------
    # legs (behind top)
    a.path("M 414 294 C 422 320 414 348 404 376 L 426 376 C 434 348 438 320 440 294 Z", p["olive"], "ink", 3.2)
    a.path("M 758 294 C 768 320 778 348 786 376 L 808 376 C 794 348 784 320 786 294 Z", p["olive"], "ink", 3.2)
    a.rect(430, 334, 352, 10, 5, p["olive"], "ink", 2.8)
    a.circle(606, 339, 6.5, p["butter"], "ink", 2.4)
    # treadle pedal
    a.path("M 670 366 L 668 350", "none", "ink", 3.0)
    with a.g("translate(690 360) rotate(-7)"):
        a.rect(-32, -7, 64, 13, 5, p["saffron"], "ink", 2.8)
        a.line(-18, 0, 18, 0, detail, 1.8, opacity=0.5)
    # top + apron
    a.rect(396, 296, 412, 11, 5, p["olive_deep"], "ink", 3.0)
    a.rect(380, 280, 432, 20, 8, p["periwinkle"], "ink", 3.4)
    a.path("M 394 286 L 680 286", "none", detail, 1.8, opacity=0.25)

    # ---- sewing machine --------------------------------------------------
    # flywheel behind
    with a.g("translate(724 216)"):
        a.circle(0, 0, 37, p["saffron"], "ink", 3.2)
        a.circle(0, 0, 26, "none", detail, 2.2, opacity=0.8)
        for ang in range(0, 360, 60):
            import math
            r = math.radians(ang + 15)
            a.line(math.cos(r) * 9, math.sin(r) * 9, math.cos(r) * 23, math.sin(r) * 23, "ink", 2.2)
        a.circle(0, 0, 7, p["paper"], "ink", 2.4)
    # base plate
    a.rect(390, 270, 372, 16, 6, p["saffron"], "ink", 3.0)
    # arch body
    a.path("M 404 278 L 404 212 C 404 180 428 168 462 168 L 594 168 C 630 168 656 186 664 216 L 676 256 C 678 266 672 276 662 277 L 636 278 L 636 240 C 634 220 620 208 596 208 L 472 208 C 452 208 438 220 438 240 L 438 278 Z",
           p["olive"], "ink", 3.4)
    # machine highlights + gold decals
    a.path("M 416 248 C 402 236 424 224 416 208 C 412 196 422 188 432 196", "none", p["gold"], 2.5)
    a.path("M 490 190 C 508 180 526 198 544 186 C 560 176 578 196 596 184 C 610 176 622 188 630 194", "none", p["gold"], 2.5)
    a.star4(466, 186, 6.5, p["gold"])
    a.circle(418, 232, 3.2, p["gold"])
    a.path("M 652 272 L 652 250", "none", detail, 2.2, opacity=0.45)
    # top spool pin + spool
    a.line(528, 168, 528, 128, "ink", 3.0)
    a.rect(512, 132, 32, 31, 5, p["coral"], "ink", 2.8)
    a.rect(507, 126, 42, 8, 4, p["butter"], "ink", 2.6)
    a.rect(507, 160, 42, 8, 4, p["butter"], "ink", 2.6)
    a.path("M 518 142 L 540 142 M 518 150 L 540 150 M 518 157 L 532 157", "none", "detail", 1.8, opacity=0.5)
    # guide ring
    a.circle(600, 158, 7, p["paper"], "ink", 2.6)
    # thread
    a.path("M 548 132 C 570 130 586 142 600 158 C 624 186 642 214 650 246 L 652 286", "none", p["coral"], 2.8)

    # ---- ribbon: manuscript turns into a patchwork site strip ------------
    ribbon = ("M 342 282 C 440 274 540 276 640 282 C 724 287 794 282 836 258 C 866 240 888 206 912 190 "
              "L 916 238 C 888 218 868 254 836 276 C 792 304 720 306 640 300 C 540 294 440 292 342 310 Z")
    cid = a.uid("ribbon")
    a.defs.append(f'<clipPath id="{cid}"><path d="{ribbon}"/></clipPath>')
    a.path(ribbon, p["paper"], "ink", 3.2)
    with a.g(extra=f'clip-path="url(#{cid})"'):
        # start with plain manuscript edge, then colour blocks after the needle
        a.rect(660, 268, 70, 56, 0, p["butter"], None)
        a.path("M 724 260 L 776 260 L 760 320 L 706 320 Z", p["periwinkle"], None)
        a.path("M 776 260 L 830 260 L 846 320 L 760 320 Z", p["peach"], None)
        a.path("M 830 260 L 880 260 L 930 320 L 846 320 Z", p["sage"], None)
    a.path(ribbon, "none", "ink", 3.2)
    # stitched seam along the ribbon
    seam = "M 350 296 C 448 286 544 288 642 294 C 724 300 794 298 840 272 C 870 254 890 222 912 210"
    a.path(seam, "none", "detail", 2.4, dash="7 7", opacity=0.85)
    # pins on the patchwork
    pin(a, 742, 300, p["coral"], -18, 0.8)
    pin(a, 808, 296, p["saffron"], 14, 0.8)

    # needle bar + presser foot on top of ribbon
    a.rect(642, 244, 8, 35, 2, p["slate_soft"], "ink", 2.4)
    a.rect(636, 240, 20, 9, 3, p["saffron"], "ink", 2.4)
    a.path("M 634 279 L 666 279 L 666 286 L 652 288 L 634 286 Z", p["paper"], "ink", 2.6)
    a.line(652, 288, 652, 300, "ink", 2.2)

    # ---- crane (in front of the machine, beak reading the seam) ----------
    crane(a, 288, 374, 0.78, wing="half")

    # ---- browser window (the output) ------------------------------------
    with a.g("translate(900 112) rotate(3.2)"):
        # backing sheet
        a.rect(9, 10, 224, 200, 18, p["periwinkle"], "ink", 2.8)
        a.rect(0, 0, 224, 200, 18, p["paper"], "ink", 3.4)
        # header
        a.path("M 18 0 L 206 0 C 216 0 224 8 224 18 L 224 34 L 0 34 L 0 18 C 0 8 8 0 18 0 Z", p["paper2"], "ink", 3.0)
        a.line(0, 34, 224, 34, "ink", 2.6)
        for i, col in enumerate(["coral", "saffron", "olive"]):
            a.circle(19 + i * 14, 18, 4.6, p[col], "ink", 2.0)
        a.rect(68, 11, 130, 15, 7.5, p["paper"], detail, 1.8, opacity=0.9)
        # hero panel clipped
        cid2 = a.uid("hero")
        a.defs.append(f'<clipPath id="{cid2}"><rect x="14" y="46" width="196" height="72" rx="10"/></clipPath>')
        a.rect(14, 46, 196, 72, 10, p["butter"], None)
        with a.g(extra=f'clip-path="url(#{cid2})"'):
            a.circle(168, 72, 14, p["coral"], p["detail"], 2.2)
            a.path("M 4 122 C 34 92 60 92 88 112 C 104 96 128 98 148 116 C 166 102 190 104 224 124 L 224 130 L 4 130 Z",
                   p["olive"], p["detail"], 2.2)
            a.path("M 28 108 C 46 88 70 90 86 104", "none", p["detail"], 1.9, opacity=0.45)
            a.star4(40, 62, 5.5, p["saffron"])
        a.rect(14, 46, 196, 72, 10, "none", "ink", 3.0)
        # headline + subtitle
        a.rect(14, 130, 86, 8, 4, detail, None)
        a.line(14, 146, 132, 146, detail, 2.4, opacity=0.4)
        a.line(14, 154, 112, 154, detail, 2.4, opacity=0.4)
        # chips / cards
        a.rect(14, 164, 82, 24, 8, p["butter"], "ink", 2.2)
        a.path("M 24 180 L 34 172 L 44 177 L 54 168 L 64 174 L 76 170", "none", p["ochre"], 2.4)
        a.rect(104, 164, 64, 24, 8, p["sage"], "ink", 2.2)
        a.circle(118, 176, 4.2, p["olive_deep"], p["detail"], 1.6)
        a.circle(132, 176, 4.2, p["olive_deep"], p["detail"], 1.6)
        a.line(142, 172, 158, 172, "detail", 2.0, opacity=0.5)
        a.line(142, 180, 154, 180, "detail", 2.0, opacity=0.5)
        # ribbon tab hanging below
        a.path("M 34 199 L 54 199 L 54 223 L 44 215 L 34 223 Z", p["coral"], "ink", 2.6)
        # approval seal
        with a.g("translate(219 189) rotate(8)"):
            a.circle(0, 0, 22, p["olive"], "ink", 3.2)
            a.circle(0, 0, 15, "none", detail, 1.8, opacity=0.45)
            a.path("M -8 0 L -2 6 L 9 -6", "none", "#FFFFFF" if theme == "light" else detail, 4.2)
    # sparkles + little folded paper plane trail
    a.star4(918, 82, 10, p["saffron"])
    a.star4(1138, 128, 7, p["coral"])
    a.plus(870, 126, 6, p["olive"], 2.4)
    a.path("M 876 146 C 856 152 842 146 828 152", "none", "ink", 2.0, dash="2 8", opacity=0.45)

    # ---- plant in the right corner --------------------------------------
    sprig(a, 1144, 336, 1.02, flip=True, color="olive")
    sprig(a, 1154, 338, 0.82, flip=False, color="olive_deep")
    a.path("M 1124 336 L 1168 336 L 1160 372 C 1158 377 1134 377 1132 372 Z", p["ochre"], "ink", 3.2)
    a.rect(1120, 330, 52, 9, 4, p["saffron"], "ink", 2.8)

    # ---- scissors on the floor ------------------------------------------
    _scissors(a, 616, 350, 0.82, -8, "coral")

    # tiny scattered stitches near the bottom
    a.path("M 850 364 q 10 6 20 0 M 878 364 q 10 6 20 0 M 906 364 q 10 6 20 0", "none", "ink", 2.2, opacity=0.45)
    a.star4(1064, 84, 8, p["olive"])
    a.circle(1100, 98, 3.6, p["coral"])
    return a.render()


# ---------------------------------------------------------------------------
# 02 · THE PIPELINE (five numbered stations)
# ---------------------------------------------------------------------------

def _scallop(cx: float, cy: float, r_out: float, r_in: float, lobes: int = 18) -> str:
    import math
    pts = []
    for i in range(lobes * 2):
        ang = -math.pi / 2 + i * math.pi / lobes
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return "M " + " L ".join(f"{n(x)} {n(y)}" for x, y in pts) + " Z"


def _station_badge(a: Art, x: float, y: float, label: str, font: Outliner, accent: str) -> None:
    p = a.p
    a.line(x, y - 46, x, y - 27, "ink", 2.0, dash="2 6", opacity=0.5)
    a.circle(x, y, 24, p["paper"], "ink", 3.2)
    a.circle(x + 20, y - 18, 5.8, p[accent], "ink", 2.2)
    d, _ = font.path(label, 30, x, y + 10.0, 0.0, "middle")
    a.path(d, p["detail"], None, 0)


def scene_pipeline(theme: str, num_font: Outliner) -> str:
    p = PALETTES[theme]
    detail = "#172444"
    a = Art(1200, 408, p, "The five-station pipeline: 01 a manuscript and magnifying glass, 02 a README sheet with pencil, 03 a browser and phone, 04 a figure board with fanned colour swatches, 05 a checked launch sheet, seal and paper plane, linked by a stitched thread.")

    # stitched thread running through the whole atelier
    thread = ("M 24 336 C 88 352 164 332 204 292 C 234 262 268 252 304 262 "
              "C 350 274 380 196 418 178 C 454 160 486 178 508 214 C 536 260 560 286 596 276 "
              "C 640 264 654 228 700 226 C 742 224 756 164 802 154 C 840 146 876 168 902 206 "
              "C 932 250 962 288 1002 272 C 1046 254 1054 190 1096 166")
    a.path(thread, "none", p["coral"], 3.0, dash="3 10", opacity=0.95)
    a.path("M 1092 162 L 1104 160 L 1098 171", "none", p["coral"], 3.0)

    ground(a, 312, [(46, 208), (286, 444), (528, 720), (774, 966), (1002, 1172)], sw=2.2, opacity=0.25)

    # ======================= 01 · manuscript ==============================
    with a.g("translate(56 116)"):
        # backing page
        with a.g("rotate(5 100 90)"):
            a.rect(40, 18, 118, 160, 12, p["periwinkle"], "ink", 2.8)
        with a.g("rotate(-3.5 96 94)"):
            a.rect(22, 8, 132, 170, 12, p["paper"], "ink", 3.3)
            a.path("M 130 8 L 154 32 L 130 32 Z", p["paper2"], "ink", 2.4)
            a.rect(36, 22, 28, 5, 2.5, KICKER_PAPER, None)
            a.rect(36, 34, 68, 9, 4, p["detail"], None)
            a.rect(36, 48, 48, 9, 4, p["detail"], None)
            a.path("M 36 68 L 138 68 M 36 76 L 126 76 M 36 84 L 134 84 M 36 92 L 108 92", "none", "detail", 2.1, opacity=0.4)
            # figure panel with line chart
            a.rect(36, 104, 96, 46, 7, p["butter"], p["detail"], 2.2)
            a.path("M 46 141 L 58 130 L 70 135 L 82 120 L 94 128 L 108 116 L 122 123", "none", p["ochre"], 3.0)
            for cx, cy in [(58, 130), (82, 120), (108, 116)]:
                a.circle(cx, cy, 3.4, p["paper"], p["detail"], 2.0)
            a.path("M 36 160 L 118 160 M 36 168 L 96 168", "none", "detail", 2.1, opacity=0.4)
            # stamp star
            a.star4(126, 164, 9, p["coral"])
        # magnifying glass
        a.line(138, 196, 180, 236, "ink", 10.0)
        a.line(138, 196, 180, 236, p["ochre"], 5.4)
        a.circle(116, 174, 34, p["glass"], "ink", 4.6, opacity=0.45)
        a.circle(116, 174, 34, "none", "ink", 4.6)
        a.circle(116, 174, 27.5, "none", p["gold"], 2.4)
        a.path("M 99 162 C 104 152 114 147 126 147", "none", p["paper"], 3.4)
        # tiny magnified bars inside lens
        a.rect(104, 178, 7, 14, 2, p["coral"], p["detail"], 1.8)
        a.rect(114, 170, 7, 22, 2, p["olive"], p["detail"], 1.8)
        a.rect(124, 174, 7, 18, 2, p["periwinkle_deep"], p["detail"], 1.8)
        a.star4(20, 46, 8, p["saffron"])
        a.circle(196, 58, 4.5, p["coral"])
        a.plus(16, 190, 6, p["olive"], 2.4)
    _station_badge(a, 128, 366, "01", num_font, "coral")

    # ======================= 02 · README ==================================
    with a.g("translate(286 86)"):
        with a.g("rotate(-4 92 104)"):
            a.rect(18, 12, 142, 188, 13, p["butter"], "ink", 2.8)
        with a.g("rotate(2.5 94 100)"):
            a.rect(26, 6, 136, 190, 13, p["paper"], "ink", 3.3)
            # masthead
            a.rect(42, 24, 28, 28, 8, p["detail"] if theme == "light" else p["olive_deep"], None)
            a.star4(56, 38, 8, p["butter"] if theme == "light" else p["paper"])
            a.rect(78, 27, 56, 9, 4, p["detail"], None)
            a.rect(78, 42, 38, 6, 3, KICKER_PAPER, None)
            a.line(42, 64, 146, 64, p["detail"], 2.2, opacity=0.45)
            # badge pills
            a.rect(42, 76, 40, 13, 6.5, p["olive"], None)
            a.rect(86, 76, 30, 13, 6.5, p["saffron"], None)
            a.rect(120, 76, 26, 13, 6.5, p["periwinkle"], p["detail"], 1.6)
            # generated table
            a.rect(42, 100, 104, 58, 7, p["paper2"], p["detail"], 2.2)
            a.path("M 42 119 L 146 119 M 42 137 L 146 137 M 78 100 L 78 158", "none", p["detail"], 1.8, opacity=0.6)
            for ry in (110, 128, 147):
                a.path(f"M 48 {ry + 2} l 4 4 l 8 -9", "none", p["olive_deep"] if theme == "light" else p["olive"], 2.4)
            a.line(86, 109, 128, 109, "detail", 2.2, opacity=0.45)
            a.line(86, 127, 134, 127, "detail", 2.2, opacity=0.45)
            a.line(86, 146, 120, 146, "detail", 2.2, opacity=0.45)
            # footer lines
            a.path("M 42 174 L 116 174 M 42 184 L 94 184", "none", "detail", 2.2, opacity=0.42)
            # little stamp
            a.circle(134, 180, 10, p["coral"], p["ink"], 2.2)
            a.path("M 130 180 l 3 3 l 6 -7", "none", "#FFFFFF", 2.6)
        # pencil
        with a.g("translate(12 50) rotate(-19)"):
            a.rect(-6, 0, 14, 15, 3, p["coral"], "ink", 2.6)
            a.rect(-6.5, 14, 15, 8, 2, p["slate_soft"], "ink", 2.4)
            a.rect(-6, 21, 14, 104, 2.5, p["saffron"], "ink", 2.8)
            a.line(1, 24, 1, 122, detail, 1.8, opacity=0.35)
            a.path("M -6 125 L 8 125 L 1 148 Z", p["paper2"], "ink", 2.6)
            a.path("M -1.7 140 L 1 148 L 3.7 140 Z", p["detail"], None)
        # paper clip
        a.path("M 148 18 C 166 11 179 24 166 37 L 143 59 C 132 68 119 56 129 47 L 151 27 C 157 21 165 28 159 34 L 140 51",
               "none", p["ink"], 2.8)
        a.star4(184, 90, 9, p["coral"])
        a.plus(196, 148, 6, p["olive"], 2.4)
        a.circle(178, 196, 4.5, p["saffron"])
    _station_badge(a, 366, 366, "02", num_font, "saffron")

    # ======================= 03 · website =================================
    with a.g("translate(516 110)"):
        with a.g("rotate(4 100 86)"):
            a.rect(22, 14, 166, 134, 15, p["sage"], "ink", 2.8)
        with a.g("rotate(-2.5 92 82)"):
            a.rect(6, 6, 172, 138, 15, p["paper"], "ink", 3.3)
            a.path("M 21 6 L 163 6 C 171 6 178 13 178 21 L 178 32 L 6 32 L 6 21 C 6 13 13 6 21 6 Z", p["paper2"], "ink", 2.8)
            a.line(6, 32, 178, 32, "ink", 2.4)
            for i, col in enumerate(["coral", "saffron", "olive"]):
                a.circle(22 + i * 14, 19, 4.4, p[col], p["ink"], 2.0)
            a.rect(64, 12, 98, 13, 6.5, p["paper"], p["detail"], 1.8)
            # hero
            cid = a.uid("pipeweb")
            a.defs.append(f'<clipPath id="{cid}"><rect x="18" y="42" width="142" height="56" rx="9"/></clipPath>')
            a.rect(18, 42, 142, 56, 9, p["butter"], None)
            with a.g(extra=f'clip-path="url(#{cid})"'):
                a.circle(132, 64, 11, p["coral"], p["detail"], 2.0)
                a.path("M 8 108 C 32 82 52 82 74 98 C 90 84 108 86 124 100 C 140 88 158 92 176 108 L 176 114 L 8 114 Z", p["olive"], p["detail"], 2.1)
                a.star4(36, 56, 5, p["saffron"])
            a.rect(18, 42, 142, 56, 9, "none", "ink", 2.8)
            a.rect(18, 106, 64, 7, 3.5, p["detail"], None)
            a.line(18, 119, 76, 119, detail, 2.1, opacity=0.42)
            # button + cursor
            a.rect(130, 102, 30, 20, 10, p["olive"], p["ink"], 2.4)
            a.path("M 141 112 L 149 112 M 146 108 L 150 112 L 146 116", "none", p["paper"] if theme == "light" else detail, 2.2)
        # responsive phone
        with a.g("translate(158 136) rotate(5)"):
            a.rect(0, 0, 56, 98, 13, p["periwinkle_deep"], p["ink"], 3.0)
            a.rect(6, 9, 44, 72, 8, p["paper"], p["ink"], 2.2)
            a.rect(11, 14, 34, 26, 5, p["butter"], p["detail"], 1.8)
            a.circle(36, 23, 5, p["coral"], p["detail"], 1.6)
            a.path("M 10 42 C 18 33 24 36 28 38 C 33 34 39 34 46 42 L 46 44 L 10 44 Z", p["olive"], p["detail"], 1.8)
            a.line(11, 48, 38, 48, "detail", 2.0, opacity=0.55)
            a.line(11, 55, 32, 55, "detail", 2.0, opacity=0.55)
            a.rect(11, 63, 22, 10, 5, p["coral"], p["detail"], 1.6)
            a.line(20, 89, 36, 89, detail, 2.4, opacity=0.7)
        # pointer arrow
        with a.g("translate(128 128) rotate(-12) scale(0.86)"):
            a.path("M 0 0 L 6 34 L 15 25 L 26 34 L 33 25 L 21 17 L 33 14 Z", p["paper"], p["ink"], 2.8)
        # tiny floating chip
        with a.g("translate(-14 154) rotate(-5)"):
            a.rect(0, 0, 52, 26, 8, p["paper"], p["ink"], 2.6)
            a.circle(13, 13, 5, p["coral"], p["ink"], 2.0)
            a.line(23, 10, 42, 10, detail, 2.0, opacity=0.45)
            a.line(23, 17, 36, 17, detail, 2.0, opacity=0.45)
        a.star4(28, 42, 8, p["saffron"])
        a.plus(198, 90, 6, p["coral"], 2.4)
    _station_badge(a, 604, 366, "03", num_font, "periwinkle_deep")

    # ======================= 04 · figures & identity =======================
    with a.g("translate(764 96)"):
        # taped figure board
        with a.g("rotate(-4 54 82)"):
            a.rect(12, 22, 96, 118, 9, p["paper2"], p["ink"], 3.2)
            a.rect(34, 14, 38, 14, 2, p["butter"], p["ink"], 2.2)
            a.rect(24, 38, 40, 6, 3, p["detail"], None)
            a.path("M 25 128 L 25 58 L 93 58 L 93 128", "none", p["detail"], 2.0, opacity=0.5)
            # bars
            a.rect(32, 98, 10, 30, 2, p["coral"], p["detail"], 1.8)
            a.rect(46, 82, 10, 46, 2, p["saffron"], p["detail"], 1.8)
            a.rect(60, 90, 10, 38, 2, p["olive"], p["detail"], 1.8)
            a.rect(74, 72, 10, 56, 2, p["periwinkle"], p["detail"], 1.8)
            # trend line
            a.path("M 30 86 L 48 74 L 64 80 L 84 66", "none", p["detail"], 2.0, dash="3 4", opacity=0.6)
            a.circle(84, 66, 3.6, p["coral"], p["detail"], 1.8)
        # fanned swatch cards
        pivot_x, pivot_y = 108, 170
        fan = [(-28, "coral", "peach"), (-9, "butter", "saffron"), (10, "periwinkle", "periwinkle_deep"), (28, "sage", "olive")]
        for ang, fill, dot in fan:
            with a.g(f"translate({pivot_x} {pivot_y}) rotate({ang})"):
                a.rect(-27, -120, 54, 112, 11, p[fill], p["ink"], 3.0)
                a.circle(0, -92, 13, p[dot], p["ink"], 2.2)
                a.line(-15, -64, 15, -64, detail, 2.2, opacity=0.5)
                a.line(-15, -54, 8, -54, detail, 2.2, opacity=0.5)
        a.circle(pivot_x, pivot_y, 9.5, p["saffron"], p["ink"], 2.8)
        a.circle(pivot_x, pivot_y, 3.4, p["paper"], p["ink"], 1.8)
        # colour drops
        a.circle(24, 178, 8.5, p["coral"], p["ink"], 2.4)
        a.circle(45, 184, 6.5, p["olive"], p["ink"], 2.4)
        a.circle(12, 193, 5.0, p["saffron"], p["ink"], 2.2)
        a.star4(184, 64, 10, p["saffron"])
        a.star4(22, 56, 6.5, p["coral"])
        a.plus(194, 132, 6, p["olive"], 2.4)
    _station_badge(a, 846, 366, "04", num_font, "olive")

    # ======================= 05 · launch + guard ===========================
    with a.g("translate(1000 96)"):
        # checklist sheet
        with a.g("rotate(5 96 96)"):
            a.rect(42, 34, 110, 156, 13, p["paper"], p["ink"], 3.3)
            a.rect(56, 50, 56, 8, 4, p["detail"], None)
            a.line(56, 66, 136, 66, p["detail"], 1.8, opacity=0.4)
            for i in range(4):
                yy = 82 + i * 24
                a.rect(56, yy - 7, 14, 14, 4, p["paper2"], p["detail"], 2.0)
                a.path(f"M 59 {yy} l 4 4 l 7 -8", "none", p["olive_deep"] if theme == "light" else p["olive"], 2.6)
                a.line(78, yy - 2, 130 - i * 6, yy - 2, "detail", 2.4, opacity=0.45)
                a.line(78, yy + 5, 112 - i * 5, yy + 5, "detail", 2.0, opacity=0.3)
        # ribbon tails behind seal
        a.path("M 44 172 L 32 226 L 52 214 L 70 228 L 66 176 Z", p["coral"], p["ink"], 3.0)
        a.path("M 74 178 L 78 222 L 92 210 L 108 222 L 98 174 Z", p["periwinkle"], p["ink"], 3.0)
        # scalloped seal
        a.path(_scallop(68, 152, 48, 43.5, 18), p["olive"], p["ink"], 3.2)
        a.circle(68, 152, 32, p["paper"], p["ink"], 2.4)
        a.path("M 53 152 L 64 163 L 84 140", "none", p["olive_deep"] if theme == "light" else p["olive"], 6.2)
        # paper plane
        with a.g("translate(-12 4) rotate(-12)"):
            a.path("M 0 30 L 106 0 L 48 44 L 32 33 Z", p["paper"], p["ink"], 3.2)
            a.path("M 32 33 L 48 44 L 32 70 Z", p["butter"], p["ink"], 2.8)
            a.path("M 32 33 L 106 0", "none", detail, 2.2, opacity=0.55)
            a.path("M 12 29 L 50 19", "none", p["coral"], 3.0)
        a.star4(180, 58, 9, p["coral"])
        a.star4(146, 104, 6, p["saffron"])
        a.plus(24, 86, 6, p["olive"], 2.4)
        a.circle(182, 142, 4.2, p["periwinkle_deep"])
    _station_badge(a, 1070, 366, "05", num_font, "coral")

    # small connective stitches / dots
    for x, y, col, r in [(238, 92, "olive", 4.5), (456, 88, "coral", 4.2), (744, 106, "saffron", 4.5), (978, 112, "periwinkle_deep", 4.2)]:
        a.circle(x, y, r, p[col])
    a.star4(468, 322, 7, p["saffron"])
    a.star4(740, 336, 6, p["coral"])
    a.plus(258, 352, 5, p["ink"], 2.2)
    a.plus(930, 330, 5, p["ink"], 2.2)
    return a.render()


# ---------------------------------------------------------------------------
# 03 · HOUSE RULES (seven swing tags on a brass atelier rack)
# ---------------------------------------------------------------------------

def _gear(cx: float, cy: float, r_out: float, r_in: float, hole: float, teeth: int = 8) -> tuple[str, str]:
    import math
    pts = []
    steps = teeth * 4
    for i in range(steps):
        ang = 2 * math.pi * i / steps
        # square-ish teeth: alternate radii with flat tops
        phase = i % 4
        r = r_out if phase in (0, 1) else r_in
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    d = "M " + " L ".join(f"{n(x)} {n(y)}" for x, y in pts) + " Z"
    return d, f"M {n(cx - hole)} {n(cy)} a {n(hole)} {n(hole)} 0 1 0 {n(hole * 2)} 0 a {n(hole)} {n(hole)} 0 1 0 {n(-hole * 2)} 0 Z"


def _tag_icon(a: Art, kind: str, fg: str) -> None:
    """Draws a rule pictogram centred around (0, 82) in a tag's local space."""
    p = a.p
    with a.g("translate(0 82)"):
        if kind == "source":
            # open manuscript
            a.path("M 0 -12 C -10 -20 -24 -20 -32 -14 L -32 18 C -24 12 -10 12 0 20 Z", "none", fg, 3.2)
            a.path("M 0 -12 C 10 -20 24 -20 32 -14 L 32 18 C 24 12 10 12 0 20 Z", "none", fg, 3.2)
            a.line(0, -12, 0, 20, fg, 2.6)
            a.path("M -25 -7 C -18 -10 -10 -10 -6 -8 M -25 1 C -18 -2 -10 -2 -6 0 M 25 -7 C 18 -10 10 -10 6 -8 M 25 1 C 18 -2 10 -2 6 0",
                   "none", fg, 2.4)
            a.star4(0, -32, 7, fg)
        elif kind == "scope":
            # balance scale, level beam
            a.line(0, -26, 0, 26, fg, 3.4)
            a.line(-12, 26, 12, 26, fg, 3.4)
            a.line(-32, -18, 32, -18, fg, 3.4)
            a.circle(0, -18, 4.2, fg)
            for sx in (-26, 26):
                a.path(f"M {sx} -16 L {sx - 11} 8 M {sx} -16 L {sx + 11} 8", "none", fg, 2.4)
                a.path(f"M {sx - 13} 8 C {sx - 12} 22 {sx + 12} 22 {sx + 13} 8 Z", "none", fg, 3.0)
            a.star4(0, -34, 5, fg)
        elif kind == "anonymity":
            # masquerade mask
            a.path("M -34 -8 C -24 -22 -10 -20 0 -12 C 10 -20 24 -22 34 -8 C 28 12 12 20 0 10 C -12 20 -28 12 -34 -8 Z",
                   "none", fg, 3.4)
            a.path("M -24 -4 C -18 -10 -10 -8 -7 -2 C -12 4 -20 4 -24 -4 Z", fg, None)
            a.path("M 24 -4 C 18 -10 10 -8 7 -2 C 12 4 20 4 24 -4 Z", fg, None)
            a.path("M -34 -6 C -42 -10 -44 -16 -42 -22 M 34 -6 C 42 -10 44 -16 42 -22", "none", fg, 2.8)
            a.path("M -12 -22 C -4 -30 4 -30 12 -22", "none", fg, 2.8)
        elif kind == "provenance":
            # thread spool with a traceable thread
            a.rect(-22, -22, 44, 44, 6, "none", fg, 3.2)
            a.path("M -22 -12 L -32 -12 L -32 -22 L -22 -22 M 22 -12 L 32 -12 L 32 -22 L 22 -22", "none", fg, 3.2)
            a.path("M -22 12 L -32 12 L -32 22 L -22 22 M 22 12 L 32 12 L 32 22 L 22 22", "none", fg, 3.2)
            a.path("M -12 -22 L -4 22 M 0 -22 L 8 22 M 12 -22 L 18 16", "none", fg, 2.4)
            a.path("M 31 10 C 44 6 40 -10 28 -8 C 18 -6 20 8 28 10 C 36 12 40 22 30 30", "none", fg, 2.8)
        elif kind == "generate":
            d1, h1 = _gear(-8, 2, 26, 20, 8, 8)
            d2, h2 = _gear(26, -22, 15, 11, 4.5, 6)
            a.path(d1, "none", fg, 3.2)
            a.path(h1, "none", fg, 2.8)
            a.path(d2, "none", fg, 3.0)
            a.path(h2, "none", fg, 2.4)
            a.star4(-28, -28, 7, fg)
            a.star4(34, 20, 5.5, fg)
        elif kind == "first-screen":
            # phone with a bright first screen
            a.rect(-21, -34, 42, 68, 9, "none", fg, 3.4)
            a.line(-6, -27, 6, -27, fg, 2.4)
            a.star4(0, 0, 13, fg)
            a.circle(0, 0, 20, "none", fg, 2.4, opacity=0.8)
            a.circle(0, 25, 2.8, fg)
            a.path("M -30 -22 l -7 -7 M 30 -22 l 7 -7 M 0 -42 l 0 -8", "none", fg, 2.6)
        elif kind == "integrity":
            # compass rose
            a.circle(0, 0, 30, "none", fg, 3.4)
            a.path("M 0 -22 L 8 0 L 0 22 L -8 0 Z", fg, None)
            a.path("M -22 0 L 0 -8 L 22 0 L 0 8 Z", "none", fg, 2.6)
            a.circle(0, 0, 4.0, None, None)
            a.line(-36, -34, -42, -40, fg, 2.4)
            a.line(36, -34, 42, -40, fg, 2.4)
            a.line(-36, 34, -42, 40, fg, 2.4)
            a.line(36, 34, 42, 40, fg, 2.4)


def scene_rules(theme: str, num_font: Outliner) -> str:
    p = PALETTES[theme]
    a = Art(1200, 378, p, "Seven numbered swing tags hang from a brass atelier clothes rack in olive, coral, periwinkle, butter, sage and ochre; each carries a rule pictogram: an open manuscript, a balance, a mask, a thread spool, gears, a phone and a compass. A paper crane in a beret inspects the last tag.")
    detail = "#172444"

    ground(a, 342, [(34, 150), (160, 330), (420, 620), (760, 900), (960, 1180)], sw=2.3, opacity=0.28)

    # ---- brass atelier rack ---------------------------------------------
    # poles behind everything
    for x in (86, 1110):
        a.line(x, 92, x, 334, "ink", 7.0)
        a.line(x, 92, x, 334, p["gold"], 3.0)
        a.path(f"M {x - 26} 336 C {x - 12} 332 {x} 334 {x} 334 C {x} 334 {x + 12} 332 {x + 26} 336", "none", "ink", 4.6)
    # top rail
    a.path("M 80 92 C 300 86 720 94 1116 90", "none", "ink", 9.0)
    a.path("M 80 92 C 300 86 720 94 1116 90", "none", p["gold"], 4.0)
    a.circle(78, 92, 10.5, p["saffron"], "ink", 3.2)
    a.circle(1118, 90, 10.5, p["saffron"], "ink", 3.2)
    # little decorative bows on the two ends of the rail
    a.path("M 94 96 C 110 110 108 122 96 112 M 94 96 C 110 80 122 82 116 96 C 110 108 100 104 94 96 Z", p["coral"], "ink", 2.6)
    a.path("M 1104 94 C 1088 108 1090 120 1102 110 M 1104 94 C 1088 78 1076 80 1082 94 C 1088 106 1098 102 1104 94 Z", p["coral"], "ink", 2.6)

    tags = [
        # cx, top_y, tilt, fill_key, fg, kind, label, accent pattern
        (146, 132, -2.0, "olive", p["paper"] if theme == "light" else detail, "source", "01"),
        (257, 144, 1.5, "coral", detail, "scope", "02"),
        (368, 128, -1.0, "periwinkle", detail, "anonymity", "03"),
        (479, 140, 2.2, "butter", detail, "provenance", "04"),
        (590, 132, -1.6, "sage", detail, "generate", "05"),
        (701, 146, 1.2, "periwinkle_deep", p["paper"], "first-screen", "06"),
        (812, 134, -2.2, "ochre", p["paper"] if theme == "light" else detail, "integrity", "07"),
    ]

    for idx, (cx, top_y, tilt, fill_key, fg, kind, label) in enumerate(tags):
        hole_y = top_y + 18
        # hanging cord: two strands from rail to the eyelet
        for dx in (-5, 5):
            a.path(f"M {cx + dx * 0.4} 94 C {cx - 7 + dx} 104 {cx - 9 + dx} {top_y - 2} {cx + dx} {hole_y - 5}",
                   "none", p["ink"], 2.4)
        a.circle(cx, 92, 4.6, p["ink"], None)
        with a.g(f"translate({cx} {hole_y}) rotate({tilt}) translate(0 -18)"):
            # tag body with a nip at the bottom corners
            w, h = 92, 150
            a.rect(-w / 2 + 5, 6, w, h, 16, detail, None, opacity=0.16)
            a.path(f"M -34 0 L 34 0 C 42 0 46 5 46 13 L 46 57 L 39 65 L 46 73 L 46 134 C 46 143 41 150 32 150 L -32 150 C -41 150 -46 143 -46 134 L -46 73 L -39 65 L -46 57 L -46 13 C -46 5 -42 0 -34 0 Z",
                   p[fill_key], p["ink"], 3.2)
            # stitched inner seam
            a.rect(-37, 11, 74, 130, 11, "none", fg, 1.9, opacity=0.38)
            a.path("M -37 11 h 74", "none", fg, 1.9, dash="3 5", opacity=0.5)
            # eyelet
            a.circle(0, 18, 6.2, p["paper"], p["ink"], 2.4)
            a.circle(0, 18, 2.4, detail)
            # number
            d, _ = num_font.path(label, 25, -31, 47, 0.0, "start")
            a.path(d, fg, None, 0)
            # tiny stitch mark right of number
            a.line(16, 38, 31, 38, fg, 2.2, opacity=0.55)
            # pictogram
            _tag_icon(a, kind, fg)
            # bottom two stitch lines
            a.path("M -18 125 L 18 125 M -11 133 L 11 133", "none", fg, 2.4, opacity=0.55)
        # little ring where the cord meets rail
        a.circle(cx, 92, 5.2, "none", p["ink"], 2.6)

    # pins + sprig accents on the rack
    pin(a, 205, 92, p["coral"], -12, 0.78)
    pin(a, 640, 92, p["saffron"], 10, 0.78)
    pin(a, 900, 92, p["periwinkle"], -6, 0.78)

    # ---- crane inspecting the collection --------------------------------
    crane(a, 1038, 338, 0.72, flip=True, wing="up")

    # scissors? keep the floor light: a tiny pincushion + tape curl at left
    with a.g("translate(44 322)"):
        a.ellipse(0, 12, 30, 7, p["coral"], p["ink"], 2.6)
        a.path("M -30 12 C -28 -12 -8 -22 0 -22 C 8 -22 28 -12 30 12 Z", p["coral"], p["ink"], 2.8)
        a.path("M -12 -16 q 6 -6 12 0 M 2 -18 q 6 -5 12 1 M -20 -2 q 5 -4 9 1", "none", p["butter"], 2.6)
        a.path("M -20 6 l 0 -7 M 18 6 l 0 -7", "none", p["ink"], 2.2)

    # sparkles around the rail
    a.star4(938, 64, 9, p["saffron"])
    a.star4(1002, 122, 6, p["coral"])
    a.star4(58, 178, 8, p["olive"])
    a.plus(1136, 170, 6, p["ink"], 2.2)
    a.plus(692, 62, 5, p["coral"], 2.2)
    a.circle(1006, 64, 3.8, p["periwinkle_deep"])
    return a.render()


# ---------------------------------------------------------------------------
# 04 · THE TOOLKIT (atelier flat-lay)
# ---------------------------------------------------------------------------

def _scissors(a: Art, x: float, y: float, s: float = 1.0, rot: float = -8, handle_color: str = "coral") -> None:
    p = a.p
    detail = "#172444"
    with a.g(f"translate({n(x)} {n(y)}) rotate({n(rot)}) scale({n(s)})"):
        # handle rings (drawn behind blades)
        a.ellipse(-48, -16, 23, 13.5, "none", p["ink"], 9.0, transform="rotate(-14 -48 -16)")
        a.ellipse(-48, -16, 23, 13.5, "none", p[handle_color], 4.2, transform="rotate(-14 -48 -16)")
        a.ellipse(-44, 18, 23, 13.5, "none", p["ink"], 9.0, transform="rotate(15 -44 18)")
        a.ellipse(-44, 18, 23, 13.5, "none", p[handle_color], 4.2, transform="rotate(15 -44 18)")
        # blades
        a.path("M -8 3 L 78 -20 L 70 -5 L -2 -1 Z", p["paper"], p["ink"], 2.9)
        a.path("M -8 -3 L 74 21 L 64 8 L 0 2 Z", p["paper2"], p["ink"], 2.9)
        a.line(14, -2, 58, -13, detail, 1.8, opacity=0.35)
        a.circle(0, 0, 6.2, p["saffron"], p["ink"], 2.5)
        a.circle(0, 0, 2.2, p["paper"], "ink", 1.6)


def scene_toolkit(theme: str, mono_font: Outliner) -> str:
    p = PALETTES[theme]
    detail = "#172444"
    good = "#2E7A62"
    a = Art(1200, 384, p, "Atelier flat-lay of the toolkit: an open ring-bound handbook with chart and chapter tabs, a curled paper ticker printing a build checklist, a stack of page blueprints with clip and washi tape, thread spools, scissors, a ruler, coffee and an ink bottle with a quill.")
    nf = mono_font

    def mtext(text, size, x, y, fill, anchor="start", tracking=0.0):
        d, _ = nf.path(text, size, x, y, tracking, anchor)
        a.path(d, fill, None, 0)

    # soft floor marks (short, never a plate)
    ground(a, 350, [(26, 126), (150, 330), (360, 540), (720, 850), (990, 1170)], sw=2.2, opacity=0.22)

    # ===================== open handbook =================================
    with a.g("translate(190 198) rotate(-3.5)"):
        # chapter tabs peeking from the right edge
        for i, (ty, col) in enumerate([(-44, "coral"), (-16, "saffron"), (12, "periwinkle"), (40, "sage")]):
            a.rect(128, ty, 28, 20, 5, p[col], p["ink"], 2.6)
        # cover
        a.path("M -146 -80 C -98 -92 -42 -84 0 -62 C 42 -84 98 -92 146 -80 L 150 84 C 100 75 44 86 0 106 C -44 86 -100 75 -150 84 Z",
               p["olive"], p["ink"], 3.4)
        # page stack edges
        a.path("M -140 86 C -96 77 -44 86 -2 104 C 44 86 100 77 144 84", "none", p["ink"], 2.6)
        a.path("M -136 79 C -94 71 -44 80 -2 96 C 44 80 96 71 140 78", "none", p["paper2"], 4.0)
        # left & right pages
        a.path("M -136 -72 C -92 -82 -42 -74 -4 -54 L -4 90 C -44 74 -94 66 -140 76 Z", p["paper"], p["ink"], 2.9)
        a.path("M 136 -72 C 92 -82 42 -74 4 -54 L 4 90 C 44 74 94 66 140 76 Z", p["paper"], p["ink"], 2.9)
        a.line(0, -58, 0, 95, "ink", 2.6)
        # inner margin shading
        a.path("M -14 -52 L -14 86 M 14 -52 L 14 86", "none", detail, 1.8, opacity=0.18)
        # left page content
        a.rect(-116, -54, 32, 5.5, 2.5, KICKER_PAPER, None)
        a.rect(-116, -42, 76, 9.5, 4, detail, None)
        a.rect(-116, -26, 54, 9.5, 4, detail, None)
        # figure panel
        a.rect(-116, -4, 94, 52, 7, p["butter"], detail, 2.2)
        a.line(-110, 36, -28, 36, detail, 1.8, opacity=0.55)
        for gx in (-92, -70, -48):
            a.line(gx, 10, gx, 36, detail, 1.6, opacity=0.2)
        for bx, bh, col in [(-106, 17, "coral"), (-84, 27, "olive"), (-62, 20, "periwinkle_deep"), (-40, 32, "coral")]:
            a.path(f"M {bx} 36 L {bx} {36 - bh} L {bx + 13} {36 - bh} L {bx + 13} 36 Z", p[col], detail, 1.9)
        a.path("M -116 60 L -30 60 M -116 69 L -48 69 M -116 78 L -40 78", "none", detail, 2.1, opacity=0.4)
        # right page content
        for idx, (ry, col) in enumerate([(-42, "coral"), (-2, "olive"), (38, "periwinkle_deep")]):
            a.rect(18, ry, 10, 10, 3, p[col], detail, 1.8)
            a.rect(36, ry + 1, 52, 6.5, 3, detail, None)
            a.path(f"M 18 {ry + 16} L 120 {ry + 16} M 18 {ry + 24} L 106 {ry + 24} M 18 {ry + 32} L 112 {ry + 32}",
                   "none", detail, 2.0, opacity=0.4)
        a.circle(124, 72, 4.5, p["coral"], detail, 1.8)
        a.star4(122, -54, 8, p["saffron"])
        # ribbon bookmark
        a.path("M -9 94 L 5 94 L 5 136 L -2 128 L -9 136 Z", p["coral"], p["ink"], 2.5)
        a.line(-2, 100, -2, 124, detail, 1.6, opacity=0.35)
    # tiny gold corner
    a.star4(64, 126, 8, p["saffron"])

    # ===================== coffee cup ====================================
    a.ellipse(356, 114, 33, 8, p["butter"], p["ink"], 2.6)
    a.path("M 334 76 L 378 76 L 372 108 C 370 115 342 115 340 108 Z", p["paper"], p["ink"], 2.9)
    a.path("M 377 83 C 394 81 395 100 375 100", "none", p["ink"], 2.8)
    a.ellipse(356, 76, 22, 6.2, p["ochre"], p["ink"], 2.4)
    a.path("M 349 67 C 341 56 357 49 351 37", "none", p["ink"], 2.0, opacity=0.5)
    a.path("M 364 66 C 357 55 373 48 365 34", "none", p["ink"], 2.0, opacity=0.5)

    # ===================== ticker / terminal tape =========================
    with a.g("translate(494 184) rotate(1.2)"):
        # paper body
        a.path("M -86 -110 L 86 -110 L 88 100 L -88 100 Z", p["paper"], p["ink"], 3.2)
        # perforation lines
        a.path("M -86 -102 L 86 -102 M -87 92 L 87 92", "none", detail, 1.8, dash="2 6", opacity=0.55)
        # top roll
        a.rect(-102, -140, 204, 34, 17, p["paper2"], p["ink"], 3.2)
        a.path("M -80 -121 C -74 -133 -56 -130 -54 -120 C -52 -112 -62 -108 -68 -114", "none", detail, 2.2)
        a.path("M 58 -124 C 84 -124 84 -112 58 -112", "none", detail, 1.8, opacity=0.35)
        a.line(-72, -140, -72, -108, detail, 1.8, opacity=0.35)
        # bottom roll
        a.rect(-102, 96, 204, 34, 17, p["paper2"], p["ink"], 3.2)
        a.path("M 80 113 C 74 101 56 104 54 114 C 52 122 62 126 68 120", "none", detail, 2.2)
        a.path("M -58 106 C -84 106 -84 118 -58 118", "none", detail, 1.8, opacity=0.35)
        a.line(72, 96, 72, 128, detail, 1.8, opacity=0.35)
        # header
        for i, col in enumerate(["coral", "saffron", "olive"]):
            a.circle(-68 + i * 12, -86, 4.0, p[col], detail, 1.8)
        a.line(-32, -86, 26, -86, detail, 2.4, opacity=0.45)
        a.star4(68, -86, 7, p["saffron"])
        # prompt line
        mtext(">_ selftest", 18, -70, -52, detail)
        pw = nf.width(">_ selftest", 18)
        a.rect(-70 + pw + 7, -66, 9, 16, 2, p["coral"], None)
        a.line(-70, -36, 72, -36, detail, 1.8, dash="3 6", opacity=0.45)
        # checklist rows
        rows = [("README", "ok", False), ("site", "ok", False), ("audit", "ok", False), ("selftest", "ok", True)]
        for i, (lab, st, hot) in enumerate(rows):
            yy = -12 + i * 27
            if hot:
                a.rect(-77, yy - 17, 154, 27, 8, p["butter"], detail, 2.0)
            a.circle(-62, yy - 5, 7.4, good, detail, 2.0)
            a.path(f"M -66 {yy - 5} l 3.4 3.6 l 5.6 -6.6", "none", "#FFF8E8", 2.4)
            mtext(lab, 14.5, -47, yy, detail)
            mtext(st, 14.5, 62, yy, good if not hot else detail, anchor="end")
        # tiny stamp
        a.circle(-64, 78, 5.0, p["coral"], detail, 1.8)

    # ===================== blueprint stack ===============================
    with a.g("translate(898 184)"):
        # back sheet
        with a.g("rotate(8 0 0)"):
            a.rect(-72, -108, 148, 208, 10, p["peach"], p["ink"], 2.8)
            a.rect(-56, -92, 116, 176, 7, "none", detail, 1.8, dash="5 6", opacity=0.5)
            a.path("M -46 -60 L 46 -60 M -46 -50 L 20 -50", "none", detail, 2.2, opacity=0.4)
            a.star4(44, 68, 8, p["coral"])
            # a scalloped pattern strip
            a.path("M -52 40 q 10 -12 20 0 q 10 -12 20 0 q 10 -12 20 0 q 10 -12 20 0", "none", detail, 2.0, opacity=0.5)
        # middle sheet
        with a.g("rotate(-5.5 0 0)"):
            a.rect(-78, -106, 154, 210, 10, p["periwinkle"], p["ink"], 3.0)
            a.rect(-60, -86, 118, 14, 5, p["paper"], detail, 1.9, opacity=0.8)
            a.rect(-60, -64, 82, 44, 6, p["paper"], detail, 1.9, opacity=0.8)
            a.rect(-60, -12, 34, 40, 5, p["paper"], detail, 1.9, opacity=0.8)
            a.rect(-18, -12, 70, 40, 5, p["paper"], detail, 1.9, opacity=0.8)
            a.path("M -48 -26 l 4 4 l 8 -9", "none", good, 2.4)
        # front sheet
        with a.g("rotate(2 0 0)"):
            # corner crop marks
            for cx, cy, sx, sy in [(-90, -120, 1, 1), (92, -120, -1, 1), (-90, 122, 1, -1), (92, 122, -1, -1)]:
                a.path(f"M {cx + 12 * sx} {cy} L {cx} {cy} L {cx} {cy + 12 * sy}", "none", detail, 2.0, opacity=0.6)
            a.rect(-80, -110, 160, 224, 11, p["paper"], p["ink"], 3.3)
            # washi tape
            with a.g("translate(0 -112) rotate(-4)"):
                a.rect(-27, -8, 54, 17, 2, p["butter"], p["ink"], 2.2)
                a.path("M -27 0 L 27 0", "none", detail, 1.6, dash="5 5", opacity=0.3)
            # wireframe content
            a.rect(-60, -88, 32, 5, 2.5, KICKER_PAPER, None)
            a.rect(-60, -76, 84, 9.5, 4, detail, None)
            a.rect(-60, -61, 58, 9.5, 4, detail, None)
            a.line(-60, -44, 44, -44, detail, 2.4, opacity=0.45)
            # badges row
            a.rect(-60, -34, 28, 11, 5.5, p["olive"], detail, 1.7)
            a.rect(-28, -34, 24, 11, 5.5, p["coral"], detail, 1.7)
            a.rect(0, -34, 22, 11, 5.5, p["butter"], detail, 1.7)
            a.rect(26, -34, 22, 11, 5.5, p["periwinkle"], detail, 1.7)
            # cards
            a.rect(-60, -15, 62, 54, 7, p["butter"], detail, 2.1)
            a.circle(-21, 10, 8, p["coral"], detail, 2.0)
            a.path("M -66 35 C -50 20 -36 22 -26 28 C -16 22 -4 24 8 36 L 8 39 L -60 39 Z", p["olive"], detail, 2.0)
            a.rect(8, -15, 52, 24, 7, p["sage"], detail, 2.1)
            a.circle(20, -3, 4.2, detail, None)
            a.line(29, -5, 50, -5, detail, 2.0, opacity=0.5)
            a.line(29, 0, 44, 0, detail, 2.0, opacity=0.5)
            a.rect(8, 15, 52, 24, 7, p["periwinkle"], detail, 2.1)
            a.line(16, 24, 44, 24, detail, 2.0, opacity=0.5)
            a.line(16, 30, 36, 30, detail, 2.0, opacity=0.5)
            # table block
            a.rect(-60, 47, 120, 44, 7, p["paper2"], detail, 2.1)
            a.path("M -60 61 L 60 61 M -60 76 L 60 76 M -2 61 L -2 91", "none", detail, 1.8, opacity=0.55)
            for ry, rx0 in [(66, -52), (82, -52)]:
                a.path(f"M {rx0} {ry} l 4 4 l 7 -8", "none", good, 2.4)
            a.line(10, 68, 46, 68, detail, 2.0, opacity=0.4)
            a.line(10, 84, 38, 84, detail, 2.0, opacity=0.4)
            a.line(-52, 100, 18, 100, detail, 2.2, opacity=0.4)
            a.star4(50, 100, 6.5, p["coral"])
        # binder clip on top
        with a.g("translate(40 -114) rotate(4)"):
            a.path("M -14 -14 C -14 -28 14 -28 14 -14", "none", p["ink"], 2.8)
            a.path("M -8 -16 C -8 -24 8 -24 8 -16", "none", p["ink"], 2.2)
            a.rect(-19, -12, 38, 24, 5, p["saffron"], p["ink"], 2.8)
            a.circle(0, 0, 4.2, p["paper"], detail, 2.0)

    # ===================== spools + thread ================================
    # coral spool near the book
    with a.g("translate(370 312) rotate(-14)"):
        a.rect(-15, -21, 30, 42, 5, p["coral"], p["ink"], 3.0)
        a.rect(-22, -28, 44, 9, 4, p["butter"], p["ink"], 2.7)
        a.rect(-22, 19, 44, 9, 4, p["butter"], p["ink"], 2.7)
        a.path("M -10 -12 L 10 -12 M -10 -2 L 10 -2 M -10 8 L 10 8", "none", detail, 1.9, opacity=0.45)
    with a.g("translate(402 336) rotate(12)"):
        a.rect(-12, -16, 24, 32, 4, p["periwinkle"], p["ink"], 2.8)
        a.rect(-18, -22, 36, 8, 3.5, p["paper"], p["ink"], 2.5)
        a.rect(-18, 14, 36, 8, 3.5, p["paper"], p["ink"], 2.5)
        a.path("M 0 -16 C 40 2 70 -26 112 -20", "none", p["periwinkle_deep"], 2.6)
    # loose coral thread with a loop
    a.path("M 358 292 C 330 250 300 306 318 322 C 334 336 360 332 390 336 C 470 350 520 290 590 316 C 678 350 756 320 806 278",
           "none", p["coral"], 2.8, dash="1 0")
    a.path("M 590 316 C 606 330 614 322 608 312", "none", p["coral"], 2.8)

    # ===================== scissors + ruler ==============================
    _scissors(a, 628, 334, 0.85, -9, "coral")
    with a.g("translate(770 344) rotate(-14)"):
        a.rect(-84, -13, 168, 26, 6, p["butter"], p["ink"], 3.0)
        for i in range(14):
            tx = -72 + i * 11
            a.line(tx, -11, tx, -4 if i % 2 == 0 else -7, detail, 1.9)
        a.line(-80, 4, 80, 4, detail, 1.6, opacity=0.35)

    # ===================== ink bottle + quill =============================
    with a.g("translate(1088 286)"):
        # bottle body
        a.path("M -31 40 L -31 -2 C -31 -14 -21 -18 -17 -28 L -17 -42 L 17 -42 L 17 -28 C 21 -18 31 -14 31 -2 L 31 40 C 31 50 20 54 0 54 C -20 54 -31 50 -31 40 Z",
               p["periwinkle"], p["ink"], 3.3)
        # ink fill
        a.path("M -25 40 L -25 6 C -14 12 14 12 25 6 L 25 40 C 25 46 16 48 0 48 C -16 48 -25 46 -25 40 Z",
               detail, detail, 2.2)
        a.path("M -18 22 C -14 28 -8 30 -2 30", "none", p["paper"], 2.6, opacity=0.45)
        # label
        a.rect(-19, 14, 38, 22, 5, p["paper"], detail, 2.2)
        a.star4(0, 25, 7, p["coral"])
        # neck / rim / cork
        a.rect(-17, -44, 34, 10, 3, p["paper"], p["ink"], 2.8)
        a.rect(-21, -54, 42, 12, 4, p["saffron"], p["ink"], 2.8)
        a.rect(-12, -68, 24, 16, 4, p["ochre"], p["ink"], 2.8)
        # quill feather
        a.path("M 6 -64 C 16 -112 46 -158 96 -184 C 104 -150 88 -108 56 -84 C 40 -72 22 -64 6 -64 Z",
               p["paper"], p["ink"], 3.2)
        a.path("M 10 -66 C 32 -104 60 -142 90 -172", "none", detail, 2.4)
        a.path("M 38 -116 L 28 -118 M 48 -110 L 66 -116 M 62 -134 L 52 -140 M 70 -128 L 90 -136 M 78 -150 L 72 -158", "none", detail, 2.0, opacity=0.6)
        a.path("M 6 -64 L -6 -30 L -2 -8", "none", p["ink"], 2.8)
        a.path("M 96 -184 C 104 -150 88 -108 56 -84 C 62 -104 72 -130 84 -150 Z", p["saffron"], None, opacity=0.38)
        a.star4(-56, -24, 9, p["saffron"])
        a.plus(54, 36, 6, p["coral"], 2.4)

    # paper clips floating top-right
    with a.g("translate(1042 76) rotate(-24)"):
        a.path("M -22 2 C -22 -18 12 -22 16 -4 C 20 12 -6 20 -14 6 C -20 -4 -8 -12 0 -6 C 6 0 0 8 -4 6",
               "none", p["coral"], 3.2)
    with a.g("translate(1108 82) rotate(18)"):
        a.path("M -20 4 C -22 -14 10 -18 14 -2 C 18 12 -6 18 -12 6 C -16 -2 -6 -10 0 -5 C 5 0 0 6 -3 5",
               "none", p["olive"], 3.2)
    # pins & confetti
    pin(a, 1002, 152, p["coral"], -18, 0.86)
    pin(a, 1016, 300, p["saffron"], 22, 0.86)
    pin(a, 1156, 164, p["olive"], 10, 0.86)
    a.star4(784, 76, 9, p["coral"])
    a.star4(852, 54, 6, p["saffron"])
    a.star4(292, 66, 7, p["olive"])
    a.circle(1004, 62, 4.2, p["periwinkle_deep"])
    a.plus(730, 86, 6, p["ink"], 2.3)
    a.plus(52, 226, 6, p["coral"], 2.3)
    a.circle(60, 312, 5, p["saffron"])
    return a.render()


# ---------------------------------------------------------------------------
# 05 · START HERE (closing spot illustration)
# ---------------------------------------------------------------------------

def scene_start(theme: str, mono_font: Outliner) -> str:
    p = PALETTES[theme]
    detail = "#172444"
    a = Art(1000, 264, p, "A paper crane waves beside a looping stitched trail that carries a paper plane toward a small terminal card reading >_ build --check.")
    nf = mono_font

    ground(a, 248, [(34, 250), (300, 520), (680, 930)], sw=2.2, opacity=0.25)

    # looping thread
    trail = ("M 236 232 C 318 252 388 204 368 152 C 350 106 282 118 300 164 C 318 206 424 190 504 132 "
             "C 566 86 654 110 724 94 C 780 80 800 58 834 44")
    a.path(trail, "none", p["coral"], 3.0)

    # crane waving
    crane(a, 178, 246, 0.78, wing="up")

    # paper plane
    with a.g("translate(814 38) rotate(-9) scale(1.05)"):
        a.path("M 0 30 L 110 0 L 50 46 L 32 35 Z", p["paper"], p["ink"], 3.2)
        a.path("M 32 35 L 50 46 L 32 74 Z", p["butter"], p["ink"], 2.9)
        a.path("M 32 35 L 110 0", "none", detail, 2.2, opacity=0.55)
        a.path("M 10 30 L 48 19", "none", p["coral"], 3.2)

    # terminal card
    with a.g("translate(724 144) rotate(5)"):
        a.rect(9, 10, 198, 92, 17, p["periwinkle"], p["ink"], 2.8)
        a.rect(0, 0, 198, 92, 17, p["paper"], p["ink"], 3.3)
        a.path("M 17 0 L 181 0 C 190 0 198 8 198 17 L 198 28 L 0 28 L 0 17 C 0 8 8 0 17 0 Z", p["paper2"], p["ink"], 2.8)
        a.line(0, 28, 198, 28, "ink", 2.4)
        for i, col in enumerate(["coral", "saffron", "olive"]):
            a.circle(19 + i * 14, 15, 4.2, p[col], p["ink"], 1.9)
        a.rect(66, 8, 112, 13, 6.5, p["paper"], p["detail"], 1.8)
        # prompt
        d, w = nf.path(">_", 22, 18, 56, 0, "start")
        a.path(d, KICKER_PAPER, None, 0)
        d2, w2 = nf.path("build --check", 15.5, 58, 55, 0, "start")
        a.path(d2, detail, None, 0)
        a.rect(58 + w2 + 6, 42, 8, 15, 2, p["coral"], None)
        a.line(18, 68, 180, 68, detail, 1.8, dash="3 6", opacity=0.4)
        for i, col in enumerate(["olive", "coral", "periwinkle_deep", "saffron"]):
            a.rect(18 + i * 42, 77, 34, 6, 3, p[col], detail, 1.6)

    # confetti / sparkles
    a.star4(382, 64, 9, p["saffron"])
    a.star4(556, 92, 6.5, p["coral"])
    a.star4(668, 42, 7.5, p["olive"])
    a.star4(956, 126, 9, p["saffron"])
    a.plus(452, 226, 6, p["ink"], 2.3)
    a.plus(612, 226, 5, p["coral"], 2.3)
    a.circle(478, 110, 4.2, p["periwinkle_deep"])
    a.circle(938, 78, 4.6, p["coral"])
    a.circle(956, 206, 4.0, p["olive"])
    return a.render()
