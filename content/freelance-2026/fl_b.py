from fl_common import X, S_ITO, S_IRIS, S_ATL, S_PSEB, a, table, svc, post, legis, sec

# ───────────────────────────── 3. PROPERTY / CAR FROM FREELANCE EARNINGS ─────────────────────────────
PROP = post(
    slug="freelancer-property-car-purchase-source-of-funds-pakistan",
    title="Freelancer Buying Property or a Car: Source of Funds",
    h1="Buying a Plot, House or Car With Freelance Earnings: Proving the Source of Funds Under Section 111",
    crumb="Freelancer Property Purchase",
    description="Freelancer buying property or a car? How s.111 tests the source of funds, the Rs 5m s.111(4) limit, the s.111(4A) imputable income rule and the papers to keep.",
    keywords="freelancer buy property pakistan tax, freelancer source of funds fbr, section 111 freelancer, imputable income 111(4a), freelancer car purchase tax, payoneer money property purchase",
    read="11 min read",
    banner="The first big purchase is when a freelancer's tax file is actually read. Make sure it tells the same story as the bank.",
    tldr=("When a freelancer buys a plot, house, flat or car, the purchase must be explained from declared income. Section 111(1) of the "
          "Income Tax Ordinance lets the Commissioner tax as income any investment whose source is not satisfactorily explained. "
          "Section 111(4) protects foreign exchange remitted through normal banking channels and encashed by a scheduled bank, but only up "
          "to Rs 5 million in a tax year and only with the bank's certificate. Section 111(4A) adds a second limit for income taxed under "
          "final tax, such as freelance proceeds under section 154A: it counts only as 'imputable income' unless the excess is attributed "
          "to that business and audited accounts are furnished. File every year, keep the bank certificates, and let the wealth statement "
          "show the savings building up before the purchase."),
    lead=("For years a freelancer's tax file can be quiet: proceeds arrive, the bank deducts 0.25% (PSEB-registered IT exporters) or 1%, a return is filed. Then the "
          "freelancer buys a plot for Rs 1.5 crore or a car for Rs 60 lakh, and the purchase is reported. The question that follows is not "
          "about the rate on freelance income; it is whether the money for the purchase is explained. This guide shows how the Ordinance "
          "tests that and how to prepare before you buy."),
    answers={
        "test": "Section 111(1) taxes an unexplained investment or expenditure as income from other sources.",
        "remit": "Up to Rs 5 million a tax year of bank-channel foreign exchange, encashed with a bank certificate, is outside s.111(1).",
        "imputable": "Final-tax income explains a purchase only up to its imputable income, unless audited accounts support more (s.111(4A)).",
        "buying": "The buyer of property pays s.236K on fair market value; the transfer is checked against the ATL.",
        "car": "A new car carries s.231B tax at registration; the amount depends on engine size and ATL status.",
        "prepare": "File on time, keep bank certificates, and let the wealth statement show savings before the purchase.",
    },
    svc=svc("We Prepare Your File Before You Buy",
            "We review your declared income and wealth statements against the planned purchase, close gaps by revision where the law allows, and assemble the evidence pack.",
            ["Past returns and wealth statements reviewed against the purchase", "Bank certificates collected and matched to declared proceeds",
             "Wealth statement revision where an omission exists (s.116(3))", "ATL status confirmed before the transfer",
             "Reply drafted if a section 111 notice arrives"],
            ["Buying before the funds appear in any filed wealth statement",
             "Relying on proceeds received through friends' accounts or cash",
             "Assuming all final-tax income explains any purchase without limit",
             "Off-ATL purchase, which raises the property and car taxes"],
            "Planning to buy property or a car from freelance income?", "Check my file before I buy",
            fee=("Freelancer return Rs 5,000 and wealth statement only Rs 2,000; FBR notice response from Rs 5,000, as published on our "
                 "pricing page. A pre-purchase file review is a fixed fee confirmed before work starts.")),
    cta_p="Send your last two returns and wealth statements, the planned purchase price, and your bank certificates. We reply within office hours.",
    wa_text="Assalam o Alaikum, main freelancer hoon aur freelancing ki kamai se plot/ghar/gaari lena hai. Source of funds aur file check karwani hai.",
    about=legis(["2(28A)", "68", "111", "114", "116", "154A", "231B", "236C", "236K"]),
    body=f"""
<h2 id="test">How a Purchase Is Tested: Section 111(1)</h2>
<p>{sec("111(1)")} applies where "a person has made any investment or is the owner of any money or valuable article" or "has incurred any expenditure", and "offers no explanation about the nature and source" of the funds, or the explanation is not, "in the Commissioner's opinion, satisfactory". The value of the investment is then included in income "under the head 'Income from Other Sources' to the extent it is not adequately explained" and taxed at full rates.</p>
<p>The test is about the money, not the asset. A plot bought from savings accumulated over three declared years is explained. A plot bought in a year when the wealth statement shows modest bank balances, with no declared income large enough to fund it, is not. {sec("111(3)")} adds that if the declared cost of an investment is less than its reasonable cost, the Commissioner may tax the difference, so the price declared must also be realistic.</p>

<h2 id="remit">The Rs 5 Million Shield in Section 111(4)</h2>
<p>{sec("111(4)")} says sub-section (1) "does not apply to any amount of foreign exchange remitted from outside Pakistan through normal banking channels not exceeding five million Rupees in a tax year that is en-cashed into rupees by a scheduled bank and a certificate from such bank is produced to that effect". The Explanation adds that remittances through money service bureaus, exchange companies and money transfer operators count as normal banking channels.</p>
{table(["Feature of section 111(4)", "What it means for a freelancer"], [
    ["Foreign exchange remitted from outside Pakistan", "Client or platform payments arriving from abroad qualify; money moved between your own Pakistani accounts does not"],
    ["Through normal banking channels", "Bank transfers, and transfers through exchange companies and money transfer operators, count"],
    ["Not exceeding Rs 5 million in a tax year", "The shield is capped per tax year; amounts above it must be explained in the ordinary way"],
    ["En-cashed into rupees by a scheduled bank", "Converted into rupees by the bank; keep the conversion record"],
    ["Certificate from the bank", "Without the certificate the protection is not available, so collect it every year"],
])}
<p>Freelance proceeds are, of course, declared income anyway. The shield matters most where records are thin, for example a year when the return was filed late or the proceeds were understated. The cleaner route is a correct return and wealth statement every year; section 111(4) is a backstop, not a plan.</p>

<h2 id="imputable">The Limit Most Freelancers Miss: Section 111(4A)</h2>
<p>Most freelancers' proceeds are taxed under {sec("154A")} as final tax when its conditions are met. {sec("111(4A)")} provides that where a taxpayer, explaining the source of an amount under sub-section (1), "takes into account any source of income which is subject to final tax", the taxpayer "shall not be entitled to take credit of any sum as is in excess of imputable income, unless the excess amount is reasonably attributed to the business activities subject to final tax and the taxpayer furnishes financial statements and accounts duly audited by a chartered accountant".</p>
<p>{sec("2(28A)")} defines "imputable income" in relation to an amount subject to final tax as "the income which would have resulted in the same tax, had this amount not been subject to final tax". In plain terms: take the tax the bank deducted, and ask what income at the normal rates would have produced that same tax. Because 0.25% or 1% of proceeds is a small tax, the imputable income it represents can be much smaller than the proceeds themselves.</p>
<p>That is why a freelancer who wants to rely on several years of final-tax proceeds to fund a large purchase should prepare in advance: either by keeping business accounts that can be audited and that attribute the money to the freelance business, or by making sure other explanations are available, such as the section 111(4) certificates within their limit. We look at the figures before the purchase, not after a notice.</p>

<h2 id="buying">Taxes at the Property Transfer</h2>
<p>Separately from section 111, the transfer itself carries advance taxes. For a buyer on the Active Taxpayers List, {sec("236K")} collects 1.25% of fair market value; for a seller on the list, {sec("236C")} collects 2.75% of the consideration. Off the list, both are higher under the Tenth Schedule. Fair market value is set under {sec("68")}, and FBR's valuation tables are the floor; our {a(X["fbrval"], "FBR valuation tables guide")} and {a(X["prop"], "property transfer tax guide")} cover the figures.</p>
<p>Being on the ATL on the day of transfer is worth checking a week in advance: a freelancer who missed last year's deadline is off the list until the return is filed and the surcharge or Form ATL-U route is used. Our {a(X["atl"], "ATL status guide")} shows how to check.</p>

<h2 id="car">Buying a Car</h2>
<p>A new car carries advance tax under {sec("231B")} at registration, calculated on value by engine capacity in the First Schedule, and the rate is higher for persons not on the ATL. The car also enters the wealth statement at cost, so its source is tested in the same way as a plot. Our {a(X["vehicle"], "car purchase tax guide")} gives the table.</p>

<h2 id="prepare">A Pre-Purchase Checklist for Freelancers</h2>
<ol>
<li><strong>Returns filed for every year</strong> in which you earned, with proceeds declared as received.</li>
<li><strong>Wealth statements reconcile:</strong> each year's closing wealth minus opening wealth equals income less expenses. If an earlier statement left something out, {sec("116(3)")} allows a revised statement before a section 122(9) notice for that year.</li>
<li><strong>Bank certificates collected</strong> for each tax year, both for the section 154A deduction and for encashment under section 111(4).</li>
<li><strong>Proceeds in your own name:</strong> money received through relatives' or friends' accounts is the hardest to explain.</li>
<li><strong>ATL confirmed</strong> a week before the transfer or registration.</li>
<li><strong>Payment through the bank:</strong> pay the seller from the account the wealth statement shows, so the trail is unbroken.</li>
</ol>
<p>If a notice under section 111 has already arrived, our {a(X["s111"], "section 111 notice guide")} explains the reply.</p>
""",
    faqs=[
        ("Can FBR question how a freelancer paid for a plot or house?",
         "Yes. Section 111(1) lets the Commissioner treat an investment as income where its source is not satisfactorily explained."),
        ("Does section 111(4) protect all my foreign freelance payments?",
         "No. It covers foreign exchange remitted through normal banking channels and encashed by a scheduled bank, up to Rs 5 million in a tax year, and only with the bank's certificate."),
        ("What is imputable income for a freelancer?",
         "Section 2(28A) defines it as the income that would have produced the same tax had the amount not been under final tax. Section 111(4A) limits final-tax income to that figure when explaining a purchase, unless audited accounts support more."),
        ("Do I need audited accounts to buy property from freelance income?",
         "Only if you want to rely on final-tax income above its imputable income. Section 111(4A) then requires the excess to be attributed to that business with accounts audited by a chartered accountant."),
        ("What tax do I pay when buying property as a freelancer on the ATL?",
         "Section 236K collects 1.25% of fair market value from a buyer on the ATL. It is higher off the list under the Tenth Schedule."),
        ("Is money received in a relative's account a problem?",
         "It is the hardest to explain. Proceeds should arrive in your own account so that the bank certificates and wealth statement match."),
        ("Can I fix an old wealth statement before buying?",
         "Section 116(3) allows a revised wealth statement with reasons and a revised reconciliation before a section 122(9) notice for that year."),
    ],
    sources=[S_ITO, S_ATL, S_IRIS],
    related=[(X["s111"], "Section 111 notice reply"), (X["prop"], "Property transfer tax 236C and 236K"),
             (X["fws"], "Freelancer wealth statement"), ("/blogs/section-154a-final-tax-conditions-opt-out-freelancers", "Section 154A final tax conditions")],
)

# ───────────────────────────── 4. HIRING A TEAM ─────────────────────────────
TEAM = post(
    slug="freelancer-hiring-team-pakistan-withholding-tax",
    title="Freelancer Hiring a Team: Withholding Tax Duties",
    h1="Freelancer Hiring a Team in Pakistan: Salary Tax, Section 153 and Statements That Protect Your Final Tax",
    crumb="Freelancer Hiring a Team",
    description="Hiring staff or sub-contractors as a freelancer? When you must deduct tax (ss.149, 153), when you become a prescribed person, and the statements to file.",
    keywords="freelancer hiring employees tax pakistan, freelancer agency withholding tax, section 149 freelancer employer, prescribed person individual 100 million, freelancer team salary tax, freelance agency pakistan tax",
    read="10 min read",
    banner="The day a freelancer pays someone else is the day the Ordinance starts treating them as a withholding agent too.",
    tldr=("A freelancer who pays staff a salary is a 'person responsible for paying salary' under section 149 of the Income Tax Ordinance and "
          "must deduct tax at the employee's average rate when the employee's salary is taxable (above Rs 600,000 a year at the tax year 2027 "
          "slabs). Payments to sub-contractors for services carry section 153 withholding only when you are a 'prescribed person', which for "
          "an individual means turnover of Rs 100 million or more in any preceding tax year. Tax deducted must be paid to FBR and reported "
          "in withholding statements under section 165. Missing these duties makes you personally liable for the tax under section 161, and "
          "an unfiled required statement also breaks condition (b) of section 154A(2), which can cost you final-tax treatment."),
    lead=("Many successful freelancers grow into small studios: a junior developer here, a designer there, a part-time accountant. The "
          "revenue still arrives as export proceeds, but the moment money goes out to people in Pakistan, new duties start. They are not "
          "complicated, and getting them right protects the final tax on your own income: 0.25% if you are a PSEB-registered IT exporter, 1% otherwise."),
    answers={
        "salary": "If you pay staff a salary, s.149 makes you deduct tax at their average rate once their salary is taxable.",
        "contractors": "Section 153 withholding on services applies to you only as a prescribed person: an individual with turnover of Rs 100m or more.",
        "statements": "Deductions are paid to FBR and reported in withholding statements under s.165.",
        "liability": "Fail to deduct or pay over and s.161 makes you personally liable for the tax.",
        "final": "An unfiled required statement breaks s.154A(2)(b) and can end final taxation for your own proceeds.",
        "setup": "Use written contracts, pay through the bank, and keep one file per person.",
    },
    svc=svc("We Run Your Team's Tax Compliance",
            "We set up salary tax deductions, check whether you are a prescribed person, prepare challans and file the withholding statements so your own final tax stays safe.",
            ["Employee or contractor decision for each team member", "Salary tax worked out at each employee's average rate",
             "Prescribed-person check from your turnover history", "Challans prepared and statements filed under s.165",
             "Certificates issued to staff for their returns"],
            ["No deduction from a taxable salary, so the tax becomes yours under s.161",
             "A required statement never filed, which breaks s.154A(2)(b)",
             "Cash payments with no contract or receipt",
             "Treating a full-time staff member as a contractor"],
            "Paying a team from freelance income?", "Set up my team's tax",
            fee=("Withholding tax statement Rs 3,000 a month and freelancer return Rs 5,000, as published on our pricing page. Payroll set-up "
                 "is a fixed fee confirmed before work starts.")),
    cta_p="Send a list of the people you pay, how much and how often, and your turnover for the last three tax years. We reply within office hours.",
    wa_text="Assalam o Alaikum, main freelancer hoon aur apni team ko salary/payment deta hoon. Withholding tax aur statements ka set-up karwana hai.",
    about=legis(["2(20)", "2(22)", "149", "153", "154A", "161", "165", "168"]),
    body=f"""
<h2 id="salary">Paying Staff a Salary: Section 149</h2>
<p>{sec("149(1)")} begins: "Every person responsible for paying salary to an employee shall, at the time of payment, deduct tax from the amount paid at the employee's average rate of tax computed at the rates specified in Division I of Part I of the First Schedule on the estimated income of the employee chargeable under the head 'Salary'". It does not limit the duty to companies. An individual freelancer who engages and pays an employee is an "employer" under {sec("2(21)")}, "any person who engages and remunerates an employee".</p>
<p>Whether there is tax to deduct depends on the employee's salary. At the tax year 2027 slabs, salary up to Rs 600,000 a year is taxed at 0%; above that, 1% applies up to Rs 1,200,000, then Rs 6,000 plus 11% up to Rs 2,200,000, rising to 35% above Rs 7 million. A junior assistant on Rs 45,000 a month has no tax to deduct; a senior developer on Rs 250,000 a month does. Our {a(X["s149"], "section 149 guide")} shows the monthly calculation.</p>
{table(["Monthly salary", "Annual salary", "Tax to deduct?"], [
    ["Rs 45,000", "Rs 540,000", "No: below Rs 600,000"],
    ["Rs 80,000", "Rs 960,000", "Yes: 1% band (Rs 3,600 a year, Rs 300 a month)"],
    ["Rs 150,000", "Rs 1,800,000", "Yes: Rs 6,000 + 11% of Rs 600,000 = Rs 72,000 a year (Rs 6,000 a month)"],
])}
<p>Before applying section 149, decide whether each person is really an employee. Under {sec("2(22)")}, employment includes "a position entitling the holder to a fixed or ascertainable remuneration". A full-time team member with a fixed monthly pay, working hours and leave is an employee, whatever the contract is called.</p>

<h2 id="contractors">Paying Sub-Contractors: When Section 153 Applies to You</h2>
<p>Section 153 requires a "prescribed person" to deduct tax when paying for services, goods and contracts. The definition in {sec("153(7)")} lists the Federal Government, companies, certain associations of persons and others, and for individuals it says: "(i) an individual, having turnover of one hundred million rupees or above in any of the preceding tax years". An association of persons is a prescribed person on the same Rs 100 million test, and a person registered under the Sales Tax Act 1990 is one if its turnover reaches that figure.</p>
<p>Most individual freelancers are therefore not prescribed persons and do not deduct section 153 tax when they pay a Pakistani designer or developer for a job. A freelancer whose turnover has crossed Rs 100 million in any preceding tax year is, and from then on must deduct at the section 153 rates: for services, 4% for IT and IT-enabled services, 14% for other services, and 15% for independent professionals, among others. Our {a(X["wht"], "withholding tax on services guide")} has the full table.</p>

<h2 id="statements">Paying the Tax and Filing Statements</h2>
<p>Tax deducted is not yours to keep until the year end. It is paid to FBR through a computerised payment receipt, and {sec("165(1)")} requires every person deducting tax from a payment under Division III to file statements of the deductions. Section 149 and section 153 are both in Division III. The statement periods and due dates are in our {a(X["whtdl"], "withholding statement deadlines guide")}, and the filing steps in our {a(X["whtstmt"], "monthly statement guide")}.</p>
<p>Give each employee a certificate of the tax deducted so that they can claim it in their own return; the credit for them comes from {sec("168(2)")}.</p>

<h2 id="liability">If You Do Not Deduct: Section 161</h2>
<p>{sec("161(1)")} provides that where a person fails to deduct tax from a payment as required under Division III, or having deducted it fails to pay it to the Commissioner, "the person shall be personally liable to pay the amount of tax to the Commissioner". Under {sec("161(1A)")} no recovery is made without an opportunity of being heard, but the liability itself is the full tax that should have been deducted. A freelancer who pays a senior developer Rs 150,000 a month for a year without deducting can be asked for the Rs 72,000 that should have been withheld, out of their own pocket.</p>

<h2 id="final">The Link to Your Own Final Tax</h2>
<p>This is the reason the duties matter beyond the tax involved. {sec("154A(2)")} makes the bank's deduction on your proceeds a final tax only if, among other conditions, "(b) withholding tax statements for the relevant tax year have been filed if required under the Ordinance". A freelancer who must file statements because they deduct salary tax, and does not, fails that condition. Under {sec("154A(3)")} the proceeds then fall out of final taxation and are taxed at normal rates on profit. Our guide to the {a("/blogs/section-154a-final-tax-conditions-opt-out-freelancers", "section 154A conditions")} explains the consequences.</p>

<h2 id="example">A Worked Example: A Three-Person Studio</h2>
<p>Take a freelance developer in Lahore whose own proceeds were Rs 40 million last tax year, and who now pays three people: an assistant on Rs 45,000 a month, a developer on Rs 150,000 a month on an employment letter, and an outside designer paid Rs 200,000 for a single project.</p>
{table(["Payment", "Duty", "Result"], [
    ["Assistant, Rs 45,000 a month", "Section 149, salary below Rs 600,000 a year", "No tax to deduct; keep the salary record"],
    ["Developer, Rs 150,000 a month", "Section 149 at the average rate", "Deduct Rs 6,000 a month, pay it to FBR, report it in the statement"],
    ["Designer, Rs 200,000 one-off", "Section 153 only for a prescribed person", "Turnover below Rs 100 million in every preceding year: no section 153 deduction"],
])}
<p>Because the developer's salary tax is deducted, statements are required, and filing them keeps condition (b) of section 154A(2) met for the studio owner's own proceeds. If the owner's turnover later reaches Rs 100 million in a tax year, the designer's next invoice in a following year would carry section 153 deduction as well.</p>

<h2 id="setup">Setting Up a Team the Right Way</h2>
<ul>
<li><strong>Written terms for everyone:</strong> an employment letter for staff, a service agreement for contractors.</li>
<li><strong>Pay through the bank,</strong> into the person's own account, every month.</li>
<li><strong>One file per person:</strong> CNIC, contract, monthly salary sheet, tax deducted, certificate issued.</li>
<li><strong>Review your turnover each year</strong> against the Rs 100 million prescribed-person test.</li>
<li><strong>Check other employer duties</strong> such as EOBI registration once you have staff; see our {a(X["eobi"], "EOBI guide")}.</li>
</ul>
""",
    faqs=[
        ("Does a freelancer have to deduct tax from employees' salaries?",
         "Yes, where the salary is taxable. Section 149(1) applies to every person responsible for paying salary, and an individual who engages and pays an employee is an employer under section 2(21)."),
        ("Do I deduct tax when I pay a Pakistani freelancer for a job?",
         "Only if you are a prescribed person under section 153(7). For an individual that means turnover of Rs 100 million or more in any preceding tax year."),
        ("What happens if I do not deduct the tax?",
         "Section 161(1) makes you personally liable for the tax that should have been deducted, after an opportunity of being heard under section 161(1A)."),
        ("Can missing a withholding statement affect my own 0.25% or 1% tax?",
         "Yes. Section 154A(2)(b) makes final taxation depend on filing required withholding statements. Missing one moves your proceeds to normal taxation under section 154A(3)."),
        ("Is there tax to deduct from a staff member earning Rs 45,000 a month?",
         "No. Rs 540,000 a year is below the Rs 600,000 threshold in the tax year 2027 salary slabs."),
        ("What does it cost to file withholding statements?",
         "Our published fee for a withholding tax statement is Rs 3,000 a month."),
        ("Should team members be employees or contractors?",
         "It depends on the real arrangement. A fixed or ascertainable salary for a position is employment under section 2(22); task-based work for several clients points to a contractor."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["s149"], "Section 149 salary tax"), (X["wht"], "Withholding tax on services"),
             (X["whtdl"], "Withholding statement deadlines"), ("/blogs/section-154a-final-tax-conditions-opt-out-freelancers", "Section 154A final tax conditions")],
)

# ───────────────────────────── 5. PAKISTAN-SOURCE OR FOREIGN ─────────────────────────────
SOURCE = post(
    slug="freelance-income-pakistan-source-or-foreign-income",
    title="Is Freelance Income Foreign Income? Source Rules",
    h1="Is Freelance Income From Foreign Clients 'Foreign Income'? Pakistan-Source Rules, Section 116A and Living Abroad",
    crumb="Freelance Income Source",
    description="Foreign clients do not make freelance income foreign. Pakistan-source rules (s.101), what it means for s.116A and foreign tax, and moving abroad.",
    keywords="is freelance income foreign income, freelance income pakistan source, foreign income statement freelancer 116a, freelancer moving abroad tax pakistan, foreign tax credit freelancer, non resident freelancer tax pakistan",
    read="10 min read",
    banner="Who pays you does not decide where your income comes from. Where you do the work does.",
    tldr=("Under section 101(2) of the Income Tax Ordinance, business income of a resident is Pakistan-source to the extent it is derived "
          "from a business carried on in Pakistan. A freelancer who works from Pakistan for foreign clients earns Pakistan-source income, "
          "even though the money comes from abroad. Three consequences follow: the income is not 'foreign income' for the US$10,000 test "
          "in section 116A (although balances held abroad count as foreign assets for its US$100,000 test); foreign tax withheld on it gets "
          "no credit under section 103, which covers foreign-source income; and a freelancer who becomes non-resident is taxed in Pakistan "
          "only on Pakistan-source income under section 11(6), which for business income of a non-resident turns mainly on a permanent "
          "establishment in Pakistan."),
    lead=("Freelancers often describe their earnings as foreign income, and many forms and conversations use the phrase loosely. In the "
          "Ordinance it has a precise meaning, and getting it right changes which statements you file, whether foreign tax can be "
          "credited, and what happens when you move abroad."),
    answers={
        "rule": "Business income of a resident is Pakistan-source if derived from a business carried on in Pakistan (s.101(2)).",
        "residence": "Residence under s.82 decides whether foreign-source income is taxed at all (s.11(5)-(6)).",
        "s116a": "Section 116A's US$10,000 foreign income test does not catch Pakistan-source freelance income, but foreign balances count toward US$100,000 of assets.",
        "credit": "Foreign tax on Pakistan-source income gets no s.103 credit, and final taxation bars it anyway (s.154A(2)(d)).",
        "abroad": "A non-resident is taxed only on Pakistan-source income; business income turns on a permanent establishment in Pakistan (s.101(3)).",
        "year": "In the year you move, residence is tested on days present and the citizen rule in s.82(d).",
    },
    svc=svc("We Settle Where Your Income Comes From, Then File",
            "We test residence for the year, classify each income stream by source, decide which statements apply, and file the return to match.",
            ["Residence test under section 82 for the year", "Each income stream classified as Pakistan- or foreign-source",
             "Section 116A threshold checked on income and on assets", "Foreign tax position reviewed before filing",
             "Return and wealth statement filed, ATL confirmed"],
            ["Calling freelance proceeds 'foreign income' in the return",
             "Expecting a credit for tax withheld by a foreign platform",
             "Ignoring foreign balances when testing the US$100,000 asset threshold",
             "Stopping Pakistani filing after moving abroad without checking residence"],
            "Unsure how to declare foreign-client income?", "Check my income source"),
    cta_p="Send your days in Pakistan this tax year, where you worked from, and a list of your income streams. We reply within office hours.",
    wa_text="Assalam o Alaikum, main foreign clients ke liye freelancing karta/karti hoon. Income Pakistan-source hai ya foreign, aur 116A statement lagegi? Guide kar dein.",
    about=legis(["11", "82", "101", "103", "116", "116A", "154A"]),
    body=f"""
<h2 id="rule">The Rule: Where the Business Is Carried On</h2>
<p>{sec("101(2)")} says "Business income of a resident person shall be Pakistan-source income to the extent to which the income is derived from any business carried on in Pakistan." Freelancing is a business: you sell services, on your own account, to clients. If you do that work from Lahore, Karachi or anywhere else in Pakistan, the business is carried on in Pakistan and the income is Pakistan-source. The client's country, the platform's location and the currency of payment do not change it.</p>
<p>{sec("101(16)")} gives the other side: "An amount shall be foreign-source income to the extent to which it is not Pakistan-source income." Income from a business you actually carry on abroad, such as rent from a flat in Dubai or profit on a foreign bank deposit, is foreign-source. Your freelance work from Pakistan is not.</p>
{table(["Income", "Usual source", "Why"], [
    ["Freelance proceeds for work done in Pakistan", "Pakistan-source", "Business carried on in Pakistan (s.101(2))"],
    ["Salary from a remote job done in Pakistan", "Pakistan-source", "Employment exercised in Pakistan (s.101(1)(a))"],
    ["Profit on a foreign bank or wallet balance", "Foreign-source", "Not within the Pakistan-source rules"],
    ["Rent from property abroad", "Foreign-source", "Property situated outside Pakistan"],
])}

<h2 id="residence">Residence Decides What Is Taxed</h2>
<p>Source and residence work together. {sec("11(5)")} computes a resident's income "by taking into account amounts that are Pakistan-source income and amounts that are foreign-source income"; {sec("11(6)")} computes a non-resident's income "by taking into account only amounts that are Pakistan-source income". Under {sec("82")}, an individual is resident for a tax year with 183 days or more in Pakistan, or, being a citizen, if not present in any other country for more than 182 days during the year or not a resident taxpayer of any other country. A freelancer living in Pakistan is resident and taxed on everything.</p>

<h2 id="s116a">What This Means for the Foreign Income and Assets Statement</h2>
<p>{sec("116A(1)")} requires a statement from "every resident taxpayer being an individual having foreign income of not less than ten thousand United States dollars or having foreign assets with a value of not less than one hundred thousand United States dollars". It asks for total foreign assets and liabilities at the year end, foreign assets transferred during the year, and particulars of foreign income and expenditure.</p>
<p>Because freelance income earned in Pakistan is Pakistan-source, receiving US$10,000 or more from foreign clients does not by itself make it "foreign income" for this test. The asset test is different. Money kept in a Payoneer, Wise or foreign bank account is a foreign asset, and the US$100,000 threshold counts its value together with your other foreign assets. A freelancer who keeps a large balance abroad, or owns property abroad, should check the asset test every year end. Our {a(X["fws"], "freelancer wealth statement guide")} shows how those balances are entered in the ordinary wealth statement, and our {a(X["f116a"], "section 116A guide")} covers the separate statement.</p>

<h2 id="credit">Foreign Tax on Your Earnings</h2>
<p>Some platforms or clients withhold tax under their own country's law. {sec("103(1)")} allows a credit only "where a resident taxpayer derives foreign source income" on which foreign income tax was paid. Pakistan-source freelance income does not qualify. In addition, if your proceeds are taxed as final tax under section 154A, condition (d) of {sec("154A(2)")} says "no credit for foreign taxes paid shall be allowed". The way to deal with foreign withholding is to prevent it, usually with the correct platform tax form (see our {a(X["w8"], "W-8BEN guide")}), or to recover it under the foreign country's procedure, or under a tax treaty where one applies.</p>

<h2 id="abroad">If You Move Abroad and Keep Freelancing</h2>
<p>A freelancer who settles abroad and stops being resident is taxed in Pakistan only on Pakistan-source income under section 11(6). For business income of a non-resident, {sec("101(3)")} makes it Pakistan-source "to the extent to which it is directly or indirectly attributable to (a) a permanent establishment of the non-resident person in Pakistan" and to the other items listed in that sub-section. Freelance work done entirely abroad, with no office, team or fixed place of business in Pakistan, is generally outside Pakistan tax once you are non-resident. Keep proof of residence abroad, such as a residence permit and the other country's tax registration, because section 82(d) treats a citizen as resident if not present in another country for more than 182 days or not a resident taxpayer of any other country.</p>
<p>A Pakistani bank account, Pakistani property or a team in Pakistan can still create Pakistan-source income or filing duties. Our {a(X["ovs"], "overseas freelancer guide")} covers returns for non-residents.</p>

<h2 id="year">The Year You Move</h2>
<p>Residence is decided for the whole tax year, from 1 July to 30 June. In the year of the move, count your days in Pakistan, and check the two citizen conditions in section 82(d): whether you were present in another country for more than 182 days, and whether you became a resident taxpayer of another country. If you remain resident for that year, all that year's freelance income is taxed in Pakistan as before, including the months after you left; if you become non-resident, only Pakistan-source income is. Getting this wrong in either direction is common, and it is worth settling before the return for that year is filed.</p>
""",
    faqs=[
        ("Is income from foreign clients 'foreign income' for a freelancer in Pakistan?",
         "No. Section 101(2) makes a resident's business income Pakistan-source when the business is carried on in Pakistan. Working from Pakistan for foreign clients is a business carried on in Pakistan."),
        ("Do I need to file the section 116A statement because I earn over US$10,000 from abroad?",
         "Not on that ground, because Pakistan-source freelance income is not foreign income. But section 116A also applies with foreign assets of US$100,000 or more, and foreign wallet or bank balances count."),
        ("Can I claim credit for tax a foreign platform deducted?",
         "No. Section 103 gives credit only on foreign-source income, and section 154A(2)(d) bars foreign tax credit under final taxation."),
        ("Is profit on my Payoneer or foreign bank balance foreign income?",
         "Profit earned on a balance held abroad is generally foreign-source income, taxable for a resident under section 11(5)."),
        ("If I move abroad, do I still pay tax in Pakistan on freelancing?",
         "As a non-resident you are taxed only on Pakistan-source income (s.11(6)). Business income of a non-resident is Pakistan-source mainly where attributable to a permanent establishment in Pakistan (s.101(3))."),
        ("How is residence decided in the year I move?",
         "Section 82 uses 183 days in Pakistan, and for citizens whether you were in another country for more than 182 days or are a resident taxpayer of another country, for the whole tax year from 1 July to 30 June."),
        ("What does it cost to file a freelancer return?",
         "Our published fee for a freelancer return with remittance disclosure is Rs 5,000; an overseas Pakistani return is Rs 6,000."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["fws"], "Freelancer wealth statement"), (X["f116a"], "Foreign assets statement (s.116A)"),
             (X["ovs"], "Overseas freelancer tax guide"), (X["w8"], "W-8BEN for Pakistani freelancers")],
)
