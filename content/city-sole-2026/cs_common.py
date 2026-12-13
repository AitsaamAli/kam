"""City sole proprietorship guides, December 2026 (owner asked, 13 Dec 2026: city-wise, area-targeted, unique, no thin or
duplicate content). One page per city that has genuinely local official facts; Lahore already has its page.
Facts read on 13 December 2026:
- Income Tax Ordinance 2001, FBR PDF amended up to 30 June 2026: ss.68(4)-(6), 114(1)(b)(vii), 153(7)(i)(i), 154(1), 155(1),(3),
  174(1),(3), 181(1),(1A),(2),(4).
- FBR s.68 valuation notifications (columns read from the PDF page images where the text layer was unclear):
  Karachi S.R.O. 1724(I)/2024 (+ notes S.R.O. 144(I)/2025); Hyderabad S.R.O. 1717(I)/2024; Islamabad S.R.O. 644(I)/2026
  (amended by S.R.O. 1335(I)/2026 and 2061(I)/2026); Rawalpindi S.R.O. 1728(I)/2024; Peshawar S.R.O. 1710(I)/2024;
  Faisalabad S.R.O. 1688(I)/2024 (S.R.O. 651(I)/2026 amends other serial numbers, not the rows used); Sialkot
  S.R.O. 1712(I)/2024 (S.R.O. 256(I)/2026 and 662(I)/2026 amend other rows, not the rows used).
- Islamabad Capital Territory (Tax on Services) Ordinance 2001, FBR PDF amended up to 30 June 2025: ss.1(2), 3(1), 3(1A), 3(3).
- Khyber Pakhtunkhwa Sales Tax on Services Act 2022 (KP Code PDF): ss.29(1),(6),(7), 30, 31.
- PRA: Punjab Sales Tax on Services (Registration) Rules 2012, rules 2(2),(3),(5), 3(1), 14, 15 (as used on existing pages).
- FBR field offices page (addresses), S.R.O. 1497(I)/2026 (DNFBP directorates), PBS Census 2023 district tables.
Multan, Gujranwala and Quetta were left out: their 2026 amendments (S.R.O. 650, 653) or table (S.R.O. 1444) could not be read
reliably, so no area value could be stated with confidence. SRB's site (Sindh) blocks non-Pakistan IPs: no Sindh Act section is quoted.
Fees only from /pricing. Nothing here is shared boilerplate between posts."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-12-13"
DLONG = "13 December 2026"

S_ITO = ("FBR: Income Tax Ordinance 2001, amended up to 30 June 2026 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
S_IRIS = ("FBR: IRIS portal (registration under section 181)", "https://iris.fbr.gov.pk/")
S_RTO = ("FBR: Regional and field tax offices (addresses)", "https://fbr.gov.pk/regional-tax-offices/524")
S_1497 = ("FBR: S.R.O. 1497(I)/2026, jurisdiction of DNFBP authorities (PDF)",
          "https://download1.fbr.gov.pk/Docs/2026916149312406SRO1497-2026JurisdictionofDNFBPAuthorities.pdf")
S_VALIDX = ("FBR: Valuation of immovable properties, city list", "https://www.fbr.gov.pk/valuation-immovable-properties/51147/131220")
S_PBS_S = ("PBS: Census 2023, Table 1, Sindh districts (PDF)", "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_sindh_districts.pdf")
S_PBS_P = ("PBS: Census 2023, Table 1, Punjab districts (PDF)", "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_punjab_districts.pdf")
S_PBS_K = ("PBS: Census 2023, Table 1, Khyber Pakhtunkhwa districts (PDF)", "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_kp_districts.pdf")
S_PRA_R = ("PRA: Punjab Sales Tax on Services (Registration) Rules 2012 (PDF)",
           "https://reg.pra.punjab.gov.pk/ptms/SOP/Download/Rules/2-Registration%20&%20De-reg.pdf")
S_PRA_A = ("PRA: Punjab Sales Tax on Services Act 2012, Chapter IV, Registration (PDF)",
           "https://reg.pra.punjab.gov.pk/PTMS/SOP/Download/SalesTaxAct2012/Chapter%204-%20REGISTRATION.pdf")
S_SRB = ("Sindh Revenue Board (official site)", "https://www.srb.gos.pk/")
S_KP = ("KP Code: Khyber Pakhtunkhwa Sales Tax on Services Act 2022 (PDF)",
        "https://kpcode.kp.gov.pk/uploads/The_KP_Sales_Tax_on_Services_Act_2022.pdf")
S_ICT = ("FBR: Islamabad Capital Territory (Tax on Services) Ordinance 2001, amended up to 30 June 2025 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2025711172945966ICTOUpdatedupto30.06.2025.pdf")
S_KHI = ("FBR: S.R.O. 1724(I)/2024, valuation of immovable property, Karachi", "https://download1.fbr.gov.pk/SROs/20241031Karachi1724.pdf")
S_144 = ("FBR: S.R.O. 144(I)/2025, notes to the Karachi table", "https://download1.fbr.gov.pk/SROs/20252111624752700SRO144.pdf")
S_HYD = ("FBR: S.R.O. 1717(I)/2024, valuation of immovable property, Hyderabad", "https://download1.fbr.gov.pk/SROs/20241029Hyderabad1717.pdf")
S_644 = ("FBR: S.R.O. 644(I)/2026, valuation of immovable property, Islamabad", "https://download1.fbr.gov.pk/SROs/2026416174174449SRO644.pdf")
S_1335 = ("FBR: S.R.O. 1335(I)/2026, Islamabad table amended (E-8 shops)", "https://download1.fbr.gov.pk/SROs/2026872085319528SRO1335.pdf")
S_2061 = ("FBR: S.R.O. 2061(I)/2026, Islamabad rural areas", "https://download1.fbr.gov.pk/SROs/202611513113944293SRO2061of2026.pdf")
S_RWP = ("FBR: S.R.O. 1728(I)/2024, valuation of immovable property, Rawalpindi", "https://download1.fbr.gov.pk/SROs/20241101Rawalpindi1728.pdf")
S_877 = ("FBR: S.R.O. 877(I)/2026, Rawalpindi DHA rows substituted", "https://download1.fbr.gov.pk/SROs/20265191955328909SRO877Rawalpindi.pdf")
S_PSH = ("FBR: S.R.O. 1710(I)/2024, valuation of immovable property, Peshawar", "https://download1.fbr.gov.pk/SROs/20241029Peshawar1710.pdf")
S_FSD = ("FBR: S.R.O. 1688(I)/2024, valuation of immovable property, Faisalabad", "https://download1.fbr.gov.pk/SROs/20241029Faisalabad1688.pdf")
S_651 = ("FBR: S.R.O. 651(I)/2026, Faisalabad table amended", "https://download1.fbr.gov.pk/SROs/20264221544525348SRO651(I)2026.pdf")
S_SKT = ("FBR: S.R.O. 1712(I)/2024, valuation of immovable property, Sialkot", "https://download1.fbr.gov.pk/SROs/20241029Sialkot1712.pdf")
S_256 = ("FBR: S.R.O. 256(I)/2026, Sialkot table amended", "https://download1.fbr.gov.pk/SROs/20262121521135922SRO256(I)2026dated11.02.2026.pdf")
S_662 = ("FBR: S.R.O. 662(I)/2026, Sialkot table amended", "https://download1.fbr.gov.pk/SROs/2026422164404248SRO662(I)2026.pdf")
S_SECP = ("SECP: Securities and Exchange Commission of Pakistan", "https://www.secp.gov.pk/")

# site links
X = {"pricing": "/pricing", "ntn": "/ntn-registration", "soleh": "/blogs/sole-proprietorship-registration-pakistan",
     "lhr": "/blogs/sole-proprietorship-registration-lahore", "guide": "/blogs/sole-proprietor-complete-guide-pakistan",
     "addbiz": "/blogs/add-business-to-ntn-iris-sole-proprietor", "ret": "/blogs/sole-proprietor-tax-return-pakistan-2026",
     "rec": "/blogs/sole-proprietor-records-books-fbr-pakistan", "wht": "/blogs/sole-proprietor-withholding-tax-duties-pakistan",
     "cash": "/blogs/sole-proprietor-cash-payment-rules-section-21-pakistan", "ws": "/blogs/sole-proprietor-wealth-statement-pakistan",
     "adv": "/blogs/sole-proprietor-advance-tax-pakistan", "dnfbpsp": "/blogs/dnfbp-registration-sole-proprietor-pakistan",
     "close": "/blogs/close-sole-proprietorship-remove-business-ntn-pakistan", "conv": "/blogs/convert-sole-proprietorship-to-private-limited-company-pakistan",
     "vs": "/blogs/sole-proprietorship-vs-partnership-vs-pvt-ltd-lahore", "secpvs": "/secp-vs-sole-proprietorship-pakistan",
     "val": "/blogs/fbr-property-valuation-table-2026-pakistan", "pra": "/pra-registration", "prasp": "/blogs/pra-registration-sole-proprietor-punjab",
     "srb": "/srb-registration-guide-pakistan", "kpra": "/kpra-registration-guide-pakistan", "strn": "/sales-tax-registration",
     "dnfbp": "/dnfbp-compliance-services", "exp": "/tax-filing-exporters-pakistan", "ie": "/import-export-registration",
     "fees": "/blogs/sole-proprietor-tax-services-fees-pakistan", "ptt": "/blogs/property-transfer-tax-2026-27-pakistan-236c-236k"}

FEE_SP = ("Sole proprietorship registration Rs 5,000 (trade name, NTN and bank account letter) and NTN alone Rs 2,000, both on our "
          "pricing page; the fixed fee is confirmed before work starts.")


def svc(h2, intro, items, risks, hook, btn, fee=FEE_SP):
    return dict(h2=h2, intro=intro, items=items, risks=risks, hook=hook, btn=btn, fee=fee)


def post(**kw):
    p = dict(category="Sole Proprietorship", icon="🏪", cta_h="Your sole proprietorship, registered properly")
    p.update(kw)
    return p


def ito(*secs):
    return [{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (amended up to 30 June 2026)", "legislationJurisdiction": "PK",
             "url": S_ITO[1], "description": "Sections " + ", ".join(secs)}]
