"""Audit fix S3 (8 Dec 2026): every FAQPage question must be visible on the page (Google FAQ structured data rules).
- Pages whose schema text differs from the visible text only by wording/dash: schema name set to the visible text.
- City pages where part2/part11 added schema Q&A but the page's FAQ list uses its own markup (div.fq / div.faq-list):
  the same Q&A is added visibly to that list. Idempotent."""
import html, json, re

ROOT = "/home/user/kam/"
RENAME = {
    "blogs/fbr-penalty-pakistan-2026.html": {"Can the default surcharge be waived?": "Can the default surcharge be waived like the penalty?"},
    "blogs/income-tax-return-2026-iris-live-pakistan.html": {
        "Pehli baar return file karne wale kya karein?": "Pehli baar return file karne wale kya karein — kahan se shuru karein?"},
    "blogs/provident-fund-gratuity-tax-pakistan.html": {
        "I received both gratuity and PF in the same year - how do I file?": "I received both gratuity and PF in the same year — how do I file?"},
    "blogs/tax-for-commission-agents-pakistan.html": {
        "I work with multiple insurance companies - how do I file one return?": "I work with multiple insurance companies — how do I file one return?",
        "My insurance company deducted WHT but I have no NTN - what happens?": "My insurance company deducted WHT but I have no NTN — what happens?"},
}
ADD = ["blogs/tax-consultant-zhob.html", "blogs/ntn-registration-zhob.html", "blogs/tax-consultant-dera-ghazi-khan.html"]
FAQ_RE = r'<script type="application/ld\+json">(\{[^<]*"@type": "FAQPage".*?)</script>'


def visible(t):
    b = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", b)))


def main():
    for p, m in RENAME.items():
        t = open(ROOT + p, encoding="utf-8").read(); o = t
        for a, b in m.items():
            t = t.replace(json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False))
        if t != o:
            open(ROOT + p, "w", encoding="utf-8").write(t)
        print(p, "renamed" if t != o else "unchanged")
    for p in ADD:
        t = open(ROOT + p, encoding="utf-8").read()
        d = json.loads(re.search(FAQ_RE, t, re.S).group(1))
        vis = visible(t)
        miss = [(q["name"], q["acceptedAnswer"]["text"]) for q in d["mainEntity"] if q["name"] not in vis]
        if not miss:
            print(p, "ok"); continue
        if '<div class="fq">' in t:
            items = "".join(f'<div class="fi"><div class="fq-q">{html.escape(q)} <i class="fas fa-plus"></i></div>'
                            f'<div class="fq-a">{html.escape(a)}</div></div>' for q, a in miss)
            t = t.replace('<div class="fq">', '<div class="fq">' + items, 1)
        elif '<div class="faq-list">' in t:
            items = "".join(f'<div class="faq-item"><div class="faq-q">{html.escape(q)} <i class="fas fa-chevron-down"></i></div>'
                            f'<div class="faq-a">{html.escape(a)}</div></div>' for q, a in miss)
            t = t.replace('<div class="faq-list">', '<div class="faq-list">' + items, 1)
        else:
            print(p, "NO CONTAINER"); continue
        open(ROOT + p, "w", encoding="utf-8").write(t)
        print(p, "added", len(miss))


if __name__ == "__main__":
    main()
