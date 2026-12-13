"""Contextual inbound links for the city sole proprietorship guides (13 Dec 2026): each gets 'Related guides' entries on
closely related existing pages (same city's NTN page, the national and Lahore sole proprietorship pages, the region's DNFBP page,
an area page in the same city). Same ka-related box as content/seo-quickwins/interlink.py. Idempotent."""
import html, re

ROOT = '/home/user/kam/'
S = 'sole-proprietorship-registration-'
PLAN = {
    'blogs/sole-proprietorship-registration-pakistan.html': [S + c for c in ('karachi', 'islamabad', 'rawalpindi', 'faisalabad')],
    'blogs/sole-proprietorship-registration-lahore.html': [S + c for c in ('karachi', 'peshawar', 'sialkot', 'hyderabad')],
    'blogs/ntn-registration-karachi.html': [S + 'karachi'],
    'blogs/ntn-registration-hyderabad.html': [S + 'hyderabad'],
    'blogs/ntn-registration-islamabad.html': [S + 'islamabad'],
    'blogs/ntn-registration-rawalpindi.html': [S + 'rawalpindi'],
    'blogs/ntn-registration-peshawar.html': [S + 'peshawar'],
    'blogs/ntn-registration-faisalabad.html': [S + 'faisalabad'],
    'blogs/ntn-registration-sialkot.html': [S + 'sialkot'],
    'blogs/dnfbp-registration-karachi-sindh.html': [S + 'karachi', S + 'hyderabad'],
    'blogs/dnfbp-registration-islamabad-rawalpindi.html': [S + 'islamabad', S + 'rawalpindi'],
    'blogs/dnfbp-registration-peshawar-kp.html': [S + 'peshawar'],
    'blogs/tax-consultant-tariq-road-karachi.html': [S + 'karachi'],
    'blogs/tax-consultant-latifabad-hyderabad.html': [S + 'hyderabad'],
    'blogs/tax-consultant-blue-area-islamabad.html': [S + 'islamabad'],
    'blogs/tax-consultant-saddar-rawalpindi.html': [S + 'rawalpindi'],
    'blogs/tax-consultant-university-town-peshawar.html': [S + 'peshawar'],
    'blogs/tax-consultant-d-ground-faisalabad.html': [S + 'faisalabad'],
    'blogs/paris-road-sialkot.html': [S + 'sialkot'],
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
