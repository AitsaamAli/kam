"""Internal-link gaps found by links_seo_audit.py (14 Dec 2026), fixed with 'Related guides' entries on closely related pages.

IL5 (inbound only from /blogs): how-non-filers-are-caught-by-fbr-lahore, multiple-rental-properties-..., tax-return-filing-johar-town-block-h2-lahore
   (their other inbound links sat on pages whose URLs 301 elsewhere, so they were never served).
IL6 (no link path from the homepage): tax-for-ai-agencies-pakistan, tax-for-automation-businesses-pakistan.
IL6b (click depth 4): digital-agency-compliance-pakistan, stripe-income-tax-pakistan.
Same ka-related box as content/seo-quickwins/interlink.py. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
PLAN = {
    'blogs/non-filer-consequences-pakistan-2026.html': ['/blogs/how-non-filers-are-caught-by-fbr-lahore'],
    'blogs/frozen-bank-account-non-filer-lahore.html': ['/blogs/how-non-filers-are-caught-by-fbr-lahore'],
    'blogs/rental-income-tax-guide-pakistan-2026.html': ['/blogs/multiple-rental-properties-combined-income-expense-claim-pakistan-2026'],
    'blogs/salary-rental-business-multiple-income-tax-return-pakistan-2026.html': ['/blogs/multiple-rental-properties-combined-income-expense-claim-pakistan-2026'],
    'tax-consultant-johar-town-lahore.html': ['/blogs/tax-return-filing-johar-town-block-h2-lahore'],
    'ai-business-tax-pakistan.html': ['/tax-for-ai-agencies-pakistan', '/tax-for-automation-businesses-pakistan', '/digital-agency-compliance-pakistan'],
    'saas-company-tax-pakistan.html': ['/tax-for-automation-businesses-pakistan', '/stripe-income-tax-pakistan'],
    'wise-business-account-tax-pakistan.html': ['/stripe-income-tax-pakistan'],
    # its only in-text links were 'income tax slabs' anchors, retargeted to the slab page by fix_anchor_targets.py
    'blogs/how-to-file-income-tax-return-fbr-iris-2026.html': ['/blogs/income-tax-return-filing-pakistan'],
    'blogs/tax-return-salaried-employee-pakistan.html': ['/blogs/income-tax-return-filing-pakistan'],
    # 16 Dec 2026: pages reachable only through the JS list on /blogs, or at depth 4 without it (IL6c / IL6d)
    'blogs/tax-return-for-freelancers-2026.html': ['/blogs/freelancers-extra-15-days-file-tax-return-pakistan'],
    'blogs/freelancer-tax-pakistan-2026.html': ['/blogs/freelancers-extra-15-days-file-tax-return-pakistan'],
    'blogs/overseas-pakistani-tax-filing-2026.html': ['/blogs/overseas-pakistanis-ntn-filing-october-15-extension'],
    'blogs/ntn-registration-overseas-pakistanis-guide.html': ['/blogs/overseas-pakistanis-ntn-filing-october-15-extension'],
    'blogs/tax-return-deadline-passed-31-october-2026-next-steps.html': ['/blogs/will-fbr-extend-deadline-again-after-october-15-pakistan', '/blogs/15-day-countdown-checklist-file-tax-return-october-15-pakistan'],
    'blogs/kamboh-associates-reviews-pakistan-tax-consultant.html': ['/blogs/how-to-verify-tax-consultant-legitimate-pakistan'],
}


def label(path):
    t = open(f'{ROOT}{path.lstrip("/")}.html', encoding='utf-8').read()
    x = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S).group(1))).strip()
    x = ' '.join(x.split())
    return x if len(x) <= 90 else x[:87].rsplit(' ', 1)[0] + '…'


n = 0
for h, paths in PLAN.items():
    t = open(ROOT + h, encoding='utf-8').read()
    have = set(re.findall(r'href="(/[^"#?]*)"', t))
    items = [p for p in paths if p not in have]
    if not items:
        continue
    lis = ''.join(f'<li><a href="{p}">{html.escape(label(p))}</a></li>' for p in items)
    if '<ul class="ka-related-list">' in t:
        t = t.replace('<ul class="ka-related-list">', '<ul class="ka-related-list">' + lis, 1)
    else:
        i = t.find('<footer class="ka-footer"')
        if i < 0:
            print('no footer', h)
            continue
        box = f'<aside class="ka-related" aria-label="Related guides"><p class="ka-related-h">Related guides</p><ul class="ka-related-list">{lis}</ul></aside>\n'
        t = t[:i] + '<div class="ka-related-wrap">' + box + '</div>' + t[i:]
    open(ROOT + h, 'w', encoding='utf-8').write(t)
    n += len(items)
print('links added', n)
