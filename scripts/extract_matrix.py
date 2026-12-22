#!/usr/bin/env python3
"""extract_matrix.py — build an interactive evidence-matrix dataset from a LaTeX manuscript.

Designed for papers whose evidence matrix is written as

    \\newcommand{\\EvidenceMatrixRows}{%
      Report~\\cite{key} & \\hyperlink{cell-key-dim1-A}{T}/\\hyperlink{cell-key-dim1-B}{C} & ... \\\\
    }

and whose witness appendix contains one \\hypertarget per cell:

    \\hypertarget{cell-key-dim1-A}{\\textbf{Dim 1 A.}} Description. \\href{URL}{Locator} [\\textsf{mech-id}].

Usage:
    python3 extract_matrix.py main.tex --out evidence-matrix.json
    python3 extract_matrix.py main.tex --out evidence-matrix.json --check   # exit 1 if out of date
    python3 extract_matrix.py main.tex --stats-only

The parser is deliberately dependency-free and fails loudly if hyperlinks and
hypertargets do not pair up 1:1.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

DEFAULT_COLUMNS = ["dim1", "dim2", "dim3", "dim4", "dim5", "dim6", "dim7"]

LATEX_MACROS = {
    r"\textsf": "",
}


def clean_latex(s: str) -> str:
    """Turn a small LaTeX fragment into readable plain text (enough for JSON/websites)."""
    s = s.strip()
    for macro, repl in LATEX_MACROS.items():
        s = s.replace(macro, repl)
    # accents used in names (Gödel, etc.)
    s = re.sub(r'\\"\{?([a-zA-Z])\}?', lambda m: {"o": "ö", "u": "ü", "a": "ä", "e": "ë", "i": "ï"}.get(m.group(1), m.group(1)), s)
    s = re.sub(r"\\'\{?([a-zA-Z])\}?", lambda m: {"e": "é", "a": "á", "i": "í", "o": "ó", "u": "ú"}.get(m.group(1), m.group(1)), s)
    s = s.replace(r"\&", "&").replace(r"\%", "%").replace(r"\_", "_").replace("---", "—").replace("--", "–")
    s = s.replace("~", " ").replace("{}", "")
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)  # drop remaining commands
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_matrix_rows(block: str) -> list[str]:
    rows = []
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("%"):
            continue
        if line.endswith(r"\\"):
            line = line[:-2].rstrip()
        # drop trailing \midrule / \bottomrule if glued to the last row
        line = re.sub(r"\\(midrule|bottomrule|toprule|hline)\s*$", "", line).rstrip()
        if "&" in line:
            rows.append(line)
    return rows


def parse_matrix(tex: str, columns: list[str]):
    m = re.search(r"\\newcommand\{\\EvidenceMatrixRows\}\{%?\s*\n(.*?)\n\}", tex, flags=re.S)
    if not m:
        raise SystemExit("error: \\newcommand{\\EvidenceMatrixRows}{...} block not found")
    rows = split_matrix_rows(m.group(1))
    hyperlinks = []
    reports = []
    for row in rows:
        parts = [p.strip() for p in row.split("&")]
        head = parts[0]
        cites = re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", head)
        cite_keys = [c.strip() for c in cites[-1].split(",")] if cites else []
        key = cite_keys[0] if cite_keys else re.sub(r"[^a-z0-9]+", "", head.lower())[:16]
        name = clean_latex(re.sub(r"~?\\cite(?:\[[^\]]*\])?\{[^}]+\}", "", head))
        cells = OrderedDict((c, []) for c in columns)
        for idx, col in enumerate(columns):
            if idx + 1 >= len(parts):
                continue
            cell = parts[idx + 1]
            for ck, ccol, ccode in re.findall(r"\\hyperlink\{cell-([A-Za-z0-9]+)-([a-z]+)-([A-Z])\}", cell):
                hyperlinks.append((ck, ccol, ccode))
                if ck != key:
                    raise SystemExit(f"error: hyperlink key {ck} does not match row key {key} in row '{name}'")
                if ccol != col:
                    raise SystemExit(f"error: hyperlink column {ccol} placed in column {col} for {key}")
                cells[col].append({"code": ccode})
        reports.append({"key": key, "name": name, "cite_keys": cite_keys, "cells": cells})
    return reports, hyperlinks


def parse_atlas(tex: str):
    start = tex.find("\\section{Primary Witnesses for the Evidence Matrix}")
    if start < 0:
        raise SystemExit("error: appendix section 'Primary Witnesses for the Evidence Matrix' not found")
    nxt = re.search(r"\\section\{", tex[start + 10:])
    body = tex[start: start + 10 + nxt.start()] if nxt else tex[start:]
    witnesses = {}
    current_report = None
    for line in body.splitlines():
        sm = re.match(r"\s*\\subsection\*\{([^}]*)\}", line)
        if sm:
            current_report = sm.group(1)
            continue
        for tm in re.finditer(r"\\hypertarget\{(cell-[^}]+)\}", line):
            cid = tm.group(1)
            tail = line[tm.end():]
            label_m = re.match(r"\{(?:\\textbf\{([^}]*)\})?", tail)
            label = clean_latex(label_m.group(1)) if (label_m and label_m.group(1)) else ""
            rest = tail[label_m.end():] if label_m else tail
            href_m = re.search(r"\\href\{(https?://[^}]+)\}\{([^}]*)\}", rest)
            url = href_m.group(1) if href_m else ""
            locator = clean_latex(href_m.group(2)) if href_m else ""
            if href_m:
                desc_part = rest[: href_m.start()]
            else:
                desc_part = rest
            mech_m = re.search(r"\[\s*\\textsf\{([^}]*)\}\s*\]", line)
            mech = mech_m.group(1) if mech_m else ""
            desc = clean_latex(desc_part)
            # strip a trailing bracketed mechanism tag, if any survived cleaning
            desc = re.sub(r"\[[^\]]*\]\.?\s*$", "", desc).strip()
            witnesses[cid] = {
                "label": label,
                "desc": desc,
                "locator": locator,
                "url": url,
                "mech": mech,
                "atlas_report": clean_latex(current_report or ""),
            }
    return witnesses


def build(tex_path: Path, columns: list[str]):
    tex = tex_path.read_text(encoding="utf-8", errors="ignore")
    reports, hyperlinks = parse_matrix(tex, columns)
    witnesses = parse_atlas(tex)

    missing = []
    for key, col, code in hyperlinks:
        cid = f"cell-{key}-{col}-{code}"
        w = witnesses.get(cid)
        if not w:
            missing.append(cid)
            continue
        target = None
        for col_list in reports:
            if col_list["key"] == key:
                target = col_list
                break
        if target is None:
            continue
        for entry in target["cells"][col]:
            if entry["code"] == code:
                entry.update({k: w[k] for k in ("label", "desc", "locator", "url", "mech")})
    if missing:
        raise SystemExit(f"error: {len(missing)} hyperlink(s) have no \\hypertarget witness, e.g. {missing[:5]}")
    unused = sorted(set(witnesses) - {f"cell-{k}-{c}-{x}" for k, c, x in hyperlinks})
    extra = {}
    for cid in unused:
        w = witnesses[cid]
        # parse key / column / code from the right (keys may contain hyphens)
        core = cid[len("cell-"):]
        parts = core.rsplit("-", 2)
        if len(parts) != 3:
            continue
        k, col, code = parts
        extra.setdefault((k, col), []).append({"code": code, **{x: w[x] for x in ("label", "desc", "locator", "url", "mech")}})
    # attach any orphans (not part of the printed matrix) so nothing is silently lost
    for r in reports:
        for col in columns:
            for e in extra.get((r["key"], col), []):
                r["cells"][col].append(e)

    data = OrderedDict(
        schema_version=1,
        generated_from=tex_path.name,
        columns=columns,
        reports=reports,
    )
    stats = {
        "reports": len(reports),
        "cells": len(hyperlinks),
        "unique_cells": len({f"{k}-{c}-{x}" for k, c, x in hyperlinks}),
        "witnesses_in_atlas": len(witnesses),
        "orphan_witnesses_attached": len(unused),
        "per_column": dict(Counter(c for _, c, _ in hyperlinks)),
        "codes": dict(Counter(x for _, _, x in hyperlinks)),
        "without_url": sum(1 for r in reports for c in columns for e in r["cells"][c] if not e.get("url")),
        "without_locator": sum(1 for r in reports for c in columns for e in r["cells"][c] if not e.get("locator")),
    }
    return data, stats


def canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=False)


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract an evidence matrix (reports x columns x witness cells) from LaTeX.")
    ap.add_argument("tex", help="path to main.tex")
    ap.add_argument("--out", help="output JSON path")
    ap.add_argument("--columns", default=",".join(DEFAULT_COLUMNS), help="comma-separated column ids")
    ap.add_argument("--check", action="store_true", help="compare with --out and exit 1 if different")
    ap.add_argument("--stats-only", action="store_true", help="print stats, do not write output")
    args = ap.parse_args()

    columns = [c.strip() for c in args.columns.split(",") if c.strip()]
    data, stats = build(Path(args.tex), columns)
    print(json.dumps(stats, ensure_ascii=False, indent=1))

    if args.stats_only:
        return 0
    if not args.out:
        print("error: --out is required unless --stats-only is given", file=sys.stderr)
        return 2
    out = Path(args.out)
    text = canonical(data)
    if args.check:
        if not out.exists():
            print(f"error: {out} does not exist; run without --check first", file=sys.stderr)
            return 1
        same = out.read_text(encoding="utf-8").rstrip("\n") == text.rstrip("\n")
        print("up to date" if same else f"out of date: {out} differs from freshly extracted data")
        return 0 if same else 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
