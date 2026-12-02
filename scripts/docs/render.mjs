// 폴더의 모든 .html 을 A4 PDF 로 변환한다. 실행: node scripts/docs/render.mjs <dir>
import { readdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import puppeteer from 'puppeteer';

const dir = resolve(process.argv[2]);
const browser = await puppeteer.launch({ headless: true });
try {
  for (const f of readdirSync(dir).filter((x) => x.endsWith('.html'))) {
    const page = await browser.newPage();
    await page.goto('file://' + join(dir, f), { waitUntil: 'load' });
    await page.pdf({ path: join(dir, f.replace(/\.html$/, '.pdf')), format: 'A4', printBackground: true, preferCSSPageSize: true });
    await page.close();
  }
} finally {
  await browser.close();
}
