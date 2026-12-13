from st_common import *  # noqa: F401,F403
from st_common import a, table, post, svc, ito, law, X, ITO, S_ITO, S_IRIS, S_ATL, FEE_RET

# ───────────────────────────── 17. SPECULATION BUSINESS ─────────────────────────────
SPEC = post(
    slug="sole-proprietor-speculation-business-loss-pakistan",
    title="Speculation Business Income and Losses (Sections 19, 58)",
    h1="Speculation Business for Sole Proprietors in Pakistan: Contracts Settled Without Delivery, Hedging Exceptions and Ring-Fenced Losses",
    crumb="Speculation Business",
    description="Section 19 treats trading in contracts settled without delivery as a separate speculation business. Hedging exceptions, and ring-fenced losses.",
    keywords="speculation business pakistan, section 19 income tax ordinance, speculation loss section 58, commodity futures tax pakistan, hedging contracts tax treatment, cash settled contracts fbr",
    read="9 min read",
    banner="Trading contracts that are settled in cash, not by delivery, is a separate business for tax. Its losses cannot eat into your shop's profit.",
    tldr=("Section 19 of the Income Tax Ordinance defines a speculation business as one in which contracts for the purchase and sale of any "
          "commodity, including stocks and shares, are periodically or ultimately settled otherwise than by actual delivery or transfer. Such a "
          "business is taxed as distinct and separate from your other business. Three kinds of contract are excluded: hedging by a manufacturer "
          "or merchant to protect actual delivery contracts, hedging by a dealer or investor in shares to protect holdings, and jobbing or "
          "arbitrage by members of a forward market or stock exchange. Under section 58, a speculation loss can be set off only against "
          "speculation income, in that year or the next six, oldest first."),
    lead=("Some traders do more than buy and sell goods. A rice or cotton dealer takes positions in contracts that are settled by paying the "
          "price difference; a jeweller trades gold contracts without taking delivery; a businessman trades commodity contracts on the side. "
          "The Income Tax Ordinance puts this activity in its own box. This guide explains when trading is a speculation business, when hedging "
          "is not, and why the loss rules matter more than the profit rules."),
    answers={
        "what": "Business in contracts for commodities, stocks or shares that are settled without actual delivery or transfer.",
        "hedge": "Hedging actual delivery contracts, protecting share holdings, and exchange members' jobbing or arbitrage are not speculation.",
        "separate": "The speculation business is computed separately from your other business, under the same deduction rules.",
        "loss": "Speculation losses offset only speculation income, now or for up to six years, oldest first.",
        "example": "A Rs 800,000 speculation loss cannot reduce Rs 3 million of trading profit; it waits for speculation profits.",
    },
    svc=svc("Separate Your Speculation From Your Trade",
            "We classify each contract, separate speculation from hedging with evidence, compute both businesses, and keep the speculation loss schedule running for six years.",
            ["Review of contracts and settlement terms",
             "Hedging documentation linking contracts to actual stock or orders",
             "Separate computation of speculation and ordinary business",
             "Six-year speculation loss schedule",
             "Return filed with both businesses shown correctly"],
            ["Setting a speculation loss against trading profit gets it added back",
             "Undocumented hedges can be treated as speculation",
             "Losses older than six years lapse"],
            "Trading contracts alongside your business?", "Classify my contracts"),
    cta_p="Send your contract notes or broker statements and a note of the stock or orders they relate to; we classify them and compute both results.",
    wa_text="Assalam o Alaikum, main business ke saath commodity contracts bhi trade karta hoon jo cash mein settle hote hain. Tax kaise hoga? Rehnumai kar dein.",
    about=ito("19", "56", "57", "58"),
    body=f"""
<h2 id="what">What Counts as a Speculation Business</h2>
<p>{law("19(2)")} defines it: "'speculation business' means any business in which a contract for the purchase and sale of any commodity (including stocks and shares) is periodically or ultimately settled otherwise than by the actual delivery or transfer of the commodity".</p>
<p>The test is settlement. If you buy a contract for 100 tonnes of a commodity at one price and close it at another, receiving or paying only the difference, and never take or give the goods, that contract was settled "otherwise than by the actual delivery". Doing this as a business makes it a speculation business. Typical examples:</p>
<ul>
<li>Cash-settled commodity contracts (gold, oil, cotton, wheat) traded through a broker where no goods change hands;</li>
<li>Forward deals between traders closed by paying the price difference before the delivery date;</li>
<li>Contracts in shares that are squared off without transfer of the shares.</li>
</ul>
<p>Ordinary investment in shares that you buy, hold and sell, with transfer, is not speculation; it falls under the capital gains rules (see {a(X["cgt"], "capital gains tax on shares")}).</p>

<h2 id="hedge">The Three Exceptions: Hedging and Market-Making</h2>
<p>Section 19(2) excludes a business in which:</p>
{table(["Clause", "Excluded contract", "Example"], [
    ["(a)", "a contract in respect of raw materials or merchandise entered into in the course of a manufacturing or mercantile business \"to guard against loss through future price fluctuations for the purpose of fulfilling the person's other contracts for the actual delivery\" of goods", "A rice exporter who sells forward to a buyer and takes an offsetting contract to fix the cost of paddy"],
    ["(b)", "a contract in respect of stocks and shares entered into \"by a dealer or investor therein to guard against loss in the person's holding of stocks and shares through price fluctuations\"", "An investor who takes a short position to protect a portfolio during a volatile month"],
    ["(c)", "a contract entered into \"by a member of a forward market or stock exchange in the course of any transaction in the nature of jobbing arbitrage to guard against any loss\" in the ordinary course of business as a member", "A broker-member's arbitrage between two markets"],
])}
<p>For a sole proprietor trader, clause (a) is the one that matters. A hedge is part of your ordinary business: its profit or loss goes into your trading account like the goods it protects. To rely on it, show the link: the sale or purchase order it protects, quantities that roughly match, and dates that line up. A position larger than your physical business, or held after the underlying deal is complete, looks like speculation.</p>

<h2 id="business">Is Your Trading a Business at All?</h2>
<p>Section 19 applies to a speculation <em>business</em>. One or two contracts taken in a year as a personal punt are a different question from a regular activity with a broker account, a trading terminal, regular positions and money set aside for margins. The factors that usually point to a business are frequency, volume, organisation and the intention to profit from price movements. Most traders who ask us about section 19 trade often enough that treating the activity as a business is the safer and more honest reading, and the records below are needed either way.</p>

<h2 id="separate">Computed as a Separate Business</h2>
<p>{law("19(1)")} sets the treatment: "(a) that business shall be treated as distinct and separate from any other business carried on by the person; (b) this Part shall apply separately to the speculation business and the other business of the person". The same deduction rules (sections 20 and 21) apply, but within each business. Expenses specific to the speculation activity, such as broker commission, exchange charges and the cost of a trading terminal, are deducted from speculation income. Shared overheads are apportioned under section 67.</p>
<p>Speculation income is then part of your taxable income under the business head and is taxed at the normal rates along with your other income.</p>

<h2 id="loss">The Loss Rule: Ring-Fenced for Six Years</h2>
<p>Section 19(1)(e) sends speculation losses to section 58. {law("58(1)")}: a speculation loss "shall be set off only against the income of the person from any other speculation business of the person chargeable to tax for that year." Section 56(1) is expressly "subject to sections 58 and 59", so the ordinary rule letting a business loss offset other heads does not apply.</p>
<p>{law("58(2)")} carries the unused loss forward "against the income of any speculation business of the person" for up to "six tax years immediately succeeding the tax year for which the loss was first computed", and section 58(3) uses the earliest loss first. Section 57, which carries ordinary business losses, expressly excludes losses to which section 58 applies.</p>

<h2 id="example">Example</h2>
<p>Hamid trades rice in his own name. In tax year 2026 his trading profit is Rs 3,000,000, including a Rs 200,000 loss on contracts he took to fix the price of paddy for an export order (a clause (a) hedge, part of his trading). Separately, he trades gold contracts that are settled in cash, losing Rs 800,000.</p>
{table(["", "Tax year 2026", "Tax year 2027", "Tax year 2028"], [
    ["Rice trading (incl. hedge)", "Profit 3,000,000", "Profit 2,500,000", "Profit 2,800,000"],
    ["Gold contracts (speculation)", "Loss 800,000", "Profit 500,000", "Profit 600,000"],
    ["Speculation loss used", "-", "500,000", "300,000"],
    ["Taxable business income", "3,000,000", "2,500,000", "3,100,000"],
    ["Speculation loss carried forward", "800,000", "300,000", "Nil"],
])}
<p>Had Hamid set the Rs 800,000 against his rice profit in 2026, the return would understate taxable income and an amendment under section 122 would follow.</p>

<h2 id="records">Records</h2>
<ul>
<li>Broker statements and contract notes showing open, close and settlement method;</li>
<li>For hedges, the underlying sale or purchase contract and a short note linking the two;</li>
<li>A separate ledger for the speculation business;</li>
<li>A speculation loss schedule by tax year with its six-year expiry.</li>
</ul>
<p>Ordinary business losses follow different rules, covered in {a("/blogs/sole-proprietor-business-loss-carry-forward-pakistan", "business loss carry forward")}.</p>
""",
    faqs=[
        ("What is a speculation business under Pakistan's income tax law?",
         "A business in which contracts for the purchase and sale of any commodity, including stocks and shares, are settled otherwise than by actual delivery or transfer, under section 19(2)."),
        ("Is hedging my stock with futures a speculation business?",
         "Not if it is a contract to guard against price changes for fulfilling your actual delivery contracts. Section 19(2)(a) excludes such hedges by manufacturers and merchants."),
        ("Can a speculation loss reduce tax on my shop's profit?",
         "No. Section 58(1) allows it to be set off only against speculation income. It can be carried forward for six years against speculation income."),
        ("Are profits from cash-settled commodity contracts taxable?",
         "Yes. They are income of a speculation business, computed separately under section 19 and taxed with your other income at normal rates."),
        ("Can I deduct broker commission on my speculation trades?",
         "Yes, against speculation income. Section 19(1)(b) applies the deduction rules separately to the speculation business, so its own costs are deducted from its own income."),
        ("Is buying and selling shares with delivery a speculation business?",
         "No. Where shares are actually transferred, the activity is not within the section 19(2) definition; gains fall under the capital gains rules."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-business-loss-carry-forward-pakistan", "Business loss carry forward"), (X["cgt"], "Capital gains tax on shares"),
             ("/blogs/sole-proprietor-home-shop-mixed-use-expenses-pakistan", "Apportioning shared expenses"), (X["ret"], "Sole proprietor tax return")],
)

# ───────────────────────────── 18. SUPPLY OF GOODS ─────────────────────────────
GOODS = post(
    slug="sole-proprietor-supply-of-goods-withholding-153-pakistan",
    title="Tax Deducted on Your Supplies of Goods (s.153(1)(a))",
    h1="Tax Deducted When You Supply Goods to Companies in Pakistan: Section 153(1)(a) for Sole Proprietor Suppliers",
    crumb="Tax on Supply of Goods",
    description="Companies and other prescribed persons deduct 5.5% from payments to sole proprietor suppliers of goods. Threshold, minimum tax and claiming it.",
    keywords="withholding tax on supply of goods pakistan, section 153(1)(a) sole proprietor, 5.5 percent tax supplier, minimum tax supply of goods, prescribed person section 153, supplier tax deduction certificate",
    read="10 min read",
    banner="Sell goods to a company and 5.5% of the invoice never reaches your bank. For a sole proprietor, that tax is a minimum tax.",
    tldr=("When a prescribed person (companies, government, NPOs, AOPs formed under law, and individuals, AOPs and sales-tax registered persons "
          "with turnover of Rs 100 million or more) pays a resident for the sale of goods, including toll manufacturing, section 153(1)(a) of "
          "the Income Tax Ordinance requires tax to be deducted from the gross amount including sales tax, unless total payments to that "
          "supplier in the financial year are below Rs 75,000. The rate for a non-company supplier is 5.5%, higher off the Active Taxpayers "
          "List. For a sole proprietor this tax is minimum tax on those receipts under section 153(3), and because it is minimum, the reduced-"
          "rate route in section 153(4) is not available. Claim every deduction in your return using the payer's certificates."),
    lead=("A packaging supplier to a Lahore food company, a stationery trader supplying a bank, a spare-parts dealer selling to a textile mill: "
          "each sees invoices paid short by the buyer's withholding. Many treat it as a cost; some do not claim it at all. For a one-owner "
          "supplier it is income tax already paid, but with a twist: it is a minimum tax. This guide explains who must deduct, at what rate, "
          "what minimum tax means for your return, and how to make sure every rupee is credited."),
    answers={
        "who": "Companies, government, NPOs, AOPs under law, and individuals, AOPs or sales-tax registered persons with Rs 100 million+ turnover.",
        "rate": "5.5% of the gross amount including sales tax for a non-company supplier; higher off the ATL; none below Rs 75,000 a year per payer.",
        "minimum": "For a sole proprietor, tax deducted on goods is minimum tax on those receipts; a lower normal tax does not reduce it.",
        "reduced": "Section 153(4) reduced-rate orders apply only where the deduction is not minimum tax, so not to most sole proprietor suppliers.",
        "claim": "Collect certificates, match them with IRIS, and claim each deduction in the return.",
    },
    svc=svc("Make Sure Every Deduction Is Credited",
            "We reconcile your customers' deductions with FBR's records, chase missing certificates, compute the minimum tax position, and file the return with every credit claimed.",
            ["Customer-wise schedule of payments and tax deducted",
             "Reconciliation with the withholding data on IRIS",
             "Requests to customers for missing certificates or corrected statements",
             "Minimum tax computation in the return",
             "ATL check so the lower rate applies"],
            ["Deductions not reported by the customer do not appear in your IRIS account",
             "Off-ATL suppliers suffer a higher rate under the Tenth Schedule",
             "Treating the deduction as adjustable overstates refunds"],
            "Supplying goods to companies?", "Reconcile my deductions"),
    cta_p="Send your customer list, payments received and any certificates; we reconcile them with FBR's data before you file.",
    wa_text="Assalam o Alaikum, companies meri supply ki payment se tax kaat leti hain. Return mein yeh kaise claim karun? Rehnumai kar dein.",
    about=ito("153", "159", "164", "165"),
    body=f"""
<h2 id="who">Who Deducts the Tax</h2>
<p>Section 153(1) applies to "every prescribed person making a payment in full or part including a payment by way of advance to a resident person" for, under clause (a), "the sale of goods including toll manufacturing, except where payment is less than seventy-five thousand Rupees in aggregate, during a financial year". The tax is deducted "from the gross amount payable (including sales tax, if any)".</p>
<p>The prescribed persons are listed in {law("153(7)")}. They include the Federal Government; a company; an association of persons constituted by or under law; a non-profit organisation; a foreign contractor or consultant; a consortium or joint venture; an exporter or export house for certain services; and, importantly for traders:</p>
<ul>
<li>"(h) an association of persons, having turnover of one hundred million rupees or above in any of the preceding tax years";</li>
<li>"(i) an individual, having turnover of one hundred million rupees or above in any of the preceding tax years";</li>
<li>"(j) a person registered under the Sales Tax Act, 1990 having turnover of one hundred million rupees or more in any of the preceding tax years";</li>
<li>"(k) a person deriving income from the business of construction and sale of residential, commercial or other buildings (builder)".</li>
</ul>
<p>So a small shop buying from you does not deduct, but a company, a large trader or a builder does. Once your own turnover crosses Rs 100 million in any tax year, you too become a prescribed person and must deduct from your suppliers; see {a(X["wht"], "withholding duties of a sole proprietor")}.</p>

<h2 id="rate">The Rate</h2>
<p>Division III of Part III of the First Schedule sets the rate on sale of goods at 5% where the supplier is a company and 5.5% in other cases, which covers a sole proprietor. A supplier not on the Active Taxpayers List suffers a higher rate under the Tenth Schedule. Full rate tables for goods, services and contracts are on our {a(X["whtroot"], "withholding tax page")}.</p>
{table(["Payment by a company to a sole proprietor supplier", "Rs"], [
    ["Invoice value of goods", "1,000,000"],
    ["Sales tax at 18% (if you are registered)", "180,000"],
    ["Gross amount payable", "1,180,000"],
    ["Tax deducted at 5.5% of the gross amount", "64,900"],
    ["Amount received in your bank", "1,115,100"],
])}
<p>Because the base includes sales tax, a registered supplier bears income tax on the tax element too. Payments in advance are covered as well: an advance for goods is taxed when paid.</p>

<h2 id="minimum">Why It Is Minimum Tax for You</h2>
<p>{law("153(3)")} makes the tax deductible under section 153(1) a minimum tax on the income of a resident person. The provisos carve out only "a company being a manufacturer of such goods" and "a public company listed on a registered stock exchange in Pakistan" for goods. A sole proprietor is neither. The Explanation to section 153(3) says the income for this purpose "means the amount on which tax is deductible".</p>
<p>In practice, the tax deducted on those receipts is the least tax you pay on them:</p>
<ul>
<li>If your normal tax on the profit from those sales is lower, the deducted tax still stands and is not refunded.</li>
<li>If your normal tax is higher, you pay the difference.</li>
<li>Receipts from customers who did not deduct (small buyers, cash sales) are taxed normally.</li>
</ul>
<p>Example: a packaging supplier sells Rs 30 million (gross) to companies in a year, with Rs 1,650,000 deducted at 5.5%. If the profit on those sales computed normally gives tax below Rs 1,650,000, the deducted amount is the tax on those receipts. That is why pricing for corporate customers should take the 5.5% into account as a cost of doing business.</p>

<h2 id="reduced">Exemption and Reduced-Rate Certificates</h2>
<p>{law("153(4)")} lets the Commissioner, on the recipient's application, allow payment at a reduced rate (no lower than 20% of the scheduled rate) "in cases where tax deductible under sub-section (1) is not minimum". Since goods supply tax is minimum tax for a sole proprietor, this route is generally closed.</p>
<p>{law("159(1)")} allows an exemption or lower-rate certificate where an amount is exempt under the Ordinance, taxed at a lower rate than the First Schedule, or subject to a 100% tax credit. Few ordinary supplies by a trader meet those tests; where one does, the payer must follow the certificate under section 159(2). We assess eligibility case by case; our fee for a section 159 certificate starts at Rs 5,000.</p>

<h2 id="outside">When Section 153 Does Not Apply</h2>
<p>{law("153(5)")} lists payments that are outside sub-section (1). Two matter to traders:</p>
<ul>
<li>"a sale of goods where the sale is made by the importer of the goods and tax under section 148 in respect of such goods has been paid and the goods are sold in the same condition as they were when imported". An importer who paid tax at import stage and resells the goods unchanged should give the buyer the goods declaration and proof of the section 148 tax, so the buyer does not deduct again.</li>
<li>"a refund of any security deposit". Getting back a deposit you placed with a customer is not a payment for goods.</li>
</ul>
<p>Also check what the invoice is for. Clause (a) covers goods; clause (b) covers services (no deduction where payments are under Rs 30,000 in aggregate in a financial year) and clause (c) covers contracts other than for goods or services. A supplier who sells equipment and also installs it should invoice the two parts separately, so each is taxed under the right clause.</p>

<h2 id="claim">Claiming the Credit</h2>
<ol>
<li>Under section 164, the payer must give you a certificate of the tax deducted, with the payment receipt. Ask for it with every payment, or monthly.</li>
<li>Payers report deductions in their withholding statements under section 165, which feed the tax deduction data in your IRIS account. Before filing, match your customer ledger to that data.</li>
<li>Where a customer deducted but did not report or deposit, ask them to correct their statement; keep the certificate as evidence.</li>
<li>In the return, enter receipts and tax under section 153(1)(a) so the minimum tax is computed correctly.</li>
</ol>
<p>Staying on the {a(X["atl"], "Active Taxpayers List")} keeps the rate at 5.5%. Our {a(X["ret"], "sole proprietor return")} service includes this reconciliation.</p>
""",
    faqs=[
        ("What rate of tax do companies deduct when paying a sole proprietor for goods?",
         "5.5% of the gross amount including sales tax, under section 153(1)(a) and the First Schedule. The rate is higher if you are not on the Active Taxpayers List."),
        ("Is there a minimum payment before tax is deducted on goods?",
         "Yes. Section 153(1)(a) excludes payments where the total to you is less than Rs 75,000 in a financial year."),
        ("Can I get the tax deducted on my supplies refunded if I make a loss?",
         "Generally no. For a sole proprietor, tax deducted on supply of goods is minimum tax under section 153(3), so it stands even if your normal tax is lower."),
        ("Can I get a reduced-rate certificate for goods supplies?",
         "Section 153(4) reduced rates apply only where the deduction is not minimum tax. For a sole proprietor supplier of goods it is minimum tax, so this route is generally not available."),
        ("Will a small shop deduct tax when it buys from me?",
         "Only if it is a prescribed person under section 153(7), for example an individual with turnover of Rs 100 million or more in a preceding tax year. Most small shops are not."),
        ("When does my own business have to start deducting tax from suppliers?",
         "When your turnover reaches Rs 100 million in any tax year, you become a prescribed person under section 153(7)(i) and must deduct from payments to your suppliers from then on."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL],
    related=[(X["whtroot"], "Withholding tax rates"), (X["wht"], "Withholding duties of a sole proprietor"),
             ("/blogs/sole-proprietor-distributor-retailer-advance-tax-236g-236h-pakistan", "Advance tax under 236G and 236H"), (X["atl"], "Active Taxpayers List")],
)

# ───────────────────────────── 19. UNPAID LIABILITIES ─────────────────────────────
UNPAID = post(
    slug="sole-proprietor-unpaid-supplier-bills-section-34-pakistan",
    title="Unpaid Supplier Bills After Three Years: Section 34(5)",
    h1="Unpaid Supplier Bills After Three Years: How Section 34(5) Turns Old Liabilities Into Income for Sole Proprietors",
    crumb="Unpaid Liabilities (s.34(5))",
    description="Expenses deducted but unpaid three years after the tax year become income under section 34(5); waivers are taxed under 34(5A). How to manage old creditors.",
    keywords="section 34(5) income tax ordinance, unpaid liabilities taxable pakistan, trading liability waiver tax, old creditors income tax, remission of liability taxable fbr, sole proprietor creditors",
    read="9 min read",
    banner="An expense you deducted but never paid does not stay deducted forever. After three years, the law adds it back.",
    tldr=("Under section 34(5) of the Income Tax Ordinance, if a business deducted an expense and has not paid that liability, wholly or partly, "
          "within three years of the end of the tax year in which the deduction was allowed, the unpaid amount becomes business income in the "
          "first tax year after those three years. If it is paid later, section 34(6) allows the payment as a deduction in the year paid. "
          "Separately, section 34(5A) taxes the value of any benefit from a trading liability, such as a supplier waiving part of a bill, in "
          "the year the benefit is received. These rules matter most for accrual-basis traders with long-outstanding creditors."),
    lead=("Old creditor balances accumulate quietly: a disputed bill from a supplier who stopped calling, an account with a wholesaler who "
          "closed shop, a balance kept open to show a liability in the wealth statement. Section 34 does not let them sit indefinitely. This "
          "guide explains the three-year rule, how a waiver is taxed, and how to clean up a creditor ledger before FBR does it for you."),
    answers={
        "rule": "A deducted expense still unpaid three years after the end of its tax year becomes income in the next tax year.",
        "later": "If you pay it later, the payment is deducted in the year you pay.",
        "waiver": "A supplier's waiver or remission of a trading liability is income in the year you receive the benefit.",
        "example": "A Rs 900,000 bill deducted in tax year 2026 and unpaid becomes income in tax year 2030.",
        "clean": "Review creditors yearly, confirm balances, settle or document disputes, and keep the wealth statement consistent.",
    },
    svc=svc("Clean Up Your Creditor Ledger",
            "We age your creditors by tax year, flag liabilities approaching three years, document disputes and settlements, and compute any section 34(5) or 34(5A) income correctly.",
            ["Creditor ageing by the tax year each expense was deducted",
             "List of balances crossing the three-year line next year",
             "Balance confirmations and settlement documentation",
             "Computation of add-backs and later deductions",
             "Wealth statement liabilities reconciled with the books"],
            ["Old balances kept open can be added to income in an audit",
             "A waiver not declared is income escaped from tax",
             "Liabilities without real creditors raise section 111 questions"],
            "Old balances on your books?", "Review my creditors"),
    cta_p="Send your creditor list with the dates of the bills and any correspondence; we tell you what becomes income and when.",
    wa_text="Assalam o Alaikum, mere books mein kuch suppliers ke purane bills unpaid hain. Kya inpar tax lagega? Rehnumai kar dein.",
    about=ito("32", "34", "111", "116"),
    body=f"""
<h2 id="rule">The Three-Year Rule in Section 34(5)</h2>
<p>{law("34(5)")}: "Where a person has been allowed a deduction for any expenditure incurred in deriving income chargeable to tax under the head 'Income from Business' and the person has not paid the liability or a part of the liability to which the deduction relates within three years of the end of the tax year in which the deduction was allowed, the unpaid amount of the liability shall be chargeable to tax under the head 'Income from Business' in the first tax year following the end of the three years."</p>
<p>Who it affects: in practice, accrual-basis businesses. Under section 34(1), an accrual-basis person incurs expenditure "when it is payable", so purchases and expenses are deducted before they are paid. A cash-basis person deducts only when paid (section 33), so there is no unpaid deducted liability to add back. See {a("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "cash or accrual accounting")}.</p>
<p>What it covers: any deducted expenditure, including purchases of stock (through cost of goods sold), services, rent, utilities and commission, wherever the liability remains unpaid.</p>

<h2 id="later">Paying Later: Section 34(6)</h2>
<p>The add-back is not a penalty. {law("34(6)")}: where an unpaid liability has been taxed under section 34(5) "and the person subsequently pays the liability or a part of the liability, the person shall be allowed a deduction for the amount paid in the tax year in which the payment is made." The rule only moves timing back to reality: no deduction while unpaid beyond three years, a deduction when paid.</p>

<h2 id="example">Example</h2>
<p>Farhan, a building materials trader on accrual basis, bought cement worth Rs 900,000 in May 2026 on credit. It was sold and the purchase went through his cost of goods sold for tax year 2026 (ending 30 June 2026). The supplier disputed a delivery and the bill was never paid.</p>
{table(["Date or year", "Event", "Tax effect"], [
    ["Tax year 2026", "Purchase deducted (via cost of goods sold)", "Deduction 900,000"],
    ["30 June 2029", "Three years after the end of tax year 2026; bill still unpaid", "-"],
    ["Tax year 2030", "First tax year after the three years", "900,000 added to business income"],
    ["Tax year 2031", "Settles the dispute and pays 400,000", "Deduction 400,000 in tax year 2031"],
])}
<p>Had he paid Rs 400,000 before 30 June 2029, only the unpaid Rs 500,000 would have been added in 2030.</p>

<h2 id="which">Which Liabilities Are Caught</h2>
<p>Section 34(5) applies to a liability "to which the deduction relates". That points to amounts you deducted as business expenditure and still owe:</p>
{table(["Balance in your books", "Caught by section 34(5)?", "Why"], [
    ["Trade creditor for stock bought on credit", "Yes", "Purchases are deducted through cost of goods sold"],
    ["Rent, electricity or salaries payable", "Yes", "Deducted as expenses on accrual"],
    ["Commission or freight payable", "Yes", "Deducted as expenses"],
    ["Bank loan or family loan principal", "No", "A loan is not deducted expenditure"],
    ["Customer advances received", "No", "A liability, but not for a deducted expense"],
    ["Amount owed for a machine bought on credit", "Not as an expense", "Machinery is depreciated, not deducted as expenditure"],
])}
<p>The law has no exception for disputed bills. If a dispute is genuine and unresolved after three years, the amount is added back; when it is settled and paid, section 34(6) gives the deduction. Liabilities to relatives or other associates are treated the same way, and section 108 lets the Commissioner look at whether such balances reflect real transactions.</p>

<h2 id="waiver">Waivers and Settlements: Section 34(5A)</h2>
<p>{law("34(5A)")}: "Where a person has been allowed a deduction in respect of a trading liability and such person has derived any benefit in respect of such trading liability, the value of such benefit shall be chargeable to tax under the head 'Income from Business' for the tax year in which such benefit is received."</p>
<p>So if a supplier agrees to accept Rs 600,000 in full settlement of a Rs 900,000 bill you had deducted, the Rs 300,000 waived is income in the year of the settlement, not three years later. The same applies where a supplier forgives a balance when closing down, or where a liability is settled by something other than cash worth less than the debt.</p>

<h2 id="clean">Cleaning Up the Creditor Ledger</h2>
<p>Creditor balances also appear in your {a(X["ws"], "wealth statement")} as liabilities. An auditor looks at both: a liability that never moves, to a supplier who cannot be traced, can be treated under section 111(1)(a) as an amount "credited in a person's books of account" without a satisfactory explanation. A yearly routine prevents both problems:</p>
<ol>
<li>At 30 June, list every creditor with the tax year each balance was deducted.</li>
<li>Send balance confirmations to the larger ones; keep replies.</li>
<li>For disputed bills, keep the correspondence and a note of the dispute.</li>
<li>For balances that will cross three years next year, decide: pay, settle (and declare any waiver), or accept the add-back.</li>
<li>Where a supplier has disappeared, consider writing the balance back to income yourself, with a note, rather than carrying a liability you cannot support.</li>
<li>Keep the books, the return and the wealth statement showing the same creditor totals.</li>
</ol>
<p>The mirror rule for your customers is the bad debt deduction under section 29, covered in {a("/blogs/sole-proprietor-bad-debts-written-off-pakistan", "bad debts for sole proprietors")}.</p>
""",
    faqs=[
        ("What does section 34(5) of the Income Tax Ordinance do?",
         "It taxes, as business income, any deducted expense whose liability is still unpaid three years after the end of the tax year in which the deduction was allowed. The amount is taxed in the first tax year after the three years."),
        ("If I pay the old bill later, do I get the deduction back?",
         "Yes. Section 34(6) allows a deduction for the amount paid in the tax year in which you pay it."),
        ("A supplier waived part of my bill. Is that taxable?",
         "Yes. Section 34(5A) taxes the value of a benefit from a trading liability, such as a waiver, in the tax year you receive it."),
        ("Does section 34(5) apply if I keep cash-basis books?",
         "In practice no, because on cash basis expenses are deducted only when paid, so there is no unpaid deducted liability."),
        ("Does the three-year rule apply if I keep my books on a cash basis?",
         "In practice no. A cash-basis person deducts expenditure only when it is paid under section 33, so there is no unpaid deducted liability for section 34(5) to add back."),
        ("Does section 34(5) apply to loans I owe?",
         "No. It applies to liabilities for expenditure you deducted, such as purchases and expenses. Loan principal was never deducted, so it is outside the rule."),
        ("A bill is disputed. Does the three-year rule still apply?",
         "Yes. Section 34(5) has no exception for disputes. If the bill is later settled and paid, the payment is deducted in that year under section 34(6)."),
        ("Can FBR question old creditors in my wealth statement?",
         "Yes. A liability that cannot be supported can lead to an addition under section 111 as an unexplained credit, quite apart from section 34(5)."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-bad-debts-written-off-pakistan", "Bad debts deduction"), ("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "Cash or accrual accounting"),
             (X["ws"], "Sole proprietor wealth statement"), (X["n111"], "Section 111 notice guide")],
)

# ───────────────────────────── 20. FAMILY SALARIES ─────────────────────────────
FAM = post(
    slug="sole-proprietor-family-members-salary-pakistan",
    title="Paying Salary to Family in a Sole Proprietorship (Pakistan)",
    h1="Paying Salary to Your Wife, Children or Siblings in a Sole Proprietorship: What Pakistan's Income Tax Law Allows",
    crumb="Family Members' Salary",
    description="Salaries to family members working in your business are deductible if the work is real and the pay fair. Bank payment above Rs 32,000, withholding and s.108.",
    keywords="salary to wife business tax pakistan, family member salary deductible fbr, sole proprietor pay son salary, section 21(m) salary bank, related party salary pakistan, owner salary sole proprietorship",
    read="10 min read",
    banner="Your son at the counter or your wife keeping the books can be on the payroll. The law asks only that the work, the pay and the trail are real.",
    tldr=("A sole proprietor cannot pay a deductible salary to themselves: the owner and the business are the same person, so what the owner "
          "takes is drawings. Family members are different people. A salary paid to a spouse, adult child or sibling who genuinely works in the "
          "business is deductible under section 20 of the Income Tax Ordinance if it is wholly and exclusively for the business. Section 21(m) "
          "disallows any salary above Rs 32,000 a month not paid by crossed cheque, bank transfer or digital means. Where the salary exceeds the "
          "taxable limit, you must deduct tax under section 149, or section 21(c) can disallow it. Because relatives can be associates, the "
          "Commissioner may adjust a pay level that is not at arm's length under section 108. The family member declares it in their own return."),
    lead=("Family businesses run on family labour. The question owners ask is whether paying a spouse or son a salary reduces tax, and whether "
          "FBR will accept it. The answer turns on substance: real work, a fair amount, paid through the bank, with the employee's own tax "
          "position in order. This guide sets out the rules and the records that make the arrangement stand up."),
    answers={
        "owner": "You cannot deduct a salary to yourself; money you take from your own business is drawings.",
        "family": "A family member's salary is deductible if the work is real and the pay is for the business.",
        "bank": "Pay any salary above Rs 32,000 a month through the bank or digitally, or it is disallowed.",
        "wht": "Deduct and deposit tax under section 149 where the salary exceeds the taxable limit.",
        "fair": "Keep pay at market level; the Commissioner can adjust transactions between associates under section 108.",
    },
    svc=svc("Put Family Payroll on a Proper Footing",
            "We document roles and pay, set up bank payments and section 149 deductions, file the monthly statements, and file each family member's own return.",
            ["Appointment letters with role, hours and pay",
             "Payroll set-up with bank or digital payment",
             "Section 149 deductions and monthly withholding statements, Rs 3,000 a month",
             "Returns for family members, salaried Rs 3,500 each",
             "EOBI registration where required, Rs 8,000"],
            ["Cash salaries above Rs 32,000 a month are disallowed in full",
             "Pay well above market for a relative invites adjustment",
             "A family member who does not file creates a mismatch FBR can see"],
            "Family working in your business?", "Set up family payroll",
            fee="Monthly withholding statement Rs 3,000, salaried return Rs 3,500 and sole proprietor return Rs 5,000, on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Tell us who works in the business, what each does and what you pay; we check deductibility and set up the paperwork.",
    wa_text="Assalam o Alaikum, meri wife aur beta mere business mein kaam karte hain. Kya inki salary tax mein claim ho sakti hai? Rehnumai kar dein.",
    about=ito("20", "21", "85", "90", "108", "149", "165"),
    body=f"""
<h2 id="owner">First: You Cannot Pay Yourself a Salary</h2>
<p>A sole proprietorship is not a separate person. The profit of the business is your income under the head "Income from Business", and whatever you take out, weekly cash or a monthly transfer, is drawings from your own capital. It is not an expense. If your books show "owner's salary", it is added back when computing taxable income. Drawings belong in the capital account and your {a(X["ws"], "wealth statement")}.</p>
<p>A family member is a different person. Paying them for work done is, in principle, like paying any employee.</p>

<h2 id="family">When a Family Member's Salary Is Deductible</h2>
<p>{law("20(1)")} allows a deduction for "any expenditure incurred by the person in the year wholly and exclusively for the purposes of business". {law("21(h)")} bars "any personal expenditures". A salary to a relative sits on that line: it is a business expense if it pays for work the business needs; it is personal if it is really household support routed through the shop.</p>
<p>Signs FBR accepts it as business:</p>
<ul>
<li>A defined role: counter sales, accounts, purchasing, deliveries, online orders;</li>
<li>Regular hours that fit the person's life (a full-time student working "full time" does not);</li>
<li>Pay similar to what you would pay an outsider for the same work;</li>
<li>Evidence of the work: their name on invoices, emails, attendance or WhatsApp order records.</li>
</ul>
<p>Signs it is not: a minor child "employed" at an adult's wage, a relative living abroad on the payroll, or a salary that appears only at year end as a single entry.</p>

<h2 id="bank">Pay Through the Bank</h2>
<p>{law("21(m)")} disallows "any salary paid or payable exceeding thirty-two thousand rupees per month to an individual other than by a crossed cheque or direct transfer of funds to the employee's bank account or through digital means". The Finance Act 2023 raised the limit from Rs 25,000. Above Rs 32,000 a month, a cash salary is disallowed in full, not just the excess.</p>
<p>Open an account in the family member's own name and pay into it monthly. Payments into your own account, or a joint account you control, do not show that the employee was paid.</p>

<h2 id="wht">Withholding and the Employee's Own Return</h2>
<p>Under section 149, an employer must deduct tax from salary at the rates in the First Schedule. For tax year 2027 the salaried rates start above Rs 600,000 a year; below that no tax is deductible. Above it, deduct monthly, deposit, and file the statements under section 165. Under {law("21(c)")}, expenditure from which tax was required to be deducted is disallowed "unless the person has paid or deducted and paid the tax as required".</p>
<p>The family member then declares the salary in their own return. A spouse or adult child earning a salary should be registered and filing; the salary paid by you and their return should match. Our {a(X["wht"], "withholding duties guide")} covers deposits and statements. Social security and EOBI may also apply once you employ staff; see the {a(X["eobi"], "EOBI registration guide")}.</p>

<h2 id="fair">Fair Pay: Associates and Section 108</h2>
<p>Under section 85(1), two persons are associates where "the relationship between the two is such that one may reasonably be expected to act in accordance with the intentions of the other". Family members working in your business usually meet that test. {law("108(1)")} lets the Commissioner, "in respect of any transaction between persons who are associates, distribute, apportion or allocate income, deductions or tax credits between the persons as is necessary to reflect the income that the persons would have realised in an arm's length transaction."</p>
<p>Splitting profit with a spouse through an inflated salary to use her lower tax band is exactly what section 108 is for. A wage in line with the market for the role is defensible; a wage several times higher is not.</p>
<p>Note the difference from gifting business assets: section 90(4) treats income from assets transferred to a spouse or minor child as the transferor's income. A salary for real work is not a transfer of assets; but giving your wife a share of the shop's stock or capital does not move its profit to her. See {a("/blogs/sole-proprietor-transfer-business-to-children-pakistan", "passing the business to your children")}.</p>

<h2 id="records">Records for Each Family Employee</h2>
<ul>
<li>A short appointment letter: role, hours, monthly pay, start date;</li>
<li>Monthly payment into the employee's own bank account, with the narration "salary";</li>
<li>Payslips or a salary register showing gross pay, tax deducted and net pay;</li>
<li>Evidence of the work: their name on invoices, purchase orders, delivery notes, or the order system;</li>
<li>Their CNIC and NTN, and a copy of their filed return each year.</li>
</ul>
<p>Review the pay once a year against what the role would cost outside the family, and record the reason for any increase.</p>

<h2 id="example">Example</h2>
<p>Rehana runs a boutique as a sole proprietor. Her husband handles purchasing and accounts five days a week; her 22-year-old daughter runs the online orders in the afternoons.</p>
{table(["Family member", "Monthly salary (Rs)", "Paid by", "Deductible?"], [
    ["Husband, purchasing and accounts", "70,000", "Bank transfer to his account", "Yes; tax deducted under s.149 if above the limit for the year"],
    ["Daughter, online orders part time", "30,000", "Cash", "Yes; below Rs 32,000 so s.21(m) does not apply, but bank payment is still better evidence"],
    ["Rehana herself", "100,000", "Drawn from the shop", "No; drawings"],
])}
<p>Her husband's annual salary of Rs 840,000 exceeds Rs 600,000, so section 149 deductions apply; his own return declares it. Her daughter's Rs 360,000 a year is below the salaried threshold.</p>
""",
    faqs=[
        ("Can a sole proprietor pay himself a salary and deduct it?",
         "No. The owner and the business are the same person, so money taken out is drawings, not salary. It is added back if shown as an expense."),
        ("Is salary paid to my wife deductible?",
         "Yes, if she genuinely works in the business and the pay is reasonable for the work. It must meet section 20 and section 21(h), and be paid through the bank if above Rs 32,000 a month."),
        ("What happens if I pay a family member's salary in cash?",
         "Under section 21(m), a salary above Rs 32,000 a month paid other than by crossed cheque, bank transfer or digital means is disallowed."),
        ("Do I need to deduct tax from my son's salary?",
         "Yes, if it exceeds the taxable limit for salaried individuals (above Rs 600,000 a year for tax year 2027). Deduct under section 149, deposit and file statements, or section 21(c) can disallow it."),
        ("Can FBR reduce a salary I pay to a relative?",
         "Yes. Relatives can be associates under section 85, and section 108 lets the Commissioner adjust transactions between associates to an arm's length position."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["wht"], "Withholding duties of a sole proprietor"), (X["eobi"], "EOBI registration for employers"),
             (X["ws"], "Sole proprietor wealth statement: capital and drawings"), ("/blogs/sole-proprietor-transfer-business-to-children-pakistan", "Passing the business to your children")],
)
