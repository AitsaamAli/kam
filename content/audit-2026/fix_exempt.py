"""8 Dec 2026: body claims of an 'IT export exemption' (zero tax, full refund of bank deduction, 'exempt category') are
false since Finance Act 2021/2022 (clause 133 and s.65F(1)(c) omitted). The law: s.154A final tax, 0.25% PSEB-registered
IT/ITeS exporters, 1% other services exports; social media revenue s.154B 5% (minimum tax for residents).
Testimonial text is kept (owner rule). Keyword phrases in titles/metas are left. Idempotent."""
import glob, re
R = "/home/user/kam/"
LI = '<li style="font-size:.95rem;color:var(--text-2);list-style:decimal;line-height:1.7">'
REPL = [
 # payoneer refund section
 ('<p>If your income qualifies for IT export exemption (zero tax due) but your bank deducted 1% WHT throughout the year, you are entitled to a full refund:</p>',
  '<p>There is no full exemption: section 154A makes the bank deduction on export proceeds a final tax (0.25% for PSEB-registered IT/ITeS exporters, 1% for other services exports). What you can check:</p>'),
 (LI + 'Get WHT deduction certificates from your Pakistani bank</li>', LI + 'Get the tax deduction certificates from your Pakistani bank</li>'),
 (LI + 'File your annual income tax return declaring IT export exempt income</li>', LI + 'Check the rate: if you are registered with PSEB, show your certificate to the bank so the 0.25% rate is applied</li>'),
 (LI + 'Enter WHT amounts paid under "Tax Already Paid / Credits"</li>', LI + 'File your return declaring the export proceeds under the final tax regime (section 154A) with the tax deducted</li>'),
 (LI + 'Tax due = Rs. 0 but WHT paid = Rs. X → refund of Rs. X becomes due</li>', LI + 'Filing the return is a condition for the tax to be final (section 154A(2))</li>'),
 (LI + 'Submit refund application via IRIS. Refund processed to your registered bank account.</li>', LI + 'If you opt out of final taxation for the year (section 154A(3)), the deduction is claimed against tax at normal rates instead</li>'),
 ('Even if the income itself is exempt, you must still declare', 'Even if the income has already borne final tax, you must still declare'),
 ('File your annual income tax return declaring IT export exempt income', 'File your annual income tax return declaring export proceeds under section 154A'),
 # youtube
 ('Jawab haan hai &mdash; lekin sahi tarike se file karne par IT export exemption bhi milti hai.', 'Jawab haan hai &mdash; July 2026 se bank YouTube revenue par 5% kaat-ta hai (section 154B).'),
 ('aur IT export exemption se Pakistan tax bhi significantly reduce ho sakta hai.', 'aur Pakistan mein July 2026 se bank 5% kaat-ta hai (section 154B, residents ke liye minimum tax).'),
 ('Expenses deduct karein. IT export exemption claim karein if eligible.', 'Expenses deduct karein. Bank ka 5% (section 154B) tax paid mein show karein.'),
 # ai business
 ('IT export exemption ke under significantly exempt ho sakti hai.', 'section 154A ke tehat 0.25% (PSEB-registered) ya 1% final tax par aati hai.'),
 ('aur payment banking channel se aaye, IT export exemption apply ho sakti hai.', 'aur payment banking channel se aaye, section 154A (0.25% PSEB / 1%) apply hota hai.'),
 ('and claim IT export exemption on qualifying revenue.', 'and declare export proceeds under section 154A (0.25% PSEB / 1% final tax).'),
 ('&mdash; IT export exemption available', '&mdash; section 154A: 0.25% (PSEB) / 1%'),
 ('&mdash; eligible for IT export exemption if via banking channel', '&mdash; section 154A rate (0.25% PSEB / 1%) if via banking channel'),
 ('required for IT export exemption.', 'required for the 0.25% rate under section 154A.'),
 # fiverr / upwork / freelancer steps
 ('IT export exemption/SRO benefit claim karein.', 'section 154A final tax (0.25% PSEB / 1%) ke tehat declare karein.'),
 ('IT export exemption claim karein agar eligible.', 'Export proceeds section 154A final tax mein declare karein.'),
 ('Even though most Fiverr income is IT export exempt, track your expenses', 'Even though most Fiverr export proceeds bear final tax under section 154A, track your expenses'),
 ('claim deductions and IT export exemption.', 'claim deductions and declare export proceeds under section 154A.'),
 ('IT export exemption apply hone ke baad effective rate bahut kam ho jata hai.', 'PSEB registration ke saath section 154A ka rate sirf 0.25% hai (warna 1%).'),
 ('Your total gross income (from all sources) must be declared &mdash; even if IT export exempt', 'Your total gross income (from all sources) must be declared &mdash; even export proceeds taxed under section 154A'),
 ('Mera sara income IT export exempt hai — kya wealth statement filed karni chahiye?', 'Meri sari income par section 154A ka final tax kat chuka hai — kya wealth statement file karni chahiye?'),
 ('chahe income exempt ho. Exempt income return mein declare karo (exempt category mein)', 'chahe income par final tax kat chuka ho. Yeh income return mein final tax regime mein declare karo'),
 ('exempt income bhi return mein declare karna zaroori hai. IRIS mein IT export exempt income alag column mein show karo. Non-declaration of exempt income',
  'final tax wali income bhi return mein declare karna zaroori hai. IRIS mein section 154A ki export proceeds final tax regime mein show karo. Non-declaration'),
 ('Foreign client income: IT export exempt category.', 'Foreign client income: section 154A final tax (0.25% PSEB / 1%).'),
 (' (building automation for clients): IT export exempt when from foreign clients', ' (building automation for clients): section 154A final tax (0.25% PSEB / 1%) when from foreign clients'),
 (' (foreign subscribers paying for your tool): Also potentially IT export exempt &mdash;', ' (foreign subscribers paying for your tool): also section 154A export proceeds &mdash;'),
 (' &mdash; IT export exempt if conditions met, otherwise normal slabs.', ' &mdash; section 154A final tax (0.25% PSEB / 1%) if it is export of services, otherwise normal slabs.'),
 ('Digital products income par IT export exemption possible hai.', 'Digital products/software export proceeds par section 154A lagta hai (0.25% PSEB / 1%).'),
 ('IT export exemption: digital products (templates, software, SaaS) qualify ho sakti hain', 'Section 154A: software/SaaS export proceeds par 0.25% (PSEB) ya 1%'),
 ('100% foreign clients &mdash; IT export exemption fully applicable, PSEB registered, maximum tax benefits', '100% foreign clients &mdash; PSEB registered, 0.25% final tax under section 154A'),
 ('Local revenue ka IT export exemption nahi milta', 'Local revenue par section 154A ka 0.25% nahi milta'),
 ('you can minimize your taxes legally through the IT export exemption and other available reliefs.', 'you can minimize your taxes legally through the section 154A rate (0.25% with PSEB) and other available reliefs.'),
 ('loses IT export exemption eligibility', 'loses the section 154A reduced rate'),
 # twitch / creators: s.154B is 5%; off-ATL rate not quoted
 ('IT export tax treatment ke under significantly exempt ho sakti hai.', 'section 154A ke tehat 0.25% (PSEB-registered) ya 1% final tax par aati hai.'),
 ('taxable, but often significantly exempt under IT export rules when channeled correctly.', 'taxable; software and IT export proceeds bear final tax under section 154A (0.25% with PSEB, otherwise 1%) when channelled through a Pakistani bank.'),
 ('— 5% for filers, 10% for non-filers, deducted', '— 5% under section 154B where it applies, deducted'),
 ('— 5% for tax filers, 10% for non-filers.', '— 5% under section 154B.'),
 ('— 5% for filers, 10% for non-filers —', '— 5% under section 154B (minimum tax for residents) —'),
 ('automatic bank withholding (5%/10%) applies', 'automatic bank withholding (5%, section 154B) applies'),
]
n = 0
for p in glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html"):
    if p.endswith("testimonials.html"):
        continue
    t = open(p, encoding="utf-8").read(); o = t
    for a, b in REPL:
        t = t.replace(a, b)
    if t != o:
        open(p, "w", encoding="utf-8").write(t); n += 1; print(p[len(R):])
print("changed", n)
