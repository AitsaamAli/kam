"""Posts 7-8: the hearing notice before a penalty under s.182(2); wealth statements for overseas and non-resident Pakistanis."""
from bd_common import *

# 7 ---------------------------------------------------------------- s.182(2)
N182 = post(
    slug=SL["n182"],
    title="FBR Penalty Notice 182(2): Reply Format and Defences",
    h1="FBR Penalty Notice Under Section 182(2): Your Right to Be Heard, a Reply Format, and When to Pay Voluntarily",
    crumb="Section 182(2) Penalty Notice",
    description="No FBR penalty is payable without a written order after a hearing under s.182(2). How to reply to the notice, what defences work, and a reply format.",
    keywords="fbr notice 182(2), 182 2 notice reply format, section 182 penalty notice, fbr penalty show cause reply, section 182(2) income tax ordinance, fbr penalty hearing",
    read="12 min read",
    banner="A section 182 penalty needs a written order passed after you are heard. The notice before that order is your chance to stop it.",
    tldr=("Section 182(1) of the Income Tax Ordinance lists offences and their penalties in a Table. Section 182(2) adds the procedure: penalties must be "
          "applied consistently, and no penalty is payable unless the Commissioner, the Commissioner (Appeals) or the Appellate Tribunal passes a "
          "written order after giving the person an opportunity of being heard. The notice proposing a penalty is that opportunity. A taxpayer who "
          "admits the default may pay the penalty voluntarily (proviso). Mens rea need not be proved (Explanation, Finance Act 2021). If the tax a "
          "penalty depends on is reduced by any order, section 182(4) reduces the penalty accordingly."),
    lead=("Penalty notices are often the second notice in a case: a late return, an unanswered notice, an unfiled statement, or an addition to "
          "income leads to a proposal to impose a penalty under section 182. Because the amounts can be large, especially penalties linked to tax "
          "payable, the reply matters. This guide explains what section 182(2) guarantees, what it does not, and how to write a reply that keeps the "
          "penalty off the record or as small as the law allows."),
    answers={
        "what": "The notice proposing a penalty and giving you a hearing, which section 182(2) requires before any penalty becomes payable.",
        "rules": "A written order, after a hearing, applied consistently; voluntary payment allowed on admission; no need for FBR to prove intent.",
        "defend": "Show the offence did not occur, the wrong Table row or amount is used, the tax it depends on is wrong, or the default was put right.",
        "voluntary": "When the default is clear and the amount is right, paying voluntarily under the proviso can end the matter quickly.",
        "appeal": "A penalty order under section 182 is appealable to the Commissioner (Appeals) within thirty days of the demand notice.",
    },
    svc=svc("Answer the Penalty Notice Properly",
            "We identify the Table row behind the proposed penalty, recompute it, and file a written reply with evidence before the hearing date.",
            ["Identification of the offence and the Table row relied on",
             "Recomputation of the penalty, including any reduction in the Table row",
             "Written reply with documents and, where useful, representation at the hearing",
             "Advice on voluntary payment where the default is clear",
             "Appeal under section 127 if an order is passed"],
            ["Without a reply, the proposed penalty is usually confirmed as written",
             "FBR does not need to prove intent, so 'I did not mean to' is not a defence",
             "A penalty tied to tax payable rises with any addition to that tax"],
            "Received a notice proposing a section 182 penalty?", "Reply to my penalty notice"),
    cta_p="Send the penalty notice and the earlier order or notice it refers to; we tell you what can be argued and the fee.",
    wa_text="Assalam o Alaikum, FBR ne section 182 penalty ka notice bheja hai. Reply format aur guidance chahiye.",
    about=ito("127", "182"),
    body=f"""
{NOTICES("n182")}

<h2 id="what">What a Section 182(2) Notice Is</h2>
<p>Section 182(1) imposes penalties by a Table: column (2) lists the offence and column (3) the penalty. It covers, among other things, failure to furnish a return, a wealth statement or a withholding statement in time, failure to comply with notices, concealment of income, and failure to maintain records. Section 182(2) then governs how any of those penalties can be imposed:</p>
<blockquote style="border-left:3px solid #0D9488;margin:0 0 16px;padding:6px 14px;color:#334155">The penalties specified under sub-section (1) shall be applied in a consistent manner and no penalty shall be payable unless an order in writing is passed by the Commissioner, Commissioner (Appeals) or the Appellate Tribunal after providing an opportunity of being heard to the person concerned.</blockquote>
<p>The notice you receive proposes a penalty, names the offence and usually the amount, and fixes a date to explain. Until a written order is passed after that hearing, the penalty is not payable.</p>

<h2 id="rules">Four Rules in Section 182(2)-(4)</h2>
{table(["Rule", "What it means for you", "Provision"], [
    ["Consistency", "Like cases should get like penalties; a penalty far out of line with the Table can be challenged", "182(2)"],
    ["Written order after a hearing", "No penalty is payable on the notice alone", "182(2)"],
    ["Voluntary payment", "Where you admit the default you may pay the penalty yourself", "182(2), proviso"],
    ["No mens rea", "FBR does not have to prove you meant to default", "182(2), Explanation (Finance Act 2021)"],
    ["Penalty follows the tax", "If the tax a penalty is based on is reduced by any order, the penalty reduces accordingly", "182(4)"],
])}
<p>Section 182(3) adds that when the Commissioner (Appeals) or the Tribunal makes a penalty order, a copy is served on the Commissioner and recovery proceeds as if the Commissioner had made it.</p>

<h2 id="common">The Penalties Most Often Proposed</h2>
<p>Two rows cover most notices to individuals and small businesses. For a late return, row 1 now provides the higher of 0.1% of tax payable or Rs 1,000 for each day of default, with minimums and a cap; our {a(X["late"], "late filing penalty guide")} sets out the current text, including the reductions for filing within one, two or three months of the due date. For concealment of income, row 12 provides the higher of Rs 100,000 or the amount of tax sought to be evaded; this usually follows an addition under section 111 or an amendment under section 122. Our {a(X["pen"], "penalty overview")} lists the other common rows.</p>

<h2 id="defend">Defences That Hold Up</h2>
<ol>
<li><strong>The offence did not happen.</strong> The return or statement was filed in time (show the IRIS acknowledgement and date), or the notice was complied with.</li>
<li><strong>Wrong row or wrong amount.</strong> Check the Table row the notice relies on and recompute; penalties tied to "tax payable" are often computed on the wrong figure.</li>
<li><strong>The underlying tax is wrong.</strong> If you are appealing the assessment the penalty depends on, say so; under section 182(4) the penalty falls if the tax falls.</li>
<li><strong>Consistency.</strong> If the proposed amount departs from the Table or from how the same default is treated, point to section 182(2).</li>
<li><strong>Exemptions.</strong> Section 183 allows the Federal Government by notification, or the Board by order, to exempt persons from penalty and default surcharge in specified cases; check whether one applies to your year and default.</li>
</ol>
<p>What does not work: arguing that you did not intend to default. Since the Finance Act 2021 the Explanation to section 182(2) says establishing mens rea is not necessary.</p>

<h2 id="format">A Reply Format You Can Follow</h2>
<ol>
<li><strong>Heading:</strong> your name, NTN/CNIC, tax year, notice number and date, and "Reply to notice proposing penalty under section 182".</li>
<li><strong>Facts:</strong> a short, dated chronology: when the return, statement or reply was due and when it was filed or made.</li>
<li><strong>Legal position:</strong> the Table row cited, why it does or does not apply, and the correct computation if a penalty is due.</li>
<li><strong>Related proceedings:</strong> any appeal against the tax the penalty depends on, with the appeal number (section 182(4)).</li>
<li><strong>Request:</strong> that the proposed penalty be dropped, or reduced to the correct amount, and that you be heard in person if the officer does not accept the written reply.</li>
<li><strong>Annexures:</strong> IRIS acknowledgements, CPRs, earlier correspondence, appeal receipt.</li>
</ol>
<p>Keep it factual. File it on IRIS against the notice before the hearing date and keep the acknowledgement.</p>

<h2 id="voluntary">When Paying Voluntarily Makes Sense</h2>
<p>If the default is clear (for example, a return filed two months late) and the amount proposed is the correct one, the proviso to section 182(2) lets you admit the default and pay the penalty voluntarily. That ends the proceeding without a contested order and lets you focus on what matters next, such as getting back on the Active Taxpayers List through the {a(X["atl"], "section 182A surcharge")}. Before paying, recompute: under row 1 a late-filing penalty is reduced by 75%, 50% or 25% when the return is filed within one, two or three months after the due date or extended due date.</p>

<h2 id="appeal">If a Penalty Order Is Passed</h2>
<p>Section 127(1) lists orders under section 182 among appealable orders. Under section 127(5)(a), where the appeal relates to a penalty, it is filed within thirty days of service of the notice of demand for that penalty; see our {a(B["n137"], "demand notice guide")}. The fee under section 127(4) for a non-assessment appeal is Rs 1,000 for a person other than a company and Rs 5,000 for a company. Paying 10% of the penalty demand while the appeal is pending brings the section 140 protection against bank attachment.</p>

<h2 id="example">Worked Example</h2>
<p>An Islamabad doctor filed her tax year 2026 return on 20 November 2026, after the extended 31 October 2026 deadline. The notice proposes a late filing penalty computed without the reduction. Her reply shows the filing date, that the return was filed within one month after the extended due date, and recomputes the penalty with the 75% reduction in row 1, so a quarter of the full amount remains. She asks for the order to be passed at that amount and pays it voluntarily once the officer agrees. The proceeding closes with a correct, smaller penalty and no appeal.</p>
""",
    faqs=[
        ("What is a section 182(2) notice?",
         "The notice that gives a person an opportunity of being heard before a written order imposing a penalty under section 182 is passed."),
        ("Is a penalty payable as soon as the notice arrives?",
         "No. Section 182(2) says no penalty is payable unless a written order is passed by the Commissioner, Commissioner (Appeals) or Appellate Tribunal after a hearing."),
        ("Can I pay the penalty without contesting it?",
         "Yes. The proviso to section 182(2) allows a taxpayer who admits the default to pay the penalty voluntarily."),
        ("Does FBR have to prove I meant to default?",
         "No. The Explanation added by the Finance Act 2021 says establishing mens rea is not necessary for a penalty under section 182."),
        ("What if the tax behind the penalty is reduced in appeal?",
         "Section 182(4) reduces the penalty accordingly when the tax on which it is based is reduced by any order."),
        ("How long do I have to appeal a penalty order?",
         "Thirty days from service of the notice of demand for the penalty, under section 127(5)(a)."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["late"], "Late filing penalty"), (X["pen"], "FBR penalties overview"), (B["n161"], "Section 161(1A) notice"), (B["n114"], "Section 114(4) notice")],
)

# 8 ---------------------------------------------------------------- overseas wealth statement
OWS = post(
    slug=SL["ows"],
    title="Wealth Statement for Overseas Pakistanis: Is It Required?",
    h1="Wealth Statement for Overseas Pakistanis and Non-Residents: When Section 116 Requires One, and When It Does Not",
    crumb="Wealth Statement for Overseas Pakistanis",
    description="Section 116(2) requires a wealth statement only from resident individuals. What non-residents must file, when FBR can still ask, and the 116A rules.",
    keywords="wealth statement for overseas pakistanis, wealth statement non resident pakistan, do overseas pakistanis need wealth statement, section 116 non resident, foreign assets statement 116a, overseas pakistani fbr return",
    read="13 min read",
    banner="Your residence status for the tax year decides whether a wealth statement must go with your return. Check it before you file.",
    tldr=("Section 116(2) of the Income Tax Ordinance requires a wealth statement and wealth reconciliation with the return only from a resident "
          "taxpayer who is an individual. A non-resident individual who files a return is not caught by section 116(2), but section 116(1) still "
          "lets the Commissioner require any individual, resident or not, to file one by written notice. Residence is decided each tax year by "
          "section 82: 183 days in Pakistan, government posting abroad, or a citizen who is not in any other country for more than 182 days or is not "
          "a resident taxpayer of any other country. A resident individual with foreign income of US$10,000 or foreign assets of US$100,000 or more "
          "must also file the foreign income and assets statement under section 116A."),
    lead=("Overseas Pakistanis are told different things: that every filer needs a wealth statement, that non-residents never do, or that it is "
          "needed to buy property. The Ordinance is more precise than any of these. Whether you must file depends first on your residence status for "
          "the year, then on whether FBR has served a notice, and for residents with foreign wealth, on the section 116A thresholds. This guide works "
          "through each case with the text of the law."),
    answers={
        "rule": "Section 116(2) applies only to resident individuals filing a return; a non-resident's return does not automatically need one.",
        "status": "Section 82 decides each year: 183 days in Pakistan, a government posting abroad, or the citizen test in clause (d).",
        "notice": "Yes. Section 116(1) lets the Commissioner require any individual to file a wealth statement by written notice, whatever the residence.",
        "116a": "Resident individuals with foreign income of US$10,000 or more, or foreign assets of US$100,000 or more, in the tax year.",
        "choose": "Many non-residents file one voluntarily because it documents the source of Pakistani property and remittances for later years.",
    },
    svc=svc("Overseas Return and Wealth Statement, Done for You",
            "We decide your residence status for the year, file the return, and prepare the wealth statement where it is required or useful, entirely online.",
            ["Residence test under section 82 for the tax year, in writing",
             "Return for the year with remittances and Pakistani income correctly placed",
             "Wealth statement and reconciliation where section 116 requires one, or where you want the record",
             "Foreign income and assets statement under section 116A for residents above the thresholds",
             "Reply if FBR serves a section 116(1) notice"],
            ["Filing as a non-resident when clause (d) makes you resident leaves out a required statement",
             "An unexplained jump in Pakistani assets in a later year invites a section 111 enquiry",
             "Missing a section 116(1) notice can lead to a best judgment assessment"],
            "Overseas and unsure whether you need a wealth statement?", "Check my overseas filing",
            fee="Overseas Pakistani return Rs 6,000 and wealth statement Rs 2,000 (both published on our pricing page); fixed before work starts."),
    cta_p="Send your CNIC or NICOP, country of residence and days spent in Pakistan; we confirm your status and what to file.",
    wa_text="Assalam o Alaikum, main overseas Pakistani hoon. Kya mujhe wealth statement file karni hogi? Status check karwana hai.",
    category="Overseas Pakistanis", icon="🌍",
    about=ito("82", "114", "116", "116A"),
    body=f"""
<h2 id="rule">What Section 116 Actually Requires</h2>
<p>Section 116 of the Income Tax Ordinance has two ways in which a wealth statement becomes due:</p>
{table(["Route", "Who", "When", "Provision"], [
    ["Automatic, with the return", "Every <strong>resident</strong> taxpayer being an individual filing a return for the year", "Along with the return", "116(2)"],
    ["Automatic, for AOP members", "Every member of an association of persons", "With the AOP's return", "116(2), proviso"],
    ["On notice", "Any person being an individual, resident or non-resident", "By the date in the Commissioner's written notice", "116(1)"],
])}
<p>The wording of sub-section (2) is precise: "Every resident taxpayer being an individual filing a return of income for any tax year shall furnish a wealth statement and wealth reconciliation statement for that year along with such return." A non-resident individual who files a return is outside that sentence. Section 114(2)(e) is consistent with it: a return must be accompanied by a wealth statement "as required under section 116," not in every case.</p>

<h2 id="status">Step One: Your Residence Status for the Year</h2>
<p>Residence is tested afresh for each tax year (1 July to 30 June) under section 82. An individual is resident if any one of these applies:</p>
<ul>
<li><strong>82(a):</strong> present in Pakistan for 183 days or more in the tax year, counting all visits together;</li>
<li><strong>82(c):</strong> an employee or official of the Federal or a Provincial Government posted abroad in the tax year;</li>
<li><strong>82(d):</strong> a citizen of Pakistan who is not present in any other country for more than 182 days during the tax year, or who is not a resident taxpayer of any other country.</li>
</ul>
<p>Clause (d), added by the Finance Act 2022, is the one overseas Pakistanis miss. A citizen working in a country that has no personal income tax system may not be a "resident taxpayer" of that country; and someone who splits the year between several countries, spending no more than 182 days in any of them, is caught by the first limb. Either way the person is resident in Pakistan for that year, and section 116(2) then requires the wealth statement. Our {a(X["nonres"], "182-day rule guide")} works through the day count.</p>

<h2 id="notice">Step Two: Has FBR Served a Section 116(1) Notice?</h2>
<p>Section 116(1) is not limited to residents. The Commissioner "may, by notice in writing, require any person being an individual" to furnish a wealth statement on the date in the notice, giving particulars of:</p>
<ol type="a">
<li>the person's total assets, including foreign assets, and liabilities, including foreign liabilities, on the date or dates in the notice;</li>
<li>the same for the spouse, minor children and other dependents, with the 2024 Explanation that a spouse's assets are included only if the spouse is dependent;</li>
<li>assets, including foreign assets, transferred to any other person in the period, and the consideration;</li>
<li>total expenditures of the person and the family in the period; and</li>
<li>the reconciliation statement of wealth.</li>
</ol>
<p>So a non-resident who buys or sells property, receives a large transfer in Pakistan, or appears in FBR data may receive such a notice. If it is ignored, section 121(1)(c) allows a best judgment assessment for failure to furnish the statement required under section 116.</p>

<h2 id="116a">Step Three: Residents With Foreign Income or Assets</h2>
<p>Section 116A applies only to a <strong>resident</strong> individual who has foreign income of not less than <strong>US$10,000</strong> or foreign assets worth not less than <strong>US$100,000</strong>. Such a person furnishes a foreign income and assets statement giving, among other things, total foreign assets and liabilities on the last day of the tax year and foreign assets transferred during the year with the consideration. Section 114(1)(b)(x) also makes every resident individual who must file a 116A statement a person required to file a return. Someone who returns to Pakistan and becomes resident under section 82 should check these thresholds in the first resident year. Our {a(X["116a"], "116A guide")} covers corrections.</p>

<h2 id="cases">Four Common Situations</h2>
{table(["Your situation in the tax year", "Return?", "Wealth statement?"], [
    ["Non-resident, no Pakistani income, no FBR notice", "Only if a clause of section 114(1) applies, e.g. you hold an NTN", "Not required by s.116(2)"],
    ["Non-resident, Pakistani rent or profit, filing a return", "Yes, if a clause of section 114(1) applies", "Not required by s.116(2); due if a s.116(1) notice is served"],
    ["Citizen abroad who is resident under s.82(d)", "Yes, where section 114 applies", "Yes, under s.116(2); plus 116A if above the thresholds"],
    ["Returned to Pakistan, 183+ days in the year", "Yes, where section 114 applies", "Yes, under s.116(2); plus 116A if above the thresholds"],
])}

<h2 id="choose">Why Some Non-Residents File One Anyway</h2>
<p>The law does not require it, but a voluntary wealth statement can be useful. Under section 111(4), foreign remittances of up to Rs 5 million a tax year through normal banking channels, encashed into rupees by a scheduled bank and supported by the bank's certificate, are not questioned as unexplained income. A wealth statement that records the property bought with those remittances, year by year, is a ready answer if the source of a Pakistani asset is ever queried, for example after you become resident again. Once you start filing a wealth statement, keep it consistent: each year's closing wealth is the next year's opening position, and revision is limited by section 116(3). Our {a(X["ovprop"], "overseas property tax guide")} covers the taxes on buying and selling.</p>

<h2 id="family">Spouse and Children in Pakistan</h2>
<p>A family member who lives in Pakistan is assessed on their own status. A spouse resident in Pakistan who files a return files their own wealth statement under section 116(2). Where a resident files and the spouse is a dependent, the spouse's assets go in the filer's statement; under the 2024 Explanation to section 116(1)(b), a spouse's assets are included only if the spouse is dependent.</p>

<h2 id="example">Worked Example</h2>
<p>Usman works in Dubai and spent 240 days there and 60 days in Pakistan in tax year 2026. The UAE does not tax his salary. On the day count he is not resident under section 82(a); but section 82(d) treats a citizen as resident if he is not a resident taxpayer of any other country. If he cannot show that he is a resident taxpayer of the UAE, the cautious course is to treat himself as resident for the year: file a return, attach a wealth statement under section 116(2), and check whether his foreign income of over US$10,000 brings in the 116A statement. His brother in Riyadh, who is in a similar position, should take the same advice for the same reason. A cousin in Manchester, a UK taxpayer present there all year, is non-resident and, filing only for Pakistani rent, needs no wealth statement unless FBR serves a section 116(1) notice.</p>
""",
    faqs=[
        ("Do overseas Pakistanis have to file a wealth statement?",
         "Only if they are resident for the tax year under section 82, or if the Commissioner serves a notice under section 116(1). Section 116(2) applies to resident individuals filing a return."),
        ("Can FBR ask a non-resident for a wealth statement?",
         "Yes. Section 116(1) lets the Commissioner require any individual, by written notice, to furnish a wealth statement by a stated date."),
        ("Can a Pakistani living abroad still be resident?",
         "Yes. Under section 82(d) a citizen who is not present in any other country for more than 182 days in the tax year, or is not a resident taxpayer of any other country, is resident."),
        ("What is the 116A foreign income and assets statement?",
         "A statement required from resident individuals with foreign income of at least US$10,000 or foreign assets of at least US$100,000, listing foreign assets, liabilities and transfers."),
        ("Must a non-resident attach a wealth statement to the return?",
         "Not under section 116(2). Section 114(2)(e) requires the wealth statement only as required under section 116."),
        ("Are my spouse's assets included?",
         "Only if the spouse is dependent, according to the Explanation added to section 116(1)(b) by the Finance Act 2024."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["ovret"], "Overseas Pakistani tax return"), (X["nonres"], "182-day residence rule"), (X["116a"], "Foreign assets statement"), (X["wsguide"], "Wealth statement guide")],
)
