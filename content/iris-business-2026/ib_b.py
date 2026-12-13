from ib_common import X, S_ITO, S_RULES, S_FTO, S_IRIS, S_ATL, S_RTO, a, table, svc, post, legis, sec, rule, fto

# ───────────────────────────── 3. RESTORE ─────────────────────────────
RESTORE = post(
    slug="restore-removed-business-iris-modification-registration-rule-82",
    title="Restore a Removed Business on IRIS: Rule 82 Modification",
    h1="How to Restore a Removed Business on Your IRIS Registration: Modification of Registration Under Rule 82",
    crumb="Restore a Removed Business",
    description="Put your sole proprietorship back on your FBR registration: rule 82(1) modification, the particulars needed, evidence, the Commissioner's decision, next steps.",
    keywords="restore business iris, re-add business ntn fbr, modification of registration rule 82, change of particulars fbr business, business deleted ntn fix, iris registration business restore",
    read="10 min read",
    banner="A removed business comes back through the same door every change goes through: a modification of registration, backed by evidence.",
    tldr=("To put a removed sole proprietorship back on your FBR registration, file a modification of registration under rule 82(1) of "
          "the Income Tax Rules 2002 (in IRIS, the change-of-particulars form). Give the three particulars rule 80B(1)(g) asks for, "
          "business name, business address and principal business activity, and attach evidence that the business exists at that "
          "address. The Commissioner examines it and grants or refuses it under rule 82(2). A refusal can be taken to the Chief "
          "Commissioner within 30 days under rule 82(3). File the modification even while you object to how the business was removed: "
          "it is the route that ends in a decision you can challenge."),
    lead=("Our guide to adding a business on IRIS covers how to add a new business. This guide is for a different situation: a business "
          "that was on your registration and has been removed. The screens are similar, but the purpose, the evidence and what follows "
          "are not. Here we set out what the rules require, how to prepare the filing so that it is accepted the first time, and what to "
          "do if it is not."),
    answers={
        "route": "File a modification of registration under rule 82(1), the change-of-particulars form in IRIS.",
        "particulars": "Give business name, business address and principal business activity, as rule 80B(1)(g) requires.",
        "evidence": "Attach tenancy or ownership, a commercial utility bill, recent invoices and a bank statement.",
        "decision": "The Commissioner grants or refuses after inquiry (rule 82(2)); a refusal can go to the Chief Commissioner in 30 days.",
        "after": "Confirm the business shows again, update certificates you give customers, and keep the books matching.",
    },
    svc=svc("We File Your Modification and Follow It Through",
            "We prepare the modification with the correct particulars, assemble the evidence, file it, follow up with the RTO, and take a refusal to the Chief Commissioner.",
            ["Particulars checked against your original registration",
             "Evidence scanned and organised to rule 80B(1)(g)",
             "Modification filed and followed up with the RTO",
             "Response to any query or hearing notice",
             "Representation to the Chief Commissioner if refused"],
            ["A wrong or vague activity description invites a query or refusal",
             "Evidence in another person's name without an explanation",
             "Filing a new registration instead of restoring the old one",
             "Missing the 30-day window if the modification is refused"],
            "Need your business restored on IRIS?", "Restore my business"),
    cta_p="Send your CNIC, the business name and address as they were registered, and a screenshot of the registration now. We reply within office hours.",
    wa_text="Assalam o Alaikum, mera business IRIS registration se hat gaya hai. Modification (rule 82) ke zariye wapas lagwana hai. Fee aur documents bata dein.",
    about=legis(["181", "181D", "182"], ["80", "80A", "80B", "82", "83"]),
    body=f"""
<h2 id="route">The Legal Route: Rule 82(1)</h2>
<p>{sec("181(1)")} requires every taxpayer to apply "in the prescribed form and in the prescribed manner for registration", and the prescribed manner is in Chapter XIII of the Income Tax Rules. Once you are registered, changes go through {rule("82(1)")}: a person who "discovers any omission or wrong statement therein, or notices subsequent occurrence of any change in any information, particulars, data or documents already filed, may ... file a form of modification as specified in Part IX of the First Schedule".</p>
<p>A business that has been removed is an omission in your registration as it now stands. The modification form is therefore the correct instrument whether the removal was a mistake, the act of someone using your login, or a change made by the Commissioner that you dispute. In IRIS it appears as the change-of-particulars form; our guide to {a(X["addbiz"], "adding a business on IRIS")} shows the screens.</p>
<p>Do not register again from scratch. You remain registered on your CNIC under {sec("181(4)")}, and a second registration creates the {a(X["dup"], "duplicate record problem")} that is harder to fix than a missing particular.</p>

<h2 id="particulars">The Particulars to Give</h2>
<p>For an individual with business income, {rule("80B(1)")} asks for, among other things, "(g) in case of business income, (i) business name; (ii) business address; and (iii) principal business activity". Restore the business exactly as it trades today:</p>
{table(["Particular", "How to get it right", "Common mistake"], [
    ["Business name", "The name on your signboard, invoices and bank account title", "A short or nickname version that appears on no document"],
    ["Business address", "Full address matching the tenancy or ownership document and utility bill", "Home address when the business runs from a shop"],
    ["Principal business activity", "The activity that produces most of your turnover, chosen from IRIS's list", "A broad or wrong category, such as 'services' for a trading shop"],
    ["Date of starting", "The date the business actually began (from the first invoice or tenancy)", "The date you are filing the form"],
])}
<p>If something has changed since the business was first registered, such as a new address, correct it now in the same modification. Row 4 of the {sec("182")} table provides a Rs 5,000 penalty for failing "to notify the changes of material nature in the particulars of registration", and for business licence holders {sec("181D(3)(a)")} allows a licence to be cancelled where a person "fails to notify any change in particulars within thirty days".</p>

<h2 id="evidence">Evidence to Attach</h2>
<p>The Commissioner decides your form "after examining available information, particulars, data or documents and making such inquiry as he may deem necessary" ({rule("82(2)")}). Give him what he needs on the first pass:</p>
<ol>
<li><strong>Premises:</strong> tenancy agreement or ownership document, plus a recent commercial electricity or gas bill for that address.</li>
<li><strong>Trading:</strong> three to six recent purchase and sale invoices or cash memos showing the business name.</li>
<li><strong>Bank:</strong> a recent statement of the account the business uses.</li>
<li><strong>Tax history:</strong> acknowledgement of your last return showing business income, and withholding certificates from customers if any.</li>
<li><strong>Photographs:</strong> signboard and shop front.</li>
<li><strong>Other registrations:</strong> provincial sales tax or FBR sales tax registration, if the business has one.</li>
</ol>
<p>Where a document is in another name (a tenancy in your father's name, for example), add a short note explaining the relationship. Unexplained mismatches are the most common reason for a query.</p>

<h2 id="decision">What Happens After You File</h2>
<p>Under {rule("82(2)")} the Commissioner may "grant or refuse modification to the person". In practice:</p>
{table(["Outcome", "What you see", "What to do"], [
    ["Granted", "Business shows again in the registration", "Download a fresh registration certificate; check the details"],
    ["Query or hearing", "Notice in IRIS or by letter asking for documents or attendance", "Reply in time with the evidence pack; ask for written outcome"],
    ["Refused", "Decision with reasons", "Representation to the Chief Commissioner within 30 days (rule 82(3))"],
    ["No action", "Form pending for weeks", "Follow up in writing with the RTO; consider an FTO complaint for delay"],
])}
<p>{rule("82(3)")} gives you the representation: "Person aggrieved by any decision of the Commissioner under sub-rule (2) may file representation before the concerned Chief Commissioner within thirty days of the said decision." Delay is also a recognised ground before the Federal Tax Ombudsman: {fto("2(3)")} includes "neglect, inattention, delay" in maladministration, and a complaint must be made within six months of first having notice of the matter ({fto("10(3)")}).</p>
<p>If the removal was made by the Commissioner without a hearing, run the objection alongside the modification. Our guide to {a("/blogs/fbr-registration-modified-without-hearing-rule-82-pakistan", "a registration changed without a hearing")} explains how.</p>

<h2 id="after">After the Business Is Back</h2>
<ul>
<li><strong>Confirm it publicly:</strong> check that FBR's online verification shows your registration; see {a(X["check"], "how to check your NTN status online")}.</li>
<li><strong>Update what customers hold:</strong> send large customers and your bank the fresh certificate, since {rule("83(2)")} requires you to quote your NTN in commercial transactions, bank loans and letters of credit.</li>
<li><strong>Display it:</strong> {sec("181C")} requires every person with business income who has an NTN to "display his National Tax Number at a conspicuous place at every place of his business".</li>
<li><strong>Keep your access safe:</strong> if the removal came from your own login, change your password and keep it with you, not with an employee.</li>
<li><strong>File on time:</strong> include the business income in your next return; see {a("/blogs/file-return-business-removed-iris-profile-pakistan", "filing when the business is missing")}.</li>
</ul>

<h2 id="special">Special Cases</h2>
<p><strong>Two businesses, one removed.</strong> Restore only the removed one; do not edit the surviving business to cover both. Each business should have its own name, address and activity.</p>
<p><strong>Business moved.</strong> Restore it at the new address, with the new tenancy and utility bill, and note the old address and moving date in your covering letter.</p>
<p><strong>Business now closed.</strong> Do not restore it. Record the closure and file the final return, as in our guide to {a(X["close"], "closing a sole proprietorship")}.</p>
<p><strong>Owner has died.</strong> The business passes to the legal heirs; the steps are in our {a(X["heir"], "legal heir guide")}.</p>
<p><strong>Real estate agent, dealer in precious metals or other DNFBP.</strong> Keep your income tax registration and your DNFBP registration consistent; see {a(X["dnfbp"], "DNFBP registration for sole proprietors")}.</p>
""",
    faqs=[
        ("How do I add back a business that was removed from my FBR registration?",
         "File a modification of registration under rule 82(1) of the Income Tax Rules 2002, the change-of-particulars form in IRIS, giving the business name, address and principal activity, with evidence."),
        ("Should I make a new NTN for my business?",
         "No. An individual's CNIC is the NTN under section 181(4). A sole proprietorship is added to your existing registration; a second registration creates a duplicate record."),
        ("What documents prove my business exists?",
         "A tenancy or ownership document, a commercial utility bill for the address, recent invoices, a bank statement, the last return showing business income, and photographs of the signboard."),
        ("What if the Commissioner refuses my modification?",
         "File a representation before the concerned Chief Commissioner within thirty days of the decision, under rule 82(3)."),
        ("What if my modification stays pending for weeks?",
         "Follow up in writing with your RTO. Delay is part of maladministration under section 2(3) of the FTO Ordinance, so a complaint to the Federal Tax Ombudsman is possible within six months."),
        ("Is there a penalty for not updating my business details?",
         "Row 4 of the section 182 table provides a Rs 5,000 penalty for failing to notify material changes in the particulars of registration."),
    ],
    sources=[S_RULES, S_ITO, S_FTO, S_IRIS, S_RTO],
    related=[(X["addbiz"], "Add a business to your NTN on IRIS"), ("/blogs/business-removed-from-fbr-iris-profile-sole-proprietor", "Business removed from your IRIS registration"),
             (X["profile"], "IRIS profile detail galat? Update process"), (X["dup"], "Duplicate NTN resolution")],
)

# ───────────────────────────── 4. EFFECTS ─────────────────────────────
EFFECT = post(
    slug="business-missing-from-ntn-profile-effects-pakistan",
    title="Business Missing From Your NTN: Effects on Trade and Banks",
    h1="Business Missing From Your NTN Registration: What It Affects (Customers, Withholding, Utilities, Banks) and What It Does Not",
    crumb="Effects of a Missing Business",
    description="What a business missing from your FBR registration affects: NTN on invoices, s.153 deductions, commercial electricity, bank loans and LCs, and what stays.",
    keywords="business not in ntn effects, ntn business missing withholding, commercial electricity connection ntn 181aa, quote ntn invoices rule 83, bank loan ntn business, sole proprietor ntn customer",
    read="10 min read",
    banner="Your tax liability does not depend on the Businesses tab, but customers, banks and utility companies may. Here is where the gap shows up.",
    tldr=("A business missing from your FBR registration does not change the tax law that applies to you: your CNIC remains your NTN "
          "(section 181(4)), your income is still taxable and your Active Taxpayers List status still depends on filing on time. The "
          "effects are practical. Rule 83 requires you to quote your NTN in commercial transactions, cash memos, utility connections, bank "
          "loans, letters of credit and urban property transfers; section 181AA bars commercial or industrial electricity and gas "
          "connections to unregistered persons; and large customers deducting tax under section 153 rely on your registration details. "
          "Restore the business quickly so these checks match what you actually do."),
    lead=("When a sole proprietor tells us their business has disappeared from IRIS, the first worry is usually tax. In law, very little "
          "changes. The trouble starts with the people who look at your registration: the corporate buyer's accounts team, the bank's "
          "compliance desk, the electricity company. This guide goes through each one, so you know where you will feel the gap and what "
          "to say while it is being fixed."),
    answers={
        "unchanged": "Your CNIC is still your NTN, your income is still taxable and the ATL depends on filing on time.",
        "quote": "Rule 83 still requires you to quote your NTN in commercial transactions, memos, utilities, loans, LCs and property.",
        "customers": "Large buyers deducting under section 153 may question a registration that shows no business.",
        "utilities": "Section 181AA bars commercial or industrial electricity and gas connections to unregistered persons.",
        "banks": "Banks and LC desks may ask for registration showing the business; keep the evidence pack ready.",
        "meanwhile": "Use your CNIC as NTN, explain in writing, attach proof of the modification filed, and file the return on time.",
    },
    svc=svc("Restore Your Registration Before It Costs You Business",
            "We restore the business on your registration and give you a short letter and evidence pack for customers, banks and utility companies while it is pending.",
            ["Modification of registration filed with evidence",
             "Covering letter for customers and banks",
             "Check of tax deducted by customers against your registration",
             "Return filed with the business income on time"],
            ["A buyer may hold payment until the registration matches the invoice",
             "A bank may delay a loan or LC for want of registration details",
             "A commercial connection request can be refused for an unregistered person",
             "Wrong treatment of tax deducted by customers in the return"],
            "Customers or bank asking about your NTN?", "Fix my registration"),
    cta_p="Tell us who is asking (customer, bank or utility) and send a screenshot of your registration. We reply within office hours.",
    wa_text="Assalam o Alaikum, mera business NTN/IRIS registration mein show nahi ho raha. Customer/bank NTN maang raha hai. Kya karun?",
    about=legis(["153", "181", "181AA", "181C", "182", "235"], ["83", "82"]),
    body=f"""
<h2 id="unchanged">What Stays the Same in Law</h2>
<p>Start with what has not changed, because it frames everything else.</p>
<ul>
<li><strong>You are registered.</strong> {sec("181(4)")}: for individuals with a CNIC, "CNIC shall be used as National Tax Number". Your CNIC still identifies you to FBR, to withholding agents and in your return.</li>
<li><strong>Your income is taxable.</strong> Business income is chargeable whether or not the business is listed in your registration.</li>
<li><strong>The ATL depends on filing.</strong> Under {rule("81B(2)")}, your name is included in the Active Taxpayers List if you file the return for the latest tax year by the due date. A missing business does not remove you from the ATL.</li>
<li><strong>Rates depend on the ATL.</strong> Withholding rates that are higher for persons not on the ATL (Tenth Schedule) are triggered by ATL status, not by the Businesses tab.</li>
</ul>

<h2 id="quote">Where You Must Quote Your NTN</h2>
<p>{rule("83(2)")} requires every person deriving business income who holds an NTN to quote it:</p>
<blockquote>"(a) in all commercial transactions entered into by the person; (b) in cash memos issued under rule 30; (c) in all returns, statements and other documents required to be furnished under the Ordinance and in any correspondence with the Commissioner; and (d) in all documents relating to the person's business on the following matters, namely: (i) all new connections of utilities, including water, gas, electricity and telephone; (ii) the entering into a loan with a banking company or financial institution; (iii) the opening of letters of credit; and (iv) the transfer of urban immovable property."</blockquote>
<p>You can and should keep quoting your CNIC-based NTN on all of these. The difficulty is that the person receiving it may check FBR's verification and see a registration with no business. The table below shows how each counterparty is affected.</p>
{table(["Who checks", "What they may see", "Practical effect", "What helps"], [
    ["Corporate buyer (s.153 withholding agent)", "Registration without the business name on your invoice", "Vendor onboarding queries, held payments", "Covering letter, proof of modification filed, last return"],
    ["Bank (loan, running finance)", "Individual registration only", "Request for business registration proof", "Evidence pack and the restored certificate when issued"],
    ["Bank (letter of credit, import)", "Same", "Delay in opening the LC", "As above; plan imports around the fix"],
    ["Electricity or gas company", "Registration without the business", "Query on a new commercial connection", "Section 181AA requires registration under s.181, which you have; show the restored business"],
    ["Development authority or registrar (property)", "Individual registration", "Usually no issue for the transfer itself", "Quote your NTN as rule 83(2)(d)(iv) requires"],
])}

<h2 id="customers">Customers That Deduct Tax: Section 153</h2>
<p>When a company, a large trader or another prescribed person pays you for goods, services or contracts, {sec("153")} requires it to deduct tax at source. For a sole proprietor supplying goods, that tax is generally a minimum tax under section 153(3); details are in our guide to {a(X["goods"], "supply of goods withholding")}.</p>
<p>Withholding agents record the deduction against your NTN or CNIC in their statements, so the credit still reaches you through your CNIC even while the business line is missing. Two practical points:</p>
<ol>
<li>Keep the name on your invoices identical to the business name you are restoring. Mismatches between invoice name and registration are what vendor teams query.</li>
<li>Collect the certificate of deduction under {sec("164")} for every payment, and reconcile it before you file. A missing business is no reason to lose a credit.</li>
</ol>

<h2 id="utilities">Commercial Electricity and Gas Connections</h2>
<p>{sec("181AA")}: "any application for commercial or industrial connection of electricity or natural gas, shall not be processed and such connection shall not be provided unless the person applying for electricity or gas connection is registered under section 181." The utility company faces a penalty under row 4B of the {sec("182")} table, Rs 100,000 "for each connection provided to an unregistered person". So utility companies check registration carefully.</p>
<p>You are still registered under section 181 through your CNIC, but a business connection is easier to get when the registration shows the business at that address. If you are applying for a new commercial connection, restore the business first, or attach your modification filing and evidence. Once connected, a commercial bill also carries advance tax under section 235, explained in our guide to {a(X["elec"], "commercial electricity bill tax")}.</p>

<h2 id="banks">Banks and Letters of Credit</h2>
<p>Banks ask for your NTN because the rules require you to quote it when you enter into a loan or open a letter of credit ({rule("83(2)(d)")}). A bank's own policy may also ask for evidence of the business, and a registration that does not show it can stall an application. Keep ready: the restored registration certificate (or proof of the modification you filed), the evidence pack, and your last two returns with business income. If an import is time-critical, fix the registration before you approach the LC desk.</p>

<h2 id="display">Displaying Your NTN at the Shop</h2>
<p>{sec("181C")} requires every person with business income who has been issued an NTN to "display his National Tax Number at a conspicuous place at every place of his business", and {rule("83(1)")} repeats the duty. Keep displaying it; the duty is yours, whatever the registration currently shows.</p>

<h2 id="meanwhile">While the Fix Is Pending</h2>
<ul>
<li>File the modification of registration at once; see {a("/blogs/restore-removed-business-iris-modification-registration-rule-82", "restoring a removed business")}.</li>
<li>Give customers and banks a one-page letter: your CNIC/NTN, the business name and address, a note that the business particulars are being restored with FBR, and the date you filed.</li>
<li>Keep quoting your NTN everywhere rule 83 requires.</li>
<li>Do not open a second registration to get around the problem.</li>
<li>File your return on time with the business income; see {a("/blogs/file-return-business-removed-iris-profile-pakistan", "filing a return when the business is missing")}.</li>
<li>If you also hold a sales tax registration, check it separately; that is a different registration under a different law. Our {a(X["strn"], "sales tax registration")} team can review it.</li>
</ul>
""",
    faqs=[
        ("Does a business missing from my NTN registration change my tax?",
         "No. Your CNIC remains your NTN under section 181(4), your business income remains taxable, and your Active Taxpayers List status depends on filing the return on time under rule 81B(2)."),
        ("Can I still quote my NTN on invoices if the business is not shown?",
         "Yes. Rule 83(2) requires you to quote your NTN in commercial transactions and cash memos. Quote your CNIC-based NTN and restore the business particulars as soon as possible."),
        ("Will tax deducted by my customers still be credited to me?",
         "Withholding agents report deductions against your NTN or CNIC, so the credit is linked to you. Collect the section 164 certificates and reconcile them before filing."),
        ("Can I get a commercial electricity connection if my business is not on my registration?",
         "Section 181AA requires the applicant to be registered under section 181. You are registered through your CNIC, but the utility company may ask for the business, so restore it or show the modification you filed."),
        ("Do I need to display my NTN at my shop?",
         "Yes. Section 181C and rule 83(1) require a person with business income who has an NTN to display it at a conspicuous place at every place of business."),
        ("Should I open a new registration for the business?",
         "No. Restore the business on your existing registration through a modification under rule 82(1). A second registration creates a duplicate record."),
    ],
    sources=[S_ITO, S_RULES, S_ATL, S_IRIS],
    related=[(X["goods"], "Supply of goods withholding (s.153)"), (X["elec"], "Commercial electricity bill tax (s.235)"),
             (X["wht"], "Withholding duties of a sole proprietor"), ("/blogs/business-removed-from-fbr-iris-profile-sole-proprietor", "Business removed from your IRIS registration")],
)

# ───────────────────────────── 5. RETURN ─────────────────────────────
RETURN = post(
    slug="file-return-business-removed-iris-profile-pakistan",
    title="Filing Your Return When the Business Is Missing From IRIS",
    h1="Filing Your Income Tax Return When Your Business Is Missing From IRIS: Due Date, ATL, Wealth Statement and Revision",
    crumb="Return With Business Missing",
    description="Your business vanished from IRIS but the return is due. How to declare business income, keep the ATL, file the wealth statement, and revise an earlier return.",
    keywords="file return business removed iris, return without business tab iris, declare business income return fbr, revise return business income 114(6), atl business removed, sole proprietor return missing business",
    read="10 min read",
    banner="The registration can be fixed later. The return cannot wait. Here is how to file correctly while the business line is missing.",
    tldr=("A business missing from your IRIS registration does not change the return you must file. Section 114 still requires the "
          "return, the business income must be declared, and the wealth statement under section 116 must still reconcile. Your name "
          "stays on the Active Taxpayers List only if you file by the due date (rule 81B(2)); a late filer gets back on after paying the "
          "section 182A surcharge (Rs 25,000 for an individual). If you already filed a return that left the business income out, "
          "section 114(6) allows a revised return with written reasons, revised accounts where needed, and the Commissioner's approval, "
          "which is not needed if you revise within 60 days of filing and is deemed given if no order is made within 60 days."),
    lead=("The worst outcome of a missing business is not the missing line itself but a wrong return filed because of it: business "
          "income left out, receipts squeezed into another head, or no return at all while the registration is argued over. This guide "
          "keeps the return on track. Restore the registration in parallel, as explained in our guide to restoring a removed business."),
    answers={
        "duty": "Section 114 still requires your return; the business income must be declared even if the business tab is empty.",
        "declare": "Declare business income under the business head; ask us before squeezing it into another head.",
        "atl": "File by the due date to stay on the ATL; late filers pay the s.182A surcharge (Rs 25,000 for an individual).",
        "wealth": "Your wealth statement must still reconcile, including business capital, stock and receivables.",
        "revise": "Section 114(6) lets you revise a return that left the business out, on its conditions.",
    },
    svc=svc("We File Your Return Correctly While the Registration Is Fixed",
            "We prepare the return with the business income and wealth statement, restore the business on your registration, and revise any earlier return that left it out.",
            ["Business income computed from your books or records",
             "Return and wealth statement filed by the due date",
             "Revised return under section 114(6) where needed",
             "Modification of registration to restore the business",
             "ATL check after filing"],
            ["Leaving business income out of the return",
             "Declaring business receipts under the wrong head",
             "Missing the due date and losing ATL status",
             "Wealth statement not reconciling with business capital"],
            "Return due and business missing from IRIS?", "File my return"),
    cta_p="Send your last return, the year's bank statements and sales summary, and a screenshot of your registration. We reply within office hours.",
    wa_text="Assalam o Alaikum, mera business IRIS se remove ho gaya hai aur return file karni hai. Business income kaise declare karun?",
    about=legis(["114", "116", "118", "181", "182", "182A"], ["81B", "82"]),
    body=f"""
<h2 id="duty">Your Duty to File Has Not Changed</h2>
<p>{sec("114(1)")} decides who must file a return, and nothing in it depends on the particulars shown in your registration. If you were required to file last year because of your business income, you are required to file this year too. Your return is filed under your CNIC, which is your NTN under {sec("181(4)")}.</p>
<p>The due date is in {sec("118")}. For tax year 2026, FBR extended the individual due date to 31 October 2026. If you have not yet filed for tax year 2026, you are now a late filer, and the steps below on the ATL apply.</p>

<h2 id="declare">Declaring the Business Income</h2>
<p>Your business income goes under the business head, with the same detail as before: turnover, cost of sales, expenses, and tax deducted or collected at source. Three cautions:</p>
<ul>
<li><strong>Do not move it to another head</strong> to get around a missing business line. Income from business and income from other sources are taxed under different rules, and a misdeclared head is a wrong statement in the return.</li>
<li><strong>Do not leave it out.</strong> A return that omits income is incorrect whatever the registration shows, and the Commissioner can amend the assessment under section 122 to add it.</li>
<li><strong>Keep tax credits with the income.</strong> Tax deducted by customers under section 153, advance tax on your commercial electricity bill and other withholding belong with the business income. Reconcile the certificates before filing.</li>
</ul>
<p>If the return form will not accept the business without the registration line, restore the business first through a modification of registration; see {a("/blogs/restore-removed-business-iris-modification-registration-rule-82", "restoring a removed business")}. Where the due date is close, talk to us: we file the modification and the return together so that neither waits on the other.</p>

<h2 id="atl">Keeping or Regaining Your ATL Status</h2>
<p>{rule("81B(2)")}: "A person's name shall be included in the ATL, if he files return of income tax for the latest tax year, by the due date specified in section 118 of the Ordinance or by the due date as extended". Under {rule("81B(2A)")}, a person who files after the due date is included "if he pays surcharge as specified in proviso to clause (a) of sub-section (1) of section 182A". For an individual that surcharge is Rs 25,000 (Rs 50,000 for an AOP and Rs 100,000 for a company).</p>
{table(["Your position", "ATL effect", "What to do"], [
    ["Filed by the due date with business income", "On the ATL", "Restore the business on the registration; nothing more for the ATL"],
    ["Not filed, due date passed", "Not on the ATL until you file and pay the surcharge", "File now, pay the s.182A surcharge, check the ATL"],
    ["Filed late, surcharge not paid", "Not on the ATL", "Pay the surcharge; see our Form ATL-U guide"],
])}
<p>The surcharge procedure is explained in our {a(X["atlu"], "Form ATL-U guide")}. Separately, a late return also carries the late-filing penalty in row 1 of the {sec("182")} table, reduced by 75%, 50% or 25% if filed within one, two or three months of the due date; see our guide to {a(X["late"], "section 182 penalty notices")}.</p>

<h2 id="wealth">The Wealth Statement</h2>
<p>{sec("116(2)")} requires every resident individual filing a return to file a wealth statement and wealth reconciliation with it. Your business assets and liabilities are yours, so they belong in it: business bank accounts, stock, receivables, equipment and vehicles, less business creditors and loans. A missing business line does not change this. If anything, a consistent wealth statement is good evidence that the business is real. See our {a(X["ws"], "sole proprietor wealth statement guide")}.</p>

<h2 id="revise">If You Already Filed Without the Business Income</h2>
<p>Some taxpayers, finding the business gone, filed a return without it. That return should be corrected. {sec("114(6)")} allows a person who "having furnished a return, discovers any omission or wrong statement therein" to file a revised return, subject to conditions:</p>
{table(["Condition in section 114(6)", "What it means in practice"], [
    ["(a) Accompanied by revised accounts or revised audited accounts", "The Commissioner may waive this if satisfied that revised accounts are not necessary"],
    ["(b) Reasons for revision in writing, signed by the taxpayer", "A short signed statement: the business income was omitted because the business was missing from the registration"],
    ["(ba) Approval of the Commissioner in writing", "Not required if the revised return is filed within 60 days of the original; deemed granted if no order is made within 60 days of seeking it"],
    ["(c) Income not less than income determined by an order under the listed sections", "Relevant only if an assessment or similar order has already been made"],
])}
<p>Revising to declare more income is the safer direction: it corrects the omission before FBR finds it. Pay any extra tax with the revised return.</p>

<h2 id="sequence">A Sensible Order of Work</h2>
<ol>
<li>Save evidence of the registration as it is now.</li>
<li>File the modification of registration to restore the business.</li>
<li>Compute the business income from your books, invoices and bank statements.</li>
<li>File the return and wealth statement by the due date, or as soon as possible if it has passed.</li>
<li>Pay the section 182A surcharge if you filed late, and check the ATL.</li>
<li>Revise any earlier return that left the business income out.</li>
<li>Follow up the modification; challenge a refusal within 30 days, as in our guide to {a("/blogs/fbr-registration-modified-without-hearing-rule-82-pakistan", "a registration changed without a hearing")}.</li>
</ol>
<p>The full background is in our hub guide, {a("/blogs/business-removed-from-fbr-iris-profile-sole-proprietor", "business removed from your FBR IRIS registration")}.</p>
""",
    faqs=[
        ("Do I need to file my income tax return if my business was removed from IRIS?",
         "Yes. Section 114 decides who must file, and it does not depend on the business particulars in your registration. File under your CNIC, which is your NTN."),
        ("Where do I show my business income if the business is not listed?",
         "Under the business head, as before. Restore the business on your registration through a modification if the return form needs it; do not move the income to another head."),
        ("Will I stay on the Active Taxpayers List?",
         "If you file the return for the latest tax year by the due date, rule 81B(2) includes you. If you file late, you are included after paying the section 182A surcharge, Rs 25,000 for an individual."),
        ("I filed my return without the business income. Can I correct it?",
         "Yes. Section 114(6) allows a revised return with written reasons and revised accounts where needed. The Commissioner's approval is not needed if you revise within 60 days of filing, and is deemed given if no order is made within 60 days of seeking it."),
        ("Do I still include business assets in my wealth statement?",
         "Yes. Section 116(2) requires resident individuals filing a return to file a wealth statement, and business assets and liabilities are yours."),
        ("What was the due date for tax year 2026 returns?",
         "FBR extended the due date for individuals to 31 October 2026. Returns filed after that are late, with the section 182 penalty and the section 182A surcharge for ATL inclusion."),
    ],
    sources=[S_ITO, S_RULES, S_ATL, S_IRIS],
    related=[(X["ret"], "Sole proprietor tax return 2026"), (X["ws"], "Sole proprietor wealth statement"),
             (X["atlu"], "Form ATL-U guide"), ("/blogs/restore-removed-business-iris-modification-registration-rule-82", "Restore a removed business on IRIS")],
)
