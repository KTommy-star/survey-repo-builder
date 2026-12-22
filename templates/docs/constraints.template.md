# Constraints & fact ledger — `__REPO_NAME__`

> Fill this in **before** writing any README, site or teaser. Every number and claim in the repo must trace back to a row here.

## 1. Review status

- Manuscript status: `manuscript under review` / `accepted at __VENUE__` / `arXiv preprint` / `published`
- Anonymous review: `yes` / `no`
- May the PDF be public? `yes (anonymous version only)` / `no` / `after acceptance`
- May code/data be public? `__YES_NO_NOTE__`

## 2. Anonymity rules (if anonymous = yes)

- [ ] No names, affiliations, emails, personal homepages, ORCID, acknowledgements, funding IDs
- [ ] No "our previous work", no "accepted", no venue name unless policy allows
- [ ] `CITATION.cff` uses `Anonymous Author(s)`; commit author is an org account
- [ ] PDF metadata scrubbed (`pdfinfo` / `exiftool`); images without author EXIF
- [ ] Website has no analytics/identifying links; Issues are the only feedback channel

## 3. Fact ledger (single source of truth)

| Quantity | Value | Source in manuscript (section / macro / table) | Used in |
| --- | ---: | --- | --- |
| Reports in depth | `__N1__` | `main.tex` abstract / `\CoreReports` | README badges, hero metrics, site |
| Outcome contrasts | `__N2__` | `\OutcomeCount` | README, site |
| Research families | `__N3__` | `\OutcomeFamilies` | README, site |
| Figures | `__N4__` | `\includegraphics` list | site figures |
| __OTHER__ | `__VAL__` | `__REF__` | `__WHERE__` |

**Claim ceiling** — allowed phrasings (copy verbatim from the paper where possible):
- "Source checks were editorial."
- "Independent readings and reader evaluation remain outstanding."
- "An unresolved field indicates incomplete extraction or an uncertain match to the source."

**Forbidden phrasings**: "verified", "first", "only", "state-of-the-art", "proves", "accepted" (until true).

## 4. Assets & licences

| Asset | Source | Licence | Record |
| --- | --- | --- | --- |
| Code / scripts | original | MIT | `LICENSE` |
| Text (README/site) | original | CC BY 4.0 (or per publisher) | `LICENSE` |
| Figures | manuscript | as paper | `docs/asset-provenance.md` |
| Fonts | Google Fonts (Noto Sans / Inter / JetBrains Mono / Newsreader) | OFL | record in provenance |
| Teaser | AI + typography | original | prompt file + tool |

## 5. Owners

| Role | Who | Scope |
| --- | --- | --- |
| Maintainer / merge | `__NAME_OR_HANDLE__` | README, site, releases |
| Data / matrix | `__NAME__` | `site/data/*`, `extract_matrix.py` |
| Visual | `__NAME__` | teaser, logo, social preview |
| Issue triage | `__NAME__` | ≤72h first response |
