"""Posts 1-2: notice to a non-filer under s.114(4); notice of an incomplete return under s.120(3)."""
from bd_common import *

# 1 ---------------------------------------------------------------- s.114(4)
N114 = post(
    slug=SL["n114"],
    title="FBR Notice 114(4): Reply Guide for Non-Filers (2026)",
    h1="FBR Notice Under Section 114(4): What It Means for a Non-Filer and How to Reply Within 30 Days",
    crumb="Section 114(4) Notice",
    description="An FBR notice under s.114(4) asks a non-filer to file the missing return within 30 days. Who gets it, how many years FBR can ask for, and how to reply.",
    keywords="fbr notice 114(4), 114 4 notice reply, fbr notice for non filer, section 114(4) income tax ordinance, notice to file return fbr, non filer notice pakistan",
    read="13 min read",
    banner="A section 114(4) notice gives you 30 days from the date it is served. Missing it lets FBR assess your income on its own estimate.",
    tldr=("A notice under section 114(4) of the Income Tax Ordinance is FBR's order to file a return that, in the Commissioner's opinion, "
          "you were required to file and did not. You get thirty days from service, or the longer or shorter period the notice states or the "
          "Commissioner allows. It can cover one or more of the last five completed tax years, the last ten if you missed any of those five, and "
          "with no time limit where the Commissioner records that you have foreign income or foreign assets. If you file, the matter usually ends "
          "with the return. If you ignore it, section 121(1)(ab) lets the Commissioner make a best judgment assessment of your income and tax."),
    lead=("Most people who receive a 114(4) notice are not tax evaders. They bought a car above 1000cc, registered for an NTN years ago, joined a "
          "chamber or bar council, or simply earned above the exempt amount and never filed. FBR's systems match those records against the returns "
          "on IRIS and issue the notice. This guide explains what the notice is legally, how to check whether you really had to file, how far back "
          "it can reach, and the reply that closes it with the least cost."),
    answers={
        "what": "A written order from the Commissioner to file a return for a year in which, in the Commissioner's opinion, you had to file but did not.",
        "who": "Anyone section 114(1) or 114(1A) obliges to file: taxable income above the exempt amount, an NTN, a car above 1000cc, large property and more.",
        "years": "Up to the last five completed tax years; ten if you missed any of those five; no limit where foreign income or assets are recorded.",
        "deadline": "Thirty days from the date the notice is served, unless the notice or the Commissioner sets a longer or shorter period.",
        "ignore": "The Commissioner may assess your income on available information under section 121, and late filing penalties and ATL loss follow.",
    },
    svc=svc("Reply to Your 114(4) Notice With Us",
            "We read the notice, check each year it names against section 114(1), and either file the returns or answer with the reason no return was due.",
            ["Year-by-year check of whether a return was legally required, clause by clause",
             "Returns and wealth statements prepared for the years the notice names",
             "Written reply on IRIS within the 30-day window, or a request for more time with reasons",
             "ATL inclusion route explained: surcharge or the individual undertaking under section 182A(3)",
             "Follow-up if FBR issues a further notice or a best judgment order"],
            ["A rushed return with a wrong wealth figure can trigger a later section 111 or 122 enquiry",
             "Replying 'not required' without the clause analysis rarely closes the notice",
             "Letting the 30 days pass opens the door to a best judgment assessment"],
            "Received a 114(4) notice for one or more years?", "Reply to my 114(4) notice"),
    cta_p="Send a photo or PDF of the notice and your CNIC; we tell you which years need a return and what it will cost.",
    wa_text="Assalam o Alaikum, mujhe FBR ka section 114(4) notice aaya hai (non-filer). Notice bhej raha hoon, reply karwana hai.",
    about=ito("114", "121", "182A"),
    body=f"""
{NOTICES("n114")}

<h2 id="what">What a Section 114(4) Notice Is</h2>
<p>Section 114 of the Income Tax Ordinance 2001 lists who must file a return of income. Sub-section (4) is the enforcement tool. It lets the Commissioner Inland Revenue, by notice in writing, require <em>any person who, in the Commissioner's opinion, is required to file a return</em> for a tax year but has failed to do so, to furnish that return. The notice is not an assessment and does not, by itself, say that you owe tax. It says one thing: FBR believes you should have filed for the named year, and you have not.</p>
<p>The notice arrives on IRIS, by e-mail or post, and names the tax year or years, the date of issue and the deadline. Because it rests on the Commissioner's <em>opinion</em>, you have two legitimate replies: file the return, or show that section 114 did not require one. Both are answers; silence is not.</p>
<p>It is different from a {a(X["s114"], "section 114(1) notice")}, which usually reminds a person already in the system of a general filing duty, and from a notice under section 114(3), which asks for a return for a period of less than twelve months, for example when a person has died, gone into liquidation or is about to leave Pakistan permanently.</p>

<h2 id="who">Who Section 114 Requires to File</h2>
<p>Before replying, check the year named in the notice against the list in section 114(1). For individuals the most common reasons are:</p>
{table(["Clause", "Who must file for the tax year", "Typical trigger for a notice"], [
    ["114(1)(ab)", "Any person (other than a company) whose taxable income exceeds the amount not chargeable to tax", "Salary or business income above the exempt slab"],
    ["114(1)(ae)", "Every person whose income is subject to final taxation", "Final-tax income such as certain prizes or dividends"],
    ["114(1)(b)(i)", "Anyone charged to tax in either of the two preceding tax years", "A past assessment or withholding record"],
    ["114(1)(b)(iii)-(v)", "Owners of immovable property with a land area of 500 square yards or more, of a flat in the specified municipal, cantonment or ICT areas, or of a flat of 2,000 sq ft or more in a rating area", "Property registration data"],
    ["114(1)(b)(vi)", "Owners of a motor vehicle above 1000cc", "Excise and motor registration data"],
    ["114(1)(b)(vii)", "Anyone who has obtained a National Tax Number", "An NTN registered years ago and never used"],
    ["114(1)(b)(viii)", "Holders of a commercial or industrial electricity connection with an annual bill above Rs 500,000", "Utility data"],
    ["114(1)(b)(ix)", "Residents registered with a chamber, trade or market body, or a professional body such as PEC, PMDC, a bar council, ICAP or ICMAP", "Membership lists"],
    ["114(1)(b)(x)", "Resident individuals who must file a foreign income and assets statement under section 116A", "Foreign assets reported by other channels"],
    ["114(1A)", "Individuals with business income above Rs 300,000 and up to Rs 400,000", "Small traders and shopkeepers"],
])}
<p>Companies and non-profit organisations must always file (clauses (a) and (ac)). The point that surprises most people is clause (b)(vii): once you obtain an NTN, a return is due every year, even a nil return. The second surprise is the vehicle clause: owning a car above 1000cc is enough, whatever your income.</p>

<h2 id="years">How Many Years the Notice Can Cover</h2>
<p>Section 114(5) sets the reach. A 114(4) notice may be issued for one or more of the <strong>last five completed tax years</strong>. Two provisos extend it:</p>
<ul>
<li>If you did not file for <em>any</em> of the last five completed years, the notice may cover one or more of the <strong>last ten</strong> completed tax years (added by the Finance Act 2016).</li>
<li>The time limit does <strong>not apply at all</strong> where the Commissioner is satisfied, for reasons recorded in writing, that a person who failed to file has <strong>foreign income or foreign assets</strong> (added by the Finance Act 2021).</li>
</ul>
<p>So a notice in December 2026 naming tax years 2022 to 2026 is within the normal limit; one naming tax year 2017 is valid only if none of the last five years was filed or foreign income or assets are on record. If a year is outside these limits, say so in the reply and quote section 114(5).</p>

<h2 id="deadline">The 30-Day Deadline, and Getting More Time</h2>
<p>The return is due <strong>within thirty days from the date of service</strong> of the notice, "or such longer or shorter period as may be specified in such notice or as the Commissioner may allow." Two practical consequences follow. First, count from service, not from the date printed at the top; keep the e-mail or envelope that shows when it reached you. Second, if thirty days is not enough because records are with a bank, an employer or a former partner, apply in writing on IRIS before the deadline, give the reason and propose a date. An extension is the Commissioner's discretion, so ask early and ask once with a realistic date.</p>

<h2 id="reply">Three Situations, Three Replies</h2>
<h3>1. You had to file and did not</h3>
<p>File the return for each year named, with the wealth statement and any foreign income and assets statement the law requires, then reply on IRIS with the acknowledgement numbers. This is the only reply that fully closes the notice. Tax shown as payable in the return must be paid with it.</p>
<h3>2. You were not required to file</h3>
<p>Reply in writing, year by year, showing why no clause of section 114(1) applied: income below the exempt amount, no NTN in that year, no vehicle above 1000cc, no qualifying property. Attach evidence such as a salary certificate, bank statements, or the vehicle transfer letter. Many taxpayers in this position still choose to file a return, because a filed return also puts them on the Active Taxpayers List; that is a choice, not a legal duty.</p>
<h3>3. You already filed</h3>
<p>FBR's records are sometimes behind. Reply with the return acknowledgement, the date of filing and the CPR of any tax paid, and ask that the notice be filed as complied with.</p>

<h2 id="complete">What a Complete Return Must Contain</h2>
<p>A return filed in answer to the notice has to meet section 114(2), or it can be treated as incomplete under {a(B["n120"], "section 120(3)")}. It must be in the prescribed form with the required annexures, fully state the particulars the form asks for (including a declaration of records kept), be signed by the individual or the representative, carry evidence of payment of the tax due, and be accompanied by the {a(X["ws"], "wealth statement")} under section 116 and, where required, the foreign income and assets statement under section 116A. Section 114(2A) requires electronic filing on IRIS.</p>
<p>The wealth statement matters most. A return filed late for several years at once must reconcile: assets at the end of one year are the opening position of the next. A jump in wealth that the declared income cannot explain is exactly what section 111 looks for later.</p>

<h2 id="ignore">What Happens If You Ignore the Notice</h2>
<ul>
<li><strong>Best judgment assessment.</strong> Section 121(1)(ab) allows the Commissioner, when a person fails to furnish a return in response to a notice under section 114(3) or (4), to assess taxable income and tax "based on any available information or material and to the best of his judgement." That estimate is usually built from the very data that triggered the notice.</li>
<li><strong>Late filing penalty.</strong> A return filed after its due date attracts the section 182 penalty; our {a(X["late"], "late filing penalty guide")} explains the current formula and the reduced rates for filing within one, two or three months of the due date.</li>
<li><strong>No place on the ATL.</strong> Under section 182A, a return filed after the due date does not put you on the Active Taxpayers List for that year unless you pay the {a(X["atl"], "ATL surcharge")} of Rs 25,000 (individual), Rs 50,000 (AOP) or Rs 100,000 (company); an individual may instead give the section 182A(3) undertaking not to acquire property for six months.</li>
</ul>
<p>A best judgment order is appealable to the Commissioner (Appeals) under section 127, within thirty days of service of the demand notice, but an appeal is slower and costlier than a timely return.</p>

<h2 id="example">Worked Example</h2>
<p>Bilal, a Lahore shop owner, registered for an NTN in 2019 to open a business account, then never filed. In 2026 he bought a 1300cc car. In November 2026 he receives a 114(4) notice naming tax years 2022 to 2026. Clause (b)(vii) applied in every one of those years because he held an NTN, and clause (b)(vi) also applies once the car is in his name. His reply: five returns with business income from his bank records, five wealth statements that reconcile from year to year, the tax due paid, and a short covering letter on IRIS listing the acknowledgements. Because he filed every named year within the thirty days, there is nothing left for a best judgment assessment. For ATL inclusion he decides between the Rs 25,000 surcharge and the property undertaking.</p>

<h2 id="checklist">Reply Checklist</h2>
<ol>
<li>Note the date of service and the deadline; diarise day 25 as your own cut-off.</li>
<li>List each tax year named and test it against section 114(1), 114(1A) and the time limits in 114(5).</li>
<li>Collect bank statements, salary certificates, property and vehicle documents for those years.</li>
<li>Prepare the returns and reconciled wealth statements, or the written "not required" explanation.</li>
<li>File, pay, and upload the reply with acknowledgements on IRIS; keep copies of everything.</li>
</ol>
""",
    faqs=[
        ("What is a 114(4) notice from FBR?",
         "A written notice under section 114(4) of the Income Tax Ordinance requiring a person who, in the Commissioner's opinion, had to file a return for a tax year but did not, to file it within thirty days of service."),
        ("How many days do I have to reply to a 114(4) notice?",
         "Thirty days from the date the notice is served, or any longer or shorter period stated in the notice or allowed by the Commissioner."),
        ("Can FBR ask for returns older than five years?",
         "Yes, in two cases under section 114(5): up to ten years if no return was filed for any of the last five years, and with no limit where the Commissioner records that you have foreign income or foreign assets."),
        ("I have an NTN but no income. Must I reply?",
         "Yes. Section 114(1)(b)(vii) requires anyone who has obtained an NTN to file, so a return (a nil return if that is the truth) is the cleanest answer."),
        ("What if I was not required to file for that year?",
         "Reply in writing for each year, showing why no clause of section 114(1) or 114(1A) applied, with supporting documents."),
        ("What happens if I ignore the notice?",
         "Section 121(1)(ab) lets the Commissioner make a best judgment assessment of your income and tax, and late filing consequences under sections 182 and 182A follow."),
        ("Will filing late put me on the Active Taxpayers List?",
         "Only after paying the section 182A surcharge (Rs 25,000 for an individual) or, for an individual, giving the six-month property undertaking under section 182A(3)."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL],
    related=[(B["n120"], "Section 120(3) incomplete return"), (X["s114"], "Section 114(1) notice"), (X["late"], "Late filing penalty"), (X["atl"], "ATL surcharge")],
)

# 2 ---------------------------------------------------------------- s.120(3)
N120 = post(
    slug=SL["n120"],
    title="FBR Notice 120(3): Incomplete Return, How to Fix It",
    h1="FBR Notice Under Section 120(3): Your Return Is Incomplete. What FBR Wants and How to Stop It Becoming Invalid",
    crumb="Section 120(3) Incomplete Return",
    description="A s.120(3) notice says your return is incomplete. Miss its date and s.120(4) treats the return as never filed. What it covers and how to reply.",
    keywords="fbr notice 120(3), notice 120 3 incomplete return, section 120(3) income tax ordinance, invalid return fbr, incomplete return notice iris, section 120(4)",
    read="12 min read",
    banner="If you do not fully comply with a 120(3) notice by its date, the law treats your return as if it had never been filed.",
    tldr=("Under section 120(3), when a return is not complete, the Commissioner must issue a notice listing the deficiencies and the information, "
          "particulars, statements or documents to be provided by a stated date. The notice cannot be about the amount of tax on the declared income "
          "or a short payment. If you fully comply by the date, section 120(5) treats the return as complete on the day you first filed it. If you do "
          "not, section 120(4) treats it as an invalid return, as if it had not been furnished. Under section 120(6) no such notice can be issued "
          "after 180 days from the end of the financial year in which the return was filed."),
    lead=("A return can be filed on time, with tax paid, and still be legally incomplete: a missing wealth statement, a blank required field, an "
          "unsigned or unverified submission, or a missing annexure. Section 120 deals with this before any audit or amendment begins. The notice is "
          "short and technical, which is why it is often ignored, and that is the costly mistake: an invalid return means you are back to being a "
          "non-filer for that year."),
    answers={
        "what": "A notice listing the deficiencies in a filed return and the documents or particulars to supply by a set date.",
        "complete": "One that meets section 114(2): prescribed form and annexures, all particulars, signature, proof of tax paid, wealth statement and any 116A statement.",
        "not": "Wrong tax on the declared income and short payment of tax are excluded; those are handled under other provisions.",
        "consequence": "Full compliance by the date makes the return complete from day one (s.120(5)); anything less makes it invalid (s.120(4)).",
        "time": "Not after 180 days from the end of the financial year in which the return was furnished (s.120(6)).",
    },
    svc=svc("Fix the Deficiencies Before the Date",
            "We read the deficiency list line by line, prepare what is missing, and submit a complete response on IRIS so the original filing date is saved.",
            ["Line-by-line reading of the 120(3) deficiency list",
             "Missing wealth statement, reconciliation or 116A statement prepared",
             "Annexures and particulars completed and reconciled with the return",
             "Response filed on IRIS before the date, with a covering letter",
             "Check of the 180-day limit in section 120(6) before anything is filed"],
            ["Partial compliance still leaves the return invalid under section 120(4)",
             "An invalid return can cost your ATL place and lead to a 114(4) or best judgment process",
             "Fixing the deficiency by a revised return instead may need the Commissioner's approval under section 114(6)"],
            "Got a notice saying your return is incomplete?", "Fix my incomplete return"),
    cta_p="Send the 120(3) notice and your filed return; we tell you exactly what is missing and the fee.",
    wa_text="Assalam o Alaikum, FBR ne section 120(3) notice bheja hai ke meri return incomplete hai. Reply karwana hai.",
    about=ito("114(2)", "120"),
    body=f"""
{NOTICES("n120")}

<h2 id="what">What a Section 120(3) Notice Says</h2>
<p>Section 120(1) is the engine of self-assessment: when a taxpayer files a <em>complete</em> return, the Commissioner is taken to have made an assessment, and the return is treated as the assessment order. Everything depends on the word "complete." Section 120(3) is the check. Where the return furnished is not complete, the Commissioner <strong>shall</strong> issue a notice informing the taxpayer of the deficiencies and directing him to provide the information, particulars, statement or documents by the date specified.</p>
<p>The notice usually lists items such as: wealth statement not filed, reconciliation of wealth not filed, a required schedule blank, a statement under section 116A missing, or proof of tax payment absent. It gives one date. There is no thirty-day rule written into section 120(3); the date is whatever the notice states, so read it first.</p>

<h2 id="complete">When Is a Return "Complete"?</h2>
<p>Section 120(2) answers this directly: a return is complete if it is in accordance with section 114(2). That sub-section requires a return to:</p>
<ol>
<li>be in the prescribed form, with the annexures, statements or documents prescribed;</li>
<li>fully state all the relevant particulars or information the form specifies, including a declaration of the records kept;</li>
<li>be signed by the individual or by the representative where section 172 applies;</li>
<li>be accompanied by evidence of payment of the tax due as per the return;</li>
<li>be accompanied by the wealth statement required under section 116; and</li>
<li>be accompanied by the foreign income and assets statement where section 116A requires one.</li>
</ol>
<p>Section 114(2A) adds that the return is filed electronically on IRIS. If any of these is missing, the return is incomplete, however accurate the income figures are.</p>

<h2 id="common">Common Deficiencies and the Fix for Each</h2>
{table(["Deficiency named in the notice", "Which requirement of s.114(2)", "What to submit"], [
    ["Wealth statement not filed", "Clause (e), section 116", "Wealth statement for the year, matching the return"],
    ["Wealth reconciliation missing", "Clause (e), section 116(1)(e)", "Reconciliation of opening wealth, income, expenses and closing wealth"],
    ["Foreign income and assets statement missing", "Clause (f), section 116A", "The 116A statement, where you are a resident individual it applies to"],
    ["No evidence of tax paid", "Clause (d)", "CPR of the tax paid with the return, or withholding certificates"],
    ["Schedule or field left blank", "Clause (b)", "The missing particulars, stated fully"],
    ["Return not verified or signed", "Clause (c)", "Verification by the individual or the section 172 representative"],
])}
<p>Business individuals should expect one more item: the form asks for a declaration of the records kept, and the trading, profit and loss and balance sheet figures the form requires. An incomplete business schedule is the most frequent reason a sole proprietor's return is flagged.</p>

<h2 id="not">What the Notice Cannot Be About</h2>
<p>Section 120(3) excludes two things from its scope: "incorrect amount of tax payable on taxable income, as specified in the return," and "short payment of tax payable." A wrong rate or arithmetic is for the automated adjustment process in section 120(2A) and, beyond that, for amendment under section 122. A short payment is a recovery matter under sections 137 and 138. If a 120(3) notice in substance challenges your tax figure rather than a missing item, point this out in your reply and quote the exclusion.</p>

<h2 id="consequence">Comply Fully, or the Return Becomes Invalid</h2>
{table(["Your response by the date in the notice", "Legal result", "Section"], [
    ["Every deficiency supplied", "Return treated as complete on the day it was originally furnished; deemed assessment applies", "120(5)"],
    ["Some items supplied, others not", "Return treated as an invalid return, as if it had not been furnished", "120(4)"],
    ["No response", "Return treated as an invalid return, as if it had not been furnished", "120(4)"],
])}
<p>The words "fully comply" in section 120(4) are strict. Supplying the wealth statement but not the reconciliation, when both were listed, is not full compliance. And "as if it had not been furnished" has real consequences: for that year you are a non-filer again. That can mean losing your place on the {a(X["active"], "Active Taxpayers List")}, being issued a {a(B["n114"], "section 114(4) notice")} to file, and, if that too is missed, a best judgment assessment under section 121.</p>
<p>The flip side is the strongest reason to reply on time. Section 120(5) treats a fully compliant return as complete <em>on the day it was furnished</em>. If you originally filed before the due date, the return keeps that date: no late filing penalty and no ATL surcharge for that year.</p>

<h2 id="time">The 180-Day Limit</h2>
<p>Section 120(6) stops FBR from raising completeness questions indefinitely: no notice under section 120(3) can be issued after the expiry of <strong>180 days from the end of the financial year in which the return was furnished</strong>, and section 120(1) then applies. Example: a return for tax year 2026 filed on 25 October 2026 was furnished in the financial year ending 30 June 2027; a 120(3) notice for it can be issued until 27 December 2027. A notice issued after that date is out of time, and that is a complete answer in itself.</p>

<h2 id="reply">How to Reply, Step by Step</h2>
<ol>
<li><strong>Read the deficiency list against section 114(2).</strong> Mark each item: genuinely missing, already filed, or outside section 120(3).</li>
<li><strong>Check the dates.</strong> Confirm the notice was issued within the 180-day limit and note the compliance date.</li>
<li><strong>Prepare what is missing.</strong> Usually the {a(X["ws"], "wealth statement")} and its reconciliation; sometimes the 116A statement, the signature verification or a schedule.</li>
<li><strong>Reconcile before you upload.</strong> The wealth statement must agree with the income in the return already filed. A new document that contradicts the return invites a later enquiry.</li>
<li><strong>Submit on IRIS against the notice</strong> with a covering letter listing each deficiency and where it has been supplied, and keep the acknowledgement.</li>
<li><strong>If the date is too close,</strong> ask in writing before it passes for a short extension, explaining what is outstanding and why.</li>
</ol>

<h2 id="revise">Reply or Revised Return?</h2>
<p>Some taxpayers try to cure a deficiency by filing a revised return. Under section 114(6) a revised return now needs, among other conditions, revised accounts where relevant, written reasons signed by the taxpayer and the Commissioner's written approval (clause (ba)). That is slower than a direct response to the notice, and the clock in your 120(3) notice keeps running. Answer the notice first; revise only if the original return itself contains an omission or wrong statement that needs correcting.</p>

<h2 id="example">Worked Example</h2>
<p>Sana, a salaried manager in Islamabad, filed her tax year 2026 return on 20 October 2026, paid all tax through her employer, but did not complete the wealth reconciliation. In January 2027 she receives a 120(3) notice listing "wealth statement reconciliation not filed," with a compliance date fifteen days away. She prepares the reconciliation from her bank statements, checks that the closing wealth matches the assets declared, and submits it on IRIS against the notice within ten days. Under section 120(5) her return is complete as of 20 October 2026, so she remains a timely filer for tax year 2026 and stays on the ATL. Had she ignored the notice, section 120(4) would have treated her as never having filed.</p>
""",
    faqs=[
        ("What is a section 120(3) notice?",
         "A notice from the Commissioner that your filed return is incomplete, listing the deficiencies and the information, particulars, statements or documents to provide by a stated date."),
        ("What happens if I do not reply to a 120(3) notice?",
         "Under section 120(4) the return is treated as an invalid return, as if it had not been furnished, so you are treated as a non-filer for that year."),
        ("If I reply on time, is my return late?",
         "No. Section 120(5) treats a return as complete on the day it was originally furnished when the notice is fully complied with by the due date."),
        ("Can a 120(3) notice question my tax calculation?",
         "No. Section 120(3) excludes an incorrect amount of tax on the declared taxable income and short payment of tax; those are dealt with under other provisions."),
        ("Is there a time limit for issuing a 120(3) notice?",
         "Yes. Section 120(6) bars a notice after 180 days from the end of the financial year in which the return was furnished."),
        ("What makes a return complete?",
         "Meeting section 114(2): prescribed form and annexures, all particulars, signature, evidence of tax paid, the wealth statement under section 116 and, where required, the section 116A statement."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(B["n114"], "Section 114(4) non-filer notice"), (X["ws"], "Wealth statement filing"), (X["active"], "Become an active filer"), (X["types"], "Types of FBR notices")],
)
