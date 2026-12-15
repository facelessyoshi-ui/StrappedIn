const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.pdf({ path: process.argv[3], format: 'Letter', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-family:Inter;font-size:7px;color:#888;width:100%;padding:0 0.66in;display:flex;justify-content:space-between"><span>Strapped In · Channel strategy and 90-day plan · v4 · Dec 15, 2026</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
    margin: { top: '0.62in', bottom: '0.7in', left: '0.66in', right: '0.66in' } });
  await b.close();
})();
