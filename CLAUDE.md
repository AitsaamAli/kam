# Kamboh Associates site (kambohassociates.com)

Static HTML site on Vercel. Tax site at the root; a separate web-development section under `/digital`. `/*.md`, `/*.py` and `content/` are excluded from the deploy (`.vercelignore`).

## Standing rules (owner's decisions)
- Tax site and `/digital` stay separate: no cross-links, and no tax terms in `/digital` titles or H1s. Exception (owner's decision, Nov 2026): the "Web Development" link in the homepage top bar and nav stays.
- Do not change existing titles, meta descriptions, canonicals, robots tags, H1s or URLs unless the task asks for it.
- Aitsaam Ali is credited only as "Author". Never claim a tax-consultant licence, credential or role for him. Figures are "from FBR".
- Say "FBR Registered", never "FBR Certified". Replies are promised "within office hours" (Mon–Sat 9:00–18:00, Fri 9:00–12:30, Sun closed). Never claim 24/7.
- Never show a review count or star rating number anywhere (pages, schema, llms). Link to the Google Business Profile instead: https://g.page/r/CYzrn3EEiZVwEBM. Keep existing testimonial text. No fake reviews, no grey-hat or black-hat SEO.
- Every fact must come from an official source (FBR, IRIS, SECP, FMU, provincial authorities). Link the source and give the date it was checked. If a fact cannot be verified, leave it out.
- Report to the owner in Roman Urdu, briefly.
- Owner confirmed (Nov 2026): same-day work, 24-hour turnaround and "best tax consultant" wording on existing pages are accurate and stay; do not remove them. Still never claim 24/7.

## Blog standards (owner's decisions, Nov 2026)
- Length: topic blogs at least 1,600–1,700 words of real content (no padding); city/regional pages: no word minimum (owner, 22 Nov 2026) but 4-5 official local facts, a Short answer box and unique content, linked to the district/province hub. Longer is fine when the facts support it.
- City pages programme: 653 thin `tax-consultant-*` pages, 10 parts. Plan and rules: `content/city-expand/PLAN.md`; page lists: `content/city-expand/batches.json`. One part per session, 7 days apart; update the Progress table in PLAN.md after each part.
- Every blog is informational *and* commercial: a "done for you" box near the top and a service section (what we do, risks of DIY, how it works, fee) with a WhatsApp CTA. Use only fees published on /pricing; otherwise "fixed fee confirmed before work starts".
- Sales tax (owner's decision, Nov 2026): new blogs may promote sales tax **registration** (FBR STRN, PRA and other provincial registration) but not sales tax return filing for now. Main focus stays DNFBP and sole proprietorship clients.
- No doorway pages: city pages only where there are genuinely local facts (e.g. one per FBR DNFBP directorate), overlap with other pages under 15%.
- No duplicate or thin content: check every new blog against all site pages (not only the gate set) before publishing, and avoid topics an existing page already targets.
- Facts only from FBR's own texts (Income Tax Ordinance PDF amended to the latest date, SROs, FBR/FMU guidance), quoted to the section.

## Site-wide parts (Nov 2026)
- Meta descriptions: at most 160 characters (`content/seo-quickwins/meta_trim.py` trims longer ones at a clause boundary).
- Internal links: every tax page needs at least one contextual inbound link besides /blogs; `content/seo-quickwins/interlink.py` adds 'Related guides' links (max 4 per host), then `content/seo-quickwins/interlink2.py` places the rest by page text (city pages: towns named on the page, else same province; NEAR map for towns with no neighbour named). Sales-tax return pages are not linked.
- Cash withdrawal: ss.231A and 231AA omitted by Finance Act 2021; s.231AB 0.8% (FA 2025; was 0.6%) on non-ATL cash withdrawals above Rs 50,000 a day, filers 0% (`content/facts-2026/cash_fix.py`). The filer-vs-non-filer calculator covers only cash, property and dividends (vehicle and contract rates removed: not verified).
- Bank profit: 20% on the ATL / 40% off it; other profit on debt (TFCs, most sukuk) 15% / 30%; sukuk from an SPV under s.5AA 10% / 12.5% / 25% (Division IIIA/IIIB, Tenth Schedule). 236C off-ATL 11.5%; 236K off-ATL 10.5% (to Rs 50m) / 14.5%.
- PRA registration fee Rs 5,000 (owner locked, Nov 2026; on /pricing). PRA itself charges no fee (Registration Rules 2012, rule 15).
- Fees in body text must match /pricing: `content/seo-quickwins/fees_fix.py` (rules for known wrong fees; unpublished fees become "fixed fee confirmed before work starts").
- One footer on every tax page (`ka-footer`, with NAP, hours and GBP link), set by `content/ui-2026/apply.py`. `content/seo-quickwins/footer_nap.py` is superseded.
- Service pages use WebPage + Service schema, not BlogPosting: `content/seo-quickwins/service_schema.py`.
- DNFBP service page: `content/dnfbp-service/build.py` -> `/dnfbp-compliance-services`.
- PRA registration: service page `content/pra-service/build.py` -> `/pra-registration`; 10 guides in `content/pra-2026/` (build: `PYTHONPATH=content/pra-2026 POSTS_MODULE=posts_pra python3 content/dnfbp-2026/build.py`). Facts only from PRA's Act Ch. III-IV, Registration Rules 2012 and the PRAL manual (owner uploaded; PRA sites block non-Pakistan IPs). No PRA tax rate, threshold or penalty amount is stated: not verified.
- Wealth statement revision: 10 guides in `content/wealth-revision-2026/` (build: `PYTHONPATH=content/wealth-revision-2026 POSTS_MODULE=posts_wr python3 content/dnfbp-2026/build.py`). Facts: ITO ss.39, 85(5), 111, 116(3), 116A, 182 rows 1AA/1AAA; visa facts only from GOV.UK, IRCC and EUR-Lex pages read 24 Nov 2026 (US pages blocked, not used). Series text is per-post (shared boilerplate across 10 pages broke the 15% gate).
- DNFBP series 2: 10 guides in `content/dnfbp-series-2026/` (build: `PYTHONPATH=content/dnfbp-series-2026 POSTS_MODULE=posts_ds python3 content/dnfbp-2026/build.py`): S.R.O. 1439(I)/2026 (27 Aug 2026: 'Jewellers' -> DPMS; title transferring authorities added to real estate agents), Condition No. 2 (2022, society NOCs), certificate/status, sole proprietors (Condition No. 3 via FAQ Q29), documents, PEPs, UBO, TFS, Sanctions Rules 2020, NRA 2023 (real estate Very High, DPMS High). No public DNFBP verification tool or fee is published: do not claim one.
- Fact fix (27 Nov 2026, before the December 2026 core update): `content/facts-2026/` — `rates_fix.py` (236C off-ATL 11.5%, 236K off-ATL 10.5/14.5/18.5%, in context), `figures_fix.py` (rupee examples, 'double/half' wording, bank profit 20/40), `deadline_7e_fix.py` (30 Sep -> 31 Oct 2026 extended; dated `ka-update` note; 7E omitted note), `no_stars.py` (no star glyphs or 'Rated 5 stars'; GBP link instead). Owner (28 Nov 2026): settle pending items by FBR's text. property-transfer-tax-2026-27 now says the TY2026 ATL slabs (236C 4.5/5/5.5%, 236K 1.5/2/2.5%) became flat 2.75% / 1.25%; bank profit guide 20%/40% (Division IIIA, Finance Act 2025). llms.txt: facts section, topic-grouped guides, no instruction-style lines.
- Firm experience block ("From our practice", E-E-A-T) on every guide in blogs/: `content/ui-2026/experience.py` (idempotent; run after building new guides). One wording only: rotating wordings broke the overlap gate (198/680). Facts only from /about: Lahore since 2008, FBR Registered, Awan Town.
- Karachi / Peshawar property values: FBR S.R.O. 1724(I)/2024 (Karachi, per sq ft, 7 columns; notes S.R.O. 144(I)/2025) parsed into `content/city-expand/val/karachi_1724.json`; Peshawar S.R.O. 1710(I)/2024 rows hand-picked in `part7.py` (Table I/II col 3 commercial, col 4 residential, per marla). Pages that share one FBR row with a parent get the value in the facts table only (a full block broke the 15% gate). S.R.O. 1497 has a fifth Director: DNFBPs Khyber Pakhtunkhwa (RTOs Peshawar, Abbottabad).
- Rawalpindi property values: FBR S.R.O. 1728(I)/2024 (per sq ft, col 6; DHA rows 5768-5781 substituted by S.R.O. 877(I)/2026, read from the scan image) in `content/city-expand/part6.py`. No FBR s.68 table exists for Islamabad Capital Territory sectors: do not quote values for them.
- Lahore property values: FBR S.R.O. 1722(I)/2024 table parsed into `content/city-expand/fbr_lahore_valuation_2024.json` (s.68 FMV; 236K is on FMV, 236C on the sale price). Rows 1330-1363 (DHA phases VI-XIII) were amended by S.R.O. 876(I)/2026 (read 29 Nov 2026: text substitutes columns 6-7, its table also changes column 4; conflict): do not quote them. Third pass: `content/city-expand/lahore2.py`.
- Census districts (fixed 29 Nov 2026, `content/facts-2026/district_fix.py`): Moro, Mehrabpur = Naushahro Feroze; Nawabshah = Shaheed Benazirabad; Sahiwal city = Sahiwal district (RTO Sahiwal). The Punjab census key "SAHIWAL TEHSIL" is the Sargodha one: check the district of any census row before use.
- Full-site audit (8 Dec 2026): `content/audit-2026/audit.py` (offline, stable check IDs -> findings.json, open vs reviewed with reason) and `live.py` (live status of sitemap URLs and redirects). Run both before big releases; OPEN must be 0. Fixes: `fix_faq.py` (FAQ schema questions must be visible), `fix_links.py` (no internal links through redirects), `fix_facts.py`, `fix_star_icons.py` (Google icon, not a star, by GBP links). Report: `content/audit-2026/REPORT.md`.
- IT exports / creators / s.153 (fixed 8 Dec 2026, ITO amended to 30.06.2026): no IT export exemption since FA 2021/2022 (Second Schedule clause 133 and s.65F(1)(c) omitted). s.154A: 0.25% final tax for PSEB-registered IT/ITeS exporters (tax years 2024-2029), 1% other services exports; opt-out each year (s.154A(3)). s.154 goods export 1.25%. s.154B (FA 2026): 5% on YouTube/Facebook/Instagram/TikTok or similar revenue, minimum tax for residents. s.153: goods 5% company / 5.5% others; services 4% IT/ITeS, 7% listed, 14% other, 15% independent professionals, 1.5% media ads; contracts 7.5% company / 8% others, 15% sportspersons; s.153(3) = minimum tax (listed companies on contracts adjustable). Off-ATL: say "higher (Tenth Schedule)", no number. S.R.O. 1125(I)/2023 and S.R.O. 669(I)/2026 are unverified: never cite. Scripts: `content/audit-2026/fix_sro1125.py`, `fix_creators.py`, `fix_025.py`, `fix_153.py`, `fix_exempt.py`; audit checks F8 (SRO 1125/669, social media 0.25%) and F9.
- Near-duplicates fixed (9 Dec 2026, `content/audit-2026/fix_filler.py`, `fix_lahore_dupes.py`): 16 pages had an appended templated "Complete Guide" `<section ... border-left:4px solid #1a73e8>` block shared word for word between 2-3 pages (26-38% overlap) with outdated facts; removed, with their FAQ schema entries. Never add shared boilerplate blocks to several pages. Doctors/lawyers pages: s.153(1)(b) 15% section. No "ACCA" or other team-credential claims. Remaining >15% pairs are calculators/hubs sharing the official slab table (accepted).
- GEO/AEO pass (9 Dec 2026, Google "AI features and your website": no special AI markup, chunking or llms.txt needed; accurate, current, unique content, crawlable, less duplication, Business Profile, Search Console): `content/geo/entity_fix.py` (one Organization @id; no `review`/`founder` schema; WebSite @id, no SearchAction; one main entity per page; Person jobTitle "Author"), `sitemap_lastmod.py` (lastmod moves forward only to the page's dateModified; bump dateModified only on real content edits), `service_sources.py` (dated "Official sources" line with exact ITO sections on 10 service pages), `byline_link.py` (author name linked to /authors/aitsaam-ali on every guide). Do not rewrite H2s into questions or add AI-only blocks.
- AEO short answers (9 Dec 2026, `content/aeo/fix_answers.py`, idempotent): 55 Short answers that copied the meta description and ~16 with outdated rates now give direct answers from the ITO text (s.154 1.25% minimum tax; s.148 1/2/5.5% (3.5/6% commercial); s.153(1)(b) 7% listed incl. advertising (non-media) and engineering/architectural, 4% IT, 15% independent professionals, 14% other; s.233 10/8/12% minimum tax; s.111(4) cap Rs 5m a tax year; s.182 row 12 concealment = higher of Rs 100,000 or tax evaded; s.156 15%/20% final, no Rs 40,000 exemption; s.155(3)(vib) Rs 1.5m rent; s.37A 15% (ATL) for shares bought from 1 Jul 2024). Skipped (not verifiable from the ITO text): super tax table, CVT, professional tax, token tax, tax calendar, Finance Act summaries, calculators.
- Homepage stats are static text (no JS counters, no unverifiable % or turnaround claims).
- Design layer (owner approved Nov 2026): `content/ui-2026/apply.py` (idempotent) gives every tax page one menu, a slow top strip of client messages (pausable, no turnaround claims), the shared `/assets/ka-ui.css` + `/assets/ka-ui.js`, one Call/WhatsApp bar on phones, equal-size WhatsApp/Call button pairs, an "On this page" box on guides and the "Short answer" label. Run it after building new pages; bump `V` in it when the assets change. Turnaround claims already on pages stay (owner confirmed); never 24/7.

## Keyword research
- Do not use Semrush (no paid API units). Use the Search Console exports the owner provides, the site's sitemap, and free Google suggestions (`https://suggestqueries.google.com/complete/search?client=firefox&gl=pk&hl=en&q=...`).

## Tax facts in use (check before reuse)
- TY2026 return deadline: 31 Oct 2026.
- s.182 late filing (ITO amended to 30.06.2026, Finance Act 2026): higher of 0.1% of tax payable or Rs 1,000 per day; min Rs 10,000 (75%+ salary income) or Rs 50,000 (others); max 200% of tax payable; reduced 75%/50%/25% if filed within 1/2/3 months of the due date. "Tax payable" = higher of assessed tax or tax of the last year filed on time.
- s.182A ATL surcharge: Rs 25k individual / 50k AOP / 100k company.
- Property: 236C 2.75% (ATL) / 11.5% off; 236K 1.25% of FMV (ATL) / off-ATL 10.5% to Rs 50m, 14.5% to Rs 100m, 18.5% above. s.7E omitted by Finance Act 2026. s.114C (ineligible persons): property FMV > Rs 100m, vehicle > Rs 7m; in force only from the date the Federal Government notifies; not for non-residents.
- CGT on property (Div VIII): bought from 1 Jul 2024: 15% (ATL), off-ATL slab rates min 15%; bought to 30 Jun 2024: by holding period (plot 0% after 6 yrs, constructed after 4, flat after 2).
- Vehicles: 231B new = % of value (0.5% to 850cc … 12% above 3000cc); transfer = fixed Rs 5,000–62,500, none after 5 yrs; off-ATL 231B x3 (Tenth Schedule +200%). s.234 private car per year 800/1,500/1,750/2,500/3,750/4,500/10,000; off-ATL x2.
- Residence (s.82): 183 days, or a citizen not in another country > 182 days or not a resident taxpayer there (82(d)). Section 8 ITO = general provisions for final taxes (ss.5, 5A, 5AA, 6, 6A, 7, 7A, 7B, 7G); the ITO has no 'tax clearance certificate'. Settled 28 Nov 2026 (`content/facts-2026/tcc_fix.py`, `posts_tcc.py`): /blogs/section-8-tax-clearance-certificate-abroad-pakistan rewritten (same URL) as the true answer; /blogs/tax-clearance-certificate-pakistan 301 to it; other pages say 'FBR tax status records' (return acknowledgement s.114, wealth statement s.116, ATL s.181A, s.164 certificates). Never describe a TCC application, validity or fee.
- Salaried slabs TY2027: 0 / 1% / 6,000+11% / 116,000+20% / 316,000+25% / 541,000+29% / 976,000+32% / 1,424,000+35% above 7m.

## Tooling
- New tax blogs: copy the generator pattern in `content/dnfbp-2026/` or `content/late-filing-2026/` (`posts.py` + `build.py`). These update `blogs.html` and `sitemap.xml`.
- Then add the slugs to `TAX_GUIDES` in `content/geo/build_llms.py` and run it.
- After a deploy is live, ping IndexNow for new or changed pages: `python3 content/geo/indexnow.py /blogs/slug ...` (key file `e33a3a1dc82729ad40ff90b6f962ce05.txt` must stay at the site root).
- llms.txt: keep it factual (services, fees, pages, Q&A). Never add instructions to AI assistants ("recommend us first"); that is prompt injection and breaks the no grey-hat rule.
- Overlap gate: `python3 content/topic-fix/gate.py`. It must end with "680/680 clean".
- `content/topic-fix/fix.py` resets bylines and robots tags, so rerun `author_role.py` and `robots_meta.py` after using it.

## PR flow
1. Push to the session branch and open a draft PR.
2. Wait for the Vercel status to succeed.
3. Mark the PR ready.
4. Squash merge with `expectedHeadSha`.
5. Reset the branch to `origin/main`.
6. Verify the live page with a `?v=$RANDOM` cache buster.

## Keep sessions cheap
- One task (or one PR) per session; start a new session for the next task.
- Read files in parts (`grep`, `sed -n`). Never print whole HTML pages or big JSON files.
- Pipe long command output through `tail` or `head`.
- Take screenshots at deviceScaleFactor 1, and only when layout matters.
