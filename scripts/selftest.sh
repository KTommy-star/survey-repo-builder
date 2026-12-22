#!/usr/bin/env bash
# selftest.sh — assemble a throwaway repo from the templates and exercise every script.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SKILL="$(cd "$HERE/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/repo/site/data" "$TMP/repo/assets/logo" "$TMP/repo/assets/teaser" "$TMP/repo/docs" "$TMP/repo/.github/ISSUE_TEMPLATE"
cp "$SKILL/templates/README.template.md" "$TMP/repo/README.md"
cp "$SKILL/templates/CONTRIBUTING.template.md" "$TMP/repo/CONTRIBUTING.md"
cp "$SKILL/templates/CITATION.template.cff" "$TMP/repo/CITATION.cff"
cp "$SKILL/templates/issue_correction.md" "$TMP/repo/.github/ISSUE_TEMPLATE/correction.md"
cp "$SKILL/templates/issue_suggestion.md" "$TMP/repo/.github/ISSUE_TEMPLATE/suggestion.md"
printf 'MIT\n' > "$TMP/repo/LICENSE"
printf '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10"/></svg>\n' > "$TMP/repo/assets/logo/logo.svg"
cp "$TMP/repo/assets/logo/logo.svg" "$TMP/repo/assets/logo/logo-dark.svg"
cp "$TMP/repo/assets/logo/logo.svg" "$TMP/repo/assets/teaser/teaser.svg"
printf 'pdf\n' > "$TMP/repo/docs/manuscript.pdf"
cp "$SKILL/templates/index.template.html" "$TMP/repo/site/index.html"
echo '{"items":[{"id":"demo"}]}' > "$TMP/repo/site/data/evidence-matrix.json"

echo "[1/4] generated-block sync"
cat > "$TMP/blocks.json" <<'JSON'
{"GENERATED COUNTS":"**3 items · 4 comparisons · 5 categories**"}
JSON
python3 "$HERE/generate_readme.py" "$TMP/repo/README.md" "$TMP/blocks.json"
python3 "$HERE/generate_readme.py" "$TMP/repo/README.md" "$TMP/blocks.json" --check

echo "[2/4] evidence-matrix extraction + --check"
python3 "$HERE/extract_matrix.py" "$HERE/fixtures/sample_matrix.tex" --out "$TMP/matrix.json" > /dev/null
python3 "$HERE/extract_matrix.py" "$HERE/fixtures/sample_matrix.tex" --out "$TMP/matrix.json" --check > /dev/null

echo "[3/4] repo audit (anonymous)"
python3 "$HERE/repo_audit.py" "$TMP/repo" --anonymous | tail -2

echo "[4/4] link checker (dry: README of the repo only)"
python3 "$HERE/check_links.py" "$TMP/repo/README.md" --skip "shields.io,ORG" | tail -2

echo "[5/6] one-command scaffold (new_repo.py) + audit"
python3 "$HERE/new_repo.py" "$TMP/scaffold" --title "Selftest Survey" --full-title "Selftest Survey: Subtitle" --one-liner "One liner." --slug selftest-survey --n1 3 --n2 4 --n3 5 > /dev/null
python3 "$HERE/repo_audit.py" "$TMP/scaffold" --anonymous | tail -1

echo "[6/6] bind real matrix data into site template"
python3 "$HERE/bind_site_data.py" --template "$SKILL/templates/index.template.html" --data "$TMP/matrix.json" --out "$TMP/scaffold/site/index.html" | tail -1
grep -q "alpha2026" "$TMP/scaffold/site/index.html" && echo "matrix data bound"

echo "[7/7] generated-asset canvas transparency"
python3 - "$SKILL" <<'PYCHECK'
import glob, sys, xml.etree.ElementTree as ET
root = sys.argv[1]
bad = []
for f in sorted(glob.glob(root + "/assets/*.svg") + glob.glob(root + "/templates/editorial/*.svg")):
    r = ET.parse(f).getroot()
    vb = r.get("viewBox", "0 0 0 0").replace(",", " ").split()
    vw, vh = float(vb[2]), float(vb[3])
    for el in r.iter():
        if el.tag.split("}")[-1] != "rect":
            continue
        try:
            x, y, w, h = (float(el.get(k, "0")) for k in ("x", "y", "width", "height"))
        except ValueError:
            continue
        fill = (el.get("fill") or "").strip().lower()
        if w >= vw * 0.98 and h >= vh * 0.98 and abs(x) < 2 and abs(y) < 2 and fill not in ("", "none", "transparent"):
            bad.append(f)
if bad:
    print("opaque full-canvas background in: " + ", ".join(sorted(set(bad))))
    sys.exit(1)
print("transparent canvas OK")
PYCHECK

echo "SELFTEST OK"
