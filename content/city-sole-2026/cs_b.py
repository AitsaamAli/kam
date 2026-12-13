from cs_common import *  # noqa: F401,F403
from cs_common import (a, table, post, svc, ito, X, S_ITO, S_IRIS, S_RTO, S_1497, S_PBS_P, S_ICT, S_644, S_1335, S_2061,
                       S_RWP, S_877, S_PRA_R, S_PRA_A, S_VALIDX)

# ───────────────────────────── ISLAMABAD ─────────────────────────────
ISB = post(
    slug="sole-proprietorship-registration-islamabad",
    title="Sole Proprietorship Registration Islamabad 2026: NTN & ICT",
    h1="Sole Proprietorship Registration in Islamabad 2026: NTN, ICT Sales Tax on Services and FBR Values for Blue Area and the Markaz Shops",
    crumb="Sole Proprietorship Islamabad",
    description="Register a sole proprietorship in Islamabad: NTN on IRIS, when the ICT Tax on Services Ordinance applies, and FBR's 2026 values for Blue Area and G-9 Markaz.",
    keywords="sole proprietorship registration islamabad, business registration islamabad, ntn islamabad business, ict sales tax on services registration, blue area fbr value, islamabad property valuation 2026",
    read="12 min read",
    banner="In Islamabad, FBR is both your income tax office and your sales tax on services authority. One portal, two registrations.",
    tldr=("An Islamabad sole proprietorship is registered with FBR on IRIS under section 181 of the Income Tax Ordinance, with your CNIC as the "
          "NTN, and your file is handled by RTO Islamabad in G-9/1. What makes Islamabad different is sales tax on services: there is no "
          "provincial authority. The Islamabad Capital Territory (Tax on Services) Ordinance 2001 applies FBR's Sales Tax Act 1990 rules on "
          "registration to listed services rendered in Islamabad, such as beauty parlours, consultants, architects, gyms, laundries and rent-a-car. "
          "Export of services is charged at zero per cent. For premises, FBR's S.R.O. 644(I)/2026 values a ground floor shop on Jinnah Avenue, "
          "Blue Area, at Rs 100,000 per square foot and in G-9 Markaz at Rs 60,000."),
    lead=("Islamabad's businesses cluster in the Blue Area and the sector markaz, and many are services: consultancies, clinics, salons, "
          "design studios and IT firms. That makes the federal services law, not just income tax, part of registration. This guide covers both, "
          "plus the April 2026 valuation table that now prices Islamabad shops floor by floor."),
    answers={
        "register": "One IRIS registration with your CNIC covers the person; the business is added under its trade name and Islamabad address.",
        "ict": "If your service is listed in Table-1 of the ICT Ordinance and you provide it in Islamabad, sales tax registration with FBR applies.",
        "exempt": "Small, non-air-conditioned beauty parlours and clinics are carved out of item 8; exported services are zero rated.",
        "values": "S.R.O. 644(I)/2026 sets Islamabad values per sector and floor; Blue Area ground floor shops are Rs 100,000 to Rs 105,000 per square foot.",
        "office": "RTO Islamabad (G-9/1) holds income tax files; the DNFBP Director at Islamabad supervises estate agents and jewellers.",
        "steps": "NTN and business profile, bank account, ICT services registration if listed, DNFBP if relevant, then annual returns.",
    },
    svc=svc("Set Up Your Islamabad Business in One Go",
            "We register the business on IRIS, check your service against the ICT Ordinance's Table-1, and complete sales tax registration with FBR where it applies, so you start invoicing correctly.",
            ["NTN and business profile with your Islamabad sector address",
             "Bank account letter in the trade name",
             "Table-1 check of your service under the ICT Tax on Services Ordinance",
             "FBR sales tax registration (STRN) for listed services, Rs 3,000",
             "DNFBP registration for estate agents and jewellers in Islamabad"],
            ["Invoicing a listed service without registration builds back tax and penalties",
             "Blue Area and markaz shops carry high FBR values for 236K and section 111",
             "Exports of services still need registration to show the zero rate"],
            "Opening an office or shop in Islamabad?", "Register my Islamabad business",
            fee="Sole proprietorship registration Rs 5,000 (trade name, NTN, bank letter), NTN alone Rs 2,000 and STRN Rs 3,000, all on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Send your CNIC, the sector and address of your office or shop, and what you sell or the service you provide; we reply with the steps and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Islamabad mein sole proprietorship register karwani hai. ICT sales tax bhi lagega? Rehnumai kar dein.",
    about=ito("68", "114", "181") + [{"@type": "Legislation", "name": "Islamabad Capital Territory (Tax on Services) Ordinance, 2001",
                                       "legislationJurisdiction": "PK", "url": S_ICT[1], "description": "Sections 1, 3 and Table-1 of the Schedule"}],
    body=f"""
<h2 id="register">Registering the Business With FBR</h2>
<p>For income tax, Islamabad works like the rest of Pakistan. Section 181(1) of the {a(S_ITO[1], "Income Tax Ordinance")} requires every taxpayer to apply for registration in the prescribed form, and section 181(4) makes an individual's CNIC the NTN. You register on {a(S_IRIS[1], "IRIS")} (or log in if you already file as an employee), then add the business: trade name, principal activity and the sector address, for example an office in F-7 Markaz or a shop in G-9 Markaz.</p>
<p>FBR's {a(S_RTO[1], "field office directory")} gives the Regional Tax Office Islamabad at Plot No. 20, Street No. 31, Service Road Mauve Area, G-9/1 (051-9106387); the Corporate Tax Office shares the address. A sole proprietor is placed with the RTO and deals with it online. Twin-city businesses should note that a shop in Rawalpindi is in a different RTO and a different province for services tax; see our {a("/blogs/sole-proprietorship-registration-rawalpindi", "Rawalpindi guide")}.</p>

<h2 id="ict">Sales Tax on Services in Islamabad: The ICT Ordinance</h2>
<p>Each province taxes services through its own authority. Islamabad Capital Territory is not a province, so services rendered there are taxed under a federal law administered by FBR: the {a(S_ICT[1], "Islamabad Capital Territory (Tax on Services) Ordinance, 2001")}. Its key provisions, as amended up to 30 June 2025:</p>
<ul>
<li><strong>Section 1(2):</strong> it "extends to whole of Islamabad Capital Territory".</li>
<li><strong>Section 3(1):</strong> sales tax is charged at the rates in column (4) of Table-1 of the Schedule on "the value of the taxable services rendered or provided in the Islamabad Capital Territory".</li>
<li><strong>Section 3(1A):</strong> "the export of services shall be charged at the rate of zero per cent."</li>
<li><strong>Section 3(3):</strong> the Sales Tax Act 1990 and its rules apply to, among other things, "registration and de-registration", records, audit and penalties.</li>
</ul>
<p>So registration for ICT services tax is FBR sales tax registration, done on the same IRIS portal as your NTN. Table-1 lists the taxable services. A selection relevant to one-owner businesses:</p>
{table(["Table-1 item", "Service"], [
    ["8", "Personal care by beauty parlours, clinics and slimming clinics, body massage and pedicure centres (with two exclusions, below)"],
    ["9", "Management consultancy services"],
    ["12 and 13", "Technical, scientific and engineering consultants; other consultants, including HR, market research and credit rating"],
    ["14", "Tour operators and travel agents (other than Hajj and Umrah)"],
    ["17", "Advertising agents"],
    ["21", "Architects, town planners and interior decorators"],
    ["22", "Rent a car"],
    ["27", "Health clubs, gyms, fitness centres, indoor sports and games centres"],
    ["28", "Laundries and dry cleaners"],
])}
<p>Item 8 excludes a beauty parlour or clinic whose "annual turnover does not exceed Rs.3.6 million" or where "the facility of air-conditioning is not installed or available in the premises." That exclusion is specific and worth checking carefully before you register or decide not to. The Finance Act 2025 also added a proviso to section 3(1) allowing the Board to require listed service providers to integrate with its computerised system for real-time reporting, from a date and in a manner set by general order.</p>
<p>A freelancer or software house in Islamabad billing clients abroad provides an export of services, charged at zero per cent under section 3(1A). For income tax, exports of services fall under section 154A; see our {a(X["exp"], "exporters guide")}.</p>

<h2 id="values">FBR Values for Islamabad Shops: S.R.O. 644(I)/2026</h2>
<p>{a(S_644[1], "S.R.O. 644(I)/2026")}, issued on 16 April 2026 under section 68(4) and superseding S.R.O. 163(I)/2026 and 332(I)/2026 of February 2026, sets Islamabad values by sector, and for commercial buildings by floor. Commercial built-up values, in rupees per square foot, read from the notification:</p>
{table(["Location", "Ground floor shop", "Upper floors", "Basement"], [
    ["Blue Area, Jinnah Avenue", "100,000", "Mezzanine 41,667; 1st and 2nd floor 33,333; other floors 30,000", "Blind basement 16,667"],
    ["New Blue Area (G-9/F-9, G-8/F-8)", "105,000", "1st and 2nd floor 35,000; other floors 28,000", "-"],
    ["Blue Area, Fazal-e-Haq Road", "50,000", "Mezzanine 20,000; 1st and 2nd floor 18,000; other floors 16,000", "Blind basement 8,000"],
    ["G-9 Markaz", "60,000", "Other floors 11,000; flat or office 12,000", "Basement 16,000; blind basement 6,000"],
    ["G-8 Markaz", "60,000", "Other floors 12,000; flat or office 12,000", "Basement 17,000; blind basement 6,000"],
])}
<p>Back side shops are separate rows (G-9 Markaz Rs 35,000, G-8 Markaz Rs 30,000). Paragraph 2 of the notification values the superstructure of residential and commercial buildings at Rs 2,500 per square foot if it is up to five years old and Rs 1,200 if older, and paragraph 4 says that where two rates conflict "the higher of the two values shall apply". Two amendments followed: {a(S_1335[1], "S.R.O. 1335(I)/2026")} (7 August 2026) added rows for the Class-III shopping centre in E-8, and {a(S_2061[1], "S.R.O. 2061(I)/2026")} (5 November 2026) provides that rural areas of Islamabad take "the latest valuation issued from time to time" by the Additional Deputy Commissioner (Revenue)/District Collector.</p>
<p><strong>What this means in rupees.</strong> A 300 square foot ground floor shop on Jinnah Avenue has an FBR value of Rs 30,000,000 (300 × 100,000). Section 68(6) makes that the minimum for advance tax on purchase under section 236K, which is 1.25% of fair market value for a buyer on the Active Taxpayers List (Rs 375,000 here), and for explaining the investment under section 111. Section 68(5), quoted at the top of this page, is the fallback where no FBR value exists, which is why the rural-area rule in S.R.O. 2061 points to the District Collector. More in our {a(X["val"], "valuation table guide")}.</p>

<h2 id="office">Estate Agents, Jewellers and the Islamabad DNFBP Director</h2>
<p>Estate agents and dealers in precious metals and stones carry AML duties. Under {a(S_1497[1], "S.R.O. 1497(I)/2026")}, the Director (DNFBPs) at Islamabad supervises DNFBPs in the jurisdiction of both RTO Islamabad and RTO Rawalpindi. A sole proprietor estate agent in a sector or a housing society should register as a DNFBP at the same time as the business; see {a("/blogs/dnfbp-registration-islamabad-rawalpindi", "DNFBP registration in Islamabad and Rawalpindi")}.</p>

<h2 id="steps">Step by Step</h2>
<ol>
<li><strong>Documents:</strong> CNIC, a SIM and email in your own name, the tenancy agreement or ownership papers for the office or shop, and its latest electricity bill.</li>
<li><strong>IRIS registration</strong> under section 181 and the business profile with your Islamabad address.</li>
<li><strong>Business bank account</strong> in the trade name.</li>
<li><strong>ICT services check:</strong> if your service is in Table-1 and provided in Islamabad, register for sales tax with FBR before the first invoice. We do {a(X["strn"], "STRN registration")} for Rs 3,000.</li>
<li><strong>DNFBP registration</strong> if you deal in property or precious metals and stones.</li>
<li><strong>Annual return:</strong> section 114(1)(b)(vii) requires a return from anyone who has obtained an NTN; the first one includes a {a(X["ws"], "wealth statement")} showing the business capital.</li>
</ol>
""",
    faqs=[
        ("Is there a provincial authority for services tax in Islamabad?",
         "No. Services rendered in Islamabad Capital Territory are taxed under the ICT (Tax on Services) Ordinance 2001, which FBR administers; section 3(3) applies the Sales Tax Act 1990 rules on registration."),
        ("Does a beauty parlour in Islamabad have to register for ICT sales tax?",
         "Item 8 of Table-1 covers beauty parlours and clinics, but excludes those with annual turnover not above Rs 3.6 million or without air-conditioning. Check both tests before deciding."),
        ("I export software services from Islamabad. Is ICT sales tax charged?",
         "Section 3(1A) of the ICT Ordinance charges export of services at zero per cent. Income tax on the export receipts falls under section 154A of the Income Tax Ordinance."),
        ("What is the FBR value of a Blue Area shop in 2026?",
         "S.R.O. 644(I)/2026 values a ground floor shop on Jinnah Avenue, Blue Area, at Rs 100,000 per square foot and on Fazal-e-Haq Road at Rs 50,000; New Blue Area ground floor is Rs 105,000."),
        ("Where is RTO Islamabad?",
         "Plot No. 20, Street No. 31, Service Road Mauve Area, G-9/1, Islamabad (051-9106387), according to FBR's field office directory. Registration and returns are filed on IRIS."),
        ("What does registration cost with Kamboh Associates?",
         "Sole proprietorship registration is Rs 5,000, NTN alone Rs 2,000 and STRN Rs 3,000, as published on our pricing page."),
    ],
    sources=[S_ITO, S_IRIS, S_ICT, S_644, S_1335, S_2061, S_RTO, S_1497, S_VALIDX],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), ("/blogs/sole-proprietorship-registration-rawalpindi", "Sole proprietorship registration in Rawalpindi"),
             ("/blogs/ntn-registration-islamabad", "NTN registration in Islamabad"), ("/blogs/tax-consultant-blue-area-islamabad", "Tax consultant in Blue Area")],
)

# ───────────────────────────── RAWALPINDI ─────────────────────────────
RWP = post(
    slug="sole-proprietorship-registration-rawalpindi",
    title="Sole Proprietorship Registration Rawalpindi 2026: NTN & PRA",
    h1="Sole Proprietorship Registration in Rawalpindi 2026: NTN, PRA, RTO Rawalpindi and FBR Values for Saddar and Murree Road",
    crumb="Sole Proprietorship Rawalpindi",
    description="Register a business in Rawalpindi: NTN on IRIS, PRA for Punjab services (free at PRA), RTO Rawalpindi on Mayo Road, and FBR values for Saddar and Murree Road.",
    keywords="sole proprietorship registration rawalpindi, business registration rawalpindi, ntn rawalpindi business, pra registration rawalpindi, rto rawalpindi mayo road, saddar rawalpindi fbr value",
    read="11 min read",
    banner="Rawalpindi is in Punjab: services are taxed by PRA, not under Islamabad's ICT law, even if your clients sit across the boundary.",
    tldr=("A Rawalpindi sole proprietorship is registered with FBR on IRIS under section 181 of the Income Tax Ordinance; your CNIC is the NTN "
          "and the file is held by RTO Rawalpindi, 12 Mayo Road. Because Rawalpindi is in Punjab, a service business registers with the Punjab "
          "Revenue Authority (PRA), which charges no registration fee (rule 15 of its Registration Rules 2012) and requires your PRA number on every "
          "invoice (rule 2(5)). FBR's table S.R.O. 1728(I)/2024 values commercial property per square foot: Saddar Bazar (main) Rs 35,418.2, Murree "
          "Road on road Rs 53,994.3, Satellite Town A, E and F blocks Rs 17,672.7. Section 174(1) requires prescribed business records from the start."),
    lead=("Rawalpindi tehsil alone had 3,744,590 people in Census 2023, and the district more than six million. Its trade runs from Raja Bazar and "
          "Saddar to the plazas of Murree Road and the housing schemes along the expressway. This guide sets out how a one-owner business registers "
          "here, and the points where Rawalpindi differs from Islamabad next door."),
    answers={
        "register": "Register on IRIS under section 181, add the trade name and Rawalpindi address, and open the business bank account.",
        "twin": "Rawalpindi follows Punjab law for services (PRA); Islamabad follows the federal ICT Ordinance. The place of business decides.",
        "pra": "If your service is taxable in Punjab, register with PRA; PRA charges no fee and your PRA number goes on every invoice.",
        "values": "FBR's Rawalpindi table prices commercial property per square foot, from about Rs 10,000 in Dhoke Hassu to over Rs 53,000 on Murree Road.",
        "records": "Keep prescribed records from day one: section 174(1) applies to every taxpayer, unless the Commissioner authorises otherwise.",
        "steps": "NTN and business profile, bank account, PRA if your service is taxable, DNFBP if you deal in property or gold, then annual return.",
    },
    svc=svc("Rawalpindi Registration Without the Office Visit",
            "We file your IRIS registration, add the business correctly, handle PRA registration if your service needs it, and give you a records checklist that fits a Rawalpindi shop or office.",
            ["NTN with business name and Rawalpindi address",
             "Bank account letter for the business account",
             "PRA registration for taxable services (Rs 5,000 on our pricing page)",
             "DNFBP registration for estate agents and jewellers",
             "First return, wealth statement and withholding statements if you become an agent"],
            ["Registering with the wrong services authority leaves the right one unpaid",
             "Missing the PRA number on invoices breaches rule 2(5)",
             "Property bought below FBR value is still taxed on the FBR value"],
            "Starting a business in Rawalpindi?", "Register my Rawalpindi business",
            fee="Sole proprietorship registration Rs 5,000, NTN alone Rs 2,000 and PRA registration Rs 5,000, all on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Send your CNIC, shop or office address in Rawalpindi and what your business does; we reply with the steps and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Rawalpindi mein sole proprietorship register karwani hai, PRA ka bhi bata dein.",
    about=ito("68", "174", "181"),
    body=f"""
<h2 id="register">The FBR Registration</h2>
<p>The legal base is section 181 of the {a(S_ITO[1], "Income Tax Ordinance")}: every taxpayer applies for registration in the prescribed form, and under section 181(4) an individual's CNIC serves as the NTN. On {a(S_IRIS[1], "IRIS")} you create or open your registration and add a business with its trade name, activity and address. FBR's {a(S_RTO[1], "office directory")} lists the Regional Tax Office Rawalpindi at 12 Mayo Road (051-9270405, 051-9271106); notices on your file will come from there, and replies are filed on IRIS.</p>
<p>Keep the address precise. "Shop 4, ground floor, plaza name, Murree Road" is better than "Murree Road, Rawalpindi": withholding agents, banks and PRA all match against it.</p>

<h2 id="twin">Rawalpindi or Islamabad: Why the Boundary Matters</h2>
<p>Businesses move between the twin cities without thinking about it, but the tax map does not. For income tax the rules are the same and only the office differs (RTO Rawalpindi on Mayo Road, RTO Islamabad in G-9/1). For sales tax on services the law differs:</p>
{table(["Question", "Place of business in Rawalpindi", "Place of business in Islamabad"], [
    ["Services tax law", "Punjab Sales Tax on Services Act 2012 (PRA)", "ICT (Tax on Services) Ordinance 2001 (FBR)"],
    ["Where you register", "PRA's e-registration system", "FBR sales tax registration on IRIS"],
    ["Income tax office", "RTO Rawalpindi, 12 Mayo Road", "RTO Islamabad, G-9/1"],
    ["DNFBP supervisor", "Director (DNFBPs), Islamabad", "Director (DNFBPs), Islamabad"],
])}
<p>The last row is the one thing they share: {a(S_1497[1], "S.R.O. 1497(I)/2026")} puts the DNFBPs of both RTO Rawalpindi and RTO Islamabad under the Islamabad directorate. For the Islamabad side, see our {a("/blogs/sole-proprietorship-registration-islamabad", "Islamabad guide")}.</p>

<h2 id="pra">PRA Registration for a Rawalpindi Service Business</h2>
<p>If you provide a service that Punjab taxes, from a salon in Satellite Town to a consultancy in Saddar, registration with the Punjab Revenue Authority follows your NTN. Chapter IV of the {a(S_PRA_A[1], "Punjab Sales Tax on Services Act 2012")} deals with registration, and the {a(S_PRA_R[1], "Registration Rules 2012")} add two points that surprise new registrants:</p>
<ul>
<li><strong>No fee at PRA.</strong> Rule 15 makes registration free; what you pay a consultant is for the work, not to PRA. Our {a(X["pra"], "PRA registration service")} is Rs 5,000.</li>
<li><strong>The number goes on every invoice.</strong> Rule 2(5) requires your registration number on invoices, bills and vouchers, so register before the first invoice rather than after.</li>
</ul>
<p>Shops that only sell goods do not register with PRA for that activity. Our {a(X["prasp"], "PRA guide for sole proprietors")} covers categories, several outlets and closing down.</p>

<h2 id="values">FBR Values in Rawalpindi's Business Areas</h2>
<p>FBR's Rawalpindi table, {a(S_RWP[1], "S.R.O. 1728(I)/2024")}, gives fair market values per square foot under section 68(4). Commercial and residential rows for the main trading areas:</p>
{table(["Area, as named by FBR", "Commercial (S.No.)", "Residential (S.No.)"], [
    ["Murree Road, on road", "53,994.3 (5585)", "19,834.6 (5587)"],
    ["Murree Road, off road", "49,520.5 (5584)", "16,156.2 (5586)"],
    ["Sadarabazar (main), off road", "35,418.2 (5656)", "9,994.0 (5658)"],
    ["Sadar Road, off road", "32,996.6 (5652)", "11,069.6 (5654)"],
    ["Gunjmandi, off road", "25,996.2 (6213)", "5,055.6 (6215)"],
    ["Chaklala Scheme III, off road", "22,909.0 (5356)", "12,000.0 (5358)"],
    ["Satellite Town (A, E &amp; F Block), off road", "17,672.7 (6666)", "9,499.0 (6668)"],
    ["Westridge Bazar, off road", "17,083.3 (5716)", "5,049.6 (5718)"],
    ["Bahria Town Phase-VII", "16,758.8 (5758)", "3,966.9 (5759)"],
    ["Dhoke Hassu, off road", "10,002.9 (6068)", "3,072.2 (6070)"],
])}
<p>DHA rows 5768 to 5781 were substituted by {a(S_877[1], "S.R.O. 877(I)/2026")}; use the amended values for DHA property. Under section 68(6) these values are the floor for advance tax on buying (section 236K) or selling (section 236C) and for explaining the investment under section 111: a 400 square foot shop on Murree Road (on road) has an FBR value of about Rs 21.6 million (400 × 53,994.3). See our {a(X["val"], "valuation guide")} and {a(X["ptt"], "transfer tax rates")}.</p>
<p>Renting is more common for new businesses. If you run a boutique, beauty parlour, clinic or private school, or pay gross rent of Rs 1.5 million or more a year, section 155 makes you deduct tax from the rent; see {a(X["wht"], "withholding duties")}.</p>

<h2 id="cases">Rawalpindi Businesses, Case by Case</h2>
<ul>
<li><strong>A wholesaler in Raja Bazar or Gunjmandi</strong> supplying companies and government departments: the buyer deducts income tax on goods under section 153(1)(a) (5.5% for a seller other than a company). Register before the first supply and keep every deduction certificate; they are credited in your return.</li>
<li><strong>A clinic or beauty parlour on rent in Saddar or Satellite Town:</strong> section 155(3)(via) makes you a withholding agent for the rent, and PRA registration applies if the service is taxable in Punjab.</li>
<li><strong>An estate agent in Bahria Town or DHA:</strong> FBR registration, DNFBP registration with the Islamabad directorate, and customer due diligence records for every deal.</li>
<li><strong>A freelancer working from home in Rawalpindi for clients abroad:</strong> FBR registration with a business profile; the income tax treatment of export receipts is under section 154A (see our {a(X["exp"], "exporters guide")}).</li>
</ul>
<p>Each case starts the same way, with an IRIS registration under the right activity. Getting the activity right matters more than most people expect: it is what customers, banks and PRA look at when deciding how to treat your invoices.</p>

<h2 id="docs">Documents for a Rawalpindi Registration</h2>
<p>CNIC; a mobile number and email registered in your own name (IRIS sends verification codes to both); the shop or office address with a tenancy agreement or ownership papers; the latest electricity bill of the premises; and, for PRA, a description of the services and the date you start. If you already file as a salaried person, you keep the same login and add the business profile instead of registering again.</p>

<h2 id="records">Records and the First Year</h2>
<p>Section 174(1), quoted above, applies to every taxpayer from the first day: keep the accounts, documents and records that are prescribed, in Pakistan. In practice that means sales records, purchase invoices, the business bank statement, rent receipts and any tax deduction certificates, kept for six years. Section 114(1)(b)(vii) then requires a return from anyone who has obtained an NTN, and the first return carries a wealth statement. Our {a(X["rec"], "records guide")} and {a(X["ret"], "return guide")} take you through both.</p>
""",
    faqs=[
        ("Where is RTO Rawalpindi?",
         "FBR's field office directory gives the Regional Tax Office Rawalpindi at 12 Mayo Road, Rawalpindi, phone 051-9270405 and 051-9271106."),
        ("My office is in Rawalpindi but my clients are in Islamabad. Which services law applies?",
         "Registration follows your place of business: a Rawalpindi office registers with PRA under Punjab law. Services rendered in Islamabad fall under the ICT Ordinance, so get advice if you work from both."),
        ("Does PRA charge a fee for registration?",
         "No. Rule 15 of the Punjab Sales Tax on Services (Registration) Rules 2012 makes registration free. Our fee for doing the PRA registration is Rs 5,000, published on our pricing page."),
        ("What is the FBR value per square foot in Saddar, Rawalpindi?",
         "S.R.O. 1728(I)/2024 gives Sadarabazar (main), off road, Rs 35,418.2 per square foot for commercial property (S.No. 5656) and Rs 9,994.0 for residential (S.No. 5658)."),
        ("I already have an NTN as a salaried person. What changes when I open a shop in Rawalpindi?",
         "You keep the same CNIC-based NTN and add a business profile on IRIS. The annual return then includes business income and a wealth statement showing the capital you put into the shop."),
        ("Do I need DNFBP registration as a Rawalpindi estate agent?",
         "Yes. Real estate agents are DNFBPs, and S.R.O. 1497(I)/2026 places RTO Rawalpindi's DNFBPs under the Director (DNFBPs), Islamabad."),
    ],
    sources=[S_ITO, S_IRIS, S_RTO, S_RWP, S_877, S_PRA_A, S_PRA_R, S_1497, S_PBS_P],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), ("/blogs/sole-proprietorship-registration-islamabad", "Sole proprietorship registration in Islamabad"),
             ("/blogs/ntn-registration-rawalpindi", "NTN registration in Rawalpindi"), ("/blogs/tax-consultant-saddar-rawalpindi", "Tax consultant in Saddar, Rawalpindi")],
)
