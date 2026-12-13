"""Contextual inbound links for the 20 sole proprietor topic guides (13 Dec 2026): each gets 'Related guides' entries on
closely related existing pages (sole proprietor hub guides, depreciation, expenses, withholding, notices, heirs, contracts).
Same ka-related box as content/seo-quickwins/interlink.py. No sales tax return pages. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
S = 'sole-proprietor-'
LOSS, BAD, STOCK, ACCT = S + 'business-loss-carry-forward-pakistan', S + 'bad-debts-written-off-pakistan', S + 'closing-stock-valuation-pakistan', S + 'cash-vs-accrual-accounting-pakistan'
PRE, INTANG, LOAN, ELEC = S + 'pre-commencement-expenses-pakistan', S + 'intangibles-software-franchise-pakistan', S + 'business-loan-markup-deduction-pakistan', S + 'commercial-electricity-bill-tax-section-235-pakistan'
GH, BJA, MIXED, SELL = S + 'distributor-retailer-advance-tax-236g-236h-pakistan', S + 'best-judgment-assessment-section-121-pakistan', S + 'home-shop-mixed-use-expenses-pakistan', S + 'selling-business-assets-tax-pakistan'
HEIRS, VEH, LTC, P147A = S + 'transfer-business-to-children-pakistan', S + 'business-vehicle-tax-deduction-pakistan', S + 'long-term-contracts-section-36-pakistan', S + 'provincial-sales-tax-advance-tax-147a-pakistan'
SPEC, GOODS, UNPAID, FAM = S + 'speculation-business-loss-pakistan', S + 'supply-of-goods-withholding-153-pakistan', S + 'unpaid-supplier-bills-section-34-pakistan', S + 'family-members-salary-pakistan'

PLAN = {
    'blogs/sole-proprietor-complete-guide-pakistan.html': [LOSS, ACCT, STOCK, MIXED],
    'blogs/sole-proprietor-tax-return-pakistan-2026.html': [LOSS, BAD, ELEC, UNPAID],
    'blogs/sole-proprietor-records-books-fbr-pakistan.html': [ACCT, STOCK, UNPAID],
    'blogs/sole-proprietor-withholding-tax-duties-pakistan.html': [GOODS, FAM, GH],
    'blogs/sole-proprietor-cash-payment-rules-section-21-pakistan.html': [FAM, VEH],
    'blogs/sole-proprietor-advance-tax-pakistan.html': [P147A, GH, ELEC],
    'blogs/depreciation-tax-pakistan.html': [VEH, SELL, INTANG, PRE],
    'blogs/business-expense-deductible-pakistan.html': [MIXED, LOAN, PRE, BAD],
    'blogs/death-of-taxpayer-legal-heir-guide-pakistan.html': [HEIRS],
    'blogs/gift-tax-pakistan-2026.html': [HEIRS],
    'blogs/fbr-notice-response-guide-pakistan.html': [BJA],
    'blogs/fbr-audit-pakistan-2026.html': [BJA],
    'blogs/contractor-tax-pakistan-2026.html': [LTC, GOODS],
    'blogs/withholding-tax-on-contracts-pakistan.html': [LTC],
    'blogs/tax-on-car-purchase-pakistan.html': [VEH],
    'blogs/capital-gains-tax-shares-pakistan-2026.html': [SPEC],
    'blogs/advance-tax-business-loss-quarter-pakistan.html': [LOSS],
    'blogs/pra-registration-sole-proprietor-punjab.html': [P147A],
    'blogs/close-sole-proprietorship-remove-business-ntn-pakistan.html': [SELL],
    'trademark-registration-cost-pakistan.html': [INTANG],
    'blogs/minimum-tax-section-113-pakistan.html': [ELEC, GOODS],
    'blogs/sole-proprietorship-registration-pakistan.html': [PRE],
    'blogs/eobi-registration-employer-contribution-guide-pakistan.html': [FAM],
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
