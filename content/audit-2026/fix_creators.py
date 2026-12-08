"""P0 fix (8 Dec 2026): social media creator income. Facts read 8 Dec 2026 in the ITO amended to 30.06.2026:
- s.154B (inserted by the Finance Act 2026): banks and non-banking financial institutions deduct tax at the time of credit
  of revenues received from social media platforms (YouTube, Facebook, Instagram, TikTok or similar), including payments
  through intermediaries such as online payment service providers. Rate: 5% (First Schedule Part III Division IIIAB).
  s.154B(3): minimum tax for a resident; final tax for a non-resident without a PE in Pakistan.
- s.153(1)(b) services, First Schedule Part III Division III para (2), after the Finance Act 2026: 7% for listed services
  incl. advertising services (other than by print or electronic media); 15% independent professional services; 1.5%
  payments to print/electronic media for advertising; 14% other services. Adjustable.
- s.231AB: 0.8% on cash withdrawals above Rs 50,000 a day by persons not on the ATL (CLAUDE.md).
Pages had: 0.25% 'final' WHT on AdSense/TikTok/Meta, 'Section 153' for platform income, 'no local withholding', brand deal
WHT 3-6% / 10% / '7% filer 14% non-filer', 'SRO 1125(I)/2023' (not verified), banking WHT 1%/2%. A dated update box is added
at the top of the core creator pages. Idempotent (marker ka-154b)."""
import re

R = "/home/user/kam/"
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
L = 'style="color:#B45309;font-weight:600;text-decoration:underline"'
BOX = ('<div class="ka-update ka-154b" style="background:#FFFBEB;border:1px solid #F59E0B;border-radius:10px;padding:10px 14px;'
       'margin:12px 0 18px;color:#1E293B;font-size:.9rem;line-height:1.6"><strong>Finance Act 2026 update (checked 8 December 2026):</strong> '
       'from 1 July 2026 your bank deducts <strong>5%</strong> under section 154B when revenue from a social media platform (YouTube, '
       'Facebook, Instagram, TikTok or a similar platform) is credited to your account, including through a payment service provider. '
       'For a Pakistan resident this is a <strong>minimum tax</strong>: the income still goes into your return at the normal rates, and the 5% '
       'is the least you pay. Brand deals paid by Pakistani companies fall under section 153 instead (7% for advertising services, 14% for '
       f'other services). Source: <a href="{ITO}" {L} target="_blank" rel="noopener">ITO s.154B, First Schedule Part III Division IIIAB</a>.</div>\n')
BOX_PAGES = ["youtube-monetization-tax-pakistan.html", "tiktok-creator-tax-pakistan.html", "influencer-tax-guide-pakistan.html",
             "creator-economy-tax-pakistan.html", "blogs/tax-for-youtube-content-creators-pakistan-2026.html",
             "blogs/tax-for-youtubers-pakistan-2026.html", "blogs/hire-tax-consultant-youtubers-pakistan.html",
             "blogs/tax-for-social-media-influencers-pakistan.html", "blogs/twitch-livestreaming-income-tax-pakistan.html",
             "blogs/tax-consultant-johar-town-h2-lahore.html", "blogs/podcast-monetization-tax-pakistan.html"]
B154 = "5% deducted by the bank under section 154B (minimum tax for residents)"
REPL = {
 "blogs/tax-for-youtube-content-creators-pakistan-2026.html": [
  ("pay 0.25% WHT on foreign remittances received through banking channels — same as other freelancers. Brand deals with Pakistani companies attract Section 153 WHT at 10%.",
   "have 5% deducted by their bank under section 154B (Finance Act 2026, from 1 July 2026); for residents it is a minimum tax, so the return still applies normal rates. Brand deals with Pakistani companies attract Section 153 WHT (7% for advertising services, 14% for other services), which is adjustable."),
  ("<td>YouTube AdSense earnings</td><td>Google (foreign)</td><td>Foreign remittance via bank — Section 154A</td><td>1%, or 0.25% if PSEB-registered (final)</td>",
   "<td>YouTube AdSense earnings</td><td>Google (foreign)</td><td>Credited to a Pakistani account — Section 154B</td><td>5% (minimum tax for residents)</td>"),
  ("<td>TikTok Creator Fund / gifts</td><td>TikTok (foreign)</td><td>Foreign remittance via bank — Section 154A</td><td>1%, or 0.25% if PSEB-registered (final)</td>",
   "<td>TikTok Creator Fund / gifts</td><td>TikTok (foreign)</td><td>Credited to a Pakistani account — Section 154B</td><td>5% (minimum tax for residents)</td>"),
  ("<td>10% WHT (adjustable)</td>", "<td>7% (advertising services) or 14% (adjustable)</td>"),
  ("0.25% is the lowest tax rate in Pakistan's income tax system.", "Since 1 July 2026 social media platform revenue has its own rule: section 154B, 5% deducted by the bank."),
  ("When the AdSense payment arrives in your Pakistani bank, your bank is required to deduct 0.25% WHT under Section 153 on the gross amount received",
   "When the AdSense payment is credited to your Pakistani account (directly or through a payment service provider), the bank deducts 5% under section 154B"),
  ("This 0.25% is treated as a final tax on freelance/digital income — no additional income tax is due on this income",
   "For a resident this 5% is a minimum tax: the income is taxed at the normal rates in your return, and the 5% is the least you pay (s.154B(3))"),
  ("You must have an NTN and be declared as a filer for the 0.25% rate — non-filers may face higher rates",
   "Link your NTN to the account and file your return so the deduction shows against your NTN and you stay on the ATL"),
  ("Declare AdSense income in IRIS under Section 153 foreign remittances as final tax income", "Declare AdSense income in IRIS as business income and claim the section 154B deduction"),
  ("When received via bank transfer to Pakistan, 0.25% WHT applies.", "When credited to a Pakistani account, the bank deducts 5% under section 154B."),
  ("Meta pays creator program income — taxed at 0.25% on banking channel receipt.", "Meta pays creator program income — 5% deducted under section 154B when credited."),
  ("Twitch (US) pays Pakistani streamers monthly via PayPal or direct transfer. Tax at 0.25% on banking receipt.",
   "Twitch (US) pays streamers monthly by direct transfer. If the bank treats Twitch as a similar platform under section 154B it deducts 5%; the income is business income either way."),
  ("Creator subscription income from Patreon received via banking channel — 0.25% WHT.", "Creator subscription income from Patreon is business income; claim any tax the bank deducted in your return."),
  ("Amazon Associates, ShareASale, and similar affiliate income — 0.25% on banking receipt.", "Amazon Associates, ShareASale, and similar affiliate income is business income, declared in the return."),
  ("The paying company is required to deduct Section 153 WHT at <strong>10%</strong> (for individual creators) on the sponsorship fee before paying you</li>\n<li>You receive the net amount after 10% deduct",
   "The paying company deducts Section 153 WHT (<strong>7%</strong> for advertising services, 14% for other services, Finance Act 2026) from the sponsorship fee before paying you</li>\n<li>You receive the net amount after the deduct"),
  ("Under Final/Fixed Tax → Section 153 Exports and Foreign Remittances. Enter gross amount and the 0.25% WHT. This income stays in final tax — does not affect slab calculation.",
   "Under Income from Business → enter gross platform revenue, and enter the 5% section 154B deduction as tax deducted. Because it is a minimum tax, this income is part of the normal slab calculation."),
  ("Note: For creators whose income is entirely from foreign platform AdSense (0.25% final tax), these deductions do not reduce tax further since it is already a final tax. Deductions are most valuable against local brand deal income declared under business income slabs.",
   "Note: Platform revenue is taxed at the normal rates in the return, with the 5% under section 154B as the minimum, so genuine business expenses can reduce the tax down to that 5% floor."),
  ("0.25% WHT deducted by Pakistani bank at receipt — final tax", "5% deducted under section 154B when it is social media platform revenue (minimum tax for residents)"),
  ("Foreign payments received via banking channel are taxed at 0.25% WHT (final tax).", "Platform payments credited to a Pakistani account have 5% deducted under section 154B (minimum tax for residents)."),
  ("However, for foreign AdSense income taxed at the 0.25% final rate, there are no additional deductions — the final tax applies to the gross amount regardless of expenses.",
   "AdSense income is also taxed at normal rates in the return, with the 5% section 154B deduction as the minimum, so expenses count there too."),
  ("For foreign AdSense income taxed at 0.25% final rate, deductions do not apply.", "AdSense income is taxed at normal rates with the 5% section 154B deduction as the minimum."),
  ("ensures your 0.25% AdSense WHT is correctly processed", "ensures the 5% section 154B deduction on your AdSense is correctly claimed"),
  ("are taxed under section 154A when the bank treats them as export of services proceeds: 1% of the proceeds, or 0.25% only for exporters registered with PSEB as IT or IT-enabled services providers (tax years 2024 to 2029). It is a final tax once the return is filed (s.154A(2)).",
   "have 5% deducted by the bank under section 154B (Finance Act 2026, from 1 July 2026). For a resident it is a minimum tax, not a final tax: the income goes into the return at normal rates."),
  ("Brand deals with Pakistani companies are subject to Section 153 WHT at 10% (for individual creators). The paying company deducts 10% before paying you.",
   "Brand deals with Pakistani companies are subject to Section 153 WHT: 7% for advertising services, 14% for other services (Finance Act 2026). The paying company deducts it before paying you."),
  ("Brand deals with Pakistani companies are subject to Section 153 WHT at 10% for individual creators. The paying company deducts 10% before paying you.",
   "Brand deals with Pakistani companies are subject to Section 153 WHT: 7% for advertising services, 14% for other services (Finance Act 2026). The paying company deducts it before paying you."),
  ("Local Pakistani brand deals arranged through TikTok or directly are subject", "Local Pakistani brand deals arranged through TikTok or directly are subject"),
  ("are subject to 10% Section 153 WHT by the paying Pakistani compan", "are subject to Section 153 WHT (7% advertising, 14% other services) by the paying Pakistani compan"),
  ("Brand deal with Pakistani company</td><td>Local company</td><td>Section 153 services WHT deducted by brand</td><td>10% WHT (adjustable)</td>",
   "Brand deal with Pakistani company</td><td>Local company</td><td>Section 153 services WHT deducted by brand</td><td>7% (advertising services) or 14% (adjustable)</td>"),
  ("The brand deducts 10% WHT = Rs. 50,000 and pays Rs. 450,000 net. The creator declares Rs. 500,000 gross in IRIS, claims Rs. 50,000 WHT credit. If their total slab tax on all income is Rs. 30,000, they receive Rs. 20,000 refund.",
   "If the brand treats it as advertising services, it deducts 7% WHT = Rs. 35,000 and pays Rs. 465,000 net. The creator declares Rs. 500,000 gross in IRIS and claims the Rs. 35,000 WHT credit. If their total slab tax on all income is Rs. 30,000, they receive a Rs. 5,000 refund."),
  ("The 10% WHT from paying companies goes under Adjustable Tax Credits.", "The section 153 WHT (7% or 14%) from paying companies goes under Adjustable Tax Credits."),
  ("The good news is that foreign-source AdSense income and platform payments via banking channels are taxed at just 0.25% — but local brand deals and domestic income follow different rules.",
   "Since 1 July 2026 platform revenue credited to a Pakistani account has 5% deducted under section 154B (a minimum tax for residents), while local brand deals and domestic income follow different rules."),
  ("claim the 10% WHT as a tax credit", "claim the section 153 WHT as a tax credit"),
  ("This ensures correct 0.25% WHT is deducted, the WHT appears in IRIS against your NTN,", "This ensures the section 154B deduction is made against your NTN, appears in IRIS,"),
  ("<td>Section 153 services WHT</td><td>10% WHT</td>", "<td>Section 153 services WHT</td><td>7% (advertising) or 14%</td>"),
  ("<td>Foreign remittance via bank — Section 154A</td><td>1%, or 0.25% if PSEB-registered (final)</td>", "<td>Foreign remittance via bank — Section 154A</td><td>1% (final once the return is filed)</td>"),
  ("benefit from this extremely low rate on foreign platform income. The condition is strict: payment must arrive through legitimate banking channels — informal receipt or Western Union does not qualify.",
   "have the deduction recorded against their NTN, so it can be claimed in the return. Income received informally is still taxable and has to be self-reported."),
 ],
 "youtube-monetization-tax-pakistan.html": [
  ('<tr><td>AdSense bank transfer</td><td>Foreign remittance</td><td class="rate-low">1%</td><td class="rate-high">2%</td></tr>',
   '<tr><td>AdSense bank transfer</td><td>Social media platform revenue (Sec 154B)</td><td class="rate-low">5% (minimum tax)</td><td class="rate-high">Higher rates may apply (Tenth Schedule)</td></tr>'),
  ('<tr><td>Brand deal (foreign)</td><td>Foreign remittance</td><td class="rate-low">1%</td><td class="rate-high">2%</td></tr>',
   '<tr><td>Brand deal (foreign)</td><td>Export of services (Sec 154A)</td><td class="rate-low">1%</td><td class="rate-high">Higher rates may apply (Tenth Schedule)</td></tr>'),
  ('<td>Service income (Sec 153)</td><td class="rate-low">3&ndash;6%</td><td class="rate-high">6&ndash;12%</td>',
   '<td>Service income (Sec 153)</td><td class="rate-low">7% advertising / 14% other</td><td class="rate-high">Higher rates may apply (Tenth Schedule)</td>'),
  ("Register with PSEB for 0.25% final WHT.", "Since 1 July 2026 banks deduct 5% on YouTube revenue under section 154B (minimum tax)."),
  ("Bank ne jo WHT kaat li (1&ndash;2%)", "Bank ne jo tax kaata (YouTube revenue par section 154B ke tehat 5%)"),
  ("Company clients Section 153 ke under 3-6% WHT deduct karte hain.", "Company clients Section 153 ke under WHT kaat-te hain (advertising services 7%, baqi services 14%, Finance Act 2026)."),
  ("aur banking transactions par WHT 1% rehta hai (non-filer 2%).", "aur non-ATL wale zyada rates se bachte hain (maslan Rs 50,000 se zyada cash withdrawal par 0.8%, section 231AB)."),
  ("WHT (withholding tax) aapke return mein adjustable hota hai &mdash; yeh final tax nahi hai. Return file karein, expenses deduct karein, wealth statement bharein, aur WHT credit lein. Aakhir mein actual payable tax bahut kam reh sakta hai &mdash; especially agar IT export exemption claim ki jaye.",
   "YouTube revenue par section 154B ka 5% resident ke liye minimum tax hai &mdash; return mein income normal rates par lagti hai, aur 5% kam se kam tax hai. Return file karein, expenses deduct karein, wealth statement bharein, aur kaata gaya tax claim karein."),
  ("<h2 id=\"it-export\">IT Export Exemption &mdash; YouTubers Ke Liye?</h2>", "<h2 id=\"it-export\">IT Export Rate &mdash; YouTubers Ke Liye?</h2>"),
  ("<p>...to <strong>SRO 1125(I)/2023 ke under qualified IT export income par tax relief</strong> claim ki ja sakti hai. Exact eligibility confirm karne ke liye consultant se zaroor milein &mdash; kyunki rules nuanced hain.</p>",
   "<p>...tab bhi 1 July 2026 se YouTube revenue par <strong>section 154B</strong> lagta hai (5%, minimum tax). Section 154A ka 0.25% sirf un exporters ke liye hai jo software, IT ya IT-enabled services export karte hain aur PSEB se registered hain &mdash; social media platform revenue ke liye ab alag qanoon hai. Exact case ke liye consultant se baat karein.</p>"),
 ],
 "tiktok-creator-tax-pakistan.html": [
  ("<td>Section 153 &mdash; Service Income</td><td>3&ndash;6%</td>", "<td>Section 153 &mdash; Service Income</td><td>7% advertising / 14% other</td>"),
  ("<td>Foreign brand deal</td><td>USD</td><td>Foreign remittance</td><td>1%</td>", "<td>Foreign brand deal</td><td>USD</td><td>Export of services (s.154A)</td><td>1%</td>"),
  ("<td>TikTok LIVE gifts (withdrawn)</td><td>USD/PKR</td><td>Foreign remittance / misc</td><td>1&ndash;2%</td>",
   "<td>TikTok LIVE gifts (withdrawn)</td><td>USD/PKR</td><td>Social media platform revenue (s.154B)</td><td>5% (minimum tax)</td>"),
  ("Foreign income via bank channels gets 0.25% WHT as IT exporter.", "TikTok revenue credited to a Pakistani account has 5% deducted under section 154B (Finance Act 2026)."),
  ("Client aapko pay karte waqt Section 153 ke under 3&ndash;6% WHT deduct karta hai.", "Company client aapko pay karte waqt Section 153 ke under WHT kaat-ta hai (advertising services 7%, baqi services 14%, Finance Act 2026)."),
  ("Foreign payment channel se aaye to foreign remittance WHT (1% filer).", "Pakistani account mein credit ho to bank section 154B ke tehat 5% kaat-ta hai (resident ke liye minimum tax)."),
  ("Income tax slabs aur WHT (1-6% depending on source) apply hota hai.", "Income tax slabs apply hote hain; platform revenue par section 154B ka 5% aur company brand deals par section 153 (7% ya 14%) kat-ta hai."),
  ("Is se ATL mein naam aata hai aur banking transactions par WHT 1% rehta hai (non-filer: 2%).", "Is se ATL mein naam aata hai aur non-ATL wale zyada rates se bachte hain (maslan cash withdrawal par 0.8%, section 231AB)."),
  ("YouTube income mostly USD AdSense se (foreign remittance WHT)", "YouTube income mostly AdSense se (section 154B, 5%)"),
 ],
 "influencer-tax-guide-pakistan.html": [
  ('Foreign brand deal income via banking qualifies as <a href="https://kambohassociates.com/export-services-tax-exemption-pakistan" title="IT export tax treatment">IT export</a> at 0.25% for PSEB-registered influencers.',
   'Revenue from social media platforms has 5% deducted by the bank under section 154B (from 1 July 2026). Foreign brand fees can fall under <a href="https://kambohassociates.com/export-services-tax-exemption-pakistan" title="export of services tax">section 154A export of services</a> (1%).'),
  ("they must deduct WHT at 7% (filer) or 14% (non-filer) under Section 153.", "they deduct WHT under Section 153: 7% for advertising services, 14% for other services (Finance Act 2026)."),
 ],
 "creator-economy-tax-pakistan.html": [
  ('Content creator income from foreign platforms via banking qualifies as <a href="https://kambohassociates.com/export-services-tax-exemption-pakistan" title="IT export tax treatment">IT export</a> at 0.25% WHT for PSEB-registered creators.',
   'Revenue from YouTube, Facebook, Instagram, TikTok and similar platforms has 5% deducted by the bank under section 154B from 1 July 2026 (minimum tax for residents). Foreign service fees can fall under <a href="https://kambohassociates.com/export-services-tax-exemption-pakistan" title="export of services tax">section 154A</a>.'),
 ],
 "blogs/tax-for-youtubers-pakistan-2026.html": [
  ("Foreign-currency business income; no local withholding since Google isn't a Pakistani withholding agent",
   "Business income; since 1 July 2026 the bank deducts 5% under section 154B when it is credited (minimum tax for residents)"),
 ],
 "blogs/tax-for-social-media-influencers-pakistan.html": [
  ("Payments from foreign platforms typically arrive with withholding tax already deducted, which is credited against your final liability.",
   "Since 1 July 2026 banks deduct 5% under section 154B on social media platform revenue credited to your account; it is a minimum tax for residents and is claimed in the return."),
 ],
 "blogs/patreon-membership-subscription-creator-tax-pakistan.html": [
  ("Not necessarily — that withholding (5% for filers, 10% for non-filers) is a general backstop; the IT export exemption framework may offer a more favorable rate depending on PSEB registration and qualification, which doesn't apply automatically.",
   "Not necessarily — check which section the bank applied. Section 154B (5%) covers social media platforms such as YouTube, Facebook, Instagram and TikTok; the 0.25% rate under section 154A is only for software, IT and IT-enabled services exporters registered with PSEB. The income is declared as business income either way."),
 ],
}


def main():
    n = boxes = 0
    for p, reps in REPL.items():
        t = open(R + p, encoding="utf-8").read(); o = t
        for a, b in reps:
            t = t.replace(a, b)
        if t != o:
            open(R + p, "w", encoding="utf-8").write(t); n += 1
    for p in BOX_PAGES:
        t = open(R + p, encoding="utf-8").read()
        if "ka-154b" in t:
            continue
        art = t.find("<article"); art = art if art > 0 else t.find("<h1")
        k = t.find("</p>", art) + 4
        t = t[:k] + "\n" + BOX + t[k:]
        t = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-08"', t, count=1)
        open(R + p, "w", encoding="utf-8").write(t); boxes += 1
    p = R + "tiktok-creator-tax-pakistan.html"  # platform table row (style attributes vary, so a regex)
    t = open(p, encoding="utf-8").read()
    t2 = re.sub(r'(<td [^>]*>YouTube / TikTok</td><td [^>]*>AdSense / creator fund</td><td [^>]*>)Normal slabs(</td><td [^>]*>)0\.25% \(if IT\)(</td>)',
                r'\1Normal slabs; 5% bank deduction (s.154B)\2Not IT export\3', t)
    if t2 != t:
        open(p, "w", encoding="utf-8").write(t2)
    print("pages corrected", n, "update boxes", boxes)


if __name__ == "__main__":
    main()
