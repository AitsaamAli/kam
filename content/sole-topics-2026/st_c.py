from st_common import *  # noqa: F401,F403
from st_common import a, table, post, svc, ito, law, X, ITO, S_ITO, S_IRIS, S_ATL, S_RTO, FEE_RET, FEE_NOTICE

# ───────────────────────────── 9. 236G / 236H ─────────────────────────────
G_H = post(
    slug="sole-proprietor-distributor-retailer-advance-tax-236g-236h-pakistan",
    title="Advance Tax on Sales to Distributors & Retailers (236G/236H)",
    h1="Advance Tax on Sales to Distributors, Wholesalers and Retailers in Pakistan: Sections 236G and 236H for Sole Proprietor Traders",
    crumb="236G and 236H Advance Tax",
    description="Distributors pay 0.1% (fertiliser 0.7%) under 236G and retailers 0.5% under 236H on purchases. Who collects, how to claim it, and a distributor's duties.",
    keywords="236G advance tax distributors, 236H advance tax retailers, 0.5 percent retailer tax pakistan, wholesaler advance tax fbr, distributor withholding tax pakistan, retailer tax credit 236H",
    read="11 min read",
    banner="If you buy stock from a manufacturer, importer or distributor, a small tax is collected on every invoice. It belongs to you in your return.",
    tldr=("Section 236G of the Income Tax Ordinance requires every manufacturer and commercial importer to collect advance tax when selling to "
          "distributors, dealers and wholesalers: 0.1% of the sale, or 0.7% for fertiliser (0.25% where the buyer is on both the income tax "
          "and sales tax Active Taxpayers Lists). Section 236H requires manufacturers, distributors, dealers, wholesalers and commercial "
          "importers to collect 0.5% of the gross sale when selling to retailers. The Finance Act 2024 removed the old list of sectors, so "
          "both now apply across trades. For the buyer it is an adjustable credit against income tax for that year. A sole proprietor "
          "distributor is on both sides: tax is collected from them under 236G and they must collect 236H from the retailers they supply."),
    lead=("A grocery retailer in Lahore's Akbari Mandi, a mobile phone dealer in Karachi's Saddar, a paint wholesaler in Faisalabad: all buy stock "
          "on invoices that now carry a small line of income tax. Many never claim it, so they pay it twice. Others are distributors who are "
          "supposed to collect it from retailers and do not, building a default. This guide sets out both sections, the rates, and what a "
          "one-owner trading business must do on each side."),
    answers={
        "g": "Manufacturers and commercial importers collect 0.1% (fertiliser 0.7%, or 0.25% if the buyer is on both ATLs) from distributors, dealers and wholesalers.",
        "h": "Manufacturers, distributors, dealers, wholesalers and commercial importers collect 0.5% of gross sales from retailers.",
        "credit": "Both are adjustable: claim the tax in the return for the year collected, backed by invoices and FBR's withholding data.",
        "collector": "A distributor selling to retailers must collect, deposit and report the 0.5% or face recovery and default surcharge.",
        "commission": "Commission above 0.2% of gross supplies paid to a non-ATL person on Third Schedule goods is disallowed.",
    },
    svc=svc("Claim What Was Collected, Collect What You Must",
            "We reconcile the 236G and 236H tax on your purchase invoices with FBR's records, claim it in your return, and set up collection and monthly statements if you supply retailers.",
            ["Reconciliation of tax on purchase invoices with your IRIS withholding data",
             "Credit claimed in the annual return",
             "Set-up of 236H collection on your sales invoices if you are a distributor",
             "Monthly deposits and withholding statements, Rs 3,000 a month",
             "Commission review under section 21(ca)"],
            ["Unclaimed credits mean paying the same tax twice",
             "A distributor who does not collect 236H can be made to pay it with default surcharge",
             "Off-ATL buyers face higher rates under the Tenth Schedule"],
            "Trading in goods?", "Sort my 236G/236H",
            fee="Sole proprietor return Rs 5,000 and monthly withholding statement Rs 3,000 a month, both on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Send a few purchase invoices, your sales pattern (to retailers or consumers) and your NTN; we tell you what you can claim and what you must collect.",
    wa_text="Assalam o Alaikum, meri purchase invoices par 236H / 236G tax laga hota hai. Kya yeh return mein claim hoga? Rehnumai kar dein.",
    about=ito("21", "165", "236G", "236H"),
    body=f"""
<h2 id="g">Section 236G: Sales to Distributors, Dealers and Wholesalers</h2>
<p>{law("236G(1)")}: "Every manufacturer or commercial importer at the time of sale to distributors, dealers and wholesalers, shall collect advance tax at the rate specified in Division XIV of Part IV of the First Schedule, from the aforesaid person to whom such sales have been made."</p>
{table(["Category of sale", "Rate (Division XIV)"], [
    ["Fertilizers", "0.7%"],
    ["Fertilizers, buyer on both the income tax and sales tax Active Taxpayers Lists", "0.25%"],
    ["Other than fertilizers", "0.1%"],
])}
<p>Until the Finance Act 2024, section 236G applied only to listed sectors such as pharmaceuticals, edible oil and ghee, electronics, sugar, cement, iron and steel, motorcycles and paint. That list was omitted, so a manufacturer or importer of any goods now collects the tax on sales to distributors, dealers and wholesalers.</p>
<p>Buyers who are not on the Active Taxpayers List pay a higher rate under the Tenth Schedule. Being on the {a(X["atl"], "Active Taxpayers List")} is the simplest way to keep the rate at 0.1%.</p>

<h2 id="h">Section 236H: Sales to Retailers</h2>
<p>{law("236H(1)")}: "Every manufacturer, distributor, dealer, wholesaler or commercial importer at the time of sale to retailers, and every distributor or dealer to another wholesaler in respect of the said sectors, shall collect advance tax at the rate specified in Division XV of Part IV of the First Schedule". Division XV: "The rate of collection of tax under section 236H on the gross amount of sales shall be 0.5%." The sector list was omitted from this section by the Finance Act 2024 too.</p>
<p>So if you run a shop and buy from a distributor, wholesaler, manufacturer or importer, 0.5% of the gross invoice is collected from you as income tax. Again, a buyer off the Active Taxpayers List pays a higher rate under the Tenth Schedule.</p>
{table(["Trader", "Purchases in the year (Rs)", "Section", "Tax collected (Rs)"], [
    ["Grocery retailer buying from distributors", "12,000,000", "236H at 0.5%", "60,000"],
    ["Paint wholesaler buying from the factory", "50,000,000", "236G at 0.1%", "50,000"],
    ["Fertiliser dealer on both ATLs buying from the plant", "40,000,000", "236G at 0.25%", "100,000"],
])}

<h2 id="credit">Claiming the Credit</h2>
<p>Both sections end the same way. {law("236G(2)")}: "Credit for tax collected under sub-section (1) shall be allowed in computing the tax due by the distributor, dealer or wholesaler on the taxable income for the tax year in which the tax was collected." Section 236H(2) gives the same credit to the retailer. These are adjustable taxes: they reduce your income tax for the year, and where credits exceed the tax due, the excess can be claimed back under section 170.</p>
<p>To claim properly:</p>
<ol>
<li>Give suppliers your correct CNIC or NTN so the tax is reported against you.</li>
<li>Keep invoices showing the tax line, by supplier and month.</li>
<li>Before filing, compare your total with the tax shown against your NTN in IRIS (from suppliers' withholding statements). Ask suppliers to correct missing entries.</li>
<li>Enter the totals under sections 236G and 236H in the tax payments part of the return.</li>
</ol>
<p>For a retailer with a 2-3% net margin, 0.5% of purchases is a large share of the year's tax, which is why leaving it unclaimed hurts.</p>

<h2 id="collector">If You Are a Distributor: You Also Collect</h2>
<p>A sole proprietor who distributes or wholesales goods to shops is a collector under section 236H. On every sale to a retailer you must collect 0.5% of the gross sale, deposit it, and file withholding statements under section 165. If you supply other wholesalers as a distributor or dealer, the section's second limb covers that too.</p>
<p>Failure has costs. The Commissioner can recover tax not collected from the collector under section 161, with default surcharge under section 205, and section 21(c) can disallow expenditure linked to the default. Set up your billing software to add the 0.5% line and keep a customer list with CNIC or NTN. Our guide to {a(X["wht"], "withholding duties of a sole proprietor")} covers deposits and statements in detail.</p>

<h2 id="commission">Commission Paid to Sub-Dealers</h2>
<p>Distributors of goods listed in the Third Schedule of the Sales Tax Act (retail-price goods) should also check {law("21(ca)")}, which disallows "any amount of commission paid or payable in respect of supply of products listed in the Third Schedule of the Sales Tax Act, 1990, where the amount of commission paid or payable exceeds 0.2 percent of gross amount of supplies thereof unless the person to whom commission is paid or payable ... is appearing in the active taxpayer list". Pay meaningful commission only to sub-dealers who are on the ATL, or accept the add-back.</p>

<h2 id="checklist">A Checklist for Each Side</h2>
<p><strong>If you are a retailer:</strong></p>
<ul>
<li>Give every supplier your CNIC or NTN and check it is printed on the invoice.</li>
<li>File your return on time so you stay on the ATL and the rate stays at 0.5%.</li>
<li>Keep a monthly total of 236H tax by supplier; it is usually the largest tax credit in a shop's return.</li>
<li>Remember that sales you make to end consumers carry no 236H; the section covers sales to retailers, not by them to the public.</li>
</ul>
<p><strong>If you are a distributor or wholesaler:</strong></p>
<ul>
<li>Reconcile the 236G collected by each manufacturer or importer with your purchase ledger every quarter.</li>
<li>Add a 236H line to sales invoices to retailers, and keep each retailer's CNIC or NTN.</li>
<li>Deposit the tax collected and file the withholding statements on time.</li>
<li>Claim the 236G credit in your own return, separately from the 236H you collected for others.</li>
</ul>

<h2 id="sales">Income Tax, Not Sales Tax</h2>
<p>The 236G and 236H lines are income tax. They are separate from sales tax on the same invoice and from any further tax under the Sales Tax Act. If your turnover or business type requires sales tax registration, that is a separate step; our {a(X["strn"], "STRN registration service")} handles it for Rs 3,000.</p>
""",
    faqs=[
        ("What is the 236H tax on my purchase invoice?",
         "Advance income tax of 0.5% of the gross sale, collected by a manufacturer, distributor, dealer, wholesaler or commercial importer when selling to a retailer. It is a credit against your income tax for that year."),
        ("What rate applies under section 236G?",
         "0.1% on sales to distributors, dealers and wholesalers, 0.7% for fertiliser, or 0.25% for fertiliser where the buyer is on both the income tax and sales tax Active Taxpayers Lists. Off-ATL buyers pay more under the Tenth Schedule."),
        ("Does 236H still apply only to certain sectors?",
         "No. The Finance Act 2024 omitted the list of sectors from sections 236G and 236H, so they apply to sales of goods generally."),
        ("I am a distributor. Must I collect 0.5% from shops I supply?",
         "Yes. Section 236H makes distributors, dealers and wholesalers collectors when selling to retailers. You must deposit the tax and file withholding statements."),
        ("Do I collect 236H when I sell to ordinary customers?",
         "No. Section 236H(1) applies at the time of sale to retailers. Sales by a shop to its end consumers are outside it."),
        ("Is the 236H tax a final tax?",
         "No. Section 236H(2) allows it as a credit in computing the retailer's tax for the year it was collected."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL],
    related=[(X["wht"], "Withholding duties of a sole proprietor"), (X["atl"], "Active Taxpayers List"),
             (X["strn"], "Sales tax registration (STRN)"), ("/blogs/sole-proprietor-supply-of-goods-withholding-153-pakistan", "Tax deducted on your supplies of goods")],
)

# ───────────────────────────── 10. BEST JUDGMENT ─────────────────────────────
BJA = post(
    slug="sole-proprietor-best-judgment-assessment-section-121-pakistan",
    title="Best Judgment Assessment for Sole Proprietors (Section 121)",
    h1="Best Judgment Assessment Under Section 121: When FBR Estimates a Sole Proprietor's Income, and How to Answer It",
    crumb="Best Judgment Assessment",
    description="When a sole proprietor ignores a return notice or cannot produce records, section 121 lets FBR estimate income. Triggers, time limits, benchmark ratios, appeal.",
    keywords="best judgment assessment pakistan, section 121 income tax ordinance, fbr estimated assessment, sectoral benchmark ratios fbr, records not produced fbr, appeal best judgment assessment",
    read="11 min read",
    banner="If FBR cannot get your return or your records, it can write your income for you. Section 121 is how.",
    tldr=("Section 121 of the Income Tax Ordinance lets the Commissioner make a best judgment assessment of a person's taxable income when they "
          "fail to file a return in response to a notice under section 114(3) or (4) or 117(3), fail to file a wealth statement under section "
          "116, or fail to produce the accounts and records required under section 174 to the Commissioner or an auditor under section 177. "
          "The Commissioner uses any available information and may apply sectoral benchmark ratios prescribed by the Board. Once made, any "
          "return-based assessment for that year has no legal effect. The order must be issued within six years after the tax year, and an "
          "appeal lies to the Commissioner (Appeals) within thirty days of the demand notice."),
    lead=("For a small business, the most expensive tax bill is often not the one calculated from its own figures, but the one FBR estimates "
          "because those figures never arrived. A notice ignored, an audit where the books could not be found, a wealth statement left out: "
          "each can end in a best judgment assessment. This guide explains when section 121 applies to a sole proprietor, what FBR can base "
          "the estimate on, and how to respond."),
    answers={
        "when": "No return after a 114(3)/(4) or 117(3) notice, no wealth statement under section 116, or records not produced under sections 174/177.",
        "basis": "Any available information, and where prescribed, sectoral ratios such as gross profit, net profit or wastage.",
        "effect": "The best judgment order replaces the return; a return-based assessment for that year has no legal effect.",
        "limit": "The order must be made within six years; for old-year notices under the 114(5) proviso, within two years of the notice year.",
        "respond": "Appeal within thirty days of the demand notice, with reconstructed accounts and evidence.",
    },
    svc=svc("Stop an Estimate Before It Becomes a Demand",
            "We answer the notice, rebuild your accounts from bank and purchase records, and if an order has already been made, file the appeal within thirty days with a proper computation.",
            ["Reply to the section 114, 116, 117 or 177 notice before the deadline",
             "Reconstructed accounts from bank statements, purchases and sales records",
             "Analysis of any benchmark ratio FBR applied to your sector",
             "Appeal to the Commissioner (Appeals) with grounds and evidence",
             "Records system so the next year is defensible"],
            ["Missing a notice deadline can turn a filing issue into an estimated assessment",
             "An estimated assessment carries tax, default surcharge and penalties",
             "The appeal window is thirty days from service of the demand"],
            "Received an FBR notice?", "Answer my notice", fee=FEE_NOTICE),
    cta_p="Send the notice or order, the date you received it, and whatever records you have; we tell you the deadline and the strongest reply.",
    wa_text="Assalam o Alaikum, mujhe FBR se notice aya hai aur records poore nahi hain. Best judgment assessment se kaise bachein? Rehnumai kar dein.",
    about=ito("114", "116", "117", "121", "122", "127", "174", "177"),
    body=f"""
<h2 id="when">When Section 121 Applies</h2>
<p>{law("121(1)")} lists the failures. For a sole proprietor the relevant ones are where the person fails to:</p>
<ul>
<li><strong>(ab)</strong> "furnish return of income in response to notice under sub-section (3) or sub-section (4) of section 114". A section 114(4) notice is the usual letter to a non-filer, or to someone who missed a year;</li>
<li><strong>(ac)</strong> "furnish return of income in response to notice under sub-section (3) of section 117", added by the Finance Act 2024. Section 117 deals with a business that is discontinued;</li>
<li><strong>(c)</strong> "furnish the statement as required under section 116", the wealth statement;</li>
<li><strong>(d)</strong> "produce before the Commissioner, or a special audit panel ... or any person employed by a firm of chartered accountants or a firm of cost and management accountants under section 177, accounts, documents and records required to be maintained under section 174, or any other relevant document or evidence that may be required by him".</li>
</ul>
<p>Clause (d) is the one that catches filers. You filed on time, then the return is selected for audit under section 177, and the books you are asked for do not exist or are incomplete. The return stands only as long as you can support it.</p>

<h2 id="basis">What the Estimate Is Based On</h2>
<p>The Commissioner "may, based on any available information or material and to the best of his judgement, make an assessment of the taxable income or income of the person and the tax due thereon". In practice, available information for a shop or trader includes bank statements, purchases reported by suppliers in withholding statements, electricity bills, rent, property and vehicle records, and imports.</p>
<p>{law("121(1A)")} adds a tool: the Commissioner "may determine taxable income on the basis of sectoral benchmark ratios prescribed by the Board." The Explanation defines them as "standard business sector ratios notified by the Board on the basis of comparative cases and includes financial ratios, production ratios, gross profit ratio, net profit ratio, recovery ratio, wastage ratio and such other ratios". If the Board has prescribed a ratio for your sector, expect it to be applied to your sales or purchases; if your real margins are lower, only your records can show it.</p>
<p>A typical estimate looks like this: purchases reported against your NTN Rs 40 million, an assumed gross margin applied to arrive at sales, an assumed expense ratio, and tax on the result, without any of your actual expenses. It is almost always higher than the true figure.</p>

<h2 id="effect">What Happens to Your Return</h2>
<p>Section 121(1) ends: "and the assessment, if any, treated to have been made on the basis of return or revised return filed by the taxpayer shall be of no legal effect." Normally section 120 treats a complete return as the Commissioner's assessment. Once a best judgment assessment is made for a year, that return-based assessment falls away and the section 121 order governs.</p>
<p>Under {law("121(2)")} the order must state the taxable income, the tax due, the tax paid if any, and "the time, place and manner of appealing the assessment order". A notice of demand under section 137 follows. A best judgment assessment can later be amended under section 122 like any other assessment.</p>

<h2 id="limit">Time Limits</h2>
<p>{law("121(3)")}: an order under section 121 "shall only be issued within six years after the end of the tax year or the income year to which it relates". The proviso shortens this where a section 114(4) notice is issued for one of the last ten completed tax years under the proviso to section 114(5): then the order "shall only be issued within two years from the end of tax year in which such notice is issued."</p>
<p>Records must therefore be kept at least as long as an assessment can be made. Our {a(X["rec"], "records guide for sole proprietors")} covers what section 174 requires.</p>

<h2 id="respond">How to Respond</h2>
<p><strong>Before an order.</strong> Answer the notice. If you have not filed, file the return with the wealth statement before the date in the notice. If records are incomplete, rebuild them: bank statements give receipts and payments; suppliers' invoices and the withholding data in IRIS give purchases; stock can be estimated from a current count and purchase patterns. A reconstructed set of accounts with a clear explanation is far better than nothing. Ask for more time in writing if you need it; see our {a(X["notice"], "FBR notice response guide")}.</p>
<p><strong>After an order.</strong> Section 127 allows an appeal to the Commissioner (Appeals). Under {law("127(5)")}, where the appeal relates to an assessment, it "shall be preferred ... within thirty days of" the "date of service of the notice of demand". The appeal must state its grounds precisely and carry the prescribed fee. The Commissioner (Appeals) can admit a late appeal on an application showing reasonable cause, but do not rely on it. Our {a(X["appeal"], "income tax appeal guide")} explains the stages.</p>
<p>In the appeal, attack the estimate on its facts: show your actual margin from invoices, show expenses the estimate ignored, show that bank credits include loans, transfers between your own accounts or sale proceeds of assets, not sales.</p>

<h2 id="avoid">Keeping Section 121 Away</h2>
<ul>
<li>File every year, including the {a(X["ws"], "wealth statement")}, even in a quiet year.</li>
<li>Check IRIS and your registered email regularly; notices are served there.</li>
<li>Keep sales and purchase records, bank statements and the stock count, organised by year.</li>
<li>Route business money through one business bank account so the bank statement explains itself.</li>
</ul>
""",
    faqs=[
        ("What is a best judgment assessment?",
         "An assessment the Commissioner makes under section 121 from available information when you do not file a return after a notice, do not file a wealth statement, or do not produce your records."),
        ("Can FBR use industry ratios to estimate my profit?",
         "Yes. Section 121(1A) allows the Commissioner to use sectoral benchmark ratios prescribed by the Board, such as gross profit, net profit or wastage ratios."),
        ("I filed my return but could not produce books in the audit. Does section 121 apply?",
         "It can. Clause (d) covers failure to produce the accounts and records required under section 174 to the Commissioner or an auditor under section 177."),
        ("How long does FBR have to make a best judgment assessment?",
         "Six years after the end of the tax year, under section 121(3), or two years from the end of the year of the notice where the notice covers an older year under the proviso to section 114(5)."),
        ("How long do I have to appeal?",
         "Thirty days from service of the notice of demand, under section 127(5)(a). A late appeal needs an application showing reasonable cause."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["notice"], "FBR notice response guide"), (X["appeal"], "Income tax appeal guide"),
             (X["rec"], "Records a sole proprietor must keep"), (X["audit"], "FBR audit guide")],
)

# ───────────────────────────── 11. MIXED USE ─────────────────────────────
MIXED = post(
    slug="sole-proprietor-home-shop-mixed-use-expenses-pakistan",
    title="Home and Business Mixed Expenses: Sole Proprietor Guide",
    h1="Home and Business Mixed Expenses for Sole Proprietors in Pakistan: Apportionment Under Section 67, Personal Use and Assets Moved In or Out",
    crumb="Mixed-Use Expenses",
    description="A shop under the house, a car used for both, one phone: how a sole proprietor splits mixed expenses under section 67 and what FBR accepts as a reasonable basis.",
    keywords="apportionment of expenses pakistan, section 67 income tax ordinance, home business expenses fbr, personal and business use car tax, home office deduction pakistan, sole proprietor mixed expenses",
    read="10 min read",
    banner="A sole proprietor's money and the business's money live in the same pocket. Section 67 says how to split what is shared.",
    tldr=("A sole proprietor often uses the same house, car, phone or electricity for business and family. Section 21(h) of the Income Tax "
          "Ordinance bars personal expenditure, and section 67 requires any expense that relates to business and to another purpose to be "
          "apportioned on a reasonable basis, taking account of the relative nature and size of each use. Depreciation and amortisation follow "
          "the same principle under sections 22(3) and 24(5). Moving a business asset into personal use is a disposal at market value, and "
          "bringing a personal asset into the business is an acquisition. The test FBR applies is whether your basis is reasonable and "
          "documented: separate meters, floor area, a vehicle logbook, call records."),
    lead=("Pakistan's small businesses are often run from the ground floor of the family house, with the owner's car doing deliveries and one "
          "mobile number on the shop board and in the family WhatsApp group. None of that is wrong. But claiming the whole electricity bill or "
          "the whole car as a business cost is, and it is one of the first things an auditor adjusts. This guide explains how to split shared "
          "costs in a way that holds up."),
    answers={
        "law": "Section 21(h) bars personal expenses; section 67 requires shared expenses to be split on a reasonable basis.",
        "basis": "Use the measure that best reflects use: floor area, separate meters, a mileage log, itemised bills.",
        "assets": "Depreciation and amortisation are reduced to the business share under sections 22(3) and 24(5).",
        "move": "Taking a business asset for personal use is a disposal at market value; the reverse is an acquisition.",
        "own": "You cannot deduct rent paid to yourself for your own house; claim its running costs and depreciation share instead.",
    },
    svc=svc("Split Shared Costs in a Way That Holds Up",
            "We set a reasonable basis for each shared cost, document it, apply it consistently in your accounts and return, and defend it if questioned.",
            ["Review of shared premises, vehicles, phones and utilities",
             "Written apportionment basis for each item",
             "Depreciation schedule on the business share",
             "Logbook and record templates",
             "Return prepared with consistent figures year to year"],
            ["Claiming 100% of a family car or house bill invites a full add-back",
             "Changing the basis each year without reason looks like tax planning",
             "Unrecorded transfers of assets out of the business understate income"],
            "Running the business from home?", "Split my shared costs"),
    cta_p="Tell us which premises, vehicles and bills are shared and how; we propose a basis and the deductible amounts.",
    wa_text="Assalam o Alaikum, meri dukaan ghar ke neeche hai aur bijli/gari dono kaam aati hain. Tax mein kitna kharcha claim karun? Rehnumai kar dein.",
    about=ito("20", "21", "22", "24", "67", "75", "77"),
    body=f"""
<h2 id="law">The Two Rules: Section 21(h) and Section 67</h2>
<p>Section 20(1) allows deductions for expenditure incurred "wholly and exclusively for the purposes of business". {law("21(h)")} then bars "any personal expenditures incurred by the person". Between these sits the common case: one bill that serves both. {law("67(1)")} deals with it:</p>
<p>It lists three cases: an expenditure relating to "(a) the derivation of more than one head of income"; to "(ab) derivation of income comprising of taxable income and any class of income to which sub-sections (4) and (5) of section 4 apply"; or to "(b) the derivation of income chargeable to tax under a head of income and to some other purpose". In each case the amount "shall be apportioned on any reasonable basis taking account of the relative nature and size of the activities to which the amount relates."</p>
<p>Clause (b) is the home-business clause: income under the business head, and "some other purpose" (family life). Clause (a) covers a sole proprietor who also has rental income and shares costs between the two, and clause (ab) covers costs shared between taxable income and income that section 4(4) and (5) tax separately, outside taxable income, such as income under a final tax regime. Section 67(2) lets the Board make rules on apportionment; where none apply to your case, the "reasonable basis" test governs.</p>

<h2 id="basis">Choosing a Reasonable Basis</h2>
<p>"Reasonable" means a measure linked to how the thing is actually used, applied consistently, and written down. Common bases:</p>
{table(["Shared cost", "Best basis", "Evidence to keep"], [
    ["Electricity, gas, water in a house with a shop", "Separate meter for the shop if possible; otherwise floor area, adjusted for heavy equipment", "Meter numbers, floor plan, list of equipment"],
    ["Car used for deliveries and family", "Business kilometres / total kilometres", "Monthly logbook: date, trip, km; fuel receipts"],
    ["Mobile phone and internet", "Itemised business share, or a fair fixed share", "Itemised bills, a note of the basis"],
    ["Repairs to a house with a ground floor shop", "Repairs to the shop portion: in full; whole-house repairs: floor area", "Contractor bills describing the work"],
    ["Domestic staff who also help in the shop", "Hours worked for the business", "Attendance note, payment record"],
    ["Laptop used for business and children's schooling", "Estimated hours of business use", "Short written note of the basis"],
])}
<p>A worked example: Imran runs a stationery shop on the ground floor of his house. The house is 2,400 sq ft; the shop and its store take 600 sq ft. There is one domestic meter. The year's electricity bills total Rs 360,000, and the shop runs lights, two fans and a photocopier for twelve hours a day. A floor-area split gives 25%, Rs 90,000; because the shop's equipment runs longer than household loads, he documents a 30% share, Rs 108,000, with an equipment list. The better long-term answer is a separate commercial meter, which also changes how income tax on the bill works under section 235.</p>

<h2 id="assets">Depreciation and Amortisation on Shared Assets</h2>
<p>The same principle runs through the asset rules. Under {law("22(3)")}, where a depreciable asset "is used in a tax year partly in deriving income from business chargeable to tax and partly for another use, the deduction allowed under this section for that year shall be restricted to the fair proportional part". Section 24(5) says the same for intangibles such as software.</p>
<p>Two technical points protect you later:</p>
<ul>
<li>Under section 22(6), the written-down value is computed "on the basis that the asset has been solely used" for business, so the personal share reduces the deduction, not the asset's tax base.</li>
<li>Under section 22(9), when you sell the asset, the written-down value is increased by the amount not allowed because of personal use, so you are not taxed on depreciation you never got.</li>
</ul>
<p>For a car, the business share of depreciation, fuel, maintenance and insurance follows the logbook percentage. See {a("/blogs/sole-proprietor-business-vehicle-tax-deduction-pakistan", "the business vehicle guide")} for the cost caps.</p>

<h2 id="move">Moving Assets Between Home and Business</h2>
<p>Section 75 treats a change of use as a transaction:</p>
<ul>
<li>{law("75(3)")}: "The application of a business asset to personal use shall be treated as a disposal of the asset by the owner of the asset at the time the asset is so applied." Section 77(3) values it at fair market value at that time. Taking the shop's laptop home for good, or turning the delivery van into the family car, is a sale at market value: any amount above written-down value is business income.</li>
<li>{law("75(6)")}: "The application of a personal asset to business use shall be treated as an acquisition of the asset by the owner at the time the asset is so applied." Bringing your own car or computer into the business starts its tax life in the business from that date.</li>
<li>Section 75(3A) treats a business asset that "is discarded or ceases to be used in business" as disposed of.</li>
</ul>
<p>The same applies to stock: goods from the shop used at home are a disposal at market value, covered in our {a("/blogs/sole-proprietor-closing-stock-valuation-pakistan", "closing stock guide")}.</p>

<h2 id="own">Your Own House as the Business Premises</h2>
<p>You cannot pay rent to yourself and deduct it: a sole proprietorship is not a separate person from you, so there is no rent payment. What you can claim for the business part of your own house is its share of running costs (utilities, repairs to that part, property tax on that part) and, for a building, depreciation on the cost of the structure attributable to the business portion, excluding land (section 22(13)(b)). Keep the house in your {a(X["ws"], "wealth statement")} once; it is your asset whether used for the shop or for the family.</p>
<p>If the shop is in a house owned by a family member and you pay them rent, that is a genuine expense; they declare it as property income, and you may have withholding duties under section 155 once you are a prescribed person.</p>
""",
    faqs=[
        ("Can I deduct my whole house electricity bill if my shop is on the ground floor?",
         "No. Section 67 requires the bill to be split on a reasonable basis, such as floor area adjusted for equipment, and section 21(h) bars the personal share. A separate commercial meter is the cleanest answer."),
        ("How do I claim a car used for business and family?",
         "Claim the business share of depreciation and running costs, using a logbook of business and total kilometres. Section 22(3) restricts depreciation to the fair proportional part."),
        ("Can I pay rent to myself for my own house used as an office?",
         "No. A sole proprietor and the business are the same person, so there is no rent to deduct. Claim the business share of running costs and depreciation on the building portion instead."),
        ("What if I take my shop's laptop home permanently?",
         "Section 75(3) treats it as a disposal at fair market value (section 77(3)). Any amount above written-down value is business income for that year."),
        ("Does FBR prescribe a fixed percentage for home business costs?",
         "Section 67(2) allows the Board to make apportionment rules. Where none apply, the test is a reasonable basis reflecting the relative nature and size of each use, documented and applied consistently."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-business-vehicle-tax-deduction-pakistan", "Business vehicle for a sole proprietor"), (X["exp"], "Deductible business expenses"),
             ("/blogs/sole-proprietor-commercial-electricity-bill-tax-section-235-pakistan", "Income tax on electricity bills"), (X["ws"], "Sole proprietor wealth statement")],
)

# ───────────────────────────── 12. SELLING THE BUSINESS ─────────────────────────────
SELL = post(
    slug="sole-proprietor-selling-business-assets-tax-pakistan",
    title="Selling Your Sole Proprietorship: Tax on Each Asset",
    h1="Selling Your Sole Proprietorship in Pakistan: How Stock, Equipment, Vehicles, Intangibles and Property Are Taxed on Sale",
    crumb="Selling the Business",
    description="Selling a sole proprietorship is a sale of its assets. How stock, equipment, vehicles, intangibles and property are taxed, and why the price must be split.",
    keywords="selling a sole proprietorship pakistan, tax on sale of business pakistan, sale of business assets fbr, section 22 disposal gain, section 77 consideration fair market value, closing business tax pakistan",
    read="11 min read",
    banner="There are no shares in a sole proprietorship. Selling it means selling each asset, and each asset has its own tax rule.",
    tldr=("A sole proprietorship has no separate legal identity, so selling it means selling its assets one by one, even if the buyer pays one "
          "price. Under section 77(5) of the Income Tax Ordinance, a single price for several assets is split by their fair market values. "
          "Stock sold is ordinary business income. For equipment, furniture and vehicles, the amount above written-down value is business "
          "income under section 22(8) and a shortfall is deductible. Intangibles follow section 24(8). Section 77(1) uses the higher of the "
          "price and fair market value. A shop building is limited to recapture up to cost; land and gains above cost fall under the property "
          "rules, with section 236C advance tax. Assets you keep for personal use are treated as disposed of at market value."),
    lead=("A shop owner retiring after thirty years, a young entrepreneur selling a café to move abroad, a trader handing a running wholesale "
          "business to a rival: in each case the buyer thinks of buying a business and the seller of receiving a lump sum. The Income Tax "
          "Ordinance sees a bundle of assets changing hands. How you split the price decides how much tax you pay. This guide goes asset by "
          "asset, with a worked example."),
    answers={
        "nature": "It is an asset sale; a single price is split among the assets by fair market value under section 77(5).",
        "stock": "Stock sold with the business is part of business income for the year, like any other sale.",
        "equip": "For depreciable assets, the price above written-down value is business income; below it, the shortfall is deductible.",
        "property": "A building's recapture is limited to cost; land and gains above cost follow the property rules and section 236C.",
        "after": "File the final return with a closing balance sheet, then close the business on IRIS.",
    },
    svc=svc("Sell Your Business Without Surprises",
            "We value each asset, structure the price split before you sign, compute the tax on each part, and file the final return and closure.",
            ["Asset-by-asset schedule with written-down values",
             "Price allocation by fair market value for the sale agreement",
             "Tax computation for stock, equipment, vehicles, intangibles and property",
             "Final return and wealth statement showing the proceeds",
             "Closure of the business on IRIS"],
            ["An unallocated price is split by FBR on fair market values, not your figures",
             "Selling below market value to a relative is taxed at market value",
             "Proceeds missing from the wealth statement create unexplained assets later"],
            "Planning to sell?", "Plan my business sale"),
    cta_p="Send the draft deal terms and your last balance sheet; we split the price and estimate the tax before you sign.",
    wa_text="Assalam o Alaikum, main apna business bechna chahta hoon. Is par tax kaise lagega? Rehnumai kar dein.",
    about=ito("22", "24", "35", "75", "77", "78", "236C"),
    body=f"""
<h2 id="nature">What You Are Actually Selling</h2>
<p>A sole proprietorship is you, trading under a name. It has no shares and no separate existence, so there is nothing to sell except what the business owns: stock, equipment, furniture, vehicles, intangibles such as software or a franchise, perhaps the premises, and the goodwill of the name and customers. Each is an "asset" that you dispose of under {law("75(1)")}: a person disposes of an asset "at the time the person parts with the ownership of the asset, including when the asset is (a) sold, exchanged, transferred or distributed".</p>
<p>Deals are usually struck at one price. {law("77(5)")} then applies: "Where two or more assets are disposed of by a person in a single transaction and the consideration received for each asset is not specified, the total consideration received by the person shall be apportioned among the assets disposed of in proportion to their respective fair market values". Put the split in the sale agreement, supported by valuations, rather than leave it to be decided later.</p>
<p>And {law("77(1)")} sets the floor: consideration is "the total amount received by the person for the asset or the fair market value thereof, whichever is the higher". Selling cheaply does not reduce the tax. Between relatives and other associates, section 78 also deems fair market value for both sides.</p>

<h2 id="stock">Stock: Ordinary Business Income</h2>
<p>Stock sold with the business is a sale of stock-in-trade. The price allocated to it is part of your sales for the final year, and its cost comes off through the section 35 formula. If you agree Rs 4.5 million for stock that cost Rs 4 million, Rs 500,000 is profit in that year's business income.</p>
<p>Stock you do not sell and take home is a disposal at market value under sections 75(3) and 77(3), not a free withdrawal.</p>

<h2 id="equip">Equipment, Furniture and Vehicles: Section 22(8)</h2>
<p>{law("22(8)")}: in the year you dispose of a depreciable asset, no depreciation is allowed for that year, and "(a) if the consideration received exceeds the written down value of the asset at the time of disposal, the excess shall be chargeable to tax in that year under the head 'Income from Business'; or (b) if the consideration received is less than the written down value ... the difference shall be allowed as a deduction".</p>
<p>Two refinements matter:</p>
<ul>
<li><strong>Passenger vehicles:</strong> where the vehicle's cost was capped at Rs 7.5 million under section 22(13)(a), section 22(10) scales the sale price down in the same proportion before comparing it with written-down value.</li>
<li><strong>Personal use:</strong> where depreciation was restricted for personal use, section 22(9) increases the written-down value by the amount disallowed.</li>
</ul>
<p>Vehicle transfers also carry their own advance tax at the excise office under section 231B; see our {a(X["car"], "vehicle tax guide")}.</p>

<h2 id="intang">Intangibles and Goodwill</h2>
<p>Software licences, franchise rights and trade marks you sell are intangibles under section 24. {law("24(8)")} follows the same pattern as section 22(8): an amount above written-down value is business income, a shortfall is deductible. A franchise usually cannot be sold without the franchisor's consent; if it lapses instead, its unamortised balance is deductible.</p>
<p>Goodwill is harder. Section 24(11) says an intangible does not include "self-generated goodwill", so the goodwill you built was never amortised and has no written-down value in your tax records. How the part of the price paid for it is taxed depends on how the sale is structured and documented. We work this out on the facts before the agreement is signed, rather than after.</p>

<h2 id="property">Premises: Building and Land</h2>
<p>If the shop or factory belongs to you and goes with the business, split its price between land and building. Land was never depreciable. For the building, {law("22(13)(d)")} provides that "where the consideration received on the disposal of immovable property exceeds the cost of the property, the consideration received shall be treated as the cost of the property", so the business-income recapture is limited to the depreciation claimed. The gain above cost, and the land, fall under the capital gains rules for immovable property. The registering authority collects advance tax under section 236C from the seller and 236K from the buyer; current rates are in our {a(X["ptt"], "property transfer tax guide")}.</p>

<h2 id="example">Worked Example</h2>
<p>Naveed sells his hardware shop's business (he rents the premises) for Rs 9,000,000 in March 2027. The agreement splits the price:</p>
{table(["Asset", "Price (Rs)", "Tax base (Rs)", "Business income (Rs)"], [
    ["Stock", "4,500,000", "Cost 4,000,000", "500,000"],
    ["Racks, counters, fittings", "800,000", "WDV 600,000", "200,000"],
    ["Delivery van", "1,500,000", "WDV 1,200,000", "300,000"],
    ["POS software licence (transferable)", "0", "WDV 80,000", "Deduction 80,000"],
    ["Name, customer list and goodwill", "2,200,000", "No tax base", "Depends on structure"],
    ["Total", "9,000,000", "", ""],
])}
<p>The first four lines give net business income of Rs 920,000 on disposal, added to his trading result for tax year 2027. The goodwill line is the one to plan.</p>

<h2 id="after">After the Sale</h2>
<ol>
<li>Prepare closing accounts to the sale date and file the return for that tax year, including the disposal results.</li>
<li>Show the sale proceeds in your {a(X["ws"], "wealth statement")}: the business assets go out, cash or the buyer's receivable comes in.</li>
<li>Close or remove the business from your NTN on IRIS; see {a(X["close"], "closing a sole proprietorship")}. Your NTN itself stays, because it is your CNIC.</li>
<li>Settle withholding statements for the final months if you were a withholding agent, and deregister from sales tax or PRA/SRB/KPRA where registered.</li>
</ol>
""",
    faqs=[
        ("How is the sale of a sole proprietorship taxed in Pakistan?",
         "As a sale of each asset. Stock is business income, depreciable assets give business income or a deduction against written-down value under section 22(8), intangibles under section 24(8), and property under the property rules."),
        ("We agreed one lump-sum price. How is it split?",
         "Under section 77(5), a single price for several assets is apportioned by their fair market values. Agree and document the split in the sale agreement."),
        ("Can I sell the business to my brother cheaply to save tax?",
         "No. Section 77(1) takes the higher of the price and fair market value, and section 78 deems fair market value for both sides in non-arm's length transactions."),
        ("Is the gain on my shop building business income?",
         "Only up to the depreciation claimed: section 22(13)(d) treats sale proceeds above cost as cost. Land and gains above cost fall under the capital gains rules for immovable property, with section 236C advance tax."),
        ("Do I need to cancel my NTN after selling?",
         "No. For an individual the NTN is the CNIC. Remove the business from your profile and file the return for the year of sale."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["close"], "Closing a sole proprietorship"), (X["ptt"], "Property transfer tax 236C and 236K"),
             ("/blogs/sole-proprietor-transfer-business-to-children-pakistan", "Passing the business to your children"), (X["conv"], "Converting to a private limited company")],
)
