"""P0 fix (8 Dec 2026): 'SRO 1125(I)/2023' was cited on 8 pages for a '100% income tax exemption' on IT exports
('income tax zero karo', 'PSEB not needed'). No FBR source for that S.R.O. could be found (only this site cites it), and the
ITO amended to 30.06.2026 contradicts it: Second Schedule clause (133) (IT export exemption) was omitted by the Finance Act
2021 and s.65F(1)(c) (100% IT export credit) by the Finance Act 2022. The law in force (read 8 Dec 2026):
- s.154A(1)(a) + First Schedule Part III Division IVA: banks deduct 0.25% of export proceeds of computer software, IT services
  and IT-enabled services where the exporter is registered with and certified by PSEB (tax years 2024 to 2029; Finance Act
  2026 replaced 2026 with 2029); any other export of services 1%.
- s.154A(2): final tax once the return (and, where required, withholding statements) is filed; sales tax return condition
  does not apply to the PSEB IT exporter. s.154A(3): a person may opt out of final taxation each year in the return.
- s.2(30AD) IT services; s.2(30AE) IT-enabled services (lists).
- s.154B (Finance Act 2026): 5% on social media platform revenue, minimum tax for residents.
The export-services page body is rewritten at the same URL (it was built on the S.R.O.); other pages get sentence fixes.
Idempotent."""
import json, re

R = "/home/user/kam/"
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
SRC = f'<a href="{ITO}" target="_blank" rel="noopener">Income Tax Ordinance 2001 (amended to 30 June 2026)</a>'
P = "export-services-tax-exemption-pakistan.html"

FAQ = [
 ("Is there a 100% income tax exemption on IT exports in 2026?",
  "No. The old exemptions were removed: Second Schedule clause (133) by the Finance Act 2021 and the 100% credit in section 65F(1)(c) by the Finance Act 2022. In 2026 IT exports are taxed through section 154A: 0.25% of the export proceeds for PSEB-registered exporters, 1% for other services exports."),
 ("Do I need PSEB registration for the 0.25% rate?",
  "Yes. Section 154A(1)(a) applies the 0.25% rate only where the exporter of software, IT or IT-enabled services is registered with and certified by the Pakistan Software Export Board. Without it, services export proceeds are taxed at 1%."),
 ("Is the 0.25% a final tax?",
  "Yes, once the conditions in section 154A(2) are met: the return has been filed and, where required, withholding statements. A person can instead opt out of final taxation each year when filing the return (section 154A(3))."),
 ("How long does the 0.25% rate last?",
  "For tax years 2024 to 2029. The Finance Act 2026 replaced 2026 with 2029 in Division IVA of Part III of the First Schedule."),
 ("Does YouTube or TikTok income get the 0.25% rate?",
  "No. Since 1 July 2026 revenue from social media platforms has its own section, 154B: the bank deducts 5%, and for a resident it is a minimum tax."),
]

BODY = f'''<p class="article-lead">Pakistani IT exporters, <a href="https://kambohassociates.com/fiverr-income-tax-pakistan" title="freelancer tax Pakistan">freelancers</a> and software companies often read that IT export income is "100% tax-free". That is no longer the law. This guide sets out what the Income Tax Ordinance actually says in 2026: who pays 0.25%, who pays 1%, when the tax is final, and how to declare it. Checked against the {SRC} on 8 December 2026.</p>
<div class="tldr-box"><div>Short answer</div><p>Exporters of software, IT and IT-enabled services who are registered with PSEB have 0.25% of their export proceeds deducted by the bank under section 154A, for tax years 2024 to 2029. Other services exports are taxed at 1%. The tax is final once the return is filed. There is no 100% exemption in 2026.</p></div>

<h2 id="what-is-sro">The Law in 2026: Section 154A, Not an Exemption</h2>
<p>Section 154A of the Income Tax Ordinance makes every bank (authorised dealer in foreign exchange) deduct tax when it realises foreign exchange proceeds from exports of services. The rates are in Division IVA of Part III of the First Schedule:</p>
<div style="overflow-x:auto"><table><thead><tr><th>Exporter</th><th>Rate on export proceeds</th><th>Legal basis</th></tr></thead><tbody>
<tr><td>Computer software, IT services or IT-enabled services, exporter registered with and certified by PSEB</td><td>0.25% (tax years 2024 to 2029)</td><td>s.154A(1)(a), Division IVA, S. No. 1</td></tr>
<tr><td>Any other export of services (technical services, consultancy, design and similar services rendered outside Pakistan)</td><td>1%</td><td>s.154A(1)(b), Division IVA, S. No. 2</td></tr>
<tr><td>Revenue from YouTube, Facebook, Instagram, TikTok or similar platforms (from 1 July 2026)</td><td>5%, minimum tax for residents</td><td>s.154B, Division IIIAB</td></tr>
</tbody></table></div>
<div class="highlight-box">
  <div class="highlight-box-title">What happened to the exemption?</div>
  <p>Second Schedule clause (133), which exempted IT export income, was omitted by the Finance Act 2021. The 100% tax credit for IT exports in section 65F(1)(c) was omitted by the Finance Act 2022. Since then the 0.25% rate under section 154A is the concession. Claims of a "zero tax" exemption describe the old law.</p>
</div>

<h2 id="qualifying-services">Which Services Count as IT and IT-Enabled Services?</h2>
<p>Section 2(30AD) says IT services include, but are not limited to, software development, software maintenance, system integration, web design, web development, web hosting and network design. Section 2(30AE) says IT-enabled services include, but are not limited to, inbound or outbound call centres, medical transcription, remote monitoring, graphics design, accounting services, HR services, telemedicine centres, data entry operations, cloud computing services, data storage services, locally produced television programmes and insurance claims processing.</p>
<p>Other services sold abroad, such as consultancy, writing or marketing work that falls outside these lists, are export of services at 1%. Whether a particular service fits the IT or IT-enabled definitions is decided on its facts, and PSEB certification is part of the test.</p>

<h2 id="not-qualifying">What Does Not Get the 0.25% Rate?</h2>
<div class="warn-box"><i class="fas fa-exclamation-triangle"></i><p><strong>Not at 0.25%:</strong> (1) IT exporters not registered with and certified by PSEB (1%). (2) Services to Pakistani clients (normal rates; section 153 withholding where the payer is a withholding agent). (3) Export of goods (section 154, 1.25% after the Finance Act 2026). (4) Social media platform revenue (section 154B, 5%). (5) Income that never passes through a Pakistani bank, which is still taxable and must be declared.</p></div>

<h2 id="banking-channel">The Banking Channel and Your Records</h2>
<p>The deduction under section 154A happens when a Pakistani bank realises the foreign exchange, so the money has to arrive through a bank account in Pakistan, directly or through a payment service that pays into it. Keep for each payment:</p>
<div class="doc-list">
  <div class="doc-item"><i class="fas fa-check-circle"></i> Invoice or contract with the foreign client</div>
  <div class="doc-item"><i class="fas fa-check-circle"></i> Bank credit advice or certificate of the deduction</div>
  <div class="doc-item"><i class="fas fa-check-circle"></i> Payoneer / Wise / platform statement matching the credit</div>
  <div class="doc-item"><i class="fas fa-check-circle"></i> PSEB registration certificate (for the 0.25% rate)</div>
</div>

<h2 id="how-to-claim">How to Declare IT Export Income in the Return</h2>
<ul>
  <li><strong>Step 1:</strong> Total the export proceeds credited during the tax year (1 July to 30 June) and the tax the bank deducted.</li>
  <li><strong>Step 2:</strong> In IRIS, declare the proceeds under the final tax regime for section 154A and enter the tax deducted.</li>
  <li><strong>Step 3:</strong> If you choose to opt out of final taxation for the year (section 154A(3)), declare the income as business income at normal rates instead and claim the deduction as tax paid.</li>
  <li><strong>Step 4:</strong> File the return and, if you are a withholding agent, your withholding statements: these are conditions for the tax to be final (section 154A(2)).</li>
  <li><strong>Step 5:</strong> Show the money received in your wealth statement (section 116) so your bank balance reconciles.</li>
</ul>
<div class="info-box"><i class="fas fa-info-circle"></i><p><strong>Keep records:</strong> FBR can ask for proof that proceeds were export proceeds and that you were PSEB-registered when they were received. Keep invoices, bank advices and the PSEB certificate together for each tax year.</p></div>

<p class="official-sources"><strong>Official sources:</strong> {SRC}: sections 2(30AD), 2(30AE), 65F, 154A, 154B; First Schedule Part III Divisions IIIAB and IVA; Second Schedule clause (133) footnote. <a href="https://www.fbr.gov.pk/" rel="noopener" target="_blank">Federal Board of Revenue</a>. Checked 8 December 2026.</p><h2 id="faqs">Frequently Asked Questions</h2>
<div class="faq-list">
''' + "\n".join(f'  <div class="faq-item"><div class="faq-q" onclick="toggleFAQ(this)">{q}<i class="fas fa-plus"></i></div><div class="faq-a">{a}</div></div>' for q, a in FAQ) + '''
</div>

<div class="article-cta">
  <h3>IT Export Tax Filing &mdash; Kamboh Associates</h3>
  <p>We check that your bank applied the right rate, declare your export proceeds correctly under section 154A and file your return and wealth statement. Fixed fee confirmed before work starts.</p>
'''


def main():
    t = open(R + P, encoding="utf-8").read()
    if "The Law in 2026: Section 154A" not in t:
        a = t.find('<p class="article-lead">')
        b = t.find('  <div class="cta-btns">', a)
        t = t[:a] + BODY + t[b:]
        t = t.replace("Export Services Tax Exemption Pakistan 2026 &mdash; SRO 1125 Complete Guide",
                      "Export Services Tax Pakistan 2026 &mdash; Section 154A Guide")
        t = t.replace("Export services tax exemption Pakistan 2026 &mdash; complete SRO 1125(I)/2023 guide, IT export eligibility, qualifying services, banking channel, how to claim exemption. Kamboh Associates.",
                      "Export services tax Pakistan 2026: section 154A rates (0.25% for PSEB-registered IT exporters, 1% others), why the old IT exemption ended, and how to file.")
        t = t.replace("IT%20export%20exemption%20claim%20mein%20help%20chahiye.", "IT%20export%20tax%20filing%20mein%20help%20chahiye.")

        def faq(m):
            d = json.loads(m.group(1))
            d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]
            return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
        t = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', faq, t, count=1, flags=re.S)
        t = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-08"', t)
        open(R + P, "w", encoding="utf-8").write(t)
        print(P, "rewritten")
    REPL = [
     ("SRO 1125(I)/2023 ke under, IT/digital services export income (jo Fiverr type work hai) par significant tax relief available hai &mdash; jab income designated Pakistani bank channel se aaye.",
      "Section 154A ke tehat services export proceeds par bank 1% kaat-ta hai; software, IT ya IT-enabled services ke PSEB-registered exporter par 0.25% (tax year 2029 tak). Income Pakistani bank mein aani chahiye."),
     ("SRO 1125(I)/2023 ke under IT/software export income par tax relief available hai.",
      "Section 154A ke tehat IT/software export proceeds par 0.25% lagta hai agar aap PSEB-registered hain, warna 1%."),
     ("SRO 1125(I)/2023 ke under qualified IT export income par exemption/reduced rate available hai jab income designated Pakistani bank channel se aaye.",
      "Section 154A ke tehat PSEB-registered IT exporters par 0.25% aur baqi services exports par 1% lagta hai, jab income Pakistani bank mein aaye."),
     ("SRO 1125(I)/2023 ke under qualified IT/digital services export income par tax relief available hai. Condition: income designated Pakistani bank se receive honi chahiye.",
      "Section 154A ke tehat IT/digital services export proceeds par 0.25% (PSEB-registered) ya 1% lagta hai. Condition: income Pakistani bank mein receive ho."),
     ("Fiverr, Upwork, foreign client IT services → 100% income tax EXEMPT under SRO 1125(I)/2023",
      "Fiverr, Upwork, foreign client IT services → 0.25% under section 154A if PSEB-registered, otherwise 1% (no 100% exemption since 2022)"),
     ("If you receive IT export income (Fiverr, Upwork, foreign clients) via Payoneer, it qualifies for the SRO 1125 IT export exemption &mdash; making it income tax exempt.",
      "If you receive IT export income (Fiverr, Upwork, foreign clients) via Payoneer into a Pakistani bank, section 154A applies: 0.25% if you are registered with PSEB, otherwise 1%. It is not tax-exempt."),
     ("Haan, AI agencies SRO 1125(I)/2023 ke under IT export exemption ke liye eligible hain kyunke AI services IT/software services ki category mein aati hain.",
      "AI agencies ki software/IT export income section 154A mein aati hai: PSEB-registered ho to 0.25%, warna 1%. Exemption ab nahi hai (2022 mein khatam)."),
     ("Income from foreign AI clients via banking channel &mdash; significant income tax exemption under SRO 1125",
      "Income from foreign AI clients via banking channel &mdash; 0.25% under section 154A if PSEB-registered, otherwise 1%"),
     ("exemption under SRO 1125(I)/2023 and the income tax treatment of your revenue.", "rate under section 154A and the income tax treatment of your revenue."),
     ("making them eligible for significant tax benefits under SRO 1125.", "so export proceeds can get the 0.25% rate under section 154A if the business is registered with PSEB."),
     ("IT export exemption SRO 1125(I)/2023 ke under qualified digital services agencies ke liye apply ho sakta hai.",
      "Digital services agencies ke export proceeds par section 154A lagta hai: PSEB-registered IT/ITeS exporter ho to 0.25%, warna 1%."),
     ("yeh IT-enabled services export hai. SRO 1125(I)/2023 ke under ", "yeh services export hai. Section 154A ke tehat "),
     ("Yeh Pakistan mein software houses ka sabse bada tax advantage hai. SRO 1125(I)/2023 ke under, ",
      "Yeh Pakistan mein software houses ka sabse bada tax advantage hai. Section 154A ke tehat, "),
     ("IT export income is 100% tax-exempt via PSEB. 0.25% WHT for filers.", "PSEB-registered IT exporters: 0.25% final tax under section 154A."),
    ]
    import glob
    n = 0
    for p in glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html"):
        t = open(p, encoding="utf-8").read(); o = t
        for a, b in REPL:
            t = t.replace(a, b)
        if t != o:
            open(p, "w", encoding="utf-8").write(t); n += 1
    left = sorted({p[len(R):] for p in glob.glob(R + "**/*.html", recursive=True) if "/content/" not in p and "1125" in open(p, encoding="utf-8").read()})
    print("pages with sentence fixes", n, "| still mention 1125:", left)


if __name__ == "__main__":
    main()
