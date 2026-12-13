from cs_common import *  # noqa: F401,F403
from cs_common import a, table, post, svc, ito, X, S_ITO, S_IRIS, S_RTO, S_1497, S_PBS_S, S_SRB, S_KHI, S_144, S_HYD, S_VALIDX

# ───────────────────────────── KARACHI ─────────────────────────────
KHI = post(
    slug="sole-proprietorship-registration-karachi",
    title="Sole Proprietorship Registration in Karachi 2026: NTN & SRB",
    h1="Sole Proprietorship Registration in Karachi 2026: NTN, SRB, Shop Premises and the Karachi Tax Offices",
    crumb="Sole Proprietorship Karachi",
    description="Start a sole proprietorship in Karachi: NTN on IRIS, when SRB applies, FBR values for shops in Saddar, Jodia Bazar, SITE and Korangi, and RTO-I or RTO-II.",
    keywords="sole proprietorship registration karachi, sole proprietorship karachi, business ntn karachi, register business in karachi, srb registration karachi, rto karachi sole proprietor",
    read="12 min read",
    banner="Karachi has two Regional Tax Offices and a separate authority for services (SRB). Register with FBR first, then decide on SRB.",
    tldr=("A sole proprietorship in Karachi is registered with FBR, not with a Karachi office. You apply on IRIS under section 181 of the "
          "Income Tax Ordinance with your CNIC (which section 181(4) makes your NTN), add the business name, address and activity, and FBR "
          "places your file with a Karachi tax office: RTO-I on Shahra-e-Kamal Ataturk or RTO-II in Gulistan-e-Jauhar. Sales tax on services "
          "in Sindh is collected by the Sindh Revenue Board, a separate registration that only service businesses need. Online sellers must "
          "register before a marketplace or courier may carry their orders (section 181(1A)). Once you hold an NTN, section 114(1)(b)(vii) "
          "requires a return every year."),
    lead=("Karachi is home to more than twenty million people across seven districts (Census 2023), and a large share of its small "
          "businesses are run by one owner. This guide covers what registration involves in Karachi specifically: which tax office holds your "
          "file, how FBR values the shop you buy or rent in the city's main trading areas, when SRB comes in, and what an online seller must "
          "do before the first parcel leaves."),
    answers={
        "what": "In Karachi, a sole proprietorship is you plus a business name on your own FBR registration; no separate company law step is needed.",
        "office": "FBR places your file with RTO-I or RTO-II Karachi; you deal with either online through IRIS.",
        "srb": "Only if you provide a service taxable in Sindh; traders in goods deal with FBR for sales tax instead.",
        "premises": "FBR's Karachi table (S.R.O. 1724(I)/2024) values commercial built-up space per square foot, from Rs 6,250 to Rs 12,000 in the areas below.",
        "online": "Section 181(1A) bars marketplaces and couriers from serving unregistered vendors, so register before you list.",
        "steps": "IRIS registration with CNIC, business details added, bank account in the business name, then SRB or DNFBP only if your activity needs it.",
    },
    svc=svc("Register Your Karachi Business With Us",
            "We register your sole proprietorship on IRIS from your documents, so you do not have to visit RTO-I or RTO-II, and we tell you plainly whether SRB or DNFBP registration applies to your trade.",
            ["NTN with your business name, Karachi address and correct activity code",
             "Bank account letter for the business account",
             "Check of whether your service is taxable in Sindh and SRB registration if it is",
             "DNFBP registration for real estate agents and precious metal and stone dealers",
             "Your first-year return, wealth statement and record-keeping plan"],
            ["A wrong activity code leads to the wrong withholding and audit questions later",
             "An unregistered online seller cannot be carried by marketplaces or couriers",
             "Starting a taxable service without SRB registration builds back-tax exposure"],
            "Starting a business in Karachi?", "Register my Karachi business"),
    cta_p="Send your CNIC, business name, shop or office address in Karachi and a line about what you sell; we reply with the steps and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Karachi mein sole proprietorship register karwani hai. Process aur fee bata dein.",
    about=ito("114", "155", "181"),
    body=f"""
<h2 id="what">What You Are Registering in Karachi</h2>
<p>A sole proprietorship is not a separate legal person. It is you, trading under a name, and the business income is your income. There is no incorporation step with the {a("https://www.secp.gov.pk/", "SECP")} unless you choose a company instead (see our {a(X["secpvs"], "SECP versus sole proprietorship comparison")}). What creates the business for tax purposes is your FBR registration under section 181 of the {a(S_ITO[1], "Income Tax Ordinance")}: section 181(1) requires every taxpayer to apply "in the prescribed form and in the prescribed manner", and section 181(4) makes the CNIC of an individual his or her National Tax Number.</p>
<p>The same NTN carries your salary, rent or other income too. The business is added to it as a business profile with its own name, address and activity, which is why one person can run a shop in Saddar and still file one return. Our {a(X["addbiz"], "guide to adding a business to an existing NTN")} shows the IRIS screens.</p>

<h2 id="office">RTO-I or RTO-II: Which Karachi Office Holds Your File</h2>
<p>FBR's {a(S_RTO[1], "field office directory")} lists two Regional Tax Offices for the city, plus a Corporate and a Large Taxpayers' Office that deal with companies and large cases:</p>
{table(["Office", "Address (FBR)", "Phone (FBR)"], [
    ["Regional Tax Office-I, Karachi", "6th Floor, Income Tax Building, Shahra-e-Kamal Ataturk", "021-99218658"],
    ["Regional Tax Office-II, Karachi", "Inland Revenue House, Plot ST-16/17, Block 15, Gulistan-e-Jauhar", "021-99249500"],
])}
<p>You do not choose the office; FBR assigns jurisdiction, and the office shown in your IRIS registration record is the one that will issue any notice to you. In practice a sole proprietor almost never needs to go there: registration, returns, replies to notices and changes of address are all filed on {a(S_IRIS[1], "IRIS")}. If you move your shop from, say, Clifton to Gulshan, update the address on IRIS so that notices reach you.</p>

<h2 id="srb">FBR, SRB or Both?</h2>
<p>Pakistan splits sales tax by subject. Sales tax on goods is federal and handled by FBR under the Sales Tax Act 1990. Sales tax on services provided in Sindh is collected by the {a(S_SRB[1], "Sindh Revenue Board")} under Sindh's own law. For a Karachi sole proprietor that leads to three common cases:</p>
<ul>
<li><strong>Retail or wholesale of goods</strong> (a Jodia Bazar trader, a garments shop on Tariq Road): income tax registration with FBR is the first step. FBR sales tax registration (STRN) comes in only where the Sales Tax Act requires it or you choose it; we do {a(X["strn"], "STRN registration")} for Rs 3,000.</li>
<li><strong>A service business</strong> (a salon, a consultancy, a repair or design studio): FBR registration for income tax, then check SRB's list of taxable services before you start invoicing. SRB registration is separate and is not issued by FBR. Our {a(X["srb"], "SRB registration guide")} covers the process.</li>
<li><strong>Freelancers serving clients abroad</strong>: FBR registration first; whether SRB registration is needed depends on SRB's own rules, which we check case by case rather than assume.</li>
</ul>
<p>We have not quoted SRB rates or thresholds here because SRB's own site could not be read from our checking location on {DLONG}; we confirm them from SRB before advising a client.</p>

<h2 id="premises">Buying or Renting a Shop: FBR Values in Karachi's Trading Areas</h2>
<p>Under section 68(4), FBR notifies the fair market value of immovable property by area. Karachi's current table is {a(S_KHI[1], "S.R.O. 1724(I)/2024")}, effective 1 November 2024, with notes added by {a(S_144[1], "S.R.O. 144(I)/2025")}. Values are in rupees per square foot. Selected rows, read from the notification:</p>
{table(["Area (FBR S.No.)", "Commercial open plot", "Commercial built-up", "Residential built-up"], [
    ["I.I. Chundrigar Road (97)", "20,000", "12,000", "7,000"],
    ["Jodia Bazar (104)", "20,000", "12,000", "4,600"],
    ["Sarafa Bazaar (210)", "20,000", "12,000", "7,000"],
    ["Shahrah-e-Faisal (217)", "20,000", "12,000", "7,000"],
    ["Gulshan-e-Iqbal Block 1, 2, 3 (86)", "20,000", "12,000", "10,200"],
    ["M.A. Jinnah Road (135)", "14,000", "8,150", "7,000"],
    ["SITE Industrial Area (225)", "12,000", "6,250", "4,600"],
    ["Korangi Industrial Area (122)", "12,000", "6,250", "4,600"],
])}
<p>The industrial columns matter for workshops: SITE Industrial Area is Rs 1,350 per square foot for an open industrial plot and Rs 3,150 built-up; Korangi Industrial Area is Rs 1,550 and Rs 3,400. The 2025 notes say commercial built-up value is per square foot of covered area of the ground floor plus additional floors, and that basements of built commercial property are valued at 20% of the ground floor.</p>
<p><strong>Why a sole proprietor should care.</strong> Section 68(6) makes these values the floor for advance tax on purchase (section 236K), on sale (section 236C) and for explaining an investment under section 111. A 150 square foot built-up shop on I.I. Chundrigar Road has an FBR value of at least Rs 1,800,000 (150 × 12,000), whatever price is written in the deed. Our {a(X["val"], "valuation table guide")} explains the rules, and {a(X["ptt"], "the property transfer tax guide")} gives the current rates.</p>
<p><strong>Renting instead.</strong> Section 155(3) lists the tenants who must deduct income tax from the rent they pay. Besides companies and governments, clause (via) names "a private educational institution, a boutique, a beauty parlour, a hospital, a clinic or a maternity home", and clause (vib) covers individuals and AOPs paying gross rent of Rs 1.5 million or more in a year. A boutique owner on Tariq Road is therefore a withholding agent for the shop rent from day one, and must deduct the tax and file the statement. Our {a(X["wht"], "withholding duties guide")} explains how.</p>

<h2 id="online">Selling Online From Karachi</h2>
<p>Many Karachi businesses never open a shop: they sell through marketplaces and courier cash-on-delivery. The law now reaches them directly. Section 181(1) names "a person selling digitally ordered goods or services from within Pakistan using online marketplace or a courier service" as a taxpayer who must apply for registration, and section 181(1A), quoted above, stops marketplaces and couriers from serving vendors who have not registered. Register the business under its own trade name before you open a seller account, and keep the address on IRIS the same as the pickup address you give the courier; mismatches are the first thing a marketplace's verification team flags.</p>

<h2 id="dnfbp">Two Karachi Trades With an Extra Registration</h2>
<p>Real estate agents and dealers in precious metals and stones have anti-money laundering duties on top of tax registration. Under {a(S_1497[1], "S.R.O. 1497(I)/2026")}, the Director (DNFBPs) at Karachi supervises taxpayers of RTO-I and RTO-II Karachi as well as RTO Hyderabad and RTO Sukkur. A jeweller in Sarafa Bazaar or an estate agent in DHA who registers as a sole proprietor should complete DNFBP registration at the same time; see our {a(X["dnfbpsp"], "DNFBP guide for sole proprietors")} and {a("/blogs/dnfbp-registration-karachi-sindh", "the Karachi and Sindh DNFBP page")}.</p>

<h2 id="steps">Registration Steps, in Order</h2>
<ol>
<li><strong>Gather documents:</strong> CNIC, a mobile number and email in your own name, the shop or office address (tenancy agreement or ownership papers), and the latest electricity bill of the premises.</li>
<li><strong>Register on IRIS</strong> (Form 181) if you do not already have an NTN, then add the business: trade name, principal activity and the Karachi address.</li>
<li><strong>Open the business bank account</strong> in the trade name with the NTN record; banks ask for the IRIS registration printout.</li>
<li><strong>Decide on SRB, STRN and DNFBP</strong> using the sections above; each is a separate registration with its own obligations.</li>
<li><strong>Set up records</strong> from the first sale: sales and purchase records, bank statements and rent receipts. Section 174 requires them, and our {a(X["rec"], "records guide")} lists what FBR expects.</li>
<li><strong>File every year.</strong> Holding an NTN brings you within section 114(1)(b)(vii); the first return also needs a wealth statement. See {a(X["ret"], "the sole proprietor return guide")}.</li>
</ol>
""",
    faqs=[
        ("Do I have to visit an FBR office in Karachi to register a sole proprietorship?",
         "No. Registration under section 181 is filed on IRIS with your CNIC, and FBR assigns your file to RTO-I or RTO-II Karachi. Visits are needed only if the office asks for something in person."),
        ("Do I need SRB registration for a shop selling goods?",
         "Not for selling goods as such: sales tax on goods is federal. SRB collects sales tax on services in Sindh, so the question arises if your business provides a service that Sindh taxes."),
        ("What is the FBR value of a shop on Shahrah-e-Faisal?",
         "S.R.O. 1724(I)/2024 values commercial built-up property on Shahrah-e-Faisal (S.No. 217) at Rs 12,000 per square foot of covered area, and a commercial open plot at Rs 20,000 per square foot."),
        ("I sell on a marketplace from home in Karachi. Must I register?",
         "Yes. Section 181(1) covers persons selling digitally ordered goods or services through an online marketplace or courier, and section 181(1A) bars marketplaces and couriers from serving vendors not registered."),
        ("What does it cost to register with Kamboh Associates?",
         "Sole proprietorship registration (trade name, NTN and bank account letter) is Rs 5,000 on our pricing page; NTN alone is Rs 2,000. SRB work has a fixed fee confirmed before work starts."),
    ],
    sources=[S_ITO, S_IRIS, S_RTO, S_KHI, S_144, S_1497, S_PBS_S, S_SRB],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), (X["lhr"], "Sole proprietorship registration in Lahore"),
             ("/blogs/ntn-registration-karachi", "NTN registration in Karachi"), ("/blogs/sole-proprietorship-registration-hyderabad", "Sole proprietorship registration in Hyderabad")],
)

# ───────────────────────────── HYDERABAD ─────────────────────────────
HYD = post(
    slug="sole-proprietorship-registration-hyderabad",
    title="Sole Proprietorship Registration in Hyderabad (Sindh) 2026",
    h1="Sole Proprietorship Registration in Hyderabad 2026: NTN, RTO Hyderabad and FBR Shop Values by Area Category",
    crumb="Sole Proprietorship Hyderabad",
    description="Register a business in Hyderabad, Sindh: NTN on IRIS, RTO Hyderabad at SITE, FBR's area categories for Saddar, Shahi Bazar, Latifabad and Qasimabad, records.",
    keywords="sole proprietorship registration hyderabad, business registration hyderabad sindh, ntn hyderabad business, rto hyderabad, shahi bazar fbr value, hyderabad property valuation category",
    read="11 min read",
    banner="Hyderabad's FBR table works by area category, not street by street. Find your bazaar's category before you buy or rent a shop.",
    tldr=("To run a business in Hyderabad as a sole proprietor you register it on IRIS under section 181 of the Income Tax Ordinance, using your "
          "CNIC as the NTN, and your file sits with RTO Hyderabad (A-49, S.I.T.E Area). FBR's Hyderabad valuation table, S.R.O. 1717(I)/2024, "
          "puts every area into one of eight categories priced per square yard: Saddar Cantonment and main Auto Bhan Road are Category A-I "
          "(commercial built-up Rs 71,500), Shahi Bazar, Resham Gali and S.I.T.E Area are Category I (Rs 60,500). Jewellers and estate agents also "
          "register as DNFBPs with the Karachi directorate, and section 174(3) requires business records to be kept for six years."),
    lead=("Hyderabad district had 2,432,540 people in Census 2023, 83% of them urban, and its trade runs through old bazaars, the S.I.T.E "
          "industrial area and newer markets in Latifabad and Qasimabad. A sole proprietorship is the usual way these businesses start. Here is "
          "what registering one involves in Hyderabad, from the tax office to the FBR value of your shop."),
    answers={
        "register": "Apply on IRIS under section 181 with your CNIC, add the trade name and Hyderabad address, then open the business bank account.",
        "office": "RTO Hyderabad, A-49 S.I.T.E Area, holds files for the city; most work with it is done online.",
        "categories": "FBR prices Hyderabad by eight area categories; your shop's value depends on which category its area falls in.",
        "example": "Covered area in square yards times the category rate, with extra storeys at 25% of the ground floor value.",
        "trades": "Jewellers in Shahi Bazar and estate agents register as DNFBPs; service businesses check Sindh sales tax on services.",
        "records": "Keep sales, purchase and bank records for six years after the tax year (section 174(3)).",
    },
    svc=svc("Hyderabad Business Registration, Done Remotely",
            "We register your sole proprietorship on IRIS from scanned documents, check whether DNFBP or Sindh services tax applies, and set up your records so the first return is straightforward.",
            ["NTN registration with trade name, Hyderabad address and activity",
             "Bank account letter for the business account",
             "DNFBP registration for jewellers, gold dealers and estate agents",
             "FBR value check for a shop you are buying, using S.R.O. 1717(I)/2024",
             "First return and wealth statement after the year ends"],
            ["Buying a shop below its FBR category value still taxes you on the FBR value",
             "Jewellers who skip DNFBP registration face sanctions separate from tax",
             "Missing records cannot be rebuilt when a notice arrives years later"],
            "Opening a shop or office in Hyderabad?", "Register my Hyderabad business"),
    cta_p="Send your CNIC, shop address and what you trade in; we confirm the steps and fixed fee on WhatsApp.",
    wa_text="Assalam o Alaikum, mujhe Hyderabad (Sindh) mein apna business sole proprietorship ke taur par register karwana hai.",
    about=ito("68", "174", "181"),
    body=f"""
<h2 id="register">Registering the Business</h2>
<p>There is no Hyderabad-specific register for a sole proprietorship. The business exists for tax purposes once you register it with FBR under section 181 of the {a(S_ITO[1], "Income Tax Ordinance")}. For an individual, section 181(4) uses the CNIC as the National Tax Number, so if you already file a return as a salaried person you simply add a business profile; if not, you register first on {a(S_IRIS[1], "IRIS")} and then add the business.</p>
<p>Three details decide how smoothly the rest goes: the trade name (use the same spelling on the bank account, signboard and invoices), the principal activity (it drives the withholding that customers apply to you), and the business address. A shop in Resham Gali, a godown in S.I.T.E and a clinic in Qasimabad each need their own address recorded if all three belong to you.</p>

<p>Documents are the usual set: CNIC, a mobile number and email in your own name, tenancy or ownership papers for the premises, and the latest electricity bill. If the shop is in the name of a parent or landlord, keep the tenancy agreement or a written permission on file; banks and FBR both ask whose premises the business uses.</p>

<h2 id="office">RTO Hyderabad and Who Supervises What</h2>
{table(["Authority", "What it does for a Hyderabad sole proprietor", "Source"], [
    ["Regional Tax Office Hyderabad, A-49 S.I.T.E Area (022-9250011)", "Holds your income tax file and issues any notices", a(S_RTO[1], "FBR field offices")],
    ["Director (DNFBPs), Karachi", "Anti-money laundering supervision of DNFBPs in RTO Hyderabad's jurisdiction", a(S_1497[1], "S.R.O. 1497(I)/2026")],
    ["Sindh Revenue Board", "Sales tax on services provided in Sindh", a(S_SRB[1], "SRB")],
])}
<p>RTO Hyderabad is in the S.I.T.E area itself, which helps factory owners nearby, but registration, returns and notice replies are all filed on IRIS. Under S.R.O. 1497(I)/2026 the DNFBP directorate at Karachi covers Hyderabad together with the two Karachi RTOs and Sukkur, so a Hyderabad jeweller deals with that directorate for AML supervision.</p>

<h2 id="categories">How FBR Values Property in Hyderabad: Eight Area Categories</h2>
<p>Unlike Lahore or Karachi, where each area has its own row, {a(S_HYD[1], "S.R.O. 1717(I)/2024")} (29 October 2024, replacing S.R.O. 1547(I)/2021) groups Hyderabad into categories A-I and I to VII, and prices each category per square yard. The first three categories, which hold most commercial streets:</p>
{table(["Category", "Areas named in Appendix-I (selection)", "Commercial open plot", "Commercial built-up", "Residential built-up"], [
    ["A-I", "Civil Lines incl. Chandni area and Gul Centre; DHS Phase I &amp; II; Saddar Cantonment; Soldier Bazar; both sides of main Auto Bhan Road (Giddu Chowk to Khana-e-Farhang); Doctors Lane, Main Saddar", "88,000", "71,500", "40,700"],
    ["I", "Hirabad; Amil Colony; Prince Ali Road; Market Ward A; Shahi Bazar and Sarafa Bazar; Resham Gali; Tilak Chari; Chotki Ghitti; Sireghat; S.I.T.E Area; Auto Bhan Road behind main road (Latifabad units 3, 6, 7, 8); Memon and Sindhi Muslim Cooperative Housing Societies", "77,000", "60,500", "34,100"],
    ["II", "Faqir ka Pir; Gari Khatta; Station Road; Rahat Cinema Road; Shahab Cinema Road and Timber Market; Shama Commercial Area; Citizen Colony and HDA Phase I &amp; II Qasimabad", "55,000", "35,200", "27,500"],
])}
<p>Categories III to VII step down to Rs 4,950 per square yard for commercial built-up property in Category VII. Category I also has industrial values (Rs 3,300 open, Rs 13,365 built-up per square yard), and flats are valued separately, from Rs 26,730 per square yard in Category A-I.</p>
<p>The notes to the table carry three rules worth knowing. A commercial building of more than one storey adds each storey above the ground floor at 25% of the ground floor value (note iii). A property in an area not listed in Appendix-I is treated as falling in "the adjacent lowest category" (note vi). Land granted for more than one purpose is valued at the mean of the prescribed values (note vii).</p>

<h2 id="example">Worked Example: A Shop in Shahi Bazar</h2>
<p>Suppose you are buying a 20 square yard shop with one upper storey in Shahi Bazar (Category I). Ground floor at the commercial built-up rate: 20 × 60,500 = Rs 1,210,000. Upper storey at 25% of that: Rs 302,500. FBR value: Rs 1,512,500. Section 68(6) makes this the minimum value for advance tax on the purchase (section 236K) and for explaining the money under section 111, even if the deed shows less. Our {a(X["val"], "valuation guide")} covers the national rules and {a(X["ptt"], "the transfer tax guide")} the rates.</p>
<p>Renting instead? Section 155 makes certain tenants deduct tax from rent, including "a boutique, a beauty parlour, a hospital, a clinic or a maternity home" and any individual paying gross rent of Rs 1.5 million or more a year. A clinic owner in Hirabad renting premises is a withholding agent for that rent; see {a(X["wht"], "our withholding duties guide")}.</p>

<h2 id="trades">Hyderabad Trades That Need More Than an NTN</h2>
<ul>
<li><strong>Gold and jewellery (Sarafa Bazar, Shahi Bazar).</strong> Dealers in precious metals and stones are DNFBPs. Register on IRIS for DNFBP purposes as well, keep customer due diligence records, and expect supervision by the Karachi directorate. See {a(X["dnfbpsp"], "DNFBP registration for sole proprietors")}.</li>
<li><strong>Estate agents</strong> in Qasimabad and Latifabad: also DNFBPs, with the same directorate.</li>
<li><strong>Services</strong> such as salons, consultants, workshops and event services: check whether Sindh taxes the service and register with SRB if it does. SRB registration is separate from your NTN; see {a(X["srb"], "our SRB guide")}.</li>
<li><strong>Factories in S.I.T.E</strong> supplying companies: the buyer deducts withholding tax on goods under section 153, so register before invoicing and keep the deduction certificates for your return.</li>
</ul>

<h2 id="records">Records: The Six-Year Rule</h2>
<p>Section 174(1) requires every taxpayer to keep the accounts, documents and records that are prescribed, and section 174(3), quoted at the top of this page, sets six years after the end of the tax year, longer if a proceeding is pending. For a bazaar shop that means sales books or invoices, purchase bills, bank statements, rent receipts and withholding certificates. Keep them in the business name and match them to the business bank account; mixed personal and business banking is the most common difficulty we see when a notice arrives. Our {a(X["rec"], "records guide")} lists what to keep.</p>
<p>Finally, an NTN brings an annual return: section 114(1)(b)(vii) covers any person who has obtained one. The return for a sole proprietor includes a wealth statement listing the business capital. See {a(X["ret"], "the sole proprietor return guide")}.</p>
""",
    faqs=[
        ("Where is RTO Hyderabad?",
         "FBR's directory gives Regional Tax Office Hyderabad at A-49, S.I.T.E Area, Hyderabad, phone 022-9250011. Registration and returns are filed online on IRIS, so a visit is rarely needed."),
        ("Which FBR category is Latifabad?",
         "It depends on the part. Auto Bhan Road behind the main road (Latifabad units 3, 6, 7 and 8) is Category I in S.R.O. 1717(I)/2024; other Latifabad areas appear in lower categories of Appendix-I."),
        ("Is Qasimabad Category I or II?",
         "Citizen Colony and HDA Phase I and II, Qasimabad are listed in Category II, where commercial built-up property is valued at Rs 35,200 per square yard."),
        ("How is a two-storey shop valued?",
         "Under note (iii) of the Hyderabad table, each storey above the ground floor is valued at 25% of the ground floor value, which is covered area times the category rate."),
        ("Do Hyderabad jewellers need DNFBP registration?",
         "Yes. Dealers in precious metals and stones are DNFBPs, and S.R.O. 1497(I)/2026 places RTO Hyderabad's DNFBPs under the Director (DNFBPs), Karachi."),
        ("How long must I keep business records?",
         "Six years after the end of the tax year they relate to, under section 174(3), and until a pending proceeding ends if one is open."),
    ],
    sources=[S_ITO, S_IRIS, S_RTO, S_HYD, S_1497, S_PBS_S, S_SRB, S_VALIDX],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), ("/blogs/sole-proprietorship-registration-karachi", "Sole proprietorship registration in Karachi"),
             ("/blogs/ntn-registration-hyderabad", "NTN registration in Hyderabad"), ("/blogs/tax-consultant-latifabad-hyderabad", "Tax consultant in Latifabad")],
)
