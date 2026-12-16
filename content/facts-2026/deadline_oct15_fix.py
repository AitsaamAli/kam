"""Pages written around the 15 October 2026 extension that never say it moved again (found 16 Dec 2026).
Adds the same dated ka-update note used by deadline_7e_fix.py: FBR extended the TY2026 deadline to 31 October 2026,
which has passed. Body text is left as written. Idempotent (marker ka-update)."""
import re

R = '/home/user/kam/'
L = 'style="color:#B45309;font-weight:600;text-decoration:underline"'
BOX = ('<div class="ka-update" style="background:#FFFBEB;border:1px solid #F59E0B;border-radius:10px;padding:10px 14px;margin:12px 0 18px;'
       'color:#1E293B;font-size:.9rem;line-height:1.6"><strong>Update, 16 December 2026:</strong> '
       'This page was written when the deadline was 15 October 2026. FBR later extended the Tax Year 2026 deadline to 31 October 2026, '
       'and that date has passed. You can still file late: '
       f'<a href="/blogs/tax-return-deadline-passed-31-october-2026-next-steps" {L}>next steps</a>, '
       f'<a href="/blogs/late-filing-penalty-income-tax-pakistan" {L}>section 182 penalty</a>.</div>\n')
PAGES = [
    'blogs/overseas-pakistanis-ntn-filing-october-15-extension.html',
    'blogs/15-day-countdown-checklist-file-tax-return-october-15-pakistan.html',
    'blogs/active-taxpayer-list-october-15-extension-impact-pakistan.html',
]


def place(t, box):
    for pat in (r'<p class="article-lead">.*?</p>\n?', r"<article[^>]*>\n?", r"</h1>\n?"):
        m = re.search(pat, t, re.S)
        if m:
            return t[:m.end()] + box + t[m.end():]
    return None


n = 0
for p in PAGES:
    t = open(R + p, encoding='utf-8').read()
    if 'class="ka-update"' in t or '31 October 2026' in t:
        continue
    t2 = place(t, BOX)
    if t2:
        open(R + p, 'w', encoding='utf-8').write(t2)
        n += 1
print('notes added', n)
