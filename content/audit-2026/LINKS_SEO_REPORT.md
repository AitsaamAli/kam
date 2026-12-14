# Internal links, keywords and competitor audit (14 Dec 2026)

Scope: every deployed tax page. `/digital` is excluded; it is checked by `content/digital-guard/guard.py`.
- 1705 HTML files were parsed. Files whose URL is a 301 source in `vercel.json` were skipped, because Vercel never serves them.
- Indexable pages: 1704. Indexable guides under `/blogs/`: 1524.

Everything below can be reproduced offline from the repository. The two exceptions are Google Suggest (live) and the GSC export (owner file).

## How to reproduce

| Step | Command | Output |
|---|---|---|
| Links + keyword checks | `python3 content/audit-2026/links_seo_audit.py` | `content/audit-2026/links_seo_findings.json` |
| Site audit (facts, schema, meta, links, redirects) | `python3 content/audit-2026/audit.py` | `findings.json`; must print `OPEN: 0` |
| Overlap gate (standard 680-page set) | `python3 content/topic-fix/gate.py` | must end `680/680 clean` |
| Overlap on ALL indexable pages | `python3 content/topic-fix/gate.py $(python3 -c "import sys;sys.path[:0]=['content/topic-fix','content/lahore-areas'];import gate;print(' '.join(r for r,h in gate.indexed_pages()))")` | saved as `overlap_all_pages_14dec.txt` |
| Fixes applied in this PR | `python3 content/audit-2026/fix_inbound_links.py`; `python3 content/audit-2026/fix_anchor_targets.py` | idempotent (second run: 0 changes) |

### How `links_seo_audit.py` classifies links
Each link is placed in one zone:
- `nav`: inside `<header>` or `<nav>`
- `footer`: inside `<footer>` or `ka-footer`
- `related`: inside a `ka-related` or `related-guide` box
- `hub`: any link from `/blogs`, including the JS-rendered list
- `body`: everything else

## Results after the fixes in this PR

| ID | Check | Before | After | Status |
|---|---|---|---|---|
| IL1 | Broken internal link | 0 | 0 | clean |
| IL2 | Internal link through a redirect | 0 | 0 | clean |
| IL3 | In-text link to a noindex page | 0 | 0 | clean |
| IL4 | Orphan guide (no inbound link) | 0 | 0 | clean |
| IL5 | Guide linked only from /blogs or the menu | 3 | 0 | **fixed** |
| IL6 | Page with no link path from the homepage | 2 | 0 | **fixed** |
| IL6b | Click depth over 3 | 2 | 0 | **fixed** |
| IL7 | Guide with no in-text outbound link | 0 | 0 | clean |
| IL8 | Generic anchor ("click here", "read more") | 0 | 0 | clean |
| IL10 | Internal nofollow | 0 | 0 | clean |
| IL12 | `.html` in an internal link | 0 | 0 | clean |
| IL9 | Same anchor text → different pages | 63 | 58 | 17 wrong targets fixed; rest = duplicate-topic pages (see B) |
| IL14 | Over 250 internal links on a page | 2 | 2 | accepted: `/blogs` (the hub, 1607) and `/tax-consultant-lahore` (413, the Lahore area hub) |
| IL5b | Inbound only from "Related guides" boxes, no in-text link | 469 | 473 | informational; see C |
| audit.py | facts, schema, meta ≤160, titles, redirects | OPEN 0 | OPEN 0 | clean |

### Fixed in this PR
1. **IL5 / IL6 / IL6b**: 13 "Related guides" links were added by `fix_inbound_links.py`.
   - **IL5 cause:** the in-text links to these 3 guides sat on pages whose URLs now 301 elsewhere, so those links were never served.
     - `/blogs/how-non-filers-are-caught-by-fbr-lahore`
     - `/blogs/multiple-rental-properties-combined-income-expense-claim-pakistan-2026`
     - `/blogs/tax-return-filing-johar-town-block-h2-lahore`
   - **IL6 cause:** these two pages linked only to each other.
     - `/tax-for-ai-agencies-pakistan`
     - `/tax-for-automation-businesses-pakistan`
   - **IL6b:** these two pages were at click depth 4.
     - `/digital-agency-compliance-pakistan`
     - `/stripe-income-tax-pakistan`
2. **Anchor text pointing to the wrong page**: 17 links fixed by `fix_anchor_targets.py`. Only the href changed.

   | Anchor | Was | Now |
   |---|---|---|
   | "agricultural income" (Kahna, Bedian Road pages) | `/blogs/tax-consultant-revenue-society-lahore` | `/tax-on-agricultural-income-pakistan` |
   | "Tax Consultant Lahore Cantt" (homepage area list) | `/income-tax-filing` | `/tax-consultant-lahore-cantt` |
   | "Tax Consultant for Pakistanis in Dubai" | `/income-tax-filing` | `/blogs/best-tax-consultant-overseas-pakistanis-dubai` |
   | "income tax slabs Pakistan 2026" (3 guides) | `/blogs/income-tax-return-filing-pakistan` | `/blogs/income-tax-slab-pakistan-2026` |
   | "Salary Tax Calculator" / "GST Calculator" (sidebars on 5 pages) | `/#tools` | `/tools/salary-tax-calculator`, `/gst-calculator` |

   `/blogs/income-tax-return-filing-pakistan` lost its only in-text inbound links through this fix, so it got 2 "Related guides" links of its own.

## A. Overlap outside the 680-page gate set (owner decision needed)
`gate.py` was run on all 1587 indexable pages: 1419 are clean.

The 123 pages that fail on overlap (at least 15% shared 6-word shingles) group as follows:

| Group | Pages | Highest | Note |
|---|---|---|---|
| Lahore area pages `blogs/tax-consultant-*-lahore` | 104 | 23.3% (green-city / paragon-city) | City programme, parts 8–10. These pages share Lahore-wide fact blocks. The CLAUDE.md doorway rule is "overlap under 15%". |
| Service pages vs `/guides` index, and `contact` vs `pricing` | 16 | 17.2% | Listing pages repeat the service blurbs. Low risk. |
| `germany-visa-fbr-tax-return` vs `germany-student-visa-fbr-blocked-account` | 2 | 16.3% | A real topic pair. |
| `guides/index` vs `news/index` | 2 | 25.4% | Hub pages. |

Full list: `overlap_all_pages_14dec.txt`.

**Recommendation for the Lahore area pages:** decide per page from FBR data, as in PLAN.md. Either add a unique FBR valuation row or census fact and remove the shared Lahore block, or 301 the page to `/tax-consultant-lahore`. Do not noindex them in bulk: 2 of them had impressions even in the 24-hour GSC export.

## B. Pages competing for the same keyword (cannibalisation; owner decision needed)
Each pair below has self-canonicals on both pages and the same title words once brand, year and "best" are removed (check K6). IL9 shows the site linking to both pages with the same anchor.

| Pair | Text overlap | Suggested action |
|---|---|---|
| `/blogs/best-tax-consultant-{faisalabad,gujranwala,hyderabad,peshawar,rawalpindi,sialkot}` vs `/blogs/tax-consultant-{same city}` | 8.5–11.6% | Same title "Best Tax Consultant in X". Choose one page per city: merge the longer "best-" page into the city page, or give each page a different intent. A 301 changes URLs, so this is the owner's call. |
| `/blogs/cryptocurrency-tax-fbr-pakistan` vs `/blogs/tax-on-cryptocurrency-pakistan-2026` | 5.9% | Merge (301) the weaker page. |
| `/blogs/withholding-tax-pakistan-2026` vs `/blogs/withholding-tax-rates-pakistan-2026` | 10.1% | Merge, or make one the rate card and the other the process guide. |
| `/blogs/pakistan-tax-calendar-2026-27` vs `/guides/pakistan-tax-calendar-2026-27` | 0.6% | Same title; keep one. |
| `/tax-audit-preparation-checklist` vs `/tax-audit-preparation-checklist-pakistan` | 1.4% | Same title; keep one. |
| `/blogs/tax-consultant-airport-road-rawalpindi` vs `/blogs/tax-consultant-rwp-airport-rawalpindi` | 19.0% | Same area (PLAN.md part 6 left both). Merge. |
| `/blogs/rental-income-tax-guide-pakistan-2026` vs `/blogs/tax-on-rental-income-pakistan-2026` | (K5) | Same primary keyword. |
| `/blogs/fbr-audit-pakistan-2026` vs `/blogs/fbr-audit-procedure-pakistan-2026` | (K5) | Same primary keyword. |
| Service page vs blog: `/ntn-registration` vs `/blogs/ntn-registration-online-pakistan`; `/sales-tax-registration` vs `/blogs/sales-tax-registration-guide-pakistan`; `/blogs/company-registration-pakistan` vs `/secp-company-registration-guide-2026` | 0.1–0.6% | Different intent (service vs guide). Acceptable, but the anchors should send "service" words to the service page. |

## C. Pages linked only from "Related guides" boxes (IL5b, 473 pages)
These pages have inbound internal links, so they are not orphans. None of those links are in the article text. Google counts box links too, so this is low priority, not an error.

Spot check: 6 random pages were re-checked by plain grep. Every in-text inbound link found was on a self-link or on a redirected (never served) page. The classification is correct.

## D. Keyword checks (proxy, low priority)
K1–K4 compare the first meta-keywords entry with the title, H1, first 150 words and URL.
- Results: K1 89, K2 81, K3 65, K4 75.
- The meta-keywords tag is only a proxy for the intended keyword, and Google ignores it. K7 (479 pages without it) is informational only.
- No title or H1 was changed: CLAUDE.md does not allow it without a request.

## E. Keyword volume: what can and cannot be verified
- **No search-volume numbers are given in this report, because no allowed source provides them.**
  - Semrush is not allowed (CLAUDE.md).
  - OpenSEO has 2 credits left.
  - The GSC export in hand (`Filters.csv`) covers "Last 24 hours" only.
- **Google Suggest (free, allowed)** shows only whether demand exists. Raw responses are in `google_suggest_14dec.tsv`, fetched 14 Dec 2026 with gl=pk, hl=en.

  | Query | Suggest results |
  |---|---|
  | withholding tax certificate fbr | 10 |
  | crypto tax pakistan | 10 |
  | rental income tax pakistan | 10 |
  | withholding tax rates 2026 | 10 |
  | ntn registration online | 10 |
  | sales tax registration | 10 |
  | tax consultant faisalabad | 7 |
  | best tax consultant faisalabad | 4 |
  | freelancer tax return pakistan | 4 |
  | faceless audit fbr | 1 |
  | rectification fbr | 0 |
  | fbr questionnaire dnfbp | 0 |
  | tax on mobile bill pakistan | 0 |
  | fbr audit procedure | 0 |

- **GSC, last 24 hours** (332 pages, 1,526 impressions, 8 clicks): a sample only, not volume.
  - The top page is `/blogs/how-to-file-income-tax-return-fbr-iris-2026`: 331 impressions at position 3.8, CTR 0.3%.
  - The top query is "iris fbr": 306 impressions, 0 clicks. It is a navigational query (people want iris.fbr.gov.pk), so a low CTR is expected. It is not a title problem.
- **Needed for real volumes:** the GSC Performance export (Queries + Pages) for the last 3 months and the last 16 months.

## F. Competitor view
Competitor sitemaps were read on 13 Dec 2026:

| Competitor | URLs / posts |
|---|---|
| bacoconsultants | 275 URLs |
| legalpk | 441 URLs |
| taxaccountant.pk | 100 posts |
| waystax | 94 posts |
| pitctax | 23 posts |
| pakfiler | 20 URLs |

taxationpk.com refuses automated requests and was not used. Topic gaps are in `content/competitor-gaps-2026/GAPS.md`.

Re-checked on 14 Dec 2026 against our titles and H2s. No dedicated page exists yet for:
1. **s.164 withholding certificate**: Suggest shows demand (10 suggestions).
2. **Faceless audit**: Suggest shows demand (1).
3. **s.221 rectification**: no Suggest data; competitors have pages.
4. **DNFBP AML/CFT questionnaire notice**: no Suggest data; high intent.
5. **s.236 telephone/internet tax**: no Suggest data.

Our structural strengths compared with these competitors:
- one FBR-sourced fact layer: law quotes and dated "Official sources" lines
- a Short answer on every guide
- no broken or redirected internal links
- every guide reachable from the homepage within 3 clicks
