"""Posts 3-4: notice of demand under s.137(2); recovery notice under s.138."""
from bd_common import *

# 3 ---------------------------------------------------------------- s.137(2)
N137 = post(
    slug=SL["n137"],
    title="FBR Demand Notice 137(2): Pay, Appeal or Instalments",
    h1="FBR Demand Notice Under Section 137(2): 30 Days to Pay, and Your Options to Appeal, Seek Time or Pay in Instalments",
    crumb="Section 137(2) Demand Notice",
    description="A s.137(2) demand notice gives 30 days to pay tax under an FBR order. How to appeal, ask for instalments under s.137(4), and stop recovery.",
    keywords="fbr notice 137(2), demand notice section 137 2, section 137 income tax ordinance, fbr demand notice reply, tax instalments fbr 137(4), notice of demand fbr",
    read="12 min read",
    banner="A demand notice starts a 30-day clock for payment and the same 30 days for an appeal. Both run from the date the notice is served.",
    tldr=("When an assessment order, an amended assessment order or any other order of the Commissioner makes tax payable, section 137(2) requires "
          "FBR to serve a notice in the prescribed form stating the amount, and the tax must be paid within thirty days of service. The same "
          "service date starts the thirty days for an appeal to the Commissioner (Appeals) under section 127(5)(a). On a written application "
          "showing good cause, section 137(4) lets the Commissioner extend the time or allow instalments, but default surcharge under section 205 "
          "still runs from the due date (section 137(6)). If the amount is neither paid nor stayed, recovery under sections 138 and 140 can follow."),
    lead=("A demand notice is where an FBR dispute turns into money. Before it, there is a notice, a hearing and an order; after it, there is a "
          "due date and then recovery. People often confuse the order and the demand, or assume an appeal stops the demand on its own. It does not. "
          "This guide explains what section 137 actually says, the four ways to respond, and how to keep your bank accounts out of the picture "
          "while you dispute the amount."),
    answers={
        "what": "The prescribed-form notice that follows an assessment, amended assessment or other order, stating the tax payable within thirty days.",
        "two": "Tax declared in your own return is due with the return (s.137(1)); a demand notice covers tax created by an order of the Commissioner (s.137(2)).",
        "options": "Pay, appeal within thirty days, ask for more time or instalments under s.137(4), or pay part and appeal the rest.",
        "instal": "Yes, on a written application showing good cause; miss one instalment and the whole balance becomes payable at once.",
        "stay": "Pay 10% of the tax due and appeal: section 140 then bars a bank-attachment notice until the Commissioner (Appeals) decides.",
    },
    svc=svc("Handle the Demand Before Recovery Starts",
            "We read the order behind the demand, file the appeal or the section 137(4) application within the 30 days, and plan payments so recovery does not start.",
            ["Check that the demand matches the order and that service dates are right",
             "Appeal to the Commissioner (Appeals) under section 127 within 30 days",
             "Section 137(4) application for extension or instalments, with reasons",
             "10% payment planning to use the section 140 protection while the appeal is pending",
             "Stay application under section 128(1A) where recovery would cause undue hardship"],
            ["Filing only an appeal does not stop the demand; recovery can still start",
             "Missing one instalment makes the whole balance payable immediately",
             "Default surcharge keeps running even after time is extended"],
            "Received a demand notice after an FBR order?", "Help me with my demand notice"),
    cta_p="Send the demand notice and the order behind it; we tell you the deadline, your options and the fee.",
    wa_text="Assalam o Alaikum, mujhe FBR ka section 137(2) demand notice aaya hai. Appeal ya instalments ke liye madad chahiye.",
    about=ito("127", "128", "137", "140"),
    body=f"""
{NOTICES("n137")}

<h2 id="what">What a Section 137(2) Demand Notice Is</h2>
<p>Section 137(2) of the Income Tax Ordinance says: where any tax is payable under an assessment order, an amended assessment order or any other order issued by the Commissioner, "a notice shall be served upon the taxpayer in the prescribed form specifying the amount payable and thereupon the sum so specified shall be paid within thirty days from the date of service of the notice." That notice is the demand. It usually comes with, or just after, orders such as a best judgment assessment under section 121, an amended assessment under section 122, a penalty order under section 182 or an order under section 161 holding a withholding agent personally liable.</p>
<p>The period was fifteen days until the Finance Act 2015 substituted "thirty". A proviso added in 2018 deals with one exception: advance tax demanded under section 147(7) is due on the instalment dates in section 147, not thirty days from a notice.</p>

<h2 id="two">Two Different Due Dates in Section 137</h2>
{table(["Tax", "When it is due", "Provision"], [
    ["Tax on taxable income declared in your return, including minimum tax under section 113 or 113A", "On the due date for filing the return for that year", "137(1)"],
    ["Tax created by an assessment, amended assessment or other order of the Commissioner", "Thirty days from service of the demand notice", "137(2)"],
    ["Advance tax demanded under section 147(7)", "The dates in section 147(5), (5A) or (5B)", "137(2), proviso"],
])}
<p>Section 137(3) adds that nothing in sub-sections (2) or (4) affects sub-section (1). In plain terms: an extension granted on a demand does not postpone the tax you declared yourself, which was due with the return.</p>

<h2 id="options">Your Four Options Within the 30 Days</h2>
<h3>1. Pay in full</h3>
<p>If the order is right, pay through a CPR against the demand and upload proof on IRIS. Payment within thirty days avoids default surcharge on the demanded amount, which under section 205 runs from the due date.</p>
<h3>2. Appeal</h3>
<p>Section 127(1) allows an appeal to the Commissioner (Appeals) against orders under sections 120(2A), 121, 122, 143, 144, 162, 170, 182 and 205 and against a section 161(1) order. Section 127(5)(a) says that where the appeal relates to an assessment or penalty, it must be filed <strong>within thirty days of the date of service of the notice of demand</strong>. Section 127(4) sets the fee: for an appeal against an assessment, Rs 2,500 for a person other than a company and Rs 5,000 for a company; in other cases Rs 1,000 and Rs 5,000. A late appeal can be admitted under section 127(6) only on a written application, if the Commissioner (Appeals) is satisfied that sufficient cause prevented filing in time. Our {a(X["appealproc"], "appeal procedure guide")} walks through the form.</p>
<h3>3. Ask for more time or instalments</h3>
<p>Under section 137(4), "upon written application by a taxpayer, the Commissioner may, where good cause is shown," extend the time for paying tax due under sub-section (2) or allow instalments of equal or varying amounts. Section 137(5) is the catch: if you default on any instalment, the whole balance outstanding becomes immediately payable. Section 137(6) is the second catch: an extension or instalment plan does not stop {a(X["s205"], "default surcharge under section 205")} from the original due date.</p>
<h3>4. Pay part and appeal</h3>
<p>Often the best route. If you file the appeal and pay <strong>ten per cent</strong> of the tax due under the order, the proviso to section 140(1) stops the Commissioner from issuing a notice to your bank or debtors to recover that tax until the Commissioner (Appeals) decides the appeal. That is the protection most businesses need to keep operating while they argue.</p>

<h2 id="instal">How to Write a Section 137(4) Application</h2>
<ol>
<li>Quote the demand notice number, its date of service and the amount.</li>
<li>State the good cause: for example, cash flow tied to receivables, seasonal sales, or a large one-off demand compared with your income.</li>
<li>Propose a schedule you can actually meet, with dates and amounts; section 137(4) allows equal or varying instalments.</li>
<li>Offer a first payment with the application if you can; it shows good faith.</li>
<li>File it on IRIS before the thirty days end, and keep the acknowledgement.</li>
</ol>
<p>If you also intend to appeal, say so: an instalment plan does not waive your right of appeal, but the appeal must still be filed within its own thirty-day limit.</p>

<h2 id="stay">Stopping Recovery While You Appeal</h2>
<p>Filing an appeal does not, by itself, suspend the demand. Three provisions protect an appellant:</p>
<ul>
<li><strong>Section 140(1) proviso:</strong> no bank-attachment or debtor notice for tax under the appealed order while the appeal is undecided, if 10% of that tax has been paid.</li>
<li><strong>Section 128(1A):</strong> where recovery would cause undue hardship, the Commissioner (Appeals), after hearing the Commissioner, may stay recovery for up to thirty days in aggregate.</li>
<li><strong>Section 128(1AA):</strong> a further stay of up to thirty days, provided the appeal is decided within that period.</li>
</ul>
<p>After the appeal is decided, any tax confirmed becomes recoverable again under {a(B["n138"], "section 138")} and {a(B["n140"], "section 140")}. If the order is reduced, the demand and any penalty tied to it reduce with it (section 182(4) for penalties).</p>

<h2 id="example">Worked Example</h2>
<p>A Faisalabad textile trader receives an amended assessment under section 122 adding Rs 2,000,000 of tax, followed by a demand notice served on 3 March. He believes half the addition is wrong. On 20 March he files an appeal under section 127 against the order, pays Rs 200,000 (10% of the tax due) to secure the section 140 protection, and applies under section 137(4) to pay the undisputed Rs 1,000,000 in four monthly instalments. The Commissioner allows the instalments. He pays each one on time, because one missed instalment would make the whole balance due at once. Default surcharge on the instalments is still calculated from the original due date, so he budgets for it.</p>

<h2 id="mistakes">Mistakes That Make a Demand Worse</h2>
<ul>
<li>Counting thirty days from the order date instead of the date the demand notice was served, or the reverse.</li>
<li>Filing an appeal but paying nothing, then being surprised by a bank attachment.</li>
<li>Agreeing an instalment plan without the cash to keep it.</li>
<li>Ignoring the demand because "the case is in appeal": the demand stands until it is reduced or stayed.</li>
</ul>
""",
    faqs=[
        ("What is a section 137(2) notice?",
         "The notice of demand served after an assessment, amended assessment or other order of the Commissioner, stating the tax payable within thirty days of service."),
        ("How long do I have to pay an FBR demand notice?",
         "Thirty days from the date the notice is served, unless the Commissioner grants more time or instalments under section 137(4)."),
        ("Can I pay an FBR demand in instalments?",
         "Yes, if you apply in writing and show good cause under section 137(4). If you miss an instalment, the whole balance becomes payable at once."),
        ("Does an appeal stop the demand?",
         "Not automatically. Paying 10% of the tax due and appealing stops a section 140 notice until the Commissioner (Appeals) decides; a stay under section 128(1A) is also possible."),
        ("What is the deadline to appeal against a demand?",
         "Thirty days from service of the notice of demand relating to the assessment or penalty, under section 127(5)(a)."),
        ("Does default surcharge stop if I get more time?",
         "No. Section 137(6) says an extension or instalments do not preclude default surcharge under section 205 from the due date."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(B["n138"], "Section 138 recovery notice"), (B["n140"], "Bank account attachment"), (X["appealproc"], "Tax appeal procedure"), (X["s205"], "Default surcharge")],
)

# 4 ---------------------------------------------------------------- s.138
N138 = post(
    slug=SL["n138"],
    title="FBR Recovery Notice 138: Attachment, Arrest & Defences",
    h1="FBR Recovery Notice Under Section 138: What FBR Can Attach, When Arrest Is Possible, and How to Respond",
    crumb="Section 138 Recovery Notice",
    description="A s.138 notice is FBR's last call to pay before attachment and sale of property, a receiver or arrest. What the law allows and what to do now.",
    keywords="fbr notice 138, section 138 recovery notice, fbr recovery of tax, attachment of property fbr, section 138 income tax ordinance, fbr arrest tax default, section 138a",
    read="12 min read",
    banner="After a section 138 notice, the Commissioner has the powers of a civil court to recover the tax. Act before the time in the notice expires.",
    tldr=("Section 138(1) lets the Commissioner, to recover tax due, serve a notice in the prescribed form requiring payment within the time stated. "
          "If the amount is not paid by then, section 138(2) allows recovery by attachment and sale of movable or immovable property, appointment of "
          "a receiver, arrest and detention for up to six months, or the recovery modes in section 48(1)(a), (ca) and (d) of the Sales Tax Act 1990. "
          "For this the Commissioner has the powers of a civil court under the Code of Civil Procedure (section 138(3)). Section 138A adds recovery "
          "through the District Officer (Revenue) as arrears of land revenue. The response is to pay, secure a stay, or show the tax is not due."),
    lead=("A recovery notice is not the start of a dispute; it is the end of one. By the time section 138 is used, an order has been made and a "
          "demand served, and the tax remains unpaid. Many people receive it after missing a demand they never read, or while an appeal is pending "
          "and they assumed the appeal protected them. This guide sets out exactly what the section allows, the limits on it, and the steps that "
          "still work at this stage."),
    answers={
        "what": "A prescribed-form notice to pay tax already due within the time it states, failing which recovery action can begin.",
        "modes": "Attachment and sale of property, a receiver, arrest and detention up to six months, and named Sales Tax Act recovery modes.",
        "3a": "Since 2025, tax confirmed at three appellate forums including the High Court and above Rs 200 million is immediately payable, to the lowest confirmed amount.",
        "respond": "Check the demand, pay or agree instalments, secure a stay or the 10% section 140 protection, and prove any payment FBR has missed.",
        "directors": "Yes, for a private company's unpaid tax: non-employed directors and 10% shareholders are jointly and severally liable under section 139.",
    },
    svc=svc("Act on a Recovery Notice Today",
            "We trace the order and demand behind the notice, check what is legally due, and act the same day: payment plan, stay application or proof of payment.",
            ["Trace of the original order, demand and service dates",
             "Reconciliation of tax paid against FBR's ledger, with CPR evidence",
             "Section 137(4) instalment application or appeal-stage stay request",
             "Representation before the Inland Revenue officer handling recovery",
             "Plan for any section 140 notice already sent to banks"],
            ["Waiting lets the Commissioner move to attachment, sale or arrest",
             "Payments made but not linked to the demand can still show as unpaid",
             "Company directors and major shareholders can be pursued under section 139"],
            "Received an FBR recovery notice?", "Stop recovery action on my case"),
    cta_p="Send the recovery notice and any earlier order or demand; we tell you today what can still be done.",
    wa_text="Assalam o Alaikum, FBR ka section 138 recovery notice aaya hai. Foran guidance chahiye.",
    about=ito("137", "138", "138A", "139", "140"),
    body=f"""
{NOTICES("n138")}

<h2 id="what">What Section 138 Says</h2>
<p>Section 138(1): "For the purpose of recovering any tax due by a taxpayer, the Commissioner may serve upon the taxpayer a notice in the prescribed form requiring him to pay the said amount within such time as may be specified in the notice." Two words matter. "Tax due" means tax that has already become payable, usually under a demand notice under {a(B["n137"], "section 137(2)")} whose thirty days have expired. "Such time as may be specified" means there is no fixed statutory period: the notice itself sets the date, and it can be short.</p>
<p>Section 138 was rewritten by the Finance Act 2002. Before that, tax was "a debt due to the Federal Government" to be sued for in court. Today the Commissioner does not need to go to court: the Ordinance gives the Commissioner a court's recovery powers directly.</p>

<h2 id="modes">What FBR Can Do If the Notice Is Not Paid</h2>
<p>If the amount is not paid within the time in the notice, or any further time the Commissioner allows, section 138(2) lets the Commissioner recover it by one or more of these modes:</p>
{table(["Clause", "Mode of recovery"], [
    ["138(2)(a)", "Attachment and sale of any movable or immovable property of the taxpayer"],
    ["138(2)(b)", "Appointment of a receiver for the management of the taxpayer's movable or immovable property"],
    ["138(2)(c)", "Arrest of the taxpayer and detention in prison for a period not exceeding six months"],
    ["138(2)(d)", "The modes in clauses (a), (ca) and (d) of section 48(1) of the Sales Tax Act 1990 (added by the Finance Act 2020)"],
])}
<p>Section 138(3) gives the Commissioner, for these purposes, the same powers as a civil court has under the Code of Civil Procedure 1908 for recovering an amount due under a decree. Section 138(4) lets the Board make rules on the procedure. Separately, section 138A lets the Commissioner send a certificate of the tax due to the District Officer (Revenue) of the district where you live, do business or own property, who then recovers it "as it were an arrear of land revenue," again with civil court powers.</p>
<p>Recovery from third parties is a different tool: under {a(B["n140"], "section 140")} the Commissioner can order your bank, customers or anyone holding money for you to pay it to FBR. In practice section 140 is used first, because it is quick; section 138 follows when bank balances do not cover the demand.</p>

<h2 id="3a">The 2025 Rule for Large Confirmed Demands</h2>
<p>The Finance Act 2025 inserted section 138(3A). Notwithstanding any other law, rule, decision or judgment, tax becomes <strong>immediately payable</strong> where all three conditions are met: the case has been decided in favour of the department at three appellate forums including the High Court; recovery is limited to the <strong>lowest</strong> amount confirmed by any of those forums; and the tax payable exceeds <strong>Rs 200 million</strong>. The same text appears in section 140(6A). For almost all individuals and small businesses this does not apply, but it explains why large corporate cases now see recovery while a further petition is pending.</p>

<h2 id="respond">How to Respond to a Section 138 Notice</h2>
<ol>
<li><strong>Find the chain.</strong> Ask for, or download from IRIS, the order that created the tax and the section 137(2) demand. Check the service dates and the amount.</li>
<li><strong>Reconcile payments.</strong> Withholding certificates, advance tax and earlier CPRs are often not linked to the demand. Show each one with its CPR number.</li>
<li><strong>If the tax is due and you can pay,</strong> pay against the demand and file proof on IRIS before the date in the notice.</li>
<li><strong>If you cannot pay at once,</strong> apply under section 137(4) for time or instalments, with reasons and a first payment. The Commissioner can allow "further time" under section 138(2).</li>
<li><strong>If an appeal is pending,</strong> pay 10% of the tax under the appealed order to use the section 140 protection, and apply to the Commissioner (Appeals) for a stay under section 128(1A) where recovery would cause undue hardship.</li>
<li><strong>If no appeal was filed and the time has passed,</strong> consider an application under section 127(6) to admit a late appeal; it succeeds only if sufficient cause prevented filing in time.</li>
</ol>

<h2 id="directors">Private Companies, AOPs and Personal Liability</h2>
<p>Section 139 extends recovery beyond the taxpayer. Where tax payable by a private company (including one wound up or in liquidation) for a tax year cannot be recovered from the company, every person who was at any time in that year a <strong>director other than an employed director</strong>, or a <strong>shareholder owning not less than ten per cent</strong> of the paid-up capital, is jointly and severally liable. A director or shareholder who pays can recover from the company or from the others. For an association of persons, members are jointly and severally liable for tax the AOP cannot pay (section 139(5)), and the AOP is liable for a member's tax on the member's share (section 139(4)). Section 139(7) applies the Ordinance to these amounts as if they were tax due under an assessment order, so a section 138 notice can follow.</p>

<h2 id="example">Worked Example</h2>
<p>A Karachi trading company's appeal is dismissed by the Commissioner (Appeals) and the confirmed demand of Rs 1,200,000 is not paid. FBR first sends a section 140 notice to the company's bank, which recovers Rs 300,000 from the account. A section 138 notice follows for the balance of Rs 900,000, payable within fifteen days. The directors respond within a week: they reconcile two withholding certificates worth Rs 150,000 that FBR had not credited, pay Rs 250,000, and apply for the remaining Rs 500,000 in three monthly instalments under section 137(4). The officer allows it. No attachment of the company's stock follows, and the directors avoid personal exposure under section 139.</p>

<h2 id="dont">What Not to Do</h2>
<ul>
<li>Do not move or sell assets after receiving the notice in the hope of avoiding attachment; the Commissioner has civil court powers and the transaction can be examined.</li>
<li>Do not rely on a pending High Court petition alone if the demand is confirmed and large; section 138(3A) may make it payable now.</li>
<li>Do not ignore a short deadline because it seems unreasonable: ask in writing for further time before it passes.</li>
</ul>
""",
    faqs=[
        ("What is a section 138 notice from FBR?",
         "A notice in the prescribed form requiring a taxpayer to pay tax already due within the time stated, after which the Commissioner may start recovery action."),
        ("Can FBR arrest someone for unpaid tax?",
         "Section 138(2)(c) allows arrest and detention in prison for a period not exceeding six months if the amount in the notice is not paid."),
        ("Can FBR sell my property for unpaid tax?",
         "Yes. Section 138(2)(a) allows attachment and sale of movable or immovable property, and section 138A allows recovery as arrears of land revenue through the District Officer (Revenue)."),
        ("How much time does a 138 notice give?",
         "The time specified in the notice itself; the law sets no fixed period. The Commissioner may allow further time."),
        ("Are directors liable for a company's tax?",
         "For a private company, yes: under section 139 non-employed directors and shareholders with 10% or more of paid-up capital are jointly and severally liable for tax the company cannot pay."),
        ("Can I still pay in instalments at this stage?",
         "You can apply under section 137(4) with good cause; the Commissioner may allow instalments or more time, but default surcharge continues."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(B["n137"], "Section 137(2) demand notice"), (B["n140"], "Section 140 bank attachment"), (X["appeal"], "Income tax appeal"), (X["s205"], "Default surcharge")],
)
