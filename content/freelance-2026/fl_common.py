"""Freelancers and online workers: 5 guides (owner asked, 13 Dec 2026: capture freelancers and people who work online).
40+ freelancer pages already exist (rates, NTN, return, PSEB, W-8BEN, wealth statement, Payoneer, YouTube, e-commerce), so
these 5 target only angles no page covers (checked by grep and Google suggestions on 13 Dec 2026):
  remote job for a foreign employer (salary, s.101(1)), the s.154A(2) final-tax conditions and the s.154A(3) opt-out,
  property or car bought from freelance earnings (s.111(4) Rs 5m, s.111(4A) imputable income), hiring a team (s.149,
  s.153(7) prescribed person, s.165), and whether freelance income is Pakistan-source or foreign-source (ss.11(5), 101, 103, 116A).
Facts read on 13 December 2026 from the Income Tax Ordinance 2001 (FBR PDF, amended up to 30 June 2026): ss.2(20)-(22),
2(28A), 11(5)-(6), 12(1)-(2), 82, 101(1),(2),(16), 103(1)-(2), 111(1),(4),(4A), 116(1), 116A(1), 137, 147(1)-(2), 149(1),
153(7)(i), 154A(1)-(6), 165(1), 168(1)-(2), First Schedule Part III Division IVA (0.25% PSEB TY2024-2029, 1% other).
Not used (could not verify): the IT/ITeS definition text (sits with omitted Second Schedule clause 133), non-salaried slab
amounts for an imputable income worked example, PSEB's own scope list. Fees only from /pricing. No shared boilerplate."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-12-13"
DLONG = "13 December 2026"

S_ITO = ("FBR: Income Tax Ordinance 2001, amended up to 30 June 2026 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
S_IRIS = ("FBR: IRIS portal (returns, wealth statement, withholding statements)", "https://iris.fbr.gov.pk/")
S_ATL = ("FBR: Active Taxpayers List (Income Tax)", "https://www.fbr.gov.pk/categ/active-taxpayer-list-income-tax/51147/30859/71168")
S_PSEB = ("Pakistan Software Export Board (PSEB): registration of IT and ITeS exporters", "https://pseb.org.pk/")
ITO = S_ITO[1]

X = {"pricing": "/pricing", "ftax": "/blogs/freelancer-tax-pakistan-2026", "fret": "/blogs/tax-return-for-freelancers-2026",
     "pseb": "/blogs/pseb-registration-freelancer-tax-exemption-pakistan", "itexp": "/blogs/it-export-income-tax-pakistan",
     "w8": "/blogs/w-8ben-form-pakistan-freelancers", "fws": "/freelancer-wealth-statement-guide",
     "sal": "/blogs/tax-return-salaried-employee-pakistan", "s149": "/blogs/section-149-salary-tax-pakistan-2026",
     "salcalc": "/tools/salary-tax-calculator", "adv": "/blogs/advance-tax-freelancers-consultants-pakistan",
     "s111": "/blogs/fbr-section-111-notice-response-guide", "prop": "/blogs/property-transfer-tax-2026-27-pakistan-236c-236k",
     "fbrval": "/blogs/fbr-property-valuation-table-2026-pakistan", "ws": "/blogs/wealth-statement-guide-pakistan-2026",
     "wht": "/blogs/withholding-tax-on-services-pakistan", "whtstmt": "/blogs/monthly-withholding-statement-filing-agent-guide-pakistan",
     "whtdl": "/blogs/withholding-statement-deadlines-monthly-biannual-pakistan", "eobi": "/blogs/eobi-registration-employer-contribution-guide-pakistan",
     "f116a": "/blogs/foreign-assets-wealth-statement-revision-116a-pakistan", "ovs": "/freelancer-overseas-tax-guide-pakistan",
     "atl": "/blogs/check-filer-status-atl-online-pakistan", "notice": "/blogs/fbr-notice-response-guide-pakistan",
     "pstf": "/blogs/provincial-sales-tax-freelancers-cross-province-pakistan", "dispute": "/blogs/freelance-payment-disputes-chargebacks-tax-pakistan",
     "vehicle": "/blogs/tax-on-car-purchase-pakistan", "hire": "/blogs/hire-tax-consultant-freelancers-pakistan"}

FEE_RET = ("Freelancer return (with remittance disclosure) Rs 5,000; wealth statement only Rs 2,000; withholding tax statement "
           "Rs 3,000 a month, as published on our pricing page. Anything else is a fixed fee confirmed before work starts.")


def svc(h2, intro, items, risks, hook, btn, fee=FEE_RET):
    return dict(h2=h2, intro=intro, items=items, risks=risks, hook=hook, btn=btn, fee=fee)


def post(**kw):
    p = dict(category="Tax Guides", icon="💻", cta_h="Freelance and remote income, filed correctly")
    p.update(kw)
    return p


def legis(secs):
    return [{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (amended up to 30 June 2026)", "legislationJurisdiction": "PK",
             "url": ITO, "description": "Sections " + ", ".join(secs)}]


def sec(s):
    return a(ITO, f"section {s}")
