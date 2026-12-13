"""Contextual inbound links for the 5 freelancer / online-worker guides (13 Dec 2026): 'Related guides' entries on closely
related existing pages (freelancer tax, return, PSEB, IT export, W-8BEN, salary tax, s.111, withholding, overseas, s.116A).
Same ka-related box as content/seo-quickwins/interlink.py. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
REMOTE = 'remote-job-foreign-company-tax-pakistan'
OPT = 'section-154a-final-tax-conditions-opt-out-freelancers'
PROP = 'freelancer-property-car-purchase-source-of-funds-pakistan'
TEAM = 'freelancer-hiring-team-pakistan-withholding-tax'
SRC = 'freelance-income-pakistan-source-or-foreign-income'

PLAN = {
    'blogs/freelancer-tax-pakistan-2026.html': [OPT, REMOTE, SRC],
    'blogs/tax-return-for-freelancers-2026.html': [OPT, PROP],
    'blogs/pseb-registration-freelancer-tax-exemption-pakistan.html': [OPT],
    'blogs/it-export-income-tax-pakistan.html': [OPT, TEAM],
    'blogs/w-8ben-form-pakistan-freelancers.html': [SRC],
    'blogs/tax-for-it-professionals-pakistan.html': [REMOTE, TEAM],
    'blogs/section-149-salary-tax-pakistan-2026.html': [TEAM, REMOTE],
    'blogs/fbr-section-111-notice-response-guide.html': [PROP],
    'blogs/withholding-tax-on-services-pakistan.html': [TEAM],
    'freelancer-overseas-tax-guide-pakistan.html': [SRC],
    'blogs/foreign-assets-wealth-statement-revision-116a-pakistan.html': [SRC],
    'blogs/tax-return-salaried-employee-pakistan.html': [REMOTE],
    'freelancer-wealth-statement-guide.html': [PROP, SRC],
    'blogs/property-transfer-tax-2026-27-pakistan-236c-236k.html': [PROP],
}


def label(slug):
    t = open(f'{ROOT}blogs/{slug}.html', encoding='utf-8').read()
    x = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S).group(1))).strip()
    return x if len(x) <= 90 else x[:87].rsplit(' ', 1)[0] + '…'


n = 0
for h, slugs in PLAN.items():
    t = open(ROOT + h, encoding='utf-8').read()
    have = set(re.findall(r'href="(/[^"#?]*)"', t))
    items = [s for s in slugs if f'/blogs/{s}' not in have]
    if not items:
        continue
    lis = ''.join(f'<li><a href="/blogs/{s}">{html.escape(label(s))}</a></li>' for s in items)
    if '<ul class="ka-related-list">' in t:
        t = t.replace('<ul class="ka-related-list">', '<ul class="ka-related-list">' + lis, 1)
    else:
        i = t.find('<footer class="ka-footer"')
        if i < 0:
            print('no footer', h); continue
        box = f'<aside class="ka-related" aria-label="Related guides"><p class="ka-related-h">Related guides</p><ul class="ka-related-list">{lis}</ul></aside>\n'
        t = t[:i] + '<div class="ka-related-wrap">' + box + '</div>' + t[i:]
    open(ROOT + h, 'w', encoding='utf-8').write(t)
    n += len(items)
print('links added', n)
