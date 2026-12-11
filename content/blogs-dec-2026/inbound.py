"""Contextual inbound links for the 10 December 2026 guides: each gets 'Related guides' entries on 2+ closely related
existing pages (same ka-related box as content/seo-quickwins/interlink.py). Hosts hand-picked by topic. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
PLAN = {
    'blogs/section-114-notice-lahore-response-guide.html': ['fbr-notice-114-4-non-filer-return-reply-pakistan'],
    'blogs/how-to-become-active-filer-pakistan-2026.html': ['fbr-notice-114-4-non-filer-return-reply-pakistan'],
    'blogs/types-of-fbr-notices-pakistan.html': ['fbr-notice-114-4-non-filer-return-reply-pakistan', 'fbr-notice-120-3-incomplete-return-pakistan',
                                                 'fbr-demand-notice-section-137-2-pakistan', 'fbr-notice-161-1a-withholding-default-pakistan'],
    'blogs/fbr-notice-received-what-to-do-pakistan.html': ['fbr-notice-120-3-incomplete-return-pakistan', 'fbr-penalty-notice-section-182-2-reply-pakistan'],
    'blogs/wealth-statement-guide-pakistan-2026.html': ['fbr-notice-120-3-incomplete-return-pakistan', 'wealth-statement-overseas-pakistanis-non-resident'],
    'blogs/income-tax-appeal-pakistan.html': ['fbr-demand-notice-section-137-2-pakistan', 'fbr-bank-account-attachment-section-140-pakistan'],
    'blogs/default-surcharge-fbr-section-205.html': ['fbr-demand-notice-section-137-2-pakistan'],
    'blogs/tax-appeal-procedure-pakistan.html': ['fbr-recovery-notice-section-138-pakistan'],
    'blogs/fbr-notice-response-guide-pakistan.html': ['fbr-recovery-notice-section-138-pakistan', 'fbr-bank-account-attachment-section-140-pakistan'],
    'blogs/frozen-bank-account-non-filer-lahore.html': ['fbr-bank-account-attachment-section-140-pakistan'],
    'blogs/sole-proprietor-withholding-tax-duties-pakistan.html': ['fbr-notice-161-1a-withholding-default-pakistan'],
    'blogs/withholding-statement-penalty-first-time-late-filer-pakistan.html': ['fbr-notice-161-1a-withholding-default-pakistan'],
    'blogs/fbr-penalty-pakistan-2026.html': ['fbr-penalty-notice-section-182-2-reply-pakistan'],
    'blogs/late-filing-penalty-income-tax-pakistan.html': ['fbr-penalty-notice-section-182-2-reply-pakistan'],
    'blogs/overseas-pakistani-tax-return.html': ['wealth-statement-overseas-pakistanis-non-resident'],
    'blogs/fbr-non-resident-status-182-day-rule-pakistan-2026.html': ['wealth-statement-overseas-pakistanis-non-resident'],
    'blogs/property-tax-pakistan-2026.html': ['fbr-property-valuation-table-2026-pakistan'],
    'blogs/property-transfer-tax-2026-27-pakistan-236c-236k.html': ['fbr-property-valuation-table-2026-pakistan'],
    'blogs/sole-proprietor-complete-guide-pakistan.html': ['convert-sole-proprietorship-to-private-limited-company-pakistan'],
    'blogs/company-registration-pakistan-2026.html': ['convert-sole-proprietorship-to-private-limited-company-pakistan'],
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
