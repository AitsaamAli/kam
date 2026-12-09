"""E-E-A-T / GEO (9 Dec 2026): the main service pages had no link to the law they rely on. Each gets one dated
'Official sources' line naming the exact provisions, placed just before its FAQ section. Section numbers are from
the Income Tax Ordinance 2001 PDF amended to 30 June 2026 (FBR); Sales Tax Act 1990 s.14 (registration).
Uses links already used across the site. Idempotent (skips pages that already carry the line)."""
R = "/home/user/kam/"
ITO = '<a href="https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf" target="_blank" rel="noopener">Income Tax Ordinance 2001 (amended to 30 June 2026)</a>'
IRIS = '<a href="https://iris.fbr.gov.pk/" target="_blank" rel="noopener">FBR IRIS</a>'
FBR = '<a href="https://www.fbr.gov.pk/" target="_blank" rel="noopener">Federal Board of Revenue</a>'
PRA = '<a href="https://reg.pra.punjab.gov.pk/PTMS/SOP/Download/SalesTaxAct2012/Chapter%204-%20REGISTRATION.pdf" target="_blank" rel="noopener">Punjab Sales Tax on Services Act 2012, Chapter IV (PRA)</a>'
SEC = '<a href="https://www.secp.gov.pk/" target="_blank" rel="noopener">SECP</a>'
PAGES = {
 "income-tax-filing.html": f"{ITO}: section 114 (return of income), section 116 (wealth statement), section 182 (late-filing penalty); {IRIS}.",
 "ntn-registration.html": f"{ITO}: section 181 (taxpayer registration) and section 181A (Active Taxpayers List); {IRIS}.",
 "wealth-statement.html": f"{ITO}: section 116 (wealth statement) and section 111 (unexplained income or assets); {IRIS}.",
 "withholding-tax.html": f"{ITO}: sections 149 to 156 (deduction at source) and sections 231AB onwards (advance tax collection), First Schedule Part III and Part IV (rates), section 153(3) (minimum tax); {FBR}.",
 "corporate-tax-return.html": f"{ITO}: section 114 (return of income), First Schedule Part I Division II (company rates); {IRIS}; {SEC} for company records.",
 "aop-tax-return.html": f"{ITO}: section 92 (associations of persons), section 114 (return of income); {IRIS}.",
 "sales-tax-registration.html": f'<a href="https://www.fbr.gov.pk/" target="_blank" rel="noopener">FBR</a>: Sales Tax Act 1990, section 14 (registration); {PRA} for services in Punjab; {IRIS}.',
 "fbr-notice-defense.html": f"{ITO}: section 122 (amendment of assessments), section 176 (notice to obtain information), section 177 (audit), section 182 (penalties); {IRIS}.",
 "tax-exemption-certificate.html": f"{ITO}: section 159 (exemption or lower rate certificate); {IRIS}.",
 "import-export-registration.html": f"{ITO}: section 148 (tax on imports), section 154 (exports, 1.25% after the Finance Act 2026), section 154A (export of services); {FBR}.",
}
for f, line in PAGES.items():
    t = open(R + f, encoding="utf-8").read()
    if 'class="official-sources"' in t:
        print(f, "already has sources"); continue
    i = t.find('class="section-title">', t.find('<h2 id="') if False else 0)
    import re
    m = None
    for h in re.finditer(r'<h2 id="[^"]*" class="section-title">([^<]*)</h2>', t):
        if re.search(r"faq|question", h.group(1), re.I):
            m = h; break
    if not m:
        print(f, "no FAQ heading"); continue
    s = t.rfind("<section", 0, m.start())
    block = ('<section class="section">\n  <div class="container">\n    <p class="official-sources" style="max-width:760px;font-size:.92rem">'
             f'<strong>Official sources:</strong> {line} Checked 9 December 2026.</p>\n  </div>\n</section>\n\n')
    t = t[:s] + block + t[s:]
    open(R + f, "w", encoding="utf-8").write(t); print(f, "added")
