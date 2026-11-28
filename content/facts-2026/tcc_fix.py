"""28 Nov 2026: pages that present a 'Section 8 tax clearance certificate (TCC)'. Section 8 ITO makes certain taxes final; the
Ordinance (to 30 June 2026) has no tax clearance certificate. Phrases become 'FBR tax status records' (return acknowledgement,
wealth statement, ATL status, s.164 certificates); invented process claims are replaced. --apply writes."""
import glob, json, re, sys
R = "/home/user/kam/"
APPLY = "--apply" in sys.argv
red = {r["source"] for r in json.load(open(R + "vercel.json"))["redirects"]}
EX = ("content", "outreach", "reports", "seo_output", "searchops-team", "project-history", "schema", "content-batches", "digital")
SKIP = {"blogs/section-8-tax-clearance-certificate-abroad-pakistan.html"}
SUBS = [
    (r"Income Tax Ordinance(?: 2001)? ka Section 8 require karta hai ke dep[^\"<]*", "Income Tax Ordinance mein koi tax clearance certificate nahi; Section 8 sirf final taxes ke baare mein hai. Jaane se pehle pending returns file karein, wealth statement update karein aur ATL status check karein."),
    (r"Income Tax Ordinance Section 8 require karta hai ke dep[^\"<]*", "Income Tax Ordinance mein koi tax clearance certificate nahi; Section 8 sirf final taxes ke baare mein hai. Jaane se pehle pending returns file karein, wealth statement update karein aur ATL status check karein."),
    (r"IRIS par Section 8 application\s*[—-]\s*7[–-]21 days", "IRIS se return acknowledgement aur FBR ki ATL par status"),
    (r"TCC, Section 8 ke tehat, specifically", "Section 8 koi certificate nahi deta;"),
    (r"Section 8 Tax Clearance Certificates?", "FBR tax status records"),
    (r"Section 8 tax clearance certificates?", "FBR tax status records"),
    (r"Section 8 [Tt]ax [Cc]learance", "FBR tax status records"),
    (r"Section 8 TCC", "FBR tax status records"),
    (r"Section 8 [Cc]learance(?: [Cc]ertificate)?", "FBR tax status records"),
    (r"Section 8 [Cc]ertificate", "FBR tax status records"),
    (r"FBR Section 8 TCC kya hai, kise chahiy", "FBR tax status records kya hain, kise chahiy"),
    (r"Section 8 — Qanoon Kya Kehta Hai", "Qanoon kya kehta hai: koi TCC section nahi"),
    (r"Pakistan Ka Qanoon — Section 8 Kya Kehta Hai", "Pakistan Ka Qanoon — Clearance Certificate Ka Koi Section Nahi"),
]
tot = 0
for f in sorted(glob.glob(R + "**/*.html", recursive=True)):
    rel = f[len(R):]
    if rel.startswith(EX) or rel in SKIP or "/" + rel[:-5] in red:
        continue
    t = open(f, encoding="utf-8").read()
    o = t
    for p, r in SUBS:
        t = re.sub(p, r, t)
    if t != o:
        tot += 1
        print("==", rel)
        if APPLY:
            open(f, "w", encoding="utf-8").write(t)
print("pages", tot)
