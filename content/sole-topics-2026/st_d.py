from st_common import *  # noqa: F401,F403
from st_common import a, table, post, svc, ito, law, X, ITO, S_ITO, S_IRIS, S_ATL, S_PRA_A, S_KP, S_SRB, FEE_RET

# ───────────────────────────── 13. PASSING THE BUSINESS TO CHILDREN ─────────────────────────────
HEIRS = post(
    slug="sole-proprietor-transfer-business-to-children-pakistan",
    title="Passing a Sole Proprietorship to Your Children: Tax Rules",
    h1="Passing Your Sole Proprietorship to Your Children in Pakistan: Gift, Death and the Tax Rules in Sections 75, 79 and 87",
    crumb="Passing the Business On",
    description="Gifting business assets to a child or leaving them on death: no gain under section 79, the child takes your cost, and the heir's duties under s.87.",
    keywords="transfer sole proprietorship to son pakistan, gift business assets relative tax, section 79 non recognition, death of sole proprietor tax, legal heirs business fbr, section 87 legal representative",
    read="11 min read",
    banner="A family business usually outlives its founder. The tax law has specific rules for handing it over, during life or after.",
    tldr=("A sole proprietorship cannot be transferred as a unit; its assets pass one by one. Under section 79 of the Income Tax Ordinance, no "
          "gain or loss arises when an asset is gifted to a relative (ancestors, descendants of grandparents, adopted children, spouses and "
          "their relatives, as defined in section 85(5)) or passes to an executor or heir on death; the child or heir takes the asset at your "
          "cost and with the same character. But income from assets gifted to a spouse or minor child stays taxable as yours (sections 90 and 91), so the handover that moves the income is to an adult child or an heir. A sale to a child is different: it is taxed at fair market value under section 78. On death, the "
          "legal representative must settle the deceased's tax from the estate under section 87, and an heir who continues the business "
          "registers it under their own CNIC. Cash gifts to children must move through a bank from an NTN holder, or section 39(3) taxes them."),
    lead=("In Pakistan's bazaars it is common to see a shop sign with a father's name and a son behind the counter. Sometimes the handover is "
          "planned, sometimes it happens overnight. In both cases the tax position is better than most families expect, if the transfer is "
          "done as a gift or inheritance and recorded properly, and worse if it is done as a cheap sale or left undocumented. This guide covers "
          "handing over during life, what happens on death, and the registration steps for the next generation."),
    answers={
        "gift": "Gifting business assets to a relative is a disposal with no gain or loss; the child takes your cost and character.",
        "spouse": "Income from business assets gifted to a spouse or minor child is still taxed as yours under sections 90(4) and 91.",
        "sale": "Selling to a child at a low price is taxed at fair market value for both sides under section 78.",
        "death": "On death, transmission to heirs gives no gain or loss; the legal representative pays the deceased's tax from the estate.",
        "register": "The child or heir registers the business on IRIS under their own CNIC and files their own returns from the transfer date.",
        "cash": "Cash and bank balances passed as gifts must move through banking channels from an NTN holder to avoid section 39(3).",
    },
    svc=svc("Hand Over the Business Cleanly",
            "We plan the handover, document the gift or the estate's transfer, compute the cost the child takes over, and register the business in the new owner's name.",
            ["Choice between gift during life and transfer through the estate",
             "Gift deed and asset schedule at the parent's cost",
             "Final return and wealth statement for the parent or the deceased",
             "New registration on IRIS for the child or heir",
             "Wealth statements of both generations reconciled"],
            ["A cheap sale to a child is taxed at market value",
             "An heir who runs the business on the deceased's NTN mixes two taxpayers' records",
             "Undocumented cash gifts can be taxed as the child's income"],
            "Planning to hand over the business?", "Plan my handover",
            fee="Sole proprietorship registration Rs 5,000, sole proprietor return Rs 5,000 and wealth statement Rs 2,000, on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Tell us who will take over, whether it is a gift or an inheritance, and send the last balance sheet; we map the steps and the tax.",
    wa_text="Assalam o Alaikum, main apna business apne bete ke naam karna chahta hoon. Tax ke hisaab se kaise karein? Rehnumai kar dein.",
    about=ito("39", "75", "78", "79", "85", "87", "90", "91", "116", "181"),
    body=f"""
<h2 id="basics">Why the Business Cannot Pass as One Unit</h2>
<p>A sole proprietorship is not a separate person; it is you. Your NTN is your CNIC. So there is no "business" to transfer, only its assets: stock, equipment, vehicles, receivables, the bank balance, perhaps the shop. When ownership of each passes to your child, {law("75(1)")} treats it as a disposal, "including when the asset is ... transferred or distributed". Whether that disposal costs tax depends on how it happens.</p>

<h2 id="gift">Gift During Your Lifetime: Section 79</h2>
<p>{law("79(1)")} says "no gain or loss shall be taken to arise on the disposal of an asset ... (c) by reason of a gift of the asset to a relative, as defined in sub-section (5) of section 85". Section 85(5) defines "relative" for an individual as "an ancestor, a descendant of any of the grandparents, or an adopted child, of the individual, or of a spouse of the individual", and "a spouse of the individual or of any person specified" above. Sons, daughters, grandchildren, siblings, nephews and their spouses are all covered.</p>
<p>{law("79(3)")} then sets the child's position: the person acquiring the asset is treated as "acquiring an asset of the same character as the person disposing of the asset" and "acquiring the asset for a cost equal to the cost of the asset for the person disposing of the asset at the time of the disposal."</p>
<p>What this means in practice:</p>
<ul>
<li><strong>No tax for you</strong> on the gift of stock, equipment or vehicles, however much they have gained in value.</li>
<li><strong>The child inherits your tax history.</strong> Stock passes at your cost, so the child's profit on selling it includes the margin you built. Equipment passes at your cost and the depreciation position carries on.</li>
<li><strong>Non-residents included.</strong> Section 79(2) disapplies the rule for non-resident acquirers only in clauses (d), (e) and (f), so a gift to a child living abroad still has no gain or loss under clause (c).</li>
</ul>
<p>Document the gift: a gift deed listing each asset with its cost and written-down value, signed by both, and the same list in both wealth statements. Immovable property needs registration under the property laws, with the provincial stamp duty that applies to gifts; see our {a(X["gift"], "gift tax guide")}.</p>

<h2 id="spouse">Gifts to a Spouse or Minor Child: The Income Stays Yours</h2>
<p>Section 79 removes the gain on the gift, but it does not move the future income. {law("90(4)")} says "any income arising from any asset transferred by a person directly or indirectly to (a) the person's spouse or minor child; or (b) any other person for the benefit of" them "shall be treated as the income of the transferor." The exceptions in section 90(5) are a transfer "for adequate consideration" or one made under an agreement to live apart, and section 90(6) adds that a transfer is not for adequate consideration where the transferor provided the funds.</p>
<p>Separately, {law("91(1)")} taxes "any income of a minor child for a tax year chargeable under the head 'Income from Business'" as the income "of the parent of the child with the highest taxable income for that year", unless the child acquired the business "through an inheritance" (section 91(2)). A "minor child" does not include a married daughter (section 90(8)(b)).</p>
<p>So handing the shop to your wife or a 15-year-old son changes the name on the board, not the taxpayer. The handover that actually moves the income is to an adult child who runs the business, or an inheritance. Section 90(1) and (3) also treat income from a revocable transfer, or from an asset that "remains the property of the transferor", as the transferor's: a gift on paper while you keep control does not work.</p>

<h2 id="sale">Selling to Your Child Is Different</h2>
<p>A sale is not a gift. If you "sell" the business to a son for a token price, {law("78")} applies to non-arm's length transactions: "the person disposing of the asset shall be treated as having received consideration equal to the fair market value of the asset", and "the person acquiring the asset shall be treated as having a cost equal to" that value. You are taxed on the market value gain; the child gets a higher cost. Section 77(1) points the same way. Pick one route and document it truthfully. A sale at full value can make sense where the child pays from their own funds and you want cash; a gift avoids tax on the gain but passes your cost down.</p>

<h2 id="death">On Death: Transmission to Heirs</h2>
<p>{law("75(2)")}: "The transmission of an asset by succession or under a will shall be treated as a disposal of the asset by the deceased at the time asset is transmitted." But section 79(1)(b) removes any gain or loss where the disposal is "by reason of the transmission of the asset to an executor or beneficiary on the death of a person". The Finance Act 2026 added an Explanation that transmission of immovable property "shall also include the transmission of assets by reason of family settlement amongst the family members consequent upon death of the person." As with gifts, section 79(3) gives the heirs the deceased's cost.</p>
<p>The deceased's tax affairs then pass to the legal representative under {law("87")}:</p>
<ul>
<li>Section 87(1): the legal representative is liable for "any tax that the individual would have become liable for if the individual had not died" and "any tax payable in respect of the income of the deceased's estate".</li>
<li>Section 87(2): the liability is "limited to the extent to which the deceased's estate is capable of meeting the liability", and section 87(2A) makes it "the first charge on the deceased's estate".</li>
<li>Section 87(3): proceedings pending against the deceased continue against the legal representative "from the stage at which the proceeding stood".</li>
</ul>
<p>Section 87(4) defines legal representative widely: it "includes any person who intermeddles with the estate". An heir who starts running the shop is likely to be treated as one. So the first job is to file the deceased's return up to the date of death and settle any pending notice. Our {a(X["heir"], "legal heir guide")} covers the IRIS steps.</p>

<h2 id="register">Registering the Business in the New Owner's Name</h2>
<p>The business must move to the new owner's own registration under section 181:</p>
<ol>
<li>The child or heir registers on IRIS with their CNIC (or logs in if they already have an NTN) and adds the business with its trade name and address; see {a(X["addbiz"], "adding a business to your NTN")}.</li>
<li>The parent removes the business from their profile from the transfer date; see {a(X["close"], "closing a sole proprietorship")}.</li>
<li>Bank accounts, sales tax or PRA/SRB/KPRA registration, utility connections and any DNFBP registration are moved to the new owner.</li>
<li>Both file returns for the transfer year: the parent up to the transfer, the child from it.</li>
</ol>
<p>If several heirs run the business together and share profits, it is no longer a sole proprietorship. Two or more persons carrying on business together form an association of persons, which registers and files separately.</p>

<h2 id="cash">Money, Receivables and Liabilities</h2>
<p>Cash and bank balances handed over as a gift must follow {law("39(3)")}: a gift received "otherwise than by a crossed cheque drawn on a bank or through a banking channel or through digital means ... from a person holding a National Tax Number" is the recipient's income. Transfer from your account to the child's account, while you hold an NTN.</p>
<p>Receivables and supplier balances should be listed and either settled before the handover or assigned in writing. A child who takes over debts owed to suppliers takes over the liability; record it in both wealth statements under section 116.</p>
""",
    faqs=[
        ("Is there income tax when I gift my business assets to my son?",
         "No gain or loss arises under section 79(1)(c) on a gift to a relative as defined in section 85(5). Your son takes the assets at your cost and with the same character under section 79(3)."),
        ("Can I gift the shop to my wife so its profit is taxed in her name?",
         "Not effectively. Section 90(4) treats income from assets transferred to a spouse or minor child as the transferor's income, unless the transfer was for adequate consideration or under an agreement to live apart."),
        ("What if I sell my shop's stock to my daughter at a low price?",
         "A sale between relatives is a non-arm's length transaction. Section 78 treats you as receiving fair market value, and her cost is that value."),
        ("My father died. Who pays his pending income tax?",
         "His legal representative, under section 87, from the estate and only up to what the estate can meet. The tax is a first charge on the estate, and pending proceedings continue against the representative."),
        ("Can I keep running my late father's shop on his NTN?",
         "No. Register the business under your own CNIC on IRIS and file your own returns. His return is filed up to the date of death by the legal representative."),
        ("Is a cash gift to my son for the business taxed?",
         "It can be. Section 39(3) treats a gift received other than through a crossed cheque, banking channel or digital means from an NTN holder as the recipient's income. Transfer it bank to bank."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["heir"], "Legal heir guide after a taxpayer's death"), (X["inh"], "Tax on inheritance in Pakistan"),
             (X["gift"], "Gift tax in Pakistan"), ("/blogs/sole-proprietor-selling-business-assets-tax-pakistan", "Selling your sole proprietorship")],
)

# ───────────────────────────── 14. BUSINESS VEHICLE ─────────────────────────────
VEH = post(
    slug="sole-proprietor-business-vehicle-tax-deduction-pakistan",
    title="Business Vehicle Tax Deduction for Sole Proprietors",
    h1="Business Vehicle Tax Deduction for Sole Proprietors in Pakistan: Depreciation, the Rs 7.5 Million Cap, Leasing and Private Use",
    crumb="Business Vehicle Deduction",
    description="A car or van used in a sole proprietorship: 15% depreciation, Rs 7.5m cost cap, Rs 2.5m lease cap, no initial allowance, private-use split and pay-by-bank rule.",
    keywords="car depreciation tax pakistan, business vehicle tax deduction fbr, section 22 passenger vehicle 7.5 million, leased car tax deduction pakistan, delivery van depreciation, sole proprietor car expenses",
    read="11 min read",
    banner="A vehicle is often a sole proprietor's biggest asset after stock. Three caps and one logbook decide how much of it reduces tax.",
    tldr=("A sole proprietor can depreciate a vehicle used in the business at 15% a year on the reducing balance (Third Schedule, Part I). For "
          "a passenger vehicle not plying for hire, section 22(13)(a) caps the cost at Rs 7.5 million, and on sale the price is scaled down in "
          "the same proportion. Road vehicles get no initial allowance unless they ply for hire. Lease rentals to a bank or approved leasing "
          "company are deductible, but principal above Rs 2.5 million is ignored for passenger vehicles. Private use reduces depreciation and "
          "running costs to the business share, best proven by a logbook. A vehicle worth over Rs 1 million bought other than through a bank "
          "or digital means gets no depreciation at all under section 75A."),
    lead=("For a trader the car is a delivery van on Monday and the family car on Sunday; for a consultant it is the office on wheels. The Income "
          "Tax Ordinance lets a sole proprietor claim it, but with caps that differ for buying and leasing, a split for private use and a rule "
          "on how it is paid for. This guide brings them together with a three-year worked example."),
    answers={
        "rate": "15% a year on written-down value for motor vehicles of all types, with no initial allowance for ordinary road vehicles.",
        "cap": "A passenger vehicle not plying for hire counts at no more than Rs 7.5 million of cost for depreciation.",
        "lease": "Lease rentals to banks or approved lessors are deductible; passenger vehicle principal above Rs 2.5 million is excluded.",
        "private": "Claim only the business share of depreciation and running costs, proven by a logbook.",
        "example": "A Rs 10 million car used 70% for business gives Rs 787,500 of depreciation in year one.",
    },
    svc=svc("Claim Your Vehicle Correctly",
            "We set up the vehicle schedule with the right caps, compute the business share from your logbook, compare buying with leasing, and handle the sale computation when you change the car.",
            ["Vehicle depreciation schedule with section 22 caps",
             "Business-use percentage from a logbook template we provide",
             "Lease or diminishing musharaka schedule",
             "Disposal computation when the vehicle is sold",
             "231B and token tax credits claimed in the return"],
            ["Claiming 100% of a family car invites an add-back of the private share",
             "Paying more than Rs 1 million in cash loses depreciation entirely",
             "Forgetting the cap on sale overstates the loss"],
            "Using a car in your business?", "Review my vehicle claim"),
    cta_p="Send the purchase or lease papers, how you paid, and an estimate of business use; we compute the deduction for this year and the next.",
    wa_text="Assalam o Alaikum, meri gari business mein bhi use hoti hai. Tax mein depreciation kitna claim ho sakta hai? Rehnumai kar dein.",
    about=ito("22", "23", "28", "75A", "231B", "234"),
    body=f"""
<h2 id="rate">The Depreciation Rate and No Initial Allowance</h2>
<p>Under {law("22(2)")}, depreciation is "computed by applying the rate specified in Part I of the Third Schedule against the written down value of the asset at the beginning of the year". Part I lists "Furniture (including fittings) and machinery and plant (not otherwise specified), Motor vehicles (all types), ships, technical or professional books" at 15%. So a car, van, pick-up or motorcycle used in the business is depreciated at 15% on the reducing balance.</p>
<p>New plant and machinery also gets a 25% initial allowance under section 23, but {law("23(5)(a)")} excludes "any road transport vehicle unless the vehicle is plying for hire". Your shop's delivery van or your own car does not qualify.</p>
<p>In the year of sale, section 22(8) allows no depreciation; instead the gain or loss on sale is computed (see below).</p>

<h2 id="cap">The Rs 7.5 Million Cost Cap</h2>
<p>{law("22(13)(a)")}: "the cost of a depreciable asset being a passenger transport vehicle not plying for hire shall not exceed seven and a half million rupees". A Rs 10 million SUV is depreciated as if it cost Rs 7.5 million. A goods vehicle (a loader or delivery truck) is not a passenger transport vehicle and is not capped; a taxi or rent-a-car plying for hire is not capped either.</p>
<p>The cap follows the car to its sale. Under {law("22(10)")}, the sale proceeds used to compute the gain or loss are scaled by the formula A x B/C: the amount received, times the capped cost, over the actual cost.</p>

<h2 id="lease">Leasing and Islamic Vehicle Finance</h2>
<p>If the car is leased rather than bought, {law("28(1)(b)")} allows lease rentals paid "to a scheduled bank, financial institution, an approved modaraba, an approved leasing company or a Special Purpose Vehicle" for an asset used in business, with a proviso: "the cost of a passenger transport vehicle not plying for hire to the extent of principal amount shall not exceed two and a half million rupees". The lease cap is much tighter than the purchase cap.</p>
<p>Diminishing musharaka car finance from an Islamic bank is treated differently: the definition of depreciable asset in section 22 says an asset jointly owned with an Islamic financial institution under "Musharika financing or diminishing Musharika financing" is "treated to be wholly owned by the taxpayer". You depreciate the whole car (subject to the Rs 7.5 million cap) and deduct the bank's profit share under section 28(1)(h). Our {a("/blogs/sole-proprietor-business-loan-markup-deduction-pakistan", "business loan markup guide")} covers finance costs in detail.</p>
{table(["Route", "What you deduct", "Cap for a passenger car"], [
    ["Buy outright", "15% depreciation on written-down value", "Cost counted up to Rs 7.5 million"],
    ["Conventional bank loan", "Depreciation plus markup (s.28(1)(a))", "Rs 7.5 million on cost"],
    ["Diminishing musharaka", "Depreciation on whole car plus bank's profit share (s.28(1)(h))", "Rs 7.5 million on cost"],
    ["Finance lease from bank/approved lessor", "Lease rentals (s.28(1)(b))", "Principal counted up to Rs 2.5 million"],
])}

<h2 id="private">Private Use: The Logbook Rule</h2>
<p>Under {law("22(3)")}, where an asset is used partly for business and partly for another use, depreciation "shall be restricted to the fair proportional part". Fuel, repairs, insurance and token tax follow the same split under section 67. The basis FBR can test is kilometres: keep a simple monthly log of business trips and total odometer readings. Without one, an auditor will pick a percentage for you.</p>
<p>Under section 22(6), the written-down value is still worked out as if the car were wholly used in business; the private share reduces the deduction, not the base. And under section 22(9), on sale the written-down value is increased by the depreciation disallowed for private use.</p>

<h2 id="example">Three-Year Example</h2>
<p>Asma, who runs a catering business, buys a Rs 10 million car in July 2026 (tax year 2027) by bank transfer. Her logbook shows 70% business use. She sells it in tax year 2029 for Rs 8 million.</p>
{table(["Step", "Tax year 2027", "Tax year 2028", "Tax year 2029 (sale)"], [
    ["Capped cost / opening WDV", "7,500,000", "6,375,000", "5,418,750"],
    ["Depreciation at 15%", "1,125,000", "956,250", "None in year of sale"],
    ["Business share claimed (70%)", "787,500", "669,375", "-"],
    ["Private share not allowed", "337,500", "286,875", "-"],
    ["Sale proceeds scaled: 8,000,000 x 7.5m/10m", "", "", "6,000,000"],
    ["WDV increased by disallowed amounts (s.22(9))", "", "", "5,418,750 + 624,375 = 6,043,125"],
    ["Result on sale", "", "", "Deduction of 43,125"],
])}
<p>Note how the caps interact: without section 22(10), the Rs 8 million sale would have looked like a large gain over the capped written-down value.</p>

<h2 id="bank">Pay Through the Bank: Section 75A</h2>
<p>{law("75A(1)(b)")} bars buying "any other asset having fair market value more than one million Rupees" except by a crossed banking instrument or digital means showing "transfer of amount from one bank account to another bank account". Under section 75A(3)(a), an asset bought otherwise "shall not be eligible for any allowance under sections 22, 23, 24 and 25", and under 75A(3)(b) the payment is not its cost for computing a gain on sale. A car paid for in cash at a showroom loses its depreciation for its whole life.</p>

<h2 id="other">Other Taxes on the Vehicle</h2>
<p>Buying or registering a vehicle carries advance tax under section 231B, and the annual token tax carries income tax under section 234 for private vehicles. Both are collected in your name and are claimed as tax paid in your return; rates and the off-ATL increases are in our {a(X["car"], "vehicle tax guide")} and {a(X["token"], "token tax guide")}.</p>
""",
    faqs=[
        ("What depreciation rate applies to a business car in Pakistan?",
         "15% a year on the written-down value, under Part I of the Third Schedule, which covers motor vehicles of all types."),
        ("Is there a limit on the cost of a car I can depreciate?",
         "Yes. For a passenger transport vehicle not plying for hire, section 22(13)(a) caps cost at Rs 7.5 million. Goods vehicles and vehicles plying for hire are not capped."),
        ("Can I claim initial allowance on my delivery van?",
         "No. Section 23(5)(a) excludes road transport vehicles from initial allowance unless they ply for hire."),
        ("Is leasing better than buying for tax?",
         "For an expensive car, usually not: section 28(1)(b) counts passenger vehicle lease principal only up to Rs 2.5 million, against Rs 7.5 million for a purchased car."),
        ("The car is registered in my wife's name. Can I claim it?",
         "Section 22 allows depreciation on the person's own depreciable assets, so a car owned by your wife is not your depreciable asset. Fuel and running costs you pay wholly for business trips can still be claimed, with records."),
        ("I bought my van in cash. Can I still depreciate it?",
         "Not if it was worth more than Rs 1 million. Section 75A(3)(a) denies allowances under sections 22 to 25 for assets bought other than through a bank or digital means."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["car"], "Tax on car purchase (231B)"), (X["token"], "Token tax guide"),
             ("/blogs/sole-proprietor-business-loan-markup-deduction-pakistan", "Business loan markup deduction"), ("/blogs/sole-proprietor-home-shop-mixed-use-expenses-pakistan", "Mixed business and personal expenses")],
)

# ───────────────────────────── 15. LONG-TERM CONTRACTS ─────────────────────────────
LTC = post(
    slug="sole-proprietor-long-term-contracts-section-36-pakistan",
    title="Long-Term Contracts for Sole Proprietor Contractors (s.36)",
    h1="Long-Term Contracts for Sole Proprietor Contractors in Pakistan: Percentage of Completion Under Section 36 and Tax Deducted on Contract Receipts",
    crumb="Long-Term Contracts",
    description="Contracts spanning 30 June: how section 36 spreads income by percentage of completion, the six-month exclusion, and tax deducted under section 153.",
    keywords="long term contracts tax pakistan, section 36 percentage of completion, contractor income recognition fbr, construction contract tax sole proprietor, section 153 contract withholding, contractor tax year end",
    read="10 min read",
    banner="A contract that starts in March and ends in December falls in two tax years. Section 36 decides how much profit belongs to each.",
    tldr=("Section 36 of the Income Tax Ordinance requires an accrual-basis contractor to recognise income from a long-term contract by the "
          "percentage of completion method. A long-term contract is one for manufacture, installation or construction (or related services) "
          "that is not completed in the tax year it starts, unless it was estimated at the start to finish within six months. Completion is "
          "measured by comparing costs incurred to the year end with the total costs estimated when the contract began. Separately, a prescribed "
          "person paying you deducts tax on each payment, including advances, under section 153(1)(c); for a sole proprietor that tax is "
          "minimum tax. The two rules work on different timing, so the books and the tax credits must be reconciled each year."),
    lead=("Electrical, plumbing, civil, HVAC and fit-out contractors are often sole proprietors, and their jobs rarely respect the 30 June year "
          "end. A shop fit-out signed in April, a factory electrical installation over eight months, a boundary wall for a housing society: each "
          "straddles two tax years. This guide explains how section 36 allocates profit between years, how it interacts with tax deducted by "
          "clients, and the records that keep it defensible."),
    answers={
        "what": "Manufacture, installation, construction or related services not finished in the starting tax year, excluding jobs estimated at six months or less.",
        "method": "Accrual-basis contractors recognise revenue by costs incurred to date over total costs estimated at the start.",
        "example": "A Rs 20 million job, 37.5% complete at 30 June, puts Rs 1.5 million of its profit in the first tax year.",
        "wht": "Clients deduct tax on each payment, advances included; for a sole proprietor it is minimum tax on those receipts.",
        "records": "Keep the original cost estimate, a cost ledger per contract and the client's payment and tax certificates.",
    },
    svc=svc("Keep Your Contract Profits in the Right Year",
            "We set up job costing per contract, apply section 36 at each 30 June, reconcile it with the tax your clients deducted, and file a return that matches both.",
            ["Contract register with original cost estimates",
             "Job cost ledger and year-end percentage of completion",
             "Reconciliation of client withholding certificates with IRIS data",
             "Provincial sales tax on services registration where required",
             "Annual return with contract income correctly allocated"],
            ["Booking all income when the final bill is paid can shift profit into the wrong year",
             "Revised estimates are not what section 36(2) compares against",
             "Withholding credits not matched to receipts are lost or questioned"],
            "Working on contracts that cross 30 June?", "Set up my contract accounts"),
    cta_p="Send your current contracts, their original estimates and the costs booked to date; we compute the income for this tax year.",
    wa_text="Assalam o Alaikum, main contractor hoon aur mera contract do tax years mein chal raha hai. Income kaise divide hogi? Rehnumai kar dein.",
    about=ito("32", "34", "36", "153"),
    body=f"""
<h2 id="what">What Counts as a Long-Term Contract</h2>
<p>{law("36(3)")} defines a long-term contract as "a contract for manufacture, installation, or construction, or, in relation to each, the performance of related services, which is not completed within the tax year in which work under the contract commenced, other than a contract estimated to be completed within six months of the date on which work under the contract commenced".</p>
<p>So three tests apply:</p>
<ol>
<li><strong>Type of work:</strong> manufacture (for example, made-to-order machinery or furniture), installation (electrical, HVAC, solar, lifts) or construction, plus services related to them such as design or supervision under the same contract.</li>
<li><strong>Crosses a year end:</strong> work started in one tax year and not completed in it.</li>
<li><strong>Not a short job:</strong> if, when work started, it was estimated to take six months or less, it is outside section 36 even if it happens to cross 30 June. Write the estimated duration in the job file on day one.</li>
</ol>

<h2 id="method">The Percentage of Completion Method</h2>
<p>{law("36(1)")}: "A person accounting for income chargeable to tax under the head 'Income from Business' on an accrual basis shall compute such income arising for a tax year under a long-term contract on the basis of the percentage of completion method." The definition explains that revenue and expenses "are recognised by reference to the stage of completion of the contract".</p>
<p>{law("36(2)")} sets how completion is measured: "by comparing the total costs allocated to the contract and incurred before the end of the year with the estimated total contract costs as determined at the commencement of the contract."</p>
<p>Two points stand out:</p>
<ul>
<li>The measure is <strong>cost-based</strong>, not based on bills raised or money received.</li>
<li>The denominator is the estimate <strong>at commencement</strong>. Revisions later in the job do not change it under the text of section 36(2). If costs overrun, the percentage climbs faster, and more revenue is recognised earlier. Keep the original estimate signed and dated.</li>
</ul>
<p>Section 36 applies to accrual-basis persons. A sole proprietor may keep cash-basis books under section 32(2), in which case income arises when received; but a contractor of any size usually needs accrual books for bank finance, retention money and costing. See {a("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "cash or accrual accounting")}.</p>

<h2 id="example">Worked Example</h2>
<p>Kashif, an electrical contractor, signs a Rs 20,000,000 contract to wire a new factory. Work starts on 1 March 2026; the original estimate of total cost is Rs 16,000,000 and of duration, ten months. By 30 June 2026 he has incurred Rs 6,000,000 of costs on it.</p>
{table(["Item", "Tax year 2026", "Tax year 2027"], [
    ["Percentage of completion (6m / 16m)", "37.5%", "Balance"],
    ["Revenue recognised", "7,500,000", "12,500,000"],
    ["Costs", "6,000,000", "10,500,000 (actual)"],
    ["Profit from the contract", "1,500,000", "2,000,000"],
])}
<p>Total profit over the contract is Rs 3,500,000, not the Rs 4,000,000 originally expected, because actual costs reached Rs 16,500,000. Under section 36(2) the 2026 percentage still uses the Rs 16 million estimate from commencement.</p>

<h2 id="wht">Tax Deducted by Your Clients</h2>
<p>Most contract work for companies, government and large businesses is paid by prescribed persons, who must deduct tax under {law("153(1)(c)")} "on the execution of a contract". Section 153(1) applies to "a payment in full or part including a payment by way of advance", so mobilisation advances are taxed when paid, before any work is done. The gross amount includes sales tax where charged.</p>
<p>For a sole proprietor, section 153(3) makes tax deductible under section 153(1)(c) a minimum tax on the income from those receipts (the adjustable exception is only for listed public companies). The Explanation to section 153(3) says the income for this purpose "means the amount on which tax is deductible". So:</p>
<ul>
<li>The tax deducted from each payment is the least tax you will pay on those receipts.</li>
<li>Section 36 still governs how contract profit is spread in your accounts and in the normal-tax computation, which matters where normal tax exceeds the minimum and for receipts from clients who are not prescribed persons.</li>
<li>Keep every withholding certificate and match it to the payment and the contract; the credit is taken in the year the tax is deducted.</li>
</ul>
<p>Current rates for contracts are in our {a(X["whtc"], "withholding tax on contracts guide")}; for a non-company contractor the rate is 8%, higher off the Active Taxpayers List under the Tenth Schedule.</p>

<h2 id="retention">Retention Money, Advances and Variations</h2>
<p>Three features of contract work need care at each 30 June:</p>
<ul>
<li><strong>Retention money.</strong> Clients often hold back 5-10% of each bill until the defects period ends. Under the percentage of completion method the retention is part of the contract revenue recognised as work progresses; it is not deferred to the year it is released. Tax under section 153 is deducted when the retention is actually paid, so the credit can fall in a later year than the income.</li>
<li><strong>Mobilisation advances.</strong> The advance is taxed at source when paid, but it is not revenue until work is done. In the books it sits as a liability and is reduced as bills are raised.</li>
<li><strong>Variations.</strong> Section 36(2) measures completion against the estimate "as determined at the commencement of the contract". The text does not address variation orders. We record each approved variation as a contract amendment with its own cost estimate, and show the computation openly, so the approach can be explained if questioned.</li>
</ul>
<p>Where several contracts are running, compute each one separately. A loss-making job does not need to wait for completion to show its costs; the costs incurred are part of that year's computation.</p>

<h2 id="records">Records for Each Contract</h2>
<ul>
<li>The signed contract, bill of quantities and any variations;</li>
<li>The original cost and duration estimate, dated at commencement;</li>
<li>A job cost ledger: materials, labour, subcontractors and site overheads allocated to the contract;</li>
<li>Running bills, retention money schedule and payment advice;</li>
<li>Withholding certificates under section 153 for each payment.</li>
</ul>
<p>Construction and installation are taxable services in the provinces; check registration with PRA, SRB or KPRA as relevant, which we handle under our {a(X["pra"], "PRA registration service")} and the {a(X["srb"], "SRB")} and {a(X["kpra"], "KPRA")} guides. The broader contractor picture is in {a(X["contr"], "contractor tax in Pakistan")}.</p>
""",
    faqs=[
        ("What is a long-term contract for income tax in Pakistan?",
         "Under section 36(3), a contract for manufacture, installation or construction, or related services, not completed in the tax year work began, other than one estimated at the start to finish within six months."),
        ("How is the percentage of completion measured?",
         "By comparing costs incurred to the year end with the total costs estimated when the contract began, under section 36(2)."),
        ("Does section 36 apply if I keep cash-basis books?",
         "No. Section 36(1) applies to persons accounting on an accrual basis. On cash basis, income arises when received under section 33."),
        ("Is tax deducted on a mobilisation advance?",
         "Yes. Section 153(1) covers payments 'in full or part including a payment by way of advance', so tax is deducted when the advance is paid."),
        ("Is retention money taxed when it is released?",
         "Under the percentage of completion method, retention is part of contract revenue as work progresses. Tax under section 153 is deducted when the retention is paid, so the credit may fall in a later year."),
        ("Is contract withholding tax final for a sole proprietor?",
         "It is minimum tax under section 153(3) on the receipts it was deducted from. If normal tax is higher, the higher amount is payable."),
    ],
    sources=[S_ITO, S_IRIS],
    related=[(X["contr"], "Contractor tax in Pakistan"), (X["whtc"], "Withholding tax on contracts"),
             ("/blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan", "Cash or accrual accounting"), (X["pra"], "PRA registration")],
)

# ───────────────────────────── 16. SECTION 147A ─────────────────────────────
P147A = post(
    slug="sole-proprietor-provincial-sales-tax-advance-tax-147a-pakistan",
    title="3% Advance Tax for PRA, SRB, KPRA Registrants (s.147A)",
    h1="Section 147A: The 3% Monthly Advance Income Tax for Provincial Sales Tax Registered Sole Proprietors Who Are Not on the ATL",
    crumb="Section 147A Advance Tax",
    description="A PRA, SRB, KPRA or BRA registered business off the ATL on 30 June pays 3% of declared turnover monthly as advance income tax. How to avoid and adjust it.",
    keywords="section 147A advance tax, 3 percent advance tax provincial sales tax, pra registered advance income tax, srb kpra advance tax fbr, provincial sales tax registered person atl, advance tax turnover 3 percent",
    read="9 min read",
    banner="Registering with PRA, SRB or KPRA while off the Active Taxpayers List carries a little-known federal cost: 3% of turnover a month.",
    tldr=("Section 147A of the Income Tax Ordinance requires every provincial sales tax registered person to pay adjustable advance income tax at "
          "3% of the turnover declared to the provincial revenue authority, monthly, when the provincial sales tax return is due. It does not "
          "apply to a person whose name was on the Active Taxpayers List on 30 June of the previous tax year. The tax is credited against the "
          "year's income tax, can be counted when working out quarterly advance tax under section 147, and any excess is refundable under "
          "section 170. For a service business registering with PRA, SRB, KPRA or BRA, the simple protection is to be on the ATL by filing "
          "the income tax return on time every year."),
    lead=("Salons, consultants, restaurants, contractors and other service providers register with their provincial authority to charge sales "
          "tax on services. Few are told that the Income Tax Ordinance attaches a second, federal obligation to that registration if they are "
          "not active income tax filers. This guide explains section 147A, who escapes it, and how the money comes back."),
    answers={
        "rule": "Provincial sales tax registered persons pay 3% of turnover declared to the province as advance income tax each month.",
        "exempt": "It does not apply if your name was on the Active Taxpayers List on 30 June of the previous tax year.",
        "example": "A salon declaring Rs 800,000 a month and off the ATL would owe Rs 24,000 a month under section 147A.",
        "credit": "It is adjustable: credited against the year's tax, counted for section 147 instalments, and refundable if excess.",
        "avoid": "File your income tax return by the due date each year so you are on the ATL on 30 June.",
    },
    svc=svc("Register With the Province, Stay Clear of 147A",
            "We register you with PRA, SRB or KPRA, make sure you are on the Active Taxpayers List by 30 June, and if section 147A has already applied, claim the tax back in your return.",
            ["PRA registration Rs 5,000, or SRB/KPRA registration (fee confirmed first)",
             "Income tax return filed on time to secure ATL status",
             "Review of any 147A tax paid and its credit in the return",
             "Section 147 instalment working that counts 147A payments",
             "Refund application under section 170 where credits exceed tax"],
            ["Off-ATL provincial registrants can owe 3% of turnover each month",
             "Unpaid 147A tax is recoverable as if assessed",
             "Missing one year's return can remove you from the ATL for the next"],
            "Registering for provincial sales tax?", "Check my 147A position",
            fee="PRA registration Rs 5,000 and sole proprietor return Rs 5,000, on our pricing page; the fixed fee is confirmed before work starts."),
    cta_p="Tell us your province, your registration date and whether you filed last year's return; we check whether section 147A applies.",
    wa_text="Assalam o Alaikum, main PRA / SRB mein registered hoon. Kya mujh par 147A ka 3% advance tax lagta hai? Rehnumai kar dein.",
    about=ito("147", "147A", "170", "181A"),
    body=f"""
<h2 id="rule">What Section 147A Says</h2>
<p>{law("147A(1)")}: "Every provincial sales tax registered person shall be liable to pay adjustable advance tax at the rate of three per cent of the turnover declared before the provincial revenue authority." Section 147A was inserted by the Finance Act 2016.</p>
<p>The rest of the section sets the mechanics:</p>
<ul>
<li><strong>When:</strong> section 147A(2), "paid monthly at the time when sales tax return is to be filed with the provincial revenue authority."</li>
<li><strong>Interaction with quarterly advance tax:</strong> section 147A(3), it "may be taken into account while working out advance tax payable under section 147."</li>
<li><strong>Recovery:</strong> section 147A(4), the Ordinance applies to it "as if the amount due were tax due under an assessment order", so FBR can recover it like assessed tax.</li>
<li><strong>Credit:</strong> section 147A(5) to (7), a tax credit for the year, applied under section 4(3), with any part that cannot be credited "refunded to the taxpayer in accordance with section 170."</li>
</ul>
<p>The provincial authorities are the Punjab Revenue Authority, the Sindh Revenue Board, the Khyber Pakhtunkhwa Revenue Authority and the Balochistan Revenue Authority. The 3% is income tax paid to FBR, not provincial sales tax.</p>

<h2 id="exempt">Who Is Outside It: The ATL Test</h2>
<p>{law("147A(8)")}: "This section shall not apply to a person whose name was appearing in the active taxpayers' list on the thirtieth day of June of the previous tax year."</p>
<p>For tax year 2027 (July 2026 to June 2027), the test date is 30 June 2026. If your name was on FBR's {a(X["atl"], "Active Taxpayers List")} on that day, section 147A does not apply for the whole of tax year 2027. If it was not, every month's provincial turnover attracts 3%.</p>
<p>Who typically falls inside:</p>
<ul>
<li>A new business that registers with PRA or SRB before ever filing an income tax return;</li>
<li>An existing business that missed the last return deadline and was not on the ATL on 30 June;</li>
<li>Someone who filed late in a way that kept them off the list on the test date.</li>
</ul>

<h2 id="example">What It Costs</h2>
{table(["Business (off the ATL on the test date)", "Monthly turnover declared to province (Rs)", "Section 147A at 3% (Rs a month)", "For 12 months (Rs)"], [
    ["Beauty salon registered with PRA", "800,000", "24,000", "288,000"],
    ["IT consultancy registered with SRB", "1,500,000", "45,000", "540,000"],
    ["Restaurant registered with KPRA", "3,000,000", "90,000", "1,080,000"],
])}
<p>On a service business with a 10-15% margin, 3% of turnover is a large share of the profit. Even though it is adjustable, it ties up cash for up to a year and a half before the return and any refund.</p>

<h2 id="timeline">Two Salons, Two Outcomes</h2>
<p>The ATL test date makes timing decisive. Consider two beauty salons in Lahore that register with PRA in September 2026, in tax year 2027:</p>
{table(["", "Salon A", "Salon B"], [
    ["Income tax return for tax year 2025", "Filed by the due date in 2025", "Never filed"],
    ["On the ATL on 30 June 2026?", "Yes", "No"],
    ["Section 147A for tax year 2027", "Does not apply", "Applies from the first PRA return"],
    ["Monthly cash cost at Rs 800,000 turnover", "Nil", "Rs 24,000"],
    ["When the money comes back", "-", "As a credit in the tax year 2027 return, filed by the 2027 deadline, and any refund after that"],
])}
<p>Salon B's owner is not taxed more in the end, but pays Rs 240,000 over the ten months from September 2026 to June 2027 and waits for the tax year 2027 return to set it off, and must keep paying it on time or face recovery under section 147A(4). Filing on time in the earlier year was worth far more than the effort it took.</p>
<p>The base is "the turnover declared before the provincial revenue authority", in other words the turnover in your monthly provincial return, not your income tax profit. A business that declares more turnover to the province than it can support in its income tax return also creates an obvious mismatch for FBR to question.</p>

<h2 id="credit">Getting It Back</h2>
<p>Because the tax is adjustable, it is not lost:</p>
<ol>
<li>Deposit it through a PSID on IRIS under section 147A each month it applies, and keep the challans.</li>
<li>Count it when working out your quarterly section 147 instalments; see {a(X["adv"], "advance tax for sole proprietors")}.</li>
<li>Claim the total as a tax credit in the annual return.</li>
<li>If credits exceed the tax due, apply for a refund under section 170.</li>
</ol>

<h2 id="avoid">How to Stay Outside Section 147A</h2>
<p>The protection is to be on the ATL on 30 June every year. Under section 181A and its rules, the list is built from people who file their income tax returns. In practice:</p>
<ul>
<li>File the return for every tax year by the due date (31 October 2026 for tax year 2026, as extended), so you appear on the next list.</li>
<li>If you are starting a business and registering with a province, get your NTN and file a return for the current tax year as soon as you can, even if the business has only just begun, rather than leaving it until the next season.</li>
<li>Check your status on FBR's ATL page or by SMS before each 30 June.</li>
</ul>
<p>Registration with the province itself stays important; for Punjab see {a(X["prasp"], "PRA registration for sole proprietors")}, and for Sindh and KP our {a(X["srb"], "SRB")} and {a(X["kpra"], "KPRA")} guides. The monthly provincial return is explained in {a(X["pstret"], "monthly provincial sales tax returns")}.</p>
""",
    faqs=[
        ("What is section 147A advance tax?",
         "Adjustable advance income tax of 3% of the turnover a provincial sales tax registered person declares to the provincial revenue authority, paid monthly when the provincial return is due."),
        ("Who is exempt from section 147A?",
         "Anyone whose name was on the Active Taxpayers List on 30 June of the previous tax year, under section 147A(8)."),
        ("Is the 3% under section 147A a final tax?",
         "No. It is adjustable: a credit against the year's income tax, counted for section 147 instalments, and refundable under section 170 if it exceeds the tax due."),
        ("I registered with PRA this year. Does 147A apply to me?",
         "It applies if you were not on the Active Taxpayers List on 30 June of the previous tax year. A new business that has never filed an income tax return is usually in that position."),
        ("Does section 147A apply to SRB and KPRA registered businesses too?",
         "Yes. It applies to every provincial sales tax registered person, whether registered with PRA, SRB, KPRA or BRA, unless the ATL exception in section 147A(8) applies."),
        ("What turnover is the 3% charged on?",
         "The turnover declared before the provincial revenue authority, that is, the turnover in your monthly provincial sales tax return."),
        ("Is section 147A paid to PRA or FBR?",
         "To FBR. It is federal income tax, even though it is measured on the turnover you declare to the province."),
    ],
    sources=[S_ITO, S_IRIS, S_ATL, S_PRA_A, S_KP],
    related=[(X["prasp"], "PRA registration for sole proprietors"), (X["atl"], "Active Taxpayers List"),
             (X["adv"], "Advance tax for sole proprietors"), (X["pstret"], "Monthly provincial sales tax returns")],
)
