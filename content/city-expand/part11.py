"""Parts 11-13 of the city pages programme (29 Nov 2026): income-tax-filing-<city> and ntn-registration-<city> pages.
Method 'expand-intent' (PLAN.md): each page keeps its own job. Filing pages answer where and by when a return for that
place is filed; NTN pages answer how an NTN is obtained there. Facts:
- The city's FBR office, DNFBP director and provincial services authority, taken from the city's tax-consultant page
  (already verified: FBR regional tax offices page, S.R.O. 1497(I)/2026, PRA / SRB / KPRA / BRA), with their source links.
- ITO 2001 (amended to 30.06.2026): s.114 (return), s.116 (wealth statement), s.118 (due date; TY2026 date extended by FBR
  to 31 October 2026, owner-confirmed), s.181 (registration / NTN), s.181A (ATL), s.182 (late filing), s.182A (ATL surcharge).
Cities whose tax-consultant page has no Local Tax Facts table (AJK, GB and a few others) are left as they are.
Every table cell names the city (overlap gate lesson from part 2). Idempotent (marker 'class="ka-local ').
Checked 29 November 2026."""
import html, json, os, re, sys
sys.path.insert(0, "/home/user/kam/content/city-expand")
import part2 as P

ROOT = P.ROOT
DATE, DLONG = "2026-11-29", "29 November 2026"
E = html.escape
L = 'style="color:#0D9488"'
ITO = "https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf"
ALIAS = {"ahmedpur-east": "ahmadpur-east", "malakwal": "malikwal", "mingora": "mingora-swat"}
VJ = {r["source"]: r["destination"] for r in json.load(open(ROOT + "vercel.json"))["redirects"]}


def consult(city):
    c = ALIAS.get(city, city)
    u = f"/blogs/tax-consultant-{c}"
    u = VJ.get(u, u)
    p = ROOT + u.lstrip("/") + ".html"
    if not os.path.exists(p):
        return None
    t = open(p, encoding="utf-8").read()
    a = t.find('id="local-tax-facts"')
    if a < 0:
        return None
    rows = re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>", t[a:t.find("</table>", a)])
    d = {}
    for lab, val, src in rows:
        lab = html.unescape(lab)
        for key in ("FBR office", "DNFBPs", "services tax"):
            if lab.endswith(" " + key):
                d["name"] = lab[: -len(key) - 1]
                d[key] = (html.unescape(val), re.search(r'href="([^"]+)"', src).group(1))
    return d if {"FBR office", "DNFBPs", "services tax"} <= set(d) else None


def a_(url, txt):
    return f'<a href="{url}" {L} target="_blank" rel="noopener">{E(txt)}</a>'


def build(kind, f):
    nm = f["name"]
    off, offu = f["FBR office"]
    if off.startswith("none"):
        off = f"no RTO listed in {nm}; IRIS shows the {nm} office"
    dn, dnu = f["DNFBPs"]
    sv, svu = f["services tax"]
    rto = off.split(",")[0]
    if kind == "filing":
        short = (f"{nm} returns: IRIS Form 114(1). {nm} wealth statement: s.116. {nm} TY2026 due date: 31 October 2026, "
                 f"passed. {nm} late returns: s.182 penalty. {nm} office: {rto}.")
        rows = [(f"{nm} return form", f"{nm}: Form 114(1) in IRIS, s.114", a_(ITO, f"{nm}: ITO s.114")),
                (f"{nm} wealth statement", f"{nm} individuals: s.116, with the return", a_(ITO, f"{nm}: ITO s.116")),
                (f"{nm} TY2026 due date", f"{nm}: 31 Oct 2026 (extended), passed", a_(ITO, f"{nm}: ITO s.118")),
                (f"{nm} late return", f"{nm}: higher of 0.1% or Rs 1,000 a day", a_(ITO, f"{nm}: ITO s.182")),
                (f"{nm} tax office", off, a_(offu, f"{nm}: FBR offices"))]
        h2 = f"Filing an Income Tax Return in {nm}: Local Facts"
        faqs = [(f"{nm}: where is a return filed?", f"{nm} returns: IRIS, Form 114(1). {nm} office: {rto}."),
                (f"{nm}: penalty for a late return?", f"{nm} late returns: s.182, higher of 0.1% or Rs 1,000 a day. {nm} minimum: Rs 10,000 (salaried) or Rs 50,000.")]
    else:
        short = (f"{nm} NTNs: free IRIS registration (s.181). {nm} applicants need CNIC, mobile, email. "
                 f"{nm} office: {rto}. {nm} services: {sv}.")
        rows = [(f"{nm} NTN route", f"{nm}: IRIS registration, s.181", a_(ITO, f"{nm}: ITO s.181")),
                (f"{nm} ATL", f"{nm} NTN holders join the ATL by filing", a_(ITO, f"{nm}: ITO s.181A")),
                (f"{nm} late ATL entry", f"{nm}: Rs 25,000 individual, 50,000 AOP, 100,000 company", a_(ITO, f"{nm}: ITO s.182A")),
                (f"{nm} tax office", off, a_(offu, f"{nm}: FBR offices")),
                (f"{nm} DNFBPs", dn, a_(dnu, f"{nm}: S.R.O. 1497")),
                (f"{nm} services registration", sv, a_(svu, f"{nm}: provincial authority"))]
        h2 = f"Getting an NTN in {nm}: Local Facts"
        faqs = [(f"{nm}: is an NTN free?", f"Yes: {nm} NTNs are free, via IRIS (s.181)."),
                (f"{nm}: who supervises property dealers?", f"{nm} DNFBPs: {dn}.")]
    trs = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{c}</td></tr>" for a, b, c in rows)
    sec = (f'<h2 id="local-tax-facts">{E(h2)}</h2>\n<p>{E(nm)} facts checked {DLONG}.</p>\n'
           f'<div style="overflow-x:auto"><table><thead><tr><th>{E(nm)}</th><th>Fact</th><th>Source</th></tr></thead><tbody>{trs}</tbody></table></div>\n')
    return short, sec, faqs


def apply(path, kind, f):
    t = open(path, encoding="utf-8").read()
    if 'class="ka-local ' in t:
        return False
    short, sec, qa = build(kind, f)
    box = ('<div class="ka-local tldr-box" style="background:linear-gradient(135deg,rgba(20,184,166,.08),rgba(20,184,166,.04));border:1.5px solid '
           'rgba(20,184,166,.35);border-radius:12px;padding:16px 20px;margin:18px 0 24px;display:flex;gap:12px;align-items:flex-start">'
           '<div style="background:#14B8A6;color:#fff;border-radius:6px;padding:3px 9px;font-size:.68rem;font-weight:700;letter-spacing:.08em;'
           'flex-shrink:0;margin-top:2px">Short answer</div><p style="margin:0;font-size:.93rem;color:#1E293B;line-height:1.7">'
           + E(short) + "</p></div>\n")
    art = t.find("<article")
    k = t.find("</p>", art) + 4
    t = t[:k] + "\n" + box + t[k:]
    h = re.search(r"<details class=\"ka-toc\".*?</details>\n?", t, re.S)
    if h:
        t = t[:h.start()] + t[h.end():]
    j = t.find("<h2", k)
    t = t[:j] + sec + t[j:]
    vis = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in qa)
    if '<div class="tf-faq">' in t:
        t = t.replace('<div class="tf-faq">', '<div class="tf-faq">' + vis, 1)

    def addq(mm):
        d = json.loads(mm.group(1))
        names = {q["name"] for q in d["mainEntity"]}
        d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa if q not in names] + d["mainEntity"]
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
    t = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', addq, t, count=1, flags=re.S)
    t = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DATE}"', t, count=1)
    open(path, "w", encoding="utf-8").write(t)
    return True


def main():
    b = json.load(open(ROOT + "content/city-expand/batches.json"))
    done, skipped = 0, []
    for part in b["parts"][10:13]:
        for pg in part["pages"]:
            s = pg.replace("blogs/", "").replace(".html", "")
            if f"/blogs/{s}" in VJ:
                continue
            kind = "filing" if s.startswith("income-tax-filing-") else "ntn"
            city = s.replace("income-tax-filing-", "").replace("ntn-registration-", "")
            path = ROOT + f"blogs/{s}.html"
            f = consult(city)
            if not f or not os.path.exists(path):
                skipped.append(s); continue
            if apply(path, kind, f):
                done += 1
    print("done", done, "skipped", len(skipped), " ".join(skipped))


if __name__ == "__main__":
    main()
