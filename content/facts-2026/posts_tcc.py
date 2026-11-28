"""Rewrite of /blogs/section-8-tax-clearance-certificate-abroad-pakistan (owner, 28 Nov 2026: settle pending items by FBR's text).
The old page described a 'Section 8 Tax Clearance Certificate' with an IRIS application, a validity period and processing days.
The Income Tax Ordinance (FBR PDF, amended to 30 June 2026) has no such certificate: section 8 is 'General provisions relating to
taxes imposed under sections 5, 5A, 5AA, 6, 6A, 7, 7A, 7B and 7G' (final taxes), and the words 'tax clearance' do not occur in
the Ordinance. Same URL, so the search 'section 8 tax clearance certificate' gets a true answer. Facts checked 28 November 2026."""
import sys
sys.path.insert(0, "/home/user/kam/content/dnfbp-2026")
from posts import WA, a, table  # noqa: F401

DATE = "2026-11-28"
DLONG = "28 November 2026"
ITO = ("FBR: Income Tax Ordinance 2001 (to 30 June 2026), ss.8, 82, 114, 116, 164, 181A, 182",
       "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf")
ATL = ("FBR: Active Taxpayer List (Income Tax)", "https://www.fbr.gov.pk/categ/active-taxpayer-list-income-tax/51147/30859/71168")
IRIS = ("FBR: IRIS portal", "https://iris.fbr.gov.pk/")
UKG = ("GOV.UK: Guide to supporting documents, visiting the UK", "https://www.gov.uk/government/publications/visitor-visa-guide-to-supporting-documents/guide-to-supporting-documents-visiting-the-uk")

POSTS = [dict(
    slug="section-8-tax-clearance-certificate-abroad-pakistan",
    title="Section 8 Tax Clearance Certificate: What FBR Really Issues",
    h1="Is There a “Section 8 Tax Clearance Certificate”? What FBR Actually Gives You Before Going Abroad",
    crumb="Tax Clearance Before Going Abroad",
    description="Section 8 of the Income Tax Ordinance is about final taxes, not clearance. The FBR records that prove your tax status abroad, and how to get them.",
    keywords="section 8 tax clearance certificate, tax clearance certificate pakistan, fbr tax clearance certificate abroad, tax clearance before leaving pakistan, fbr tax status proof visa",
    read="12 min read", category="Overseas & Visa", icon="🛂",
    banner="Many guides describe an FBR “Section 8 TCC” with an application and a validity period. The Income Tax Ordinance has no such certificate. Here is what does exist.",
    tldr=("Section 8 of the Income Tax Ordinance 2001 is headed “General provisions relating to taxes imposed under sections 5, 5A, 5AA, 6, 6A, 7, "
          "7A, 7B and 7G”: it makes those taxes final. It has nothing to do with clearance, and the words “tax clearance” do not appear "
          "anywhere in the Ordinance. What proves your tax position to an embassy, an employer abroad or a bank is a set of ordinary FBR records: the "
          "acknowledgement of your return filed on IRIS (section 114), your wealth statement (section 116), your name on the Active Taxpayers List "
          "(section 181A) and the withholding certificates you receive under section 164. Get those in order before you leave."),
    lead=("Search for “tax clearance certificate Pakistan” and you will find pages, ours included until this update, describing an FBR "
          "“Section 8 TCC” with an IRIS application, a fee and a six-month validity. We checked the Income Tax Ordinance as amended to 30 June "
          "2026, section by section. There is no such certificate in it. This guide explains what section 8 actually says, which FBR records do the "
          "job people expect a clearance certificate to do, and what to put in order before moving or travelling abroad."),
    answers={
        "section8": "Section 8 makes the taxes under sections 5, 5A, 5AA, 6, 6A, 7, 7A, 7B and 7G final taxes. It does not create any certificate.",
        "none": "The words “tax clearance” do not appear in the Income Tax Ordinance as amended to 30 June 2026.",
        "records": "The return acknowledgement (s.114), the wealth statement (s.116), Active Taxpayers List status (s.181A) and withholding certificates (s.164).",
        "leaving": "File every pending return, settle any notice, keep the last wealth statement current, and check how your residence status will change under section 82.",
    },
    svc=dict(h2="Your FBR Records, Put in Order Before You Leave",
             intro="We file any missing returns, bring your wealth statement up to date, confirm your name is on the Active Taxpayers List and put the documents in one file you can give an embassy or employer.",
             items=["Review of every tax year still open, with returns filed for any that are missing",
                    "Wealth statement brought up to date with what you are taking or leaving",
                    "Active Taxpayers List status checked and restored if needed",
                    "Withholding certificates and payment receipts collected for the file",
                    "A note on your residence position under section 82 for the year you leave"],
             risks=["Paying an agent for a “Section 8 certificate” that the law does not provide",
                    "Leaving with unfiled years that later attract section 182 penalties",
                    "A wealth statement that no longer matches the assets you move abroad"],
             hook="Moving or travelling abroad and need your FBR records in order?",
             btn="Put my FBR records in order", compact=True,
             fee="Individual return Rs 3,500, overseas Pakistani return Rs 6,000, NTN Rs 2,000 (all on /pricing); a review of several years is a fixed fee confirmed before work starts."),
    cta_h="FBR records for going abroad, done for you",
    cta_p="Send your CNIC and the country you are going to; we tell you which FBR records you need and what is missing.",
    wa_text="Assalam o Alaikum, abroad ja raha hoon. FBR records (returns, wealth statement, ATL) check karwane hain.",
    about=[{"@type": "Legislation", "name": "Income Tax Ordinance, 2001 (Pakistan), section 8", "legislationJurisdiction": "PK", "url": ITO[1]}],
    body=f"""
<h2 id="section8">What Section 8 of the Income Tax Ordinance Actually Says</h2>
<p>Section 8 of the Income Tax Ordinance 2001, as amended up to 30 June 2026, is headed “General provisions relating to taxes imposed under sections 5, 5A, 5AA, 6, 6A, 7, 7A, 7B and 7G”. Its first sub-section says that the tax imposed under those sections “shall be a final tax on the amount in respect of which the tax is imposed”, and that such an amount is not chargeable to tax under any head of income in computing the person's taxable income.</p>
{table(["Section", "What it taxes", "Effect of section 8"], [
    ["5", "Dividends", "Final tax on the dividend"],
    ["6", "Royalties and fees for technical services of non-residents", "Final tax"],
    ["7", "Shipping and air transport income of non-residents", "Final tax"],
    ["7B", "Profit on debt", "Final tax on the profit"],
    ["5A, 5AA, 6A, 7A, 7G", "Other separately taxed amounts listed in the heading", "Final tax"],
])}
<p>In short, section 8 is about how certain income is taxed. It does not mention clearance, departure, travel or certificates.</p>

<h2 id="none">There Is No “Tax Clearance Certificate” in the Ordinance</h2>
<p>We searched the full text of the Income Tax Ordinance as amended to 30 June 2026 for “tax clearance” and “clearance certificate”. Neither phrase occurs. The Ordinance does provide certificates, but of a different kind: section 164 requires every person who collects or deducts tax to give a certificate of the tax collected or deducted, with the Computerized Payment Receipt. That is a withholding certificate, issued by your employer, bank or registrar, not a clearance from FBR.</p>
<p>So when a guide describes an FBR “Section 8 TCC” with an online application, processing days and a validity period, it is describing something the law does not contain. Paying for one buys nothing an embassy or FBR recognises as such.</p>

<h2 id="records">The FBR Records That Prove Your Tax Position</h2>
{table(["Record", "Legal basis", "Where it comes from", "What it shows"], [
    ["Return acknowledgement", "Section 114", "IRIS, after you file", "That you filed the return for a tax year"],
    ["Wealth statement", "Section 116", "IRIS, filed with the return", "Your assets and liabilities on 30 June"],
    ["Active Taxpayers List status", "Section 181A", "FBR's ATL, published by FBR", "That you are an active filer"],
    ["Withholding certificates", "Section 164", "Employer, bank, registrar", "Tax collected or deducted from you"],
])}
<p>Together these answer the questions a “clearance” is meant to answer: have you filed, what do you own, and has tax been paid. Our guides for the {a("/blogs/uk-visa-fbr-tax-return-pakistan-2026", "UK")}, {a("/blogs/canada-immigration-fbr-tax-return-pakistan-2026", "Canada")} and {a("/blogs/germany-visa-fbr-tax-return-pakistan-2026", "Germany")} explain how each embassy usually uses them, and our guide to {a("/blogs/wealth-statement-revision-before-visa-application-pakistan", "revising a wealth statement before a visa")} covers getting the figures right.</p>

<h2 id="claims">Common Claims About the “Section 8 TCC”, Checked</h2>
{table(["Claim you may read", "What the Ordinance shows"], [
    ["“Apply on IRIS under Section 8”", "Section 8 sets no application; it makes certain taxes final"],
    ["“The certificate is valid for six months”", "No certificate, so no validity period, exists in the Ordinance"],
    ["“Section 8 requires departing persons to clear their taxes”", "No section imposes a departure clearance; returns and penalties apply as usual"],
    ["“Embassies require an FBR TCC”", "Official visa guidance asks for evidence of funds and income instead"],
    ["“A TCC proves you owe nothing”", "Only your filed returns, assessments and payment records show that"],
])}
<p>If someone offers to obtain a “Section 8 certificate” for a fee, ask which section of the Ordinance it is issued under and what FBR document number it will carry. The honest answer is the list above.</p>

<h2 id="embassies">What Embassies Ask For</h2>
<p>Embassies ask for evidence of funds and income, not for an FBR clearance. The UK's supporting documents guide, for example, asks for “bank statements which detail the origin of the funds held” and proof of earnings, such as an employer letter. Pakistani FBR records support that evidence: the return shows declared income, the wealth statement shows the source of savings, and ATL status shows you are an active filer. None of the official visa pages we have checked asks for a “tax clearance certificate” from FBR.</p>

<h2 id="leaving">Before You Leave Pakistan: A Checklist</h2>
<ol>
<li><strong>File every pending return.</strong> Section 182 charges a penalty for late returns: the higher of 0.1% of tax payable or Rs 1,000 a day, with minimums of Rs 10,000 where 75% or more of income is salary and Rs 50,000 otherwise, up to 200% of tax payable. See our {a("/blogs/late-filing-penalty-income-tax-pakistan", "late filing guide")}.</li>
<li><strong>Answer any open notice.</strong> A notice does not lapse because you leave.</li>
<li><strong>Bring the wealth statement up to date.</strong> Property sold, money transferred abroad and gifts to family all belong in it.</li>
<li><strong>Check ATL status.</strong> Being on the list keeps lower withholding rates on property, bank profit and cash withdrawals.</li>
<li><strong>Collect withholding certificates.</strong> Ask your employer and bank for the section 164 certificates for your last year in Pakistan.</li>
<li><strong>Plan your residence position.</strong> Under section 82, an individual is resident in a tax year if present in Pakistan for 183 days or more, among other tests; the year you leave may still be a resident year.</li>
</ol>

<h2 id="residence">Residence After You Move</h2>
<p>Section 82 treats an individual as resident for a tax year if present in Pakistan for 183 days or more in that year; a Pakistani citizen is also resident if not present in any other country for more than 182 days in the year, or if not a resident taxpayer of any other country. A resident is taxed on worldwide income and must file a wealth statement including foreign assets; a non-resident is taxed on Pakistan-source income. The year of departure often straddles both, so the return for that year deserves care. Our guide to {a("/blogs/foreign-assets-wealth-statement-revision-116a-pakistan", "foreign assets in the wealth statement")} covers residents with assets abroad.</p>

<h2 id="example">Example: A Lahore Engineer Moving to Germany</h2>
<p>Hassan leaves Lahore in March 2027 on a work visa. A recruiter tells him to get an FBR “Section 8 certificate”. Instead, he files his TY2026 return and wealth statement, confirms his name on the Active Taxpayers List, collects his employer's section 164 certificate and keeps the IRIS acknowledgements. For TY2027 he will check whether his days in Pakistan make him resident under section 82 before filing. His employer and the embassy receive real FBR records, and nothing is left open in Pakistan.</p>
""",
    faqs=[
        ("Does FBR issue a Section 8 tax clearance certificate?",
         "No. Section 8 of the Income Tax Ordinance makes certain taxes final; it does not create a certificate, and the words “tax clearance” do not appear in the Ordinance."),
        ("What document proves I have paid my taxes in Pakistan?",
         "The acknowledgement of your return filed on IRIS, your wealth statement, your Active Taxpayers List status and the section 164 withholding certificates from your employer or bank."),
        ("Do embassies ask for an FBR tax clearance certificate?",
         "The official visa guidance we have checked asks for evidence of funds and income, such as bank statements and employer letters, not an FBR clearance certificate."),
        ("What is a section 164 certificate?",
         "A certificate that every person who collects or deducts tax must give you, showing the tax collected or deducted, with the Computerized Payment Receipt."),
        ("Do I need to file returns after moving abroad?",
         "It depends on your residence under section 82 and your Pakistan-source income. The year you leave may still be a resident year."),
        ("What should I do before leaving Pakistan permanently?",
         "File any pending returns, answer open notices, update your wealth statement, check ATL status and collect withholding certificates."),
    ],
    sources=[ITO, ATL, IRIS, UKG],
    related=[("/blogs/fbr-tax-clearance-abroad-pakistan-guide-2026", "FBR checklist before going abroad"), ("/blogs/uk-visa-fbr-tax-return-pakistan-2026", "UK visa FBR papers"), ("/blogs/late-filing-penalty-income-tax-pakistan", "Late filing penalty"), ("/income-tax-filing", "Income tax filing service")],
)]
