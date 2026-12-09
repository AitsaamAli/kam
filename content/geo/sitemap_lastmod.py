"""Sitemap <lastmod> = the later of the current value and the page's own JSON-LD dateModified (9 Dec 2026).
Google uses lastmod only when it is consistently accurate and reflects significant content changes; dateModified is
bumped by our fix scripts only on content edits, while site-wide chrome/schema commits do not move it. Never moves
a date backwards or past today. Idempotent."""
import datetime, json, os, re
R = "/home/user/kam/"
TODAY = datetime.date.today().isoformat()
sm = open(R + "sitemap.xml", encoding="utf-8").read()
n = 0
def fix(m):
    global n
    loc, lm = m.group(1), m.group(2)
    path = re.sub(r"^https://kambohassociates\.com/?", "", loc) or "index"
    f = R + path + ".html"
    if not os.path.exists(f):
        f = R + path + "/index.html"
    if not os.path.exists(f):
        return m.group(0)
    t = open(f, encoding="utf-8").read()
    dm = [d[:10] for d in re.findall(r'"dateModified":\s*"([^"]+)"', t)]
    best = max([lm[:10]] + [d for d in dm if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and d <= TODAY])
    if best != lm[:10]:
        n += 1
        return m.group(0).replace("<lastmod>" + lm + "</lastmod>", "<lastmod>" + best + "</lastmod>")
    return m.group(0)
sm2 = re.sub(r"<url>\s*<loc>([^<]+)</loc>.*?<lastmod>([^<]+)</lastmod>.*?</url>", fix, sm, flags=re.S)
open(R + "sitemap.xml", "w", encoding="utf-8").write(sm2)
print("lastmod moved forward:", n)
