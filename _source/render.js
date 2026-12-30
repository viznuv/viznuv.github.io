// Prints cv.html to PDF and draws the image used when a link is shared.
// Needs Playwright:  node _source/render.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const server = http.createServer((q, r) => {
  const f = path.join(root, q.url === '/' ? 'index.html' : decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
  r.end(fs.readFileSync(f));
});
server.listen(0, async () => {
  const base = `http://localhost:${server.address().port}`;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(base + '/cv.html', { waitUntil: 'networkidle' });
  // links inside the PDF must point at the live site, not at this local server
  await page.evaluate(() => document.querySelectorAll('main a[href^="/"]').forEach(a => { a.href = 'https://viznuv.github.io' + a.getAttribute('href'); }));
  await page.pdf({ path: path.join(root, 'vishnu-prasad-v-cv.pdf'), format: 'A4', preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>', footerTemplate: '<div style="font:8pt Georgia,serif;color:#555;width:100%;text-align:center">Vishnu Prasad V · <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
  await page.setViewportSize({ width: 1200, height: 630 });
  await page.goto(base + '/', { waitUntil: 'networkidle' });
  await page.setContent(`<base href="${base}/"><link rel="stylesheet" href="styles.css"><body style="display:grid;grid-template-columns:1fr 448px;height:630px;overflow:hidden;margin:0">
    <div style="padding:0 40px 0 72px;align-self:center"><h1 style="font-size:78px;margin:0 0 22px">Vishnu Prasad V</h1>
    <p style="font:32px/1.4 var(--sans);color:#5a5d63;margin:0 0 34px">Assistant Professor of Management<br>SPJIMR, Mumbai</p>
    <p style="font-size:34px;line-height:1.3;margin:0">Artificial intelligence, consumers and brands</p></div>
    <img src="profile.jpg" style="width:448px;height:630px;object-fit:cover;object-position:74% 50%"></body>`, { waitUntil: 'networkidle' });
  await page.screenshot({ path: path.join(root, 'assets/share.jpg'), type: 'jpeg', quality: 86 });
  await page.setViewportSize({ width: 180, height: 180 });
  await page.setContent(`<body style="margin:0"><img src="${base}/assets/icon.svg" width="180" height="180" style="display:block">`, { waitUntil: 'networkidle' });
  await page.screenshot({ path: path.join(root, 'assets/apple-touch-icon.png') });
  await browser.close(); server.close();
});
