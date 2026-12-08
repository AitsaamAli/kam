"""Cross-verify fix (8 Dec 2026): 9 freelancer pages cited 'SRO 1006(I)/2024' (and one 'SRO 1006(I)/2021') for the 0.25% IT
export rate. S.R.O. 1006(I)/2024 is a Customs Rules amendment (Gwadar PKR transactions, 28 Jun 2024), not an income tax rate.
The true source, read 8 Dec 2026 in the ITO amended to 30.06.2026:
- s.154A(1)(a): banks deduct tax on export proceeds of computer software, IT and IT-enabled services 'where the exporter is
  registered with and duly certified by the Pakistan Software Export Board (PSEB)'.
- First Schedule Part III Division IVA: 0.25% of proceeds for those exporters, tax years 2024 to 2029; any other case 1%.
- s.154A(2): final tax on that income once the conditions are met (return filed, etc.).
Idempotent."""
import glob

R = "/home/user/kam/"
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
SRC = f' (<a href="{ITO}" target="_blank" rel="noopener">ITO s.154A</a>, checked 8 December 2026)'
REPL = [
    ("<li>IT export income: 0.25% tax rate under SRO 1006(I)/2024</li>",
     "<li>IT export income of PSEB-registered exporters: 0.25% under section 154A (First Schedule, Part III, Division IVA, tax years 2024 to 2029)</li>"),
    ("you may qualify for the <strong>IT Export Exemption</strong> under SRO 1006(I)/2024. This reduces income tax rate to <strong>0.25%</strong> "
     "on foreign remittances received through banking channels — saving thousands of rupees annually.",
     "you may qualify for the <strong>reduced IT export rate</strong> under section 154A of the Income Tax Ordinance: if you are registered with "
     "and certified by the Pakistan Software Export Board (PSEB), the bank deducts <strong>0.25%</strong> of the export proceeds (tax years 2024 "
     "to 2029); other export of services is 1%. It is a final tax once your return is filed" + SRC + "."),
    ("Under SRO 1006(I)/2024, Pakistani freelancers providing IT and IT-enabled services can pay just <strong>0.25% tax</strong> on foreign "
     "remittances received through banking channels.",
     "Under section 154A of the Income Tax Ordinance (First Schedule, Part III, Division IVA), exporters of IT and IT-enabled services who are "
     "registered with PSEB pay <strong>0.25% tax</strong> on export proceeds received through banking channels, for tax years 2024 to 2029" + SRC + "."),
    ("FBR's SRO 1006(I)/2021 grants a <strong>1% minimum tax</strong> on foreign remittances received through banking channels by freelancers — "
     "instead of the normal 15–35% income tax slab rates.",
     "Section 154A of the Income Tax Ordinance sets the tax on export of services proceeds received through banks at <strong>1%</strong> "
     "(0.25% for IT and IT-enabled services exporters registered with PSEB), deducted by the bank and final once the return is filed" + SRC +
     " — instead of the normal slab rates."),
    ("apply for the 0.25% reduced WHT rate under Section 153.",
     "check that the bank applied section 154A: 0.25% only if you are registered with PSEB as an IT or IT-enabled services exporter, otherwise 1%."),
    ("are subject to 0.25% WHT under Section 153. This is the lowest income tax rate in Pakistan and is treated as a final tax — no additional income tax is due on AdSense income.",
     "are taxed under section 154A when the bank treats them as export of services proceeds: 1% of the proceeds, or 0.25% only for exporters registered with PSEB as IT or IT-enabled services providers (tax years 2024 to 2029). It is a final tax once the return is filed (s.154A(2))."),
    ("export proceeds (1%), IT export (0.25%)", "services export proceeds (1%, s.154A), PSEB-registered IT export (0.25%)"),
    ("jaise export proceeds (1%) aur IT/software export income (0.25%)", "jaise services export proceeds (1%, s.154A) aur PSEB-registered IT/software export income (0.25%)"),

    ("Freelancers receiving foreign remittances via banking channels pay 0.25% WHT under Section 153, which is a final tax. No additional income tax is due.",
     "Freelancers whose foreign payments are export of services proceeds pay tax under section 154A, deducted by the bank: 1%, or 0.25% if registered with PSEB as an IT or IT-enabled services exporter. It is a final tax once the return is filed."),
    ("Freelancers receiving foreign remittances via banking channels pay 0.25% WHT under Section 153, which is a final tax. No additional income tax is due on this income.",
     "Freelancers whose foreign payments are export of services proceeds pay tax under section 154A, deducted by the bank: 1%, or 0.25% if registered with PSEB as an IT or IT-enabled services exporter. It is a final tax once the return is filed."),
    ("to qualify for the 0.25% final tax rate", "to fall under section 154A"),
    ("the bank deducts 0.25% WHT under Section 153. This is a final tax — no additional income tax is due on this income.",
     "the bank deducts tax under section 154A: 1% of the proceeds, or 0.25% if you are registered with PSEB as an IT or IT-enabled services exporter. It is a final tax once your return is filed."),
    ("Income from Business (Section 153)", "Income from Business (export of services, Section 154A)"),
    ("Declare freelance income under Business Income &rarr; Section 153. Enter the gross remittance amount and the 0.25% WHT as tax deducted.",
     "Declare freelance income under Business Income &rarr; Section 154A. Enter the gross remittance amount and the tax the bank deducted (1%, or 0.25% if PSEB-registered)."),
    ("belongs under Section 153 final tax", "belongs under Section 154A (export of services)"),
    ("can access Section 65F's 100% income tax exemption on qualifying IT export income, or a 0.25% final tax rate under a related provision — both currently extended through June 2029 under recent Finance Bill changes",
     "fall under the 0.25% final tax under section 154A (tax years 2024 to 2029; the section 65F IT export credit was omitted by the Finance Act 2022)"),
    ("Both the Section 65F exemption and the 0.25% final tax rate require at least 80% of a developer's export remittances to flow through normal Pakistani banking channels",
     "The 0.25% rate under section 154A applies to export proceeds realised through a Pakistani bank (authorised dealer)"),
    ("IT export earnings may qualify for preferential tax treatment (Section 65F)", "IT export earnings of PSEB-registered exporters: 0.25% final tax (section 154A)"),
    ("can access a 100% exemption under Section 65F or a 0.25% final tax rate, both currently extended through June 2029", "pay the 0.25% final tax under section 154A (tax years 2024 to 2029; the section 65F IT export credit was omitted by the Finance Act 2022)"),
    ("the Section 65F exemption or 0.25% final tax rate (extended through June 2029)", "the 0.25% final tax under section 154A (tax years 2024 to 2029; the section 65F IT export credit was omitted by the Finance Act 2022)"),
    ("giving access to a 100% exemption under Section 65F or a 0.25% final tax rate, both extended through June 2029", "giving access to the 0.25% final tax under section 154A (tax years 2024 to 2029; the section 65F IT export credit was omitted by the Finance Act 2022)"),
    ("the associated Section 65F exemption or 0.25% final tax rate, both extended through June 2029", "the associated 0.25% final tax under section 154A (tax years 2024 to 2029)"),
    ("including a 100% exemption under Section 65F for qualifying IT export income, and a 0.25% final tax rate under a related provision, both currently extended through June 2029 under recent Finance Bill changes",
     "including the 0.25% final tax under section 154A (tax years 2024 to 2029; the section 65F IT export credit was omitted by the Finance Act 2022)"),
    ("and route at least 80% of their remittances through normal banking channels", "and receive export proceeds through a Pakistani bank"),
    ("and routing at least 80% of their remittances through normal banking channels", "and receiving export proceeds through a Pakistani bank"),
    ("2. IT Exports and Freelancer Income (Section 65F / Part I, Second Schedule)", "2. IT Exports and Freelancer Income (Section 154A)"),
    ("enjoy a <strong>zero-rated or reduced tax</strong> regime:", "pay a <strong>reduced final tax</strong> (ITO s.154A, First Schedule Part III Division IVA, checked 8 December 2026):"),
    ("<li>IT companies registered with PSEB: 0% income tax on IT export income (foreign exchange remitted through banking channels)</li>",
     "<li>Exporters of software, IT and IT-enabled services registered with PSEB: 0.25% of export proceeds, deducted by the bank, final once the return is filed (the old exemptions, clause 133 and s.65F(1)(c), were omitted in 2021 and 2022)</li>"),
    ("<li>Applicable until June 30, 2026 — extended in Finance Act 2026</li>", "<li>The 0.25% rate runs to tax year 2029 (Finance Act 2026 replaced 2026 with 2029); other export of services: 1%</li>"),
    ("Apply for 0.25% WHT rate (Section 153) on export remittances — this significantly reduces your tax burden vs standar",
     "Check that your bank applies section 154A to export remittances (0.25% if you are registered with PSEB as an IT or IT-enabled services exporter, otherwise 1%) — this significantly reduces your tax burden vs standar"),
    ("qualify for 0.25% WHT rate under Section 153 — dramatically lower than the standard rate",
     "fall under section 154A: 0.25% for PSEB-registered IT and IT-enabled services exporters, 1% for other services exports — far lower than the standard rate"),
    ("<li>Section 154 WHT on export proceeds: 1% (filer) deducted by banks at the time of realization of export proceeds. This is a final tax for exporters who opt for the simplified export return</li>",
     "<li>Section 154 WHT on export proceeds of goods: 1.25%, deducted by banks at the time of realisation (First Schedule Part III Division IV, as amended by the Finance Act 2026)</li>"),
    ("<li>IT services exporters (Section 153): 0.25% WHT on export remittances received through banking channels</li>",
     "<li>IT and IT-enabled services exporters registered with PSEB (Section 154A): 0.25% of export proceeds received through banking channels; other services exports 1%</li>"),
    ("Foreign remittance via bank — Section 153</td><td>0.25% (final tax option)", "Foreign remittance via bank — Section 154A</td><td>1%, or 0.25% if PSEB-registered (final)"),
    ("Foreign remittance via bank</td><td>0.25% (final tax option)", "Foreign remittance via bank — Section 154A</td><td>1%, or 0.25% if PSEB-registered (final)"),
    ("Apply for the 0.25% reduced WHT rate on export remittances under Section 153 by selecting the correct income head and export certification.",
     "Export remittances fall under section 154A (0.25% if you are registered with PSEB as an IT or IT-enabled services exporter, otherwise 1%): select the correct income head and keep the PSEB certificate."),
    ("Normal income tax slab or 0.25% if remittance via banking", "Normal income tax slab (section 154A rates apply only to genuine export of services proceeds: 1%, or 0.25% if PSEB-registered)"),
    ("check if 0.25% remittance rate applies (if via banking)", "check whether section 154A applies (export of services proceeds via a bank: 1%, or 0.25% if PSEB-registered)"),
]


def main():
    n = 0
    for p in glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html"):
        t = open(p, encoding="utf-8").read(); o = t
        for a, b in REPL:
            t = t.replace(a, b)
        if t != o:
            open(p, "w", encoding="utf-8").write(t); n += 1
    left = [p for p in glob.glob(R + "**/*.html", recursive=True) if "/content/" not in p and "SRO 1006" in open(p, encoding="utf-8").read()]
    print("changed", n, "still citing SRO 1006:", left)


if __name__ == "__main__":
    main()
