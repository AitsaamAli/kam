"""GEO/AEO entity clean-up (9 Dec 2026). Google: structured data must describe the page truthfully; self-serving
reviews on a LocalBusiness/Organization are not eligible and owner rule forbids review/rating markup.
1. index.html organization: drop `review` (3 testimonials as schema; visible testimonial text stays) and `founder`
   (owner rule: Aitsaam Ali is credited only as Author). WebSite gets "@id"; its SearchAction is removed
   (/blogs has no ?q= search; Google retired the sitelinks search box in Nov 2024).
2b. A main entity whose mainEntityOfPage is a different URL than the page's canonical (copied from another page)
   is removed when the page has its own.
2. Pages carrying both an Article and a BlogPosting for the same page (two main entities with different headlines
   and dates): the older Article node is removed, BlogPosting stays.
3. Inline publisher/author objects without "@id" get the site-wide @ids.
4. Person "Aitsaam Ali" nodes without jobTitle get "Author".
Idempotent: only scripts that change are re-serialised."""
import glob, json, re
R = "/home/user/kam/"
ORG = "https://kambohassociates.com/#organization"
PER = "https://kambohassociates.com/authors/aitsaam-ali#person"
SCRIPT = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def nodes(d):
    return d if isinstance(d, list) else d.get("@graph", [d]) if isinstance(d, dict) else []


def fix_page(rel, t):
    cm = re.search(r'<link rel="canonical" href="([^"]+)"', t)
    canon = cm.group(1).rstrip("/") if cm else None
    blocks = [(m, json.loads(m.group(1))) for m in SCRIPT.finditer(t)]
    has_bp = {}
    for _, d in blocks:
        for x in nodes(d):
            if x.get("@type") == "BlogPosting":
                mp = x.get("mainEntityOfPage")
                has_bp[(mp or {}).get("@id") if isinstance(mp, dict) else mp] = True
    out, pos, changed = [], 0, False
    for m, d in blocks:
        orig = json.dumps(d, ensure_ascii=False, sort_keys=True)
        items = nodes(d)
        keep = []
        for x in items:
            mp = x.get("mainEntityOfPage")
            mpid = (mp or {}).get("@id") if isinstance(mp, dict) else mp
            if x.get("@type") == "Article" and mpid in has_bp and (canon is None or mpid == canon):
                continue  # duplicate main entity
            if x.get("@type") in ("Article", "BlogPosting") and canon and mpid and mpid.rstrip("/") != canon \
                    and len([y for y in items if y.get("@type") in ("Article", "BlogPosting")]) + sum(
                        1 for _, d2 in blocks for y in nodes(d2) if y is not x and y.get("@type") in ("Article", "BlogPosting")) > 1:
                continue  # main entity copied from another page; the page keeps its own
            if x.get("@id") == ORG:
                x.pop("review", None); x.pop("founder", None)
            if x.get("@type") == "WebSite":
                x.setdefault("@id", "https://kambohassociates.com/#website"); x.pop("potentialAction", None)
            pub = x.get("publisher")
            if isinstance(pub, dict) and pub.get("name") == "Kamboh Associates" and "@id" not in pub:
                pub["@id"] = ORG
            for a in (x.get("author") if isinstance(x.get("author"), list) else [x.get("author")]):
                if isinstance(a, dict) and a.get("name") == "Aitsaam Ali":
                    a.setdefault("@id", PER); a.setdefault("jobTitle", "Author")
            if x.get("@type") == "Person" and x.get("name") == "Aitsaam Ali":
                x.setdefault("jobTitle", "Author")
            keep.append(x)
        if isinstance(d, list):
            d = keep
        elif isinstance(d, dict) and "@graph" in d:
            d["@graph"] = keep
        elif not keep:
            d = None
        new = None if d is None else json.dumps(d, ensure_ascii=False, sort_keys=True)
        out.append(t[pos:m.start()])
        if new == orig:
            out.append(m.group(0))
        else:
            changed = True
            if d is not None:
                out.append('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>")
        pos = m.end()
    out.append(t[pos:])
    return "".join(out), changed


n = 0
for p in sorted(glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html")):
    t = open(p, encoding="utf-8").read()
    t2, ch = fix_page(p[len(R):], t)
    if ch:
        open(p, "w", encoding="utf-8").write(t2); n += 1
print("pages changed", n)
