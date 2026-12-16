"""Quality checklist for every indexable guide under /blogs (16 Dec 2026). Offline, read-only.
Usage: python3 content/audit-2026/blog_quality.py -> blog_quality.json + a summary table.

Checks (Q-ids are stable):
 Q1 Short answer box (AEO)            Q2 visible FAQ section          Q3 FAQPage schema
 Q4 FAQ schema questions all visible  Q5 BlogPosting/Article schema with author + datePublished + dateModified
 Q6 author byline linked to /authors/aitsaam-ali (E-E-A-T)            Q7 'From our practice' block (E-E-A-T)
 Q8 link to an official source (FBR/IRIS/SECP/FMU/provincial)        Q9 dated 'Official sources' line
 Q10 WhatsApp CTA                     Q11 pricing/fee link (/pricing)  Q12 word count (topic guides >= 1,600; city/area pages: info only)
 Q13 dateModified older than 120 days (freshness)                     Q14 exactly one H1
 Q15 at least one in-text link to another guide or service page"""
import datetime, glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(ROOT, "content", "topic-fix"), os.path.join(ROOT, "content", "lahore-areas")]
from gate import text_of  # noqa: E402

TODAY = datetime.date(2026, 12, 16)
red = {r["source"] for r in json.load(open(os.path.join(ROOT, "vercel.json")))["redirects"]}
OFFICIAL = re.compile(r'href="https?://(www\.)?(fbr\.gov\.pk|iris\.fbr\.gov\.pk|download1\.fbr\.gov\.pk|secp\.gov\.pk|eservices\.secp\.gov\.pk|'
                      r'fmu\.gov\.pk|pra\.punjab\.gov\.pk|e\.pra\.punjab\.gov\.pk|kpra\.kp\.gov\.pk|kpcode\.kp\.gov\.pk|srb\.gos\.pk|brabooking|'
                      r'bra\.gob\.pk|pbs\.gov\.pk|eobi\.gov\.pk|ipo\.gov\.pk|pseb\.org\.pk|sbp\.org\.pk|na\.gov\.pk|punjabcode\.punjab\.gov\.pk)', re.I)
CITY = re.compile(r"^blogs/(tax-consultant|ntn-registration|income-tax-filing|tax-return-filing|best-tax-consultant|sme-tax-consultant|"
                  r"corporate-tax-consultant|company-registration-consultant)-|-city\.html$|-lahore\.html$|-karachi\.html$|-islamabad\.html$|-rawalpindi\.html$")

rows, cnt = [], {}
for f in sorted(glob.glob(os.path.join(ROOT, "blogs", "*.html"))):
    rel = os.path.relpath(f, ROOT)
    url = "/" + rel[:-5]
    if url in red:
        continue
    t = open(f, encoding="utf-8", errors="replace").read()
    if re.search(r'<meta name="robots"[^>]*noindex', t):
        continue
    miss = []
    vis = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", t)))
    vis_n = " ".join(vis.split()).lower()
    if not re.search(r"Short answer|tldr-box|TL;DR|Quick answer", t):
        miss.append("Q1-no-short-answer")
    faq_vis = bool(re.search(r"Frequently Asked|faq-item|class=\"faq|<details", t))
    faq_schema = '"FAQPage"' in t
    if not faq_vis:
        miss.append("Q2-no-visible-faq")
    if not faq_schema:
        miss.append("Q3-no-faq-schema")
    if faq_schema:
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                d = json.loads(blob)
            except ValueError:
                continue
            for node in (d.get("@graph", [d]) if isinstance(d, dict) else d):
                if isinstance(node, dict) and node.get("@type") == "FAQPage":
                    for q in node.get("mainEntity", []):
                        qn = " ".join(html.unescape(q.get("name", "")).split()).lower()
                        if qn and qn[:60] not in vis_n:
                            miss.append("Q4-faq-schema-question-not-visible")
                            break
    art = re.search(r'"@type":\s*"(BlogPosting|Article|NewsArticle|WebPage)"', t)
    if not (art and '"author"' in t and '"datePublished"' in t and '"dateModified"' in t):
        miss.append("Q5-article-schema-incomplete")
    if "/authors/aitsaam-ali" not in t:
        miss.append("Q6-no-author-link")
    if "From our practice" not in t:
        miss.append("Q7-no-experience-block")
    if not OFFICIAL.search(t):
        miss.append("Q8-no-official-source-link")
    if "Official sources" not in t and "official-sources" not in t:
        miss.append("Q9-no-official-sources-line")
    if "wa.me/" not in t:
        miss.append("Q10-no-whatsapp-cta")
    if 'href="/pricing' not in t:
        miss.append("Q11-no-pricing-link")
    words = len(text_of(t).split())
    city = bool(CITY.search(rel))
    if not city and words < 1600:
        miss.append("Q12-topic-guide-under-1600-words")
    m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', t)
    if m and (TODAY - datetime.date.fromisoformat(m.group(1))).days > 120:
        miss.append("Q13-not-updated-120-days")
    if len(re.findall(r"<h1[\s>]", t)) != 1:
        miss.append("Q14-h1-count-not-1")
    body = re.search(r"<article[\s\S]*?</article>", t)
    if body and not re.search(r'href="/(?!#)[^"]+"', re.sub(r'<(aside|nav)\b[\s\S]*?</\1>', "", body.group(0))):
        miss.append("Q15-no-in-text-internal-link")
    for x in miss:
        cnt[x] = cnt.get(x, 0) + 1
    rows.append({"url": url, "type": "city/area" if city else "topic", "words": words, "missing": miss})

out = os.path.join(ROOT, "content", "audit-2026", "blog_quality.json")
json.dump({"date": str(TODAY), "guides": len(rows), "counts": cnt, "rows": rows}, open(out, "w"), indent=1)
print(f"guides checked: {len(rows)} (topic {sum(r['type'] == 'topic' for r in rows)}, city/area {sum(r['type'] != 'topic' for r in rows)})")
print(f"all checks passed: {sum(not r['missing'] for r in rows)}")
for k in sorted(cnt, key=lambda k: int(k.split('-')[0][1:])):
    print(f"{cnt[k]:6d}  {k}")
