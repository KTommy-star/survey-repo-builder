#!/usr/bin/env python3
"""repo_audit.py — dependency-free hygiene audit for survey repositories.

Usage:
    python3 repo_audit.py <repo_dir> [--anonymous] [--strict] [--max-readme-lines 350]

Checks:
  * required / recommended files
  * README first screen: title, teaser image, badges, TL;DR, citation, contributing, length
  * local markdown links and images resolve; images have alt text
  * in-page anchors (#foo) resolve to an <a id="foo">, <a name="foo">, or a heading slug
  * placeholder / unfinished markers (TODO, TBD, __PLACEHOLDER__)
  * optional site/index.html meta tags (canonical, OG, Twitter, Highwire citation_*)
  * optional site/data/*.json parse as JSON and are non-empty
  * --anonymous: no emails, no "accepted / to appear", no "we thank", no real-looking author URLs

Exit code 0 = no FAIL (WARN allowed unless --strict), 1 = FAIL present.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

RESULTS = []  # (level, area, message)


def add(level: str, area: str, msg: str) -> None:
    RESULTS.append((level, area, msg))


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def strip_code_fences(md: str) -> str:
    return re.sub(r"```.*?```", "", md, flags=re.S)


def check_readme(root: Path, max_lines: int) -> None:
    readme = root / "README.md"
    if not readme.exists():
        add("FAIL", "README", "README.md is missing")
        return
    raw = readme.read_text(encoding="utf-8", errors="ignore")
    text = strip_code_fences(raw)
    lines = raw.splitlines()

    # length
    if len(lines) > max_lines:
        add("WARN", "README", f"README is {len(lines)} lines (> {max_lines}); consider moving long lists to docs/ or <details>")
    else:
        add("PASS", "README", f"length {len(lines)} lines")

    # title
    if re.search(r"^\s*#\s+\S", text, flags=re.M) or re.search(r"<h1[^>]*>\s*\S", raw, flags=re.I):
        add("PASS", "README", "title present")
    else:
        add("FAIL", "README", "no H1 title found")

    # first screen: teaser image + badges within first 90 lines
    head = "\n".join(lines[:90])
    if "shields.io" in head:
        add("PASS", "README", "badges in first screen")
    else:
        add("WARN", "README", "no shields.io badge within first 90 lines")
    if re.search(r"!\[[^\]]*\]\([^)]+\)|<img\s[^>]*src=", head, flags=re.I):
        add("PASS", "README", "teaser image in first screen")
    else:
        add("WARN", "README", "no image (teaser/logo) within first 90 lines")

    # TL;DR / summary
    if re.search(r"TL;DR|TLDR|tl;dr", text, flags=re.I) or re.search(r"^>\s+\*\*", text, flags=re.M):
        add("PASS", "README", "TL;DR present")
    else:
        add("WARN", "README", "no TL;DR / blockquote summary found")

    # citation & contributing
    if re.search(r"citation|bibtex|@\w+\{", raw, flags=re.I):
        add("PASS", "README", "citation block present")
    else:
        add("WARN", "README", "no citation/BibTeX block")
    if re.search(r"contribut", raw, flags=re.I):
        add("PASS", "README", "contributing section present")
    else:
        add("WARN", "README", "no contributing section")

    # explicit anchors
    anchors = set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', raw, flags=re.I))
    for m in re.finditer(r"<h[1-6][^>]*\bid=[\"']([^\"']+)[\"']", raw, flags=re.I):
        anchors.add(m.group(1))
    # heading slugs
    for m in re.finditer(r"^\s{0,3}#{1,6}\s+(.+)$", text, flags=re.M):
        anchors.add(slugify(m.group(1)))

    # anchors used in links
    for m in re.finditer(r"\]\(#([^)\s]+)\)", text):
        target = m.group(1)
        if target in anchors or target == "":
            continue
        if slugify(target) in anchors or target.lower() in anchors:
            continue
        add("WARN", "ANCHOR", f"in-page link #{target} has no matching heading or <a id>")

    # markdown links & images
    for m in re.finditer(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        is_img, alt, target = m.group(1) == "!", m.group(2), m.group(3)
        if is_img and not alt.strip():
            add("WARN", "IMG", f"image without alt text: {target}")
        if target.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        path_part = target.split("#")[0].split("?")[0]
        if not path_part:
            continue
        if path_part.startswith("/"):
            add("WARN", "LINK", f"absolute local path in README: {target}")
            continue
        if not (root / path_part).exists():
            lvl = "FAIL" if is_img else "WARN"
            add(lvl, "IMG" if is_img else "LINK", f"local {'image' if is_img else 'link'} not found: {target}")

    # html img alt
    for m in re.finditer(r"<img\s[^>]*>", raw, flags=re.I):
        if "alt=" not in m.group(0).lower():
            add("WARN", "IMG", f"<img> without alt attribute: {m.group(0)[:80]}")

    # placeholders / unfinished
    bad = ["TODO", "TBD", "XXX", "lorem ipsum", "coming soon"]
    for w in bad:
        if re.search(rf"\b{re.escape(w)}\b", text, flags=re.I):
            add("WARN", "PLACEHOLDER", f"README still contains '{w}'")
    for m in re.finditer(r"__[A-Z][A-Z0-9_]{2,}__", raw):
        add("WARN", "PLACEHOLDER", f"unfilled template placeholder {m.group(0)}")
        break


def check_files(root: Path) -> None:
    if (root / "LICENSE").exists() or (root / "LICENSE.md").exists() or (root / "LICENSE.txt").exists():
        add("PASS", "FILES", "LICENSE present")
    else:
        add("WARN", "FILES", "no LICENSE file")
    for name in ("CONTRIBUTING.md", "CITATION.cff"):
        if (root / name).exists():
            add("PASS", "FILES", f"{name} present")
        else:
            add("WARN", "FILES", f"{name} missing (recommended)")
    if (root / ".github" / "ISSUE_TEMPLATE").is_dir():
        add("PASS", "FILES", "issue templates present")
    else:
        add("WARN", "FILES", "no .github/ISSUE_TEMPLATE/")


def check_site(root: Path) -> None:
    candidates = [root / "site" / "index.html", root / "index.html"]
    site = next((p for p in candidates if p.exists()), None)
    if site is None:
        add("PASS", "SITE", "no site yet (skipped)")
        return
    html = site.read_text(encoding="utf-8", errors="ignore")
    required = {
        "viewport": r'name=["\']viewport["\']',
        "description": r'name=["\']description["\']',
        "canonical": r'rel=["\']canonical["\']',
        "og:title": r'property=["\']og:title["\']',
        "og:image": r'property=["\']og:image["\']',
        "twitter:card": r'name=["\']twitter:card["\']',
    }
    for key, pat in required.items():
        if re.search(pat, html, flags=re.I):
            add("PASS", "SITE", f"meta {key}")
        else:
            add("FAIL" if key in ("viewport", "description", "og:title", "og:image") else "WARN", "SITE", f"missing meta: {key}")
    if re.search(r'name=["\']citation_title["\']', html, flags=re.I):
        add("PASS", "SITE", "Highwire citation_title present")
    else:
        add("WARN", "SITE", "missing Highwire citation_* metadata (Google Scholar)")
    if re.search(r"<html[^>]*\blang=", html, flags=re.I):
        add("PASS", "SITE", "html lang set")
    else:
        add("WARN", "SITE", "missing <html lang>")
    for m in re.finditer(r"<img\s[^>]*>", html, flags=re.I):
        if "alt=" not in m.group(0).lower():
            add("WARN", "SITE", f"<img> without alt: {m.group(0)[:80]}")
    fake = len(re.findall(r'href=["\']#["\']', html))
    if fake:
        add("WARN", "SITE", f"{fake} dead href=\"#\" links in site")
    # local asset refs
    for m in re.finditer(r'(?:src|href)=["\']([^"\']+)["\']', html):
        target = m.group(1)
        if target.startswith(("http", "#", "mailto:", "data:", "javascript:")):
            continue
        path_part = target.split("#")[0].split("?")[0]
        if not path_part:
            continue
        if not (site.parent / path_part).exists():
            add("WARN", "SITE", f"local asset not found: {target}")

    data_dir = site.parent / "data"
    if data_dir.is_dir():
        for jf in sorted(data_dir.glob("*.json")):
            try:
                obj = json.loads(jf.read_text(encoding="utf-8"))
                if not obj:
                    add("WARN", "DATA", f"{jf.name} is empty")
                else:
                    add("PASS", "DATA", f"{jf.name} valid JSON")
            except Exception as e:  # noqa: BLE001
                add("FAIL", "DATA", f"{jf.name} invalid JSON: {e}")


def check_anonymous(root: Path) -> None:
    scan_files = [root / "README.md"]
    for sub in ("site", "docs"):
        d = root / sub
        if d.is_dir():
            scan_files += [p for p in d.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".html", ".cff", ".json", ".txt")]
    email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    claim_re = re.compile(r"\b(accepted|to appear|published at|camera[- ]ready|our (previous|prior) work|we thank)\b", flags=re.I)
    hits = 0
    for f in scan_files:
        if not f.exists():
            continue
        txt = f.read_text(encoding="utf-8", errors="ignore")
        for m in email_re.finditer(txt):
            add("FAIL", "ANON", f"{f.relative_to(root)}: email found -> {m.group(0)}")
            hits += 1
        for m in claim_re.finditer(txt):
            add("WARN", "ANON", f"{f.relative_to(root)}: phrase '{m.group(0)}' — verify it is allowed during anonymous review")
            hits += 1
    if hits == 0:
        add("PASS", "ANON", "no emails or acceptance-style phrases in scanned files")


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit a survey repository for first-screen quality, links, metadata, anonymity.")
    ap.add_argument("repo", help="repository root")
    ap.add_argument("--anonymous", action="store_true", help="apply anonymous-review checks")
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    ap.add_argument("--max-readme-lines", type=int, default=350)
    args = ap.parse_args()

    root = Path(args.repo).expanduser().resolve()
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2

    check_files(root)
    check_readme(root, args.max_readme_lines)
    check_site(root)
    if args.anonymous:
        check_anonymous(root)

    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    RESULTS.sort(key=lambda r: (order[r[0]], r[1]))
    icon = {"FAIL": "✗ FAIL", "WARN": "! WARN", "PASS": "✓ PASS"}
    print(f"\nRepo audit · {root}")
    print("=" * 72)
    for level, area, msg in RESULTS:
        print(f"{icon[level]}  [{area:9s}] {msg}")
    fails = sum(1 for r in RESULTS if r[0] == "FAIL")
    warns = sum(1 for r in RESULTS if r[0] == "WARN")
    passes = sum(1 for r in RESULTS if r[0] == "PASS")
    print("=" * 72)
    print(f"Summary: {passes} pass · {warns} warn · {fails} fail")
    if fails or (args.strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
