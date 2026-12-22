#!/usr/bin/env python3
"""copy_lint.py — flag dev-log tone, implementation jargon and marketing words in public copy.

Flags dev-log tone, implementation jargon and marketing words in public copy:
version-number News lists, "AI base · typeset"-style captions, and prose that
talks about rendering internals instead of the object of study.

Usage:
    python3 copy_lint.py README.md CONTRIBUTING.md CITATION.cff site/index.html
    python3 copy_lint.py --quiet site/index.html
    python3 copy_lint.py README.md --allow "hand-typeset"

Exit code 1 if any ERROR-level hit; 0 otherwise (WARN / HINT are informational).
HTML files: <script>, <style>, data: URIs, tags and markdown image syntax are
stripped before matching, so line numbers refer to the original file.
"""
from __future__ import annotations

import argparse
import html
import re
import sys

RULES = [
    # id, severity, regex (compiled), message
    ("VERSION", "error", re.compile(r"\bv\d+\.\d+(?:\.\d+)?\b"), "version number in public copy — changelog belongs in git history"),
    ("NEWS", "error", re.compile(r"(?im)^\s*#{1,4}\s*(news|changelog|what'?s new|release notes|updates?)\s*$"), "News / changelog heading in README — delete it"),
    ("DEVLOG", "warn", re.compile(r"\b(deployed to|now live|site is live|shipped|pushed to (main|origin)|git push|commit [0-9a-f]{6,}|gh-pages)\b", re.I), "dev-log word (deployed to / pushed / gh-pages)"),
    ("IMPL", "warn", re.compile(r"\b(typeset|type-set|hand[- ]typeset|hand[- ]inked|AI[- ]assisted|AI base|cream grade|rounded ink frame|robot plate|lockup)\b", re.I), "implementation jargon leaked into public copy"),
    ("MARKETING", "warn", re.compile(r"\b(novel|groundbreaking|revolutionary|state-of-the-art|SOTA|cutting-edge|game-changing|paradigm-shifting|exciting|amazing)\b"), "marketing word — write the claim instead"),
    ("CLAIMWORD", "warn", re.compile(r"\b(first-ever|world'?s first|the first to|we prove|proves|proof that)\b", re.I), "unhedged claim word — check docs/constraints.md claim ceiling"),
    ("PLACEHOLDER", "error", re.compile(r"\b(TODO|TBD|FIXME|XXX|lorem ipsum|coming soon)\b", re.I), "placeholder left in public copy"),
    ("EXCLAIM", "warn", re.compile(r"!(?!!|\[|=|-)"), "exclamation mark — journal register avoids it"),
    ("CLICKHERE", "warn", re.compile(r"\bclick here\b", re.I), "'click here' link text — use a descriptive anchor"),
]

STRIP_SCRIPT = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
DATA_URI = re.compile(r"data:[a-zA-Z0-9.+/-]+;base64,[A-Za-z0-9+/=]+")
MD_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
URL = re.compile(r"https?://[^\s)\"'<>]+")
INLINE_CODE = re.compile(r"`[^`]*`")


def blank_keep_lines(text: str) -> str:
    """Replace a matched block with the same number of newlines (keeps line numbers)."""
    return "\n" * text.count("\n")


def text_of(path: str, raw: str) -> str:
    if path.lower().endswith((".html", ".htm")):
        raw = STRIP_SCRIPT.sub(lambda m: blank_keep_lines(m.group(0)), raw)
        raw = DATA_URI.sub("", raw)
        raw = TAG.sub(lambda m: "\n" * m.group(0).count("\n") + " ", raw)
        return html.unescape(raw)
    return raw


def clean_line(line: str, is_md: bool) -> str:
    line = MD_IMAGE.sub("", line)
    line = URL.sub("", line)
    if is_md:
        line = INLINE_CODE.sub("", line)
    return line


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--allow", action="append", default=[], help="substring to ignore (repeatable)")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    total = {"error": 0, "warn": 0, "hint": 0}
    for path in a.files:
        try:
            raw = open(path, encoding="utf-8", errors="ignore").read()
        except OSError as e:
            print("skip %s (%s)" % (path, e), file=sys.stderr)
            continue
        txt = text_of(path, raw)
        is_md = path.lower().endswith(".md")
        in_fence = False
        hits = []
        for ln, line in enumerate(txt.split("\n"), 1):
            if is_md and line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            probe = clean_line(line, is_md)
            for rid, sev, rx, msg in RULES:
                for m in rx.finditer(probe):
                    frag = m.group(0).strip()
                    if any(al.lower() in frag.lower() for al in a.allow):
                        continue
                    ctx = probe.strip()
                    if len(ctx) > 110:
                        ctx = ctx[:57] + " … " + ctx[-46:]
                    hits.append((sev, ln, rid, frag, ctx, msg))
                    total[sev] += 1
        if not a.quiet:
            for sev, ln, rid, frag, ctx, msg in hits:
                print("%s:%d: [%s/%s] %r — %s\n    %s" % (path, ln, sev.upper(), rid, frag, msg, ctx))
        print("%s: %d error · %d warn" % (path, sum(1 for h in hits if h[0] == "error"), sum(1 for h in hits if h[0] == "warn")))
    print("TOTAL: %d error · %d warn" % (total["error"], total["warn"]))
    return 1 if total["error"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
