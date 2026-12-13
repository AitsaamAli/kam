"""Sole proprietor topic guides, December 2026 (owner asked, 13 Dec 2026: 20 more blogs, all on sole proprietorship,
world-class, no thin or duplicate content). Each guide takes one business-income rule of the Income Tax Ordinance 2001 that
no existing page on the site targets, and explains it for a one-owner business.
Facts read on 13 December 2026 from the FBR PDF of the Income Tax Ordinance 2001, amended up to 30 June 2026:
ss.19, 20, 21(c),(ca),(h),(m), 22(1),(3),(5),(7),(8),(10),(13), 23(1),(2),(5), 24, 25, 28(1), 29, 32-36, 56, 57, 58, 67,
75, 75A, 77, 78, 79, 85(1),(5), 87, 108(1), 121, 127(5), 147A, 153(1),(3),(4),(7), 159(1),(2), 181AA, 235, 236G, 236H;
First Schedule Part III Div III (s.153 rates, as already used on the site), Part IV Div IV (s.235), Div XIV (236G), Div XV
(236H); Third Schedule Parts I-III (depreciation 10/15/30%, initial allowance 25%, pre-commencement 20%).
Non-ATL rates are given as "higher (Tenth Schedule)" with no number. Fees only from /pricing.
Nothing here is shared boilerplate between posts."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-12-13"
DLONG = "13 December 2026"

S_ITO = ("FBR: Income Tax Ordinance 2001, amended up to 30 June 2026 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
S_IRIS = ("FBR: IRIS portal (returns, applications and registration)", "https://iris.fbr.gov.pk/")
S_ATL = ("FBR: Active Taxpayers List (Income Tax)", "https://www.fbr.gov.pk/categ/active-taxpayer-list-income-tax/51147/30859/71168")
S_RTO = ("FBR: Regional and field tax offices (addresses)", "https://fbr.gov.pk/regional-tax-offices/524")
S_SROS = ("FBR: Income Tax SROs (notifications)", "https://www.fbr.gov.pk/Categ/Income-Tax-SROs/334")
S_PRA_A = ("PRA: Punjab Sales Tax on Services Act 2012, Chapter IV, Registration (PDF)",
           "https://reg.pra.punjab.gov.pk/PTMS/SOP/Download/SalesTaxAct2012/Chapter%204-%20REGISTRATION.pdf")
S_KP = ("KP Code: Khyber Pakhtunkhwa Sales Tax on Services Act 2022 (PDF)",
        "https://kpcode.kp.gov.pk/uploads/The_KP_Sales_Tax_on_Services_Act_2022.pdf")
S_SRB = ("Sindh Revenue Board (official site)", "https://www.srb.gos.pk/")

ITO = S_ITO[1]

# site links (all checked to exist on 13 Dec 2026)
X = {"pricing": "/pricing", "ntn": "/ntn-registration", "soleh": "/blogs/sole-proprietorship-registration-pakistan",
     "guide": "/blogs/sole-proprietor-complete-guide-pakistan", "ret": "/blogs/sole-proprietor-tax-return-pakistan-2026",
     "rec": "/blogs/sole-proprietor-records-books-fbr-pakistan", "wht": "/blogs/sole-proprietor-withholding-tax-duties-pakistan",
     "cash": "/blogs/sole-proprietor-cash-payment-rules-section-21-pakistan", "ws": "/blogs/sole-proprietor-wealth-statement-pakistan",
     "adv": "/blogs/sole-proprietor-advance-tax-pakistan", "close": "/blogs/close-sole-proprietorship-remove-business-ntn-pakistan",
     "conv": "/blogs/convert-sole-proprietorship-to-private-limited-company-pakistan", "fees": "/blogs/sole-proprietor-tax-services-fees-pakistan",
     "addbiz": "/blogs/add-business-to-ntn-iris-sole-proprietor", "pra": "/pra-registration", "prasp": "/blogs/pra-registration-sole-proprietor-punjab",
     "srb": "/srb-registration-guide-pakistan", "kpra": "/kpra-registration-guide-pakistan", "strn": "/sales-tax-registration",
     "stguide": "/blogs/sales-tax-registration-guide-pakistan", "ptt": "/blogs/property-transfer-tax-2026-27-pakistan-236c-236k",
     "dep": "/blogs/depreciation-tax-pakistan", "exp": "/blogs/business-expense-deductible-pakistan", "car": "/blogs/tax-on-car-purchase-pakistan",
     "token": "/blogs/token-tax-pakistan-2026", "heir": "/blogs/death-of-taxpayer-legal-heir-guide-pakistan", "inh": "/blogs/tax-on-inheritance-pakistan",
     "gift": "/blogs/gift-tax-pakistan-2026", "appeal": "/blogs/income-tax-appeal-pakistan", "notice": "/blogs/fbr-notice-response-guide-pakistan",
     "n122": "/blogs/fbr-section-122-notice-pakistan", "n111": "/blogs/fbr-section-111-notice-response-guide", "audit": "/blogs/fbr-audit-pakistan-2026",
     "contr": "/blogs/contractor-tax-pakistan-2026", "whtc": "/blogs/withholding-tax-on-contracts-pakistan", "whtroot": "/withholding-tax",
     "atl": "/blogs/fbr-active-taxpayer-list-guide", "tm": "/trademark-registration-cost-pakistan", "cgt": "/blogs/capital-gains-tax-shares-pakistan-2026",
     "eobi": "/blogs/eobi-registration-employer-contribution-guide-pakistan", "lossq": "/blogs/advance-tax-business-loss-quarter-pakistan",
     "pstret": "/blogs/monthly-provincial-sales-tax-return-services-pakistan", "min113": "/blogs/minimum-tax-section-113-pakistan",
     "expt": "/tax-filing-exporters-pakistan"}

FEE_RET = "Sole proprietor income tax return Rs 5,000, as published on our pricing page; the fixed fee is confirmed before work starts."
FEE_NOTICE = ("FBR notice response from Rs 5,000 and sole proprietor return Rs 5,000, as published on our pricing page; "
              "the fixed fee is confirmed before work starts.")


def svc(h2, intro, items, risks, hook, btn, fee=FEE_RET):
    return dict(h2=h2, intro=intro, items=items, risks=risks, hook=hook, btn=btn, fee=fee)


def post(**kw):
    p = dict(category="Sole Proprietorship", icon="🏪", cta_h="Talk to us about your business")
    p.update(kw)
    return p


def ito(*secs):
    return [{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (amended up to 30 June 2026)", "legislationJurisdiction": "PK",
             "url": ITO, "description": "Sections " + ", ".join(secs)}]


def law(sec):
    """Inline link to the ITO PDF for a section reference."""
    return a(ITO, f"section {sec}")
