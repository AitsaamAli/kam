"""Audit fix L2 (8 Dec 2026): internal links that hit a 301/308 are pointed at the final URL (saves a hop, passes signals
cleanly). Links to /blogs/tax-consultant-nishtar-colony-lahore (merged into the generic Lahore filing guide) sit in
'Tax consultant in Nishtar Colony Block A/B' list items whose anchor no longer matches the target: those <li> are removed.
Redirect map read from vercel.json (chains followed). Idempotent."""
import glob, json, os, re

R = "/home/user/kam/"
SITE = "https://kambohassociates.com"
red = {r["source"]: r["destination"] for r in json.load(open(R + "vercel.json"))["redirects"] if ":" not in r["source"] and "*" not in r["source"]}
DROP = "/blogs/tax-consultant-nishtar-colony-lahore"


def final(u):
    seen = set()
    while u in red and u not in seen:
        seen.add(u); u = red[u]
    return u


def main():
    files = changed = links = 0
    for p in glob.glob(R + "**/*.html", recursive=True):
        rel = p[len(R):]
        if rel.startswith(("content/", "node_modules/")):
            continue
        t = open(p, encoding="utf-8").read(); o = t
        t = re.sub(r'<li><a href="' + re.escape(DROP) + r'"[^>]*>[^<]*</a>[^<]*</li>', "", t)

        def sub(m):
            nonlocal links
            pre, h, frag = m.group(1), m.group(2), m.group(3) or ""
            f = final(h)
            if f == h:
                return m.group(0)
            links += 1
            return f'{pre}{f}{frag}"'
        t = re.sub(r'(href=")(?:' + re.escape(SITE) + r')?(/[^"#?]*)(#[^"]*)?"', sub, t)
        if t != o:
            open(p, "w", encoding="utf-8").write(t); changed += 1
        files += 1
    print("files", files, "changed", changed, "links", links)


if __name__ == "__main__":
    main()
