"""Live check (8 Dec 2026): every sitemap URL must answer 200 with no X-Robots-Tag noindex; every redirect source must answer
301/308 to its vercel.json destination. Usage: python3 content/audit-2026/live.py -> content/audit-2026/live.json"""
import json, re, ssl, urllib.request
from concurrent.futures import ThreadPoolExecutor
R = "/home/user/kam/"
SITE = "https://kambohassociates.com"
ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt") if __import__("os").path.exists("/root/.ccr/ca-bundle.crt") else None


class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


op = urllib.request.build_opener(NoRedir, urllib.request.HTTPSHandler(context=ctx))


def head(u):
    req = urllib.request.Request(SITE + u, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (compatible; site-audit)"})
    for _ in range(3):
        try:
            r = op.open(req, timeout=30)
            return u, r.status, r.headers.get("X-Robots-Tag", ""), ""
        except urllib.error.HTTPError as e:
            return u, e.code, e.headers.get("X-Robots-Tag", ""), e.headers.get("Location", "")
        except Exception as e:
            err = str(e)
    return u, 0, "", err


def main():
    sm = [re.sub(r"^https://kambohassociates\.com", "", x) or "/" for x in re.findall(r"<loc>([^<]+)</loc>", (open(R + "sitemap.xml").read() + open(R + "digital/sitemap.xml").read()))]
    reds = [(r["source"], r["destination"]) for r in json.load(open(R + "vercel.json"))["redirects"] if ":" not in r["source"] and "*" not in r["source"]]
    out = {"sitemap_bad": [], "redirect_bad": []}
    with ThreadPoolExecutor(16) as ex:
        for u, s, x, loc in ex.map(head, sm):
            if s != 200 or "noindex" in x.lower():
                out["sitemap_bad"].append([u, s, x, loc])
        dest = dict(reds)
        for u, s, x, loc in ex.map(head, [a for a, _ in reds]):
            loc2 = re.sub(r"^https://kambohassociates\.com", "", loc)
            if s not in (301, 308) or loc2 != dest[u]:
                out["redirect_bad"].append([u, s, loc2, dest[u]])
    out["checked"] = {"sitemap": len(sm), "redirects": len(reds)}
    json.dump(out, open(R + "content/audit-2026/live.json", "w"), indent=1)
    print(out["checked"], "sitemap_bad", len(out["sitemap_bad"]), "redirect_bad", len(out["redirect_bad"]))
    for b in (out["sitemap_bad"] + out["redirect_bad"])[:15]:
        print(b)


if __name__ == "__main__":
    main()
