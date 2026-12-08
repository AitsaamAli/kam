"""8 Dec 2026: s.153 rates from ITO First Schedule Part III Division III (amended to 30.06.2026):
(1)(b) goods: company 5%, other 5.5% (toll manufacturing 9% / 11%);
(2) services: (i) 7% listed services (IT/ITeS 4%), (ii) 15% independent professionals (doctors, lawyers, architects,
accountants, software engineers/developers working independently), (iii) 1.5% media advertising, (iv) 12% terminal/port
(companies), (v) 14% other services;
(3) contracts: sportspersons 15%, company 7.5%, other 8%.
Persons not on the ATL: higher rates (Tenth Schedule) - no number quoted. Idempotent."""
import re
R = "/home/user/kam/"
T = "Higher (Tenth Schedule)"
FIX = {
 "blogs/wht-rate-card-2026-27-pakistan.html": [
  ("<tr><td>153(1)(a)</td><td>Sale of Goods (Companies)</td><td>4%</td><td>8%</td></tr>",
   f"<tr><td>153(1)(a)</td><td>Sale of Goods (company 5%, others 5.5%)</td><td>5%–5.5%</td><td>{T}</td></tr>"),
  ("<tr><td>153(1)(c)</td><td>Contracts / Execution</td><td>7%</td><td>14%</td></tr>",
   f"<tr><td>153(1)(c)</td><td>Contracts / Execution (company 7.5%, others 8%)</td><td>7.5%–8%</td><td>{T}</td></tr>")],
 "blogs/hospital-clinic-tax-pakistan.html": [
  ("generally withholds 10% under Section 153(1)(b)", "withholds 15% under Section 153(1)(b) (independent professional services, Finance Act 2026)"),
  ("panel/consultant doctors face 10% WHT under Section 153 on their fee", "panel/consultant doctors face 15% WHT under Section 153(1)(b) on their fee"),
  ("The hospital withholds 10% under Section 153(1)(b) on the doctor's fee", "The hospital withholds 15% under Section 153(1)(b) on the doctor's fee"),
  ("The doctor claims this withheld amount as an adjustable tax credit when filing their own professional income return.",
   "The doctor declares the fee in their own return; under section 153(3) the amount withheld is a minimum tax on that fee."),
  ("claiming the WHT as an adjustable credit.", "and the WHT is a minimum tax on that income (section 153(3))."),
  ("The clinic withholds 10% under Section 153(1)(b) on the Rs. 6,000,000 paid to panel doctors — Rs. 600,000 —",
   "The clinic withholds 15% under Section 153(1)(b) on the Rs. 6,000,000 paid to panel doctors — Rs. 900,000 —")],
 "blogs/tax-for-contractors-pakistan-2026.html": [
  ("<tr><td>Execution of contracts (construction, civil work)</td><td>7% (company/AOP); 7% (individual)</td><td>14%</td>",
   f"<tr><td>Execution of contracts (construction, civil work)</td><td>7.5% (company); 8% (individual/AOP)</td><td>{T}</td>"),
  ("<tr><td>Supply of goods under contract</td><td>4% (company); 4% (individual/AOP)</td><td>8%</td>",
   f"<tr><td>Supply of goods under contract</td><td>5% (company); 5.5% (individual/AOP)</td><td>{T}</td>"),
  ("<tr><td>Services contracts (IT, consulting, professional)</td><td>8% (company); 10% (individual/AOP)</td><td>16% / 20%</td>",
   f"<tr><td>Services contracts (IT, consulting, professional)</td><td>4% IT/ITeS; 7% listed services; 15% independent professionals; 14% other</td><td>{T}</td>"),
  ("<tr><td>Sports/media events contracts</td><td>10%</td><td>20%</td>", f"<tr><td>Sportspersons (contracts)</td><td>15%</td><td>{T}</td>"),
  ("<td>Section 153(1)(a) — Supply rate</td><td>4%</td>", "<td>Section 153(1)(a) — Supply rate</td><td>5%</td>"),
  ("<td>Section 153(1)(b) — Services rate</td><td>8%</td>", "<td>Section 153(1)(b) — Services rate</td><td>4%–15% by service</td>"),
  ("<td>Split billing — supply portion at 4%, services at 8%</td><td>4%/8% on respective portions</td>",
   "<td>Split billing — supply portion at the goods rate, services at the services rate</td><td>5% / services rate on respective portions</td>"),
  ("<td>Section 153(1)(c) — Execution of contracts</td><td>7%</td>", "<td>Section 153(1)(c) — Execution of contracts</td><td>7.5%</td>"),
  ("governed by Section 153(1)(c) at 7%", "governed by Section 153(1)(c) at 7.5% (company) or 8% (others)"),
  ("governed by Section 153(1)(b) at 8-10%", "governed by Section 153(1)(b) at 4% (IT/ITeS) to 15% (independent professionals)")],
}
for p, reps in FIX.items():
    t = open(R + p, encoding="utf-8").read(); o = t
    for a, b in reps:
        t = t.replace(a, b)
    if t != o:
        t = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-08"', t)
        open(R + p, "w", encoding="utf-8").write(t)
    print(p, "changed" if t != o else "no change", sum(a in t for a, _ in reps), "patterns left")

# s.153(3) (read 8 Dec 2026): tax deducted under s.153(1)/(2) is MINIMUM tax for residents; exceptions: goods sold by a
# manufacturer company or a listed company (not minimum), contracts received by a listed company (adjustable).
P = R + "blogs/tax-for-contractors-pakistan-2026.html"
MIN = [
 ("For services contracts (IT, consulting), it is 8% for companies and 10% for individual/AOP service providers.",
  "For services, section 153(1)(b) rates run from 4% (IT/ITeS) and 7% (listed services) to 14% (other services) and 15% (independent professionals)."),
 ("Non-filers pay double these rates.", "Persons not on the Active Taxpayers List pay higher rates under the Tenth Schedule."),
 ("For individual contractors, construction contract WHT at 7% is a final tax.", "Under section 153(3) this deduction is a minimum tax."),
 ("For companies, all Section 153 WHT is adjustable against annual corporate tax.",
  "It is adjustable only where the contract payment is received by a company listed on a Pakistani stock exchange."),
 ("Is Section 153 WHT a final tax for contractors in Pakistan?", "Is Section 153 WHT a final or minimum tax for contractors in Pakistan?"),
 ("For individual contractors on construction and supply contracts, Section 153 WHT (7%/4%) is a final tax.",
  "Section 153(3) makes the tax deducted on contracts, services and supplies a minimum tax for resident persons."),
 ("For individual contractors and sole proprietors on construction and supply contracts, Section 153 WHT (7%/4%) is a final tax — no annual return is needed for that income.",
  "Section 153(3) makes the tax deducted on contracts, services and supplies a minimum tax for resident persons, so the return must still be filed and the deduction cannot be refunded below it."),
 ("For companies and AOPs, Section 153 WHT is adjustable — credited against annual corporate tax liability and refunded if it exceeds tax due.",
  "Exceptions: tax on contract payments received by a listed public company is adjustable, and tax on goods sold by a manufacturer company or a listed company is not minimum tax."),
 ("For companies and AOPs, Section 153 WHT is adjustable — it is credited against the annual corporate tax liability and refunded if it exceeds the tax due.",
  "Exceptions: tax on contract payments received by a listed public company is adjustable, and tax on goods sold by a manufacturer company or a listed company is not minimum tax."),
 ("Services WHT (8-10%) is adjustable for all types.", "Services WHT is also minimum tax."),
 ("must deduct Section 153 WHT at 7% when paying sub-contractors", "must deduct Section 153 WHT (7.5% to a company, 8% to others) when paying sub-contractors"),
 ("Individual sub-contractors receive the 7% WHT as a final tax.", "For the sub-contractor it is a minimum tax under section 153(3)."),
 ("Corporate sub-contractors receive it as an adjustable credit against their corporate return.",
  "Only a listed public company receiving the payment can adjust it."),
 ("5% (company) or 8% (others) — and for individual contractors, this is final tax.", "5% (company) or 8% (others) — and this is minimum tax under section 153(3)."),
 ("— and these WHTs are adjustable (not final) for both individuals and companies.", "— also minimum tax under section 153(3)."),
 ("— and these WHTs are adjustable for both individuals and companies.", "— also minimum tax under section 153(3)."),
 ("The rate is 7% for non-ATL (non-filers) and lower for filers depending on whether it is a supply or services contract.",
  "The rate depends on the payment: goods 5% / 5.5%, services 4% to 15%, contracts 7.5% / 8%; higher for persons not on the ATL."),
 ("the final vs adjustable distinction", "the minimum-tax rule in section 153(3)"),
 ("<td>Final for individuals; adjustable for companies/AOP</td>", "<td>Minimum tax (s.153(3)); adjustable only for listed companies on contracts</td>"),
 ("<td>Adjustable for all (credit against annual tax)</td>", "<td>Minimum tax (s.153(3))</td>"),
 ("<td>Adjustable</td>", "<td>Minimum tax (s.153(3))</td>"),
 ("Each progress billing payment from the client is subject to 7% Section 153 WHT deduction.",
  "Each progress billing payment from the client is subject to Section 153 WHT (7.5% company, 8% others)."),
 ("If the contractor is a company, this WHT accumulates as an adjustable credit.", "The total deducted is the contractor's minimum tax on that income (section 153(3))."),
 ("For individual contractors executing construction work, the 7% WHT on each billing is a final tax on that portion of income. No further income",
  "If the tax computed on the contractor's income is higher, the higher amount is paid. No lower income"),
 ("Clients often apply the higher services rate (8%) to mixed contracts when they should apply the supply rate (4%) to the material component.",
  "Clients often apply the services rate to the whole of a mixed contract when the material component should be at the goods rate (5% / 5.5%)."),
 ("Client deducts Section 153 WHT at 7% on construction billings from main contractor.",
  "Client deducts Section 153 WHT (7.5% company, 8% others) on construction billings from main contractor."),
 ("The 7% WHT deducted by the main contractor is final tax for individual sub-contractors.",
  "The WHT deducted by the main contractor is minimum tax for the sub-contractor (section 153(3))."),
 ("If a sub-contractor has only construction contract income (as an individual) taxed as final tax, no annual return is required — but filing is recommended for ATL status.",
  "A sub-contractor must still file the annual return: the deduction is a minimum tax, and filing keeps the sub-contractor on the ATL."),
 ("For corporate contractors (companies and AOPs), Section 153 WHT is adjustable and requires annual corporate return filing:",
  "Corporate contractors (companies and AOPs) file an annual return; Section 153 WHT is their minimum tax unless the company is listed:"),
 ("Many corporate contractors operate in a consistent refund position — their WHT credits (from 7% on all billings) exceed their actual 29% tax on modest net margins.",
  "Because the deduction is minimum tax, a contractor on thin margins can pay more than 29% of net profit: the excess is not refunded (listed companies excepted)."),
]
MIN += [
 ("For individual contractors, Section 153 WHT on execution of contracts and supply of goods is a <strong>final tax</strong> — they pay no additional income tax. For companies and AOPs, Section 153 WHT is <strong>adjustable</strong> — it is deducted at source but credited against the company's annual corporate tax liability. This is why individual contractors can operate with simpler books than corporate contractors.",
  "Under section 153(3), tax deducted on supplies, services and contracts is a <strong>minimum tax</strong> for resident persons: if tax on actual profit is higher, the higher amount is paid; if it is lower, the deduction is not refunded. Exceptions: contract payments received by a listed public company (<strong>adjustable</strong>) and goods sold by a manufacturer company or a listed company (not minimum tax)."),
 ("The total WHT credits reduce your corporate tax liability. If credits exceed tax due, you are entitled to a refund — apply for it in the return submission.",
  "Section 153 deductions are minimum tax (section 153(3)): they cover the tax on that income, and an excess over tax on actual profit is not refunded unless the company is listed."),
 ("If Section 153 WHT credits exceed", "If Section 153 WHT credits of a listed company exceed"),
 (" This creates working capital issues because FBR refund processing can take months.", ""),
 ("they must also deduct Section 153 WHT at 7% when paying sub-contractors.", "they must also deduct Section 153 WHT (7.5% to a company, 8% to others) when paying sub-contractors."),
 ("where 7% on gross billing creates a very large overpayment position", "where minimum tax on gross billing is far above tax on actual profit"),
]
t = open(P, encoding="utf-8").read(); o = t
for a, b in MIN:
    t = t.replace(a, b)
if t != o:
    open(P, "w", encoding="utf-8").write(t)
print("contractors minimum-tax fixes:", sum(a in o for a, _ in MIN), "applied")

# Pass 2: other pages with pre-2026 s.153 tables (goods 4/4.5%, services 7-11%/8%, contracts 7%).
CELL = re.compile(r'(<td[^>]*>)([^<]*)(</td>)')
def row_fix(t, label_re, vals):
    """Replace the numeric cells of table rows whose text matches label_re with vals (in order)."""
    def fx(m):
        row = m.group(0); cells = CELL.findall(row); out = row
        nums = [c for c in cells if re.fullmatch(r'\s*~?[\d.]+%(–[\d.]+%)?\s*', c[1])]
        for c, v in zip(nums, vals):
            out = out.replace(c[0] + c[1] + c[2], c[0] + v + c[2], 1)
        return out
    return re.sub(r'<tr>(?:(?!</tr>).)*?' + label_re + r'(?:(?!</tr>).)*?</tr>', fx, t, flags=re.S)
G, S, C = ["5%–5.5%", T], ["4%–15%", T], ["7.5%–8%", T]
PASS2 = {
 "withholding-tax.html": [(r'Sec\. 153\(1\)\(a\)', G), (r'Sec\. 153\(1\)\(b\)', S), (r'Sec\. 153\(1\)\(c\)', C)],
 "blogs/contractor-tax-pakistan-2026.html": [(r'Contract Execution</td>', C), (r'Sale of Goods \(Supplier\)', G), (r'Services Rendered</td>', S)],
 "blogs/withholding-tax-on-contracts-pakistan.html": [(r'Execution of a contract \(general', C), (r'Sale of goods component', G), (r'Services component within', S)],
 "blogs/withholding-tax-on-services-pakistan.html": [(r'Services rendered to a prescribed person \(general\)', S), (r'Sale of goods to a prescribed person', G), (r'<td>Execution of a contract</td>', C)],
 "blogs/withholding-tax-pakistan-2026.html": [(r'Sale of goods \(by company\)', ["5%", T]), (r'<td>Rendering of services</td>', S)],
}
TEXT2 = [
 ("filer ke liye approximately 7%, non-filer ke liye 14%.", "company ke liye 7.5%, baqi ke liye 8% (ATL par na hon to zyada, Tenth Schedule)."),
 ("filer ~7%, non-filer ~14% — client deduct karta hai. Ye adjustable tax hai.",
  "company 7.5%, baqi 8% (ATL se bahar zyada) — client deduct karta hai. Section 153(3) ke tehat ye minimum tax hai."),
 ("WHT on services rendered to a prescribed person is 8% for filers and 14.5% for non-filers under the general rate, though IT/ITeS exports, transport, advertising, and specified professional services carry their own separate rates.",
  "WHT on services under section 153(1)(b) is 14% for other services, 7% for listed services such as transport and advertising, 4% for IT/ITeS and 15% for independent professionals (Finance Act 2026); higher for persons not on the ATL."),
 ("Section 153 rates: 7% for filers on services, 14% for non-filers. For supply of goods: 4.5% filers, 9% non-filers.",
  "Section 153 rates (Finance Act 2026): services 4% (IT/ITeS), 7% (listed services), 14% (other) or 15% (independent professionals); goods 5% (company) / 5.5% (others); contracts 7.5% / 8%. Higher for persons not on the ATL."),
 ("For example, WHT on services is 7% for filers vs 14% for non-filers.", "For example, persons not on the Active Taxpayers List pay higher section 153 rates under the Tenth Schedule."),
 ("Supply of goods: 4.5% deducted by purchasing companies", "Supply of goods: 5% (company) / 5.5% (others) deducted by purchasing companies"),
 ("The general rate for execution of a contract is 7% for filers and 14.5% for non-filers,",
  "The rate for execution of a contract is 7.5% for companies and 8% for others (higher for persons not on the ATL),"),
 ("is withheld at 7% for filers and 14.5% for non-filers under Section 153(1)(c)", "is withheld at 7.5% (company) or 8% (others) under Section 153(1)(c)"),
 ("WHT on services rendered to a prescribed person is 8% for filers and 14.5% for non-filers under the general rate, though several service categor",
  "WHT on services under section 153(1)(b) is 14% for other services, 7% for listed services, 4% for IT/ITeS and 15% for independent professionals, though several service categor"),
 ("rather than assuming the general 8%/14.5% figures apply.", "rather than assuming the general 14% figure applies."),
 ("— 8% for filers and 14.5% for non-filers on services,", "— 4% to 15% on services depending on the service,"),
 ("<td>Panel/consultant doctor fees</td><td>Section 153(1)(b)</td><td>10% of professional fee</td>",
  "<td>Panel/consultant doctor fees</td><td>Section 153(1)(b)</td><td>15% of professional fee</td>"),
 ("on execution of contracts (construction) is 7%. For supply of goods contracts, it is 4%.",
  "on execution of contracts (construction) is 7.5% for companies and 8% for others. For supply of goods, it is 5% / 5.5%."),
 ("<td>No — this is the final tax, no further liability</td>", "<td>Minimum tax: no refund below it; pay more if tax on actual income is higher</td>"),
]
for p, rules in PASS2.items():
    t = open(R + p, encoding="utf-8").read(); o = t
    for lab, vals in rules:
        t = row_fix(t, lab, vals)
    for a, b in TEXT2:
        t = t.replace(a, b)
    if t != o:
        t = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-08"', t); open(R + p, "w", encoding="utf-8").write(t)
    print("pass2", p, t != o)
for p in ["fbr-registration-new-business-pakistan.html", "blogs/hospital-clinic-tax-pakistan.html", "blogs/tax-for-contractors-pakistan-2026.html", "blogs/withholding-tax-pakistan-2026.html"]:
    t = open(R + p, encoding="utf-8").read(); o = t
    for a, b in TEXT2:
        t = t.replace(a, b)
    if t != o:
        open(R + p, "w", encoding="utf-8").write(t); print("text2", p)
