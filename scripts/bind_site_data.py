#!/usr/bin/env python3
"""bind_site_data.py — inject an evidence-matrix JSON into the single-file site template.

Usage:
  python3 bind_site_data.py \
      --template ../templates/index.template.html \
      --data site/data/evidence-matrix.json \
      --out site/index.html

The template ships with `const DEMO = {...};` (illustrative rows). This script replaces that
literal with `const DEMO = {...real data...};`, keeping the template's table, legend, dialog,
deep links (#cell-<key>-<col>-<CODE>) and copy buttons untouched.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def normalize(data) -> dict:
    if isinstance(data, list):
        data = {"columns": [], "reports": data}
    columns = data.get("columns") or []
    out_reports = []
    for r in data.get("reports", []):
        cells = {}
        for col, entries in (r.get("cells") or {}).items():
            keep = []
            for e in entries or []:
                item = {k: e.get(k, "") for k in ("code", "label", "desc", "locator", "mech")}
                if e.get("url"):
                    item["url"] = e["url"]
                keep.append(item)
            if keep:
                cells[col] = keep
        out_reports.append({"key": r.get("key", ""), "name": r.get("name", r.get("key", "")), "cells": cells})
    if not columns:
        seen = []
        for r in out_reports:
            for c in r["cells"]:
                if c not in seen:
                    seen.append(c)
        columns = seen
    return {"columns": columns, "reports": out_reports}


def main() -> int:
    ap = argparse.ArgumentParser(description="Inject evidence-matrix data into the site template.")
    ap.add_argument("--template", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    tpl = Path(args.template).read_text(encoding="utf-8")
    raw = json.loads(Path(args.data).read_text(encoding="utf-8"))
    data = normalize(raw)
    stats = {
        "reports": len(data["reports"]),
        "cells": sum(len(v) for r in data["reports"] for v in r["cells"].values()),
        "columns": len(data["columns"]),
    }
    if not data["reports"]:
        print("error: no reports in data; refusing to overwrite the demo table with an empty one", file=sys.stderr)
        return 2
    js = "const DEMO = " + json.dumps(data, ensure_ascii=False) + ";"
    new, n = re.subn(r"const DEMO = \{.*?\n[ \t]*\};", lambda m: js, tpl, count=1, flags=re.S)
    if n != 1:
        print("error: could not find the `const DEMO = {...};` block in the template", file=sys.stderr)
        return 2
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(new, encoding="utf-8")
    print(f"wrote {out} · reports={stats['reports']} cells={stats['cells']} columns={stats['columns']}")
    # sanity warnings
    missing = [r["key"] for r in data["reports"] if not r["key"]]
    if missing:
        print(f"warning: {len(missing)} report(s) without key — deep links will not match", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
