#!/usr/bin/env python3
"""latex_tables.py — dump every labelled LaTeX table (table / longtable) as clean rows.

Usage:
    python3 latex_tables.py paper/main.tex                 # list labels + row counts
    python3 latex_tables.py paper/main.tex --label tab:hot_main            # print rows
    python3 latex_tables.py paper/main.tex --json tables.json             # dump all tables

Why: single-paper companion repos should never hand-copy result tables. Dump the raw rows first,
then write a small table-specific parser (see references/single-paper-repo-playbook.md §2) with
headline assertions.

Handles: `table` and `longtable` environments keyed by `\\label{tab:...}`; longtables (data starts
after `\\endlastfoot`), rule commands (toprule/midrule/cmidrule/addlinespace/endhead/...), captions,
and light LaTeX-to-text cleanup. Stdlib only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CMD_WRAP = ["textcolor", "mathbf", "textbf", "textit", "emph", "texttt", "mbox", "textnormal", "textsc", "underline", "zwval"]


def strip_comments(tex: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


def clean(s: str) -> str:
    s = s.strip()
    changed = True
    while changed:
        changed = False
        for cmd in CMD_WRAP:
            new = re.sub(r"\\" + cmd + r"\{([^{}]*)\}", r"\1", s)
            if new != s:
                s, changed = new, True
        new = re.sub(r"\\textcolor\{[^{}]*\}\{([^{}]*)\}", r"\1", s)
        if new != s:
            s, changed = new, True
    s = re.sub(r"\\citep?\{[^}]*\}", "", s)
    s = re.sub(r"\\ref\{[^}]*\}|\\label\{[^}]*\}|\\eqref\{[^}]*\}", "", s)
    s = (s.replace(r"\pm", "±").replace(r"\le", "≤")
           .replace(r"\ge", "≥").replace(r"\to", "→").replace(r"\times", "×").replace(r"\,", " ")
           .replace(r"\;", " ").replace(r"\ ", " ").replace("~", " ").replace("$", ""))
    s = s.replace(r"\%", "%").replace(r"\&", "&").replace(r"\_", "_")
    for a, b in ((r"\mathcal{E}", "E"), (r"\mathcal{D}", "D"), (r"\mathcal{Y}", "Y"), (r"\mathcal{L}", "L"),
                 (r"\mathcal{F}", "F"), (r"\mathcal{A}", "A"), (r"\tau", "τ"), (r"\Delta", "Δ"),
                 (r"\delta", "δ"), (r"\alpha", "α"), (r"\lambda", "λ")):
        s = s.replace(a, b)
    s = re.sub(r"\\ne(?![a-zA-Z])", "≠", s)
    s = re.sub(r"\\in(?![a-zA-Z])", "∈", s)
    s = re.sub(r"\\multicolumn\{[^{}]*\}\{[^{}]*\}\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s.replace("---", "—").replace("--", "–").strip()


def table_blocks(tex: str) -> dict[str, str]:
    """Map label -> block body for every table / longtable environment."""
    out: dict[str, str] = {}
    for m in re.finditer(r"\\begin\{(table\*?|longtable)\}(.*?)\\end\{\1\}", tex, flags=re.S):
        body = m.group(2)
        for lab in re.finditer(r"\\label\{(tab:[^}]+)\}", body):
            out[lab.group(1)] = body
    return out


RULES = re.compile(
    r"\\(?:toprule|midrule|bottomrule|addlinespace(?:\[[^\]]*\])?|endfirsthead|endhead|endfoot|endlastfoot|"
    r"begin\{tabularx?\}|end\{tabularx?\}|centering|color\{[^}]*\}|footnotesize|small|scriptsize|"
    r"setlength\{[^}]*\}\{[^}]*\}|renewcommand\{[^}]*\}\{[^}]*\}|vspace\{[^}]*\}|"
    r"cmidrule(?:\([^)]*\))?\{[^}]*\})"
)


def rows_after_header(block: str) -> list[list[str]]:
    """Split a table block into data rows (list of cleaned cells), skipping header rows."""
    if r"\endlastfoot" in block:          # longtable: repeated header/footer lives before \endlastfoot
        body = block.split(r"\endlastfoot", 1)[1]
    else:
        m = re.search(r"\\midrule", block)
        if not m:
            return []
        body = block[m.end():]
    b = re.search(r"\\bottomrule", body)
    if b:
        body = body[: b.start()]
    out: list[list[str]] = []
    for raw in re.split(r"\\\\", body):
        chunk = RULES.sub(" ", raw).strip()
        chunk = re.sub(r"\\caption(?:\[[^\]]*\])?\{.*?\}", " ", chunk)
        chunk = re.sub(r"\\label\{[^}]*\}", " ", chunk)
        if "&" not in chunk:
            continue
        cells = [clean(c) for c in chunk.split("&")]
        if len(cells) < 2:
            continue
        if not any(re.search(r"\d", c) for c in cells):   # drop mid-table group headers without numbers
            continue
        out.append(cells)
    return out


def dump(tex_path: Path) -> dict[str, list[list[str]]]:
    raw = strip_comments(tex_path.read_text(encoding="utf-8", errors="ignore"))
    return {label: rows_after_header(block) for label, block in table_blocks(raw).items()}


def main() -> int:
    ap = argparse.ArgumentParser(description="Dump labelled LaTeX tables as JSON rows.")
    ap.add_argument("tex")
    ap.add_argument("--label", help="only show this tab: label")
    ap.add_argument("--json", help="write {label: rows} JSON here")
    args = ap.parse_args()
    tables = dump(Path(args.tex))
    if not tables:
        print("no labelled tables found (\\label{tab:...} inside table/longtable)", file=sys.stderr)
        return 1
    if args.json:
        Path(args.json).write_text(json.dumps(tables, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("wrote %s (%d tables)" % (args.json, len(tables)))
    if args.label:
        if args.label not in tables:
            print("unknown label %s; available: %s" % (args.label, ", ".join(sorted(tables))), file=sys.stderr)
            return 2
        for i, row in enumerate(tables[args.label], 1):
            print("%2d | %s" % (i, " | ".join(row)))
    elif not args.json:
        for label in sorted(tables):
            print("%-32s %3d rows  (%d cols in first row)" % (label, len(tables[label]), len(tables[label][0]) if tables[label] else 0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
