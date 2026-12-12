// Build print/cover.pdf from print/cover.html and mark the A4 trim inside the 3 mm bleed.
// Usage: node tools/print.js      (needs Playwright + Chromium; pypdf for the page boxes)
const { chromium } = require('playwright');
const path = require('path');
const { execFileSync } = require('child_process');
(async () => {
  const root = path.resolve(__dirname, '..');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(root, 'print/cover.html'));
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(root, 'print/cover.pdf');
  await p.pdf({ path: out, width: '216mm', height: '303mm', printBackground: true, preferCSSPageSize: true });
  await b.close();
  // TrimBox = A4 (3 mm = 8.504 pt in from each edge); BleedBox = full page
  execFileSync('python3', ['-c', `
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
r=PdfReader(sys.argv[1]); w=PdfWriter()
b=3*72/25.4
for pg in r.pages:
    W=float(pg.mediabox.width); H=float(pg.mediabox.height)
    pg.bleedbox=RectangleObject([0,0,W,H]); pg.trimbox=RectangleObject([b,b,W-b,H-b])
    w.add_page(pg)
w.add_metadata({'/Title':'Mustafa A. Y. Adam - Engineering portfolio 2027 - cover'})
w.write(sys.argv[1])
`, out]);
  console.log('wrote', out);
})();
