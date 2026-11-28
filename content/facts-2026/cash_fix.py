"""28 Nov 2026: cash withdrawal tax. Sections 231A and 231AA were omitted by the Finance Act 2021; section 231AB charges advance
tax only on persons not on the ATL, at 0.8% (Finance Act 2025; previously 0.6%) of cash withdrawals above Rs 50,000 a day.
Filers pay 0%. There is no banking-transaction tax now. Literal and context rules; --apply writes."""
import glob, json, re, sys
R = "/home/user/kam/"
APPLY = "--apply" in sys.argv
red = {r["source"] for r in json.load(open(R + "vercel.json"))["redirects"]}
EX = ("content", "outreach", "reports", "seo_output", "searchops-team", "project-history", "schema", "content-batches", "digital")
RULES = [
    (r'(Cash withdrawal[^<]{0,40}</td>\s*<td[^>]*>)0\.6%(</td>\s*<td[^>]*>)1\.2%', r'\g<1>0%\g<2>0.8%'),
    (r'(Banking transaction[^<]{0,40}</td>\s*<td[^>]*>)0\.3%(</td>\s*<td[^>]*>)0\.6%', r'\g<1>None\g<2>None (231AA omitted 2021)'),
    (r'0\.6% \(filer\) vs 1\.2% \(non-filer\) on cash with', '0% (filer) vs 0.8% (non-filer) on cash with'),
    (r'Reduce WHT on banking from 0\.6% to 0\.3%', 'Avoid the 0.8% advance tax on cash withdrawals above Rs 50,000 a day'),
    (r'banking transactions \(0\.6% vs 0\.9%\)', 'cash withdrawals (0% vs 0.8%)'),
    (r'Rs\.600 per Rs\.100,000', 'Rs.800 per Rs.100,000'),
    (r'(Section 231AB</td><td>)0\.6%', r'\g<1>0.8%'),
    (r'\b231A\b(?!B|A)', '231AB'),
]
CTX = re.compile(r"withdraw|nikal", re.I)
tot = 0
for f in sorted(glob.glob(R + "**/*.html", recursive=True)):
    rel = f[len(R):]
    if rel.startswith(EX) or "/" + rel[:-5] in red or rel == "blogs/cash-withdrawal-tax-non-filer-pakistan-2026.html":
        continue
    t = open(f, encoding="utf-8").read()
    o = t
    for pat, rep in RULES[:-1]:
        t = re.sub(pat, rep, t)
    # 231A -> 231AB only next to cash withdrawal wording
    t = re.sub(r"\b231A\b(?![AB])", lambda m: "231AB" if CTX.search(t[max(0, m.start() - 120):m.end() + 120]) and not re.search(r"[Oo]mit", t[max(0, m.start() - 60):m.end() + 160]) else m.group(0), t)
    # 0.6% -> 0.8% for non-filer cash withdrawal prose (not 'previously 0.6%')
    def six(m):
        w = t[max(0, m.start() - 140):m.end() + 100]
        if CTX.search(w) and not re.search(r"previously|Finance Act 2025|was 0\.6", w):
            return "0.8%"
        return m.group(0)
    t = re.sub(r"(?<![\d.])0\.6%", six, t)
    if t != o:
        n = sum(1 for a, b in zip(o.split(), t.split()) if a != b)
        tot += 1
        print("==", rel)
        if APPLY:
            open(f, "w", encoding="utf-8").write(t)
print("pages", tot)
