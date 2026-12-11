"""Posts 9-10: FBR property valuation tables (s.68 hub); converting a sole proprietorship into a private limited company."""
from bd_common import *

# 9 ---------------------------------------------------------------- valuation hub
VAL = post(
    slug=SL["val"],
    title="FBR Property Valuation Table 2026: Find Your FBR Value",
    h1="FBR Property Valuation Tables 2026: How to Find the FBR Value of Your Property and Where It Changes Your Tax",
    crumb="FBR Property Valuation Tables",
    description="How to read FBR's s.68 valuation tables for Lahore, Karachi, Rawalpindi and Peshawar, with real rows, and how the FBR value sets 236K, 236C and CGT.",
    keywords="fbr property valuation 2026, fbr rate list 2026, fbr value of property, fbr valuation table lahore, fbr valuation karachi, section 68 fair market value, fbr property rates",
    read="14 min read",
    banner="The FBR value is a floor, not an estimate: for 236K, 236C, capital gains and section 111 the value used cannot be lower than it.",
    tldr=("Section 68(4) of the Income Tax Ordinance lets FBR notify the fair market value of immovable property area by area. Where no notification "
          "covers an area, section 68(5) uses the value fixed for stamp duty by the District Officer (Revenue) or provincial authority. Under section "
          "68(6), the value used for capital gains (component A of section 37(2)), for 236C (consideration received), for 236K (value of the property) "
          "and for section 111 cannot be less than that fair market value; if an auction price differs, the higher applies. FBR's current tables are "
          "S.R.O. 1722(I)/2024 for Lahore, 1724(I)/2024 for Karachi, 1728(I)/2024 for Rawalpindi and 1710(I)/2024 for Peshawar, later amended in part."),
    lead=("Every property buyer and seller in Pakistan meets the FBR value, usually at the registrar's counter, often as a surprise. The tables are "
          "long PDFs with thousands of rows, different units in different cities, and amendments in separate notifications. This guide explains the "
          "law that gives the tables their force, shows how each city's table is laid out with real rows from the official PDFs, and works through "
          "what the value does to your tax."),
    answers={
        "law": "Section 68: the Board may notify area-wise values (68(4)); otherwise the stamp duty value applies (68(5)); taxes use at least that value (68(6)).",
        "tables": "Lahore S.R.O. 1722(I)/2024, Karachi 1724(I)/2024, Rawalpindi 1728(I)/2024, Peshawar 1710(I)/2024, each with later partial amendments.",
        "read": "Find the town and area or road, then the column for residential or commercial land, and multiply by your area in the table's unit.",
        "tax": "236K on the buyer and 236C on the seller are computed on at least the FBR value, and so are capital gains and section 111 valuations.",
        "none": "Section 68(5) applies the value fixed for stamp duty by the District Officer (Revenue) or the provincial authority.",
    },
    svc=svc("Property Tax Worked Out Before You Sign",
            "We find the right FBR row for your property, compute 236K, 236C and any capital gains on the correct value, and record the purchase in your wealth statement.",
            ["Identification of the correct row and column in FBR's table",
             "236K and 236C computed for ATL and non-ATL status",
             "Capital gains position on sale, using the holding period and purchase date",
             "Wealth statement entry for the property, with source of funds",
             "Return filed before registration where ATL status changes the tax"],
            ["Using a neighbouring road's row or the wrong column changes the tax",
             "Declaring a price below the FBR value does not lower the tax base",
             "Buying while off the ATL multiplies 236K"],
            "Buying or selling property and need the FBR value checked?", "Check my property's FBR value",
            fee="Wealth statement Rs 2,000 (published on our pricing page); property tax computation at a fixed fee confirmed before work starts."),
    cta_p="Send the property address, size and whether you are on the ATL; we return the FBR row and the tax at each step.",
    wa_text="Assalam o Alaikum, mujhe apni property ki FBR value aur 236K/236C tax check karwana hai.",
    category="Tax Guides", icon="🏠",
    about=ito("37", "68", "111", "236C", "236K"),
    body=f"""
<h2 id="law">The Law Behind the FBR Value: Section 68</h2>
<p>Section 68(1) defines fair market value as "the price which the property … would ordinarily fetch on sale or supply in the open market" at that time. For land and buildings the Ordinance does not leave that to argument. Three sub-sections fix it:</p>
{table(["Sub-section", "What it does"], [
    ["68(4)", "The Board may, from time to time, by notification in the official Gazette, determine the fair market value of immovable property of the areas specified"],
    ["68(5)", "Where the Board has not notified a value for an area, the fair market value is the value fixed by the District Officer (Revenue) or the provincial or other authority for stamp duty"],
    ["68(6)", "For component A of the capital gains formula in section 37(2), 'consideration received' under 236C (Division X), 'value of immovable property' under 236K (Division XVIII) and valuation for section 111, the value cannot be less than the fair market value under 68(4) or (5)"],
])}
<p>Two Explanations finish the picture: the notified value applies for the Ordinance only, not for other laws; and where it differs from an auction price, the higher of the two applies. Section 68(3), which lets the Commissioner determine a price that is not ordinarily ascertainable, expressly excludes immovable property.</p>

<h2 id="tables">FBR's Current Tables for the Four Largest Cities</h2>
{table(["City", "Notification", "Unit", "Later changes we have read"], [
    [a(S_LHR[1], "Lahore"), "S.R.O. 1722(I)/2024", "Rupees per marla, residential and commercial", "Rows 1330-1363 (DHA Phases VI-XIII) amended by S.R.O. 876(I)/2026"],
    [a(S_KHI[1], "Karachi"), "S.R.O. 1724(I)/2024", "Rupees per square foot, seven columns", a(S_144[1], "Notes added by S.R.O. 144(I)/2025")],
    [a(S_RWP[1], "Rawalpindi"), "S.R.O. 1728(I)/2024", "Rupees per square foot, separate commercial and residential rows", a(S_877[1], "DHA rows 5768-5781 substituted by S.R.O. 877(I)/2026")],
    [a(S_PSH[1], "Peshawar"), "S.R.O. 1710(I)/2024", "Rupees per marla, commercial and residential", "None found"],
])}
<p>FBR has notified tables for other cities as well; we quote here only the four we have read row by row. For the Lahore DHA rows amended in 2026 we do not quote figures: the amending text and its table point to different columns, so check the latest FBR notification for those phases. When we checked FBR's valuation page on 29 November 2026, no table for Islamabad Capital Territory sectors was listed; for an area with no Board notification, section 68(5) points to the stamp duty value.</p>

<h2 id="read">How to Read Each Table, With Real Rows</h2>
<h3>Lahore (per marla)</h3>
<p>The Lahore table is arranged by town, then by area, scheme or road, with a residential and a commercial value per marla. Main roads often have their own row, higher than the scheme behind them.</p>
{table(["S.No.", "Town / area", "Residential, per marla", "Commercial, per marla"], [
    ["73", "Allama Iqbal Town / Johar Town", "Rs 1,570,600", "Rs 3,114,800"],
    ["74", "Allama Iqbal Town / Johar Town Main Roads", "Rs 1,930,600", "Rs 4,039,800"],
    ["598", "Gulberg Town / Gulberg I, II, III, IV and V", "Rs 2,464,400", "Rs 5,850,300"],
    ["597", "Gulberg Town / Gulberg Hali Road", "Rs 3,069,400", "Rs 6,725,300"],
])}
<h3>Karachi (per square foot)</h3>
<p>Karachi's table gives seven values per area: residential open plot, residential built-up, commercial open plot, commercial built-up, flats, industrial open plot and industrial built-up. The first three for two areas:</p>
{table(["S.No.", "Area", "Residential open plot", "Residential built-up", "Commercial open plot"], [
    ["86", "Gulshan-e-Iqbal Block 1, 2, 3", "Rs 8,200", "Rs 10,200", "Rs 20,000"],
    ["171", "North Nazimabad (Block B and F)", "Rs 5,000", "Rs 7,000", "Rs 14,000"],
])}
<h3>Rawalpindi (per square foot)</h3>
<p>Rawalpindi lists commercial and residential values as separate serial numbers for each locality.</p>
{table(["Locality", "Commercial (S.No.)", "Residential (S.No.)"], [
    ["Satellite Town (A, E and F Block), off road", "Rs 17,672.7 (6666)", "Rs 9,499.0 (6668)"],
    ["Bahria Town Phase-VII", "Rs 16,758.8 (5758)", "Rs 3,966.9 (5759)"],
])}
<h3>Peshawar (per marla)</h3>
<p>Peshawar Cantt, S.No. 314: commercial Rs 4,815,000 and residential Rs 2,311,200 per marla.</p>

<h2 id="steps">Finding Your Row in Five Steps</h2>
<ol>
<li>Open the notification for your city from the table above and search for your town, scheme or road name; spellings vary, so try short forms.</li>
<li>If your plot faces a main road with its own row, that row normally applies rather than the scheme's general row.</li>
<li>Pick the column for the property's use: residential or commercial, open plot or built-up (Karachi), and the right serial number (Rawalpindi).</li>
<li>Multiply by your area in the table's unit: marlas in Lahore and Peshawar, square feet in Karachi and Rawalpindi.</li>
<li>Check for later notifications amending your row before relying on the figure.</li>
</ol>

<h2 id="tax">What the FBR Value Does to Your Tax</h2>
<p>Take a 10-marla residential plot in Johar Town, Lahore (S.No. 73). FBR value: 10 × Rs 1,570,600 = <strong>Rs 15,706,000</strong>. Suppose the agreed price is Rs 15,000,000.</p>
{table(["Tax", "Base under s.68(6)", "On the ATL", "Not on the ATL"], [
    ["236K, buyer", "Rs 15,706,000 (FBR value, higher than price)", "1.25% = Rs 196,325", "10.5% = Rs 1,649,130"],
    ["236C, seller", "Rs 15,706,000 (consideration cannot be less than FBR value)", "2.75% = Rs 431,915", "11.5% = Rs 1,806,190"],
])}
<p>Declaring Rs 15,000,000 does not reduce either tax, because section 68(6) sets the FBR value as the minimum base. Had the price been Rs 17,000,000, the tax would be on the higher actual figure. For a non-ATL buyer, the 236K rate rises to 14.5% above Rs 50 million and 18.5% above Rs 100 million. Our {a(X["ptt"], "236C and 236K guide")} covers the rates in detail.</p>
<p>The same floor applies on capital gains: component A, the consideration on disposal, cannot be less than the FBR value. For property bought from 1 July 2024 the gain is taxed at 15% for persons on the ATL; older purchases follow the holding-period rules in our {a(X["cgt"], "capital gains guide")}. And section 111 uses at least the FBR value when FBR asks you to explain the source of an investment in property.</p>

<h2 id="none">When No Table Covers the Area</h2>
<p>Section 68(5) applies: the value fixed by the District Officer (Revenue) or the provincial or other authority for stamp duty is the fair market value. Ask the sub-registrar's office for the stamp duty value applicable to the property on the date of registration, and keep a copy with your file. Our {a(X["stamp"], "property registration tax guide")} explains the provincial charges that sit alongside FBR's taxes.</p>

<h2 id="mistakes">Common Mistakes</h2>
<ul>
<li>Using the scheme's general row for a plot that faces a main road with its own, higher row.</li>
<li>Applying a residential value to a plot used commercially, or the reverse.</li>
<li>Mixing units: a Karachi value per square foot multiplied by square yards.</li>
<li>Relying on an old table after an amending notification for that row.</li>
<li>Recording the property in the wealth statement at a figure the source of funds cannot support.</li>
</ul>
""",
    faqs=[
        ("How do I find the FBR value of my property?",
         "Open FBR's valuation notification for your city, find your town, scheme or road, take the residential or commercial value in the table's unit, and multiply by your area."),
        ("Is 236K charged on the FBR value or the price?",
         "On the value of the property, which under section 68(6) cannot be less than the FBR fair market value; if the price is higher, the higher figure is used."),
        ("Is 236C charged on the sale price?",
         "On the consideration received, which section 68(6) says cannot be less than the FBR fair market value."),
        ("What if my area is not in FBR's table?",
         "Section 68(5) applies the value fixed for stamp duty by the District Officer (Revenue) or the provincial or other authority."),
        ("Does the FBR value apply to capital gains tax?",
         "Yes. Component A of the capital gains formula in section 37(2) cannot be less than the fair market value under section 68(4) or (5)."),
        ("Which notifications are current for Lahore and Karachi?",
         "Lahore S.R.O. 1722(I)/2024 (DHA rows 1330-1363 amended by S.R.O. 876(I)/2026) and Karachi S.R.O. 1724(I)/2024 (notes added by S.R.O. 144(I)/2025)."),
    ],
    sources=[S_ITO, S_LHR, S_KHI, S_144, S_RWP, S_877, S_PSH],
    related=[(X["ptt"], "236C and 236K rates"), (X["cgt"], "Capital gains tax"), (X["ptax"], "Property tax in Pakistan"), (X["ovprop"], "Overseas property tax")],
)

# 10 ---------------------------------------------------------------- sole proprietorship to private limited
CONV = post(
    slug=SL["conv"],
    title="Convert Sole Proprietorship to Private Limited: Tax Steps",
    h1="Converting a Sole Proprietorship to a Private Limited Company in Pakistan: Tax Consequences, Steps and Timing",
    crumb="Sole Proprietorship to Pvt Ltd",
    description="Moving your business into a Pvt Ltd? The ITO treats the transfer of assets as a disposal at not less than market value. Steps, taxes and timing.",
    keywords="convert sole proprietorship to private limited, sole proprietorship to pvt ltd pakistan, transfer business to company pakistan tax, sole proprietor to company fbr, business conversion secp",
    read="14 min read",
    banner="The Ordinance has no rollover relief for a sole proprietor moving assets into a company: the transfer is a disposal. Plan which assets move.",
    tldr=("Pakistani law has no single 'conversion' of a sole proprietorship into a company. You incorporate a new private limited company with SECP, "
          "and the company is a separate person under section 80 of the Income Tax Ordinance. Business assets that you transfer to it are "
          "disposed of under section 75(1), and section 77(1) values the consideration at the amount received or the fair market value, whichever "
          "is higher. Section 79 lists the transfers on which no gain arises, and a sole proprietor's transfer to a company is not among them. The "
          "company must file its own return every year (section 114(1)(a)) and is a withholding agent (section 153(7)); you remain an individual "
          "taxpayer."),
    lead=("Owners usually move to a company for limited liability, bank and customer requirements, or investment. The legal step is easy: register a "
          "company. The tax step is where mistakes are made: stock, vehicles, machinery and property move from you to a new person, and FBR sees "
          "each as a sale. This guide sets out what the Ordinance says, which assets to move and how, and the order of steps that keeps both your "
          "personal file and the company's clean."),
    answers={
        "law": "You incorporate a new company; the ITO treats it as a separate person, and moving assets to it is a disposal by you.",
        "tax": "Each asset transferred is disposed of at the higher of the price and fair market value, so gains on it are taxable to you.",
        "assets": "Move only what the company needs; stock and receivables can be run down, and property can be leased rather than sold.",
        "after": "The company files every year, deducts withholding tax as a prescribed person, and its directors can be liable under section 139.",
        "steps": "Incorporate, get the company NTN, open its bank account, transfer chosen assets on paper, then wind down the proprietorship in your NTN.",
    },
    svc=svc("Move Your Business Into a Company, Cleanly",
            "We incorporate the company, plan which assets move and at what value, and close the proprietorship in your own tax file without loose ends.",
            ["Private limited or single member company registration with SECP",
             "Company NTN and the bank account letter",
             "Asset transfer plan: what moves, at what value, with written agreements",
             "Final sole proprietor return showing the disposal and the wind-down",
             "Company's first-year withholding and return calendar"],
            ["Transferring assets without a written value invites an FBR fair market value",
             "Leaving the business in your NTN after the company starts can double report income",
             "The company becomes a withholding agent from day one"],
            "Planning to move your business into a Pvt Ltd?", "Plan my company conversion",
            fee="Pvt Ltd registration from Rs 15,000 (SECP, NTN, MOA/AOA and bank account) and sole proprietor return Rs 5,000, both on our pricing page."),
    cta_p="Send a line on your business, its main assets and annual turnover; we reply with a step plan and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe apni sole proprietorship ko private limited company mein convert karna hai. Plan aur fee bata dein.",
    category="Sole Proprietorship", icon="🏢",
    about=ito("75", "77", "79", "80", "114", "139", "153"),
    body=f"""
<h2 id="law">What "Conversion" Means in Law</h2>
<p>A sole proprietorship is not a separate legal person; it is you, trading under a name and your NTN. A private limited company is created by incorporation with the {a(S_SECP[1], "Securities and Exchange Commission of Pakistan")} under the Companies Act 2017. Section 80(1)(b) of the Income Tax Ordinance treats a company as a person in its own right, separate from its shareholders. So there is no legal transformation of the proprietorship. You form a new person and move the business across: assets, contracts, employees and customers. Each of those moves has consequences, and the tax ones are governed by the Ordinance's rules on disposal.</p>

<h2 id="tax">The Tax Rule: Transfer Is a Disposal</h2>
<p>Section 75(1): a person who holds an asset is treated as having disposed of it "at the time the person parts with the ownership of the asset, including when the asset is … sold, exchanged, transferred or distributed." Transferring your shop's machinery, vehicles, stock or property to the company is a transfer of ownership to another person.</p>
<p>Section 77(1) then fixes the value: "the total amount received by the person for the asset or the fair market value thereof, whichever is the higher," including the fair market value of consideration received in kind. If the company pays you in shares rather than cash, the shares are consideration in kind valued at fair market value. For land and buildings, section 68(6) adds that the value for capital gains cannot be less than {a(B["val"], "FBR's notified value")}.</p>
<p>Section 79 lists the cases where no gain or loss arises on a disposal: transfers between spouses under an agreement to live apart, transmission on death, a gift to a relative, compulsory acquisition where the proceeds are reinvested in a like asset within a year, a company's distribution to shareholders on liquidation, and an AOP's distribution to members on dissolution. A sole proprietor's transfer of business assets to a company is not in that list. There is no rollover relief.</p>

<h2 id="assets">Asset by Asset: What Moving It Means</h2>
{table(["Asset", "If transferred to the company", "Alternative"], [
    ["Stock in trade", "Sale of stock: the transfer value is part of your business income for the year", "Sell down existing stock in the proprietorship; the company buys fresh stock"],
    ["Machinery, equipment, vehicles", "Disposal of depreciable assets at the higher of price and fair market value", "Transfer at a documented market value, or keep and rent to the company"],
    ["Land and buildings", "Disposal at not less than FBR value; 236C on you as seller, 236K on the company as buyer, capital gains on you", "Keep the property personally and lease it to the company under a written lease"],
    ["Receivables", "Collect them in the proprietorship; assigning them is a transfer", "Let them run off before closing"],
    ["Trade name and goodwill", "A transfer for value is a disposal of an intangible", "Licence the name, or let the company adopt it without consideration where appropriate"],
])}
<p>The cleanest conversions move the least. Many owners keep property in their own names and lease it to the company; that turns the property into a source of rent income for the owner rather than a taxable disposal, with the lease and rent fully documented.</p>

<h2 id="after">What Changes Once the Company Trades</h2>
<ul>
<li><strong>Return every year.</strong> Section 114(1)(a) requires every company to file, whatever its income. See our {a(X["coret"], "company return guide")}.</li>
<li><strong>Withholding agent from day one.</strong> Section 153(7) lists a company as a prescribed person. An individual becomes one only at Rs 100 million turnover. The company must deduct tax on payments for goods, services and contracts and file withholding statements.</li>
<li><strong>Different withholding on its receipts.</strong> Under section 153(1), tax deducted from payments for goods is 5% for a company against 5.5% for others, and for contracts 7.5% against 8%.</li>
<li><strong>Minimum tax.</strong> Section 113 applies to resident companies whatever their turnover; for individuals it applies only from Rs 100 million turnover.</li>
<li><strong>Personal liability is not zero.</strong> Under section 139, if a private company's tax cannot be recovered from it, non-employed directors and shareholders with 10% or more of paid-up capital are jointly and severally liable.</li>
<li><strong>Your own file continues.</strong> You remain an individual taxpayer: dividends and salary from the company, rent if you lease property to it, and your {a(X["ws"], "wealth statement")}, which now shows shares in the company instead of business assets.</li>
</ul>

<h2 id="steps">The Order of Steps</h2>
<ol>
<li><strong>Decide the structure.</strong> One owner can use a {a(X["smc"], "single member company")}; two or more use a private limited company.</li>
<li><strong>Incorporate with SECP</strong> and obtain the certificate of incorporation.</li>
<li><strong>Register the company for NTN</strong> on IRIS and open its bank account.</li>
<li><strong>Plan the transfer.</strong> List what moves, at what value, by written agreement dated the day of transfer; keep valuation evidence for vehicles, machinery and any property.</li>
<li><strong>Move contracts and registrations.</strong> Customers, suppliers, sales tax and any DNFBP registration are the company's own; the company is a new person and needs its own.</li>
<li><strong>Wind down the proprietorship</strong>: collect receivables, stop invoicing in your name, and remove the business from your NTN; our {a(X["close"], "closing a sole proprietorship guide")} covers the IRIS steps.</li>
<li><strong>File your final sole proprietor return</strong> showing the business up to the transfer date and the disposals, and the company's first return for its first tax year.</li>
</ol>

<h2 id="timing">Timing: Pick a Clean Cut-Off</h2>
<p>Changing at the start of a tax year (1 July) is simplest: one full year in the proprietorship's books, then the company. A mid-year change is fine but needs a dated cut-off for stock, receivables and fixed assets, and two sets of records for that year. Avoid an overlap where invoices go out under both names; it creates income that looks duplicated in FBR's data and invites a {a(B["n120"], "completeness")} or audit query.</p>

<h2 id="example">Worked Example</h2>
<p>Hamza runs a Lahore printing business as a sole proprietor with Rs 60 million turnover. He incorporates a single member company in June and plans the switch for 1 July. Stock on hand is sold through the proprietorship in June. Two printing machines move to the company at their documented market value, which he reports as disposals in his final return. The building stays in his name and is leased to the company under a written lease, so no 236C, 236K or capital gain arises on it. From 1 July the company invoices customers, deducts withholding tax on its payments as a prescribed person, and files its own return; Hamza files his own return showing the rent and his shares in the company.</p>
""",
    faqs=[
        ("Can a sole proprietorship be converted into a private limited company?",
         "Not directly. You incorporate a new company with SECP and transfer the business to it; for tax purposes the company is a separate person under section 80."),
        ("Is transferring business assets to my company taxable?",
         "Yes. Section 75(1) treats the transfer as a disposal, and section 77(1) values it at the higher of the amount received or fair market value."),
        ("Is there rollover relief when moving assets to a company?",
         "No. Section 79 lists the disposals on which no gain or loss arises, and a sole proprietor's transfer of assets to a company is not among them."),
        ("Does the company need its own NTN?",
         "Yes. It is a separate person and must file a return every year under section 114(1)(a)."),
        ("Will my company have to deduct withholding tax?",
         "Yes. Section 153(7) makes every company a prescribed person; an individual becomes one only with turnover of Rs 100 million or more."),
        ("Can I keep my property and lease it to the company?",
         "Yes. Keeping property in your name and leasing it under a written lease avoids a disposal; you then declare the rent as your income."),
    ],
    sources=[S_ITO, S_SECP, S_IRIS],
    related=[(X["co"], "Company registration in Pakistan"), (X["smc"], "Single member company"), (X["close"], "Closing a sole proprietorship"), (X["sole"], "Sole proprietor guide")],
)
