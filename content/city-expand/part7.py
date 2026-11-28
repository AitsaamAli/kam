"""Part 7a of the city pages programme (owner, 28 Nov 2026): Karachi and Peshawar area pages.
Local facts, all official and checked 28 November 2026:
- FBR valuation tables under s.68 ITO: Karachi S.R.O. 1724(I)/2024 (per square foot; notes added by S.R.O. 144(I)/2025),
  Peshawar S.R.O. 1710(I)/2024 (per marla). Rows are picked by hand against the PDF text (S.No. given on the page).
- PBS Census 2023 Table 1 (Sindh) for the Karachi sub-divisions that the census names.
- FBR field offices (RTO-I and RTO-II Karachi; RTO Peshawar, Tax House, Jamrud Road), S.R.O. 1497(I)/2026 (Director DNFBPs
  Karachi; Director DNFBPs Khyber Pakhtunkhwa for RTOs Peshawar and Abbottabad), provincial services authorities (SRB, KPRA).
Duplicates 301-merged: mauripur -> maripur, defence-phase-2 -> dha-phase-2, near-me-malir -> malir,
near-me-north-nazimabad -> north-nazimabad. Pages with no official area row (left as they are, listed in PLAN.md):
bahadurabad, defence-view, hyderi, kharadar, mehmoodabad, seaview, tariq-road, timber-market (Karachi), phase-4, saddar
(Peshawar); profession pages lawyers / restaurant-owners (Karachi) are not area pages. Idempotent (ka-local, ka-fmv)."""
import html, json, os, re, sys
sys.path.insert(0, "/home/user/kam/content/city-expand")
import part2 as P

ROOT = P.ROOT
P.DATE, P.DLONG = "2026-11-28", "28 November 2026"
E = html.escape
L = 'style="color:#0D9488"'
KR = {r["sno"]: r for r in json.load(open(ROOT + "content/city-expand/val/karachi_1724.json"))}
CENSUS = json.load(open(ROOT + "content/city-expand/census_other_2023.json"))["sindh"]
S_PBS = "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_sindh_districts.pdf"
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
SRO = {"karachi": ("S.R.O. 1724(I)/2024", "29 October 2024", "https://download1.fbr.gov.pk/SROs/20241031Karachi1724.pdf"),
       "peshawar": ("S.R.O. 1710(I)/2024", "29 October 2024", "https://download1.fbr.gov.pk/SROs/20241029Peshawar1710.pdf")}
S144 = "https://download1.fbr.gov.pk/SROs/20252111624752700SRO144.pdf"
KCOLS = ["Residential open plot", "Residential built-up", "Commercial open plot", "Commercial built-up", "Flats", "Industrial open plot", "Industrial built-up"]
# Peshawar rows read from S.R.O. 1710(I)/2024: (label, S.No, commercial per marla, residential per marla)
PSH = {
 "cantt-peshawar": ("Peshawar Cantt", [("Peshawar Cantt", "314", 4815000, 2311200)]),
 "dalazak-road-peshawar": ("Dalazak Road", [("Dalazak Road", "345", 193949, 96051)]),
 "gulbahar-peshawar": ("Gulbahar", [("Gulbahar", "361", 3232000, 1767500)]),
 "hayatabad-peshawar": ("Hayatabad", [("Hayatabad Town Ship, all phases (Table II)", "365", 4017000, 1287500)]),
 "jamrud-road-peshawar": ("Jamrud Road", [("Sufaid Deri, Jamrud Road", "327", 6758783, 385200)]),
 "kohat-road-psh-peshawar": ("Kohat Road", [("Kohat Road", "294", 4529353, 1896243)]),
 "mattni-peshawar": ("Mattani", [("Mattani Town 3", "24(a)", 2059817, 283225), ("Mattani Town 4", "24(b)", 547141, 180236)]),
 "pishtakhara-peshawar": ("Pishtakhara", [("Pishtakhara Bala", "37", 708064, 142004), ("Pishtakhara Payan", "38", 674345, 134870)]),
 "regi-model-town-peshawar": ("Regi Model Town", [("Regi Lalma Town (RMT), Zones I, II, V", "366", 700000, 250000), ("Regi Lalma Town (RMT), Zones IV, III", "367", 2060000, 566500)]),
 "ring-road-peshawar": ("Ring Road", [("Ring Road, Charsadda Road to Peshtakhara Chowk", "349", 2163000, 1236000), ("Ring Road, Peshtakhara Chowk to Hayatabad toll plaza", "352", 5150000, 1545000)]),
 "university-town-peshawar": ("University Town", [("University Town", "340", 9030361, 1755881)]),
 "warsak-road-peshawar": ("Warsak Road", [("Tehkal Bala (Warsak Road)", "333", 2568000, 414487)]),
}
# Karachi: slug stem -> (display name, [(label, S.No)], census sub-division or None)
KHI = {
 "baldia-town-karachi": ("Baldia Town", [("Baldia Town", 22)], None),
 "bath-island-karachi": ("Bath Island", [("Bath Island", 25)], None),
 "buffer-zone-karachi": ("Buffer Zone", [("Buffer Zone", 32)], None),
 "clifton-block-2-karachi": ("Clifton Block 2", [("Clifton Quarters (excluding Shireen Jinnah Colony and Clifton Block-I)", 40)], None),
 "clifton-block-9-karachi": ("Clifton Block 9", [("Clifton Quarters (excluding Shireen Jinnah Colony and Clifton Block-I)", 40)], None),
 "clifton-karachi": ("Clifton", [("Clifton Block-I", 39), ("Clifton Quarters (excluding Shireen Jinnah Colony and Block-I)", 40)], None),
 "dha-karachi": ("DHA Karachi", [("DHA Phase I to VII (excluding Naval Housing Society Zamzama)", 46), ("DHA Phase VIII and VIII Extension", 48)], None),
 "dha-phase-1-karachi": ("DHA Phase 1", [("DHA Phase I to VII (excluding Naval Housing Society Zamzama)", 46)], None),
 "dha-phase-2-karachi": ("DHA Phase 2", [("DHA Phase I to VII (excluding Naval Housing Society Zamzama)", 46)], None),
 "dha-phase-6-karachi": ("DHA Phase 6", [("DHA Phase I to VII (excluding Naval Housing Society Zamzama)", 46)], None),
 "fb-area-karachi": ("FB Area", [("Federal B Area, Blocks 1-3, 7-9, 14-20", 68), ("Federal B Area, Blocks 4-6, 10-13, 21, 22", 69)], None),
 "gulberg-karachi": ("Gulberg", [], "GULBERG SUB-DIVISION"),
 "gulistan-jauhar-karachi": ("Gulistan-e-Jauhar", [("Gulistan-e-Jauhar, Blocks 2, 3, 14, 15, 16", 80), ("Gulistan-e-Jauhar, other blocks", 81)], None),
 "gulshan-block-1-karachi": ("Gulshan Block 1", [("Gulshan-e-Iqbal Blocks 1, 2, 3", 86)], None),
 "gulshan-block-7-karachi": ("Gulshan Block 7", [("Gulshan-e-Iqbal Blocks 4, 6, 7, 17", 85)], None),
 "gulshan-iqbal-karachi": ("Gulshan-e-Iqbal", [("Gulshan-e-Iqbal Blocks 1, 2, 3", 86), ("Gulshan-e-Iqbal Blocks 4, 6, 7, 17", 85), ("Gulshan-e-Iqbal, other blocks", 87)], None),
 "keamari-karachi": ("Keamari", [("Kiamari", 118)], None),
 "korangi-karachi": ("Korangi", [("Korangi Industrial Area", 122), ("Korangi Creek (Cantonment Board)", 120)], None),
 "landhi-karachi": ("Landhi", [("Landhi Industrial Area", 125)], None),
 "liaquatabad-karachi": ("Liaquatabad", [], "LIAQUATABAD SUB-DIVISION"),
 "malir-karachi": ("Malir", [("Malir City", 140), ("Malir Cantonment", 139)], None),
 "maripur-karachi": ("Maripur", [("Maripur", 143)], None),
 "model-colony-karachi": ("Model Colony", [("Model Colony", 149)], None),
 "nazimabad-karachi": ("Nazimabad", [("Nazimabad", 162)], "NAZIMABAD SUB-DIVISION"),
 "new-karachi": ("New Karachi", [], "NEW KARACHI SUB-DIVISION"),
 "north-nazimabad-karachi": ("North Nazimabad", [("North Nazimabad, Blocks B and F", 171), ("North Nazimabad, other blocks", 172)], None),
 "orangi-town-karachi": ("Orangi Town", [("Orangi Town", 179)], "ORANGI SUB-DIVISION"),
 "pechs-karachi": ("PECHS", [("Pakistan Employees Cooperative Housing Society", 184)], None),
 "qasba-colony-karachi": ("Qasba Colony", [("Qasba Colony", 194)], None),
 "saddar-karachi": ("Saddar", [], "SADDAR SUB-DIVISION"),
 "shah-faisal-colony-karachi": ("Shah Faisal Colony", [("Shah Faisal Colony", 213)], None),
 "site-karachi": ("SITE", [("SITE Industrial Area", 225)], None),
 "soldier-bazaar-karachi": ("Soldier Bazaar", [("Soldier Bazar Quarters", 226)], None),
 "superhighway-karachi": ("Superhighway", [("SITE II, Superhighway", 224)], None),
 "surjani-town-karachi": ("Surjani Town", [("Surjani Town, KDA Scheme-41", 228)], None),
}
SAME_ROW = {"dha-phase-1-karachi", "dha-phase-2-karachi", "dha-phase-6-karachi", "clifton-block-2-karachi", "clifton-block-9-karachi"}
MERGES = {"blogs/tax-consultant-mauripur-karachi.html": "blogs/tax-consultant-maripur-karachi.html",
          "blogs/tax-consultant-defence-phase-2-karachi.html": "blogs/tax-consultant-dha-phase-2-karachi.html",
          "blogs/tax-consultant-near-me-malir-karachi.html": "blogs/tax-consultant-malir-karachi.html",
          "blogs/tax-consultant-near-me-north-nazimabad-karachi.html": "blogs/tax-consultant-north-nazimabad-karachi.html"}


def num(x):
    x = str(x).replace(",", "")
    return int(x) if x.isdigit() else None


def k236(v):
    return 0.105 if v <= 50_000_000 else 0.145 if v <= 100_000_000 else 0.185


def ex_rows(nm, unit_label, base, qty_list, kind):
    out = []
    for qty, lab in qty_list:
        v = base * qty
        out.append(f"<tr><td>{E(nm)} {lab} {kind}</td><td>Rs {v:,}</td><td>Rs {round(v * 0.0125):,}</td><td>Rs {round(v * k236(v)):,}</td>"
                   f"<td>Rs {round(v * 0.0275):,}</td><td>Rs {round(v * 0.115):,}</td></tr>")
    return "".join(out)


def tax_note(nm):
    return (f'<p>{E(nm)} buyers pay 236K on this value; {E(nm)} sellers pay 236C on the price (<a href="{ITO}" {L} target="_blank" rel="noopener">{E(nm)}: Tenth Schedule</a>).</p>\n')


EXH = lambda nm: (f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)} example</th><th>{E(nm)} value</th><th>236K 1.25%</th><th>{E(nm)} 236K off-ATL</th>'
                  f'<th>236C 2.75%</th><th>{E(nm)} 236C 11.5%</th></tr></thead><tbody>')


def block_khi(stem):
    nm, rows, _ = KHI[stem]
    no, dt, url = SRO["karachi"]
    trs = []
    for lab, s in rows:
        v = KR[s]["vals"]
        cells = "".join(f"<td>{('Rs ' + x) if num(x) else 'not valued'}</td>" for x in v[:5])
        trs.append(f"<tr><td>{E(lab)} (S.No. {s})</td>{cells}</tr>")
    v0 = KR[rows[0][1]]["vals"]
    base, kind = (num(v0[0]), "residential plot") if num(v0[0]) else (num(v0[2]), "commercial plot")
    ex = ex_rows(nm, "sq ft", base, [(1080, "120 sq yd"), (2160, "240 sq yd")], kind) if base else ""
    head = "".join(f"<th>{E(nm)} {c.lower()}</th>" if i % 2 == 0 else f"<th>{c}</th>" for i, c in enumerate(KCOLS[:5]))
    return (f'<div class="ka-fmv">\n<h2 id="fbr-value">FBR Value of Property in {E(nm)}</h2>\n'
            f'<p>{E(nm)} values per square foot, s.68, <a href="{url}" {L} target="_blank" rel="noopener">{no}</a>:</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)} entry</th>{head}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>\n'
            + (tax_note(nm) + EXH(nm) + ex + "</tbody></table></div>\n" if ex else "") + "</div>\n")


def block_psh(stem):
    nm, rows = PSH[stem]
    no, dt, url = SRO["peshawar"]
    trs = "".join(f"<tr><td>{E(lab)} (S.No. {s})</td><td>Rs {c:,}</td><td>Rs {r:,}</td></tr>" for lab, s, c, r in rows)
    base = rows[0][3]
    ex = ex_rows(nm, "marla", base, [(5, "5 marla"), (20, "1 kanal")], "residential plot")
    return (f'<div class="ka-fmv">\n<h2 id="fbr-value">FBR Value of Property in {E(nm)}, Peshawar</h2>\n'
            f'<p>{E(nm)} values per marla, s.68, <a href="{url}" {L} target="_blank" rel="noopener">{no}</a>:</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)} entry</th><th>{E(nm)} commercial</th><th>{E(nm)} residential</th></tr></thead>'
            f'<tbody>{trs}</tbody></table></div>\n' + tax_note(nm) + EXH(nm) + ex + "</tbody></table></div>\n</div>\n")


def facts(stem):
    if stem in KHI:
        nm, rows, cen = KHI[stem]
        return dict(name=nm, dist="Karachi", city="karachi", stem=stem, rows=rows, cen=cen)
    nm, rows = PSH[stem]
    return dict(name=nm, dist="Peshawar", city="peshawar", stem=stem, rows=rows, cen=None)


def value_phrase(f):
    if f["city"] == "karachi" and f["rows"]:
        v = KR[f["rows"][0][1]]["vals"]
        if num(v[0]):
            return f"FBR values {f['name']} residential plots at Rs {v[0]} a square foot ({SRO['karachi'][0]})"
        return f"FBR values {f['name']} commercial plots at Rs {v[2]} a square foot ({SRO['karachi'][0]})"
    if f["city"] == "peshawar":
        lab, s, c, r = f["rows"][0]
        return f"FBR values {f['name']} residential land at Rs {r:,} a marla ({SRO['peshawar'][0]})"
    return None


def short_answer(_s, f):
    nm = f["name"]
    parts = []
    vp = value_phrase(f)
    if vp:
        parts.append(vp + f"; {nm} buyers pay 236K on it.")
    if f["cen"]:
        c = CENSUS[f["cen"]]
        parts.append(f"{f['cen'].title().replace('Sub-Division', 'sub-division')} ({nm}) had {c['pop']} people at Census 2023.")
    if f["city"] == "karachi":
        parts.append(f"{nm} filers: RTO in IRIS. {nm} services: SRB. {nm} work done online.")
    else:
        parts.append(f"{nm} filers: RTO Peshawar. {nm} services: KPRA. {nm} work done online.")
    return " ".join(parts)


def section(_s, f):
    nm = f["name"]
    rows = []
    vp = value_phrase(f)
    if vp:
        no, dt, url = SRO[f["city"]]
        rows.append((f"{nm} FBR value", vp.split(" (")[0].replace(f"FBR values {nm} ", ""), f'<a href="{url}" {L} target="_blank" rel="noopener">{E(nm)}: {no}</a>'))
    if f["cen"]:
        c = CENSUS[f["cen"]]
        g = f", {c['growth']}% a year since 2017" if c.get("growth") else ""
        rows.append((f"{nm} population", f"{c['pop']} in {f['cen'].title()} (2023){g}", f'<a href="{S_PBS}" {L} target="_blank" rel="noopener">{E(nm)}: PBS Table 1</a>'))
    if f["city"] == "karachi":
        rows.append((f"{nm} FBR office", f"{nm}: RTO-I or RTO-II Karachi (IRIS)",
                     f'<a href="{P.S_FBR}" {L} target="_blank" rel="noopener">{E(nm)}: FBR offices</a>'))
        rows.append((f"{nm} DNFBPs", f"Director (DNFBPs) Karachi for {nm}", f'<a href="{P.S_SRO}" {L} target="_blank" rel="noopener">{E(nm)}: S.R.O. 1497</a>'))
        rows.append((f"{nm} services tax", f"SRB registers {nm} services", f'<a href="http://www.srb.gos.pk/" {L} target="_blank" rel="noopener">{E(nm)}: SRB</a>'))
    else:
        rows.append((f"{nm} FBR office", f"RTO Peshawar serves {nm}", f'<a href="{P.S_FBR}" {L} target="_blank" rel="noopener">{E(nm)}: FBR offices</a>'))
        rows.append((f"{nm} DNFBPs", f"Director (DNFBPs) KP for {nm}", f'<a href="{P.S_SRO}" {L} target="_blank" rel="noopener">{E(nm)}: S.R.O. 1497</a>'))
        rows.append((f"{nm} services tax", f"KPRA registers {nm} services", f'<a href="https://kpra.gov.pk/" {L} target="_blank" rel="noopener">{E(nm)}: KPRA</a>'))
    trs = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{c}</td></tr>" for a, b, c in rows)
    return (f'<h2 id="local-tax-facts">Local Tax Facts for {E(nm)}</h2>\n<p>{E(nm)} facts checked {P.DLONG}.</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)}</th><th>Fact</th><th>Source</th></tr></thead><tbody>{trs}</tbody></table></div>\n')


def faqs(_s, f):
    nm = f["name"]
    out = []
    vp = value_phrase(f)
    if vp:
        out.append((f"{nm}: what value does FBR use for property?", vp + "."))
    if f["city"] == "karachi":
        out.append((f"{nm}: who collects sales tax on services?", f"{nm} services: Sindh Revenue Board. {nm} goods: FBR."))
    else:
        out.append((f"{nm}: who supervises DNFBPs?", f"{nm} DNFBPs: Director (DNFBPs) KP, S.R.O. 1497(I)/2026."))
    return out


def merge():
    vj = json.load(open(ROOT + "vercel.json"))
    have = {r["source"] for r in vj["redirects"]}
    u = lambda p: "/" + p[:-5]
    for kid, par in MERGES.items():
        if u(kid) not in have and os.path.exists(ROOT + kid):
            vj["redirects"].append({"source": u(kid), "destination": u(par), "permanent": True})
    json.dump(vj, open(ROOT + "vercel.json", "w"), indent=2)
    sm = open(ROOT + "sitemap.xml", encoding="utf-8").read()
    bl = open(ROOT + "blogs.html", encoding="utf-8").read()
    for kid in MERGES:
        x = u(kid)
        sm = re.sub(r"\s*<url>\s*<loc>https://kambohassociates\.com" + re.escape(x) + r"</loc>.*?</url>", "", sm, flags=re.S)
        slug = x.split("/")[-1]
        bl = re.sub(r'\n  \{\n    id: "' + re.escape(slug) + r'",.*?\n  \},', "", bl, flags=re.S)
        bl = re.sub(r'      <a href="' + re.escape(x) + r'"[^\n]*\n', "", bl)
    open(ROOT + "sitemap.xml", "w", encoding="utf-8").write(sm)
    open(ROOT + "blogs.html", "w", encoding="utf-8").write(bl)
    import glob
    rep = {f'href="{u(k)}"': f'href="{u(p)}"' for k, p in MERGES.items()}
    for g in glob.glob(ROOT + "**/*.html", recursive=True):
        rel = g[len(ROOT):]
        if rel.startswith(("content/", "node_modules/")) or rel in MERGES:
            continue
        t = open(g, encoding="utf-8").read(); o = t
        for a, b in rep.items():
            t = t.replace(a, b)
        if t != o:
            open(g, "w", encoding="utf-8").write(t)


def main():
    merge()
    P.MERGE = {}
    P.short_answer, P.section, P.faqs = short_answer, section, faqs
    done = fmv = 0
    for stem in list(KHI) + list(PSH):
        p = ROOT + f"blogs/tax-consultant-{stem}.html"
        if not os.path.exists(p):
            print("missing", stem); continue
        f = facts(stem)
        P.facts = lambda _s, f=f: f
        if P.apply(stem):
            done += 1
        t = open(p, encoding="utf-8").read()
        # same FBR row as the parent area page: the value stays in the facts table only (a full block would duplicate the parent)
        if 'class="ka-fmv"' in t or not (f["rows"]) or stem in SAME_ROW:
            continue
        blk = block_khi(stem) if stem in KHI else block_psh(stem)
        m = re.search(r"</table></div>\n", t[t.find('id="local-tax-facts"'):]) if 'id="local-tax-facts"' in t else None
        k = (t.find('id="local-tax-facts"') + m.end()) if m else t.find("<h2", t.find("<article"))
        t = t[:k] + blk + t[k:]
        t = re.sub(r'<details class="ka-toc".*?</details>\n?', "", t, count=1, flags=re.S)
        open(p, "w", encoding="utf-8").write(t)
        fmv += 1
    print("merged", len(MERGES), "local facts", done, "fbr value sections", fmv)


if __name__ == "__main__":
    main()
