const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3 });
  await page.goto('file://' + path.resolve('hoja-qr.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.pdf({ path: 'out/Hoja-QR-fotos-Kontraola.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await page.screenshot({ path: 'out/Hoja-QR-fotos-Kontraola.png' });
  // QR con logo, suelto y en alta resolución (el de 6 cm)
  const el = (await page.$$('.qr'))[5];
  await el.screenshot({ path: 'out/QR-fotos-kontraola-con-logo.png' });
  await browser.close();
  console.log('done');
})();
