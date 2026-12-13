"""Form ATL-U pages refresh (13 Dec 2026). The owner chose to improve the 11 existing ATL-U guides instead of adding new
ones: Google suggestions and Search Console queries (form pdf/download, SRO, 'not showing on IRIS') were already served
by these pages, so new URLs would cannibalise them. This adds the missing query answers as visible FAQs + FAQPage schema
and moves dateModified to the edit date. Law quotes for the same pages are in content/aeo/law_quotes.py. Idempotent."""
import json, re, html

ROOT = '/home/user/kam/'
DATE = '2026-12-13'
PAGES = ['form-atl-u-fbr-guide-2026', 'form-atl-u-iris-submit-step-by-step', 'active-late-filer-meaning-form-atl-u-2026',
         'filer-fee-2026-pakistan-late-filer-cost', 'late-filer-tax-on-property-sale-form-atl-u', 'late-filer-tax-on-bank-profit-form-atl-u',
         'form-atl-u-property-purchase-6-months-breach', 'form-atl-u-salaried-pensioners-late-return',
         'form-atl-u-freelancers-traders-overseas', 'filer-kaise-bane-2026-form-atl-u', 'late-filer-atl-surcharge-or-form-atl-u-undertaking-2026']
FAQ = {
    'form-atl-u-fbr-guide-2026': [
        ("Can I download Form ATL-U as a PDF?",
         "There is no paper form to print and post. Form ATL-U is furnished online in IRIS under your own login after the late return is filed, and IRIS gives an acknowledgement you can download as a PDF. Keep that PDF: it shows the date your six months start."),
        ("Which SRO introduced Form ATL-U?",
         "SRO 2097(I)/2026 dated 10 November 2026 prescribes Form ATL-U for the undertaking in section 182A(3) of the Income Tax Ordinance, a sub-section the Finance Act 2026 added."),
    ],
    'form-atl-u-iris-submit-step-by-step': [
        ("Why is Form ATL-U not showing on my IRIS?",
         "The undertaking follows a late return, so first file the return for that tax year and make sure it is complete, then check again. If you need ATL status for a transaction this week, paying the section 182A surcharge (Rs 25,000 for an individual) is the other route."),
    ],
}


def faq_html(q, a):
    return (f'<div class="faq-item"><div class="faq-q">{html.escape(q)} <i class="fas fa-chevron-down"></i></div>'
            f'<div class="faq-a">{html.escape(a)}</div></div>')


n = 0
for s in PAGES:
    f = f'{ROOT}blogs/{s}.html'
    t = o = open(f, encoding='utf-8').read()
    for q, a in FAQ.get(s, []):
        if html.escape(q) in t:
            continue
        last = t.rfind('<div class="faq-item">')
        end = t.find('</div></div>', last) + len('</div></div>')
        t = t[:end] + faq_html(q, a) + t[end:]
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            d = json.loads(m.group(1))
            if d.get('@type') == 'FAQPage':
                d['mainEntity'].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
                t = t[:m.start(1)] + json.dumps(d, ensure_ascii=False) + t[m.end(1):]
                break
    t = re.sub(r'"dateModified": ?"[^"]*"', f'"dateModified": "{DATE}"', t)
    t = re.sub(r'(article:modified_time" content=")[^"]*', r'\g<1>' + DATE, t)
    if t != o:
        open(f, 'w', encoding='utf-8').write(t); n += 1
print('pages changed', n)
