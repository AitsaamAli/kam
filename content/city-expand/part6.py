"""Part 6 of the city pages programme (owner, 29 Nov 2026): Rawalpindi areas (and the Islamabad-named DHA / Bahria pages).
Local facts, all official and checked 29 November 2026:
- FBR valuation table under s.68 ITO for Rawalpindi: S.R.O. 1728(I)/2024 (per square foot, column 6; tehsil column 2).
  DHA rows 5768-5781 as substituted by S.R.O. 877(I)/2026 (19 May 2026). Rows picked by hand from the PDF text (S.No. on the page).
- PBS Census 2023 tehsil rows (census_punjab_2023.json): Rawalpindi tehsil, Taxila tehsil (Wah).
- S.R.O. 1497(I)/2026: Director (DNFBPs) Islamabad covers RTO Rawalpindi and RTO Islamabad; PRA for Punjab services.
Data-based decisions (no padding, PLAN.md): no FBR s.68 table for Islamabad Capital Territory sectors is listed on FBR's
valuation page, so ICT sector pages stay as they are; d12 -> d-12 and g13 -> g-13 are duplicate pairs and 301-merged
(e-11 already redirects; e11 stays). Rawalpindi pages with no own FBR row (cantt, commercial-market, airport-road,
rwp-airport) stay as they are. Idempotent (ka-local, ka-fmv)."""
import html, json, os, re, sys
sys.path.insert(0, "/home/user/kam/content/city-expand")
import part2 as P
import part7 as Q

ROOT = P.ROOT
P.DATE, P.DLONG = "2026-11-29", "29 November 2026"
E = html.escape
L = 'style="color:#0D9488"'
CEN = json.load(open(ROOT + "content/city-expand/census_punjab_2023.json"))
S1728 = ("S.R.O. 1728(I)/2024", "https://download1.fbr.gov.pk/SROs/20241101Rawalpindi1728.pdf")
S877 = ("S.R.O. 877(I)/2026", "https://download1.fbr.gov.pk/SROs/20265191955328909SRO877Rawalpindi.pdf")
S_PBS = "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_punjab_districts.pdf"
# stem -> (name, tehsil, [(FBR entry, commercial S.No, commercial per sq ft, residential S.No, residential per sq ft)], amended)
RWP = {
 "saddar-rawalpindi": ("Saddar", "RAWALPINDI", [("Sadarabazar (Main), off road", "5656", 35418.2, "5658", 9994.0), ("Sadar Road, off road", "5652", 32996.6, "5654", 11069.6)], False),
 "satellite-town-rawalpindi": ("Satellite Town", "RAWALPINDI", [("Satellite Town (A, E & F Block), off road", "6666", 17672.7, "6668", 9499.0), ("Satellite Town (Block-B), off road", "6670", 15280.0, "6672", 7731.8)], False),
 "westridge-rawalpindi": ("Westridge", "RAWALPINDI", [("Westridge-I, off road", "5720", 18585.8, "5722", 8828.3), ("Westridge Bazar, off road", "5716", 17083.3, "5718", 5049.6)], False),
 "chaklala-rawalpindi": ("Chaklala", "RAWALPINDI", [("Chaklala Scheme I & II, off road", "5352", 14404.0, "5354", 7434.3), ("Chaklala Scheme III, off road", "5356", 22909.0, "5358", 12000.0)], False),
 "murree-road-rawalpindi": ("Murree Road", "RAWALPINDI", [("Murree Road, off road", "5584", 49520.5, "5586", 16156.2), ("Murree Road, on road", "5585", 53994.3, "5587", 19834.6)], False),
 "dhoke-hassu-rawalpindi": ("Dhoke Hassu", "RAWALPINDI", [("Dhoke Hassu, off road", "6068", 10002.9, "6070", 3072.2)], False),
 "faizabad-rawalpindi": ("Faizabad", "RAWALPINDI", [("Faizabad (Excluding Murree Road), off road", "6154", 16317.3, "6156", 3676.4)], False),
 "gunjmandi-rawalpindi": ("Gunjmandi", "RAWALPINDI", [("Gunjmandi, off road", "6213", 25996.2, "6215", 5055.6)], False),
 "pindora-rawalpindi": ("Pindora", "RAWALPINDI", [("Pindora (Khas), off road", "6575", 11265.3, "6577", 3681.9), ("Pindora (Chishtiabad), off road", "6571", 11304.3, "6573", 3681.9)], False),
 "gulzar-e-quaid-rawalpindi": ("Gulzar-e-Quaid", "RAWALPINDI", [("Gulzar-E-Qaid Housing Society (commercial on road, residential off road)", "6211", 10924.8, "6212", 5334.0)], False),
 "askari-14-rawalpindi": ("Askari 14", "RAWALPINDI", [("Askari XIV (commercial on road, residential off road)", "5308", 20826.4, "5309", 5950.4)], False),
 "bahria-town-rawalpindi": ("Bahria Town Rawalpindi", "RAWALPINDI", [("Bahria Town Phase-VII", "5758", 16758.8, "5759", 3966.9), ("Bahria Town Phase 8 and Ph 8 Ext.", "5760", 13085.7, "5761", 3085.4)], False),
 "bahria-town-islamabad": ("Bahria Town Islamabad", "RAWALPINDI", [("Bahria Town Phase-I", "5742", 16528.9, "5743", 5509.6), ("Bahria Town Phase-III", "5750", 16758.4, "5751", 5509.6), ("Bahria Town Phase-VI", "5756", 16758.4, "5757", 5509.6)], False),
 "dha-islamabad": ("DHA Islamabad", "RAWALPINDI", [("DHA Phase-I", "5768", 15427, "5769", 2645), ("DHA Phase-II", "5770", 17677, "5771", 2878),
                   ("DHA Phase-III", "5774", 5946, "5775", 1011), ("DHA Phase-IV", "5776", 5946, "5777", 1322), ("DHA Phase-V", "5778", 2165, "5779", 1478)], True),
 "wah-cantt-rawalpindi": ("Wah Cantt", "TAXILA", [("Wah (commercial on G.T. Road, residential off road)", "4581", 7434.3, "4586", 539.2)], False),
}
MERGES = {"blogs/tax-consultant-d12-islamabad.html": "blogs/tax-consultant-d-12-islamabad.html",
          "blogs/tax-consultant-g13-islamabad.html": "blogs/tax-consultant-g-13-islamabad.html"}


def rs(x):
    return f"Rs {x:,.1f}".replace(".0", "") if isinstance(x, float) else f"Rs {x:,}"


def src(f, nm):
    no, url = S877 if f["amended"] else S1728
    return f'<a href="{url}" {L} target="_blank" rel="noopener">{E(nm)}: {no}</a>'


def block(stem):
    nm, teh, rows, amended = RWP[stem]
    no, url = S877 if amended else S1728
    trs = "".join(f"<tr><td>{E(lab)} (S.No. {cs}, {rsn})</td><td>{rs(c)}</td><td>{rs(r)}</td></tr>" for lab, cs, c, rsn, r in rows)
    base = rows[0][4]
    ex = "".join(f"<tr><td>{E(nm)} {q:,} sq ft residential plot</td><td>Rs {round(base * q):,}</td><td>Rs {round(base * q * 0.0125):,}</td>"
                 f"<td>Rs {round(base * q * Q.k236(base * q)):,}</td><td>Rs {round(base * q * 0.0275):,}</td><td>Rs {round(base * q * 0.115):,}</td></tr>"
                 for q in (1125, 2250))
    amd = (f' {E(nm)} rows as substituted on 19 May 2026 by <a href="{S877[1]}" {L} target="_blank" rel="noopener">{S877[0]}</a>'
           f' (amending <a href="{S1728[1]}" {L} target="_blank" rel="noopener">{S1728[0]}</a>).' if amended else "")
    return (f'<div class="ka-fmv">\n<h2 id="fbr-value">FBR Value of Property in {E(nm)}</h2>\n'
            f'<p>{E(nm)} values per square foot, s.68, <a href="{S1728[1]}" {L} target="_blank" rel="noopener">{S1728[0]}</a>, tehsil {teh.title()}.{amd}</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)} entry</th><th>{E(nm)} commercial</th><th>{E(nm)} residential</th></tr></thead>'
            f'<tbody>{trs}</tbody></table></div>\n' + Q.tax_note(nm) + Q.EXH(nm) + ex + "</tbody></table></div>\n</div>\n")


def facts(stem):
    nm, teh, rows, amended = RWP[stem]
    return dict(name=nm, teh=teh, rows=rows, amended=amended, stem=stem, dist="Islamabad" if "Islamabad" in nm else "Rawalpindi")


def vp(f):
    lab, cs, c, rsn, r = f["rows"][0]
    no = (S877 if f["amended"] else S1728)[0]
    return f"FBR values {f['name']} residential land at {rs(r)} a square foot ({lab.split(' (')[0].split(',')[0]}, {no})"


def short_answer(_s, f):
    nm = f["name"]
    c = CEN[f["teh"] + " TEHSIL"]
    return (vp(f) + f"; {nm} buyers pay 236K on it. {f['teh'].title()} tehsil ({nm}) had {c['pop']} people at Census 2023. "
            f"{nm} DNFBPs: Director (DNFBPs) Islamabad. {nm} services: PRA. {nm} work done online.")


def section(_s, f):
    nm = f["name"]
    c = CEN[f["teh"] + " TEHSIL"]
    rows = [(f"{nm} FBR value", vp(f).split(" (")[0].replace(f"FBR values {nm} ", ""), src(f, nm)),
            (f"{nm} tehsil", f"{f['teh'].title()} tehsil: {c['pop']} people (2023), {c['growth']}% a year since 2017",
             f'<a href="{S_PBS}" {L} target="_blank" rel="noopener">{E(nm)}: PBS Table 1</a>'),
            (f"{nm} FBR office", (f"RTO Rawalpindi, 12 Mayo Road, for {nm}" if "Islamabad" not in nm else f"{nm}: RTO Rawalpindi or Islamabad (IRIS)"),
             f'<a href="{P.S_FBR}" {L} target="_blank" rel="noopener">{E(nm)}: FBR offices</a>'),
            (f"{nm} DNFBPs", f"Director (DNFBPs) Islamabad for {nm}", f'<a href="{P.S_SRO}" {L} target="_blank" rel="noopener">{E(nm)}: S.R.O. 1497</a>'),
            (f"{nm} services tax", f"PRA registers {nm} services", f'<a href="{P.S_PRA}" {L} target="_blank" rel="noopener">{E(nm)}: PRA s.25, r.15</a>')]
    trs = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{c_}</td></tr>" for a, b, c_ in rows)
    return (f'<h2 id="local-tax-facts">Local Tax Facts for {E(nm)}</h2>\n<p>{E(nm)} facts checked {P.DLONG}.</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)}</th><th>Fact</th><th>Source</th></tr></thead><tbody>{trs}</tbody></table></div>\n')


def faqs(_s, f):
    nm = f["name"]
    return [(f"{nm}: what value does FBR use for property?", vp(f) + "."),
            (f"{nm}: who supervises DNFBPs?", f"{nm} DNFBPs: Director (DNFBPs) Islamabad, S.R.O. 1497(I)/2026.")]


def main():
    Q.MERGES = MERGES
    Q.merge()
    P.MERGE = {}
    P.short_answer, P.section, P.faqs = short_answer, section, faqs
    done = fmv = 0
    for stem in RWP:
        p = ROOT + f"blogs/tax-consultant-{stem}.html"
        if not os.path.exists(p):
            print("missing", stem); continue
        f = facts(stem)
        P.facts = lambda _s, f=f: f
        if P.apply(stem):
            done += 1
        t = open(p, encoding="utf-8").read()
        if 'class="ka-fmv"' in t:
            continue
        m = re.search(r"</table></div>\n", t[t.find('id="local-tax-facts"'):]) if 'id="local-tax-facts"' in t else None
        k = (t.find('id="local-tax-facts"') + m.end()) if m else t.find("<h2", t.find("<article"))
        t = t[:k] + block(stem) + t[k:]
        t = re.sub(r'<details class="ka-toc".*?</details>\n?', "", t, count=1, flags=re.S)
        open(p, "w", encoding="utf-8").write(t)
        fmv += 1
    print("merged", len(MERGES), "local facts", done, "fbr value sections", fmv)


if __name__ == "__main__":
    main()
