"""Audit fixes (8 Dec 2026), content rules. Idempotent.
F3: star glyphs removed (owner rule: no star glyphs or ratings anywhere): /pricing 'Most Popular' badge, a related-post icon.
F5: /blogs/income-tax-return-2026-iris-live-pakistan still called 30 September 2026 the open deadline. FBR extended the TY2026
    date to 31 October 2026, which has passed (CLAUDE.md, owner-confirmed). Present-tense lines are corrected and the page gets
    the same dated update note as the 27 Nov fix. /blogs/income-tax-filing-islamabad described s.7E in the present tense
    without the 'omitted by Finance Act 2026' note: note added (ITO amended to 30.06.2026)."""
import re, sys
sys.path.insert(0, "/home/user/kam/content/facts-2026")
import deadline_7e_fix as D

R = "/home/user/kam/"
UPD = D.BOX.replace("Update, 27 November 2026", "Update, 8 December 2026")
REPL = {
    "pricing.html": [('<div class="popular-tag">⭐ Most Popular</div>', '<div class="popular-tag">Most Popular</div>')],
    "creator-economy-tax-pakistan.html": [('<div class="related-post-icon">⭐</div>', '<div class="related-post-icon">&#9656;</div>')],
    "blogs/income-tax-return-2026-iris-live-pakistan.html": [
        ("ka income tax return file karne ki last date 30 September 2026 hai",
         "ka income tax return file karne ki statutory last date 30 September 2026 thi; FBR ne isay 31 October 2026 tak barhaya, jo guzar chuki hai. Ab late filing section 182 penalty ke saath hoti hai"),
        ("<strong>Deadline Alert:</strong> 30 September 2026 sirf 2 mahine door hai.",
         "<strong>Deadline Update:</strong> FBR ne Tax Year 2026 ki last date 30 September se 31 October 2026 tak barhai thi, jo guzar chuki hai."),
    ],
}


def note(path, msg):
    t = open(R + path, encoding="utf-8").read()
    if msg[:60] in t:
        return False
    art = t.find("<article")
    k = t.find("</p>", art if art > 0 else t.find("<h1")) + 4
    t = t[:k] + "\n" + UPD.format(msg) + t[k:]
    open(R + path, "w", encoding="utf-8").write(t)
    return True


def main():
    for p, reps in REPL.items():
        t = open(R + p, encoding="utf-8").read(); o = t
        for a, b in reps:
            t = t.replace(a, b)
        if t != o:
            open(R + p, "w", encoding="utf-8").write(t)
        print(p, "changed" if t != o else "unchanged")
    print("iris note", note("blogs/income-tax-return-2026-iris-live-pakistan.html", D.D_MSG))
    print("islamabad 7E note", note("blogs/income-tax-filing-islamabad.html", D.E_MSG))


if __name__ == "__main__":
    main()
