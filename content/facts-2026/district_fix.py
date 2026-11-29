"""District fix (29 Nov 2026). The census parser dropped district headers that start a new PDF page, so some
talukas were filed under the previous district, and Punjab's 'SAHIWAL TEHSIL' key holds Sargodha's Sahiwal tehsil.
PBS Census 2023 (Table 1) puts Moro and Mehrabpur in Naushahro Feroze district, Nawabshah in Shaheed Benazirabad district,
and Sahiwal city in Sahiwal district (2,881,811 people in 2023, 2,513,011 in 2017; 26.29% urban). FBR has an RTO at
Sahiwal (Canal Colony), under Director (DNFBPs) Lahore (S.R.O. 1497(I)/2026). Population figures of the talukas were right.
Fixes the pages and the census json. Idempotent."""
import json

ROOT = "/home/user/kam/"
SIND = "/blogs/sindh-income-tax-guide-2026"
FIX = {
 "moro": [("(Mirpur Khas district)", "(Naushahro Feroze district)"), ("no RTO in Mirpur Khas", "no RTO in Naushahro Feroze"),
          ("none in Mirpur Khas;", "none in Naushahro Feroze;")],
 "mehrabpur": [("(Mirpur Khas district)", "(Naushahro Feroze district)"), ("no RTO in Mirpur Khas", "no RTO in Naushahro Feroze"),
               ("none in Mirpur Khas;", "none in Naushahro Feroze;")],
 "nawabshah": [("(Sanghar district)", "(Shaheed Benazirabad district)"), ("no RTO in Sanghar", "no RTO in Shaheed Benazirabad"),
               ("none in Sanghar;", "none in Shaheed Benazirabad;"),
               ('href="/blogs/tax-consultant-sanghar" style="color:#0D9488;font-weight:600">Best Tax Consultant in Sanghar',
                f'href="{SIND}" style="color:#0D9488;font-weight:600">Income Tax in Sindh Pakistan 2026')],
 "sahiwal": [("Sahiwal is in Sargodha district, home of RTO Sargodha;", "Sahiwal has FBR's RTO Sahiwal, Canal Colony;"),
             ("Sahiwal (Sargodha district) had 407,487 people in Sahiwal tehsil at Census 2023. Sargodha has FBR&#x27;s RTO Sargodha;",
              "Sahiwal district had 2,881,811 people at Census 2023. Sahiwal has FBR&#x27;s RTO Sahiwal, Canal Colony;"),
             ("Sahiwal tehsil added 66,792 people from 2017 to 2023 (19.6%).", "Sahiwal district added 368,800 people from 2017 to 2023 (14.7%)."),
             ("<td>407,487 (2023), 340,695 (2017)</td>", "<td>2,881,811 in Sahiwal district (2023), 2,513,011 (2017)</td>"),
             ("<td>23.09% urban, 6.4 per Sahiwal household</td>", "<td>26.29% urban, 6.4 per Sahiwal household</td>"),
             ("<td>RTO Sargodha, Shahi Palace, Chatha Town, Lahore Road</td>", "<td>RTO Sahiwal, Canal Colony</td>"),
             ("Director (DNFBPs) Lahore via RTO Sargodha", "Director (DNFBPs) Lahore via RTO Sahiwal"),
             ('href="/blogs/tax-consultant-sargodha" style="color:#0D9488;font-weight:600">Best Tax Consultant in Sargodha',
              'href="/tax-consultant-lahore" style="color:#0D9488;font-weight:600">Tax Consultant in Lahore')],
}
CENSUS = {"sindh": {"NAUSHAHRO FEROZE": ["BHIRIA TALUKA", "KANDIARO TALUKA", "MEHRABPUR TALUKA", "MORO TALUKA", "NAUSHAHRO FEROZE TALUKA"],
                    "SHAHEED BENAZIRABAD": ["DAUR TALUKA", "KAZI AHMED TALUKA", "NAWABSHAH TALUKA", "SAKRAND TALUKA"],
                    "QAMBAR SHAHDADKOT": ["KAMBAR ALI KHAN TALUKA", "MIRO KHAN TALUKA", "NASIRABAD TALUKA", "QUBO SAEED KHAN TALUKA",
                                          "SHAHDAD KOT TALUKA", "WARAH TALUKA"],
                    "TANDO MUHAMMAD KHAN": ["BULRI SHAH KARIM TALUKA"]},
          "kp": {"NORTH WAZIRISTAN": ["MIRAN SHAH TEHSIL", "MIRAN SHAH SUB-DIVISION"]}}


def main():
    for stem, reps in FIX.items():
        p = ROOT + f"blogs/tax-consultant-{stem}.html"
        t = open(p, encoding="utf-8").read(); o = t
        for a, b in reps:
            t = t.replace(a, b)
        if t != o:
            open(p, "w", encoding="utf-8").write(t)
        print(stem, "changed" if t != o else "unchanged")
    cp = ROOT + "content/city-expand/census_other_2023.json"
    c = json.load(open(cp))
    for prov, m in CENSUS.items():
        for dist, keys in m.items():
            for k in keys:
                if k in c[prov]:
                    c[prov][k]["district"] = dist
    c_txt = json.dumps(c, ensure_ascii=False, indent=0)
    open(cp, "w", encoding="utf-8").write(c_txt)


if __name__ == "__main__":
    main()
