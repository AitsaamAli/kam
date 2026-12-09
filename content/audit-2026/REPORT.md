# Full-site audit, 8 December 2026

Reproduce: `python3 content/audit-2026/audit.py` (offline, all HTML) and `python3 content/audit-2026/live.py` (live HTTP).
Every finding has a stable check ID; `findings.json` lists each one with status `open` or `reviewed` (+ reason).

## Scope
2,116 HTML files; 1,965 indexable URLs; 1,965 sitemap URLs; 755 redirects; llms.txt files.
Checks: redirects (RD1-4), sitemap/robots (SM1-3, R1-2), titles (T1-5), meta descriptions (D1-5), canonicals (C1-5),
H1 (H1-2), lang/viewport (A1-2), Open Graph (O1-3), images alt/size/lazy (I1-3), mixed content (X1), page weight (P1-2),
JSON-LD validity, ratings, FAQ visibility, multiple FAQPage, article author/dates (S1-6), owner and spam-policy rules
(F1 24/7, F2 'FBR Certified', F3 ratings/stars, F4 TCC claims, F5 stale facts, F6 author credentials, F7 tax/digital
cross-links), thin/duplicate bodies (W1-2), internal links (L1 broken, L2 via redirect, L3 orphan, L4 missing asset,
L5 .html links), llms.txt (G1-4), plus overlap gate (680/680), NAP, hreflang and live status.

## Fixed in this PR
| Check | Found | Fix |
|---|---|---|
| S3 FAQ schema question not visible (Google FAQ rule) | 11 on 7 pages | `fix_faq.py`: schema text aligned to visible text (4 pages); missing Q&A added visibly (Zhob x2, DG Khan) |
| L2 internal links through a redirect | 101 on 34 pages | `fix_links.py`: pointed at final URL; 5 'Nishtar Colony' list items whose target was merged removed |
| L3 orphan page | 1 | contextual link from /blogs/overseas-pakistani-tax-filing-2026 |
| F5 stale deadline (30 Sep as open) | 1 page | `fix_facts.py`: IRIS-live page text + dated note (31 Oct 2026, passed) |
| F5 s.7E present tense without note | 1 page | Islamabad filing page: 'omitted by Finance Act 2026' note |
| F3 star glyphs | 2 pages + star icon by every GBP link (1,627 footers, 13 badges) | removed / Google icon (`fix_star_icons.py`, footer source in ui-2026/apply.py) |
| Audit false positives (apostrophes in attributes, JS `<title>`) | D2 2, D4 15, T5 1 | regex fixed |

## Clean (0 findings)
Redirect chains/loops, sitemap vs noindex/redirect, canonicals, H1, lang/viewport, OG, JSON-LD validity, rating schema,
broken links, missing assets, llms.txt links and lines, 'FBR Certified', TCC claims, stale cash-withdrawal rate,
duplicate bodies, NAP (one phone +92 328 4675162, one address), hreflang (16 pages, reciprocal), live: 1,965/1,965 URLs 200
without X-Robots-Tag noindex, 755/755 redirects to the right target (301/308).

## Reviewed, not changed (reasons in findings.json)
- T3: 234 titles over 65 characters (owner rule: titles stay unless asked).
- F7: /digital footer 'Privacy' links to /privacy (owner decision: keep, or separate /digital/privacy).
- X1: 78 links to http://www.srb.gos.pk/ (SRB https certificate fails; no https redirect).
- P2: /blogs is 1.27 MB raw (about 150 KB gzipped).
- F1, F6, F5-236C, some F3: hand-checked false positives.
- Owner item: '5000+ Clients' badge on /blogs/why-kamboh-associates-best-tax-consultant-pakistan cannot be verified from /about.

## Cross-verification pass (8 Dec 2026, second method)
Independent checks, not done by the first pass: site-wide 8-gram overlap on all 1,965 indexable pages (not only the 680-page
gate set), live SERPs for two money keywords (Pakistan, desktop), competitor llms.txt/schema, and a fact check of tax claims
against the ITO amended to 30.06.2026.

Found and fixed (`fix_it_export.py`; new audit checks F8/F9 stop regressions):
- 'SRO 1006(I)/2024' (and '/2021') cited on 9 pages as the IT export tax source. It is a Customs Rules amendment (Gwadar PKR
  trade). True source: ITO s.154A(1)(a) + First Schedule Part III Division IVA: 0.25% only for exporters registered with and
  certified by PSEB, tax years 2024-2029 (Finance Act 2026 replaced 2026 with 2029); any other services export 1%; final under
  s.154A(2) once the return is filed.
- 'Section 153' given as the 0.25% section (foreign remittance, AdSense) on 8 pages: corrected to s.154A.
- '100% exemption under Section 65F ... to June 2029' on 5 pages and '0% tax for PSEB companies' on the exemptions guide:
  s.65F(1)(c) was omitted by the Finance Act 2022 and Second Schedule clause (133) by the Finance Act 2021. Corrected.
- '80% of remittances via banking channels' condition (from the omitted clauses): removed.
- Karachi guide: goods export WHT 1% -> 1.25% (Division IV, Finance Act 2026).

Still open (next fix, not done here): about 24 freelancer/creator pages still say in general terms that freelancers or
AdSense earners pay 0.25%, and some describe an option to choose slab rates instead. Each sentence needs the PSEB condition
(else 1%), and the opt-out wording needs checking against s.154A. Site-wide overlap: about 37 pages outside the gate set share
15-38% text (lawyers/doctors 38%, Shopify/software-house 36%, Upwork/Amazon 33%, Fiverr/TikTok 33%, calculators 25-29%).

## Fact fix 2 (8 Dec 2026): IT export, creators, s.153

- S.R.O. 1125(I)/2023 ("100% IT export exemption") had no FBR source and contradicts the ITO; removed from 8 pages. /export-services-tax-exemption-pakistan rewritten at the same URL around s.154A (H1, schema, FAQ).
- "IT export exemption / zero tax / full refund" claims replaced with s.154A (0.25% PSEB / 1%, final tax) on 20 pages; testimonials kept.
- Creator pages: s.154B 5% box (11 pages); AdSense/TikTok no longer 0.25%.
- s.153 rates corrected (goods 5/5.5%, services 4-15%, contracts 7.5/8%, minimum tax s.153(3)) on 9 pages incl. /withholding-tax and the WHT rate cards; s.154B row added.
- S.R.O. 669(I)/2026 and 1691(I)/2026 references removed (unverified).
- New audit checks F8 (SRO 1125/669, social media 0.25%). Audit OPEN 0; gate 680/680.

## Near-duplicates (9 Dec 2026)

- 16 templated "Complete Guide" blocks removed (shared word for word; s.153 7-10% "adjustable", refund and "ACCA-certified" claims). FAQ schema questions from those blocks removed; 12 empty FAQPage scripts dropped.
- Doctors and lawyers: new verified section (s.153(1)(b) 15%, minimum tax s.153(3)); old 7.5% "adjustable / refund" lines fixed; doctors slab table replaced by a link to the slab guide.
- Five Lahore pages: shared deadline note and intro rewritten per page.
- Tax content pairs above 15%: 20 -> 0 (excluding calculators/hubs that share the official slab table). Audit OPEN 0; gate 680/680.
