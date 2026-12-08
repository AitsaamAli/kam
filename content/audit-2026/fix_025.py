"""8 Dec 2026: sentences saying every freelancer pays 0.25% get the s.154A condition (PSEB-registered IT/ITeS exporter;
else 1%). 0.25% is a final tax (s.154A(2)), not advance tax. Social media revenue is s.154B (5%), never 0.25%. Idempotent."""
import glob, re
R = "/home/user/kam/"
REPL = [
 ("if you qualify for the IT export exemption, your effective tax rate can be as low as 0.25%.",
  "if you are registered with PSEB as an IT or IT-enabled services exporter, the bank deducts only 0.25% of the proceeds as final tax under section 154A (1% without PSEB)."),
 ("Register as IT exporter with FBR to get 0.25% WHT rate instead of standard rates.",
  "Register with PSEB as an IT exporter to get the 0.25% rate under section 154A; without PSEB the rate is 1%."),
 ("0.25% for IT exports under a special exemption (verify against current Finance A",
  "0.25% for PSEB-registered IT exporters under section 154A, otherwise 1% (verify against current Finance A"),
 ("0.25% IT export rate, Payoneer/Wise income", "0.25% (PSEB) / 1% IT export rate, Payoneer/Wise income"),
 ("value the team's understanding of the 0.25% reduced tax rate on export remittances",
  "value the team's understanding of the section 154A rate on export remittances (0.25% for PSEB-registered exporters, 1% otherwise)"),
 ("FBR provides a reduced 0.25% tax rate on freelancer foreign earnings (IT services).",
  "Section 154A gives a reduced 0.25% rate on IT export proceeds if you are registered with PSEB; otherwise services exports are taxed at 1%."),
 ("NTN, IT export registration, 0.25% WHT, Wise/Payoneer", "NTN, PSEB registration, 0.25% / 1% tax under section 154A, Wise/Payoneer"),
 ("Deduct the 0.25% WHT already deducted by your bank as advance tax.",
  "Enter the tax your bank deducted under section 154A (0.25% with PSEB, 1% without); it is final tax once the return is filed."),
 ("Freelancers receiving foreign remittances via Payoneer/Wise pay 0.25% WHT.",
  "Freelancers receiving export proceeds via Payoneer/Wise have tax deducted under section 154A: 0.25% if registered with PSEB, otherwise 1%."),
 ("Freelance/IT remittances attract 0.25% final tax.", "Freelance/IT export proceeds attract final tax under section 154A: 0.25% for PSEB-registered exporters, otherwise 1%."),
 ("Freelancing remittances attract a low 0.25% rate.", "Freelancing export proceeds are taxed at 1%, or 0.25% for PSEB-registered IT exporters (section 154A)."),
]
REPL += [
 ("Pakistani freelancers pay only 0.25% tax on foreign remittances received through banking channels — one of the lowest rates globally.",
  "Pakistani freelancers registered with PSEB as IT or IT-enabled services exporters pay only 0.25% on export proceeds received through banks (section 154A); other services exports pay 1%."),
 ("These payments qualify for the 0.25% final tax rate if they are eventually transferred to a Pakistani bank account.",
  "These payments get the section 154A rate (0.25% with PSEB registration, 1% without) when they are transferred to a Pakistani bank account."),
 ("Yes, provided you transfer the Payoneer earnings to a Pakistani bank account. The 0.25% final tax applies to foreign remittances credited to Pakistani banks.",
  "Yes, if you are registered with PSEB as an IT or IT-enabled services exporter and transfer the Payoneer earnings to a Pakistani bank account; without PSEB the rate is 1%. The tax is final once the return is filed (section 154A)."),
 ("Most freelancers benefit from the 0.25% final tax.", "Most PSEB-registered freelancers benefit from the 0.25% final tax."),
]
ROW = re.compile(r'(<td>\s*YouTube / TikTok\s*</td>\s*<td>[^<]*</td>\s*<td>[^<]*</td>\s*<td>)\s*0\.25% \(if IT\)\s*(</td>)')
n = 0
for p in glob.glob(R + "*.html") + glob.glob(R + "blogs/*.html"):
    t = open(p, encoding="utf-8").read(); o = t
    for a, b in REPL:
        t = t.replace(a, b)
    t = ROW.sub(r"\g<1>Not IT export: 5% bank deduction (s.154B)\2", t)
    if t != o:
        open(p, "w", encoding="utf-8").write(t); n += 1; print(p[len(R):])
print("changed", n)
