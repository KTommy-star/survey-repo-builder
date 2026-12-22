#!/usr/bin/env python3
"""generate_readme.py — keep generated blocks in README.md in sync with a JSON source.

README.md contains marker pairs:

    <!-- BEGIN COUNTS -->
    ...anything...
    <!-- END COUNTS -->

blocks.json maps block names to replacement text:

    {"COUNTS": "**3 items · 4 comparisons · 5 categories**",
     "CATALOG": "| Work | Venue |\\n| --- | --- |\\n| ... |"}

Usage:
    python3 generate_readme.py README.md blocks.json           # rewrite blocks in place
    python3 generate_readme.py README.md blocks.json --check   # exit 1 if README is out of date

Notes:
  * Markers are preserved; the block body is replaced by "\\n" + text + "\\n".
  * Keys in blocks.json that have no marker are reported as errors (typo guard).
  * Blocks with names like "__GENERATED_*" are skipped.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BLOCK_RE = r"<!--\s*BEGIN {name}\s*-->(.*?)<!--\s*END {name}\s*-->"


def apply_blocks(readme: str, blocks: dict[str, str]) -> tuple[str, list[str], list[str]]:
    missing_markers, unused_keys = [], []
    out = readme
    for name, text in blocks.items():
        pat = re.compile(BLOCK_RE.format(name=re.escape(name)), flags=re.S)
        if not pat.search(out):
            missing_markers.append(name)
            continue
        body = "\n" + text.strip("\n") + "\n"
        out = pat.sub(lambda m: f"<!-- BEGIN {name} -->{body}<!-- END {name} -->", out)
    for m in re.finditer(r"<!--\s*BEGIN ([A-Z0-9_]+)\s*-->", readme):
        if m.group(1) not in blocks:
            unused_keys.append(m.group(1))
    return out, missing_markers, unused_keys


def main() -> int:
    ap = argparse.ArgumentParser(description="Sync <!-- BEGIN/END --> blocks in README.md from JSON.")
    ap.add_argument("readme")
    ap.add_argument("blocks_json")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    readme_path = Path(args.readme)
    readme = readme_path.read_text(encoding="utf-8")
    blocks = json.loads(Path(args.blocks_json).read_text(encoding="utf-8"))
    if not isinstance(blocks, dict):
        print("error: blocks.json must be an object of {BLOCK_NAME: text}", file=sys.stderr)
        return 2

    new, missing, unused = apply_blocks(readme, blocks)
    ok = True
    for name in missing:
        print(f"error: marker pair <!-- BEGIN {name} --> ... <!-- END {name} --> not found in {args.readme}", file=sys.stderr)
        ok = False
    for name in unused:
        print(f"warning: marker {name} has no entry in {args.blocks_json} (left untouched)")

    if not ok:
        return 2
    if args.check:
        if new != readme:
            print(f"out of date: {args.readme} differs from generated content; run generate_readme.py without --check")
            return 1
        print("README generated blocks are up to date")
        return 0
    if new != readme:
        readme_path.write_text(new, encoding="utf-8")
        print(f"updated {args.readme} ({len(blocks)} blocks)")
    else:
        print("no changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
