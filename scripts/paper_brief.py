#!/usr/bin/env python3
"""paper_brief.py — mine a LaTeX survey manuscript for repo/website copy material.

Usage:
    python3 paper_brief.py main.tex --out paper-brief.md
    python3 paper_brief.py main.tex --json paper-brief.json

Extracts (best-effort, dependency-free):
  * title, author line, anonymous flag, abstract, keywords
  * numbered contributions (if a "Contributions" subsection has an enumerate)
  * section / subsection outline
  * figure captions (\\figart{..}{..}{name}{caption}{alt} and figure environments' \\caption)
  * numeric / short-string \\newcommand macros (the "fact ledger")
  * evidence-matrix stats if sibling extract_matrix.py can parse the manuscript
The output is a starting draft: always read it against the manuscript before publishing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def brace_arg(s: str, start: int) -> tuple[str, int]:
    """Return (content, end_index) for a {...} group starting at s[start] == '{'."""
    assert s[start] == "{"
    depth, i, out = 0, start, []
    while i < len(s):
        ch = s[i]
        if ch == "{":
            depth += 1
            if depth > 1:
                out.append(ch)
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return "".join(out), i + 1
            out.append(ch)
        else:
            out.append(ch)
        i += 1
    return "".join(out), i


def strip_comments(tex: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


# Symbol macros → unicode, applied before the generic command stripper (v2.4-local patch)
SYMBOLS = [
    (r"\method{}", "the method"), (r"\method", "the method"),
    (r"\textquotesingle ", "'"), (r"\textquotesingle", "'"), (r"\textsc{", "{"), (r"\textnormal{", "{"),
    (r"\mathcal{F}", "F"), (r"\mathcal{L}", "L"), (r"\mathcal{E}", "E"), (r"\mathcal{D}", "D"),
    (r"\mathcal{Y}", "Y"), (r"\mathcal{A}", "A"),     (r"\tau", "τ"), (r"\alpha", "α"), (r"\lambda", "λ"), (r"\Delta", "Δ"), (r"\delta", "δ"),
    (r"\phi", "φ"), (r"\theta", "θ"), (r"\pi", "π"), (r"\psi", "ψ"), (r"\pm", "±"), (r"\to", "→"),
    (r"\approx", "≈"), (r"\le", "≤"), (r"\ge", "≥"), (r"\times", "×"), (r"\neq", "≠"),
    (r"\cdot", "·"), (r"\quad", " "), (r"\,", " "), (r"\;", " "), (r"\%", "%"),
]


def clean(s: str) -> str:
    s = s.strip()
    s = re.sub(r"\\color\{[^}]*\}", "", s)
    s = re.sub(r"\\textcolor\{[^}]*\}\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\mathbf\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\mathrm\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
    for a, b in SYMBOLS:
        s = s.replace(a, b)
    s = s.replace(r"\&", "&").replace("%", r"\%")
    s = re.sub(r"\\emph\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\textbf\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\textit\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\texttt\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\cite[pt]?(?:\[[^\]]*\])?\{[^}]*\}", "", s)
    # drop refs together with the empty parenthetical they leave behind: "(Table~\ref{..})" -> ""
    s = re.sub(r"\(\s*(?:Table|Appendix|App\.|Figure|Fig\.|Section|Sec\.|Equation|Eq\.)\s*~?\\ref\{[^}]*\}\s*\)", "", s)
    s = re.sub(r"\\ref\{[^}]*\}|\\eqref\{[^}]*\}|\\label\{[^}]*\}|\\zw", "", s)
    s = s.replace("---", "—").replace("--", "–").replace("~", " ")
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace(r"\%", "%")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\.{2,}", ".", s)
    s = re.sub(r"\s+([.,;:)])", r"\1", s)
    return s.strip()


def find_title(tex: str) -> str:
    m = re.search(r"\\title(?:\[[^\]]*\])?\{", tex)
    if not m:
        return ""
    arg, _ = brace_arg(tex, m.end() - 1)
    return clean(arg)


def find_author(tex: str) -> str:
    m = re.search(r"\\author\{", tex)
    if not m:
        return ""
    arg, _ = brace_arg(tex, m.end() - 1)
    return clean(arg)


def find_env(tex: str, env: str) -> str:
    m = re.search(r"\\begin\{" + env + r"\}(.*?)\\end\{" + env + r"\}", tex, flags=re.S)
    return m.group(1).strip() if m else ""


def find_keywords(tex: str) -> list[str]:
    m = re.search(r"\\keywords\{", tex)
    if not m:
        return []
    arg, _ = brace_arg(tex, m.end() - 1)
    return [k.strip() for k in re.split(r",\s*", arg) if k.strip()]


def find_contributions(tex: str) -> list[str]:
    m = re.search(r"\\subsection\{Contributions\}(.*?)(?=\\subsection\{|\\section\{)", tex, flags=re.S)
    body = m.group(1) if m else ""
    if not body:
        # fallback used by single-paper manuscripts: "The main contributions are: \begin{itemize}..."
        m2 = re.search(r"(?:The main contributions are|Contributions?)\s*:?\s*\\begin\{itemize\}(.*?)\\end\{itemize\}", tex, flags=re.S)
        body = m2.group(1) if m2 else ""
    if not body:
        return []
    body = body + "\n\\end{itemize}\n\\end{enumerate}\n"
    items = []
    for im in re.finditer(r"\\item\s+(.*?)(?=\\item\s|\\end\{enumerate\}|\\end\{itemize\})", body, flags=re.S):
        text = im.group(1).strip()
        items.append(clean(re.sub(r"\\emph\{([^{}]*)\}\.?", r"\1.", text)))
    return items


def find_outline(tex: str, body_start: int) -> list[dict]:
    out = []
    for m in re.finditer(r"\\(section|subsection)\{", tex[body_start:]):
        arg, _ = brace_arg(tex, body_start + m.end() - 1)
        out.append({"level": m.group(1), "title": clean(arg)})
    return out


def find_figures(tex: str) -> list[dict]:
    figs, seen = [], set()
    for m in re.finditer(r"\\figart\{[^{}]*\}\{[^{}]*\}\{([^{}]+)\}\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", tex):
        name, cap, alt = clean(m.group(1)), clean(m.group(2)), clean(m.group(3))
        figs.append({"name": name, "caption": cap, "alt": alt})
        seen.add(name)
    for m in re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", tex, flags=re.S):
        env = m.group(1)
        cm = re.search(r"\\caption\{", env)
        if not cm:
            continue
        cap, _ = brace_arg(env, cm.end() - 1)
        lab = re.search(r"\\label\{([^}]+)\}", env)
        name = lab.group(1) if lab else f"figure-{len(figs) + 1}"
        if name in seen:
            continue
        alt = ""
        dm = re.search(r"\\Description\{", env)
        if dm:
            alt, _ = brace_arg(env, dm.end() - 1)
            alt = clean(alt)
        figs.append({"name": name, "caption": clean(cap), "alt": alt})
        seen.add(name)
    return figs


def find_macros(tex: str) -> list[tuple[str, str]]:
    out, seen = [], set()
    for m in re.finditer(r"\\newcommand\{\\([A-Za-z]+)\}\{", tex):
        name = m.group(1)
        if name in seen:
            continue
        arg, _ = brace_arg(tex, m.end() - 1)
        val = clean(arg) if "\\" not in arg else ""
        if val and len(val) <= 80 and not arg.lstrip().startswith("\\"):
            out.append((name, val))
            seen.add(name)
    return out


def matrix_stats(tex_path: Path) -> dict | None:
    try:
        import extract_matrix  # type: ignore

        data, stats = extract_matrix.build(tex_path, extract_matrix.DEFAULT_COLUMNS)
        codes = {}
        for r in data["reports"]:
            for col in data["columns"]:
                for e in r["cells"][col]:
                    codes.setdefault(e["code"], 0)
                    codes[e["code"]] += 1
        stats["reports_list"] = [r["name"] for r in data["reports"]]
        stats["codes"] = dict(sorted(codes.items()))
        return stats
    except SystemExit:
        return None
    except Exception as e:  # noqa: BLE001
        print(f"note: matrix extraction skipped ({e})", file=sys.stderr)
        return None


def build_brief(tex_path: Path) -> dict:
    raw = tex_path.read_text(encoding="utf-8", errors="ignore")
    tex = strip_comments(raw)
    doc = tex.find(r"\begin{document}")
    body_start = doc if doc >= 0 else 0
    title = find_title(tex)
    author = find_author(tex)
    macros = find_macros(tex)
    macro_map = dict(macros)

    def resolve(text: str) -> str:
        # substitute simple numeric/short macros (\OutcomeCount -> 33) without touching longer command names
        for k, v in macro_map.items():
            text = re.sub(r"\\" + re.escape(k) + r"(?![A-Za-z])", v.replace("\\", r"\\"), text)
        return text

    abstract = clean(resolve(find_env(tex, "abstract")))
    keywords = find_keywords(tex)
    contrib = find_contributions(resolve(tex))
    outline = find_outline(tex, body_start)
    figures = find_figures(tex)
    stats = matrix_stats(tex_path)
    return {
        "source": tex_path.name,
        "title": title,
        "author": author,
        "anonymous": "anonymous" in author.lower(),
        "abstract": abstract,
        "keywords": keywords,
        "contributions": contrib,
        "outline": outline,
        "figures": figures,
        "macros": macros,
        "matrix": stats,
    }


def to_markdown(b: dict) -> str:
    L = []
    L.append(f"# Paper brief — {b['title'] or '(untitled)'}\n")
    L.append(f"> Auto-extracted from `{b['source']}` by `paper_brief.py`. Treat as a draft; verify every line against the manuscript before publishing.\n")
    L.append("## Story atoms\n")
    L.append(f"- **Title**: {b['title']}")
    L.append(f"- **Author line**: `{b['author']}` · anonymous = **{b['anonymous']}**")
    if b["keywords"]:
        L.append(f"- **Keywords**: {', '.join(b['keywords'])}")
    L.append("")
    if b["abstract"]:
        L.append("## Abstract (verbatim, cleaned)\n")
        L.append(f"> {b['abstract']}\n")
    if b["contributions"]:
        L.append("## Contributions (from the Contributions subsection)\n")
        for i, c in enumerate(b["contributions"], 1):
            L.append(f"{i}. {c}")
        L.append("")
    if b["outline"]:
        L.append("## Outline\n")
        for o in b["outline"]:
            L.append(("  - " if o["level"] == "subsection" else "- ") + o["title"])
        L.append("")
    if b["figures"]:
        L.append("## Figures\n")
        L.append("| # | id | Caption | Alt |")
        L.append("| ---: | --- | --- | --- |")
        for i, f in enumerate(b["figures"], 1):
            L.append(f"| {i} | `{f['name']}` | {f['caption']} | {f['alt']} |")
        L.append("")
    if b["macros"]:
        L.append("## Numeric / short-string macros (fact ledger)\n")
        L.append("| Macro | Value |")
        L.append("| --- | ---: |")
        for k, v in b["macros"]:
            L.append(f"| `\\{k}` | {v} |")
        L.append("")
    m = b.get("matrix")
    if m:
        L.append("## Evidence matrix (auto-extracted)\n")
        L.append(f"- Reports: **{m['reports']}** · cells with codes: **{m['cells']}** · witnesses: **{m['witnesses_in_atlas']}** · orphans attached: **{m['orphan_witnesses_attached']}**")
        L.append(f"- Per column: {m['per_column']}")
        L.append(f"- Codes: {m['codes']}")
        L.append(f"- Missing url: {m['without_url']} · missing locator: {m['without_locator']}")
        L.append(f"- Reports: {', '.join(m.get('reports_list', []))}")
        L.append("")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract repo/website copy material from a LaTeX manuscript.")
    ap.add_argument("tex")
    ap.add_argument("--out", help="write markdown brief here")
    ap.add_argument("--json", dest="json_out", help="write JSON brief here")
    args = ap.parse_args()
    tex_path = Path(args.tex)
    brief = build_brief(tex_path)
    md = to_markdown(brief)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"wrote {args.out} ({len(md)} chars)")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"wrote {args.json_out}")
    if not args.out and not args.json_out:
        print(md)
    # quick sanity warnings
    if not brief["title"]:
        print("warning: no \\title found", file=sys.stderr)
    if brief["anonymous"]:
        print("note: manuscript is anonymous — keep the repo anonymous until acceptance", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
