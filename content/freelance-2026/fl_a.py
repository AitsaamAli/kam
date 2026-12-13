from fl_common import X, S_ITO, S_IRIS, S_ATL, S_PSEB, a, table, svc, post, legis, sec

# ───────────────────────────── 1. REMOTE JOB ─────────────────────────────
REMOTE = post(
    slug="remote-job-foreign-company-tax-pakistan",
    title="Remote Job for a Foreign Company: Tax in Pakistan",
    h1="Working Remotely From Pakistan for a Foreign Employer: How Your Salary Is Taxed and How to File",
    crumb="Remote Job Tax",
    description="Salaried remotely by a foreign company while living in Pakistan? Why it is Pakistan-source salary (s.101), who pays the tax, and how to file the return.",
    keywords="remote job tax pakistan, foreign company salary tax pakistan, work from home foreign employer tax, remote employee fbr return, foreign salary pakistan tax, remote work tax pakistan 2026",
    read="11 min read",
    banner="A foreign payslip does not make a salary foreign. If the work is done in Pakistan, Pakistan taxes it, and nobody deducts the tax for you.",
    tldr=("If you are an employee of a foreign company and do the work from Pakistan, your pay is salary under section 12 of the Income "
          "Tax Ordinance and it is Pakistan-source income under section 101(1)(a), which covers salary \"received from any employment "
          "exercised in Pakistan, wherever paid\". It is taxed at the ordinary salary slabs. A foreign employer with no office in Pakistan "
          "normally deducts nothing under section 149, so the whole year's tax falls on you: pay it with your return, keep the bank "
          "certificates for every inflow, and file the return and wealth statement on time. If you are a contractor rather than an employee, "
          "the same money is business income from exporting a service, taxed under section 154A instead."),
    lead=("Remote jobs with companies in the Gulf, Europe and North America are now common among Pakistani developers, designers, "
          "accountants and support staff. Most of the tax guidance online is written for freelancers who sell services to many clients. "
          "A remote employee is in a different position under the law, and treating the salary like freelance proceeds is the most "
          "common error we correct. This guide sets out what the Ordinance says, who pays the tax, and what to file."),
    answers={
        "employee": "You are an employee if you hold a position with fixed or ascertainable pay (s.2(22)); then the pay is salary under s.12.",
        "source": "Salary for work done in Pakistan is Pakistan-source wherever it is paid (s.101(1)(a)).",
        "nobody": "A foreign employer usually deducts no tax under s.149, so you pay it yourself.",
        "foreigntax": "Tax withheld abroad on Pakistan-source salary gets no credit under s.103, which covers foreign-source income only.",
        "bank": "Keep the bank's encashment certificate: up to Rs 5 million a year is protected from s.111(1) questions under s.111(4).",
        "file": "File the return with salary declared, the tax paid, and a wealth statement that reconciles.",
    },
    svc=svc("We File Remote Employees' Returns Correctly",
            "We read your contract, decide salary or business income, compute the salary tax, set up payments and file the return and wealth statement.",
            ["Contract review: employee or contractor", "Salary tax worked out at the slab rates", "Payment challans prepared so the tax is paid in time",
             "Bank inflows matched to payslips and certificates", "Return and wealth statement filed, ATL checked"],
            ["Declaring salary as freelance proceeds and paying 1% instead of slab tax",
             "Assuming tax withheld abroad will be credited in Pakistan",
             "No tax paid during the year, so a large demand arrives with interest-free time gone",
             "Wealth statement that does not reconcile with a year's salary inflows"],
            "Working remotely for a foreign company?", "File my remote-salary return"),
    cta_p="Send your employment contract, three payslips and your bank statement for the tax year. We reply within office hours.",
    wa_text="Assalam o Alaikum, main Pakistan se ek foreign company ke liye remote job karta/karti hoon. Salary ka tax aur return file karwana hai.",
    about=legis(["2(20)", "2(22)", "12", "82", "101", "103", "111", "116", "137", "147", "149", "154A", "168"]),
    body=f"""
<h2 id="employee">Employee or Contractor: The First Question</h2>
<p>The Ordinance taxes the same money in two very different ways depending on the relationship. {sec("2(20)")} defines an employee as "any individual engaged in employment", and {sec("2(22)")} says employment includes "a position entitling the holder to a fixed or ascertainable remuneration". If your contract gives you a monthly or annual salary, a job title, leave and a notice period, you hold a position with ascertainable remuneration, and the pay is salary under {sec("12(1)")}. {sec("12(2)")} counts "any pay, wages or other remuneration", including leave pay and overtime.</p>
<p>If instead you invoice the company for work done, are paid per task or per hour without a position, and can work for others at the same time, you are more likely a contractor exporting a service. That money is business income, and the bank deducts tax on it under {sec("154A")}; our {a(X["ftax"], "freelancer tax guide")} covers that route.</p>
{table(["Pointer in the contract", "Points to salary", "Points to contractor"], [
    ["How pay is set", "Fixed monthly or annual amount", "Per invoice, task, hour or milestone"],
    ["Title and position", "Job title, reporting line, probation", "Service description only"],
    ["Leave and benefits", "Paid leave, bonus, health cover", "None; you bear your own costs"],
    ["Other clients", "Usually restricted", "Free to work for others"],
    ["Ending the relationship", "Notice period under an employment contract", "Ends with the project or by either side at will"],
])}
<p>Read the whole contract, not its title. Some agreements call the worker a "contractor" but set fixed pay, hours and leave; others call it "employment" through an employer-of-record service. What decides the head of income is the substance of the arrangement, and the head of income decides the rate.</p>

<h2 id="source">Why Pakistan Taxes It: Section 101(1)</h2>
<p>Many remote workers assume that a salary paid by a foreign company into a foreign or dollar account is foreign income. The Ordinance says otherwise. Under {sec("101(1)(a)")}, salary is Pakistan-source income "to the extent to which the salary (a) is received from any employment exercised in Pakistan, wherever paid". The place where the work is done decides the source, not the employer's country or the bank the money lands in.</p>
<p>Residence matters too. Under {sec("82")}, you are resident for a tax year if you are in Pakistan for 183 days or more, or, being a citizen, you are not present in any other country for more than 182 days or are not a resident taxpayer of any other country. {sec("11(5)")} taxes a resident on Pakistan-source and foreign-source income alike. A remote employee living in Pakistan is almost always resident and is always earning Pakistan-source salary, so the salary is taxable here either way.</p>

<h2 id="nobody">Nobody Deducts the Tax for You</h2>
<p>For a salaried person in a Pakistani company, {sec("149(1)")} makes the "person responsible for paying salary" deduct tax at the employee's average rate each month. A foreign company with no office, branch or payroll in Pakistan does not run a Pakistani payroll, so in practice nothing is deducted. The tax is still due. It is simply yours to pay.</p>
<p>That changes two things. First, you need to plan cash: the full year's tax at the salary slabs is payable when you file, unless you pay some of it earlier. {sec("147(1)")} requires advance tax from taxpayers whose income was charged to tax for the latest year, and excludes from it "(c) income subject to deduction of tax at source under section 149"; under {sec("147(2)")} it does not apply to an individual whose latest assessed taxable income, excluding those items, is less than one million rupees. We work out in each case whether quarterly advance tax applies to you; where it does not, the tax is paid with the return under {sec("137")}. Second, if the tax is left unpaid when the return is filed, the return shows tax payable and the recovery provisions follow.</p>
<p>The salary is taxed at the ordinary slab rates for salaried individuals in Division I of Part I of the First Schedule. For tax year 2027 the first Rs 600,000 a year is taxed at 0%, and the top rate of 35% applies above Rs 7 million after a fixed amount of Rs 1,424,000. Our {a(X["salcalc"], "salary tax calculator")} applies the full table to your figure.</p>

<h2 id="foreigntax">Tax Taken by Your Employer's Country</h2>
<p>Some employers, especially through an employer-of-record service, withhold tax under their own country's rules. That tax does not reduce your Pakistan tax automatically. {sec("103(1)")} allows a foreign tax credit only "where a resident taxpayer derives foreign source income" on which foreign income tax was paid. Your salary for work done in Pakistan is Pakistan-source under {sec("101(1)(a)")}, so section 103 does not apply to it. The practical answer is usually to give the employer or its payroll provider your Pakistan residence details so that the foreign tax is not withheld in the first place, or to recover it under that country's own procedure. A tax treaty between Pakistan and that country can change the position; read the treaty for that country before relying on it.</p>

<h2 id="bank">Your Bank, Section 154A and Section 111(4)</h2>
<p>When foreign currency arrives, the bank asks what it is for. {sec("154A(1)")} requires an authorised dealer to deduct tax from foreign exchange proceeds realised "on account of" exports of software, IT and IT-enabled services, "services or technical services rendered outside Pakistan or exported from Pakistan", and the other items in the section. Salary under an employment is not one of the listed items. If your bank has nevertheless deducted tax under section 154A, keep its certificate: {sec("168(2)")} gives credit for tax deducted under Division III when the tax due on your taxable income is computed, and the return is where that credit is claimed.</p>
<p>Keep a second document as well. {sec("111(1)")} lets the Commissioner treat unexplained investments, money or expenditure as income. {sec("111(4)")} says sub-section (1) "does not apply to any amount of foreign exchange remitted from outside Pakistan through normal banking channels not exceeding five million Rupees in a tax year that is en-cashed into rupees by a scheduled bank and a certificate from such bank is produced to that effect". A remote salary above that amount is still easy to explain, because it is declared salary, but the bank certificate and the payslips are the evidence that makes the explanation short.</p>

<h2 id="file">Filing the Return and Wealth Statement</h2>
<ol>
<li><strong>Collect the year's documents:</strong> contract, payslips or salary statements, bank statements showing each inflow, and any bank tax certificate.</li>
<li><strong>Convert each payment:</strong> declare the rupee amount credited by the bank, supported by the bank statement.</li>
<li><strong>Declare it as salary</strong> in the return, with no tax shown as deducted by an employer unless something was actually deducted in Pakistan.</li>
<li><strong>Pay the tax</strong> through a computerised payment receipt before you submit, so the return does not show unpaid tax.</li>
<li><strong>File the wealth statement:</strong> show the bank balances, including any foreign account the salary is paid into, and let the reconciliation explain the year's increase in wealth from the salary.</li>
<li><strong>Check the ATL:</strong> a return filed by the due date keeps you on the {a(X["atl"], "Active Taxpayers List")}.</li>
</ol>
<p>Where the salary went into a foreign account and part of it stays there, it is still part of your wealth. Our {a(X["fws"], "freelancer wealth statement guide")} shows how foreign balances are entered, and the {a(X["sal"], "salaried return guide")} covers the rest of the return screens.</p>
""",
    faqs=[
        ("Is a salary from a foreign company taxable in Pakistan if I work from home here?",
         "Yes. Section 101(1)(a) makes salary Pakistan-source income where it is received from employment exercised in Pakistan, wherever it is paid. It is taxed at the salary slab rates."),
        ("Is my remote salary taxed at 1% like freelancers?",
         "Not if you are an employee. Section 154A covers export of services; salary under an employment is taxed under section 12 at the slab rates. A contractor who invoices for services falls under section 154A instead."),
        ("My employer does not deduct any tax. Is that wrong?",
         "A foreign employer with no Pakistani payroll is not running a section 149 deduction in practice. The tax is still due and you pay it yourself, with the return or as advance tax where section 147 applies."),
        ("Can I claim credit for tax my employer's country withheld?",
         "Not under section 103, which gives credit only on foreign-source income. Salary for work done in Pakistan is Pakistan-source. Recover it abroad or check the relevant tax treaty."),
        ("Do I need to show my foreign salary account in the wealth statement?",
         "Yes. The wealth statement covers assets including foreign assets, so balances held abroad are declared alongside Pakistani accounts."),
        ("What if my bank deducted tax under section 154A on my salary?",
         "Keep the bank's tax certificate. Tax deducted under Division III is credited against the tax on your taxable income under section 168(2) when you file."),
        ("Am I resident if I spend part of the year abroad?",
         "Under section 82 you are resident with 183 days in Pakistan, or as a citizen if you are not in another country for more than 182 days or are not a resident taxpayer of any other country."),
        ("What does it cost to file a remote employee's return?",
         "Our published fee for a freelancer or remote-work return with remittance disclosure is Rs 5,000. FBR's own tax is paid to FBR separately."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL],
    related=[(X["ftax"], "Freelancer tax in Pakistan 2026"), (X["sal"], "Salaried tax return guide"),
             (X["fws"], "Freelancer wealth statement"), (X["salcalc"], "Salary tax calculator")],
)

# ───────────────────────────── 2. 154A CONDITIONS / OPT-OUT ─────────────────────────────
OPT = post(
    slug="section-154a-final-tax-conditions-opt-out-freelancers",
    title="Section 154A Final Tax: Conditions and Opting Out",
    h1="Is Your Freelance Tax Really Final? The Section 154A Conditions, and When Opting Out Makes Sense",
    crumb="154A Final Tax Conditions",
    description="The 0.25% or 1% your bank deducts is final only if four s.154A(2) conditions are met. What they are, what happens if one fails, and opting out each year.",
    keywords="154a final tax conditions, opt out final tax freelancer, 154a(3) option, freelancer normal tax regime pakistan, export of services final tax, 0.25% final tax conditions, 1% export services tax final",
    read="11 min read",
    banner="The 0.25% or 1% is the best deal in the Ordinance for most freelancers, but only when you keep its conditions.",
    tldr=("Under section 154A of the Income Tax Ordinance, the bank deducts tax from foreign exchange proceeds for exported services: 0.25% "
          "for PSEB-registered IT and IT-enabled exporters (tax years 2024 to 2029) and 1% in any other case. Section 154A(2) makes that "
          "deduction a final tax only when (a) the return has been filed, (b) withholding statements have been filed where required, "
          "(c) sales tax returns have been filed where required (not a condition for PSEB-registered IT exporters), and (d) no foreign tax "
          "credit is claimed. Section 154A(3) takes you out of final taxation if you miss a condition or if you opt out, and the option is "
          "made every year when you file the return. Out of final taxation, the income is taxed at normal rates after expenses, and the "
          "bank's deduction becomes a credit."),
    lead=("Freelancers are often told that the bank deduction \"settles\" their tax. It can, but the Ordinance attaches conditions to that "
          "result, and a freelancer who grows into a small agency can fail one without noticing. This guide sets out each condition, what "
          "happens if it is not met, and the rarer case where a freelancer is better off choosing normal taxation."),
    answers={
        "deduct": "Banks deduct 0.25% (PSEB-registered IT/ITeS, tax years 2024-2029) or 1% (other services) from export proceeds.",
        "conditions": "Final only if the return is filed, required withholding statements and sales tax returns are filed, and no foreign tax credit is taken.",
        "fail": "Miss a condition and s.154A(3) puts the income under normal taxation, with the deduction as a credit.",
        "optout": "You can opt out each year when filing the return; the choice does not carry to the next year.",
        "when": "Opting out helps only where real expenses are high enough that normal tax is lower than the bank deduction.",
        "records": "Out of final tax you need accounts that support every expense, and s.111(4A) limits final-tax explanations.",
    },
    svc=svc("We Check Your Final-Tax Status Before We File",
            "We test each section 154A(2) condition, fix what is missing, and model final versus normal tax before choosing for the year.",
            ["Bank certificates matched to the year's proceeds", "Withholding statement duty checked and filed if needed",
             "Provincial registration position reviewed", "Final versus normal tax compared on your figures",
             "Return filed with the right option and evidence kept"],
            ["Losing final-tax status because a withholding statement was never filed",
             "Claiming foreign tax credit and voiding the final tax",
             "Opting out without books that support the expenses",
             "Assuming last year's option carries forward"],
            "Not sure your 0.25% or 1% is final?", "Check my 154A position"),
    cta_p="Send your bank tax certificates for the year and a short note of any staff or large expenses. We reply within office hours.",
    wa_text="Assalam o Alaikum, freelancing income par bank 154A tax kaat raha hai. Kya mera tax final hai, aur opt-out kab faida deta hai?",
    about=legis(["2(28A)", "20", "101", "103", "111", "114", "154A", "165", "168", "First Schedule Part III Division IVA"]),
    body=f"""
<h2 id="deduct">What the Bank Deducts</h2>
<p>{sec("154A(1)")} requires "every authorized dealer in foreign exchange" to deduct tax "at the time of realization of foreign exchange proceeds" on account of exports of computer software, IT services or IT-enabled services where the exporter is registered with and certified by the Pakistan Software Export Board, "services or technical services rendered outside Pakistan or exported from Pakistan", and the other items listed in the section. The rates are in Division IVA of Part III of the First Schedule.</p>
{table(["Type of receipt (Division IVA)", "Rate", "Period"], [
    ["Export proceeds of computer software, IT services or IT-enabled services by persons registered with PSEB", "0.25% of proceeds", "Tax years 2024 to 2029"],
    ["Any other case (including IT exporters not registered with PSEB)", "1% of proceeds", "No end date in the Schedule"],
])}
<p>Whether your work counts as IT or IT-enabled for the 0.25% rate is decided through PSEB registration; our {a(X["pseb"], "PSEB registration guide")} covers that step. This guide is about what happens after the deduction.</p>

<h2 id="conditions">The Four Conditions in Section 154A(2)</h2>
<p>{sec("154A(2)")} says the tax deducted "shall be a final tax on the income arising from the transactions referred to in this section, upon fulfilment of the following conditions":</p>
{table(["Condition", "What it means in practice", "Who usually trips on it"], [
    ["(a) return has been filed", "Your income tax return for the year is filed under section 114", "Freelancers who think the deduction replaces the return"],
    ["(b) withholding tax statements for the relevant tax year have been filed if required under the Ordinance", "If you were required to deduct tax from payments you made, the section 165 statements are filed", "Freelancers who pay staff salaries or became prescribed persons"],
    ["(c) sales tax returns under Federal or Provincial laws have been filed, if required under the law", "If a sales tax law requires you to file returns, they are filed; the proviso says this condition does not apply to PSEB-registered IT exporters", "Non-IT service exporters registered with a provincial authority"],
    ["(d) no credit for foreign taxes paid shall be allowed", "You cannot take a foreign tax credit and keep final taxation", "Freelancers whose platform or client withheld tax abroad"],
])}
<p>Condition (a) is the one most freelancers already meet. Conditions (b) and (c) bite later, when a freelancer starts paying people or registers with a provincial revenue authority. Our {a(X["pstf"], "guide to provincial sales tax for freelancers")} explains when provincial registration arises; the point here is only that a registration which carries a return-filing duty brings condition (c) into play for non-PSEB exporters.</p>

<h2 id="fail">If a Condition Is Not Met</h2>
<p>{sec("154A(3)")} provides that sub-section (2) "shall not apply to a person who does not fulfill the specified conditions or who opts not to be subject to final taxation". The income does not escape tax. It moves out of final taxation and is taxed in the ordinary way, as business income under the normal provisions, with the rates for individuals.</p>
<p>The bank's deduction is not lost either. {sec("168(2)")} allows a tax credit for tax deducted under Division III "in computing the tax due by the person on the taxable income of the person for the tax year in which the tax was collected or deducted". The deduction therefore becomes an advance payment against the normal tax. Before the Finance Act 2024, a separate sub-section (5) made the deduction minimum tax for those who opted out; that sub-section has been omitted, and the Ordinance as amended to 30 June 2026 contains no replacement in section 154A.</p>
<p>Under normal taxation the figure that matters is profit, not proceeds. Expenses "incurred by the person in the year wholly and exclusively for the purposes of business" are deductible under {sec("20(1)")}, and the slab rates for individuals apply to the result. For most freelancers with modest costs, normal tax on profit is far higher than 0.25% or 1% of proceeds, which is why losing final status by accident is expensive.</p>

<h2 id="optout">Opting Out: How the Choice Works</h2>
<p>The proviso to section 154A(3) says "the option shall be exercised every year at the time of filing of return under section 114". Three consequences follow from that wording:</p>
<ul>
<li><strong>It is a yearly choice.</strong> Opting out for one tax year does not commit you for the next, and opting in is the default if you do nothing.</li>
<li><strong>It is made in the return.</strong> The choice is shown in the way the income is declared in the return for that year, not by a separate application.</li>
<li><strong>It covers that year's section 154A income.</strong> The section speaks of a person who "opts not to be subject to final taxation", so the option applies to the person's income from the transactions in section 154A for that year.</li>
</ul>

<h2 id="when">When Opting Out Can Make Sense</h2>
<p>Normal taxation wins only when your genuine business costs are so high, relative to proceeds, that the tax on what is left at slab rates is lower than the bank deduction. That happens in a few real situations: a freelancer running a team whose salaries absorb most of the revenue; a year with heavy spending on equipment, where depreciation is claimed; or a year with a genuine loss. Even then, the comparison must be done on actual figures, because the 0.25% rate in particular is very hard to beat.</p>
<p>Foreign tax is a separate trap. Condition (d) means a foreign tax credit and final taxation cannot coexist. But opting out does not unlock a credit either: {sec("103(1)")} gives credit only on "foreign source income", and under {sec("101(2)")} business income of a resident is Pakistan-source to the extent it is derived from a business carried on in Pakistan. A freelancer working from Pakistan earns Pakistan-source income, so opting out to claim foreign tax usually gains nothing. Recovering the foreign tax abroad, or preventing its deduction with the right platform tax form (see our {a(X["w8"], "W-8BEN guide")}), is the better route.</p>

<h2 id="records">The Price of Opting Out: Records and Section 111(4A)</h2>
<p>A freelancer under final taxation explains income from bank certificates. A freelancer under normal taxation must support every expense claimed, keep accounts and be ready for questions on them. That is a real cost and should be priced into the decision.</p>
<p>There is also a reason to stay inside final taxation if you plan to buy significant assets. {sec("111(4A)")} provides that when a taxpayer explains an investment or expenditure using income subject to final tax, credit is limited to "imputable income", unless the excess is reasonably attributed to the final-tax business and accounts audited by a chartered accountant are furnished. {sec("2(28A)")} defines imputable income as "the income which would have resulted in the same tax, had this amount not been subject to final tax". Our guide to {a("/blogs/freelancer-property-car-purchase-source-of-funds-pakistan", "buying property or a car from freelance earnings")} explains what that means for a large purchase.</p>
""",
    faqs=[
        ("Is the tax my bank deducts on freelance income always final?",
         "No. Section 154A(2) makes it final only if the return is filed, withholding statements and sales tax returns are filed where required, and no foreign tax credit is claimed."),
        ("What happens if I miss a section 154A condition?",
         "Section 154A(3) takes the income out of final taxation. It is taxed normally on profit at the individual rates, and the bank's deduction is credited under section 168(2)."),
        ("How do I opt out of final taxation under section 154A?",
         "The option is exercised every year at the time of filing the return under section 114, by declaring the income under normal taxation for that year."),
        ("Does opting out one year bind me in later years?",
         "No. The proviso to section 154A(3) requires the option to be exercised every year, so each return is a fresh choice."),
        ("Is the 154A deduction minimum tax if I opt out?",
         "The old sub-section (5) that made it minimum tax was omitted by the Finance Act 2024. In the Ordinance as amended to 30 June 2026 the deduction is a credit under section 168(2)."),
        ("Do PSEB-registered IT exporters need to file sales tax returns to keep final tax?",
         "No. The proviso to section 154A(2)(c) says the sales tax return condition does not apply to exporters in section 154A(1)(a)."),
        ("Can I claim credit for tax a foreign platform withheld?",
         "Not under final taxation (condition (d)), and usually not under normal taxation either, because a resident freelancer's income from a business in Pakistan is Pakistan-source and section 103 covers foreign-source income."),
        ("What does it cost to file a freelancer return with the right option?",
         "Our published fee is Rs 5,000 for a freelancer return with remittance disclosure; a withholding tax statement is Rs 3,000 a month if you need one."),
    ],
    sources=[S_ITO, S_PSEB, S_IRIS],
    related=[(X["ftax"], "Freelancer tax in Pakistan 2026"), (X["pseb"], "PSEB registration for freelancers"),
             (X["w8"], "W-8BEN for Pakistani freelancers"), ("/blogs/freelancer-hiring-team-pakistan-withholding-tax", "Hiring a team as a freelancer")],
)
