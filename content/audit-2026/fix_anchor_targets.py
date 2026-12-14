"""Links whose anchor text names a different page than the one they point to (links_seo_audit.py IL9, 14 Dec 2026).
Only the href changes; anchor text and page text stay. Idempotent."""
import re

ROOT = '/home/user/kam/'
FIX = [
    # (file, regex on the link, old href, new href)
    ('blogs/tax-consultant-kahna-lahore.html', r'<a href="/blogs/tax-consultant-revenue-society-lahore">agricultural income</a>',
     '/blogs/tax-consultant-revenue-society-lahore', '/tax-on-agricultural-income-pakistan'),
    ('blogs/tax-consultant-bedian-road-lahore.html', r'<a href="/blogs/tax-consultant-revenue-society-lahore">agricultural income</a>',
     '/blogs/tax-consultant-revenue-society-lahore', '/tax-on-agricultural-income-pakistan'),
    ('index.html', r'<a href="/income-tax-filing"[^>]*>Tax Consultant Lahore Cantt</a>', '/income-tax-filing', '/tax-consultant-lahore-cantt'),
    ('blogs/property-purchase-pakistan-dubai-pakistanis.html', r'<a href="/income-tax-filing"[^>]*>Tax Consultant for Pakistanis in Dubai</a>',
     '/income-tax-filing', '/blogs/best-tax-consultant-overseas-pakistanis-dubai'),
]
for f in ('blogs/freelancer-tax-pakistan-2026.html', 'blogs/tax-for-youtube-content-creators-pakistan-2026.html', 'blogs/tax-on-foreign-remittance-pakistan.html'):
    FIX.append((f, r'<a href="/blogs/income-tax-return-filing-pakistan"[^>]*>income tax slabs Pakistan 2026</a>',
                '/blogs/income-tax-return-filing-pakistan', '/blogs/income-tax-slab-pakistan-2026'))
for f in ('fbr-ntn-registration-guide.html', 'filer-vs-nonfiler-pakistan.html', 'how-to-become-active-taxpayer-pakistan.html',
          'income-tax-return-pakistan.html', 'salaried-person-tax-return-pakistan.html'):
    FIX.append((f, r'<a href="/#tools"[^>]*>\s*<i[^>]*></i>\s*Salary Tax Calculator\s*</a>', '/#tools', '/tools/salary-tax-calculator'))
    FIX.append((f, r'<a href="/#tools"[^>]*>\s*<i[^>]*></i>\s*GST Calculator\s*</a>', '/#tools', '/gst-calculator'))

n = 0
for f, rx, old, new in FIX:
    t = open(ROOT + f, encoding='utf-8').read()
    t2, k = re.subn(rx, lambda m: m.group(0).replace(f'href="{old}"', f'href="{new}"', 1), t)
    if k:
        open(ROOT + f, 'w', encoding='utf-8').write(t2)
        n += k
print('links retargeted', n)
