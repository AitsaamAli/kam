"""Audit fix F3b (8 Dec 2026): a star icon (fa-star) sat next to every link to the Google Business Profile and 'Reviews on
Google' badges. Owner rule: no star glyphs near reviews. Those icons become the Google icon (fab fa-google). Decorative stars
on topic badges ('Tax Guide 2026') are not about reviews and stay. Source of the footer (content/ui-2026/apply.py) changed too.
Idempotent."""
import glob, re
R = "/home/user/kam/"
PATS = [(re.compile(r'<i class="fas fa-star"( aria-hidden="true")?></i>(\s*<a href="https://g\.page/)'), r'<i class="fab fa-google"\1></i>\2'),
        (re.compile(r'<i class="fas fa-star"([^>]*)></i>(\s*(?:Reviews on Google|Tamam Reviews Dekhein))'), r'<i class="fab fa-google"\1></i>\2')]
n = 0
for p in glob.glob(R + "**/*.html", recursive=True) + [R + "content/ui-2026/apply.py"]:
    if "/content/" in p and not p.endswith("apply.py"):
        continue
    t = open(p, encoding="utf-8").read(); o = t
    for a, b in PATS:
        t = a.sub(b, t)
    if t != o:
        open(p, "w", encoding="utf-8").write(t); n += 1
print("files changed", n)
