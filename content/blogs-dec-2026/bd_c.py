"""Posts 5-6: bank account attachment under s.140; withholding default and the hearing notice under s.161(1A)."""
from bd_common import *

# 5 ---------------------------------------------------------------- s.140
N140 = post(
    slug=SL["n140"],
    title="FBR Bank Account Attachment Under Section 140: What to Do",
    h1="Bank Account Attached by FBR Under Section 140: How It Works, the 10% Protection, and How to Get Your Account Released",
    crumb="Section 140 Bank Attachment",
    description="FBR used s.140 to take tax from your bank account? How s.140 notices work, the 10% appeal protection, limits on the amount, and how to respond.",
    keywords="section 140 income tax ordinance, fbr bank account attached, fbr attachment of bank account, section 140 notice bank, fbr recovery from bank account, 140 notice reply",
    read="12 min read",
    banner="Under section 140 FBR does not ask you first: it writes to your bank. Paying 10% and appealing is the main shield the law gives.",
    tldr=("Section 140 lets the Commissioner, to recover tax due, order anyone who owes money to you, holds money for you, holds money for someone "
          "else to pay you, or has authority to pay you, to pay FBR instead, up to the tax due. Banks are the usual target, and customers or "
          "employers can be ordered to pay out of each payment. Under the proviso to section 140(1), no such notice may be issued for tax under an "
          "order you have appealed under section 127, while the appeal is undecided, if you have paid ten per cent of that tax. A bank that ignores "
          "the notice becomes personally liable under section 161. The payer is discharged to the extent of FBR's receipt."),
    lead=("Most people learn about section 140 from an ATM that declines, a cheque that bounces or a bank officer's call. By then the notice has "
          "already gone to the bank. The section is short, but each sub-section sets a limit on what FBR can take and when. This guide explains "
          "those limits, the difference between a recovery attachment and the restrictions non-filers face, and the steps that get an account "
          "working again."),
    answers={
        "what": "A written order from the Commissioner to a third party, usually your bank, to pay FBR money it owes or holds for you, up to the tax due.",
        "who": "Anyone who owes or may owe you money, holds money for you or for another person to pay you, or has authority to pay you; courts included.",
        "limits": "Not more than the tax due or the money held, and not before the money becomes payable to you; salary-type payments can be split.",
        "protect": "Appeal the order under section 127 and pay 10% of the tax due: no section 140 notice may then issue until the appeal is decided.",
        "release": "Pay or settle the demand, prove credits FBR has missed, or show the 10% appeal protection applies, then ask the officer to withdraw the notice.",
    },
    svc=svc("Get Your Account Working Again",
            "We find the order and demand behind the bank notice, reconcile what you have paid, and move quickly with the officer and the bank.",
            ["Trace of the section 140 notice to its order and demand",
             "Reconciliation of withholding, advance tax and CPRs against the demand",
             "Appeal under section 127 and the 10% payment that brings the section 140 protection",
             "Application to the Inland Revenue officer to withdraw or limit the notice",
             "Letter to the bank once the notice is withdrawn or satisfied"],
            ["Every day the notice stands, new credits to the account can be taken",
             "An appeal without the 10% payment does not stop a section 140 notice",
             "Customers who receive a notice may hold your payments until it is cleared"],
            "Has FBR taken money from your bank account?", "Help release my bank account"),
    cta_p="Send what the bank told you and any FBR order or demand you have; we identify the notice and the fastest route.",
    wa_text="Assalam o Alaikum, FBR ne section 140 ke tehat mera bank account attach kiya hai. Madad chahiye.",
    about=ito("127", "140", "161"),
    body=f"""
{NOTICES("n140")}

<h2 id="what">What Section 140 Allows</h2>
<p>Section 140(1) of the Income Tax Ordinance: "For the purpose of recovering any tax due by a taxpayer, the Commissioner may, by notice, in writing, require any person" who owes or holds money for the taxpayer "to pay to the Commissioner so much of the money as set out in the notice by the date set out in the notice." The notice is addressed to the third party, not to you. That is why it often comes as a surprise: the bank is legally obliged to act on it and has no duty under the Ordinance to warn you first.</p>
<p>Section 140 is a recovery tool, so it needs "tax due": an amount payable under a return, an assessment, an amended assessment or another order, usually after a {a(B["n137"], "demand notice under section 137(2)")} has gone unpaid. It is different from the restrictions that apply to people who are not on the Active Taxpayers List, such as higher withholding; those are explained in our {a(X["frozen"], "frozen account guide")}.</p>

<h2 id="who">Who Can Receive the Notice</h2>
{table(["Clause of s.140(1)", "Person who can be ordered to pay FBR", "Common example"], [
    ["(a)", "Anyone owing, or who may owe, money to the taxpayer", "A customer with an unpaid invoice"],
    ["(b)", "Anyone holding, or who may hold, money for or on account of the taxpayer", "Your bank, for account balances"],
    ["(c)", "Anyone holding money on account of some other person for payment to the taxpayer", "An agent or escrow holder"],
    ["(d)", "Anyone having authority of some other person to pay money to the taxpayer", "A paying agent"],
])}
<p>Section 140(10) makes clear that "person" here includes any court, tribunal or other authority. Money deposited in court that is due to you can be reached the same way.</p>

<h2 id="limits">The Limits on What FBR Can Take</h2>
<ul>
<li><strong>Not more than needed (s.140(2)).</strong> If the money held is equal to or less than the tax due, the notice cannot exceed the money; otherwise it is limited to so much as is sufficient to pay the tax due.</li>
<li><strong>Series of payments (s.140(3)).</strong> Where someone makes a series of payments to you, such as salary, the notice may specify an amount to be paid out of each payment until the tax is cleared, rather than the whole.</li>
<li><strong>Not before it is payable (s.140(4)).</strong> The payment date in the notice cannot be earlier than the date the money becomes payable to you or is held for you. A customer cannot be made to pay an invoice early.</li>
<li><strong>The payer is protected (s.140(6)).</strong> Whoever pays FBR under the notice is treated as paying under your authority; the Commissioner's receipt discharges their liability to you to that extent.</li>
</ul>
<p>Sub-section (5) applies sections 160 to 163 to the payer as if the amount were tax to be deducted from a payment. In practice that means a bank or customer that ignores a valid notice can itself be held personally liable under {a(B["n161"], "section 161")}. That is why banks comply quickly.</p>

<h2 id="protect">The 10% Appeal Protection</h2>
<p>The proviso to section 140(1), added by the Finance Act 2016 and amended in 2018, is the most useful line in the section for a taxpayer who disputes the order:</p>
<blockquote style="border-left:3px solid #0D9488;margin:0 0 16px;padding:6px 14px;color:#334155">The Commissioner shall not issue notice under this sub-section for recovery of any tax due from a taxpayer if the said taxpayer has filed an appeal under section 127 in respect of the order under which the tax sought to be recovered has become payable and the appeal has not been decided by the Commissioner (Appeals), subject to the condition that ten per cent of the said amount of tax due has been paid by the taxpayer.</blockquote>
<p>Three conditions, all needed: an appeal under section 127 against the order that created the tax; the appeal still undecided by the Commissioner (Appeals); and payment of 10% of that tax. The protection covers that order's tax only, and ends when the Commissioner (Appeals) decides. It does not cover tax you declared yourself, or tax under an order you did not appeal.</p>
<p>A separate exception points the other way. Section 140(6A), added by the Finance Act 2025, makes tax immediately recoverable where the department has won at three appellate forums including the High Court and the tax exceeds Rs 200 million, limited to the lowest amount confirmed.</p>

<h2 id="release">Getting the Account Released</h2>
<ol>
<li><strong>Get the notice reference from the bank</strong>: the Inland Revenue office, the officer's name and the amount.</li>
<li><strong>Find the order and demand</strong> on IRIS. Check whether the demand was served and when; a section 140 notice issued while the thirty days of a demand were still running is worth challenging.</li>
<li><strong>Reconcile.</strong> Withholding certificates, advance tax and CPRs often reduce the demand. Put them in a short statement.</li>
<li><strong>Choose the route:</strong> pay the balance; apply for instalments under section 137(4); or, if you dispute the order, file the appeal and pay 10% so the proviso applies.</li>
<li><strong>Apply in writing to the officer</strong> to withdraw or reduce the notice, attaching the payment proof or appeal receipt, and give the bank the officer's withdrawal letter.</li>
</ol>

<h2 id="example">Worked Example</h2>
<p>A Rawalpindi consultant's bank recovers Rs 450,000 from her account under a section 140 notice issued for a Rs 1,500,000 demand under a section 122 amended assessment. She had not appealed. Within the thirty days for appeal (counted from service of the demand), she files an appeal under section 127, pays Rs 150,000 (10% of the tax due under that order) and asks the officer to withdraw the notice. Because the bank had already paid Rs 450,000, more than the 10%, she shows that the condition is met and that no further section 140 notice can issue while the appeal is pending. The officer withdraws the notice for the balance. The Rs 450,000 already paid stays with FBR as a credit against the demand.</p>

<h2 id="customers">When the Notice Goes to Your Customers</h2>
<p>For a business, a notice under section 140(1)(a) to customers can hurt more than a bank attachment, because it tells them you have a tax dispute. Customers must comply, and under section 140(4) only when the money becomes payable. Clear the demand or secure the 10% protection, then ask the officer for withdrawal letters addressed to each customer who received a notice, so they release your payments.</p>
""",
    faqs=[
        ("Can FBR take money from my bank account without telling me?",
         "Section 140 lets the Commissioner send the notice directly to your bank; it is addressed to the bank, which must pay FBR up to the tax due."),
        ("How much can FBR take under section 140?",
         "No more than the tax due, and no more than the money held or owed. For a series of payments such as salary, an amount out of each payment can be specified."),
        ("How do I stop a section 140 notice?",
         "Pay or settle the demand, or file an appeal under section 127 and pay 10% of the tax due under that order; no section 140 notice can then issue until the Commissioner (Appeals) decides."),
        ("Can FBR send a notice to my customers?",
         "Yes. Section 140(1)(a) covers anyone who owes or may owe you money, but the payment date cannot be earlier than when the money becomes payable to you."),
        ("What if my bank ignores the FBR notice?",
         "Section 140(5) applies sections 160 to 163, so a bank or other payer that does not comply can be held personally liable for the amount."),
        ("Is a section 140 attachment the same as non-filer restrictions?",
         "No. Section 140 recovers tax already due under a return or order; non-filer restrictions come from not being on the Active Taxpayers List."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(B["n137"], "Section 137(2) demand notice"), (B["n138"], "Section 138 recovery"), (X["frozen"], "Frozen account for non-filers"), (X["appealproc"], "Tax appeal procedure")],
)

# 6 ---------------------------------------------------------------- s.161(1A)
N161 = post(
    slug=SL["n161"],
    title="FBR Notice 161(1A): Withholding Tax Default Reply Guide",
    h1="FBR Notice Under Section 161(1A): The Hearing Before You Are Made Personally Liable for Withholding Tax",
    crumb="Section 161(1A) Notice",
    description="A s.161(1A) notice is your hearing before FBR makes you personally liable for tax not deducted or deposited. Defences, 12% surcharge rule, reply steps.",
    keywords="fbr notice 161(1a), section 161 income tax ordinance, 161 1a notice reply, withholding tax default fbr, personally liable withholding tax, section 161(1b)",
    read="13 min read",
    banner="Section 161(1A) is your opportunity to be heard. What you prove at this stage decides whether a recovery order is passed against you.",
    tldr=("Section 161(1) makes a person personally liable for tax they failed to collect or deduct, or collected or deducted but did not deposit "
          "as section 160 requires. Under section 161(1A) no recovery can be made until that person has been given an opportunity of being heard; "
          "the 161(1A) notice is that opportunity. If the payee has meanwhile paid the tax, section 161(1B) bars recovery from you, leaving only "
          "default surcharge at 12% a year from the date of the failure to the date the tax was paid. You can recover tax you pay from the payee "
          "(section 161(2)), and an order under section 161(1) is appealable under section 127."),
    lead=("Every business that pays rent, contractors, suppliers, professionals or salaries may be a withholding agent, and the law treats a failed "
          "deduction as the agent's own tax. FBR finds these gaps by matching payments in your return and accounts with withholding statements and "
          "deposits. The 161(1A) notice usually lists payments, the tax it says should have been deducted, and a hearing date. This guide explains "
          "what can be argued, what evidence works, and how the 12% rule in section 161(1B) can turn a large demand into a small surcharge."),
    answers={
        "what": "The notice giving you a hearing before the Commissioner orders you to pay, personally, withholding tax you did not deduct or deposit.",
        "liable": "Section 161(1) covers both failures: not deducting or collecting the tax, and deducting or collecting it but not paying it to FBR.",
        "1b": "If the payee has already paid the tax, no recovery is made from you; you pay default surcharge at 12% a year for the period instead.",
        "defend": "Show the payment was outside withholding, the tax was deducted and deposited, the rate or amount is wrong, or the payee paid the tax.",
        "after": "An order under section 161(1) can be appealed to the Commissioner (Appeals) under section 127 within thirty days.",
    },
    svc=svc("Prepare Your 161(1A) Hearing",
            "We test every payment in the notice against the withholding provision FBR cites, collect proof of deduction or of payee tax, and represent you at the hearing.",
            ["Payment-by-payment review of the 161(1A) notice",
             "Matching of CPRs, withholding statements and certificates under section 164",
             "Evidence from payees' returns for the section 161(1B) surcharge-only outcome",
             "Written reply and representation at the hearing",
             "Appeal under section 127 if a section 161(1) order is passed"],
            ["Without a reply, the full tax can be ordered against you personally",
             "Under section 162(2) a related expense can also be disallowed",
             "A wrong reply now limits what can be argued in appeal"],
            "Received a 161(1A) hearing notice?", "Prepare my 161(1A) reply"),
    cta_p="Send the notice and the list of payments it covers; we tell you what can be defended and the fee.",
    wa_text="Assalam o Alaikum, FBR ka section 161(1A) notice aaya hai withholding tax ke baare mein. Reply tayyar karwana hai.",
    about=ito("127", "160", "161", "162", "164"),
    body=f"""
{NOTICES("n161")}

<h2 id="what">What the 161(1A) Notice Is</h2>
<p>Section 161(1A) of the Income Tax Ordinance reads: "No recovery under sub-section (1) shall be made unless the person referred to in sub-section (1) has been provided with an opportunity of being heard." The notice you receive is that opportunity. It proposes to hold you personally liable for withholding tax and invites you to explain, usually in writing and at a hearing on a stated date. Until an order is passed after the hearing, nothing is recoverable from you under section 161.</p>
<p>That makes this the most important stage of the case. Section 128(5) restricts the Commissioner (Appeals) from admitting documents that were not produced before the Commissioner unless sufficient cause prevented it, so evidence you hold back now may not be heard later.</p>

<h2 id="liable">When Section 161(1) Makes You Personally Liable</h2>
{table(["Situation", "Clause", "Result"], [
    ["You were required to collect tax (Division II of Part V or Chapter XII) and did not", "161(1)(a)", "Personally liable for the tax"],
    ["You were required to deduct tax from a payment (Division III of Part V or Chapter XII) and did not", "161(1)(a)", "Personally liable for the tax"],
    ["You collected or deducted the tax but did not pay it to the Commissioner as section 160 requires", "161(1)(b)", "Personally liable for the tax"],
    ["You did not deduct, but the payee has since paid the tax", "161(1B)", "No recovery from you; default surcharge at 12% a year"],
])}
<p>The Commissioner "may pass an order to that effect and proceed to recover the same." Section 163 then treats the amount as if it were tax due under an assessment order, so a {a(B["n137"], "demand notice")} and recovery under {a(B["n138"], "section 138")} or {a(B["n140"], "section 140")} can follow.</p>

<h2 id="1b">The 12% Rule in Section 161(1B)</h2>
<p>Section 161(1B) is the strongest defence for a payer who forgot to deduct. Where, at the time of recovery, "it is established that the tax that was to be deducted from the payment made to a person or collected from a person has meanwhile been paid by that person, no recovery shall be made from the person who had failed to collect or deduct the tax." Instead, that person pays default surcharge at <strong>twelve per cent per annum</strong> from the date of the failure to the date the tax was paid. The rate was eighteen per cent until the Finance Act 2015.</p>
<p>To use it, you need evidence that the payee paid the tax on that income: usually the payee's return showing the receipt as income and the tax paid on it. Ask your contractors, landlords and suppliers for copies early; a payee who is a regular filer is your best witness.</p>

<h2 id="defend">Defences That Work at the Hearing</h2>
<ol>
<li><strong>The payment was not subject to withholding.</strong> Check the exact provision the notice cites. The threshold, the type of payment, the status of the payee and any exemption certificate under section 159 all matter.</li>
<li><strong>The tax was deducted and deposited.</strong> Produce the CPRs, the withholding statements and the certificates you issued under section 164. Many notices arise because a deposit was made under the wrong section code or NTN.</li>
<li><strong>The amount is wrong.</strong> Notices often apply a higher rate, double count payments, or treat reimbursements and sales tax as the taxable amount.</li>
<li><strong>The payee has paid the tax.</strong> Section 161(1B): no recovery from you, only 12% surcharge for the period.</li>
<li><strong>Time and procedure.</strong> Check that the payments fall in the tax years the notice names and that the hearing notice was properly served.</li>
</ol>

<h2 id="file">What to Put in the Reply File</h2>
<ul>
<li>A schedule of every payment in the notice, with your position on each: not subject to withholding, deducted and deposited, wrong amount, or tax paid by payee.</li>
<li>Copies of CPRs and the matching withholding statement entries, with the section code and payee NTN.</li>
<li>Section 164 certificates issued to payees, and any section 159 exemption certificates they gave you.</li>
<li>For section 161(1B), each payee's return and tax payment evidence for the year of the payment.</li>
<li>A short covering letter asking that the proposed liability be dropped or reduced, signed by the person responsible for the business.</li>
</ul>

<h2 id="after">After the Order</h2>
<p>If an order under section 161(1) is passed, section 127(1) lists "an order under sub-section (1) of section 161 holding a person to be personally liable to pay an amount of tax" among appealable orders. The appeal goes to the Commissioner (Appeals), within thirty days under section 127(5). Paying 10% of the tax under the order while the appeal is pending gives the section 140 protection against bank attachment.</p>
<p>Two other provisions shape the outcome. Section 161(2) lets you recover the tax you pay from the person from whom it should have been deducted. Section 161(3), added in 2019, allows the Commissioner to amend the recovery order if it is erroneous and prejudicial to revenue, but again only after a hearing. And section 162 lets FBR recover the tax directly from the payee; under section 162(2) that does not free the payer from other action, default surcharge, or disallowance of the related expense.</p>

<h2 id="example">Worked Example</h2>
<p>A Lahore manufacturing company paid a building contractor Rs 2,000,000 during tax year 2025 and deducted nothing. The 161(1A) notice treats the payments as made on the execution of a contract under section 153(1)(c) and proposes Rs 160,000. The contractor, a sole proprietor and regular filer, had declared the Rs 2,000,000 in his tax year 2025 return and paid tax on it on 30 September 2025. At the hearing the company produces the contractor's return and tax payment evidence. Under section 161(1B) no recovery is made from the company; it pays default surcharge at 12% a year on Rs 160,000 from the date of the missed deduction to 30 September 2025. The company also starts deducting at source on every later payment and issuing section 164 certificates.</p>

<h2 id="prevent">Preventing the Next Notice</h2>
<ul>
<li>Keep a monthly withholding register: payee, NTN, provision, rate, amount, CPR number.</li>
<li>File withholding statements on time; our {a(X["whtlate"], "withholding statement penalty guide")} explains what late filing costs.</li>
<li>Issue section 164 certificates with every deduction, so payees can claim credit and your deposits match their records.</li>
<li>For sole proprietors who have become withholding agents, our {a(X["wht"], "withholding duties guide")} sets out the obligations.</li>
</ul>
""",
    faqs=[
        ("What is a 161(1A) notice?",
         "A notice giving a person an opportunity of being heard before the Commissioner orders them to pay, personally, withholding tax they failed to collect, deduct or deposit."),
        ("Can FBR recover withholding tax without a hearing?",
         "No. Section 161(1A) says no recovery under section 161(1) can be made unless the person has been given an opportunity of being heard."),
        ("What if the payee has already paid the tax?",
         "Under section 161(1B), no recovery is made from the payer; the payer pays default surcharge at 12% a year from the date of the failure to the date the tax was paid."),
        ("Can I recover the tax from the person I paid?",
         "Yes. Section 161(2) entitles a person made liable for a failed deduction or collection to recover the tax from the person from whom it should have been deducted or collected."),
        ("Can I appeal a section 161 order?",
         "Yes. Section 127(1) allows an appeal to the Commissioner (Appeals) against an order under section 161(1) holding a person personally liable."),
        ("Does a 161 order also affect my expenses?",
         "It can. Section 162(2) preserves the disallowance of a deduction for the expense to which the withholding failure relates, as provided in the Ordinance."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["wht"], "Withholding duties for sole proprietors"), (X["whtlate"], "Withholding statement penalty"), (B["n182"], "Section 182(2) penalty notice"), (B["n140"], "Section 140 bank attachment")],
)
