"""Recurring illustrated motifs for the Survey Repo Builder README."""
from __future__ import annotations

from artlib import Art, Group, n


def crane(art: Art, x: float, y: float, scale: float = 1.0, *, flip: bool = False,
          wing: str = "up", beret: bool = True, scarf: bool = True,
          scarf_color: str | None = None, wing_color: str | None = None,
          far_wing_color: str | None = None, tail_color: str | None = None, boots: bool = True,
          tilt: float = 0.0, legs: str = "stand") -> None:
    """The atelier crane: an origami scholar in round glasses, beret and scarf.

    Local coordinates: origin at ground between the feet, facing right.
    Approx. bounds: x [-155, 195], y [-300, 12].  All strokes stay inside.
    """
    p = art.p
    ink, detail, paper = p["ink"], p["detail"], p["paper"]
    coral = scarf_color or p["periwinkle"]
    tail_fill = tail_color or p["coral"]
    saffron = wing_color or p["saffron"]
    sage = far_wing_color or p["sage"]
    paper2 = p["paper2"]

    sx = -scale if flip else scale
    tf = f"translate({n(x)} {n(y)}) rotate({n(tilt)}) scale({n(sx)} {n(scale)})"
    with art.g(tf):
        # --- far wing (behind body) --------------------------------------
        if wing == "up":
            art.path("M -10 -142 C 8 -192 34 -230 76 -254 C 86 -214 72 -164 48 -128 C 28 -132 8 -136 -10 -142 Z",
                     sage, "ink", 3.2)
            art.path("M 4 -146 C 18 -188 38 -218 66 -238", "none", "detail", 2.0, opacity=0.65)
        elif wing == "back":
            art.path("M -14 -142 C 10 -182 44 -206 86 -212 C 84 -178 62 -148 36 -128 C 18 -130 2 -134 -14 -142 Z",
                     sage, "ink", 3.2)
        else:  # folded
            art.path("M -12 -142 C 8 -172 36 -188 70 -186 C 64 -160 48 -138 30 -124 C 12 -128 -2 -134 -12 -142 Z",
                     sage, "ink", 3.2)

        # --- scarf tails (behind body & wing) ----------------------------
        if scarf:
            art.path("M 56 -188 C 24 -206 -12 -166 -48 -196 C -62 -208 -80 -214 -98 -206 L -94 -189 C -78 -196 -66 -190 -54 -180 C -18 -150 20 -184 58 -164 Z",
                     coral, "ink", 3.0)
            art.path("M 55 -174 C 28 -184 6 -166 -18 -172 L -15 -157 C 8 -151 30 -164 58 -156 Z",
                     p["butter"], "ink", 2.8)
            art.path("M 24 -188 C 0 -190 -18 -180 -40 -196", "none", "detail", 2.0, opacity=0.6)

        # --- tail ---------------------------------------------------------
        art.path("M -50 -128 C -88 -144 -120 -168 -152 -178 C -144 -142 -124 -104 -82 -80 C -66 -94 -56 -110 -50 -128 Z",
                 tail_fill, "ink", 3.2)
        art.path("M -62 -120 C -90 -130 -114 -146 -136 -160", "none", "detail", 2.1, opacity=0.7)
        art.path("M -66 -104 L -78 -97 M -76 -112 L -88 -104", "none", "detail", 1.8, opacity=0.5)

        # --- legs & little boots -----------------------------------------
        if legs == "stand":
            back_leg = "M -16 -84 C -20 -62 -20 -42 -18 -22 L -12 -10"
            front_leg = "M 12 -84 C 14 -62 22 -42 22 -22 L 22 -10"
            art.path(back_leg, "none", "ink", 4.2)
            art.path(front_leg, "none", "ink", 4.2)
            # back boot
            art.path("M -22 -12 C -28 -8 -27 1 -18 2 L 4 2 C 11 2 11 -4 4 -5 L -9 -6 C -13 -8 -17 -11 -22 -12 Z",
                     p["olive"] if boots else paper, "ink", 2.6)
            # front boot
            art.path("M 12 -12 C 6 -8 7 1 16 2 L 38 2 C 45 2 45 -4 38 -5 L 25 -6 C 21 -8 17 -11 12 -12 Z",
                     p["olive"] if boots else paper, "ink", 2.6)
            art.path("M 30 -5 L 39 2 M -1 -5 L 6 2", "none", "ink", 2.0)
        elif legs == "walk":
            art.path("M -14 -84 C -28 -62 -34 -42 -30 -24 L -34 -10", "none", "ink", 4.2)
            art.path("M 12 -84 C 26 -66 38 -52 46 -36 L 46 -16", "none", "ink", 4.2)
            art.path("M -44 -12 C -50 -8 -50 1 -42 2 L -20 2 C -13 2 -13 -4 -20 -5 L -31 -6 Z",
                     p["olive"], "ink", 2.6)
            art.path("M 36 -18 C 30 -14 31 -5 40 -4 L 60 -4 C 67 -4 67 -10 60 -11 L 49 -12 Z",
                     p["olive"], "ink", 2.6)
        elif legs == "sit":
            art.path("M -10 -80 C 6 -74 22 -72 34 -56 L 36 -30", "none", "ink", 4.2)
            art.path("M 4 -82 C 20 -76 34 -68 48 -52 L 50 -28", "none", "ink", 4.2)
            art.path("M 26 -32 C 20 -28 21 -19 30 -18 L 52 -18 C 59 -18 59 -24 52 -25 L 41 -26 Z",
                     p["olive"], "ink", 2.6)

        # --- body ---------------------------------------------------------
        art.path("M -74 -112 C -70 -148 -28 -162 20 -152 C 58 -145 78 -122 73 -96 C 67 -66 34 -52 -2 -53 C -42 -54 -78 -78 -74 -112 Z",
                 paper, "ink", 3.4)
        # inner feather fold & pencil texture
        art.path("M -36 -137 C -24 -112 -22 -88 -29 -65", "none", "detail", 2.2, opacity=0.82)
        art.path("M 40 -70 C 52 -82 55 -98 48 -113", "none", "detail", 2.2, opacity=0.82)
        art.path("M -52 -82 q 8 5 15 5 M -44 -96 q 8 5 15 5 M -36 -110 q 7 4 13 4", "none", "detail", 1.9, opacity=0.5)
        art.path("M 6 -62 q 10 1 18 -2", "none", "detail", 1.8, opacity=0.45)

        # --- neck + head ---------------------------------------------------
        neck_d = "M 38 -138 C 72 -150 86 -182 82 -214 C 79 -230 86 -242 100 -248"
        art.path(neck_d, "none", "ink", 25.5)
        art.path(neck_d, "none", paper, 16.5)
        # little neck feather strokes
        art.path("M 85 -196 q 7 3 11 2 M 87 -180 q 6 3 10 2", "none", "detail", 1.8, opacity=0.42)

        # head
        art.path("M 78 -248 C 80 -265 95 -272 112 -268 C 129 -265 136 -253 132 -242 C 127 -229 109 -224 94 -228 C 82 -231 76 -239 78 -248 Z",
                 paper, "ink", 3.3)
        # beak
        art.path("M 127 -252 C 150 -250 172 -242 190 -228 C 166 -227 144 -231 122 -238 Z",
                 p["saffron"], "ink", 3.0)
        art.path("M 132 -241 C 148 -238 160 -234 174 -230", "none", "detail", 2.0)
        # blush + eye
        art.ellipse(103, -238, 8.5, 5.2, p["peach"])
        art.circle(108, -251, 4.1, detail)
        art.circle(109.6, -252.4, 1.35, "#FFFFFF")
        # oversized round glasses
        art.circle(108, -251, 17.5, p["glass"], None, 0, opacity=0.22)
        art.circle(108, -251, 17.5, "none", p["gold"], 3.3)
        art.path("M 125.5 -252 C 132 -255 137 -254 142 -250", "none", p["gold"], 3.0)
        art.path("M 90.8 -251 L 72 -246", "none", p["gold"], 3.0)

        # beret
        if beret:
            art.path("M 70 -264 C 74 -287 102 -297 128 -284 C 138 -279 137 -268 130 -264 C 110 -255 88 -255 70 -264 Z",
                     p["olive"], "ink", 3.0)
            art.path("M 70 -264 C 90 -258 112 -260 131 -269", "none", "detail", 2.0, opacity=0.75)
            art.path("M 101 -291 C 104 -299 109 -300 112 -297", "none", "ink", 2.6)
            art.circle(104, -281, 3.4, p["butter"])

        # --- scarf band + knot -------------------------------------------
        if scarf:
            art.path("M 47 -183 C 57 -198 83 -195 91 -173 C 86 -160 63 -156 49 -166 Z", coral, "ink", 3.0)
            art.path("M 57 -177 C 66 -185 78 -183 83 -174", "none", "detail", 2.0, opacity=0.55)
            art.circle(55, -173, 8.5, p["butter"], "ink", 2.8)
            art.circle(55, -173, 3.0, "none", "detail", 1.8, opacity=0.55)

        # --- front wing ----------------------------------------------------
        if wing == "up":
            art.path("M -4 -136 C -26 -188 -56 -252 -110 -304 C -130 -286 -132 -250 -121 -214 C -110 -176 -82 -142 -38 -122 C -26 -128 -14 -132 -4 -136 Z",
                     saffron, "ink", 3.4)
            art.path("M -14 -136 C -34 -180 -58 -228 -92 -274", "none", "detail", 2.3, opacity=0.82)
            art.path("M -40 -150 C -62 -168 -84 -190 -108 -224 M -56 -180 C -74 -188 -92 -202 -112 -228", "none", "detail", 1.8, opacity=0.5)
            art.path("M -108 -296 C -118 -282 -124 -264 -124 -246", "none", "ink", 2.2, opacity=0.65)
            art.path("M -88 -222 q 12 -4 20 -13 M -78 -186 q 10 -4 17 -12", "none", "detail", 1.9, opacity=0.5)
        elif wing == "back":
            art.path("M -12 -142 C -8 -190 10 -232 36 -260 C 48 -222 38 -170 22 -124 C 10 -130 -2 -136 -12 -142 Z",
                     saffron, "ink", 3.4)
            art.path("M -4 -142 C 2 -180 16 -216 28 -238", "none", "detail", 2.2, opacity=0.8)
        elif wing == "half":
            art.path("M -14 -142 C -34 -188 -54 -226 -86 -250 C -78 -202 -60 -154 -36 -122 C -28 -129 -22 -136 -14 -142 Z",
                     saffron, "ink", 3.4)
            art.path("M -28 -138 C -44 -178 -58 -208 -74 -230", "none", "detail", 2.2, opacity=0.8)
        else:  # folded
            art.path("M -14 -142 C -26 -164 -30 -184 -22 -200 C 4 -182 28 -156 40 -126 C 20 -128 2 -134 -14 -142 Z",
                     saffron, "ink", 3.4)
            art.path("M -8 -142 C -4 -160 6 -176 14 -186", "none", "detail", 2.2, opacity=0.8)

        # gentle ground shadow (a single ink stroke, never a filled oval)
        if legs == "stand":
            art.path("M -44 8 C -18 13 32 13 62 8", "none", "ink", 2.2, opacity=0.28)
