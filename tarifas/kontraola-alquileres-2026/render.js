const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3 });
  await page.goto('file://' + path.resolve(process.argv[2]||'alquileres.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.pdf({ path: 'out/'+(process.argv[3]||'Alquileres-Kontraola-Surf-School-2026')+'.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await page.screenshot({ path: 'out/'+(process.argv[3]||'Alquileres-Kontraola-Surf-School-2026')+'.png', omitBackground: process.argv[4]==='transparent' });
  await browser.close();
  console.log('done');
})();
