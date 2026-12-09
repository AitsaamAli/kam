"""9 Dec 2026, P0-2: five Lahore service/area pages (about 600 words each) shared one 105-word deadline note and a
55-word intro word for word (pair overlap 25-28%). Each page gets its own wording, tied to its service.
Facts: TY2026 deadline extended to 31 Oct 2026; s.182 (higher of 0.1% of tax payable or Rs 1,000/day, max 200%,
min Rs 10,000 salaried 75%+ / Rs 50,000 others); s.182A ATL surcharge Rs 25k/50k/100k; s.116 wealth statement. Idempotent."""
R = "/home/user/kam/"
OLD_D = ("<p>The Tax Year 2026 return deadline for individuals and AOPs was extended to 31 October 2026 and has now passed. A late return can still be filed on IRIS. "
         "Under Section 182 the late-filing penalty is the higher of 0.1% of tax payable or Rs 1,000 per day, up to 200% of tax payable, minimum Rs 10,000 for salaried individuals and Rs 50,000 for others. "
         "Joining the Active Taxpayers List after the due date also needs the Section 182A surcharge: Rs 25,000 for individuals, Rs 50,000 for AOPs and Rs 100,000 for companies.")
OLD_I = ("Kamboh Associates provides expert tax and FBR compliance services for all residents and businesses in Lahore, Pakistan. Whether you need NTN registration, income tax filing, wealth statement preparation, or help responding to FBR notices, our qualified consultants handle everything remotely. No office visit required. Just WhatsApp your documents to 0328-4675162 and we begin immediately.")
NEW = {
 "income-tax-return-filing-lahore.html": (
  "<p>Missed 31 October 2026? That was the extended Tax Year 2026 due date, and IRIS still accepts the return after it. What changes is the cost: section 182 charges the higher of 0.1% of tax payable or Rs 1,000 a day, capped at 200% of tax payable, with a floor of Rs 10,000 where salary is 75% or more of income and Rs 50,000 for everyone else. Section 182 also reduces the penalty for returns filed within one, two or three months of the due date, so the sooner the better.",
  "For Lahore salaried staff, shopkeepers and professionals we prepare and submit the annual return on IRIS from your documents. Send your CNIC, salary certificate or business figures on WhatsApp 0328-4675162; no office visit is needed."),
 "wealth-statement-consultant-lahore.html": (
  "<p>A wealth statement under section 116 goes in with the return, so it shares the Tax Year 2026 due date: 31 October 2026, now passed. You can still submit both on IRIS. The late return attracts the section 182 penalty (the higher of 0.1% of tax payable or Rs 1,000 a day, up to 200% of tax payable; minimum Rs 10,000 for mainly salaried filers, Rs 50,000 for others), so reconcile assets and expenses carefully once rather than revising later.",
  "We prepare wealth statements for Lahore families, property owners and business people: assets, liabilities, household expenses and the reconciliation that FBR checks first. Share your bank statements and property papers on WhatsApp 0328-4675162; the work is done remotely."),
 "atl-registration-lahore.html": (
  "<p>To appear on the Active Taxpayers List for Tax Year 2026, the return had to be filed by 31 October 2026 (the extended date). A return filed after that still gets you onto the ATL, but only after paying the section 182A surcharge: Rs 25,000 for an individual, Rs 50,000 for an AOP and Rs 100,000 for a company. The late return also carries the section 182 penalty, so check both amounts before you file.",
  "ATL status lowers the tax you pay on property deals, bank profit and cash withdrawals in Lahore. We file the return, pay any surcharge with you and confirm your name on the list. Start on WhatsApp 0328-4675162; no office visit needed."),
 "tax-consultant-cavalry-ground-lahore.html": (
  "<p>Cavalry Ground residents who did not file for Tax Year 2026 by 31 October 2026 can still file on IRIS. Expect the section 182 late-filing penalty (higher of 0.1% of tax payable or Rs 1,000 per day, at most 200% of tax payable) and, if you want back on the Active Taxpayers List, the section 182A surcharge of Rs 25,000 for an individual.", None),
 "tax-consultant-shadman-lahore.html": (
  "<p>For Shadman households and shop owners, the Tax Year 2026 due date (31 October 2026, after FBR's extension) has passed. A late return is still accepted on IRIS; the cost is the section 182 penalty, with a minimum of Rs 10,000 for mainly salaried filers and Rs 50,000 for business filers, plus the section 182A surcharge (Rs 25,000 individual, Rs 50,000 AOP) to rejoin the ATL.", None),
}
for f, (d, i) in NEW.items():
    t = open(R + f, encoding="utf-8").read(); o = t
    t = t.replace(OLD_D, d)
    if i:
        t = t.replace(OLD_I, i)
    if t != o:
        open(R + f, "w", encoding="utf-8").write(t)
    print(f, "changed" if t != o else "no change", "| old intro left:", OLD_I in t, "| old note left:", OLD_D in t)
