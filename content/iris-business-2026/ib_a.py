from ib_common import X, S_ITO, S_RULES, S_FTO, S_IRIS, S_ATL, S_RTO, a, table, svc, post, legis, sec, rule, fto

# ───────────────────────────── 1. HUB: business removed ─────────────────────────────
HUB = post(
    slug="business-removed-from-fbr-iris-profile-sole-proprietor",
    title="Business Removed From Your FBR IRIS Profile? What to Do",
    h1="Business Removed From Your FBR IRIS Registration: What It Means for a Sole Proprietor and What to Do Now",
    crumb="Business Removed From IRIS",
    description="Your sole proprietorship is missing from your IRIS registration. What the Income Tax Rules allow FBR to change, what still applies to you, and how to fix it.",
    keywords="business removed from iris, fbr removed my business, sole proprietorship deleted fbr profile, business missing iris registration, iris business tab empty, ntn business removed pakistan",
    read="10 min read",
    banner="The business line in your IRIS registration is gone. Your tax obligations are not. Here is how to read the situation and put it right.",
    tldr=("If your sole proprietorship has disappeared from the Businesses part of your IRIS registration, your registration as an "
          "individual still stands: under section 181(4) of the Income Tax Ordinance your CNIC is your National Tax Number. What has "
          "changed is a particular of that registration. Under rule 82 of the Income Tax Rules 2002, a registration can be modified "
          "by the taxpayer through a modification form, or by the Commissioner, but the Commissioner must first make inquiry and give "
          "you a reasonable opportunity of being heard. FBR has published no notice explaining recent removals, so start by finding "
          "out who made the change, then restore the business through a modification of registration, and keep filing your return "
          "with the business income in it."),
    lead=("Several sole proprietors have come to us recently because the business they registered years ago no longer shows in their "
          "IRIS registration. Some noticed it when a customer asked for their business NTN, others when a return form would not take "
          "their business income the usual way. On 13 December 2026 we checked FBR's notifications, IRIS notices and the news for an "
          "official explanation and found none. This guide therefore does not guess at FBR's reasons. It sets out what the Ordinance "
          "and the Income Tax Rules say about registration, what a missing business does and does not change, and the order in which "
          "to fix it."),
    answers={
        "means": "Your individual registration (CNIC as NTN) stays. A particular of it, the business line, has been modified.",
        "who": "Under rule 82 only you (by a modification form) or the Commissioner (after inquiry and a hearing) can modify a registration.",
        "notchange": "Your duty to file, your business income and your ATL status depend on the Ordinance and on filing, not on the business tab.",
        "steps": "Save evidence, find out who changed it, file a modification to restore the business, and keep filing on time.",
        "when": "Act within days: a representation to the Chief Commissioner has 30 days and an FTO complaint six months.",
    },
    svc=svc("We Restore Your Business on the FBR Registration",
            "We find out how the business line was changed, file the modification of registration with your evidence, follow it with the Commissioner, and prepare a representation or FTO complaint if it is refused.",
            ["Check of your IRIS registration history and correspondence",
             "Modification of registration with business name, address and activity",
             "Evidence pack: tenancy, utility bill, invoices, bank statement",
             "Follow-up with the Commissioner and the RTO",
             "Representation to the Chief Commissioner or FTO complaint if needed",
             "Return and wealth statement filed with the business income"],
            ["Customers and banks may stop accepting the registration as proof of the business",
             "A refused modification has a 30-day window for representation",
             "Filing a return without the business income understates income",
             "An FTO complaint is time-barred after six months, except in special circumstances"],
            "Business missing from your IRIS registration?", "Restore my business"),
    cta_p="Send us a screenshot of your IRIS registration, your last return acknowledgement and any FBR message you received. We reply within office hours.",
    wa_text="Assalam o Alaikum, mera business IRIS profile/registration se remove ho gaya hai. Isko wapas kaise lagwaun? Rehnumai kar dein.",
    about=legis(["114", "181", "181A", "182"], ["80", "80B", "81", "82", "83"], ["2(3)", "10"]),
    body=f"""
<h2 id="means">What a Missing Business Actually Means</h2>
<p>A sole proprietorship is not a separate taxpayer. The law registers <em>you</em>, and your business is a set of particulars attached to your registration. {rule("80B(1)")} lists what an individual gives when e-enrolling, and for business income it asks for three items: "(i) business name; (ii) business address; and (iii) principal business activity". Those are the details that sit in the Businesses part of your IRIS registration.</p>
<p>Your registration itself does not depend on them. {sec("181(4)")} provides that "in case of individuals having Computerized National Identity Card (CNIC) issued by the National Database and Registration Authority, CNIC shall be used as National Tax Number". And {rule("80(2)")} treats an individual who e-files as registered "when the individual is e-enrolled". So if your CNIC still opens your IRIS account and appears in FBR's verification services, you are still registered. What is missing is a particular, and the law has a process for particulars.</p>
{table(["What you see", "What it usually means", "First check"], [
    ["Business line gone, CNIC registration still active", "A particular of the registration has been modified", "Registration history and messages in IRIS"],
    ["Business shows a disposal or closing date", "The business was marked as closed", "Whether you or your representative ever entered a date"],
    ["Whole registration shows cancelled", "Cancellation, not modification", "Any order under rule 82(5) served on you"],
    ["Name or CNIC no longer found at all", "A wider registration problem", "Duplicate or replaced registration records"],
])}
<p>The last two rows are different problems. A cancelled registration is covered in our guide to {a(X["cancel"], "NTN cancellation and deactivation")}, and two records for one person in {a(X["dup"], "duplicate NTN resolution")}. The rest of this guide is about the first two rows: you are registered, but your business is not shown.</p>

<h2 id="who">Who Can Change a Registration Under the Rules</h2>
<p>{rule("82")} of the Income Tax Rules 2002, headed "Modification or cancellation of registration", is the governing rule. It allows three kinds of change, each with its own safeguards.</p>
<p><strong>1. You.</strong> {rule("82(1)")}: a registered person "who after being registered under rule 80 or e-enrolled under rule 80A discovers any omission or wrong statement therein, or notices subsequent occurrence of any change in any information, particulars, data or documents already filed, may, without prejudice to any liability incurred by him under any provision of the Ordinance, file a form of modification". In IRIS this is the change-of-particulars form. Anyone with your IRIS password, including a previous consultant, can file it in your name, which is why the first question is always who logged in.</p>
<p><strong>2. The Commissioner, on your form.</strong> Under {rule("82(2)")} the Commissioner, after examining the information and making inquiry, may "grant or refuse modification".</p>
<p><strong>3. The Commissioner, on his own.</strong> {rule("82(4)")}: "The Commissioner may, after examining available information, particulars, data or documents, making such inquiry as he may deem necessary and providing reasonable opportunity of being heard to a person, make modifications in registration of a person." Cancellation of the whole registration is separate, under {rule("82(5)")}, and also requires "reasonable opportunity of being heard" and an order in writing.</p>
<p>The common thread is the hearing. The rules do not provide for the Commissioner to modify your registration without first giving you the chance to be heard. If you never received a notice or a hearing, that is a point in your favour, explained fully in our guide to {a("/blogs/fbr-registration-modified-without-hearing-rule-82-pakistan", "a registration changed without a hearing")}.</p>

<h2 id="notchange">What Does Not Change When the Business Disappears</h2>
<ul>
<li><strong>Your duty to file.</strong> {sec("114(1)")} decides who must file a return. It turns on your income and circumstances, not on what the Businesses tab shows.</li>
<li><strong>Your business income.</strong> Income from business is taxable because you earn it. A profile change does not make it exempt. A return that leaves it out understates your income.</li>
<li><strong>Your Active Taxpayers List status.</strong> {rule("81B(2)")} includes a person in the ATL "if he files return of income tax for the latest tax year, by the due date". It is about filing, not about the business tab. See our {a(X["atl"], "Active Taxpayers List guide")}.</li>
<li><strong>Your records.</strong> Books, invoices and the wealth statement continue to show the business. Keep them consistent with what you will restore.</li>
</ul>
<p>What can change in practice is how others treat you. {rule("83(2)")} requires a person with business income to quote the NTN in commercial transactions, cash memos, utility connections, bank loans, letters of credit and property transfers. When the registration no longer shows the business, a bank officer, a utility company or a large customer may question it. Our guide to {a("/blogs/business-missing-from-ntn-profile-effects-pakistan", "the practical effects of a missing business")} goes through each one.</p>

<h2 id="steps">What to Do, in Order</h2>
<ol>
<li><strong>Save the evidence today.</strong> Take dated screenshots of your IRIS registration, the Businesses section and the inbox and outbox. Download your last NTN or registration certificate and the acknowledgement of your last return.</li>
<li><strong>Find out who made the change.</strong> Look in IRIS for a modification request filed from your account, or for a notice or order from the Commissioner. Ask anyone who has had your password, such as a previous consultant or an employee.</li>
<li><strong>Check for a hearing notice.</strong> If the Commissioner acted under rule 82(4), there should be a notice giving you an opportunity of being heard. Note its date, or note that none came.</li>
<li><strong>Change your IRIS password</strong> if the change came from your own account and you did not make it.</li>
<li><strong>File a modification of registration</strong> under rule 82(1) to restore the business name, address and principal activity, with evidence. The mechanics are covered step by step in our guide to {a("/blogs/restore-removed-business-iris-modification-registration-rule-82", "restoring a removed business")}.</li>
<li><strong>If the Commissioner refuses</strong>, file a representation to the Chief Commissioner within 30 days of the decision ({rule("82(3)")}).</li>
<li><strong>If nothing happens</strong>, or the change was made without a hearing and is not reversed, consider a complaint to the Federal Tax Ombudsman (below).</li>
<li><strong>Keep filing.</strong> File your return on time with the business income included; see {a("/blogs/file-return-business-removed-iris-profile-pakistan", "filing a return when the business is missing")}.</li>
</ol>

<h2 id="evidence">Evidence That the Business Is Real and Running</h2>
<p>Whether you file the modification or argue at a hearing, you are proving the same thing: the business exists, at this address, doing this activity. Useful documents are:</p>
{table(["Particular in rule 80B(1)(g)", "Evidence that supports it"], [
    ["Business name", "Signboard photograph, letterhead, invoices or cash memos, bank account title"],
    ["Business address", "Tenancy agreement or ownership document, commercial electricity bill, shop photograph"],
    ["Principal business activity", "Purchase and sale invoices, provincial or FBR sales tax registration if any, trade body membership"],
    ["Continuing operation", "Recent bank statement, withholding certificates from customers, last two returns with business income"],
])}
<p>Keep copies in one folder. The same set will be needed for the representation or a complaint, and later if FBR asks questions about your income. Our {a(X["rec"], "records guide for sole proprietors")} lists what the law requires you to keep in any case.</p>

<h2 id="when">Time Limits That Matter</h2>
{table(["Step", "Time limit", "Source"], [
    ["Representation against the Commissioner's decision on your modification form", "30 days of the decision", "Income Tax Rules, rule 82(3)"],
    ["Complaint to the Federal Tax Ombudsman", "Six months from when you first had notice of the matter (later only in special circumstances)", "FTO Ordinance 2000, section 10(3)"],
    ["Notify a material change in registration particulars", "No day count in the rules; penalty if you fail to notify", "Ordinance, section 182, table row 4"],
    ["Business licence holders: notify a change in particulars", "30 days of the change", "Ordinance, section 181D(3)(a)"],
])}
<p>The penalty in row 4 of the {sec("182")} table, "a penalty of five thousand rupees" for failing "to notify the changes of material nature in the particulars of registration", is a reminder that keeping the registration right is your duty too. If the business moved, changed activity or closed, file the change yourself rather than leave the registration out of date.</p>

<h2 id="fto">The Federal Tax Ombudsman</h2>
<p>The Federal Tax Ombudsman investigates "maladministration" by FBR and its officers. {fto("2(3)")} defines maladministration to include a decision or act that "is contrary to law, rules or regulations or is a departure from established practice or procedure", that is "perverse, arbitrary or unreasonable", and "neglect, inattention, delay, incompetence, inefficiency and ineptitude". A registration changed without the hearing that rule 82(4) requires, or a modification form left undecided, can fall within these words.</p>
<p>Under {fto("10(1)")} a complaint is made in writing on solemn affirmation or oath by the person aggrieved; anonymous complaints are not entertained (section 10(2)); and under section 10(3) it must be made "not later than six months from the day on which the person aggrieved first had the notice of the matter". General escalation routes, including FBR's helpline and IRIS complaints, are in our {a(X["complaint"], "FBR complaint and escalation guide")}.</p>

<h2 id="closed">If You Really Have Closed the Business</h2>
<p>Sometimes the removal reflects reality: the shop closed, or the activity changed. Then the right course is not to restore the old line but to record the closure properly, file the final return with the business income up to the closing date, and keep records for the period the law requires. Our guide to {a(X["close"], "closing a sole proprietorship")} sets out the steps. If you started a new business instead, add it as a new business rather than editing the old one, as explained in our guide to {a(X["addbiz"], "adding a business to your NTN on IRIS")}.</p>
""",
    faqs=[
        ("My business is missing from my IRIS registration. Am I still registered with FBR?",
         "Usually yes. Under section 181(4) of the Income Tax Ordinance an individual's CNIC is used as the National Tax Number, and rule 80 treats an e-enrolled individual as registered. A missing business is a change in a particular of that registration."),
        ("Can FBR remove my business from my registration without telling me?",
         "Rule 82(4) of the Income Tax Rules lets the Commissioner modify a registration only after examining the information, making inquiry and providing a reasonable opportunity of being heard. If you had no notice or hearing, raise it in writing and, if needed, with the Federal Tax Ombudsman."),
        ("How do I get my business back on my FBR registration?",
         "File a modification of registration under rule 82(1) giving the business name, address and principal activity, with evidence. If the Commissioner refuses, you can file a representation to the Chief Commissioner within 30 days under rule 82(3)."),
        ("Do I still have to file my return if the business is not shown?",
         "Yes. Your duty to file under section 114 and the tax on your business income do not depend on what the Businesses section shows. Include the business income in the return."),
        ("Will I be removed from the Active Taxpayers List because my business was removed?",
         "Not by that alone. Rule 81B(2) includes a person in the ATL if the return for the latest tax year is filed by the due date. Late filers are included on paying the surcharge under section 182A."),
        ("Did FBR announce why businesses were removed from profiles?",
         "When we checked FBR's notifications and the news on 13 December 2026, we found no official notice explaining such removals. Ask for the order or notice in your own case rather than relying on general explanations."),
        ("Is there a penalty for not updating my business details myself?",
         "Yes. Row 4 of the section 182 table provides a penalty of Rs 5,000 for failing to notify material changes in the particulars of registration."),
        ("What is the time limit for a complaint to the Federal Tax Ombudsman?",
         "Six months from the day you first had notice of the matter, under section 10(3) of the FTO Ordinance 2000. The Ombudsman may accept a later complaint in special circumstances."),
    ],
    sources=[S_ITO, S_RULES, S_FTO, S_IRIS, S_ATL],
    related=[(X["addbiz"], "Add a business to your NTN on IRIS"), (X["check"], "Check your NTN and profile online"),
             (X["close"], "Close a sole proprietorship properly"), (X["complaint"], "FBR complaint and escalation guide")],
)

# ───────────────────────────── 2. NO HEARING: rule 82 ─────────────────────────────
HEAR = post(
    slug="fbr-registration-modified-without-hearing-rule-82-pakistan",
    title="FBR Changed Your Registration Without a Hearing (Rule 82)",
    h1="FBR Changed Your Registration Without a Hearing: Your Rights Under Rule 82 and How to Challenge It",
    crumb="Registration Changed Without Hearing",
    description="Rule 82 lets the Commissioner change a registration only after inquiry and a hearing. How to get the order, object, and go to the Chief Commissioner or FTO.",
    keywords="rule 82 income tax rules, fbr modified registration without notice, opportunity of being heard registration, representation chief commissioner registration, fto complaint registration fbr, business removed without hearing",
    read="10 min read",
    banner="The rules give the Commissioner power to change your registration, but only after inquiry and a hearing. Here is how to use that safeguard.",
    tldr=("Rule 82(4) of the Income Tax Rules 2002 allows the Commissioner to modify a person's registration only after examining the "
          "information, making inquiry and providing a reasonable opportunity of being heard. Rule 82(5) adds, for cancellation, that "
          "outstanding liabilities must be discharged and the order must be in writing. If your registration was changed, for example "
          "your business removed, with no notice or hearing, ask in writing for the order and the record, file a modification to "
          "restore the particulars, use the representation to the Chief Commissioner within 30 days if a decision goes against you, and "
          "consider a complaint to the Federal Tax Ombudsman within six months."),
    lead=("A tax officer's power over your registration is real but limited. The Income Tax Rules set out the procedure, and the "
          "procedure includes your right to be heard. This guide is for sole proprietors whose registration has been changed, most "
          "often by removal of the business, without any notice they can find. It explains what rule 82 requires, how to put your "
          "objection on record, and which forum to use."),
    answers={
        "rule": "Rule 82(4) requires inquiry and a reasonable opportunity of being heard before the Commissioner modifies a registration.",
        "record": "Ask the Commissioner in writing for the order, the notice and the record behind the change.",
        "object": "File a written objection and a modification form restoring the particulars, with evidence.",
        "chief": "A refusal of your modification can be taken to the Chief Commissioner within 30 days (rule 82(3)).",
        "fto": "The FTO investigates maladministration, including decisions contrary to rules; complain within six months.",
    },
    svc=svc("We Challenge an Unlawful Registration Change",
            "We request the order and record, draft your objection and modification, appear before the Commissioner, and prepare the representation or FTO complaint.",
            ["Written request for the order, notice and record",
             "Objection citing rule 82(4) and your evidence",
             "Modification of registration restoring the business",
             "Hearing attendance with the Commissioner",
             "Representation to the Chief Commissioner within 30 days",
             "FTO complaint on solemn affirmation, within six months"],
            ["Missing the 30-day window for representation",
             "An FTO complaint made after six months may not be entertained",
             "Arguing without evidence that the business is running",
             "Ignoring a notice that did arrive, which weakens the no-hearing point"],
            "Registration changed without a hearing?", "Challenge the change"),
    cta_p="Send screenshots of the change, your IRIS inbox and any notice or order. We tell you which route fits within office hours.",
    wa_text="Assalam o Alaikum, FBR ne baghair notice/hearing ke meri registration mein tabdeeli kar di (business remove). Rule 82 ke tehat kya kar sakte hain?",
    about=legis(["181", "182"], ["81", "82"], ["2(3)", "9", "10"]),
    body=f"""
<h2 id="rule">What Rule 82 Requires</h2>
<p>Registration under {sec("181")} is "regulated through the rules to be notified by the Board" ({sec("181(3)")}). The rules are in Chapter XIII of the Income Tax Rules 2002, and the power to change a registration is in rule 82. It has five sub-rules:</p>
{table(["Sub-rule", "Who acts", "What the rule requires"], [
    ["82(1)", "The taxpayer", "Files a form of modification after discovering an omission or wrong statement, or a later change"],
    ["82(2)", "The Commissioner", "Examines information and makes inquiry, then grants or refuses the modification"],
    ["82(3)", "The taxpayer", "May file a representation to the Chief Commissioner within thirty days of the decision"],
    ["82(4)", "The Commissioner", "May modify a registration after inquiry and providing reasonable opportunity of being heard"],
    ["82(5)", "The Commissioner", "May cancel a registration after inquiry, discharge of outstanding liabilities, a hearing and a written order"],
])}
<p>Sub-rule (4) is the one that applies when the change came from FBR's side. Its three conditions are cumulative: the Commissioner examines "available information, particulars, data or documents"; makes "such inquiry as he may deem necessary"; and provides "reasonable opportunity of being heard to a person". Only then may he "make modifications in registration of a person".</p>
<p>So the question to ask in your case is simple: was there an inquiry addressed to you, and were you given a chance to be heard before your business was removed? If the answer is no, the change departed from the procedure in the rules.</p>

<h2 id="record">Step 1: Ask for the Order and the Record</h2>
<p>You cannot answer a decision you have not seen. Write to the Commissioner who has jurisdiction over you (your Regional Tax Office) and ask for:</p>
<ul>
<li>the order or decision by which your registration was modified, with its date;</li>
<li>the notice, if any, by which you were given an opportunity of being heard, with proof of service;</li>
<li>the information or inquiry on which the change was based.</li>
</ul>
<p>Send it through IRIS where a suitable option exists, and also by hand or courier to the RTO with a receiving stamp. Addresses are on FBR's list of {a("https://fbr.gov.pk/regional-tax-offices/524", "regional tax offices")}. Keep the receipt; it is your evidence of the date you raised the matter.</p>
<p>Check your own side too. If a modification request appears in your IRIS outbox that you did not file, the change may have come from someone using your login, and the remedy is different: change your password at once, file your own modification restoring the business, and keep a written note of who had access.</p>

<h2 id="object">Step 2: Object in Writing and Restore the Particulars</h2>
<p>Your written objection should be short and factual:</p>
<ol>
<li>State your name, CNIC and the business that was removed, with the name, address and principal activity you originally registered under {rule("80B(1)(g)")}.</li>
<li>State the date you noticed the change, and that you received no notice or opportunity of being heard (if that is the case).</li>
<li>Quote rule 82(4) and ask that the change be reversed or that you be heard.</li>
<li>Attach evidence that the business exists and operates: tenancy or ownership, commercial utility bill, recent invoices and bank statement, and the acknowledgement of your last return showing business income.</li>
</ol>
<p>At the same time, file a modification of registration under {rule("82(1)")} restoring the business. Doing both matters. The objection deals with how the change was made; the modification puts the correct particulars back on record and starts the clock for a formal decision under rule 82(2). The filing steps are in our guide to {a("/blogs/restore-removed-business-iris-modification-registration-rule-82", "restoring a removed business")}.</p>

<h2 id="hearing">If You Are Called for a Hearing</h2>
<p>Treat a hearing notice under rule 82(4) seriously, even if the change has already been made. Attend on the date or ask in writing for a short adjournment with reasons. Take the evidence pack, and be ready to answer three questions: is the business still running, is it at the registered address, and is the activity correctly described? If something has genuinely changed, for example you moved premises, say so and correct it through the modification form; the officer is more likely to accept a registration that matches what is on the ground.</p>
<p>Ask for the outcome in writing. A written decision is what gives you the right to a representation, and what the Federal Tax Ombudsman will want to see.</p>

<h2 id="chief">Step 3: Representation to the Chief Commissioner</h2>
<p>{rule("82(3)")}: a "Person aggrieved by any decision of the Commissioner under sub-rule (2) may file representation before the concerned Chief Commissioner within thirty days of the said decision. The Chief Commissioner after making such inquiry if necessary shall decide the representation as he deems fit."</p>
<p>The representation is available against a decision on <em>your</em> modification form. That is one more reason to file the form: if the Commissioner refuses to restore the business, you then have a formal decision and a 30-day route to the Chief Commissioner of the same RTO. A similar 30-day representation exists under {rule("81(2)")} where a registration or e-enrolment is refused.</p>
<p>A good representation attaches the Commissioner's decision, your modification form, your evidence, and a one-page statement of why the decision is wrong. Our {a(X["appeal"], "income tax appeal guide")} covers the separate appeal route, which applies to assessment orders rather than registration decisions.</p>

<h2 id="fto">Step 4: Complaint to the Federal Tax Ombudsman</h2>
<p>The Federal Tax Ombudsman may, on a complaint by any aggrieved person, "investigate any allegation of maladministration on the part of the Revenue Division or any Tax Employee" ({fto("9(1)")}). Under {fto("2(3)")}, maladministration includes a decision, process or act that "is contrary to law, rules or regulations or is a departure from established practice or procedure, unless it is bona fide and for valid reasons", or is "perverse, arbitrary or unreasonable, unjust, biased, oppressive, or discriminatory", as well as "neglect, inattention, delay, incompetence, inefficiency and ineptitude".</p>
<p>A registration modified without the hearing required by rule 82(4), or a modification form not decided, fits naturally within those words. Section 9(2) keeps the Ombudsman out of matters that are sub judice and out of assessment and tax liability matters for which appeal, review or revision is available; a registration particular is not an assessment, but if you have already taken the matter to a court, the Ombudsman will not run a parallel case.</p>
{table(["FTO requirement", "Section of the FTO Ordinance 2000"], [
    ["Complaint in writing on solemn affirmation or oath, by the person aggrieved", "10(1)"],
    ["No anonymous or pseudonymous complaints", "10(2)"],
    ["Within six months of first having notice of the matter (later only in special circumstances)", "10(3)"],
])}

<h2 id="choose">Which Route, When</h2>
{table(["Your situation", "Best first step"], [
    ["Change came from your own login, by someone else", "Change password; file modification to restore; written note of who had access"],
    ["Change by the Commissioner, no notice or hearing", "Written request for order and record, objection under rule 82(4), modification form"],
    ["Hearing notice received, date not passed", "Attend with evidence; ask for written outcome"],
    ["Modification form refused", "Representation to the Chief Commissioner within 30 days"],
    ["No response for weeks, or change made without hearing and not reversed", "Complaint to the Federal Tax Ombudsman within six months"],
])}
<p>Throughout, keep filing. The dispute over your registration does not extend any due date, and the ATL depends on filing your return on time. See {a("/blogs/file-return-business-removed-iris-profile-pakistan", "filing a return when the business is missing from IRIS")}.</p>
""",
    faqs=[
        ("Can the Commissioner change my FBR registration without hearing me?",
         "Rule 82(4) of the Income Tax Rules 2002 allows the Commissioner to modify a registration after examining information, making inquiry and providing a reasonable opportunity of being heard. A change without a hearing departs from that procedure."),
        ("How long do I have to file a representation against a registration decision?",
         "Thirty days from the Commissioner's decision on your modification form, under rule 82(3), to the concerned Chief Commissioner."),
        ("Can the Federal Tax Ombudsman help if my business was removed from my registration?",
         "The FTO investigates maladministration, which under section 2(3) of the FTO Ordinance includes decisions contrary to rules and neglect or delay. A registration changed without the hearing required by rule 82(4) can be complained about within six months."),
        ("What should my objection letter contain?",
         "Your name and CNIC, the business particulars originally registered, the date you noticed the change, a statement that no notice or hearing was received if true, a reference to rule 82(4), and evidence that the business is running."),
        ("Can FBR cancel my whole registration?",
         "Under rule 82(5) the Commissioner may cancel a registration only after inquiry, discharge of all outstanding liabilities, a reasonable opportunity of being heard and an order in writing."),
        ("Is a registration decision appealable to the Commissioner (Appeals)?",
         "The rules provide a representation to the Chief Commissioner for registration decisions (rules 81(2) and 82(3)). The appeal route under the Ordinance is for assessment and similar orders."),
    ],
    sources=[S_RULES, S_ITO, S_FTO, S_RTO, S_IRIS],
    related=[("/blogs/business-removed-from-fbr-iris-profile-sole-proprietor", "Business removed from your IRIS registration"),
             (X["complaint"], "FBR complaint and escalation guide"), (X["notice"], "FBR notice response guide"),
             (X["appeal"], "Income tax appeals")],
)
