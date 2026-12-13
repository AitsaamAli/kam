"""Contextual inbound links for the 5 business-removed-from-IRIS guides (13 Dec 2026): 'Related guides' entries on
closely related existing pages (add business to NTN, IRIS profile update, NTN status, cancellation, complaints,
sole proprietor registration and return). Same ka-related box as content/seo-quickwins/interlink.py. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
HUB = 'business-removed-from-fbr-iris-profile-sole-proprietor'
HEAR = 'fbr-registration-modified-without-hearing-rule-82-pakistan'
RESTORE = 'restore-removed-business-iris-modification-registration-rule-82'
EFFECT = 'business-missing-from-ntn-profile-effects-pakistan'
RET = 'file-return-business-removed-iris-profile-pakistan'

PLAN = {
    'blogs/add-business-to-ntn-iris-sole-proprietor.html': [HUB, RESTORE],
    'blogs/iris-profile-detail-ghalat-update-process-pakistan-2026.html': [HUB, RESTORE],
    'blogs/how-to-check-ntn-status-online-pakistan.html': [HUB, EFFECT],
    'blogs/ntn-cancellation-deactivation-pakistan.html': [HEAR],
    'blogs/ntn-reactivation-suspended-status-pakistan.html': [HEAR],
    'blogs/fbr-complaint-escalation-guide-iris-notice-pakistan.html': [HEAR],
    'blogs/sole-proprietorship-registration-pakistan.html': [HUB, EFFECT],
    'blogs/sole-proprietor-tax-return-pakistan-2026.html': [RET],
    'blogs/close-sole-proprietorship-remove-business-ntn-pakistan.html': [HUB],
    'blogs/duplicate-ntn-resolution-pakistan.html': [RESTORE],
    'blogs/fbr-iris-portal-guide-pakistan.html': [HUB, RET],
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
