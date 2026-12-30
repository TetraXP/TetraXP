import puppeteer from 'puppeteer-core';
import { unlinkSync } from 'node:fs';
const [dir, ...repos] = process.argv.slice(2);
const b = await puppeteer.launch({ executablePath: process.env.CHROMIUM || '/usr/bin/chromium', args: ['--no-sandbox'] });
const p = await b.newPage(); await p.setViewport({ width: 1280, height: 640 });
for (const r of repos) {
  await p.goto(`file://${dir}/${r}.svg`); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: `${dir}/${r}.png` }); unlinkSync(`${dir}/${r}.svg`); console.log(`social/${r}.png`);
}
await b.close();
