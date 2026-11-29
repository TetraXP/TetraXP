import { open } from '/home/tetra/projects/qa-kit/index.mjs';
const dir = process.cwd();
const qa = await open({ viewport: { width: 1280, height: 800 }, label: 'gh-panels' });
try {
  for (const p of (process.argv[2] ? process.argv[2].split(',') : ['hero', 'postertx', 'pxp', 'pst'])) {
    await qa.page.goto(`file://${dir}/panels.html`, { waitUntil: 'networkidle' });
    await qa.page.evaluate((p) => { document.body.dataset.p = p; return document.fonts.ready; }, p);
    await qa.page.waitForTimeout(400);
    const fams = await qa.page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + (f.style === 'italic' ? ' i' : '')).join(', '));
    await qa.page.locator(`#${p}`).screenshot({ path: `${dir}/ov-${p}.png`, omitBackground: p !== 'scan' });
    console.log(p, '|', fams);
  }
} finally { await qa.close(); }
