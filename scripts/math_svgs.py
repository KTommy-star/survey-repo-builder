#!/usr/bin/env python3
"""math_svgs.py — inline LaTeX-compiled formulas (MathJax SVG) into HTML or hand-built SVG.

Pipeline (see references/single-paper-repo-playbook.md §6):
    npm install mathjax-full@3
    python3 math_svgs.py compile formulas.json out.json      # calls tex2svg.js through node
    python3 math_svgs.py check out.json                      # duplicate-id / empty checks

Library use:
    from math_svgs import compile_formulas, render_tokens, embed
    tex = compile_formulas("formulas.json")                  # {key: {tex, display, label, svg}}
    html = render_tokens(template_html, tex)                 # replaces {{TEX:key}} -> <span class="math">svg</span>
    markup, width = embed(tex, "impact", x=874, y=434, height=30, color="#10203A")   # nested <svg> for teaser/boards

Rules baked in:
  * same key used twice -> 2nd occurrence gets its MJX-* ids renamed MJX{n}-* (ids stay unique);
  * embedding into a standalone .svg -> `xlink:href` is rewritten to `href` (else browsers fail to parse it as <img>);
  * fills use currentColor so dark/light themes need no second render.
"""
from __future__ import annotations

import argparse
import html as _html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compile_formulas(formulas_json: str | Path, out_json: str | Path | None = None) -> dict:
    formulas_json = Path(formulas_json).resolve()
    out_json = Path(out_json) if out_json else formulas_json.with_suffix(".out.json")
    out_json = out_json.resolve()
    js = HERE / "tex2svg.js"
    env = dict(os.environ)
    extra = [str(HERE / "node_modules"), str(Path.cwd() / "node_modules")]
    if env.get("NODE_PATH"):
        extra.append(env["NODE_PATH"])
    env["NODE_PATH"] = os.pathsep.join(extra)
    r = subprocess.run(["node", str(js), str(formulas_json), str(out_json)], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise SystemExit("tex2svg failed (did you run `npm install mathjax-full@3`?):\n" + (r.stderr or r.stdout)[-600:])
    return json.loads(out_json.read_text(encoding="utf-8"))


def render_tokens(src: str, tex: dict) -> str:
    """Replace {{TEX:key}} tokens with inline <span class="math">…svg…</span> (display adds ` is-display`)."""
    seen: dict[str, int] = {}

    def repl(m: re.Match) -> str:
        key = m.group(1)
        if key not in tex:
            raise SystemExit("unknown formula key: " + key)
        d = tex[key]
        n = seen.get(key, 0)
        seen[key] = n + 1
        svg = d["svg"] if n == 0 else d["svg"].replace("MJX-", "MJX%d-" % n)
        cls = "math is-display" if d.get("display") else "math"
        return '<span class="%s" role="img" aria-label="%s">%s</span>' % (
            cls, _html.escape(d.get("label") or key, quote=True), svg)

    out = re.sub(r"\{\{TEX:([A-Za-z0-9_]+)\}\}", repl, src)
    assert "{{TEX:" not in out, "unreplaced {{TEX:…}} token"
    return out


def embed(tex: dict, key: str, x: float, y: float, height: float, color: str = "#10203A", anchor: str = "start"):
    """Place formula `key` as a nested <svg> with top-left at (x, y), scaled to `height` px, colored `color`.

    Returns (markup, width). Use inside hand-written SVG boards / teaser / social card.
    """
    s = tex[key]["svg"]
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    _, _, w, h = [float(v) for v in vb.split()]
    inner = s[s.index(">") + 1: s.rindex("</svg>")]
    inner = inner.replace("xlink:href=", "href=").replace("currentColor", color)
    width = height * w / h
    if anchor == "end":
        x -= width
    elif anchor == "middle":
        x -= width / 2
    return ('<svg x="%.2f" y="%.2f" width="%.2f" height="%.2f" viewBox="%s" overflow="visible">%s</svg>'
            % (x, y, width, height, vb, inner)), width


def check(out_json: str | Path) -> int:
    tex = json.loads(Path(out_json).read_text(encoding="utf-8"))
    import collections
    ids, bad, xlink = [], 0, 0
    for k, d in tex.items():
        svg = d.get("svg", "")
        if "<svg" not in svg:
            print("FAIL empty svg:", k)
            bad += 1
        if "xlink:href" in svg:
            xlink += 1                      # expected from MathJax; embed() rewrites to href
        ids += re.findall(r'id="(MJX-[^"]+)"', svg)
    dup = [i for i, n in collections.Counter(ids).items() if n > 1]
    print("%d formulas, %d MJX ids, %d duplicate ids, %d empty (%d carry xlink:href; embed() rewrites to href)"
          % (len(tex), len(ids), len(dup), bad, xlink))
    return 1 if dup or bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Compile LaTeX formulas with MathJax and inline them.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("compile", help="formulas.json out.json")
    c.add_argument("formulas")
    c.add_argument("out")
    k = sub.add_parser("check", help="validate an out.json (ids, empties)")
    k.add_argument("out")
    args = ap.parse_args()
    if args.cmd == "compile":
        tex = compile_formulas(args.formulas, args.out)
        print("compiled %d formulas -> %s" % (len(tex), args.out))
        return 0
    return check(args.out)


if __name__ == "__main__":
    sys.exit(main())
