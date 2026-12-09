"""9 Dec 2026, P0-2 near-duplicates: 16 pages carried an appended, templated 'Complete Guide' block
(<section ... border-left:4px solid #1a73e8>) whose text was shared word-for-word between 2-3 pages (pair overlap 26-38%)
and repeated outdated or unverifiable claims (s.153 7-10% 'adjustable', refunds, provincial thresholds, 'ACCA-certified').
The blocks are removed; the doctors and lawyers pages get a short profession-specific section built from the ITO
(amended to 30.06.2026): s.153(1)(b) + First Schedule Part III Division III para (2)(ii): 15% on independent professional
services such as doctors and lawyers; s.153(3): minimum tax; off-ATL higher (Tenth Schedule); salary s.149.
Run fix_faq.py afterwards (FAQ schema questions must stay visible). Idempotent."""
import glob, re
R = "/home/user/kam/"
OPEN = '<section style="margin:2rem 0;padding:1.5rem;background:#f8f9fa;border-radius:8px;border-left:4px solid #1a73e8">'
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
SRC = f'<a href="{ITO}" target="_blank" rel="noopener">Income Tax Ordinance 2001 (amended to 30 June 2026)</a>, checked 9 December 2026'
DOC = f'''<section class="ka-prof-wht">
<h2>Withholding on Doctors' Fees After the Finance Act 2026</h2>
<p>Hospitals, clinics run as companies and other withholding agents deduct tax from the fee they pay a visiting, panel or consultant doctor under section 153(1)(b). Division III, paragraph (2)(ii) of Part III of the First Schedule now sets <strong>15%</strong> for "independent professional services such as doctors", working independently. A doctor who is not on the Active Taxpayers List suffers a higher rate under the Tenth Schedule.</p>
<p>Two points change how you file. First, section 153(3) makes this deduction a <strong>minimum tax</strong>: if tax on your actual practice profit is lower, the deduction is not refunded; if it is higher, you pay the difference with the return. Second, a doctor who is an employee of the hospital is paid a salary, taxed under section 149 at the salary rates, not under section 153. Many doctors have both: a salary from a teaching hospital and consultation fees elsewhere, and each is declared under its own head.</p>
<p><strong>What to keep:</strong> the deduction certificate from every hospital, a month-wise list of fees received, and clinic expense records for the business income you declare yourself. Source: {SRC}.</p>
</section>'''
LAW = f'''<section class="ka-prof-wht">
<h2>Withholding on Legal Fees After the Finance Act 2026</h2>
<p>When a company, bank or other withholding agent pays an advocate, it must deduct tax under section 153(1)(b). Division III, paragraph (2)(ii) of Part III of the First Schedule names lawyers among "independent professional services" and sets <strong>15%</strong> of the gross fee. Advocates not on the Active Taxpayers List suffer a higher rate under the Tenth Schedule, so keeping your ATL status protects your cash flow on every corporate brief.</p>
<p>Section 153(3) makes the deduction a <strong>minimum tax</strong>. For a practice with high chamber costs this matters: the 15% taken on gross fees is not refunded even if tax on your net professional income would be lower. Fees from private individuals, who are not withholding agents, carry no deduction and are taxed through your return at the normal rates. A law firm run as a partnership files as an association of persons, and each partner declares the share separately.</p>
<p><strong>What to keep:</strong> deduction certificates from each corporate client, your fee register by client and date, and bank credits that match it. Source: {SRC}.</p>
</section>'''
INSERT = {"tax-filing-doctors-pakistan.html": DOC, "tax-filing-lawyers-pakistan.html": LAW}
SENT = {
 "tax-filing-doctors-pakistan.html": [
  ("Pakistani hospitals deduct 7.5% withholding tax on specialist fees before payment. This is NOT a final tax &mdash; it is fully adjustable against your total annual tax liability when you file your return. Many doctors overpay by not claiming this credit properly.",
   "Hospitals and other withholding agents deduct 15% under section 153(1)(b) on fees paid to doctors working independently (Finance Act 2026). Under section 153(3) this is a minimum tax: declare it with the fee income and keep every certificate."),
  ("Hospitals deduct 7.5% WHT on fees.", "Hospitals deduct 15% WHT on fees of independent doctors (minimum tax)."),
  ("Hospitals deduct 7.5% withholding tax on specialist fees, which is adjustable against total annual tax liability when you file your return.",
   "Hospitals deduct 15% under section 153(1)(b) on fees of doctors working independently; it is a minimum tax (section 153(3))."),
  ("Enter 7.5% hospital withholding as adjustable tax credit", "Enter the 15% hospital deduction (section 153, minimum tax)"),
  ("Private practice income is taxed under normal slab rates (0%&ndash;35%).", "Private practice income is taxed at the non-salaried individual rates."),
  ("Private practice income is taxed under normal slab rates (0%–35%).", "Private practice income is taxed at the non-salaried individual rates."),
  ("<td>7.5%</td>", "<td>15%</td>")],
 "tax-filing-lawyers-pakistan.html": [
  ("Clients deduct 7.5% WHT on legal fees.", "Corporate clients deduct 15% WHT on legal fees (section 153(1)(b), minimum tax)."),
  ("This withholding is NOT a final tax &mdash; it is adjustable against your annual income tax return, often resulting in a refund.",
   "Under section 153(3) this deduction is a minimum tax: it is not refunded if tax on your net income is lower."),
  ("This withholding tax is adjustable against the lawyer's total annual tax liability &mdash; not a final tax. Claim it as a credit in your return.",
   "The rate is 15% (section 153(1)(b), Finance Act 2026) and it is a minimum tax under section 153(3). Declare it in your return with the fee income."),
  ("This withholding tax is adjustable against the lawyer's total annual tax liability — not a final tax. Claim it as a credit in your return.",
   "The rate is 15% (section 153(1)(b), Finance Act 2026) and it is a minimum tax under section 153(3). Declare it in your return with the fee income."),
  ("7.5% deducted by corporate clients", "15% deducted by corporate clients"),
  ("Enter adjustable withholding tax credits", "Enter section 153 deductions (minimum tax)"),
  ("Non-filers pay double withholding tax on all transactions.", "Persons not on the Active Taxpayers List pay higher withholding rates under the Tenth Schedule.")],
}
n = 0
for p in sorted(glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html")):
    t = open(p, encoding="utf-8").read(); o = t
    rel = p[len(R):]
    a = t.find(OPEN)
    if a >= 0:
        b = t.find("</section>", a) + len("</section>")
        t = t[:a] + (INSERT.get(rel, "") if "ka-prof-wht" not in t else "") + t[b:]
    for x, y in SENT.get(rel, []):
        t = t.replace(x, y)
    if t != o:
        t = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-09"', t)
        open(p, "w", encoding="utf-8").write(t); n += 1; print(rel)
print("changed", n)

# The removed blocks' Q&A were also in each page's FAQPage schema; drop schema questions no longer visible.
import html as _h, json as _j
def _vis(t):
    b = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", b))).lower()
def _norm(s): return re.sub(r"\s+", " ", _h.unescape(s)).strip().lower()
for p in sorted(glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html")):
    t = open(p, encoding="utf-8").read()
    if "2026-12-09" not in t or '"FAQPage"' not in t:
        continue
    v = _vis(t); ch = False
    def fx(m):
        global ch
        d = _j.loads(m.group(1)); q = d.get("mainEntity", [])
        keep = [x for x in q if _norm(x["name"]) in v]
        if len(keep) == len(q): return m.group(0)
        ch = True; d["mainEntity"] = keep
        return '<script type="application/ld+json">' + _j.dumps(d, ensure_ascii=False) + "</script>"
    t2 = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', fx, t, flags=re.S)
    if t2 != t:
        open(p, "w", encoding="utf-8").write(t2); print("faq schema trimmed", p[len(R):])
# A FAQPage left with no questions is invalid structured data: remove the script.
for p in sorted(glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html")):
    t = open(p, encoding="utf-8").read()
    t2 = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": \[\]\}</script>\s*', "", t)
    if t2 != t:
        open(p, "w", encoding="utf-8").write(t2); print("empty FAQPage removed", p[len(R):])
# Same pattern, second template (#e8f4f8 'About Kamboh Associates' box) shared by payoneer-tax-pakistan and
# tax-filing-consultants-pakistan: removed from the Payoneer guide (off-topic there); on the consultants page only the
# unverifiable team-credential paragraph is dropped (CLAUDE.md: facts about the firm only from /about).
ABOUT = '<section style="margin:2rem 0;padding:1.5rem;background:#e8f4f8;border-radius:8px;border:1px solid #b8d4f0">\n<h2>About Kamboh Associates'
p = R + "payoneer-tax-pakistan.html"; t = open(p, encoding="utf-8").read()
a = t.find(ABOUT)
if a >= 0:
    b = t.find("</section>", a) + len("</section>"); t = t[:a] + t[b:]; open(p, "w", encoding="utf-8").write(t); print("about box removed", p[len(R):])
for p in sorted(glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html")):
    t = open(p, encoding="utf-8").read(); o = t
    t = re.sub(r"<h3>Our Team</h3>\s*<p>Our team includes ACCA-qualified accountants[^<]*</p>\s*", "", t)
    t = t.replace("With 18 years of experience and a team of ACCA-certified professionals, Kamboh Associates delivers",
                  "With 18 years of practice in Lahore since 2008, Kamboh Associates delivers")
    if t != o:
        open(p, "w", encoding="utf-8").write(t); print("credential claim removed", p[len(R):])
# Doctors page repeated the full salaried slab table (shared 229 words with the calculator and slab guide): replaced
# by a short explanation that links to /blogs/income-tax-slab-pakistan-2026 (applied 9 Dec 2026 by hand, see git history).
