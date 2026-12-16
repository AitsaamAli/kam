#!/usr/bin/env python3
"""Internal-linking + on-page keyword audit of every deployed tax page (owner asked, 14 Dec 2026).

Deterministic and offline: re-running it on the same commit gives the same output, so any reviewer (person or AI) can
verify each finding. Every finding carries evidence (page, href, anchor text or the compared strings).

Scope: every .html that Vercel deploys (see .vercelignore), excluding /digital (separate section, own guard).
Link zones: 'nav' (inside <header>/<nav>), 'footer' (<footer>), 'related' (ka-related / related-guide boxes),
'hub' (links on /blogs listing page), 'body' (everything else = contextual).

Output: content/audit-2026/links_seo_findings.json and printed summary.
Run:    python3 content/audit-2026/links_seo_audit.py
"""
import html, json, os, re, sys
from collections import defaultdict, deque
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = "https://kambohassociates.com"
EXCL_DIRS = ("content/", "content-batches/", "outreach/", "project-history/", "reports/", "schema/", "searchops-team/",
             "seo_output/", "gsc_export_temp/", "gsc_valid_temp/", "digital/", "node_modules/", ".git/")
EXCL_FILES = {"news/_TEMPLATE.html"}
GENERIC = {"click here", "read more", "here", "this", "learn more", "more", "link", "this page", "this guide", "read", "details", "see more"}
STOP = set("a an the of to in for and or on with by at from is are be your you our how what why when which who do does can "
           "i my me it its as vs pakistan 2025 2026 2027 guide complete step fbr tax".split())


def rel_files():
    out = []
    for d, _, fs in os.walk(ROOT):
        r = os.path.relpath(d, ROOT)
        r = "" if r == "." else r + "/"
        if r.startswith(EXCL_DIRS):
            continue
        for f in fs:
            if f.endswith(".html") and (r + f) not in EXCL_FILES:
                out.append(r + f)
    return sorted(out)


def url_of(rel):
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")].rstrip("/")
    return "/" + rel[:-5]


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # zone markers
        self.links = []          # (href, anchor, zone, rel)
        self.cur = None
        self.text_body = []
        self.in_script = 0

    def zone(self):
        for z in reversed(self.stack):
            if z:
                return z
        return "body"

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        z = None
        if tag in ("header", "nav"):
            z = "nav"
        elif tag == "footer" or "ka-footer" in cls:
            z = "footer"
        elif "ka-related" in cls or "related-guide" in cls:
            z = "related"
        if tag in ("script", "style"):
            self.in_script += 1
        if tag not in ("br", "img", "meta", "link", "input", "hr", "source", "wbr"):
            self.stack.append((tag, z))
        if tag == "a" and a.get("href"):
            self.cur = [a["href"], [], self.zone_now(z), a.get("rel") or ""]

    def zone_now(self, z):
        if z:
            return z
        for _, zz in reversed(self.stack):
            if zz:
                return zz
        return "body"

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.in_script:
            self.in_script -= 1
        if tag == "a" and self.cur:
            self.cur[1] = " ".join("".join(self.cur[1]).split())
            self.links.append(tuple(self.cur))
            self.cur = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        if self.in_script:
            return
        if self.cur is not None:
            self.cur[1].append(d)
        if self.zone_now(None) == "body":
            self.text_body.append(d)


def norm_target(href, src_url):
    href = html.unescape(href).strip()
    if href.startswith(("mailto:", "tel:", "javascript:", "#", "data:", "whatsapp:")):
        return None
    if href.startswith("//"):
        return None
    if href.startswith("http://") or href.startswith("https://"):
        m = re.match(r"https?://(www\.)?kambohassociates\.com(/[^?#]*)?", href)
        if not m:
            return None
        path = m.group(2) or "/"
    elif href.startswith("/"):
        path = re.split(r"[?#]", href)[0]
    else:
        base = src_url.rsplit("/", 1)[0]
        path = base + "/" + re.split(r"[?#]", href)[0]
    if path.startswith(("/assets/", "/images/")) or re.search(r"\.(css|js|png|jpe?g|webp|svg|ico|pdf|txt|xml|json|woff2?)$", path):
        return None
    if len(path) > 1:
        path = path.rstrip("/")
    return path or "/"


def toks(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 1]


def main():
    files = rel_files()
    url2file = {url_of(f): f for f in files}
    vj = json.load(open(os.path.join(ROOT, "vercel.json")))
    redirects = {r["source"].rstrip("/") or "/": r["destination"] for r in vj.get("redirects", [])}
    findings = []

    def add(cid, page, detail):
        findings.append({"check": cid, "page": page, "detail": detail})

    pages = {}
    shadowed = []
    for f in files:
        u = url_of(f)
        if u in redirects:          # file exists but Vercel redirects the URL: never served, so not audited
            shadowed.append(u)
            continue
        t = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read()
        p = P()
        try:
            p.feed(t)
        except Exception as e:  # noqa
            add("X0-parse-error", u, str(e)[:120])
            continue
        robots = re.search(r'<meta\s+name=["\']robots["\']\s+content=["\']([^"\']*)', t, re.I)
        title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S | re.I)
        kw = re.search(r'<meta\s+name="keywords"\s+content="([^"]*)"', t, re.I)
        canon = re.search(r'<link\s+rel="canonical"\s+href="([^"]*)"', t, re.I)
        clean = lambda s: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split()) if s else ""
        links = list(p.links)
        if u == "/blogs":   # the listing is rendered by JS from a data array: count those links as hub links
            links += [(m, "", "js", "") for m in re.findall(r'link:\s*"(/[^"]+)"', t)]
        pages[u] = dict(file=f, links=links, noindex=bool(robots and "noindex" in robots.group(1).lower()),
                        title=clean(title.group(1)) if title else "", h1=clean(h1.group(1)) if h1 else "",
                        kw=[k.strip() for k in html.unescape(kw.group(1)).split(",") if k.strip()] if kw else [],
                        canon=canon.group(1) if canon else "", body=" ".join(" ".join(p.text_body).split()))

    def resolve(path):
        seen = set()
        while path in redirects and path not in seen:
            seen.add(path)
            d = redirects[path]
            d = re.sub(r"^https?://(www\.)?kambohassociates\.com", "", d).split("#")[0].split("?")[0]
            path = d.rstrip("/") or "/"
        return path

    indexable = {u for u, d in pages.items() if not d["noindex"]}
    inbound = defaultdict(lambda: defaultdict(set))   # target -> zone -> {sources}
    graph = defaultdict(set)
    graph_html = defaultdict(set)   # links present in the HTML itself (no JS rendering)
    anchor_targets = defaultdict(set)
    for u, d in pages.items():
        n_int = 0
        body_out = set()
        for href, anchor, zone, rel in d["links"]:
            tgt = norm_target(href, u)
            if tgt is None:
                continue
            n_int += 1
            if tgt.endswith(".html"):
                add("IL12-link-with-html-extension", u, f"href={href} anchor='{anchor[:60]}'")
                tgt = tgt[:-5] or "/"
                if tgt.endswith("/index"):
                    tgt = tgt[:-6] or "/"
            if tgt in redirects:
                final = resolve(tgt)
                add("IL2-link-through-redirect", u, f"href={href} -> {final} anchor='{anchor[:60]}' zone={zone}")
                tgt = final
            if tgt == "/digital" or tgt.startswith("/digital/"):
                continue   # separate section, checked by content/digital-guard/guard.py
            if tgt not in pages:
                add("IL1-broken-internal-link", u, f"href={href} anchor='{anchor[:60]}' zone={zone}")
                continue
            if "nofollow" in rel.lower():
                add("IL10-internal-nofollow", u, f"href={href}")
            if pages[tgt]["noindex"] and not d["noindex"] and zone == "body":
                add("IL3-body-link-to-noindex-page", u, f"href={href} anchor='{anchor[:60]}'")
            if tgt == u:
                continue
            z = "hub" if u == "/blogs" else zone
            inbound[tgt][z].add(u)
            graph[u].add(tgt)
            if zone != "js":
                graph_html[u].add(tgt)
            if zone == "body":
                body_out.add(tgt)
                a_ = anchor.lower().strip(" .:→>")
                if a_ in GENERIC:
                    add("IL8-generic-anchor-text", u, f"href={href} anchor='{anchor}'")
                elif len(a_) >= 12 and not d["noindex"]:
                    anchor_targets[a_].add(tgt)
        if n_int > 250:
            add("IL14-over-250-internal-links", u, f"{n_int} internal links")
        if u.startswith("/blogs/") and not d["noindex"] and not body_out:
            add("IL7-guide-no-contextual-outbound-link", u, "no internal link in the article body")

    # inbound checks for indexable guides
    for u in sorted(indexable):
        if u in ("/", "/blogs") or not u.startswith("/blogs/"):
            continue
        z = inbound.get(u, {})
        others = {s for zz in z.values() for s in zz}
        if not others:
            add("IL4-orphan-no-inbound-link", u, "no page links here")
        elif not (z.get("body") or z.get("related")):
            add("IL5-only-hub-or-nav-inbound", u, f"inbound only from {sorted(set(z) )}")
        elif not z.get("body"):
            add("IL5b-no-contextual-body-inbound", u, f"inbound zones {sorted(z)}; related-box from {len(z.get('related', ()))} page(s)")

    # click depth from homepage
    depth = {"/": 0}
    q = deque(["/"])
    while q:
        x = q.popleft()
        for y in graph.get(x, ()):
            if y not in depth:
                depth[y] = depth[x] + 1
                q.append(y)
    for u in sorted(indexable):
        if u not in depth:
            add("IL6-unreachable-from-homepage", u, "no link path from /")
        elif depth[u] > 3:
            add("IL6b-click-depth-over-3", u, f"depth {depth[u]}")

    # same walk without the JS-rendered /blogs list: what a crawler that does not run JavaScript can reach
    dh = {"/": 0}
    q = deque(["/"])
    while q:
        x = q.popleft()
        for y in graph_html.get(x, ()):
            if y not in dh:
                dh[y] = dh[x] + 1
                q.append(y)
    for u in sorted(indexable):
        if u in depth and u not in dh:
            add("IL6c-reachable-only-through-js-list", u, "no plain HTML link path from /")
        elif u in dh and dh[u] > 3 and depth.get(u, 0) <= 3:
            add("IL6d-html-click-depth-over-3", u, f"depth {dh[u]} without the JS list")

    for a_, ts in sorted(anchor_targets.items()):
        if len(ts) > 1:
            add("IL9-same-anchor-different-targets", "(site)", f"'{a_}' -> {sorted(ts)}")

    # keyword checks (indexable guides)
    primary = defaultdict(list)
    for u in sorted(indexable):
        if not u.startswith("/blogs/"):
            continue
        d = pages[u]
        if not d["kw"]:
            add("K7-info-meta-keywords-missing", u, "informational: Google ignores meta keywords")
            continue
        k = d["kw"][0].lower()
        primary[k].append(u)
        kt = toks(k)
        if not kt:
            continue
        def cover(s):
            st = set(toks(s))
            return sum(1 for w in kt if w in st) / len(kt)
        if cover(d["title"]) < 0.5:
            add("K1-primary-keyword-weak-in-title", u, f"kw='{k}' title='{d['title']}' coverage={cover(d['title']):.2f}")
        if cover(d["h1"]) < 0.5:
            add("K2-primary-keyword-weak-in-h1", u, f"kw='{k}' h1='{d['h1'][:90]}' coverage={cover(d['h1']):.2f}")
        first = " ".join(d["body"].split()[:150])
        if cover(first) < 0.5:
            add("K3-primary-keyword-weak-in-first-150-words", u, f"kw='{k}' coverage={cover(first):.2f}")
        if cover(u.replace("-", " ")) < 0.5:
            add("K4-primary-keyword-weak-in-url", u, f"kw='{k}' coverage={cover(u.replace('-', ' ')):.2f}")
    for k, us in sorted(primary.items()):
        if len(us) > 1:
            add("K5-same-primary-keyword-on-several-pages", "(site)", f"'{k}' -> {us}")
    # K6: titles whose word sets are identical once brand, years and filler words are removed
    # (city template titles that differ only by place name are NOT flagged: the place name stays in the set)
    BR = {"kamboh", "associates", "2024", "2025", "2026", "2027", "best", "guide", "complete", "pakistan", "fbr", "ka"}
    def ttoks(x):   # keep sector/block numbers: 'E-11' -> 'e11', 'Block 2' -> 'block','2'
        x = re.sub(r"\b([a-z])[- ]?(\d+)\b", r"\1\2", x.lower())
        return [w for w in re.findall(r"[a-z0-9]+", x) if w not in STOP or w.isdigit()]
    tl = [(u, frozenset(w for w in ttoks(pages[u]["title"]) if w not in BR)) for u in sorted(indexable) if pages[u]["title"]]
    by = defaultdict(list)
    for u, s_ in tl:
        if len(s_) >= 2:
            by[s_].append(u)
    for s_, us in sorted(by.items(), key=lambda x: x[1]):
        if len(us) > 1:
            add("K6-same-title-words", "(site)", f"{sorted(s_)} -> " + " | ".join(f"{x} '{pages[x]['title']}'" for x in us))

    out = os.path.join(ROOT, "content/audit-2026/links_seo_findings.json")
    json.dump({"pages_scanned": len(pages), "redirected_files_skipped": len(shadowed), "indexable": len(indexable),
               "guides_indexable": sum(1 for u in indexable if u.startswith("/blogs/")),
               "indexable_urls": sorted(indexable),
               "findings": findings}, open(out, "w"), indent=1, ensure_ascii=False)
    cnt = defaultdict(int)
    for f in findings:
        cnt[f["check"]] += 1
    print(f"pages {len(pages)}  indexable {len(indexable)}  guides {sum(1 for u in indexable if u.startswith('/blogs/'))}")
    for c in sorted(cnt):
        print(f"{cnt[c]:6d}  {c}")


if __name__ == "__main__":
    main()
