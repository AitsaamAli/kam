// Loads every indexable tax page in Chromium against serve.py and records JavaScript errors, console errors and
// same-site requests that fail (404 asset, missing image, missing script). Also checks horizontal scroll at 375px.
// Usage: python3 content/audit-2026/serve.py 8099 &  [W=768|1280] node content/audit-2026/browser_scan.js  -> browser_scan_<W>.json
// External hosts (fonts, CDNs, analytics) are blocked here so results do not depend on the network.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const BASE = 'http://127.0.0.1:8099';
const findings = JSON.parse(fs.readFileSync(path.join(__dirname, 'links_seo_findings.json')));
const urls = findings.indexable_urls;
const W = Number(process.env.W || 375);   // viewport width: 375 (phone, default), 768 (tablet), 1280 (desktop)

(async () => {
  const browser = await chromium.launch();
  const out = [];
  let i = 0;
  async function worker() {
    const ctx = await browser.newContext({ viewport: { width: W, height: 800 } });
    await ctx.route('**/*', r => r.request().url().startsWith(BASE) ? r.continue() : r.abort());
    while (i < urls.length) {
      const u = urls[i++];
      const page = await ctx.newPage();
      const errs = [];
      page.on('pageerror', e => errs.push('JS: ' + String(e.message).slice(0, 160)));
      page.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text().slice(0, 160)); });
      page.on('response', r => { if (r.url().startsWith(BASE) && r.status() >= 400) errs.push(`HTTP ${r.status()}: ${r.url().replace(BASE, '')}`); });
      try {
        const resp = await page.goto(BASE + u, { waitUntil: 'load', timeout: 20000 });
        if (!resp || resp.status() !== 200) errs.push('page status ' + (resp && resp.status()));
        await page.waitForTimeout(150);
        const w = await page.evaluate(() => document.documentElement.scrollWidth);
        if (w > W + 5) errs.push(`horizontal scroll at ${W}px: ${w}px`);
      } catch (e) { errs.push('load: ' + String(e.message).slice(0, 120)); }
      await page.close();
      if (errs.length) out.push({ url: u, errors: [...new Set(errs)] });
    }
    await ctx.close();
  }
  await Promise.all(Array.from({ length: 8 }, worker));
  await browser.close();
  fs.writeFileSync(path.join(__dirname, `browser_scan_${W}.json`), JSON.stringify({ scanned: urls.length, pages_with_errors: out.length, results: out }, null, 1));
  console.log(`scanned ${urls.length}, pages with errors ${out.length}`);
})();
