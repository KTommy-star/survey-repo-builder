#!/usr/bin/env python3
"""check_links.py — concurrent external-link checker for README/site files (stdlib only).

Usage:
    python3 check_links.py README.md site/index.html [--json report.json]
                           [--timeout 10] [--workers 8] [--skip img.shields.io,...]

Exit code: 0 if every checked URL answered 2xx/3xx (or 401/403/429 rate-limit),
1 if any URL failed after HEAD->GET fallback. Badge/stat hosts are skipped by
default to avoid noise and rate limits; pass --skip "" to check everything.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s\)\"'<>\]]+")
TRAILING = ".,;:!?"
DEFAULT_SKIP = "img.shields.io,visitorbadge.io,contrib.rocks,star-history,readme-typing-svg,github-profile-trophy,badgen.net,fonts.gstatic.com,fonts.googleapis.com,schema.org,www.w3.org"
UA = "Mozilla/5.0 (compatible; survey-repo-builder link checker)"


def extract_urls(paths: list[str]) -> list[str]:
    urls = set()
    for p in paths:
        text = Path(p).read_text(encoding="utf-8", errors="ignore")
        # drop code blocks to avoid checking example URLs
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for u in URL_RE.findall(text):
            u = u.rstrip(TRAILING + ">")
            if "github.com/user-attachments" in u or u.endswith((".svg", ".png", ".jpg")) and "github.com" not in u:
                pass
            urls.add(u)
    return sorted(urls)


def check(url: str, timeout: float) -> tuple[str, int | str]:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 405, 406, 500, 501):
                continue
            return url, e.code
        except Exception as e:  # noqa: BLE001
            if method == "HEAD":
                continue
            return url, type(e).__name__
    return url, "unreachable"


def main() -> int:
    ap = argparse.ArgumentParser(description="Check external links in README/site files.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", help="write a JSON report")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--skip", default=DEFAULT_SKIP, help="comma-separated substrings to skip (default: badge hosts)")
    args = ap.parse_args()

    skip = [s.strip() for s in args.skip.split(",") if s.strip()]
    urls = extract_urls(args.files)
    todo = [u for u in urls if not any(s in u for s in skip)]
    skipped = len(urls) - len(todo)
    print(f"found {len(urls)} unique URLs · checking {len(todo)} · skipped {skipped}")

    results = []
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for url, status in ex.map(lambda u: check(u, args.timeout), todo):
            ok = (isinstance(status, int) and (200 <= status < 400 or status in (401, 403, 429)))
            results.append({"url": url, "status": status, "ok": ok})

    bad = [r for r in results if not r["ok"]]
    for r in bad:
        print(f"  FAIL {r['status']}: {r['url']}")
    print(f"checked: {len(results)} · ok: {len(results) - len(bad)} · failed: {len(bad)}")
    if args.json:
        Path(args.json).write_text(json.dumps({"checked": results, "skipped_substrings": skip}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
