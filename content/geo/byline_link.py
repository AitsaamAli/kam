"""E-E-A-T (9 Dec 2026): guides whose header shows 'Aitsaam Ali' as plain text get it linked to the author page
(/authors/aitsaam-ali), as on the other guides. Role stays 'Author' only. Idempotent."""
import glob, re
R = "/home/user/kam/"
OLD = '<i class="fas fa-user"></i>Aitsaam Ali</span>'
NEW = '<i class="fas fa-user"></i><a href="/authors/aitsaam-ali" rel="author">Aitsaam Ali</a>, Author</span>'
n = 0
for p in glob.glob(R + "blogs/*.html") + glob.glob(R + "*.html"):
    t = open(p, encoding="utf-8").read()
    o = t
    t = t.replace(OLD, NEW)
    t = t.replace("This guide is written by Aitsaam Ali (Author)", 'This guide is written by <a href="/authors/aitsaam-ali" rel="author">Aitsaam Ali</a> (Author)')
    if t != o:
        open(p, "w", encoding="utf-8").write(t); n += 1
print("linked", n)
