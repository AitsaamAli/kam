"""Parts 8-10, third pass (29 Nov 2026): Lahore area pages that were left without local facts.
FBR value rows from S.R.O. 1722(I)/2024 (fbr_lahore_valuation_2024.json) matched by hand to the page's area name; checked
29 November 2026. Same machinery as lahore_fmv.py (Short answer, Local Tax Facts, FAQs, 'FBR Value of Property' section).
SAME_ROW pages share one FBR row with another page: they get the value in the Short answer and FAQs only (no full block).
Merged (301), slug duplicates: wapda-town-lahore-lahore -> /tax-consultant-wapda-town-lahore,
gulshan-e-lahore -> /tax-consultant-gulshan-ravi-lahore (gulshan-e-ravi already redirects there).
Decided by data, left as they are: DHA phase 8 / 9 / Q block / Y block (rows 1330-1363 were substituted by S.R.O. 876(I)/2026,
whose text substitutes columns 6-7 while its table also changes column 4, so the residential value is uncertain); AIT blocks,
LDA Avenue, cantt, Model Town Commercial, Main Boulevard, Nishtar Town, Ravi Town, Thokar Niaz Baig and the other pages with
no row of their own. Idempotent (ka-fmv, ka-local)."""
import os, re, sys
sys.path.insert(0, "/home/user/kam/content/city-expand")
import part2 as P
import lahore_fmv as F

P.DATE, P.DLONG = "2026-11-29", "29 November 2026"
NEW = {"askari": ["371", "373", "1365"], "bedian-road": ["327", "326"], "bund-road": ["482", "399"], "canal-road": ["248"],
       "college-road": ["175", "1257"], "farooq-colony": ["1139"], "ferozepur-road": ["1141", "1142", "582"], "green-acres": ["1149"],
       "green-fort": ["60", "61"], "gt-road": ["969", "820", "584"], "gulberg-3": ["598"], "ichhra": ["737", "729", "735"],
       "iqbal-town": ["667", "668"], "kahna": ["1172"], "karim-block": ["722"], "khayaban-e-jinnah": ["154", "1193"],
       "mall-road": ["485", "642"], "multan-road": ["103"], "punjab-small-industries": ["1219"], "raiwind-road": ["138", "137"],
       "rang-mahal": ["886", "887"], "ravi-road": ["530", "890"], "ring-road": ["1056"], "sanda": ["537", "538"],
       "shah-alam-market": ["898", "897"], "shaukat-town": ["1231"], "sundar-road": ["139"],
       "gulberg-1": ["598"], "gulberg-2": ["598"], "gulberg-5": ["598"], "liberty-chowk": ["601"], "shad-bagh-west": ["1005"],
       "shadbagh-east": ["1005"]}
SAME_ROW = {"gulberg-1", "gulberg-2", "gulberg-5", "liberty-chowk", "shad-bagh-west", "shadbagh-east"}
NAMES = {"gt-road": "G.T. Road", "gulberg-1": "Gulberg 1", "gulberg-2": "Gulberg 2", "gulberg-3": "Gulberg 3", "gulberg-5": "Gulberg 5",
         "khayaban-e-jinnah": "Khayaban-e-Jinnah", "shad-bagh-west": "Shad Bagh West", "shadbagh-east": "Shadbagh East",
         "askari": "Askari Lahore", "iqbal-town": "Allama Iqbal Town"}
MERGES = {"blogs/tax-consultant-wapda-town-lahore-lahore.html": "tax-consultant-wapda-town-lahore.html",
          "blogs/tax-consultant-gulshan-e-lahore.html": "tax-consultant-gulshan-ravi-lahore.html"}
_name = F.name_of
F.name_of = lambda s: NAMES.get(s) or _name(s)


def short_named(_s, f):
    r = F.T[F.MAP[f["slug"]][0]]
    rp, cp = F.num(r[3]), F.num(r[5])
    v = f"Rs {rp:,} a marla (residential)" if rp else f"Rs {cp:,} a marla (commercial)"
    return (f"FBR values {f['name']} property ({r[2]} entry) at {v} under S.R.O. 1722(I)/2024, so a {f['name']} buyer on the ATL "
            f"pays 236K of 1.25% of that value. {f['name']} filers see their FBR office in IRIS; {f['name']} services register with PRA free. "
            f"We serve {f['name']} from Awan Town, Lahore.")


def main():
    F.MERGES = MERGES
    F.merge()
    F.MAP.update(NEW)
    P.MERGE = {}
    P.short_answer, P.section, P.faqs = short_named, F.section_fmv, F.faqs_fmv
    done = fmv = 0
    for slug in NEW:
        stem = f"{slug}-lahore"
        p = P.ROOT + f"blogs/tax-consultant-{stem}.html"
        if not os.path.exists(p):
            print("missing", slug); continue
        P.T = {stem: None}
        f = F.facts_fmv(slug)
        P.facts = lambda _s, f=f: f
        if P.apply(stem):
            done += 1
        t = open(p, encoding="utf-8").read()
        if 'class="ka-fmv"' in t or slug in SAME_ROW:
            continue
        m = re.search(r'</table></div>\n', t[t.find('id="local-tax-facts"'):]) if 'id="local-tax-facts"' in t else None
        k = (t.find('id="local-tax-facts"') + m.end()) if m else t.find("<h2", t.find("<article"))
        t = t[:k] + F.fmv_block(slug) + t[k:]
        t = re.sub(r'<details class="ka-toc".*?</details>\n?', "", t, count=1, flags=re.S)
        open(p, "w", encoding="utf-8").write(t)
        fmv += 1
    print("merged", len(MERGES), "local facts", done, "fbr value sections", fmv)


if __name__ == "__main__":
    main()
