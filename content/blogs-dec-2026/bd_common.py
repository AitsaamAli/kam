"""Ten guides, December 2026 (owner asked for 10 new blogs, 11 Dec 2026). Topics picked from Google PK suggestions and checked
against every page on the site: no existing page targets them. Facts read on 11 December 2026 from FBR's own texts:
- Income Tax Ordinance 2001, FBR PDF amended up to 30 June 2026: ss.68, 75, 77, 80, 82, 114(1)-(5), 116(1)-(2), 116A, 120(1)-(7),
  121(1), 127(1),(3)-(5), 128(1A)-(1AA), 137, 138, 138A, 139, 140, 161, 162, 182(2)-(4), 182A.
- FBR s.68 valuation notifications: S.R.O. 1722(I)/2024 Lahore, 1724(I)/2024 Karachi (notes S.R.O. 144(I)/2025), 1728(I)/2024
  Rawalpindi (DHA rows S.R.O. 877(I)/2026), 1710(I)/2024 Peshawar. Example rows taken from the parsed tables in content/city-expand.
Fees only from /pricing (notice response from Rs 5,000; wealth statement Rs 2,000; overseas return Rs 6,000; NTN Rs 2,000;
sole proprietor return Rs 5,000; Pvt Ltd registration from Rs 15,000). Nothing here is shared boilerplate between posts."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-12-11"
DLONG = "11 December 2026"

S_ITO = ("FBR: Income Tax Ordinance 2001, amended up to 30 June 2026 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
S_IRIS = ("FBR: IRIS portal (notices, replies and returns)", "https://iris.fbr.gov.pk/")
S_ATL = ("FBR: Active Taxpayers List (Income Tax)", "https://www.fbr.gov.pk/categ/active-taxpayer-list-income-tax/51147/30859/71168")
S_LHR = ("FBR: S.R.O. 1722(I)/2024, valuation of immovable property, Lahore", "https://download1.fbr.gov.pk/SROs/20241030Lahore1722.pdf")
S_KHI = ("FBR: S.R.O. 1724(I)/2024, valuation of immovable property, Karachi", "https://download1.fbr.gov.pk/SROs/20241031Karachi1724.pdf")
S_RWP = ("FBR: S.R.O. 1728(I)/2024, valuation of immovable property, Rawalpindi", "https://download1.fbr.gov.pk/SROs/20241101Rawalpindi1728.pdf")
S_877 = ("FBR: S.R.O. 877(I)/2026, Rawalpindi DHA rows substituted", "https://download1.fbr.gov.pk/SROs/20265191955328909SRO877Rawalpindi.pdf")
S_PSH = ("FBR: S.R.O. 1710(I)/2024, valuation of immovable property, Peshawar", "https://download1.fbr.gov.pk/SROs/20241029Peshawar1710.pdf")
S_144 = ("FBR: S.R.O. 144(I)/2025, notes to the Karachi table", "https://download1.fbr.gov.pk/SROs/20252111624752700SRO144.pdf")
S_SECP = ("SECP: Securities and Exchange Commission of Pakistan", "https://www.secp.gov.pk/")

SL = dict(n114="fbr-notice-114-4-non-filer-return-reply-pakistan",
          n120="fbr-notice-120-3-incomplete-return-pakistan",
          n137="fbr-demand-notice-section-137-2-pakistan",
          n138="fbr-recovery-notice-section-138-pakistan",
          n140="fbr-bank-account-attachment-section-140-pakistan",
          n161="fbr-notice-161-1a-withholding-default-pakistan",
          n182="fbr-penalty-notice-section-182-2-reply-pakistan",
          ows="wealth-statement-overseas-pakistanis-non-resident",
          val="fbr-property-valuation-table-2026-pakistan",
          conv="convert-sole-proprietorship-to-private-limited-company-pakistan")
B = {k: "/blogs/" + v for k, v in SL.items()}
X = {"pricing": "/pricing", "ntn": "/ntn-registration", "ws": "/wealth-statement", "types": "/blogs/types-of-fbr-notices-pakistan",
     "s114": "/blogs/section-114-notice-lahore-response-guide", "s122": "/blogs/fbr-section-122-notice-pakistan",
     "appeal": "/blogs/income-tax-appeal-pakistan", "appealproc": "/blogs/tax-appeal-procedure-pakistan",
     "s205": "/blogs/default-surcharge-fbr-section-205", "frozen": "/blogs/frozen-bank-account-non-filer-lahore",
     "late": "/blogs/late-filing-penalty-income-tax-pakistan", "pen": "/blogs/fbr-penalty-pakistan-2026",
     "atl": "/blogs/atl-surcharge-2026-pakistan", "active": "/blogs/how-to-become-active-filer-pakistan-2026",
     "wht": "/blogs/sole-proprietor-withholding-tax-duties-pakistan", "whtlate": "/blogs/withholding-statement-penalty-first-time-late-filer-pakistan",
     "nonres": "/blogs/fbr-non-resident-status-182-day-rule-pakistan-2026", "116a": "/blogs/foreign-assets-wealth-statement-revision-116a-pakistan",
     "ovret": "/blogs/overseas-pakistani-tax-return", "ovprop": "/blogs/overseas-pakistani-property-tax-pakistan",
     "rev5": "/blogs/revise-wealth-statement-last-5-years-pakistan", "wsguide": "/blogs/wealth-statement-guide-pakistan-2026",
     "ptt": "/blogs/property-transfer-tax-2026-27-pakistan-236c-236k", "ptax": "/blogs/property-tax-pakistan-2026",
     "stamp": "/blogs/property-stamp-duty-tax-pakistan-2026", "cgt": "/blogs/capital-gains-tax-pakistan-2026",
     "lhr": "/tax-consultant-lahore", "johar": "/blogs/tax-consultant-johar-town-lahore", "gulshan": "/blogs/tax-consultant-gulshan-iqbal-karachi",
     "close": "/blogs/close-sole-proprietorship-remove-business-ntn-pakistan", "sole": "/blogs/sole-proprietor-complete-guide-pakistan",
     "co": "/blogs/company-registration-pakistan-2026", "smc": "/blogs/smc-single-member-company-registration-pakistan",
     "coret": "/blogs/private-limited-company-tax-return-pakistan", "audit": "/blogs/fbr-audit-procedure-pakistan-2026",
     "dnfbp": "/dnfbp-compliance-services"}

NOTICE_NAMES = {"n114": "s.114(4) non-filer notice", "n120": "s.120(3) incomplete return", "n137": "s.137(2) demand notice",
                "n138": "s.138 recovery notice", "n140": "s.140 bank attachment", "n161": "s.161(1A) withholding notice",
                "n182": "s.182(2) penalty notice"}
PICK = {"n114": ["n120", "n182", "n137"], "n120": ["n114", "n137", "n182"], "n137": ["n138", "n140", "n120"],
        "n138": ["n137", "n140", "n161"], "n140": ["n138", "n137", "n161"], "n161": ["n182", "n140", "n137"],
        "n182": ["n114", "n161", "n138"]}


def NOTICES(cur):
    links = " &middot; ".join(a(B[k], NOTICE_NAMES[k]) for k in PICK[cur])
    return f'<p class="tf-primary"><strong>Other FBR notice guides:</strong> {links} &middot; {a(X["types"], "all notice types")}</p>'


NOTICE_FEE = "Notice reply from Rs 5,000 (published on our pricing page); the exact fixed fee is confirmed before work starts."


def svc(h2, intro, items, risks, hook, btn, fee=NOTICE_FEE):
    return dict(h2=h2, intro=intro, items=items, risks=risks, hook=hook, btn=btn, fee=fee)


def post(**kw):
    p = dict(category="FBR & Tax", icon="📩", cta_h="FBR notices and filings, handled for you")
    p.update(kw)
    return p


def ito(*secs):
    return [{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (amended up to 30 June 2026)", "legislationJurisdiction": "PK",
             "url": S_ITO[1], "description": "Sections " + ", ".join(secs)}]
