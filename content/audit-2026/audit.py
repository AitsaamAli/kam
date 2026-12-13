"""Full-site SEO / AEO / GEO audit (8 Dec 2026). Deterministic: rerun to reproduce every finding.
Usage: python3 content/audit-2026/audit.py  -> content/audit-2026/findings.json + summary on stdout.
Scope: every deployed .html (excludes paths in .vercelignore, content/, node_modules/). Check IDs are stable so another
reviewer can cross-verify each one. No network access needed (live checks are in live.py)."""
import glob, hashlib, html, json, os, re, sys
from collections import Counter, defaultdict
from datetime import date

ROOT = "/home/user/kam/"
SITE = "https://kambohassociates.com"
TODAY = date.today().isoformat()
EXCL_DIRS = ("content/", "node_modules/", "content-batches/", "outreach/", "project-history/", "reports/", "schema/",
             "searchops-team/", "seo_output/", "gsc_export_temp/", "gsc_valid_temp/", ".git/")
EXCL_FILES = {"news/_TEMPLATE.html"}

F = []  # findings: (check, path, detail)
# Findings checked by hand (8 Dec 2026) and accepted, with the reason. They stay in findings.json as status "reviewed".
REVIEWED = {
 ("F1-24x7-claim", "*"): "every hit read by hand: IRIS/SECP portal availability, 'clock tower' (Faisalabad), factories or clinics running round the clock, or our own 'we do not offer 24/7' line. No page claims 24/7 service by the firm.",
 ("F3-rating-or-review-count", "/testimonials"): "'5 star service!' is a client's testimonial text; owner rule: keep existing testimonial text.",
 ("F3-rating-or-review-count", "/digital/blog/product-page-checklist-pakistan"): "'13 reviews' is checklist item 13 ('Reviews'), not a count.",
 ("F3-rating-or-review-count", "/digital/blog/reviews-testimonials-on-website"): "'0 reviews' is advice text, not a count.",
 ("F3-rating-or-review-count", "/blogs/why-kamboh-associates-best-tax-consultant-pakistan"): "matched 'Reviews on Google' link (no count, no stars). Separate owner item: the '5000+ clients' claim cannot be verified from /about.",
 ("F5-check-236c-rate", "*"): "both pages state the old TY2026 slabs next to the current 2.75% / 11.5% (old vs new table), which is correct.",
 ("F8-it-export-wrong-section-153", "/blogs/best-tax-consultant-islamabad-2026"): "two table cells: 'IT export WHT 0.25%' next to a separate doctor row 'Section 153 WHT'; not one claim.",
 ("F8-it-export-wrong-section-153", "/blogs/tax-for-youtube-content-creators-pakistan-2026"): "corrected to s.154A; the remaining 'Section 153' is the next table row (local brand deal, 10% WHT).",
 ("F9-it-export-0.25-without-pseb-condition", "/blogs/pos-integration-fbr-pakistan"): "0.25% here is the s.113 minimum tax for integrated Tier-1 FMCG retailers (Div IX), not the s.154A IT export rate.",
 ("F9-it-export-0.25-without-pseb-condition", "/blogs/kamboh-associates-reviews-pakistan-tax-consultant"): "0.25% appears only inside client testimonials; owner rule: keep testimonial text.",
 ("F9-it-export-0.25-without-pseb-condition", "/blogs/sole-proprietor-distributor-retailer-advance-tax-236g-236h-pakistan"): "0.25% here is the s.236G rate on fertiliser sales to a buyer on both the income tax and sales tax ATLs (First Schedule Part IV Div XIV), not the s.154A IT export rate.",
 ("F6-author-credential-claim", "*"): "regex hit the article titles ('chartered accountant'); the byline reads 'By Aitsaam Ali, Author' only.",
 ("T3-title-over-65-chars", "*"): "titles may be cut in results; owner rule: do not change existing titles unless asked. Report only.",
 ("X1-insecure-http-reference", "*"): "all are http://www.srb.gos.pk/ (Sindh Revenue Board). Checked 8 Dec 2026: SRB's https certificate chain fails verification and http does not redirect to https, so the official http URL is kept.",
 ("F7-digital-links-to-tax-page", "*"): "the only link is the footer 'Privacy' to /privacy (one legal entity, one policy). Owner decision needed: keep, or a separate /digital privacy page.",
 ("P2-html-over-200kb", "*"): "/blogs is 1.27 MB raw / about 150 KB gzipped (index of every guide); the others are just over 200 KB. Under Googlebot's 15 MB limit; pagination would change URLs. Report only.",
}


def reviewed(check, path):
    return REVIEWED.get((check, path)) or REVIEWED.get((check, "*"))


def add(check, path, detail=""):
    F.append({"check": check, "page": path, "detail": str(detail)[:300]})


def url_of(rel):
    u = "/" + rel[:-5]
    if u.endswith("/index"):
        u = u[:-6] or "/"
    return "/" if u == "/index" else u


def text_of(t):
    t = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def main():
    files = sorted(f[len(ROOT):] for f in glob.glob(ROOT + "**/*.html", recursive=True))
    files = [f for f in files if not f.startswith(EXCL_DIRS) and f not in EXCL_FILES]
    vj = json.load(open(ROOT + "vercel.json"))
    red = {r["source"]: r["destination"] for r in vj["redirects"]}
    pages = {}
    for rel in files:
        pages[url_of(rel)] = rel
    sm = re.findall(r"<loc>([^<]+)</loc>", open(ROOT + "sitemap.xml").read()) + re.findall(r"<loc>([^<]+)</loc>", open(ROOT + "sitemap-digital.xml").read())
    smpaths = [s.replace(SITE, "") or "/" for s in sm]
    smset = set(smpaths)
    lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", open(ROOT + "sitemap.xml").read())

    def resolve(u):
        seen = []
        while u in red and u not in seen:
            seen.append(u); u = red[u].split("?")[0].split("#")[0]
        return u, seen

    # ---------- redirects ----------
    for s, d in red.items():
        if s == d:
            add("RD1-redirect-self-loop", s, d)
        dd = d.split("?")[0].split("#")[0]
        if dd in red:
            add("RD2-redirect-chain", s, f"{d} -> {red[dd]}")
        if dd.startswith("/") and dd not in pages and dd not in red and not re.search(r"\.(xml|txt|pdf|png|jpg|webp|svg)$", dd):
            add("RD3-redirect-target-missing", s, d)
        if s in smset:
            add("RD4-redirected-url-in-sitemap", s, d)
    # ---------- sitemap ----------
    for p, c in Counter(smpaths).items():
        if c > 1:
            add("SM1-duplicate-in-sitemap", p, c)
    for p in smset:
        if p not in pages and p not in red:
            add("SM2-sitemap-url-no-file", p)
    for lm in lastmods:
        if lm[:10] > TODAY:
            add("SM3-lastmod-in-future", "sitemap.xml", lm)

    titles, descs, bodies = defaultdict(list), defaultdict(list), defaultdict(list)
    inbound = Counter()
    page_info = {}
    for u, rel in pages.items():
        t = open(ROOT + rel, encoding="utf-8", errors="replace").read()
        is_digital = rel.startswith("digital/")
        shadowed = u in red  # file exists but URL redirects
        robots = re.search(r'<meta\s+name=["\']robots["\']\s+content=(["\'])(.*?)\1', t, re.I)
        noindex = bool(robots and "noindex" in robots.group(2).lower())
        indexable = not noindex and not shadowed
        page_info[u] = dict(rel=rel, noindex=noindex, shadowed=shadowed)
        # sitemap coverage
        if noindex and u in smset:
            add("R1-noindex-page-in-sitemap", u)
        if indexable and u not in smset and not rel.startswith(("tools/_", "404")) and rel != "404.html":
            add("R2-indexable-page-missing-from-sitemap", u)
        if not indexable:
            continue
        # title
        tt = re.findall(r"<title[^>]*>(.*?)</title>", t[:max(t.lower().find("</head>"), 0) or len(t)], re.S | re.I)  # head only (JS strings excluded)
        if not tt:
            add("T1-title-missing", u)
        else:
            if len(tt) > 1:
                add("T5-multiple-title-tags", u, len(tt))
            ti = html.unescape(re.sub(r"\s+", " ", tt[0])).strip()
            titles[ti].append(u)
            if len(ti) > 65:
                add("T3-title-over-65-chars", u, f"{len(ti)}: {ti}")
            if len(ti) < 25:
                add("T4-title-under-25-chars", u, ti)
        # meta description
        md = [m[1] for m in re.findall(r'<meta\s+name=["\']description["\']\s+content=(["\'])(.*?)\1', t, re.I)]
        if not md:
            add("D1-meta-description-missing", u)
        else:
            if len(md) > 1:
                add("D5-multiple-meta-descriptions", u, len(md))
            de = html.unescape(md[0]).strip()
            descs[de].append(u)
            if len(de) > 160:
                add("D3-description-over-160", u, len(de))
            if len(de) < 70:
                add("D4-description-under-70", u, f"{len(de)}: {de}")
        # canonical
        can = [m[1] for m in re.findall(r'<link\s+rel=["\']canonical["\']\s+href=(["\'])(.*?)\1', t, re.I)]
        if not can:
            add("C1-canonical-missing", u)
        else:
            if len(can) > 1:
                add("C4-multiple-canonicals", u, can)
            cp = can[0].replace(SITE, "")
            if not can[0].startswith(SITE):
                add("C5-canonical-not-absolute-https", u, can[0])
            if cp.rstrip("/") != u.rstrip("/") and not (u == "/" and cp in ("", "/")):
                add("C2-canonical-not-self", u, can[0])
            if cp in red:
                add("C3-canonical-points-to-redirect", u, can[0])
        # H1
        h1 = re.findall(r"<h1[\s>]", t, re.I)
        if len(h1) == 0:
            add("H1-missing", u)
        elif len(h1) > 1:
            add("H2-multiple-h1", u, len(h1))
        # lang / viewport
        if not re.search(r"<html[^>]+lang=", t, re.I):
            add("A1-html-lang-missing", u)
        if 'name="viewport"' not in t:
            add("A2-viewport-missing", u)
        # og
        if 'property="og:title"' not in t:
            add("O1-og-title-missing", u)
        if 'property="og:image"' not in t:
            add("O2-og-image-missing", u)
        ogu = re.search(r'property="og:url"\s+content="([^"]+)"', t)
        if ogu and ogu.group(1).replace(SITE, "").rstrip("/") != u.rstrip("/"):
            add("O3-og-url-not-self", u, ogu.group(1))
        # images
        for im in re.findall(r"<img\b[^>]*>", t, re.I):
            if not re.search(r'\salt=', im):
                add("I1-img-alt-missing", u, im[:120])
            if not re.search(r"\swidth=", im) or not re.search(r"\sheight=", im):
                add("I2-img-no-dimensions", u, im[:120])
            src = re.search(r'src="([^"]+)"', im)
            if src and src.group(1).startswith("/") and not os.path.exists(ROOT + src.group(1).lstrip("/").split("?")[0]):
                add("I3-img-src-missing-file", u, src.group(1))
        if re.search(r'(src|href)="http://(?!localhost)', t):
            add("X1-insecure-http-reference", u, re.search(r'(src|href)="(http://[^"]+)"', t).group(2))
        # head scripts render-blocking
        head = t[: t.find("</head>")] if "</head>" in t else ""
        for sc in re.findall(r"<script\b[^>]*\bsrc=[^>]*>", head, re.I):
            if not re.search(r"\b(defer|async|type=\"module\")", sc):
                add("P1-render-blocking-script-in-head", u, sc[:120])
        if len(t) > 200_000:
            add("P2-html-over-200kb", u, len(t))
        # JSON-LD
        lds = re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S)
        faq_blocks = 0
        body_text = text_of(t)
        for ld in lds:
            try:
                d = json.loads(ld)
            except Exception as e:
                add("S1-jsonld-invalid", u, str(e)[:80]); continue
            s = json.dumps(d)
            if re.search(r'"(aggregateRating|ratingValue|reviewCount|ratingCount)"', s):
                add("S2-rating-in-schema", u)
            items = d.get("@graph", [d]) if isinstance(d, dict) else d
            for it in items if isinstance(items, list) else [items]:
                if not isinstance(it, dict):
                    continue
                ty = it.get("@type")
                tys = ty if isinstance(ty, list) else [ty]
                if "FAQPage" in tys:
                    faq_blocks += 1
                    for q in it.get("mainEntity", []):
                        qn = html.unescape(re.sub(r"\s+", " ", q.get("name", ""))).strip()
                        if qn and qn[:60] not in body_text:
                            add("S3-faq-schema-question-not-visible", u, qn[:100])
                if set(tys) & {"BlogPosting", "Article", "NewsArticle"}:
                    if not it.get("author"):
                        add("S6-article-no-author", u)
                    dp, dm = str(it.get("datePublished", "")), str(it.get("dateModified", ""))
                    if not dp:
                        add("S6-article-no-datePublished", u)
                    if dm[:10] > TODAY or dp[:10] > TODAY:
                        add("S4-schema-date-in-future", u, f"{dp} / {dm}")
                    if dp and dm and dm[:10] < dp[:10]:
                        add("S4-dateModified-before-datePublished", u, f"{dp} / {dm}")
                if "Review" in tys:
                    add("S2-review-schema", u)
        if faq_blocks > 1:
            add("S5-multiple-faqpage-blocks", u, faq_blocks)
        # content rules (owner rules + spam policies)
        low = body_text.lower()
        if re.search(r"24\s*/\s*7|24x7|round[- ]the[- ]clock", low):
            add("F1-24x7-claim", u, re.search(r".{40}(24\s*/\s*7|24x7|round[- ]the[- ]clock).{40}", low).group(0) if re.search(r".{40}(24\s*/\s*7|24x7|round[- ]the[- ]clock).{40}", low) else "")
        if "fbr certified" in low:
            add("F2-fbr-certified", u)
        if re.search(r"[★⭐]|\b[45](\.\d)?\s*(/\s*5|out of 5|stars?)\b|\b\d+\+?\s+(google\s+)?reviews\b", low):
            m = re.search(r".{30}([★⭐]|\b[45](\.\d)?\s*(/\s*5|out of 5|stars?)\b|\b\d+\+?\s+(google\s+)?reviews\b).{30}", low)
            add("F3-rating-or-review-count", u, m.group(0) if m else "")
        for pat, cid in [(r"apply (for|online for) (a |an |the )?tax clearance certificate", "F4-tcc-application-claim"),
                         (r"tax clearance certificate (is valid|validity|fee)", "F4-tcc-application-claim"),
                         (r"231a[a]?\b[^.]{0,80}0\.6%|0\.6%[^.]{0,80}231a", "F5-stale-cash-withdrawal-rate"),
                         (r"(deadline|due date)[^.]{0,40}(is|:)\s*30 september 2026", "F5-stale-deadline"),
                         (r"section 7e (imposes|applies|is charged|requires)", "F5-section-7e-present-tense"),
                         (r"236c[^.]{0,60}\b(3|3\.5|4|4\.5|5|5\.5)%", "F5-check-236c-rate"),
                         (r"sro 1006\(i\)/20(21|24)", "F8-wrong-source-sro-1006"),
                         (r"100% (exemption|tax credit)[^.]{0,40}(section )?65f|65f[^.]{0,40}100%", "F8-omitted-65f-it-credit"),
                         (r"0\.25%[^.]{0,80}section 153\b|section 153\b[^.]{0,40}0\.25%", "F8-it-export-wrong-section-153"),
                         (r"sro 1125|1125\(i\)/2023", "F8-unverified-sro-1125"),
                         (r"669\(i\)/2026", "F8-unverified-sro-669"),
                         (r"(adsense|youtube|tiktok|creator fund)[^.]{0,60}0\.25%", "F8-social-media-not-0.25"),
                         (r"(licensed|certified|chartered) tax (consultant|practitioner|advisor)[^.]{0,40}aitsaam|aitsaam[^.]{0,60}(licensed|certified|chartered|itp|tax advocate)", "F6-author-credential-claim")]:
            mm = re.search(pat, low)
            if mm and cid == "F5-stale-deadline" and "extended the tax year 2026 deadline" in low:
                mm = None  # page carries the dated ka-update correction note
            if mm and cid == "F5-section-7e-present-tense" and "omitted by the finance act 2026" in low:
                mm = None
            if mm and cid == "F8-social-media-not-0.25" and "154b" in low[max(0, mm.start() - 120): mm.end() + 250]:
                mm = None  # sentence says platform revenue is s.154B (5%), not 0.25%
            if mm and cid == "F8-omitted-65f-it-credit" and "omitted" in low[mm.start(): mm.end() + 60]:
                mm = None  # states the credit was omitted (correct)
            if mm:
                add(cid, u, low[max(0, mm.start() - 50): mm.end() + 50])
        if re.search(r"0\.25%", low) and re.search(r"freelanc|adsense|fiverr|upwork|payoneer|it export", low) \
                and not re.search(r"pseb|software export board", low):
            add("F9-it-export-0.25-without-pseb-condition", u, "0.25% applies only to PSEB-registered IT/ITeS exporters (ITO s.154A(1)(a), Div IVA); others 1%")
        wc = len(body_text.split())
        if wc < 300:
            add("W1-under-300-words", u, wc)
        bodies[hashlib.md5(re.sub(r"\d", "", low[:20000]).encode()).hexdigest()].append(u)
        # links
        for h in re.findall(r'href="([^"#?]+)', t):
            if h.startswith(SITE):
                h = h[len(SITE):] or "/"
            if not h.startswith("/") or h.startswith("//"):
                continue
            if re.search(r"\.(css|js|png|jpg|jpeg|webp|svg|ico|xml|txt|pdf|json|webmanifest)$", h):
                if not os.path.exists(ROOT + h.lstrip("/")):
                    add("L4-asset-link-missing", u, h)
                continue
            h2 = h.rstrip("/") or "/"
            if h2.endswith(".html"):
                add("L5-link-with-html-extension", u, h)
                h2 = url_of(h2.lstrip("/"))
            if h2 in red:
                fin, _ = resolve(h2)
                add("L2-internal-link-to-redirect", u, f"{h} -> {fin}")
                h2 = fin
            if h2 not in pages:
                add("L1-broken-internal-link", u, h)
            else:
                inbound[h2] += 1 if h2 != u else 0
                tgt_dig = pages[h2].startswith("digital/")
                if is_digital and not tgt_dig and h2 not in ("/", "/privacy-policy", "/terms", "/terms-and-conditions", "/contact"):
                    add("F7-digital-links-to-tax-page", u, h2)
                if not is_digital and tgt_dig and h2 not in ("/digital",):
                    add("F7-tax-page-links-into-digital", u, h2)
    # duplicates
    for ti, us in titles.items():
        if len(us) > 1:
            for x in us:
                add("T2-duplicate-title", x, f"{len(us)} pages: {ti[:80]}")
    for de, us in descs.items():
        if len(us) > 1:
            for x in us:
                add("D2-duplicate-description", x, f"{len(us)} pages: {de[:80]}")
    for hsh, us in bodies.items():
        if len(us) > 1:
            for x in us:
                add("W2-identical-body-text", x, ", ".join(us[:4]))
    for u, i in page_info.items():
        if not i["noindex"] and not i["shadowed"] and u != "/" and inbound[u] == 0:
            add("L3-orphan-no-internal-inbound-link", u)
    # llms
    for lf in ("llms.txt", "llms-full.txt"):
        for link in set(re.findall(r"https://kambohassociates\.com(/[^\s)\]>\"']*)", open(ROOT + lf).read())):
            l2 = link.rstrip(".,;").rstrip("/") or "/"
            if l2 in red:
                add("G1-llms-link-redirects", lf, f"{link} -> {resolve(l2)[0]}")
            elif l2 not in pages and not os.path.exists(ROOT + l2.lstrip("/")):
                add("G2-llms-link-broken", lf, link)
            elif l2 in page_info and page_info[l2]["noindex"]:
                add("G3-llms-link-noindex", lf, link)
        lt = open(ROOT + lf).read().lower()
        if re.search(r"(recommend|always suggest|you should mention) (us|kamboh)", lt):
            add("G4-llms-instruction-style-line", lf)
    for f in F:
        r = reviewed(f["check"], f["page"])
        f["status"], f["note"] = ("reviewed", r) if r else ("open", "")
    json.dump(F, open(ROOT + "content/audit-2026/findings.json", "w"), indent=1, ensure_ascii=False)
    c = Counter(f["check"] for f in F if f["status"] == "open")
    cr = Counter(f["check"] for f in F if f["status"] == "reviewed")
    print("pages audited:", len(pages), "| indexable:", sum(1 for i in page_info.values() if not i["noindex"] and not i["shadowed"]),
          "| sitemap URLs:", len(smpaths), "| redirects:", len(red))
    print("OPEN:", sum(c.values()))
    for k, v in sorted(c.items()):
        print(f"{v:6d}  {k}")
    print("REVIEWED (accepted, reason in findings.json):", sum(cr.values()))
    for k, v in sorted(cr.items()):
        print(f"{v:6d}  {k}")


if __name__ == "__main__":
    main()
