"""Business removed from the IRIS registration: 5 guides (owner asked, 13 Dec 2026: FBR has removed sole proprietorships from
people's profiles; explain why, how to fix it, informational + commercial).
No FBR notice or press release explains the removals: searched FBR notifications, IRIS notices and news on 13 Dec 2026 and
found none. Owner chose (13 Dec 2026) to write from the law only, so no page states a reason FBR has not given.
Facts read on 13 December 2026:
- Income Tax Ordinance 2001 (FBR PDF, amended to 30 June 2026): ss.114(1),(6) incl. (ba) and provisos (60 days), 116, 118,
  181(1)-(4), 181A, 181AA, 181C, 181D(1)-(3), 182 table rows 1, 3 (Rs 10,000), 4 (Rs 5,000), 4B (Rs 100,000), 182A.
- Income Tax Rules 2002 (FBR PDF, amended up to 15.09.2026): rr.79, 80(1)-(6), 80A, 80B(1)(g), 81(1)-(2), 81A, 81B(2),(2A),
  82(1)-(5), 83(1)-(2).
- Establishment of the Office of Federal Tax Ombudsman Ordinance 2000 (Pakistan Code PDF): ss.2(3), 9(1)-(2), 10(1)-(3).
Fees only from /pricing; otherwise "fixed fee confirmed before work starts". No shared boilerplate between posts."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-12-13"
DLONG = "13 December 2026"

S_ITO = ("FBR: Income Tax Ordinance 2001, amended up to 30 June 2026 (PDF)",
         "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
S_RULES = ("FBR: Income Tax Rules 2002, amended up to 15 September 2026 (PDF)",
           "https://download1.fbr.gov.pk/Docs/20269211394336470IncomeTaxRules2002.pdf")
S_FTO = ("Pakistan Code: Establishment of the Office of Federal Tax Ombudsman Ordinance 2000 (PDF)",
         "https://pakistancode.gov.pk/pdffiles/administratorf1aa61c341a174c3b06720c7c374b527.pdf")
S_IRIS = ("FBR: IRIS portal (registration, returns and applications)", "https://iris.fbr.gov.pk/")
S_ATL = ("FBR: Active Taxpayers List (Income Tax)", "https://www.fbr.gov.pk/categ/active-taxpayer-list-income-tax/51147/30859/71168")
S_RTO = ("FBR: Regional and field tax offices (addresses)", "https://fbr.gov.pk/regional-tax-offices/524")

ITO, RULES, FTO = S_ITO[1], S_RULES[1], S_FTO[1]

X = {"pricing": "/pricing", "ntn": "/ntn-registration", "addbiz": "/blogs/add-business-to-ntn-iris-sole-proprietor",
     "check": "/blogs/how-to-check-ntn-status-online-pakistan", "profile": "/blogs/iris-profile-detail-ghalat-update-process-pakistan-2026",
     "close": "/blogs/close-sole-proprietorship-remove-business-ntn-pakistan", "soleh": "/blogs/sole-proprietorship-registration-pakistan",
     "guide": "/blogs/sole-proprietor-complete-guide-pakistan", "ret": "/blogs/sole-proprietor-tax-return-pakistan-2026",
     "ws": "/blogs/sole-proprietor-wealth-statement-pakistan", "atl": "/blogs/fbr-active-taxpayer-list-guide",
     "complaint": "/blogs/fbr-complaint-escalation-guide-iris-notice-pakistan", "notice": "/blogs/fbr-notice-response-guide-pakistan",
     "n1144": "/blogs/fbr-notice-114-4-non-filer-return-reply-pakistan", "rec": "/blogs/sole-proprietor-records-books-fbr-pakistan",
     "wht": "/blogs/sole-proprietor-withholding-tax-duties-pakistan", "goods": "/blogs/sole-proprietor-supply-of-goods-withholding-153-pakistan",
     "elec": "/blogs/sole-proprietor-commercial-electricity-bill-tax-section-235-pakistan", "strn": "/sales-tax-registration",
     "pra": "/pra-registration", "late": "/blogs/fbr-penalty-notice-section-182-2-reply-pakistan", "dup": "/blogs/duplicate-ntn-resolution-pakistan",
     "react": "/blogs/ntn-reactivation-suspended-status-pakistan", "cancel": "/blogs/ntn-cancellation-deactivation-pakistan",
     "appeal": "/blogs/income-tax-appeal-pakistan", "heir": "/blogs/death-of-taxpayer-legal-heir-guide-pakistan",
     "atlu": "/blogs/form-atl-u-fbr-guide-2026", "dnfbp": "/blogs/dnfbp-registration-sole-proprietor-pakistan"}

FEE_FIX = ("Sole proprietor income tax return Rs 5,000 and FBR notice response from Rs 5,000, as published on our pricing page. "
           "Restoring a registration or drafting a representation is a fixed fee confirmed before work starts.")


def svc(h2, intro, items, risks, hook, btn, fee=FEE_FIX):
    return dict(h2=h2, intro=intro, items=items, risks=risks, hook=hook, btn=btn, fee=fee)


def post(**kw):
    p = dict(category="Sole Proprietorship", icon="🏪", cta_h="Get your business back on your FBR registration")
    p.update(kw)
    return p


def legis(*parts):
    out = [{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (amended up to 30 June 2026)", "legislationJurisdiction": "PK",
            "url": ITO, "description": "Sections " + ", ".join(parts[0])}]
    if len(parts) > 1 and parts[1]:
        out.append({"@type": "Legislation", "name": "Income Tax Rules, 2002 (amended up to 15 September 2026)", "legislationJurisdiction": "PK",
                    "url": RULES, "description": "Rules " + ", ".join(parts[1])})
    if len(parts) > 2 and parts[2]:
        out.append({"@type": "Legislation", "name": "Establishment of the Office of Federal Tax Ombudsman Ordinance, 2000",
                    "legislationJurisdiction": "PK", "url": FTO, "description": "Sections " + ", ".join(parts[2])})
    return out


def sec(s):
    return a(ITO, f"section {s}")


def rule(r):
    return a(RULES, f"rule {r}")


def fto(s):
    return a(FTO, f"section {s} of the FTO Ordinance")
