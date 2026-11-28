"""Part 7b (28 Nov 2026): Hyderabad areas Latifabad and Qasimabad. Facts: PBS Census 2023 Table 1 (Sindh) talukas,
FBR field offices (RTO Hyderabad, A-49, S.I.T.E Area), S.R.O. 1497(I)/2026 (Director DNFBPs Karachi covers RTO Hyderabad), SRB.
No Hyderabad valuation S.R.O. was found on FBR's valuation pages, so no property value is quoted. Not done, by FBR data:
Faisalabad (S.R.O. 651(I)/2026 amends S.R.O. 1688(I)/2024 but is a scan we cannot read, so no row is safe to quote), Multan
(khasra-level table; amendment S.R.O. 650(I)/2026 only partly legible), Quetta (S.R.O. 1723(I)/2024 column headings cannot be
assigned with certainty); hyderabad-qasimabad keeps its own topic (Qasimabad facts go on qasimabad-hyderabad only). Idempotent."""
import html, json, sys
sys.path.insert(0, "/home/user/kam/content/city-expand")
import part2 as P

P.DATE, P.DLONG = "2026-11-28", "28 November 2026"
E = html.escape
L = 'style="color:#0D9488"'
C = json.load(open(P.ROOT + "content/city-expand/census_other_2023.json"))["sindh"]
S_PBS = "https://www.pbs.gov.pk/wp-content/uploads/census_tables/tables/table_1_sindh_districts.pdf"
PAGES = {"latifabad-hyderabad": ("Latifabad", "LATIFABAD TALUKA"), "qasimabad-hyderabad": ("Qasimabad", "QASIMABAD TALUKA")}


def facts(stem):
    nm, unit = PAGES[stem]
    return dict(name=nm, dist="Hyderabad", unit=unit, c=C[unit])


def short_answer(_s, f):
    nm, c = f["name"], f["c"]
    return (f"{f['unit'].title()} ({nm}) had {c['pop']} people at Census 2023, {c['urban']}% urban. {nm} filers: RTO Hyderabad, S.I.T.E Area. "
            f"{nm} services: SRB. {nm} DNFBPs: Director (DNFBPs) Karachi. {nm} work done online.")


def section(_s, f):
    nm, c = f["name"], f["c"]
    rows = [(f"{nm} population", f"{c['pop']} in {f['unit'].title()} (2023)" + (f", {c['pop2017']} in 2017" if c.get("pop2017") else ""), f'<a href="{S_PBS}" {L} target="_blank" rel="noopener">{E(nm)}: PBS Table 1</a>'),
            (f"{nm} households", f"{c['hh']} people per {nm} household, {c['urban']}% urban", f'<a href="{S_PBS}" {L} target="_blank" rel="noopener">{E(nm)}: PBS Table 1</a>'),
            (f"{nm} FBR office", f"RTO Hyderabad (A-49, S.I.T.E Area) for {nm}", f'<a href="{P.S_FBR}" {L} target="_blank" rel="noopener">{E(nm)}: FBR offices</a>'),
            (f"{nm} DNFBPs", f"Director (DNFBPs) Karachi, via RTO Hyderabad, for {nm}", f'<a href="{P.S_SRO}" {L} target="_blank" rel="noopener">{E(nm)}: S.R.O. 1497</a>'),
            (f"{nm} services tax", f"SRB registers {nm} services", f'<a href="http://www.srb.gos.pk/" {L} target="_blank" rel="noopener">{E(nm)}: SRB</a>')]
    trs = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{x}</td></tr>" for a, b, x in rows)
    return (f'<h2 id="local-tax-facts">Local Tax Facts for {E(nm)}</h2>\n<p>{E(nm)}, checked {P.DLONG}.</p>\n'
            f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)}</th><th>Fact</th><th>Source</th></tr></thead><tbody>{trs}</tbody></table></div>\n')


def faqs(_s, f):
    nm = f["name"]
    return [(f"{nm}: which FBR office handles income tax?", f"{nm} is in Hyderabad district, served by RTO Hyderabad at A-49, S.I.T.E Area; confirm yours in IRIS."),
            (f"{nm}: who supervises DNFBPs?", f"{nm} real estate agents and jewellers: Director (DNFBPs) Karachi, whose area includes RTO Hyderabad (S.R.O. 1497(I)/2026).")]


def main():
    P.MERGE = {}
    P.short_answer, P.section, P.faqs = short_answer, section, faqs
    done = 0
    for stem in PAGES:
        f = facts(stem)
        P.facts = lambda _s, f=f: f
        done += bool(P.apply(stem))
    print("local facts", done)


if __name__ == "__main__":
    main()
