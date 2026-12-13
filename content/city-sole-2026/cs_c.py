from cs_common import *  # noqa: F401,F403
from cs_common import (a, table, post, svc, ito, X, S_ITO, S_IRIS, S_RTO, S_1497, S_PBS_P, S_PBS_K, S_KP, S_PSH, S_FSD, S_651,
                       S_SKT, S_256, S_662, S_PRA_R, S_PRA_A, S_VALIDX)

# ───────────────────────────── PESHAWAR ─────────────────────────────
PSH = post(
    slug="sole-proprietorship-registration-peshawar",
    title="Sole Proprietorship Registration Peshawar 2026: NTN & KPRA",
    h1="Sole Proprietorship Registration in Peshawar 2026: NTN, KP Sales Tax on Services Registration and FBR Values per Marla",
    crumb="Sole Proprietorship Peshawar",
    description="Register a business in Peshawar: NTN on IRIS, the KP Sales Tax on Services Act 2022 rules (15-day deadline), RTO Peshawar and FBR values per marla by area.",
    keywords="sole proprietorship registration peshawar, business registration peshawar, kpra registration peshawar, ntn peshawar business, rto peshawar, university town peshawar fbr value",
    read="11 min read",
    banner="Under KP's 2022 Act, a service business must apply for registration fifteen days before it becomes liable. Plan the date.",
    tldr=("In Peshawar a sole proprietorship is registered with FBR under section 181 of the Income Tax Ordinance (CNIC as NTN), and the file sits "
          "with RTO Peshawar at Tax House, Jamrud Road. Service businesses also come under the Khyber Pakhtunkhwa Sales Tax on Services Act 2022: "
          "section 29(1)(a) requires registration of a person who provides a taxable service from a place of business in the Province, section "
          "29(6) sets the application deadline at fifteen days before liability starts, and section 31 allows compulsory registration after notice. "
          "FBR's S.R.O. 1710(I)/2024 values commercial property per marla: University Town Rs 9,030,361, Tehkal Bala (Jamrud Road) Rs 7,704,000, "
          "Hayatabad Rs 4,017,000."),
    lead=("Peshawar district counted 4,758,762 people in Census 2023, with 40% living in urban areas, and its business ranges from the old city "
          "bazaars to University Town offices and Hayatabad clinics. A one-owner business here deals with two tax systems from the start: FBR for "
          "income tax and the province for services. This guide explains both, with the FBR values you will meet when buying a shop."),
    answers={
        "fbr": "Register on IRIS under section 181 with your CNIC; the business goes on your NTN under its trade name and Peshawar address.",
        "kp": "If you provide a taxable service from Peshawar, the KP Act requires provincial registration, applied for 15 days before liability.",
        "voluntary": "Section 30 allows voluntary registration if you have a place of business and can keep records and file returns.",
        "values": "S.R.O. 1710(I)/2024 values commercial land per marla, from Rs 9,030,361 in University Town down to rural rates.",
        "offices": "RTO Peshawar holds your income tax file; the DNFBP Director for Khyber Pakhtunkhwa supervises estate agents and jewellers.",
        "steps": "NTN and business profile, bank account, KP services registration if taxable, DNFBP if relevant, then returns.",
    },
    svc=svc("Peshawar Business Registration, Federal and Provincial",
            "We register the business with FBR, check whether your service is taxable under the KP Act and time the provincial application, and handle DNFBP registration for property and gold dealers.",
            ["NTN and business profile with your Peshawar address",
             "Bank account letter for the business account",
             "KP sales tax on services registration, filed before the section 29(6) deadline",
             "DNFBP registration with the Khyber Pakhtunkhwa directorate",
             "First return and wealth statement"],
            ["Missing the 15-day window invites compulsory registration under section 31",
             "A shop bought below FBR value is still taxed at the FBR value",
             "Estate agents without DNFBP registration face AML sanctions"],
            "Opening a business in Peshawar?", "Register my Peshawar business",
            fee="Sole proprietorship registration Rs 5,000 and NTN alone Rs 2,000 on our pricing page; KP services registration has a fixed fee confirmed before work starts."),
    cta_p="Send your CNIC, shop or office address in Peshawar and what you sell or the service you provide; we reply with steps and the fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Peshawar mein sole proprietorship register karwani hai, KPRA ka bhi bata dein.",
    about=ito("68", "114", "181") + [{"@type": "Legislation", "name": "Khyber Pakhtunkhwa Sales Tax on Services Act, 2022",
                                       "legislationJurisdiction": "PK-KP", "url": S_KP[1], "description": "Sections 29, 30 and 31"}],
    body=f"""
<h2 id="fbr">Step One: The FBR Registration</h2>
<p>Income tax is federal, so a Peshawar business is registered the same way as one in Karachi or Lahore: on {a(S_IRIS[1], "IRIS")}, under section 181 of the {a(S_ITO[1], "Income Tax Ordinance")}. Section 181(2), quoted above, also lets the Commissioner register a person "where necessitated by the facts of the case", which is what happens when FBR finds an unregistered business through electricity bills or bank data. Registering yourself first is always cleaner.</p>
<p>The office is RTO Peshawar, Tax House, Jamrud Road (091-9216138, 091-9216834), per FBR's {a(S_RTO[1], "field office directory")}. Once registered, section 114(1)(b)(vii) requires a return every year from anyone who has obtained an NTN.</p>

<h2 id="kp">Step Two: Khyber Pakhtunkhwa Sales Tax on Services</h2>
<p>Services provided in Khyber Pakhtunkhwa are taxed under the {a(S_KP[1], "Khyber Pakhtunkhwa Sales Tax on Services Act, 2022")} (KP Act No. XIX of 2022), administered by the provincial revenue authority. Its registration rules are more specific about timing than most:</p>
{table(["Provision", "What it says", "What it means for you"], [
    ["Section 29(1)(a)", "A person shall be registered who \"provides a taxable service from his registered office or place of business in the Province\"", "Location in Peshawar plus a taxable service means registration"],
    ["Section 29(6)", "Apply \"not later than fifteen days, before the day on which the person becomes liable to be registered\"", "Apply before you start, not after the first invoice"],
    ["Section 29(7)", "If satisfied, the authority registers the person within fifteen days of the application and notifies the number", "Expect the number within about two weeks"],
    ["Section 29(5)", "A person is reasonably believed registered if the tax profile is on the Authority's website", "Customers can check you; keep the profile current"],
    ["Section 31", "Compulsory registration by written order, after advance notice and a hearing; the order is appealable", "Late registrants can be registered from the date they became liable"],
])}
<p>Section 30 allows <strong>voluntary registration</strong> for a person who provides a taxable service but is not required to register, if there is a place of business and reasonable grounds to believe proper records will be kept and returns filed. Section 29(1)(c) separately requires registration of a withholding agent under the Act. We have not quoted KP tax rates here: they sit in the Act's schedules and change by Finance Act, so we confirm them for your service at the time. Our {a(X["kpra"], "KPRA registration guide")} goes through the portal steps.</p>
<p>A shop that only sells goods does not register under the services Act for that activity; its sales tax questions are federal, under the Sales Tax Act 1990, and we do {a(X["strn"], "FBR sales tax registration")} for Rs 3,000.</p>

<h2 id="values">FBR Values per Marla in Peshawar</h2>
<p>FBR's Peshawar table is {a(S_PSH[1], "S.R.O. 1710(I)/2024")} of 29 October 2024 (replacing S.R.O. 358(I)/2022), effective 1 November 2024. Table I covers Peshawar's areas, and DHA Peshawar, Hayatabad Township and Regi Lalma Town have rows of their own. Values per marla, read from the notification:</p>
{table(["Area (FBR S.No.)", "Commercial", "Residential"], [
    ["University Town (340)", "9,030,361", "1,755,881"],
    ["Tehkal Bala, Jamrud Road (332)", "7,704,000", "818,550"],
    ["Peshawar Cantt (314)", "4,815,000", "2,311,200"],
    ["Hayatabad Township, all phases (365)", "4,017,000", "1,287,500"],
    ["Lahori, Yakatoot, Kohati, Sheikh Abad (357-360)", "3,296,000 each", "1,802,500 each"],
    ["Gulbahar (361)", "3,232,000", "1,767,500"],
    ["Tehkal Bala, Warsak Road (333)", "2,568,000", "414,487"],
    ["DHA Peshawar, Sectors A, B, C (363)", "2,575,000", "515,000"],
    ["Regi Lalma Town, Zones III and IV (367)", "2,060,000", "566,500"],
])}
<p>Buildings are valued separately in Table IV. For commercial superstructure the rates are Rs 3,500 per square foot for a basement, Rs 3,800 for the ground floor and Rs 4,000 for the first floor and above. Residential superstructure depends on age: up to 10 years Rs 2,600 / 2,300 / 2,100 (basement, ground, first floor and above), falling to Rs 500 / 450 / 400 at 16 years or more.</p>
<p><strong>Example.</strong> A 2 marla commercial plot in University Town with a 450 square foot ground floor shop: land 2 × 9,030,361 = Rs 18,060,722, building 450 × 3,800 = Rs 1,710,000, total about Rs 19.77 million. Section 68(6) makes the FBR value the floor for advance tax on purchase (section 236K) and for explaining the money under section 111. Our {a(X["val"], "valuation guide")} covers the national picture and {a(X["ptt"], "transfer tax rates")} the current percentages.</p>

<h2 id="cases">Three Peshawar Situations We See</h2>
<p><strong>A clinic in Hayatabad, in rented premises.</strong> Section 155(3)(via) of the Income Tax Ordinance names "a hospital, a clinic or a maternity home" among the persons who must deduct income tax from rent paid. A doctor who registers a clinic as a sole proprietorship becomes a withholding agent for the clinic's rent from the first payment, and must deposit the tax and file the statement. See our {a(X["wht"], "withholding duties guide")}.</p>
<p><strong>A wholesaler in the old city selling to companies.</strong> When a company pays for goods, section 153(1)(a) requires it to deduct income tax (5.5% for a seller other than a company). Register before invoicing, give the buyer your NTN, and collect the deduction certificates for your return.</p>
<p><strong>A consultant or salon owner in University Town.</strong> Here both systems apply: FBR for income tax and the KP Act for services if the service is taxable. Apply for the provincial registration before you start, because section 29(6) counts the fifteen days backwards from the day you become liable.</p>

<h2 id="offices">DNFBPs in Peshawar</h2>
<p>Estate agents in Hayatabad or DHA Peshawar and jewellers in the city bazaars have anti-money laundering duties as DNFBPs. {a(S_1497[1], "S.R.O. 1497(I)/2026")} names a Director (DNFBPs) for Khyber Pakhtunkhwa, covering the jurisdictions of RTO Peshawar and RTO Abbottabad. Register as a DNFBP alongside the business: see {a("/blogs/dnfbp-registration-peshawar-kp", "DNFBP registration in Peshawar and KP")} and {a(X["dnfbpsp"], "our sole proprietor DNFBP guide")}.</p>

<h2 id="steps">Peshawar Checklist</h2>
<ol>
<li>CNIC, own mobile number and email, premises papers and the latest electricity bill.</li>
<li>IRIS registration and business profile (trade name, activity, Peshawar address).</li>
<li>Business bank account in the trade name.</li>
<li>KP services registration at least fifteen days before you start a taxable service.</li>
<li>DNFBP registration if you deal in property or precious metals and stones.</li>
<li>Records from day one (section 174) and the annual return with a {a(X["ws"], "wealth statement")}.</li>
</ol>
""",
    faqs=[
        ("When must a Peshawar service business apply for KP registration?",
         "Section 29(6) of the KP Sales Tax on Services Act 2022 requires the application not later than fifteen days before the day the person becomes liable to be registered."),
        ("What happens if I do not register under the KP Act?",
         "Section 31 allows compulsory registration by written order after advance notice and a hearing, and the person is treated as registered from the date of liability. The order is appealable."),
        ("Where is RTO Peshawar?",
         "Tax House, Jamrud Road, Peshawar (091-9216138, 091-9216834), according to FBR's field office directory."),
        ("What is FBR's value for a commercial plot in University Town?",
         "S.R.O. 1710(I)/2024 values commercial property in University Town (S.No. 340) at Rs 9,030,361 per marla and residential at Rs 1,755,881."),
        ("Is Hayatabad valued phase by phase?",
         "No. S.R.O. 1710(I)/2024 gives one row for all phases of Hayatabad Township (S.No. 365): Rs 4,017,000 per marla commercial and Rs 1,287,500 residential."),
    ],
    sources=[S_ITO, S_IRIS, S_KP, S_PSH, S_RTO, S_1497, S_PBS_K, S_VALIDX],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), (X["kpra"], "KPRA registration guide"),
             ("/blogs/ntn-registration-peshawar", "NTN registration in Peshawar"), ("/blogs/tax-consultant-university-town-peshawar", "Tax consultant in University Town")],
)

# ───────────────────────────── FAISALABAD ─────────────────────────────
FSD = post(
    slug="sole-proprietorship-registration-faisalabad",
    title="Sole Proprietorship Registration Faisalabad 2026: NTN & PRA",
    h1="Sole Proprietorship Registration in Faisalabad 2026: NTN, PRA, RTO Faisalabad and FBR Values for the Clock Tower Bazaars",
    crumb="Sole Proprietorship Faisalabad",
    description="Register a business in Faisalabad: NTN on IRIS, PRA for services, RTO Faisalabad, the Rs 100m turnover rule and FBR values for Katchery and Rail Bazar.",
    keywords="sole proprietorship registration faisalabad, business registration faisalabad, ntn faisalabad business, rto faisalabad jail road, rail bazar faisalabad fbr value, pra registration faisalabad",
    read="12 min read",
    banner="In Faisalabad's main bazaars FBR values a marla of commercial land at over Rs 29 million. Know the figure before you buy.",
    tldr=("A Faisalabad sole proprietorship is registered with FBR under section 181 of the Income Tax Ordinance (CNIC as NTN) and handled by "
          "RTO Faisalabad, opposite Allied Hospital, Jail Road. Service businesses also register with PRA, where one registration can cover several "
          "Punjab outlets with central billing (rule 2(2)). FBR's S.R.O. 1688(I)/2024 values commercial land around the Clock Tower per marla: "
          "Main Katchery Bazaar Rs 34,155,000, Main Rail Bazar Rs 32,447,250, Main Aminpur, Chiniot and Montgomery Bazars Rs 29,885,625. Once your "
          "turnover reaches Rs 100 million in any preceding tax year, section 153(7) makes you a withholding agent."),
    lead=("Faisalabad district had 9,075,819 people in Census 2023, and Faisalabad City tehsil alone 3,691,999 on 168 square kilometres. Most of its "
          "traders, cloth merchants, workshop owners and suppliers to the mills start as sole proprietors. Registration is simple; the decisions around "
          "it (which authority, which values, when you become a withholding agent) are where a Faisalabad business needs care."),
    answers={
        "register": "Register on IRIS under section 181; the business is added to your CNIC-based NTN with trade name, activity and Faisalabad address.",
        "pra": "Services taxable in Punjab need PRA registration; several shops with central billing can share one registration.",
        "bazaars": "FBR prices Faisalabad by khasra and road; the Clock Tower bazaars carry the highest commercial values per marla in the district.",
        "agent": "From Rs 100 million turnover in any preceding tax year an individual becomes a prescribed person who must deduct tax on payments.",
        "selling": "Suppliers to companies have tax deducted from their payments under section 153, so the NTN and activity must be right from the start.",
        "steps": "NTN, bank account, PRA if a taxable service, DNFBP if property or gold, then records and annual returns.",
    },
    svc=svc("Faisalabad Registration, Handled End to End",
            "We register your business on IRIS, add PRA registration if you provide a service, and set up the records and withholding routine a Faisalabad trader or supplier needs.",
            ["NTN with trade name, activity and Faisalabad address",
             "Bank account letter in the business name",
             "PRA registration for taxable services, covering all your Punjab outlets",
             "Withholding agent setup once turnover reaches Rs 100 million",
             "Annual return, wealth statement and withholding statements"],
            ["Selling to mills without the right NTN details leads to higher deductions",
             "Missing the Rs 100 million threshold leaves you liable for tax you did not deduct",
             "Buying a bazaar shop below FBR value still taxes you on the FBR value"],
            "Setting up a business in Faisalabad?", "Register my Faisalabad business",
            fee="Sole proprietorship registration Rs 5,000, NTN alone Rs 2,000 and PRA registration Rs 5,000 on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Send your CNIC, the business address in Faisalabad and what you trade or supply; we reply with the steps and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Faisalabad mein apna business sole proprietorship ke taur par register karwana hai.",
    about=ito("68", "153", "181"),
    body=f"""
<h2 id="register">Registering With FBR in Faisalabad</h2>
<p>Under section 181 of the {a(S_ITO[1], "Income Tax Ordinance")} every taxpayer registers in the prescribed form, and for individuals section 181(4) makes the CNIC the NTN. On {a(S_IRIS[1], "IRIS")} the business is added to that registration: trade name, principal activity (wholesale cloth, yarn trading, a workshop, a pharmacy) and the full address. The file is held by RTO Faisalabad, opposite Allied Hospital, Jail Road (041-9210386-91, 041-9210115, 041-9210397), according to FBR's {a(S_RTO[1], "field office directory")}. The Directorate of Intelligence and Investigation (Inland Revenue) also sits in Faisalabad, at the Income Tax Complex on Jail Road.</p>
<p>If you trade from more than one place, say a shop in Karkhana Bazar and a godown on Sargodha Road, record both addresses. Banks, PRA and customers deducting tax will each check them.</p>

<h2 id="pra">PRA for Faisalabad Service Businesses</h2>
<p>A salon on Susan Road, a consultancy in People's Colony or a repair workshop provides a service that Punjab may tax under the {a(S_PRA_A[1], "Punjab Sales Tax on Services Act 2012")}. Two rules from PRA's {a(S_PRA_R[1], "Registration Rules 2012")} suit Faisalabad's multi-outlet businesses:</p>
<ul>
<li><strong>One registration for several outlets.</strong> Rule 2(2) allows a single registration for a business with more than one place of business in Punjab where billing or accounting is centralised; all the places are listed in it.</li>
<li><strong>Provisional certificate.</strong> Under rule 3(1) a provisional registration certificate is issued on applying. Keep it until the final certificate is issued.</li>
</ul>
<p>We do {a(X["pra"], "PRA registration")} for Rs 5,000. A business that only sells goods has no PRA registration for that activity; its sales tax registration, if needed, is federal ({a(X["strn"], "STRN, Rs 3,000")}).</p>

<h2 id="bazaars">FBR Values in Faisalabad's Bazaars</h2>
<p>Faisalabad's table, {a(S_FSD[1], "S.R.O. 1688(I)/2024")} of 29 October 2024 (replacing S.R.O. 1603(I)/2022), is one of the most detailed in the country: values are set by mauza, road and often khasra, in rupees per marla. Commercial rows for the city's main trading streets, all in Faisalabad City tehsil, read from the notification:</p>
{table(["Location (FBR S.No.)", "Commercial open plot", "Commercial built-up"], [
    ["Main Katchery Bazaar (46631)", "34,155,000", "34,668,000"],
    ["Main Rail Bazar (46630)", "32,447,250", "32,960,250"],
    ["Main Bhawana Bazaar (46629)", "31,593,375", "32,106,375"],
    ["Main Aminpur, Chiniot and Montgomery Bazars (46626-46628)", "29,885,625", "30,398,625"],
    ["Liaqat Road (46564)", "10,246,500", "10,759,500"],
    ["Shops in small D-Ground, People's Colony (46560)", "10,120,000", "10,633,000"],
    ["Satyana Road commercial, Batala Colony (46548)", "9,392,625", "9,905,625"],
    ["Main road, Iqbal Stadium to Millat Chowk (46485)", "5,550,188", "6,063,188"],
])}
<p>{a(S_651[1], "S.R.O. 651(I)/2026")} of 21 April 2026 substituted values for a list of other serial numbers (in the 28,686 to 49,733 range, none of the rows above). Always check whether your khasra appears in that amendment before relying on the 2024 figure.</p>
<p><strong>What it means.</strong> A 1.5 marla built-up shop on Main Rail Bazar has an FBR value of about Rs 49.4 million (1.5 × 32,960,250). Section 68(6) makes that the minimum value for advance tax under section 236K when you buy, under section 236C when you sell, and for explaining the source of the money under section 111. See our {a(X["val"], "valuation guide")} and {a(X["ptt"], "transfer tax rates")}.</p>

<h2 id="selling">Selling to Mills and Companies</h2>
<p>Many Faisalabad sole proprietors supply companies: yarn, chemicals, packing material, transport or job work. When a company pays you, it deducts income tax under section 153(1): for goods supplied by a person other than a company the rate is 5.5%, and for contracts 8%. The deduction is adjusted against your tax or is minimum tax depending on the case. Two practical points follow. Your NTN, trade name and activity on IRIS must match your invoices, or the buyer may apply the higher rate for persons not on the Active Taxpayers List. And keep every deduction certificate; your return claims them. Our {a(X["adv"], "advance tax guide")} explains how the credits work.</p>

<h2 id="agent">When You Become a Withholding Agent: Rs 100 Million</h2>
<p>A growing trader eventually has to deduct tax as well as suffer it. Section 153(7)(i)(i), quoted at the top of this page, makes an individual a "prescribed person" once turnover is Rs 100 million or more "in any of the preceding tax years". From then on you deduct tax when you pay suppliers for goods, services and contracts, deposit it and file withholding statements. The test looks back: one year at or above Rs 100 million keeps you in. Our {a(X["wht"], "withholding duties guide")} sets out the monthly routine.</p>

<h2 id="records">Records a Faisalabad Trader Should Keep</h2>
<p>Section 174(1) requires every taxpayer to maintain the prescribed accounts, documents and records in Pakistan, and section 174(3) requires them to be kept for six years after the tax year. For a cloth or yarn trader in the bazaars that usually means: a sales register or invoice copies with buyer names, purchase bills from mills and wholesalers, the godown stock record, the business bank statement, rent receipts, and every withholding certificate received from buyers. Cash is the weak point: section 21(l) disallows certain expenses paid in cash above prescribed limits, so pay suppliers and rent through the bank wherever you can. Our {a(X["cash"], "guide to the cash payment rules")} explains the limits, and {a(X["rec"], "the records guide")} gives a full list.</p>

<h2 id="steps">Faisalabad Checklist</h2>
<ol>
<li>CNIC, own mobile and email, shop or godown papers and electricity bill.</li>
<li>IRIS registration and business profile; every trading address recorded.</li>
<li>Business bank account in the trade name.</li>
<li>PRA registration if you provide a taxable service; DNFBP registration with the Lahore directorate if you deal in property or gold (S.R.O. 1497(I)/2026 covers RTO Faisalabad there; see {a(X["dnfbpsp"], "our DNFBP guide")}).</li>
<li>Records under section 174 and an annual return; section 114(1)(b)(vii) applies to anyone who has an NTN.</li>
</ol>
""",
    faqs=[
        ("Where is RTO Faisalabad?",
         "FBR's field office directory gives Regional Tax Office Faisalabad opposite Allied Hospital, Jail Road, Faisalabad (041-9210386-91, 041-9210115, 041-9210397)."),
        ("What is FBR's value for a shop in Rail Bazar, Faisalabad?",
         "S.R.O. 1688(I)/2024 values commercial built-up property on Main Rail Bazar (S.No. 46630) at Rs 32,960,250 per marla and a commercial open plot at Rs 32,447,250."),
        ("I have two shops in Faisalabad. Do I need two PRA registrations?",
         "Not if billing or accounting is centralised in Punjab. Rule 2(2) of PRA's Registration Rules 2012 allows one registration with both places listed."),
        ("When does a sole proprietor have to deduct withholding tax?",
         "Under section 153(7)(i)(i), an individual with turnover of Rs 100 million or more in any of the preceding tax years is a prescribed person who must deduct tax on payments for goods, services and contracts."),
        ("I already file a return as an employee. Do I register again for my Faisalabad shop?",
         "No. Your CNIC is already your NTN under section 181(4). Log in to IRIS with the same account and add a business profile with the trade name, activity and shop address; the next return then includes the business income."),
        ("Do cloth traders in Faisalabad need PRA registration?",
         "Not for selling cloth: PRA taxes services, not goods. A trader who also provides a taxable service, such as commission agency or transport, should check that service against the Punjab Act."),
        ("Did the 2026 amendment change the bazaar values?",
         "S.R.O. 651(I)/2026 substituted values for a list of other serial numbers; the Clock Tower bazaar rows quoted here are not among them."),
    ],
    sources=[S_ITO, S_IRIS, S_RTO, S_FSD, S_651, S_PRA_A, S_PRA_R, S_1497, S_PBS_P],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), (X["prasp"], "PRA registration for sole proprietors"),
             ("/blogs/ntn-registration-faisalabad", "NTN registration in Faisalabad"), ("/blogs/tax-consultant-d-ground-faisalabad", "Tax consultant in D-Ground")],
)

# ───────────────────────────── SIALKOT ─────────────────────────────
SKT = post(
    slug="sole-proprietorship-registration-sialkot",
    title="Sole Proprietorship Registration Sialkot 2026: NTN & Export",
    h1="Sole Proprietorship Registration in Sialkot 2026: NTN, Exporter Tax Under Section 154, PRA and FBR Values for Paris Road",
    crumb="Sole Proprietorship Sialkot",
    description="Register a Sialkot sole proprietorship: NTN on IRIS, s.154 tax on export proceeds, PRA for services, RTO Sialkot on Kutchery Road and FBR values for Paris Road.",
    keywords="sole proprietorship registration sialkot, business registration sialkot, exporter ntn sialkot, section 154 export tax, rto sialkot kutchery road, paris road sialkot fbr value",
    read="11 min read",
    banner="For a Sialkot exporter, tax is deducted by the bank when export proceeds are realised. Registration details decide how that credit flows.",
    tldr=("A Sialkot business owned by one person is registered with FBR on IRIS under section 181 of the Income Tax Ordinance, with your CNIC as "
          "NTN, and is handled by RTO Sialkot on Kutchery Road. Exporters of goods have tax deducted by the bank under section 154(1) when foreign "
          "exchange proceeds are realised, at 1.25% under Division IV of Part III of the First Schedule; exporters of services fall under section "
          "154A. Service businesses in Sialkot register with PRA, where one application can cover all your services (rule 2(3)). FBR's S.R.O. "
          "1712(I)/2024 values a commercial open plot on main Paris Road at Rs 40,930 per square foot."),
    lead=("Sialkot district had 4,499,394 people in Census 2023 and Sialkot tehsil 2,088,201, and the city's surgical instrument, sports goods and "
          "leather makers sell largely abroad. Many began as sole proprietors and still are. This guide covers what registration means for a Sialkot "
          "business, with most attention on the two things that differ here: export proceeds and the FBR values for the city's commercial roads."),
    answers={
        "register": "Register on IRIS under section 181 with your CNIC, add the trade name, activity and Sialkot address, then open the business account.",
        "export": "Banks deduct tax from export proceeds under section 154(1) at 1.25%; services exports have their own section, 154A.",
        "pra": "If you provide a taxable service in Punjab, register with PRA; one application covers all your services.",
        "values": "S.R.O. 1712(I)/2024 prices Sialkot per square foot, with main and behind rows for each road.",
        "selling": "Selling or transferring a PRA-registered business needs the Commissioner's prior permission (rule 14).",
        "steps": "NTN, bank account, export registration if you export, PRA if a taxable service, DNFBP if property or gold, then returns.",
    },
    svc=svc("Sialkot Registration for Traders and Exporters",
            "We register the business on IRIS, set up export registration where you sell abroad, and add PRA registration for services, so the bank's deductions and your return match.",
            ["NTN with trade name, export activity and Sialkot address",
             "Bank account letter for the business account",
             "Import and export registration (WeBOC) where you ship goods",
             "PRA registration for taxable services",
             "Annual return claiming the section 154 deductions"],
            ["Proceeds realised in a personal account can be hard to link to the business",
             "Wrong activity details lead to mismatched deductions at the bank",
             "Selling a PRA-registered business without permission breaches rule 14"],
            "Exporting or opening a business in Sialkot?", "Register my Sialkot business",
            fee="Sole proprietorship registration Rs 5,000, NTN alone Rs 2,000, PRA registration Rs 5,000 and import/export registration from Rs 10,000 on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Send your CNIC, business address in Sialkot and whether you export goods or services; we reply with the steps and fixed fee.",
    wa_text="Assalam o Alaikum, mujhe Sialkot mein sole proprietorship register karwani hai, export ka kaam hai.",
    about=ito("68", "154", "154A", "181"),
    body=f"""
<h2 id="register">Registering the Business</h2>
<p>Section 181 of the {a(S_ITO[1], "Income Tax Ordinance")} requires every taxpayer to register in the prescribed form, and section 181(4) uses an individual's CNIC as the NTN. On {a(S_IRIS[1], "IRIS")} you add the business: trade name, principal activity (manufacture of surgical instruments, sports goods, leather garments, or trading) and the Sialkot address. FBR's {a(S_RTO[1], "field office directory")} gives the Regional Tax Office Sialkot at Kutchery Road (052-9250401, 052-9250402).</p>
<p>For DNFBP purposes, {a(S_1497[1], "S.R.O. 1497(I)/2026")} places RTO Sialkot under the Director (DNFBPs), Lahore, so a Sialkot estate agent or jeweller registers with that directorate; see {a(X["dnfbpsp"], "our DNFBP guide for sole proprietors")}.</p>

<h2 id="export">Exporting as a Sole Proprietor: Section 154</h2>
<p>Section 154(1), quoted at the top of this page, puts the deduction on the bank: every authorised dealer in foreign exchange deducts tax "at the time of realisation of foreign exchange proceeds on account of the export of goods by an exporter", at the rate in Division IV of Part III of the First Schedule. For export of goods that rate is 1.25%.</p>
<p>Three consequences for a one-owner exporter:</p>
<ul>
<li><strong>Your registration must match the bank's records.</strong> The proceeds should be realised in the business account opened in the trade name with your NTN, so that the deduction is credited to the right person.</li>
<li><strong>Customs registration is separate.</strong> Shipping goods needs registration on Pakistan Single Window/WeBOC in addition to the NTN; we do {a(X["ie"], "import and export registration")} from Rs 10,000.</li>
<li><strong>Service exports are a different section.</strong> A Sialkot software house or design studio paid from abroad falls under section 154A: 0.25% for PSEB-registered IT and IT-enabled exporters for tax years 2024 to 2029 and 1% for other services exports, with the option to opt out each year under section 154A(3).</li>
</ul>
<p>Our {a(X["exp"], "exporters tax guide")} explains how these deductions interact with the return.</p>

<h2 id="jobwork">Job-Work Suppliers to Sialkot Exporters</h2>
<p>Not every Sialkot sole proprietor exports directly. Many stitch, print, embroider or wash for an exporter who ships the finished goods. Section 153(2) reaches that chain: "every exporter or an export house" paying a resident person "for rendering of or providing services of stitching, dying, printing, embroidery, washing, sizing and weaving" deducts tax from the gross amount at the rate in Division IV of Part III of the First Schedule, at the time of payment. Section 153(7) confirms that an exporter or export house is a prescribed person for this purpose.</p>
<p>For a job-work unit this means three things. Register the business under its own trade name before the first bill, because the exporter will ask for the NTN to issue the deduction certificate. Ask for that certificate every time; it is your proof of tax paid when you file. And keep the job cards, delivery challans and bank receipts together for each exporter, since an FBR query about one exporter's deductions is usually answered from exactly those papers.</p>
<p>Suppliers of goods (leather, steel, packing) to an exporter or a company face a different deduction: section 153(1)(a) on sale of goods, 5.5% for a seller who is not a company. Make sure your invoices show the trade name and NTN exactly as on IRIS.</p>

<h2 id="pra">PRA for Sialkot Service Businesses</h2>
<p>Services provided in Punjab are taxed under the {a(S_PRA_A[1], "Punjab Sales Tax on Services Act 2012")}. If you provide more than one taxable service, for example courier booking and packaging, rule 2(3) of PRA's {a(S_PRA_R[1], "Registration Rules 2012")} lets all of them go on one application and one certificate. If you later sell the business, rule 14(1) says a registered business "shall not be sold or disposed off without prior permission from the Commissioner", and the buyer needs a registration of its own. We do {a(X["pra"], "PRA registration")} for Rs 5,000; PRA itself charges no fee (rule 15).</p>

<h2 id="values">FBR Values on Sialkot's Commercial Roads</h2>
<p>Sialkot's table, {a(S_SKT[1], "S.R.O. 1712(I)/2024")} of 29 October 2024 (replacing S.R.O. 364(I)/2022), prices property per square foot and separates main-road frontage from property behind it. Commercial rows read from the notification:</p>
{table(["Road (FBR S.No.)", "Commercial open plot", "Commercial built-up"], [
    ["Paris Road, Railway Phattak to Nullah Bhed, main (706)", "40,930", "44,930"],
    ["Paris Road, Railway Phattak to Nullah Bhed, behind (704)", "15,281", "19,281"],
    ["Defence Road, Sublime Chowk to end of TMA ex-corporation limits towards Pul Aik, main (259)", "24,012", "28,012"],
    ["Defence Road, same stretch, behind (257)", "14,862", "18,862"],
    ["Allama Iqbal Road, Faisal Chowk to Ghanta Ghar Chowk to Aziz Shaheed Road (18)", "23,909", "27,909"],
    ["Abbot Road, Chowk FBR office to Chowk Dara Araian, behind (3)", "19,577", "23,577"],
])}
<p>Two amendments apply to other rows: {a(S_256[1], "S.R.O. 256(I)/2026")} (11 February 2026) changed serial number 6, and {a(S_662[1], "S.R.O. 662(I)/2026")} (22 April 2026) substituted fifteen rows, including Canal City, City Villas Housing Society Harar and Diamond City. None of the rows above is affected.</p>
<p><strong>What it means.</strong> A 250 square foot built-up shop on main Paris Road has an FBR value of about Rs 11.2 million (250 × 44,930); behind the main road the same shop is about Rs 4.8 million. Under section 68(6) that value is the minimum for advance tax under section 236K or 236C and for explaining the investment under section 111. See our {a(X["val"], "valuation guide")}.</p>

<h2 id="name">Trade Name, Bank Account and Buyers Abroad</h2>
<p>A foreign buyer, a bank's trade desk and FBR will each see your business name, and they should all see the same one. Choose the trade name before you register, use it on the IRIS business profile, the bank account title, the export documents and the invoices, and keep the CNIC holder (you) as the sole owner on all of them. If a family member signs cheques, record the authority with the bank rather than changing the account title. When the business grows to the point where partners or outside investment come in, a sole proprietorship cannot take them; see {a(X["secpvs"], "sole proprietorship versus a company")} and {a(X["conv"], "converting to a private limited company")} for the tax consequences of moving assets.</p>

<h2 id="steps">Sialkot Checklist</h2>
<ol>
<li>CNIC, own mobile and email, factory or shop papers and the latest electricity bill.</li>
<li>IRIS registration and business profile with the exact Sialkot address.</li>
<li>Business bank account in the trade name, used for export proceeds.</li>
<li>WeBOC registration for goods exporters; PRA registration for taxable services; DNFBP registration for property and gold dealers.</li>
<li>Records under section 174 and an annual return; section 114(1)(b)(vii) applies to anyone who holds an NTN, and the return claims the section 154 deductions.</li>
</ol>
""",
    faqs=[
        ("How much tax does the bank deduct from my export proceeds?",
         "Under section 154(1) the authorised dealer deducts tax at the rate in Division IV of Part III of the First Schedule when proceeds are realised; for export of goods it is 1.25%."),
        ("I export services from Sialkot. Does section 154 apply?",
         "No. Export of services is under section 154A: 0.25% for PSEB-registered IT and IT-enabled exporters (tax years 2024 to 2029) and 1% for other services, with a yearly opt-out under section 154A(3)."),
        ("Where is RTO Sialkot?",
         "FBR's field office directory gives the Regional Tax Office Sialkot on Kutchery Road, Sialkot (052-9250401, 052-9250402)."),
        ("What is the FBR value on Paris Road, Sialkot?",
         "S.R.O. 1712(I)/2024 values main Paris Road (Railway Phattak to Nullah Bhed, S.No. 706) at Rs 40,930 per square foot for a commercial open plot and Rs 44,930 built-up."),
        ("Can I sell my PRA-registered business to someone else?",
         "Only with the Commissioner's prior permission under rule 14(1) of PRA's Registration Rules 2012, and the buyer needs its own registration."),
    ],
    sources=[S_ITO, S_IRIS, S_RTO, S_SKT, S_256, S_662, S_PRA_A, S_PRA_R, S_1497, S_PBS_P],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), (X["exp"], "Tax filing for exporters"),
             ("/blogs/ntn-registration-sialkot", "NTN registration in Sialkot"), ("/blogs/paris-road-sialkot", "Tax consultant on Paris Road, Sialkot")],
)
