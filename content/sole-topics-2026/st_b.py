from st_common import *  # noqa: F401,F403
from st_common import a, table, post, svc, ito, law, X, ITO, S_ITO, S_IRIS, S_ATL, FEE_RET

# ───────────────────────────── 5. PRE-COMMENCEMENT ─────────────────────────────
PRE = post(
    slug="sole-proprietor-pre-commencement-expenses-pakistan",
    title="Pre-Commencement Expenses for a New Business (s.25)",
    h1="Pre-Commencement Expenses for a New Sole Proprietorship in Pakistan: What Counts Under Section 25 and the 20% a Year Write-Off",
    crumb="Pre-Commencement Expenses",
    description="Money spent before a business opens is deductible under section 25 at 20% a year over five years. What qualifies, what does not, and how to claim it.",
    keywords="pre-commencement expenditure pakistan, section 25 income tax ordinance, startup costs tax deduction pakistan, business setup expenses fbr, new business expenses before opening, amortisation 20 percent",
    read="10 min read",
    banner="Rent during fit-out, a market survey, trial batches: money spent before opening day is not lost for tax, it is spread over five years.",
    tldr=("Section 25 of the Income Tax Ordinance lets a business deduct pre-commencement expenditure: money spent before the business starts, "
          "wholly and exclusively to earn taxable income, including feasibility studies, prototypes and trial production. It is written off "
          "on a straight-line basis at 20% a year under Part III of the Third Schedule, so over five tax years, and the total can never exceed "
          "what was spent. Land is excluded, and so are machinery, furniture, vehicles and intangibles, which have their own depreciation and "
          "amortisation rules. Register your NTN before you spend, pay through the bank, and keep a dated list of every cost incurred before "
          "opening day."),
    lead=("Every new shop, clinic, workshop or restaurant spends for months before the first customer walks in: rent for an empty unit, salaries "
          "for staff being trained, a market survey, trial batches that are thrown away. Owners often assume these costs vanish because there "
          "was no income to set them against. The Income Tax Ordinance says otherwise. This guide explains section 25 for a one-owner business, "
          "with a full example of a bakery that took four months to open."),
    answers={
        "what": "Costs incurred before the business starts, wholly to earn taxable income, such as surveys, trial production and pre-opening rent.",
        "notin": "Land, and anything depreciated or amortised under sections 22 or 24, such as ovens, furniture, vehicles and software.",
        "rate": "20% a year on a straight-line basis, so the cost is deducted over five tax years starting with the first year of business.",
        "example": "A bakery's Rs 1,300,000 of pre-opening costs gives a deduction of Rs 260,000 in each of five tax years.",
        "records": "Keep a dated schedule, invoices in your name, bank proof and supplier NTNs from before opening day.",
    },
    svc=svc("Start Your Business With Clean Tax Records",
            "We register the business before you spend, separate pre-commencement costs from capital assets, set up the five-year schedule, and claim it in each return.",
            ["NTN and business registration before the first payment",
             "Schedule separating pre-commencement costs, depreciable assets and intangibles",
             "Five-year amortisation schedule under section 25",
             "First return filed with the opening balance sheet",
             "Wealth statement showing the capital you put in"],
            ["Costs paid in cash or to suppliers without NTNs are harder to prove and may be partly disallowed",
             "Claiming all pre-opening costs in year one overstates the deduction",
             "Mixing capital items into section 25 loses the right depreciation rate"],
            "Opening a new business?", "Set up my new business",
            fee="Sole proprietorship registration Rs 5,000 and sole proprietor return Rs 5,000, both on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Tell us what you are opening and send your list of spending so far; we sort it into section 25, depreciation and intangibles.",
    wa_text="Assalam o Alaikum, main naya business shuru kar raha hoon. Opening se pehle ke kharche tax mein kaise claim hon? Rehnumai kar dein.",
    about=ito("20", "21", "22", "23", "24", "25"),
    body=f"""
<h2 id="what">What Section 25 Covers</h2>
<p>{law("25(1)")} says "A person shall be allowed a deduction for any pre-commencement expenditure in accordance with this section." The definition in {law("25(5)")} is the key: pre-commencement expenditure "means any expenditure incurred before the commencement of a business wholly and exclusively to derive income chargeable to tax, including the cost of feasibility studies, construction of prototypes, and trial production activities".</p>
<p>So a cost qualifies when three things are true: it was incurred before the business started, it was for this business and nothing personal, and the business is one whose income will be taxable. Typical examples for a sole proprietor:</p>
<ul>
<li>Market research, a feasibility report or a consultant's study before deciding on a location;</li>
<li>Rent and utility bills for the premises during fit-out, before opening;</li>
<li>Salaries of staff hired and trained before opening;</li>
<li>Trial production: raw material for test batches, samples made and discarded;</li>
<li>Building a prototype of a product before manufacturing starts;</li>
<li>Launch advertising and printed material paid for before opening;</li>
<li>Professional fees for registration and setting up the books.</li>
</ul>
<p>{law("20(2)")} confirms the route: where expenditure "is pre-commencement expenditure, the person must depreciate or amortise the expenditure in accordance with sections 22, 23, 24 and 25." It is not a one-time expense in the opening year.</p>

<h2 id="notin">What Is Not Pre-Commencement Expenditure</h2>
<p>Section 25(5) ends with an exclusion: it "shall not include any expenditure which is incurred in acquiring land, or which is depreciated or amortised under section 22 or 24." That removes:</p>
{table(["Spent before opening", "Treatment", "Rule"], [
    ["Plot or land for the business", "Not deductible; land is not depreciable", "s.25(5), s.22(13)(b)"],
    ["Ovens, machinery, generator", "Depreciation, plus 25% initial allowance on new plant and machinery", "ss.22, 23; Third Schedule"],
    ["Furniture, shelves, counters, fittings", "Depreciation at 15%; no initial allowance", "s.22; s.23(5)(b)"],
    ["Delivery vehicle", "Depreciation, cost cap for passenger vehicles", "s.22(13)(a)"],
    ["Software licence, franchise fee, trademark", "Amortisation over useful life", "s.24"],
    ["Security deposit to landlord", "Not an expense; an asset you get back", "Balance sheet item"],
    ["Owner's personal costs", "Not deductible", "s.21(h)"],
])}
<p>And {law("25(4)")} prevents double counting: "No deduction shall be allowed under this section where a deduction has been allowed under another section of this Ordinance for the entire amount of the pre-commencement expenditure in the tax year in which it is incurred."</p>

<h2 id="rate">The 20% Straight-Line Rate</h2>
<p>{law("25(2)")}: pre-commencement expenditure "shall be amortized on a straight-line basis at the rate specified in Part III of the Third Schedule." Part III of the Third Schedule reads: "The rate of amortisation of pre-commencement expenditure under section 25 shall be 20%." Straight-line means the same amount each year, 20% of the original total, so the cost is spread over five tax years.</p>
<p>{law("25(3)")} sets the ceiling: the total allowed "in the current tax year and all previous tax years ... shall not exceed the amount of the expenditure." There is no day-count rule in section 25 (unlike section 24(6) for intangibles), so the law states an annual rate without apportioning it for the part of the year the business ran.</p>
<p>When does a business "commence"? The Ordinance does not define it in section 25. In practice we take the date the business opened to customers or began commercial production, which is also the test section 23(1) uses for initial allowance ("the tax year in which commercial production is commenced"). Write the date down and keep evidence: the first sale invoice, the opening announcement, the first production record.</p>

<h2 id="example">Example: A Bakery That Took Four Months to Open</h2>
<p>Sana leases a shop in February 2026 and opens her bakery on 1 June 2026, in tax year 2026. Before opening she spends:</p>
{table(["Item", "Rs", "Treatment"], [
    ["Market survey of three locations", "150,000", "Section 25"],
    ["Rent and electricity, February to May", "300,000", "Section 25"],
    ["Salaries of two bakers during training", "400,000", "Section 25"],
    ["Trial batches, ingredients discarded", "250,000", "Section 25"],
    ["Launch flyers and social media ads before opening", "200,000", "Section 25"],
    ["Total pre-commencement expenditure", "1,300,000", "20% a year"],
    ["Deck oven and mixer (new)", "1,800,000", "Initial allowance 25% + depreciation 15%"],
    ["Display counters and shelves", "500,000", "Depreciation 15%"],
    ["Security deposit to landlord", "200,000", "Not deductible"],
])}
<p>The section 25 deduction is Rs 1,300,000 x 20% = Rs 260,000 in each of tax years 2026, 2027, 2028, 2029 and 2030, totalling Rs 1,300,000. In June 2026 the bakery probably makes a loss once this, the depreciation and initial allowance are deducted; that loss is carried forward under section 57, and the part caused by depreciation and initial allowance under section 57(4) has no time limit. See {a("/blogs/sole-proprietor-business-loss-carry-forward-pakistan", "business loss carry forward")}.</p>

<h2 id="records">Proving the Costs Later</h2>
<p>Pre-commencement costs are claimed for five years, so they are tested in audits long after the receipts have faded. Build the file now:</p>
<ol>
<li><strong>Register first.</strong> Get your NTN and add the business on IRIS before you start spending, so invoices and the lease are in your name. Our {a(X["soleh"], "sole proprietorship registration guide")} covers the steps.</li>
<li><strong>Pay through the bank.</strong> Section 21(l) disallows expenditure over Rs 250,000 under a single account head paid other than through the banking channel, with exceptions for small payments and utilities. A business account opened early keeps the trail clean.</li>
<li><strong>Buy from NTN holders.</strong> Section 21(q), substituted by the Finance Act 2025, disallows ten per cent of "claimed expenditure made attributable to purchases made from persons who are not National Tax Number holders". Note each supplier's NTN on the schedule. Details are in our {a(X["cash"], "section 21 cash and purchase rules guide")}.</li>
<li><strong>Keep a dated schedule:</strong> date, supplier, item, amount, mode of payment, and which rule (25, 22, 23 or 24) applies.</li>
<li><strong>Withhold where required.</strong> If you are a withholding agent, tax not deducted can lead to disallowance under section 21(c). Most new sole proprietors are not yet prescribed persons, but check before paying large contracts.</li>
</ol>
<p>The capital you put in to fund these costs shows in your first {a(X["ws"], "wealth statement")}; its source (savings, a family gift through the bank, a bank loan) must be explainable.</p>
""",
    faqs=[
        ("Can I deduct expenses I paid before my shop opened?",
         "Yes, if they were incurred wholly and exclusively for the business. Section 25 treats them as pre-commencement expenditure, deducted at 20% a year over five tax years, not all in the first year."),
        ("What rate applies to pre-commencement expenditure?",
         "20% on a straight-line basis, under section 25(2) and Part III of the Third Schedule. The total deduction can never exceed the amount spent."),
        ("Is the cost of a plot for my business pre-commencement expenditure?",
         "No. Section 25(5) excludes 'any expenditure which is incurred in acquiring land'. Land is not depreciable either."),
        ("Is machinery bought before opening a section 25 cost?",
         "No. Machinery, furniture and vehicles are depreciated under section 22 (with initial allowance on new plant under section 23), so section 25(5) excludes them."),
        ("When does the five-year write-off start?",
         "From the tax year the business commences. We use the date the business opened to customers or began commercial production, and keep evidence of that date."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["soleh"], "Sole proprietorship registration in Pakistan"), (X["dep"], "Depreciation rates and method"),
             ("/blogs/sole-proprietor-intangibles-software-franchise-pakistan", "Software, franchise and other intangibles"), (X["cash"], "Section 21 cash and purchase rules")],
)

# ───────────────────────────── 6. INTANGIBLES ─────────────────────────────
INTANG = post(
    slug="sole-proprietor-intangibles-software-franchise-pakistan",
    title="Software, Franchise & Trademark Costs: Section 24 Guide",
    h1="Software, Franchise Fees and Trademarks for Sole Proprietors in Pakistan: Amortisation of Intangibles Under Section 24",
    crumb="Intangibles Amortisation",
    description="How a sole proprietor writes off software licences, franchise fees and trademarks under section 24: useful life, the 15-year rule and disposal.",
    keywords="amortisation of intangibles pakistan, section 24 income tax ordinance, franchise fee tax deduction, software licence amortisation fbr, trademark cost tax pakistan, intangible assets sole proprietor",
    read="10 min read",
    banner="A franchise fee or a perpetual software licence is not an expense of one year. Section 24 spreads it over the years it serves.",
    tldr=("Section 24 of the Income Tax Ordinance lets a business amortise the cost of intangibles used in the business that have a normal "
          "useful life of more than one year: computer software, franchises, licences, trade marks, copyrights, designs, know-how and other "
          "rights. The yearly deduction is cost divided by useful life in whole years; where no useful life can be fixed, the law treats it as "
          "fifteen years. Partial business use and part-year use reduce the deduction proportionately, by days. On disposal, proceeds above "
          "written-down value are business income and a shortfall is deductible. Self-generated goodwill is not an intangible. Monthly or "
          "yearly subscriptions are ordinary expenses."),
    lead=("A pharmacy buys a point-of-sale licence, a restaurant pays a franchisor for a ten-year brand right, a garment maker registers its "
          "trade mark and pays a designer for a collection it will sell for years. These are real business costs, but they buy a benefit that "
          "lasts beyond one year, so the Income Tax Ordinance spreads them. This guide applies section 24 to the intangibles a one-owner "
          "business actually buys."),
    answers={
        "what": "Software, franchises, licences, trade marks, copyrights, designs, know-how and other rights lasting more than one year.",
        "formula": "Yearly deduction = cost / normal useful life in whole years; no ascertainable life means fifteen years.",
        "partial": "Reduce for personal use proportionately, and for part-year use by days used over days in the year.",
        "subs": "Monthly or annual subscriptions buy no benefit beyond a year, so they are ordinary expenses, not intangibles.",
        "dispose": "Sale above written-down value is business income; below it, the shortfall is deductible.",
    },
    svc=svc("Put Your Intangibles on a Proper Schedule",
            "We identify which of your costs are intangibles, fix a defensible useful life for each, run the amortisation schedule and carry it through every return.",
            ["Review of software, franchise, licence and design costs",
             "Useful life fixed for each item with the contract as evidence",
             "Amortisation schedule with part-year and partial-use adjustments",
             "Disposal and write-off computations",
             "Return filed with the schedule attached to your records"],
            ["Expensing a ten-year franchise fee in one year is disallowed and re-spread",
             "Payments over Rs 1 million not made through a bank or digitally lose the allowance under section 75A",
             "Payments to foreign software owners can carry withholding duties"],
            "Bought software or a franchise?", "Schedule my intangibles"),
    cta_p="Send the contract or invoice for each licence, franchise or design you bought; we fix the useful life and the yearly deduction.",
    wa_text="Assalam o Alaikum, maine franchise fee / software license kharida hai. Tax mein kaise claim hoga? Rehnumai kar dein.",
    about=ito("24", "57", "75A"),
    body=f"""
<h2 id="what">What Counts as an Intangible</h2>
<p>{law("24(11)")} defines "intangible" as "any patent, invention, design or model, secret formula or process, copyright, trade mark, scientific or technical knowledge, computer software, motion picture film, export quotas, franchise, licence, intellectual property, or other like property or right, contractual rights and any expenditure that provides an advantage or benefit for a period of more than one year". Two exclusions follow: expenditure "to acquire a depreciable asset or unimproved land", and "self-generated goodwill".</p>
<p>{law("24(1)")} then allows the deduction only for intangibles "that are wholly or partly used by the person in the tax year in deriving income from business chargeable to tax" and "that have a normal useful life exceeding one year".</p>
<p>For a sole proprietor that typically means:</p>
<ul>
<li>A perpetual or multi-year software licence (accounting, POS, design or ERP software);</li>
<li>A franchise fee for the right to use a brand for a fixed number of years;</li>
<li>Costs of registering and defending your own trade mark;</li>
<li>A distribution licence or territory right bought from a manufacturer;</li>
<li>Designs, recipes or technical know-how bought from someone else;</li>
<li>A website or app built for the business, where it will be used for more than a year.</li>
</ul>
<p>"Cost" under section 24(11) is "any expenditure incurred in acquiring or creating the intangible, including any expenditure incurred in improving or renewing the intangible". A major upgrade to custom software adds to its cost; a routine bug-fix is an ordinary expense.</p>

<h2 id="formula">The Yearly Deduction</h2>
<p>{law("24(3)")} gives the formula: cost (A) divided by "the normal useful life of the intangible in whole years" (B). {law("24(4)")} fills the gap where there is no fixed term: an intangible "that does not have an ascertainable useful life shall be treated as if it had a normal useful life of fifteen years." (The Finance Act raised this from ten years.)</p>
{table(["Intangible", "Cost (Rs)", "Useful life", "Yearly deduction (Rs)"], [
    ["Franchise right, contract term 10 years", "3,000,000", "10 years (contract)", "300,000"],
    ["Perpetual ERP licence, no term", "600,000", "15 years (s.24(4))", "40,000"],
    ["Custom ordering app, expected to be rebuilt after 4 years", "800,000", "4 years", "200,000"],
    ["Purchased product designs, usable 3 seasons a year for 3 years", "450,000", "3 years", "150,000"],
])}
<p>Use the contract to fix the life where one exists. Where you claim a life shorter than fifteen years for something without a term, keep a note of why (vendor support ends, technology changes) because the burden is on you to show the life is ascertainable.</p>
<p>The total is capped by {law("24(7)")}: deductions over all years "shall not exceed the cost of the intangible". And {law("24(2)")} stops double claims where the whole cost was already deducted under another section in the year of acquisition.</p>

<h2 id="partial">Part-Year and Partial Business Use</h2>
<p><strong>Part year.</strong> Under {law("24(6)")}, where the intangible is not used for the whole year, the deduction is A x B/C: the yearly amount, times the days it was used in the business, over the days in the tax year. {law("24(10)")} adds that an intangible "available for use on a day (including a non-working day) is treated as used on that day."</p>
<p>Example: the Rs 3,000,000 franchise above starts on 1 October 2025. Tax year 2026 runs from 1 July 2025 to 30 June 2026 (365 days), and the franchise is available for 273 of them. The deduction for 2026 is 300,000 x 273/365 = Rs 224,384. The full Rs 300,000 applies from 2027.</p>
<p><strong>Partial use.</strong> Under {law("24(5)")}, where an intangible is used partly for business and partly for something else, the deduction is "restricted to the fair proportional part". A design software licence used half the time for a family member's studies gives half the deduction.</p>

<h2 id="subs">Subscriptions, Renewals and Repairs</h2>
<p>Most software is now rented, not bought. A monthly or yearly subscription buys a benefit of a year or less, so it fails the "more than one year" test and is an ordinary business expense under section 20 in the year it relates to. The same goes for yearly domain and hosting renewals and annual maintenance contracts.</p>
<p>A lump-sum payment for a three-year subscription, on the other hand, buys a benefit of more than one year and is spread under section 24 over three years.</p>
<p>Where you pay a foreign company for software, check withholding: payments to non-residents fall under section 152, and payment through a card may also attract other collection. Getting this wrong can cost the deduction under section 21(c) as well as the tax.</p>

<h2 id="bank">Pay Through the Bank: Section 75A</h2>
<p>{law("75A(1)(b)")} bars buying "any other asset having fair market value more than one million Rupees" otherwise than by a crossed banking instrument or digital means "showing transfer of amount from one bank account to another bank account". If you do, section 75A(3)(a) says the asset "shall not be eligible for any allowance under sections 22, 23, 24 and 25". A Rs 3 million franchise paid partly in cash loses its amortisation entirely.</p>

<h2 id="dispose">Selling, Ending or Abandoning an Intangible</h2>
<p>Under {law("24(8)")}, in the year you dispose of an intangible no amortisation is allowed, and:</p>
<ul>
<li>if what you receive "exceeds the written down value", the excess is business income;</li>
<li>if it is less, "the difference shall be allowed as a deduction".</li>
</ul>
<p>Written-down value is cost less total deductions allowed (section 24(9)(a)), and the amount received is fixed under section 77, which takes the higher of what you receive and fair market value. A franchise that ends early because the franchisor withdraws gives a deduction for the unamortised balance less any compensation received.</p>
<p>Unused amortisation in a loss year is carried forward with unabsorbed depreciation under section 57(4), without the six-year limit; see {a("/blogs/sole-proprietor-business-loss-carry-forward-pakistan", "business loss carry forward")}.</p>
<p>Registering your own brand? Our {a(X["tm"], "trademark registration cost guide")} covers the process; the fees you pay become the cost of that intangible.</p>
""",
    faqs=[
        ("Can I deduct a franchise fee in the year I pay it?",
         "No. A franchise lasting more than one year is an intangible under section 24. Divide the fee by the franchise term in whole years and deduct that amount each year, pro-rated by days in the first year."),
        ("What useful life applies to software with no expiry date?",
         "Fifteen years, under section 24(4), unless you can show a shorter ascertainable life. Keep evidence such as the vendor's support end date."),
        ("Are monthly software subscriptions intangibles?",
         "No. They buy a benefit of a year or less, so they are ordinary business expenses in the year they relate to. A lump sum for several years is spread under section 24."),
        ("Is the goodwill of my own business an intangible I can amortise?",
         "No. Section 24(11) excludes 'self-generated goodwill' from the definition of intangible."),
        ("I paid part of a Rs 2 million licence in cash. Does it matter?",
         "Yes. Section 75A bars buying assets worth more than Rs 1 million except through a bank or digital means, and section 75A(3) denies the section 24 allowance if you do."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["tm"], "Trademark registration cost"), ("/blogs/sole-proprietor-pre-commencement-expenses-pakistan", "Pre-commencement expenses"),
             (X["dep"], "Depreciation of tangible assets"), ("/blogs/foreign-saas-subscription-tax-pakistan", "Tax on foreign SaaS subscriptions")],
)

# ───────────────────────────── 7. LOAN MARKUP ─────────────────────────────
LOAN = post(
    slug="sole-proprietor-business-loan-markup-deduction-pakistan",
    title="Business Loan Markup Deduction for Sole Proprietors (s.28)",
    h1="Business Loan Markup and Finance Costs for Sole Proprietors in Pakistan: What Section 28 Allows, Islamic Finance, and Loans From Family",
    crumb="Business Loan Markup",
    description="Section 28: markup on a business loan or running finance is deductible to the extent used in the business. Islamic finance, leasing and family loans.",
    keywords="business loan interest tax deduction pakistan, section 28 income tax ordinance, markup deduction fbr, running finance interest deductible, musharaka tax deduction, loan from family business tax",
    read="11 min read",
    banner="The markup on a business loan is deductible only to the extent the money stayed in the business. Drawings funded by the loan are not.",
    tldr=("Section 28 of the Income Tax Ordinance allows a sole proprietor to deduct profit on debt (markup or interest) to the extent the loan "
          "was used for the business, lease rentals paid to a bank, approved leasing company or modaraba for business assets, amounts paid to a "
          "modaraba or PTC holder for business funds, and a bank's share of profit under a musharaka. For leased passenger vehicles not plying "
          "for hire, principal above Rs 2.5 million is not counted. Where part of a loan or running finance funds personal spending, the markup "
          "on that part is not deductible. A loan from family or friends must reach you by crossed cheque, bank transfer or digital means from "
          "an NTN holder, or section 39(3) treats it as income."),
    lead=("Bank finance is how most growing sole proprietorships fund stock, machinery and receivables: a running finance line, a term loan, a "
          "diminishing musharaka on a vehicle, an Islamic murabaha for stock. The cost of that finance reduces taxable profit, but only under "
          "the conditions of section 28. This guide explains which finance costs are deductible, how to deal with a loan that was partly used "
          "at home, and the rules on borrowing from family."),
    answers={
        "rule": "Markup is deductible to the extent the loan proceeds or benefit were used for the business.",
        "islamic": "A bank's share of musharaka profit is deductible under section 28(1)(h); diminishing musharaka assets count as fully yours for depreciation.",
        "mixed": "Where part of the finance funds personal spending, apportion and disallow markup on that part.",
        "lease": "Lease rentals to a bank or approved leasing company are deductible; passenger vehicle principal is capped at Rs 2.5 million.",
        "family": "Family loans must come through a bank or digital means from an NTN holder, or the amount is taxed as income.",
    },
    svc=svc("Claim Your Finance Costs Without Gaps",
            "We trace how each loan was used, compute the deductible markup, handle the lease and musharaka schedules, and document family loans so section 39(3) cannot bite.",
            ["Loan usage analysis from bank statements",
             "Deductible markup computation with apportionment where needed",
             "Lease and diminishing musharaka schedules",
             "Documentation of family loans and repayments",
             "Return and wealth statement showing loans consistently"],
            ["Markup on money withdrawn for a house or wedding is not deductible",
             "Cash loans from relatives can be taxed in full as income",
             "A loan missing from the wealth statement raises section 111 questions"],
            "Paying markup on business finance?", "Review my finance costs"),
    cta_p="Send your loan sanction letters, bank statements and a list of family loans; we compute what is deductible and what needs fixing.",
    wa_text="Assalam o Alaikum, maine business ke liye bank loan liya hai. Kya iska markup tax mein claim hoga? Rehnumai kar dein.",
    about=ito("2", "22", "28", "39", "67", "116"),
    body=f"""
<h2 id="rule">The Core Rule: Use Decides Deductibility</h2>
<p>{law("28(1)(a)")} allows a deduction for "any profit on debt incurred by a person in the tax year to the extent that the proceeds or benefit of the debt have been used by the person for the purposes of business". Three words carry the weight:</p>
<ul>
<li><strong>"incurred ... in the tax year":</strong> the markup for the year, on your accounting basis, not the principal you repay. Principal repayment is never an expense.</li>
<li><strong>"to the extent":</strong> deductibility follows use, not the name on the loan. A personal loan used to buy stock gives a deductible markup; a "business" running finance used to build a house does not.</li>
<li><strong>"for the purposes of business":</strong> the Finance Act replaced narrower wording ("in deriving income chargeable to tax under the head 'Income from Business'") with this broader test.</li>
</ul>
<p>Bank charges, processing fees and commitment fees on a business facility are finance costs of the business and are claimed with the markup.</p>

<h2 id="islamic">Islamic Finance and Modaraba Funding</h2>
<p>Section 28(1) has separate clauses for finance that is not structured as interest:</p>
<ul>
<li><strong>Musharaka:</strong> clause (h) allows "any amount incurred by a person in the tax year to a banking company under a scheme of musharika representing the bank's share in the profits of the musharika".</li>
<li><strong>Modaraba and PTCs:</strong> clause (c) allows amounts paid "to a modaraba or a participation term certificate holder for any funds borrowed and used by the person for the purposes of business".</li>
<li><strong>Diminishing musharaka on an asset:</strong> the proviso to the definition of depreciable asset in section 22(15) says that where an asset is jointly owned by the taxpayer and an Islamic financial institution "pursuant to an arrangement of Musharika financing or diminishing Musharika financing, the depreciable asset shall be treated to be wholly owned by the taxpayer." You claim depreciation on the whole asset, and the bank's rental or profit share as the finance cost.</li>
</ul>
<p>For murabaha-type stock finance, the bank's profit is part of what you pay for the goods or a finance cost depending on how the bank documents it; we follow the bank's statement and contract.</p>

<h2 id="mixed">When the Loan Was Partly Used at Home</h2>
<p>Running finance and credit lines are fluid. Money moves in from sales and out for stock, and sometimes for school fees or a family wedding. {law("67(1)(b)")} requires an expenditure that relates both to taxable income and "to some other purpose" to be "apportioned on any reasonable basis taking account of the relative nature and size of the activities". Personal expenditure itself is barred by section 21(h).</p>
<p>A reasonable basis for a running finance line is the average amount drawn for personal purposes against the average balance used:</p>
{table(["Item", "Rs"], [
    ["Running finance limit fully used through the year", "5,000,000"],
    ["Markup charged by the bank for the year", "900,000"],
    ["Withdrawn in October for house construction and not returned", "1,000,000"],
    ["Share of the line used personally (1,000,000 / 5,000,000)", "20%"],
    ["Markup not deductible (20% of 900,000, adjusted for the months outstanding)", "about 135,000 (9 months)"],
    ["Markup deductible", "about 765,000"],
])}
<p>The 9-month figure reflects that the personal withdrawal was outstanding from October to June: 900,000 x 20% x 9/12 = 135,000. The cleaner fix is structural: keep personal borrowing in a separate facility and record drawings from profits, not from the credit line.</p>

<h2 id="lease">Leasing Business Assets</h2>
<p>{law("28(1)(b)")} allows "any lease rental incurred by a person in the tax year to a scheduled bank, financial institution, an approved modaraba, an approved leasing company or a Special Purpose Vehicle" for an asset used for the business. Its proviso limits vehicles: "the cost of a passenger transport vehicle not plying for hire to the extent of principal amount shall not exceed two and a half million rupees". On a leased car costing Rs 6 million, the deductible lease rentals are scaled to Rs 2.5 million of principal.</p>
<p>Note the difference with ownership: a purchased passenger vehicle's cost for depreciation is capped at Rs 7.5 million under section 22(13)(a). Our guide to the {a("/blogs/sole-proprietor-business-vehicle-tax-deduction-pakistan", "business vehicle for a sole proprietor")} compares buying, leasing and diminishing musharaka.</p>

<h2 id="family">Borrowing From Family and Friends</h2>
<p>Many sole proprietors start or expand with money from a parent, sibling or friend. Two rules apply.</p>
<p><strong>How the money arrives.</strong> {law("39(3)")} treats "any amount received as a loan, advance, deposit ... or gift by a person in a tax year from another person (not being a banking company or financial institution) otherwise than by a crossed cheque drawn on a bank or through a banking channel or through digital means ... from a person holding a National Tax Number" as income under "Income from Other Sources". A family loan handed over in cash, or sent from the account of someone without an NTN, can be taxed in full as your income for the year. Section 39(4) exempts advance payments for goods or services, not loans.</p>
<p><strong>Markup to family.</strong> If you genuinely pay markup to a relative for business funds, it is profit on debt under section 28(1)(a) and deductible to the extent the funds were used in the business. The relative declares it as their income. Because relatives can be associates under section 85, a rate well above market can be adjusted under section 108. Write a simple loan agreement, pay through the bank, and keep both sides' records.</p>
<p>Every outstanding loan, bank or family, belongs in the liabilities part of your {a(X["ws"], "wealth statement")} under section 116, and the lender's balance in theirs. A loan missing from the statement turns your assets into unexplained investment under section 111.</p>
""",
    faqs=[
        ("Is markup on a business loan tax deductible for a sole proprietor?",
         "Yes, under section 28(1)(a), to the extent the loan proceeds or benefit were used for the business. Principal repayments are not deductible."),
        ("I used part of my running finance for my house. What happens?",
         "Markup on the part used for personal purposes is not deductible. Section 67 requires a reasonable apportionment, and section 21(h) bars personal expenditure."),
        ("Is musharaka profit paid to an Islamic bank deductible?",
         "Yes. Section 28(1)(h) allows the bank's share of profits under a musharaka. With diminishing musharaka, section 22 treats the asset as wholly owned by you for depreciation."),
        ("Can my father lend me cash to start my business?",
         "He can lend, but section 39(3) taxes a loan received other than by crossed cheque, banking channel or digital means from an NTN holder as your income. Have it transferred from his bank account, and he should hold an NTN."),
        ("Is there a limit on lease rentals for a business car?",
         "Yes. For a passenger vehicle not plying for hire, section 28(1)(b) counts principal only up to Rs 2.5 million in working out the deductible lease rentals."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-business-vehicle-tax-deduction-pakistan", "Business vehicle for a sole proprietor"), (X["ws"], "Sole proprietor wealth statement"),
             ("/blogs/sole-proprietor-home-shop-mixed-use-expenses-pakistan", "Mixed business and personal expenses"), (X["gift"], "Gift tax in Pakistan")],
)

# ───────────────────────────── 8. ELECTRICITY ─────────────────────────────
ELEC = post(
    slug="sole-proprietor-commercial-electricity-bill-tax-section-235-pakistan",
    title="Income Tax on Shop Electricity Bills: Section 235 Guide",
    h1="Income Tax on Commercial Electricity Bills for Shops and Workshops in Pakistan: Section 235 Rates, Minimum Tax and How to Claim It",
    crumb="Electricity Bill Tax (s.235)",
    description="The income tax on a shop or factory electricity bill: 10% up to Rs 20,000, then Rs 1,950 + 12% (commercial) or 5% (industrial), and what is minimum tax.",
    keywords="income tax on electricity bill pakistan, section 235 advance tax, commercial electricity bill tax, industrial electricity tax 5 percent, electricity bill tax adjustable, shop electricity bill income tax",
    read="10 min read",
    banner="The income tax on your shop's electricity bill is your tax, not WAPDA's. Part of it is final, part can be claimed back in your return.",
    tldr=("Under section 235 of the Income Tax Ordinance, electricity companies collect income tax on every commercial and industrial bill. On "
          "the gross bill, including sales tax and charges, the rate is nil up to Rs 500, 10% up to Rs 20,000, and above that Rs 1,950 plus "
          "12% of the excess for commercial or 5% for industrial consumers. For a sole proprietor, tax collected on bills up to Rs 360,000 a "
          "year is minimum tax with no refund, and tax on the part of a monthly bill above Rs 30,000 is adjustable against your income tax. "
          "Domestic consumers on the Active Taxpayers List pay nothing; others pay 7.5% if the monthly bill is Rs 25,000 or more. Since section "
          "181AA, a new commercial or industrial connection needs an NTN."),
    lead=("Look at the bottom half of any commercial electricity bill and you will find a line for income tax. Most shopkeepers treat it as part "
          "of the price of power. It is not: it is advance income tax collected in your name, and how it counts in your return depends on rules "
          "in section 235 that few people read. This guide explains the rates, which part is final, which part you can adjust, and the "
          "certificate that can stop the collection."),
    answers={
        "rates": "Nil to Rs 500, 10% to Rs 20,000, then Rs 1,950 plus 12% (commercial) or 5% (industrial) of the excess, on the gross bill.",
        "minimum": "For a sole proprietor, tax on bills up to Rs 360,000 a year is minimum tax; tax on monthly bills above Rs 30,000 is adjustable.",
        "claim": "Show the tax in your return with the consumer reference and month; keep the paid bills.",
        "certificate": "A Commissioner's certificate can stop collection if your income is exempt, you paid advance tax, or all income is under final or minimum tax.",
        "connect": "A new commercial or industrial connection is not processed unless the applicant is registered for income tax.",
    },
    svc=svc("Claim the Tax on Your Electricity Bills",
            "We collect your bills, compute the minimum and adjustable parts, claim the credit in your return, and apply for a section 235(3) certificate where you qualify.",
            ["Twelve-month schedule of bills and tax collected by consumer number",
             "Split of tax into minimum and adjustable parts",
             "Credit claimed in the IRIS return",
             "Section 235(3) certificate application where eligible",
             "NTN registration for a new commercial connection"],
            ["Unclaimed electricity tax is tax paid twice",
             "Bills in a landlord's name make the credit harder to prove",
             "A non-filer domestic meter used for a home business can pay 7.5% extra"],
            "Paying tax with every bill?", "Claim my electricity tax"),
    cta_p="Send twelve months of electricity bills (or the reference numbers) and your last return; we work out what you can claim.",
    wa_text="Assalam o Alaikum, meri dukaan ke bijli bill mein income tax katta hai. Kya yeh return mein adjust ho sakta hai? Rehnumai kar dein.",
    about=ito("181AA", "235"),
    body=f"""
<h2 id="rates">How Much Is Collected</h2>
<p>{law("235(1)")}: "There shall be collected advance tax at the rates specified in Division IV of Part-IV of the First Schedule on the amount of electricity bill of a commercial or industrial or domestic consumer". The Explanation to the section says the bill "means electricity bill inclusive of sales tax and all incidental charges", so the tax is worked out on the gross amount, not the energy charge alone.</p>
{table(["Gross amount of monthly bill", "Commercial consumer", "Industrial consumer"], [
    ["Up to Rs 500", "Nil", "Nil"],
    ["Above Rs 500 up to Rs 20,000", "10% of the bill", "10% of the bill"],
    ["Above Rs 20,000", "Rs 1,950 + 12% of the amount above Rs 20,000", "Rs 1,950 + 5% of the amount above Rs 20,000"],
])}
<p>Source: First Schedule, Part IV, Division IV, paragraph (1). Worked examples:</p>
{table(["Business", "Monthly bill (Rs)", "Tax for the month (Rs)"], [
    ["Small grocery (commercial)", "18,000", "1,800"],
    ["Tailoring shop (commercial)", "25,000", "1,950 + 12% of 5,000 = 2,550"],
    ["Restaurant (commercial)", "45,000", "1,950 + 12% of 25,000 = 4,950"],
    ["Small steel workshop (industrial)", "200,000", "1,950 + 5% of 180,000 = 10,950"],
])}
<p>The person preparing the bill "shall charge advance tax ... in the manner electricity consumption charges are charged" (section 235(2)). You cannot pay the bill without the tax.</p>

<h2 id="minimum">Which Part Is Final and Which Is Adjustable</h2>
<p>For anyone other than a company, {law("235(4)")} splits the tax:</p>
<ul>
<li><strong>(a)</strong> "tax collected upto bill amount of three hundred and sixty thousand Rupees per annum shall be treated as minimum tax on the income of such persons and no refund shall be allowed";</li>
<li><strong>(b)</strong> "tax collected on monthly bill over and above thirty thousand rupees per month shall be adjustable".</li>
</ul>
<p>For a company, all of it is adjustable (clause (c)).</p>
<p>What this means for a sole proprietor:</p>
<ul>
<li>If your bills stay at or under Rs 30,000 a month (Rs 360,000 a year), the whole tax is minimum tax. Example: a tailoring shop with a steady Rs 25,000 bill pays Rs 2,550 a month, Rs 30,600 a year. That Rs 30,600 is the least tax you will pay for the year, even if the business makes a loss, and none of it is refunded.</li>
<li>If your bills run above Rs 30,000 a month, the tax relating to the excess part of the bills is adjustable: it is credited against your income tax for the year like any other advance tax, and any excess over your liability can be refunded under section 170. We work the split bill by bill.</li>
</ul>
<p>Minimum tax here does not mean you pay the electricity tax <em>and</em> full tax on profits. If your tax on taxable income is higher, you pay the higher amount, with the electricity tax counted towards it.</p>

<h2 id="claim">Claiming It in Your Return</h2>
<p>The tax is only credited if you claim it. In the IRIS return, the electricity tax is entered as tax collected under section 235 with the reference number and the amount for each connection. Practical points:</p>
<ol>
<li>Keep all twelve paid bills (July to June) for every commercial connection you use.</li>
<li>If the meter is in your landlord's name, keep the rent agreement and proof that you paid the bills. The credit is linked to the consumer on the bill, so having the connection transferred to your name, once allowed, makes the claim straightforward.</li>
<li>If the shop is shared, apportion the bills on a reasonable basis and keep the arrangement in writing.</li>
<li>Don't forget generator-free months: summer bills are where most of the adjustable tax arises.</li>
</ol>

<h2 id="certificate">Stopping the Collection: The Section 235(3) Certificate</h2>
<p>{law("235(3)")}: advance tax "shall not be collected from a person who produces a certificate from the Commissioner that his income during tax year is exempt from tax or that he has discharged advance tax liability under section 147 or whose entire income is subject to final tax regime or minimum tax regime under any provisions of this Ordinance other than this section."</p>
<p>The three routes are narrow but real:</p>
<ul>
<li>Your income for the year is exempt (rare for a shop);</li>
<li>You have paid your quarterly advance tax under section 147 (see {a(X["adv"], "advance tax for sole proprietors")});</li>
<li>All your income is under the final or minimum tax regime under other sections, for example an exporter whose income is fully under section 154.</li>
</ul>
<p>The application is made to your Commissioner on IRIS with evidence; the certificate is then given to the electricity company.</p>

<h2 id="home">Home-Based Businesses and Domestic Meters</h2>
<p>Many sole proprietors work from home on a domestic connection. Paragraph (2) of Division IV sets the domestic rate: "zero percent the amount of monthly bill is less than Rs.25,000" and "7.5% if the amount of monthly bill is Rs. 25,000 or more". The proviso to section 235(1) removes the tax entirely for "a domestic consumer of electricity if his name appears on the Active Taxpayers' List." Filing your return on time and staying on the {a(X["atl"], "Active Taxpayers List")} matters for a home business with summer bills above Rs 25,000.</p>

<h2 id="connect">New Connections Need an NTN</h2>
<p>{law("181AA")}: "any application for commercial or industrial connection of electricity or natural gas, shall not be processed and such connection shall not be provided unless the person applying for electricity or gas connection is registered under section 181." If you are opening a new shop or workshop, get your NTN first; our {a(X["ntn"], "NTN registration service")} costs Rs 2,000.</p>
""",
    faqs=[
        ("How is income tax on a commercial electricity bill calculated?",
         "On the gross bill including sales tax: nil up to Rs 500, 10% up to Rs 20,000, and Rs 1,950 plus 12% of the amount above Rs 20,000. Industrial consumers pay 5% instead of 12% above Rs 20,000."),
        ("Can I get a refund of the tax on my shop's electricity bill?",
         "For a sole proprietor, tax on bills up to Rs 360,000 a year is minimum tax with no refund under section 235(4)(a). Tax on monthly bills above Rs 30,000 is adjustable and can be refunded if it exceeds your tax liability."),
        ("Is the electricity tax counted against my income tax?",
         "Yes. Claim it in your return. If your tax on income is higher, the electricity tax counts towards it; if lower, the minimum tax part still stands."),
        ("Can I stop the tax being charged on my bill?",
         "Only with a certificate from the Commissioner under section 235(3): your income is exempt, you have discharged advance tax under section 147, or your entire income is under final or minimum tax regimes."),
        ("Do I need an NTN for a new commercial meter?",
         "Yes. Section 181AA bars processing a commercial or industrial electricity or gas connection unless the applicant is registered under section 181."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL],
    related=[(X["adv"], "Advance tax for sole proprietors"), (X["atl"], "Active Taxpayers List guide"),
             (X["ntn"], "NTN registration"), ("/blogs/sole-proprietor-business-loss-carry-forward-pakistan", "Business loss carry forward")],
)
