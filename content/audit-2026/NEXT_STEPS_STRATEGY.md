# Site health check and traffic plan (16 Dec 2026)

## 1. Crawling: can Google reach every page?

**Yes. Verified offline with `content/audit-2026/links_seo_audit.py`.**

- All 1702 indexable tax pages can be reached from the homepage through plain HTML links. JavaScript is not needed: check IL6c = 0.
- The farthest page is 3 clicks from the homepage: checks IL6b and IL6d = 0.
- Two pages used to be reachable only through the JavaScript list on /blogs. Three were at click depth 4. All five got "Related guides" links (`fix_inbound_links.py`).
- Every indexable page is in `sitemap.xml`; no indexable page is missing from it.
- There are 0 broken internal links, 0 links through redirects and 0 orphan pages.
- Live check with `live.py` (16 Dec 2026):
  - all 2012 sitemap URLs return 200
  - all 755 redirects go to the right place

## 2. Bugs

All 1704 indexable pages were opened in Chromium at three widths: phone 375px, tablet 768px and desktop 1280px. The scan used `serve.py` and `browser_scan.js`.

| Check | Result |
|---|---|
| JavaScript errors | 0 |
| Console errors | 0 |
| Missing CSS, JS or image files | 0 |
| Pages not returning 200 | 0 |
| Sideways scroll on phones (before this PR) | 16 pages |
| Sideways scroll on phones (after this PR) | 0 |
| Sideways scroll on tablet / desktop | 0 |

**The 16-page fix:** one CSS rule in `/assets/ka-ui.css`. Wide tables now scroll inside themselves, and layout columns may shrink.
- `apply.py` bumped the asset version to v=7.
- `apply.py` used to add a second stylesheet link when the version changed. It now replaces the old one in place.

**Facts:** 3 pages still said the deadline was 15 October 2026. They now carry the standard dated note: FBR extended the deadline to 31 October 2026, and that date has passed. Script: `content/facts-2026/deadline_oct15_fix.py`.

`audit.py` OPEN = 0. It covers facts, schema JSON, meta ≤160, titles, redirects and the forbidden claims.

## 3. Blog quality (SEO / AEO / E-E-A-T)

Every indexable guide under /blogs was checked with `content/audit-2026/blog_quality.py`: 1524 guides (640 topic, 884 city/area). **876 pass every check.**

| Check | Pages missing it | Note |
|---|---|---|
| Author byline linked to /authors/aitsaam-ali | 0 | |
| "From our practice" block | 0 | |
| WhatsApp CTA | 0 | |
| /pricing link | 0 | |
| Link to an official source (FBR, SECP, …) | 0 | |
| Article schema with author and dates | 0 | |
| One H1 | 0 | |
| FAQ schema questions visible on the page | 0 | |
| Short answer box | 226 | 212 city/area, 14 topic |
| Dated "Official sources" line | 135 | |
| Topic guide under 1,600 words | 142 | Older pages, written before the Nov 2026 standard |
| dateModified older than 120 days | 165 | |
| No FAQ section or schema | 4 | Acceptable: FAQ is not required |

Every Short answer and sources line has to be written page by page from the ITO text. CLAUDE.md does not allow a shared or templated answer. These are next-session work (step 3 below), not part of this PR.

**Two facts about Google that shape the plan:**
- **FAQ rich results:** since August 2023, Google shows FAQ rich results only for well-known government and health websites. Our FAQPage schema still helps Google and AI answers understand the page, but it will not show the FAQ dropdown in results.
  - Source: Google Search Central blog, "Changes to HowTo and FAQ rich results", 8 Aug 2023.
- **Scaled content:** Google's March 2024 spam policies name "scaled content abuse": many pages made mainly to rank, with little unique value. This is the biggest risk for our 884 city/area pages.
  - Source: Google Search Central blog, "New ways we're tackling spammy, low-quality content on Google Search", 5 Mar 2024.

## 4. Why traffic is low, and what to do next

### What the data shows
The only Search Console data available is 24 hours (export of 11 Dec 2026):

| Group | Pages with impressions | Impressions |
|---|---|---|
| Whole site | 332 | 1,526 (8 clicks) |
| 640 topic guides | 189 | 1,167 |
| Service and root pages | 112 | 310 |
| 884 city/area pages | 31 | 49 |

So more than half of the site (the city/area pages) brings about 3% of impressions. A sample this small is a signal, not proof. The longer GSC export in step 1 settles it.

### Plan, in order of impact

1. **Get real data (owner, 10 minutes).**
   - Export from Search Console → Performance → Pages and Queries, for the last 3 months and the last 16 months.
   - Also export Indexing → Pages, the "Crawled/Discovered – currently not indexed" lists.
   - Every decision below is made from these files, not guessed.
2. **Fewer, stronger pages: consolidate (owner decides URLs).**
   - City/area pages with 0–5 impressions in 16 months and no unique official fact: 301 each to its city hub. Lahore areas → /tax-consultant-lahore.
   - Same-title pairs: keep one page per topic and 301 the other. The list is in `LINKS_SEO_REPORT.md` section B: best-tax-consultant-X vs tax-consultant-X, crypto, withholding, tax calendar, audit checklist.
   - This lowers the scaled-content risk and concentrates links on fewer pages.
3. **Fix the pages that already get impressions.**
   - Take the top 50 pages by impressions from the 3-month export.
   - Add a Short answer where it is missing.
   - Add the dated Official sources line.
   - Update the facts to Finance Act 2026, then bump dateModified, because the content really changed.
   - Rewrite the title or meta only where CTR is below about 2% at position 1–5. Changing titles needs the owner's approval each time (CLAUDE.md).
4. **Google Business Profile: most "tax consultant Lahore" leads come from the map pack.**
   - Correct primary category, services, hours (the office hours in CLAUDE.md), and photos of the office.
   - A weekly post.
   - Ask real clients for a review after the work is finished. No incentives and no fake reviews.
   - Keep the NAP (name, address, phone) the same everywhere.
5. **Earn real links and mentions. No paid or grey-hat links.**
   - Consistent NAP listings in trusted Pakistani business directories.
   - The Lahore Tax Bar and chamber member listings, if the firm is eligible.
   - Useful guest articles on recognised business news sites.
   - Being quoted on Finance Act changes.
   - One strong page that others want to cite, e.g. a "Finance Act 2026: what changed for individuals" table with links to the FBR text.
6. **New content only where data shows demand.**
   - Topics from GSC queries that no page answers yet, plus the competitor gaps in `GAPS.md`: s.164 certificate, faceless audit, s.221 rectification, DNFBP questionnaire.
   - About 2–4 strong guides a month instead of large batches.
   - Each new guide is linked from 3+ existing related guides.
7. **Measure leads, not only visits.**
   - Track WhatsApp and call clicks as GA4 events.
   - Each month, compare leads per page and expand what converts.

### Rules every guide must keep (checklist)
- [ ] Topic not already covered by another page (check the full site, not only the gate set).
- [ ] Short answer first: 2–4 sentences with the number and the ITO section.
- [ ] Facts only from FBR/SECP/FMU/provincial texts, quoted to the section; dated "Official sources" line.
- [ ] Commercial part:
  - "done for you" box near the top
  - service section: what we do, risks of doing it yourself, how it works
  - fee from /pricing only
  - WhatsApp CTA
- [ ] E-E-A-T:
  - author byline linked
  - "From our practice" block
  - FBR Registered (never "Certified")
  - no ratings or review counts
- [ ] FAQ only with questions people really ask (GSC, Google Suggest), visible on the page and matching the schema.
- [ ] 3+ in-text links to related guides and 1 link to the service page; linked from 3+ existing pages.
- [ ] Gates before publishing:
  - `gate.py` 680/680 clean
  - `audit.py` OPEN 0
  - `links_seo_audit.py` with IL1–IL6d at 0
  - `browser_scan.js` with 0 errors
- [ ] After the deploy: check the live page and ping IndexNow.
