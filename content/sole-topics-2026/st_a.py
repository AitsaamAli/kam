from st_common import *  # noqa: F401,F403
from st_common import a, table, post, svc, ito, law, X, ITO, S_ITO, S_IRIS, S_ATL, FEE_RET

# ───────────────────────────── 1. BUSINESS LOSS ─────────────────────────────
LOSS = post(
    slug="sole-proprietor-business-loss-carry-forward-pakistan",
    title="Business Loss Carry Forward for Sole Proprietors (s.57)",
    h1="Business Loss Carry Forward for Sole Proprietors in Pakistan: Set-Off, the Six-Year Limit and Unabsorbed Depreciation",
    crumb="Business Loss Carry Forward",
    description="How a sole proprietor's business loss is set off and carried forward under sections 56 and 57: six years, oldest first, and depreciation with no time limit.",
    keywords="business loss carry forward pakistan, section 57 income tax ordinance, set off of losses section 56, unabsorbed depreciation pakistan, sole proprietor loss fbr, carry forward loss six years",
    read="11 min read",
    banner="A loss year is not a wasted year for tax. Declared properly, it lowers the tax on the profits that follow.",
    tldr=("A sole proprietor who makes a business loss first sets it off against other income of the same year under section 56 of the "
          "Income Tax Ordinance, but not against salary and, since the Finance Act 2025, not against income from property. What is left is "
          "carried forward under section 57 and set off only against business income of later years, for up to six tax years, oldest loss "
          "first. The part of the loss that comes from depreciation, initial allowance and amortisation is treated separately: it has no "
          "six-year limit, and it is set off against 50% of the later business income, or 100% where taxable income is under Rs 10 million. "
          "The loss only helps you if it is declared in a return."),
    lead=("Shops close for renovation, a factory loses its main buyer, a new outlet takes two years to break even. In each case the owner asks "
          "the same thing: does the loss count for anything? Under the Income Tax Ordinance it does, but only within strict rules about which "
          "income it can absorb, in which order, and for how long. This guide walks through those rules for a one-owner business, with a "
          "worked example across three tax years."),
    answers={
        "setoff": "Same-year losses go against other heads first, except salary and, from the Finance Act 2025, income from property.",
        "carry": "Unabsorbed business loss is carried forward against business income only, for at most six tax years.",
        "dep": "The depreciation part of a loss has no time limit but is capped at 50% of later business income, or 100% below Rs 10 million.",
        "example": "A Rs 1.2 million loss with Rs 300,000 depreciation is fully used over two later profitable years in the example below.",
        "keep": "The loss must sit in a filed return; keep the computation, accounts and loss schedule year after year.",
    },
    svc=svc("Let Us Track Your Losses Year to Year",
            "Most lost tax benefits are not denied by FBR; they are simply forgotten. We carry your loss schedule from one return to the next and claim every rupee in the right order.",
            ["Computation splitting the loss into business loss and unabsorbed depreciation",
             "A loss schedule showing the tax year each loss arose and when it expires",
             "Set-off in the correct order in each year's IRIS return",
             "Check that minimum taxes collected in the loss year are shown correctly",
             "Reply support if FBR questions the loss in a later year"],
            ["A loss not declared in the return cannot be carried into later years",
             "Losses older than six tax years lapse, so the oldest must be used first",
             "Setting a business loss against rent or salary is not allowed and invites an amended assessment"],
            "Had a loss year?", "Claim my business loss"),
    cta_p="Send your last three returns and this year's accounts; we will tell you how much loss you are carrying, when it expires and how it affects this year's tax.",
    wa_text="Assalam o Alaikum, mera business pichle saal loss mein tha. Kya yeh loss is saal ke profit se adjust ho sakta hai? Rehnumai kar dein.",
    about=ito("56", "57", "58", "59", "120"),
    body=f"""
<h2 id="setoff">Step One: Set-Off in the Same Year (Section 56)</h2>
<p>The Income Tax Ordinance taxes income under five heads: salary, income from property, income from business, capital gains and income from other sources. {law("56(1)")} says that where a person "sustains a loss for any tax year under any head of income", the loss is set off against income under any other head for that year, "except income under the head salary". The Finance Act 2025 added a proviso: "the adjustment of business loss shall not be allowed against income from property for the tax year."</p>
<p>For a sole proprietor this means:</p>
<ul>
<li>If you also hold a job, your business loss does not reduce the tax on your salary. Your employer's deduction under section 149 stays as it is.</li>
<li>If you rent out a house or shop, the business loss does not reduce the tax on that rent either.</li>
<li>If you have other taxable income under the "other sources" head that is not taxed separately, the business loss can be set against it.</li>
</ul>
<p>{law("56(3)")} sets an order where you have losses under two heads in the same year: the loss under "Income from Business" is set off last. And {law("56(2)")} closes the door on everything else: a loss that cannot be set off this way cannot be carried forward unless Part VIII of Chapter III allows it. For business losses, that permission is section 57.</p>

<h2 id="carry">Step Two: Carry Forward for Up to Six Years (Section 57)</h2>
<p>Under {law("57(1)")}, the business loss that could not be set off in the year it arose "shall be carried forward to the following tax year and set off against the person's income chargeable under the head 'Income from Business' for that year." Three rules follow from the text:</p>
<ol>
<li><strong>Only business income absorbs it later.</strong> A carried-forward loss is not set against next year's rent, salary or other income. If the business stays in loss and you only earn rent, the loss waits.</li>
<li><strong>Six tax years, then it lapses.</strong> {law("57(2)")} says "no loss can be carried forward to more than six tax years immediately succeeding the tax year for which the loss was first computed." A loss of tax year 2026 can be used in tax years 2027 to 2032 and not after.</li>
<li><strong>Oldest first.</strong> {law("57(3)")}: where losses of more than one year are carried forward, "the loss of the earliest tax year shall be set off first." That protects you, because the loss closest to expiry is used before newer ones.</li>
</ol>
<p>The extended periods in section 57 (eight years for resident hotel companies, ten for a listed government bank and PIA) do not apply to an individual. For a sole proprietor, six years is the rule.</p>
<p>The loss also stays with the person. A sole proprietorship has no separate tax identity, so the loss belongs to you as an individual and runs against the business income of any business you carry on, including a new line added to the same NTN.</p>

<h2 id="dep">The Depreciation Part of a Loss Is Treated Differently</h2>
<p>Many business losses are partly or wholly made up of tax depreciation on machinery, vehicles, furniture or computers (section 22), initial allowance on new plant (section 23) and amortisation of intangibles (section 24). {law("57(4)")} carves this part out. The unabsorbed amount "shall be set off against fifty percent of the person's balance income chargeable under the head 'income from business' after setting off loss under sub-section (1), in the following tax year and so on until completely set off", with a proviso: the set-off is against 100% of that balance income "if the taxable income for the year is less than ten million Rupees."</p>
<p>Two consequences matter in practice:</p>
<ul>
<li><strong>No six-year expiry.</strong> The words "and so on until completely set off" mean unabsorbed depreciation keeps rolling forward until used.</li>
<li><strong>It is used last.</strong> {law("57(5)")} says that in deciding whether deductions under sections 22, 23, 23B and 24 have been set off, they "shall be taken into account last". So when you split a loss year, the ordinary business loss is treated as absorbed first and the depreciation part is what remains.</li>
</ul>
<p>For most small and medium sole proprietors, taxable income is below Rs 10 million, so the 50% cap does not bite and the full balance income is available.</p>

<h2 id="example">A Worked Example Over Three Years</h2>
<p>Bilal runs a hardware shop in his own name. In tax year 2026 he renovates, loses two months of trade and makes a business loss of Rs 1,200,000, of which Rs 300,000 is tax depreciation. He has no salary. He also rents out a flat for Rs 480,000 a year.</p>
{table(["Step", "Tax year 2026", "Tax year 2027", "Tax year 2028"], [
    ["Business result for the year", "Loss 1,200,000", "Income 1,000,000", "Income 2,000,000"],
    ["Set off against the flat's rent?", "No (s.56(1) proviso)", "No (carried loss is business only)", "No"],
    ["Ordinary business loss used", "-", "900,000", "-"],
    ["Balance business income", "-", "100,000", "2,000,000"],
    ["Unabsorbed depreciation used (100%, income under Rs 10m)", "-", "100,000", "200,000"],
    ["Taxable business income", "0", "0", "1,800,000"],
    ["Carried forward at year end", "900,000 loss + 300,000 depreciation", "200,000 depreciation", "Nil"],
])}
<p>Rent of Rs 480,000 is taxed each year under the property head in all three years, untouched by the loss. In 2027 the ordinary loss of Rs 900,000 is used first; only then is the depreciation set against the remaining Rs 100,000. The leftover Rs 200,000 of depreciation, with no expiry, is used in 2028.</p>
<p>Had Bilal not filed a return for 2026, there would be no assessed loss to carry, and his 2027 and 2028 profits would be taxed in full. A late return can still be filed, but the penalties under section 182 apply; see our guide on {a(X["ret"], "the sole proprietor tax return")}.</p>

<h2 id="minimum">Minimum Taxes Still Apply in a Loss Year</h2>
<p>A loss reduces taxable income. It does not cancel taxes the Ordinance makes minimum taxes. For example, under {law("235(4)(a)")} the tax collected through a commercial electricity bill, up to a bill amount of Rs 360,000 a year, "shall be treated as minimum tax on the income of such persons and no refund shall be allowed"; and tax deducted from payments to you for goods under section 153(1)(a) is minimum tax under section 153(3). These amounts stay as your tax for the loss year. Adjustable taxes withheld in a loss year are credited and, if they exceed the tax due, can be claimed as a refund.</p>
<p>Advance tax instalments under section 147 are a separate question: if you expect a loss, you can estimate lower; see {a(X["lossq"], "advance tax in a loss quarter")}.</p>

<h2 id="other">Losses That Follow Their Own Rules</h2>
<ul>
<li><strong>Speculation business.</strong> Under section 58, a loss from a speculation business (contracts settled without actual delivery) is set off only against speculation income and carried forward for six years against speculation income only. It never reduces your ordinary trading profit.</li>
<li><strong>Capital losses.</strong> Section 59 governs losses under the capital gains head; they are not business losses.</li>
<li><strong>Salary is ring-fenced both ways.</strong> Because section 56(1) excludes salary, a sole proprietor who takes a job mid-year still carries the business loss forward rather than using it against the new salary.</li>
</ul>

<h2 id="keep">Records That Keep the Loss Alive</h2>
<p>Under section 120, a complete return is treated as an assessment order. The loss you declare there is the loss you carry, unless an amendment under section 122 changes it. A loss claimed without records is the first thing an auditor reduces, and every rupee cut from it raises tax in the later years where you used it. Keep, for each loss year:</p>
<ul>
<li>Profit and loss account and balance sheet, with the stock count at 30 June;</li>
<li>The depreciation schedule, showing which part of the loss is unabsorbed depreciation;</li>
<li>Bank statements showing that large expenses were paid through the banking channel (section 21(l) disallows cash payments over Rs 250,000 under one head, explained in our {a(X["cash"], "cash payment rules guide")});</li>
<li>A running loss schedule: year of loss, amount, amount used each year, year of expiry.</li>
</ul>
<p>Records under {law("174")} must be kept for the period the law sets, and a loss you are still carrying should be supported for as long as it is in use.</p>
""",
    faqs=[
        ("Can I set my business loss against my salary?",
         "No. Section 56(1) allows set-off against other heads of income for the same year 'except income under the head salary'. Salary tax deducted by your employer stays final for the year."),
        ("Can a business loss reduce tax on my rental income?",
         "Not from tax year 2026 onward. The Finance Act 2025 added a proviso to section 56(1): 'the adjustment of business loss shall not be allowed against income from property for the tax year.'"),
        ("How many years can a sole proprietor carry forward a business loss?",
         "Six tax years after the year the loss was first computed, under section 57(2). The oldest loss is used first. Unabsorbed depreciation has no such limit."),
        ("Is the depreciation part of my loss lost after six years?",
         "No. Section 57(4) carries unabsorbed depreciation, initial allowance and amortisation forward 'until completely set off', against 50% of later business income or 100% if taxable income is under Rs 10 million."),
        ("I did not file a return in the loss year. Can I still carry the loss?",
         "The loss carried forward is the one in your assessment. File the return for that year (with the late-filing penalty under section 182) so the loss is on record before you claim it."),
        ("Does a loss get me a refund of electricity bill tax?",
         "Not for the minimum tax part. Section 235(4)(a) makes tax on commercial bills up to Rs 360,000 a year minimum tax with no refund. Only adjustable taxes above the tax due are refundable."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["lossq"], "Advance tax when a quarter makes a loss"), (X["dep"], "Depreciation rates and the WDV method"),
             (X["ret"], "Sole proprietor tax return guide"), ("/blogs/sole-proprietor-speculation-business-loss-pakistan", "Speculation business losses")],
)

# ───────────────────────────── 2. BAD DEBTS ─────────────────────────────
BAD = post(
    slug="sole-proprietor-bad-debts-written-off-pakistan",
    title="Bad Debts Deduction for Sole Proprietors in Pakistan (s.29)",
    h1="Bad Debts Deduction for Sole Proprietors in Pakistan: The Three Conditions of Section 29 and What Happens When the Money Comes Back",
    crumb="Bad Debts Deduction",
    description="When unpaid customer invoices become a tax deduction: section 29's three conditions, the write-off, evidence FBR expects, and tax on later recoveries.",
    keywords="bad debts deduction pakistan, section 29 income tax ordinance, bad debt written off fbr, unpaid invoices tax deduction, sole proprietor bad debts, recovery of bad debt taxable",
    read="10 min read",
    banner="An unpaid invoice you were taxed on can be deducted, but only when three conditions are all met in the same year.",
    tldr=("Section 29 of the Income Tax Ordinance lets a business deduct a bad debt only if three conditions are all met: the amount was "
          "earlier included in your business income chargeable to tax, it is written off in your accounts in that tax year, and there are "
          "reasonable grounds to believe it cannot be recovered. The deduction cannot exceed the amount written off. If money comes back "
          "later, it is taxed to the extent it exceeds the part of the debt never deducted; if less comes back, the shortfall can be "
          "deducted then. A sole proprietor on cash-basis accounting never included unpaid invoices in income, so has nothing to deduct."),
    lead=("Credit is how trade works in Pakistan's markets: a wholesaler in Shah Alam or Jodia Bazar carries retailers for weeks, a contractor "
          "waits months for a running bill, a consultant invoices and chases. Some of that money never arrives. Whether it reduces your tax "
          "depends on how you keep your books and what you can show FBR. This guide explains section 29 condition by condition."),
    answers={
        "conditions": "All three must hold in the same tax year: taxed earlier, written off in the accounts, and reasonably believed irrecoverable.",
        "cash": "On cash basis an unpaid invoice was never income, so there is no bad debt to deduct.",
        "evidence": "Reasonable grounds means documents: reminders, legal notice, bounced cheques, the debtor's closure or court record.",
        "recovery": "Later recoveries are taxed only above the undeducted part of the debt; a short recovery gives a further deduction.",
    },
    svc=svc("Clean Up Your Debtors Before the Return",
            "We review your debtor list before 30 June, decide which balances meet section 29, prepare the write-off entries and the evidence file, and claim the deduction in your return.",
            ["Debtor ageing review against the three conditions of section 29",
             "Write-off entries in the books for the right tax year",
             "An evidence file for each debt claimed",
             "Tracking of recovered debts and their tax treatment",
             "Return filing with the deduction shown correctly"],
            ["Claiming a debt that was never included in income gets it added back",
             "A debt written off without evidence is the easiest item to disallow in an audit",
             "Writing off in one year and claiming in another breaks condition (b)"],
            "Sitting on unpaid invoices?", "Review my bad debts"),
    cta_p="Send your debtor list with invoice dates and what you have done to recover each one; we tell you which can be claimed this year.",
    wa_text="Assalam o Alaikum, mere kuch customers ne payment nahi ki. Kya yeh bad debt tax mein claim ho sakta hai? Rehnumai kar dein.",
    about=ito("29", "32", "33", "34"),
    body=f"""
<h2 id="conditions">The Three Conditions in Section 29(1)</h2>
<p>{law("29(1)")} allows "a deduction for a bad debt in a tax year if the following conditions are satisfied". For a trading or service sole proprietor they are:</p>
{table(["Condition", "What the law says", "What it means for you"], [
    ["(a)(i)", "the amount of the debt was previously included in the person's income from business chargeable to tax", "The sale or fee was booked as income in a return. Clause (a)(ii) covers money lent by a financial institution and does not apply to traders."],
    ["(b)", "the debt or part of the debt is written off in the accounts of the person in the tax year", "A journal entry in the books for that tax year, not a note in a diary or a later adjustment."],
    ["(c)", "there are reasonable grounds for believing that the debt is irrecoverable", "Evidence that recovery efforts failed or the debtor cannot pay."],
])}
<p>And {law("29(2)")} limits the claim: the deduction "shall not exceed the amount of the debt written off in the accounts of the person in the tax year." You can write off part of a debt and claim that part, keeping the rest open.</p>

<h2 id="cash">Why the Accounting Method Decides Everything</h2>
<p>Condition (a) is where most small businesses fall out. Under {law("32(2)")}, a company must use accrual accounting, "while other persons may account for such income on a cash or accrual basis." A sole proprietor can choose.</p>
<ul>
<li><strong>Cash basis (section 33):</strong> income is derived "when it is received". An invoice that was never paid was never income. There is nothing to deduct, and nothing is lost either, because you were never taxed on it.</li>
<li><strong>Accrual basis (section 34):</strong> income is derived "when it is due". A credit sale on 20 June 2026 is income of tax year 2026 even if the customer pays in August, or never. That is exactly the case section 29 exists for.</li>
</ul>
<p>So the question "can I claim my unpaid invoices?" is really "did my return include them as income?" A wholesaler or contractor who sells on credit and keeps accrual books should be using section 29. A retailer who books sales as cash comes in has no bad debts for tax purposes. Our guide to {a("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "cash or accrual accounting for sole proprietors")} explains how to choose and how to change.</p>

<h2 id="writeoff">Writing Off a Debt Properly</h2>
<p>A write-off is an accounting entry: debit bad debts expense, credit the customer's account. For section 29 it must be made in the accounts for the tax year in which you claim the deduction. In practice:</p>
<ol>
<li>Run a debtor ageing at the end of June: every customer, invoice date, amount, last payment.</li>
<li>Mark balances where recovery has genuinely failed. Age alone is not enough; a customer who is slow but still trading and paying something is not irrecoverable.</li>
<li>Write off the irrecoverable amount before the accounts for the year are closed, and keep the customer's ledger showing the entry.</li>
<li>Keep the evidence file (next section) with the year's records.</li>
</ol>
<p>A general "provision for doubtful debts" set aside as a percentage of debtors is not a write-off of a particular debt. Section 29A allows a consumer-loan reserve only to non-banking finance companies and the House Building Finance Corporation; for a trader, an amount "carried to a reserve fund" is also barred by section 21(i). Claim specific debts, not a percentage.</p>

<h2 id="evidence">What Counts as Reasonable Grounds</h2>
<p>The Ordinance does not list documents; it asks for "reasonable grounds". From practice, the evidence that stands up in an audit is:</p>
<ul>
<li>Statements and reminders sent over months, by WhatsApp, email or courier, with no payment;</li>
<li>A legal notice from a lawyer, or a recovery suit filed;</li>
<li>Dishonoured cheques with the bank's return memo;</li>
<li>Proof the debtor has closed the shop, left the market, died with no estate, or been declared insolvent;</li>
<li>A written settlement where the customer pays part and the rest is waived.</li>
</ul>
<p>Where the cost of chasing exceeds the debt, a note on file explaining that judgement, with the amounts, is itself a reasonable ground for small balances.</p>
<p>Be careful with debts owed by relatives or by a business you also control. Those are the write-offs auditors look at hardest, and section 108 lets the Commissioner adjust transactions between associates to an arm's length position.</p>

<h2 id="recovery">When the Money Comes Back Later</h2>
<p>Customers sometimes pay years after a write-off. {law("29(3)")} sets two rules for the tax year in which you receive "in cash or kind any amount in respect of that debt":</p>
<ul>
<li><strong>(a)</strong> If the amount received "exceeds the difference between the whole of such bad debt and the amount previously allowed as a deduction", the excess is business income of that year.</li>
<li><strong>(b)</strong> If it is less than that difference, "the shortfall shall be allowed as a bad debt deduction" in that year.</li>
</ul>
{table(["Case", "Debt", "Deducted earlier", "Undeducted part", "Recovered later", "Tax effect in recovery year"], [
    ["Full write-off, part recovered", "500,000", "500,000", "0", "200,000", "200,000 taxed as business income"],
    ["Part write-off, small recovery", "500,000", "300,000", "200,000", "50,000", "Shortfall 150,000 deducted"],
    ["Part write-off, large recovery", "500,000", "300,000", "200,000", "260,000", "Excess 60,000 taxed"],
])}
<p>Keep the write-off and the recovery linked in the customer's ledger so the computation is easy to show.</p>

<h2 id="sales">Sales Tax and Withholding Points</h2>
<p>Section 29 is an income tax rule. If you are registered for sales tax, the output tax you charged on the unpaid invoice follows the sales tax law, not section 29; we review that separately for registered clients. Where a customer deducted income tax under section 153 on part payments before defaulting, that tax remains a credit in your return for the year it was deducted, and the debt you write off is the unpaid balance only.</p>
""",
    faqs=[
        ("Can I claim a bad debt if I keep my books on cash basis?",
         "No. Section 29(1)(a) requires the debt to have been included in your business income earlier. On cash basis income arises only when received, so an unpaid invoice was never taxed and there is nothing to deduct."),
        ("Can I claim a provision for doubtful debts?",
         "Not as a bad debt. Section 29 requires a specific debt written off in the accounts, and section 21(i) bars amounts carried to a reserve. Claim each irrecoverable debt individually."),
        ("Do I need to go to court before writing off a debt?",
         "No. The law asks for reasonable grounds to believe the debt is irrecoverable. Reminders, a legal notice, bounced cheques or proof the debtor closed down can be enough, depending on the amount."),
        ("A customer paid five years after I wrote the debt off. Is it taxable?",
         "Yes, to the extent it exceeds the part of the debt that was never deducted. Under section 29(3)(a) that excess is business income of the year you receive it."),
        ("Can I write off a debt in one year and claim it next year?",
         "No. Condition (b) requires the write-off in the accounts of the tax year in which the deduction is claimed. Make the entry before closing the year's books."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "Cash or accrual accounting for sole proprietors"),
             (X["rec"], "Records a sole proprietor must keep"), (X["exp"], "Deductible business expenses"),
             ("/blogs/sole-proprietor-unpaid-supplier-bills-section-34-pakistan", "Unpaid supplier bills after three years")],
)

# ───────────────────────────── 3. CLOSING STOCK ─────────────────────────────
STOCK = post(
    slug="sole-proprietor-closing-stock-valuation-pakistan",
    title="Closing Stock Valuation for Sole Proprietors (Section 35)",
    h1="Closing Stock Valuation for Sole Proprietors in Pakistan: Cost or Net Realisable Value, FIFO or Average, and Goods Taken Home",
    crumb="Closing Stock Valuation",
    description="Section 35 for shops and traders: cost of goods sold formula, closing stock at lower of cost or NRV, FIFO or average, and goods the owner takes home.",
    keywords="closing stock valuation pakistan, section 35 stock in trade, lower of cost or net realisable value, fifo average cost fbr, stock taking 30 june, sole proprietor stock tax",
    read="11 min read",
    banner="For a shop, the stock count on 30 June moves taxable profit more than almost any expense. Section 35 says how to value it.",
    tldr=("Section 35 of the Income Tax Ordinance fixes a trader's cost of goods sold as opening stock plus purchases minus closing stock. "
          "Opening stock is last year's closing figure, or for a new business the fair market value of stock brought in. Closing stock is "
          "valued at the lower of cost or net realisable value, so damaged, expired or out-of-season goods can be written down to what they "
          "will actually fetch. Cash-basis traders may cost stock on prime or absorption cost; accrual-basis traders must use absorption cost. "
          "Where items cannot be identified, FIFO or weighted average may be used, and once chosen the method changes only with the "
          "Commissioner's written permission. Goods the owner takes for personal use count as a disposal at market value."),
    lead=("Ask any shopkeeper what their profit was and they will tell you what is left in the till. FBR looks at it differently: sales minus "
          "the cost of what was sold. That cost depends on a number most small businesses guess, the value of stock on the shelves at the end "
          "of the year. Under-count it and profit looks too low, which audits catch; over-value it and you pay tax on goods that will sell at a "
          "loss. This guide applies section 35 to a garments shop, a pharmacy, a hardware store and a small workshop."),
    answers={
        "formula": "Cost of goods sold = opening stock + purchases - closing stock, under section 35(1).",
        "lower": "Closing stock is valued at the lower of cost or net realisable value, which lets you write down unsellable goods.",
        "method": "Accrual-basis traders use absorption cost; FIFO or weighted average where items are not identifiable; changes need permission.",
        "drawings": "Stock taken home is a disposal at fair market value, so it must be recorded as a sale to yourself.",
        "count": "Count on 30 June, keep count sheets and price evidence, and carry the figure into the wealth statement.",
    },
    svc=svc("Get Your Stock Figure Right Before You File",
            "We take your count sheets and purchase records, value the stock under section 35, write down what has lost value with evidence, and carry the figure into the return and wealth statement.",
            ["Stock valuation at the lower of cost or net realisable value",
             "Choice and documentation of FIFO or weighted average costing",
             "Write-down schedule for damaged, expired or slow stock with evidence",
             "Recording of owner's drawings of goods",
             "Return and wealth statement filed with matching stock figures"],
            ["A closing stock lower than last year's without explanation is a common audit trigger",
             "Changing FIFO to average without permission breaks section 35(6)",
             "Goods taken home but not recorded understate sales"],
            "Count day coming up?", "Value my closing stock"),
    cta_p="Send last year's closing stock figure, this year's purchases and your count sheets; we value the stock and tell you its effect on tax.",
    wa_text="Assalam o Alaikum, mujhe apni dukaan ka 30 June wala closing stock value karna hai. Kaise karein? Rehnumai kar dein.",
    about=ito("35", "75", "77"),
    body=f"""
<h2 id="formula">The Formula in Section 35(1)</h2>
<p>{law("35(1)")} computes "the cost of stock-in-trade disposed of by the person in the year" as <strong>(A + B) - C</strong>, where A is the opening value of stock for the year, B is the cost of stock acquired in the year, and C is the closing value. The result is deducted from sales to reach gross profit.</p>
<p>The opening value under {law("35(2)")} is simply "the closing value of the person's stock-in-trade at the end of the previous year". So last year's closing figure in your return locks this year's opening figure. You cannot restate it quietly; if last year's count was wrong, the fix is a revised return for that year.</p>
<p>For a new business, opening stock is "the fair market value of any stock-in-trade acquired by the person prior to the commencement of the business", measured "at the time the stock-in-trade is ventured in the business" (section 35(3)). If you start a shop with goods you already owned or bought before opening, list and value them on the opening day.</p>
<p>The definition in {law("35(7)")} is wide: stock-in-trade is "anything produced, manufactured, purchased, or otherwise acquired for manufacture, sale or exchange, and any materials or supplies to be consumed in the production or manufacturing process, but does not include stocks or shares." Packing material in a bakery and raw cloth in a stitching unit are stock. Shares held as an investment are not.</p>

<h2 id="lower">Lower of Cost or Net Realisable Value</h2>
<p>{law("35(4)")}: "The closing value of a person's stock-in-trade for a tax year shall be the lower of cost or net realisable value of the person's stock-in-trade on hand at the end of the year." (The Finance Act 2002 replaced "fair market" with "net realisable".) Net realisable value is the expected selling price less the costs needed to sell it.</p>
<p>A garments shop shows why this matters:</p>
{table(["Item", "Rs"], [
    ["Opening stock (last year's closing)", "2,000,000"],
    ["Purchases during the year", "9,000,000"],
    ["Closing stock at cost", "2,500,000"],
    ["of which last season's unsold suits, at cost", "300,000"],
    ["Expected sale price of those suits in clearance, less selling costs", "120,000"],
    ["Closing stock for tax: 2,200,000 at cost + 120,000 at NRV", "2,320,000"],
    ["Cost of goods sold: 2,000,000 + 9,000,000 - 2,320,000", "8,680,000"],
])}
<p>Valuing everything at cost would give cost of goods sold of Rs 8,500,000 and Rs 180,000 more profit, tax on value that does not exist. The write-down is legitimate, but only with evidence: photographs, a list of the items, and the clearance prices actually achieved after 30 June. We apply the comparison item by item or group by group rather than across the whole stock, so one profitable line does not hide losses on another.</p>
<p>Typical write-down cases: expired or near-expiry medicines in a pharmacy, damaged tiles or sanitary items in a hardware store, out-of-season clothing, superseded mobile models, and goods damaged by rain or fire (where insurance compensation, if any, also counts under section 77(2)).</p>

<h2 id="method">Which Cost: Prime, Absorption, FIFO or Average</h2>
<p>For a pure trader, cost is purchase price plus freight and handling to bring goods to the shop. For anyone who makes or processes goods, {law("35(5)")} sets the method: a cash-basis person "may compute the person's cost of stock-in-trade on the prime-cost method or absorption-cost method", but an accrual-basis person "shall compute" on the absorption-cost method.</p>
<ul>
<li><strong>Prime cost</strong> = direct materials + direct labour + variable factory overheads.</li>
<li><strong>Absorption cost</strong> = direct materials + direct labour + all factory overheads, fixed ones included.</li>
</ul>
<p>A small furniture workshop paying monthly rent for its shed includes a share of that rent in the cost of unsold pieces under absorption costing, which raises closing stock and lowers this year's expense. Under prime cost, rent is expensed in the year.</p>
<p>Where items are interchangeable (screws, cement bags, cloth by the metre), {law("35(6)")} allows "the first-in-first-out method or the average-cost method but, once chosen, a stock valuation method may be changed only with the written permission of the Commissioner". In a year of rising prices, FIFO values closing stock at the latest, higher prices and gives a higher profit; weighted average smooths it. Pick the one that matches how you actually keep records, write it down, and stay with it.</p>

<h2 id="drawings">Goods the Owner Takes Home</h2>
<p>In a family-run shop, groceries, clothes or a new phone often leave the shelves for the owner's home. The law treats this as a sale. {law("75(3)")}: "The application of a business asset to personal use shall be treated as a disposal of the asset by the owner of the asset at the time the asset is so applied", and section 75(7) defines business assets to include stock-in-trade. Under {law("77(3)")}, the consideration for such a disposal is "the fair market value of the asset determined at the time it is applied to personal use".</p>
<p>In practice, record a monthly "goods for own use" entry at sale value, credited to sales, debited to your drawings. Not doing so understates sales, and an audit that reconciles purchases, sales and stock will show the gap as suppressed sales, which section 111(1)(d) can add to income.</p>

<h2 id="count">Running the 30 June Count</h2>
<ol>
<li>Choose the cut-off: goods received after closing on 30 June belong to next year's purchases; goods sold and delivered by 30 June are out of stock.</li>
<li>Count by location (shop, godown, goods with a fitter or tailor), two people per sheet, with signatures.</li>
<li>Price each line from purchase invoices under your chosen method (FIFO or average).</li>
<li>Separate damaged, expired and slow items and record their realisable value.</li>
<li>Keep the sheets, the priced summary and photographs with the year's records under {a(X["rec"], "the record-keeping rules for sole proprietors")}.</li>
<li>Carry the total into the return's trading account and into the business capital in your {a(X["ws"], "wealth statement")}.</li>
</ol>
<p>Stock rarely falls sharply in a year while sales rise. If yours did, write a short note now explaining why (a clearance sale, a supplier change, a fire) while the facts are fresh. That note answers most questions in a later notice.</p>
""",
    faqs=[
        ("How should a shopkeeper value closing stock for FBR?",
         "At the lower of cost or net realisable value under section 35(4). Most goods stay at cost; damaged, expired or out-of-season goods are written down to what they will fetch, less selling costs."),
        ("Can I change from FIFO to average cost?",
         "Only with the Commissioner's written permission and on any conditions set, under section 35(6). Apply before the year in which you want to change."),
        ("I started my shop with goods I already owned. What is my opening stock?",
         "Their fair market value on the day you put them into the business, under section 35(2)(b) and (3). List and value them on the opening day."),
        ("Are shares I hold counted as stock-in-trade?",
         "No. The section 35(7) definition of stock-in-trade 'does not include stocks or shares'. Share gains are dealt with under the capital gains rules."),
        ("Do I have to record goods I take home from my shop?",
         "Yes. Section 75(3) treats applying a business asset, including stock, to personal use as a disposal, and section 77(3) values it at fair market value. Record it as a sale to yourself."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["rec"], "Records a sole proprietor must keep"), (X["ws"], "Sole proprietor wealth statement: capital, stock and drawings"),
             ("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "Cash or accrual accounting"), (X["n111"], "Section 111 notice guide")],
)

# ───────────────────────────── 4. CASH VS ACCRUAL ─────────────────────────────
ACCT = post(
    slug="sole-proprietor-cash-vs-accrual-accounting-pakistan",
    title="Cash or Accrual Accounting for Sole Proprietors in Pakistan",
    h1="Cash or Accrual Accounting for Sole Proprietors in Pakistan: What Sections 32 to 34 Allow and How to Choose",
    crumb="Cash or Accrual Accounting",
    description="A sole proprietor may use cash or accrual accounting under section 32. How each works, which suits your business, and how to change with FBR approval.",
    keywords="cash basis accounting pakistan, accrual basis accounting fbr, section 32 method of accounting, section 33 cash basis, section 34 accrual basis, sole proprietor accounting method",
    read="10 min read",
    banner="Companies must use accrual accounting. A sole proprietor may choose, and the choice decides when income is taxed.",
    tldr=("Section 32 of the Income Tax Ordinance taxes business income under the method of accounting a person regularly uses. Companies "
          "must use accrual accounting; other persons, including sole proprietors, may use cash or accrual. On cash basis (section 33) income "
          "arises when received and expenses when paid. On accrual basis (section 34) income arises when it is due and expenses when payable, "
          "meaning all events fixing the liability have occurred and the amount is reasonably certain. Some rules only work on accrual: bad "
          "debts, absorption costing of stock, long-term contracts, and the three-year rule for unpaid liabilities. A change of method needs "
          "the Commissioner's written approval and adjustments so nothing is counted twice or missed."),
    lead=("Two traders with the same sales can show different profits for the same year simply because one records a sale when the invoice is "
          "raised and the other when the money arrives. Pakistan's Income Tax Ordinance lets a sole proprietor pick either method, but not "
          "switch casually. This guide explains how the two methods work, which one fits which kind of business, and what else in the law "
          "depends on the choice."),
    answers={
        "rule": "Section 32(2): companies use accrual; sole proprietors may use cash or accrual, and income follows the method regularly used.",
        "cash": "Cash basis: a sale is income when paid for and an expense counts when you pay it.",
        "accrual": "Accrual basis: a sale is income when you are entitled to it, even if payment is postponed or in instalments.",
        "depends": "Bad debts, absorption costing, long-term contracts and the unpaid-liability rule all assume accrual books.",
        "change": "A change needs the Commissioner's written approval and adjustments so no item is taxed twice or missed.",
    },
    svc=svc("Set Up the Right Books From Day One",
            "We look at how your business sells and pays, recommend the method, set up the books to match, and apply for the Commissioner's approval if you need to change.",
            ["Advice on cash or accrual for your type of business",
             "Chart of accounts and month-end routine to match the method",
             "Application to the Commissioner under section 32(4) where a change is needed",
             "Transition adjustments under section 32(5)",
             "Annual return prepared on the chosen basis"],
            ["Mixing methods between years can tax the same sale twice or not at all",
             "Claiming bad debts on cash books gets them added back",
             "Changing method without approval leaves the return open to amendment"],
            "Not sure which method your books use?", "Help me choose a method"),
    cta_p="Tell us what you sell, how customers pay and how suppliers are paid; we recommend a method and set up the books for it.",
    wa_text="Assalam o Alaikum, mujhe samajhna hai ke mere business ke liye cash basis behtar hai ya accrual. Rehnumai kar dein.",
    about=ito("32", "33", "34", "35", "36"),
    body=f"""
<h2 id="rule">What Section 32 Says</h2>
<p>{law("32(1)")}: "a person's income chargeable to tax shall be computed in accordance with the method of accounting regularly employed by such person." {law("32(2)")} then draws the line: "a company shall account for income chargeable to tax under the head 'Income from Business' on an accrual basis, while other persons may account for such income on a cash or accrual basis."</p>
<p>Three practical points follow.</p>
<ul>
<li>The method must be one you <em>regularly</em> employ, consistently, in your books and every return.</li>
<li>Under {law("32(3)")}, the Board "may prescribe that any class of persons shall account" on one basis. Check whether a rule applies to your trade before choosing.</li>
<li>A sole proprietorship that becomes a private limited company must move to accrual; see our guide on {a(X["conv"], "converting to a private limited company")}.</li>
</ul>

<h2 id="cash">How Cash Basis Works</h2>
<p>{law("33")} is one sentence: a cash-basis person "shall derive income when it is received and shall incur expenditure when it is paid."</p>
<p>It suits businesses where most sales are paid on the spot and most costs are paid as incurred: a barber, a tuition academy collecting monthly fees in advance, a small grocery, a consultant who is paid before releasing work. The books are a cash book and a bank book, and profit is close to the movement of money.</p>
<p>Its limits:</p>
<ul>
<li>Year-end timing is visible. Collecting a large payment on 1 July instead of 30 June moves it to the next tax year; auditors notice patterns.</li>
<li>There is no bad debt deduction, because unpaid sales were never income.</li>
<li>Expenses paid in advance (a year's rent in June) are deducted when paid, unless they are capital or prepaid for a period beyond the year, which still have to be spread under the depreciation, amortisation or pre-commencement rules.</li>
</ul>

<h2 id="accrual">How Accrual Basis Works</h2>
<p>Under {law("34(1)")}, an accrual-basis person "shall derive income when it is due to the person and shall incur expenditure when it is payable by the person."</p>
<ul>
<li><strong>When income is due:</strong> {law("34(2)")} says an amount is due "when the person becomes entitled to receive it even if the time for discharge of the entitlement is postponed or the amount is payable by instalments." Goods delivered on 25 June on 60-day credit are income of the year ending 30 June.</li>
<li><strong>When an expense is payable:</strong> {law("34(3)")} says "when all the events that determine liability have occurred and the amount of the liability can be determined with reasonable accuracy." An electricity bill for June, received in July, is a June expense. A possible future penalty that has not been imposed is not.</li>
</ul>
<p>Accrual suits credit businesses: wholesalers and distributors, contractors, manufacturers, consultants who invoice monthly and wait. It gives a truer picture of profit, and banks lending to the business usually expect it.</p>
{table(["Event", "Cash basis", "Accrual basis"], [
    ["Credit sale invoiced 20 June 2026, paid 15 August 2026", "Income of tax year 2027", "Income of tax year 2026"],
    ["Supplier bill dated 28 June 2026, paid 10 July 2026", "Expense of tax year 2027", "Expense of tax year 2026"],
    ["Customer advance received 25 June 2026 for goods delivered in July", "Income of tax year 2026", "Income when goods are delivered and the sale is due, tax year 2027"],
    ["Invoice that is never paid", "Never income", "Income, then a possible bad debt under section 29"],
])}

<h2 id="depends">Rules That Only Work on Accrual</h2>
<p>Several provisions assume accrual books, so the choice has knock-on effects:</p>
<ul>
<li><strong>Bad debts (section 29):</strong> require the debt to have been included in income earlier. See {a("/blogs/sole-proprietor-bad-debts-written-off-pakistan", "bad debts for sole proprietors")}.</li>
<li><strong>Stock costing (section 35(5)):</strong> accrual-basis persons "shall" use absorption costing; cash-basis persons may use prime cost. See {a("/blogs/sole-proprietor-closing-stock-valuation-pakistan", "closing stock valuation")}.</li>
<li><strong>Long-term contracts (section 36(1)):</strong> the percentage of completion method applies to "a person accounting ... on an accrual basis". See {a("/blogs/sole-proprietor-long-term-contracts-section-36-pakistan", "long-term contracts")}.</li>
<li><strong>Unpaid liabilities (section 34(5)):</strong> an expense deducted but not paid within three years of the end of the tax year becomes income in the following year. See {a("/blogs/sole-proprietor-unpaid-supplier-bills-section-34-pakistan", "unpaid supplier bills")}.</li>
</ul>

<h2 id="choose">Choosing: A Simple Test</h2>
<ol>
<li>What share of your sales is on credit at 30 June? If it is small and stable, cash basis is simpler.</li>
<li>Do you hold stock or work in progress of any size? Then you are already doing accrual-style accounting for stock; full accrual is usually cleaner.</li>
<li>Do you sell to companies or government, who deduct tax under section 153 when they pay? On cash basis the income and the tax credit both fall in the payment year, which keeps them aligned.</li>
<li>Will you borrow from a bank or convert to a company within a few years? Accrual books avoid a later conversion.</li>
</ol>
<p>Whatever you choose, record it in a note to your accounts and apply it every year.</p>

<h2 id="change">Changing Your Method</h2>
<p>{law("32(4)")}: "A person may apply, in writing, for a change in the person's method of accounting and the Commissioner may, by order in writing, approve such an application but only if satisfied that the change is necessary to clearly reflect the person's income". Growth into credit sales is the usual reason.</p>
<p>After approval, {law("32(5)")} requires adjustments "so that no item is omitted and no item is taken into account more than once." Moving from cash to accrual, debtors at the changeover date would otherwise never be taxed (they were not received in the old year and are not "due" in the new year because they became due earlier), so they are brought in as an adjustment. Creditors are treated the other way round. We prepare the opening adjustment schedule with the application.</p>
""",
    faqs=[
        ("Can a sole proprietor use cash basis accounting in Pakistan?",
         "Yes. Section 32(2) requires companies to use accrual accounting but allows other persons, including individuals in business, to use cash or accrual, unless the Board prescribes otherwise for their class."),
        ("When is a credit sale taxable on accrual basis?",
         "When you become entitled to receive it, even if payment is postponed or in instalments, under section 34(2). Goods delivered in June on credit are income of that tax year."),
        ("Can I switch from cash to accrual this year?",
         "Only with the Commissioner's written approval under section 32(4), and with section 32(5) adjustments so that no item is omitted or counted twice."),
        ("Which method gives lower tax?",
         "Neither over time. The method changes timing, not the total. Choose the one that reflects your business; switching to delay tax needs approval and adjustments."),
        ("Is my method stated anywhere in the return?",
         "Your accounts should state it, and every return must follow it consistently. A notice under section 122 often starts with figures that only make sense on a different basis."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[("/blogs/sole-proprietor-bad-debts-written-off-pakistan", "Bad debts deduction"), (X["rec"], "Records a sole proprietor must keep"),
             (X["conv"], "Converting to a private limited company"), ("/blogs/sole-proprietor-closing-stock-valuation-pakistan", "Closing stock valuation")],
)
