#!/usr/bin/env python3
"""new_repo.py — scaffold a survey repository from the skill's templates (from zero, in one command).

Usage:
  python3 new_repo.py ./my-survey-repo \
      --title "Short Survey Title" \
      --full-title "Short Survey Title: A Subtitle" \
      --one-liner "When should a system X, Y, or Z? A critical audit." \
      --tagline "A critical survey of ..." \
      --status "manuscript under review" \
      --website "https://ORG.github.io/REPO/" \
      --repo-url "https://github.com/ORG/REPO" \
      --authors "Anonymous Author(s)" --year 2026 \
      --n1 12 --n2 34 --n3 5 --u1 items --u2 comparisons --u3 categories

It copies README/CONTRIBUTING/CITATION/docs/issue templates/workflows/scripts, writes LICENSE,
placeholder logo/teaser SVGs, a site/index.html and site/data/blocks.json, then prints the
remaining TODOs and the audit command. All placeholder tokens use __UPPER_CASE__ style.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TPL = SKILL / "templates"
SCRIPTS = SKILL / "scripts"

COPY_SCRIPTS = ["repo_audit.py", "generate_readme.py", "extract_matrix.py", "paper_brief.py", "check_links.py"]

PLACEHOLDER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 200" role="img" aria-label="{label}">
  <rect width="800" height="200" rx="18" fill="{bg}"/>
  <text x="400" y="108" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-weight="700" font-size="30" fill="{fg}">{label}</text>
</svg>
"""

TEASER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-label="Teaser placeholder: replace with the real hero visual">
  <rect width="1280" height="720" fill="#f7f5f0"/>
  <rect x="60" y="60" width="1160" height="600" rx="28" fill="#ffffff" stroke="#e3ded4" stroke-width="2" stroke-dasharray="10 8"/>
  <text x="640" y="345" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-weight="700" font-size="34" fill="#14181f">TEASER PLACEHOLDER — replace with the real hero visual</text>
  <text x="640" y="392" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-size="22" fill="#5b6472">one metaphor · three lanes · labels added by hand (never by the image model)</text>
</svg>
"""

MIT = """MIT License

Copyright (c) {year} {authors}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def fill(text: str, mapping: dict[str, str], keep_unknown: bool = True) -> str:
    for k, v in mapping.items():
        text = text.replace(k, v)
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description="Scaffold a survey repository from templates.")
    ap.add_argument("target")
    ap.add_argument("--title", required=True, help="short title used in site/README headings")
    ap.add_argument("--full-title", default="", help="full title for CITATION.cff/README bibtex")
    ap.add_argument("--one-liner", default="One-sentence question or claim.")
    ap.add_argument("--tagline", default="A critical survey of evidence and evaluation designs.")
    ap.add_argument("--status", default="manuscript under review")
    ap.add_argument("--website", default="https://ORG.github.io/REPO/")
    ap.add_argument("--repo-url", default="https://github.com/ORG/REPO")
    ap.add_argument("--authors", default="Anonymous Author(s)")
    ap.add_argument("--year", default=str(dt.date.today().year))
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--slug", default="survey")
    ap.add_argument("--n1", default="0"); ap.add_argument("--n2", default="0"); ap.add_argument("--n3", default="0")
    ap.add_argument("--u1", default="items"); ap.add_argument("--u2", default="items"); ap.add_argument("--u3", default="items")
    ap.add_argument("--p1", default="Pillar 1"); ap.add_argument("--p2", default="Pillar 2"); ap.add_argument("--p3", default="Pillar 3")
    ap.add_argument("--keywords", default="survey; research; evidence")
    ap.add_argument("--citekey", default="survey")
    ap.add_argument("--no-site", action="store_true")
    args = ap.parse_args()

    root = Path(args.target).expanduser().resolve()
    if root.exists() and any(root.iterdir()):
        print(f"error: {root} exists and is not empty", file=sys.stderr)
        return 2
    full_title = args.full_title or args.title
    m = {
        "__TITLE__": args.title, "__FULL_TITLE__": full_title, "__ONE_LINER__": args.one_liner, "__TAGLINE__": args.tagline,
        "__STATUS__": args.status, "__WEBSITE__": args.website, "__REPO_URL__": args.repo_url,
        "__AUTHORS__": args.authors, "__YEAR__": args.year, "__CITEKEY__": args.citekey,
        "__N1__": args.n1, "__N2__": args.n2, "__N3__": args.n3,
        "__UNIT1__": args.u1, "__UNIT2__": args.u2, "__UNIT3__": args.u3,
        "__REPO_NAME__": args.slug, "_TITLE_": full_title, "__CODE_LICENSE__": "MIT", "__TEXT_LICENSE__": "CC BY 4.0",
        "__LICENSE__": "MIT + CC BY 4.0",
        "__ONE_PARAGRAPH_TLDR__": args.one_liner, "YYYY-MM-DD": args.date, "YYYY": args.year,
        "__KEYWORDS__": args.keywords, "__KEYWORD_1__": "survey", "__KEYWORD_2__": "research", "__KEYWORD_3__": "evidence",
        "__P1__": args.p1, "__P2__": args.p2, "__P3__": args.p3,
        "__P1_HEAD__": args.p1, "__P2_HEAD__": args.p2, "__P3_HEAD__": args.p3,
        "__P1_DEF__": "Define the first pillar in one sentence.", "__P2_DEF__": "Define the second pillar in one sentence.", "__P3_DEF__": "Define the third pillar in one sentence.",
        "__OPEN_1__": "Open question one.", "__OPEN_2__": "Open question two.", "__OPEN_3__": "Open question three.",
        "__HONESTY_STATEMENT__": "State the evidence ceiling here (e.g. editorial checks only; independent reading outstanding).",
    }

    for d in ["docs", "assets/logo", "assets/teaser", "assets/figures", "scripts", "site/data",
              ".github/ISSUE_TEMPLATE", ".github/workflows"]:
        (root / d).mkdir(parents=True, exist_ok=True)

    # README / CONTRIBUTING / CITATION
    (root / "README.md").write_text(fill((TPL / "README.template.md").read_text(encoding="utf-8"), m), encoding="utf-8")
    (root / "CONTRIBUTING.md").write_text(fill((TPL / "CONTRIBUTING.template.md").read_text(encoding="utf-8"), m), encoding="utf-8")
    (root / "CITATION.cff").write_text(fill((TPL / "CITATION.template.cff").read_text(encoding="utf-8"), m), encoding="utf-8")
    (root / "LICENSE").write_text(MIT.format(year=args.year, authors=args.authors), encoding="utf-8")

    # docs + issue templates + workflows
    docs_map = {
        "constraints.template.md": "docs/constraints.md",
        "asset-provenance.template.md": "docs/asset-provenance.md",
        "data-dictionary.template.md": "docs/data-dictionary.md",
    }
    for src, dst in docs_map.items():
        (root / dst).write_text(fill((TPL / "docs" / src).read_text(encoding="utf-8"), m), encoding="utf-8")
    for src, dst in {"issue_correction.md": "correction.md", "issue_suggestion.md": "suggestion.md"}.items():
        (root / ".github/ISSUE_TEMPLATE" / dst).write_text(fill((TPL / src).read_text(encoding="utf-8"), m), encoding="utf-8")
    for wf in ["repo-checks.yml", "pages.yml", "links.yml"]:
        (root / ".github/workflows" / wf).write_text((TPL / "workflows" / wf).read_text(encoding="utf-8"), encoding="utf-8")

    # scripts
    for s in COPY_SCRIPTS:
        shutil.copy2(SCRIPTS / s, root / "scripts" / s)
        (root / "scripts" / s).chmod(0o755)
    if (SCRIPTS / "fixtures").is_dir():
        shutil.copytree(SCRIPTS / "fixtures", root / "scripts" / "fixtures", dirs_exist_ok=True)

    # placeholder assets
    logo = PLACEHOLDER_SVG.format(label=args.title, bg="#1f3a8a", fg="#ffffff")
    (root / "assets/logo/logo.svg").write_text(logo, encoding="utf-8")
    (root / "assets/logo/logo-dark.svg").write_text(PLACEHOLDER_SVG.format(label=args.title, bg="#8ea8ff", fg="#0e1219"), encoding="utf-8")
    (root / "assets/teaser/teaser.svg").write_text(TEASER_SVG, encoding="utf-8")

    # blocks for generated README counts
    counts = f"**{args.n1} {args.u1} · {args.n2} {args.u2} · {args.n3} {args.u3}**"
    (root / "site/data/blocks.json").write_text(json.dumps({"GENERATED COUNTS": counts}, ensure_ascii=False, indent=1), encoding="utf-8")

    # site
    if not args.no_site:
        html = fill((TPL / "index.template.html").read_text(encoding="utf-8"), m)
        (root / "site/index.html").write_text(html, encoding="utf-8")
        (root / "site/data/evidence-matrix.json").write_text('{"schema_version":1,"columns":[],"reports":[]}\n', encoding="utf-8")

    # report remaining placeholders in README/CONTRIBUTING/docs
    left = []
    for f in [root / "README.md", root / "CONTRIBUTING.md", root / "CITATION.cff"]:
        for tok in sorted(set(re.findall(r"__[A-Z][A-Z0-9_]{2,}__", f.read_text(encoding="utf-8")))):
            left.append(f"{f.name}: {tok}")
    print(f"scaffolded {root}")
    if left:
        print("remaining placeholders to fill (audit will WARN):")
        for x in left:
            print("  -", x)
    print("\nnext steps:")
    print(f"  cd {root}")
    print("  python3 scripts/generate_readme.py README.md site/data/blocks.json --check || python3 scripts/generate_readme.py README.md site/data/blocks.json")
    print("  python3 scripts/repo_audit.py . --anonymous")
    print("  git init -b main && git add . && git commit -m 'chore: initialize repository'  # then create the GitHub repo and push")
    return 0


if __name__ == "__main__":
    sys.exit(main())
