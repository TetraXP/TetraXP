import puppeteer from 'puppeteer-core';
import { unlinkSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [dir, ...repos] = process.argv.slice(2);
const browser = await puppeteer.launch({
  executablePath: process.env.CHROMIUM || '/usr/bin/chromium',
  args: ['--mute-audio', '--no-sandbox'],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 640 });
  for (const repo of repos) {
    const svg = join(dir, repo + '.svg');
    await page.goto(pathToFileURL(svg).href);
    await page.evaluate(() => document.fonts.ready);
    const clipped = await page.evaluate(() => [...document.querySelectorAll('text')].some(line => {
      const box = line.getBBox();
      return box.x + box.width > (box.x < 640 ? 640 : 1212);
    }));
    if (clipped) throw new Error('Text outside the column in ' + repo);
    await page.screenshot({ path: join(dir, repo + '.png') });
    unlinkSync(svg);
    console.log('social/' + repo + '.png');
  }
} finally {
  await browser.close();
}
