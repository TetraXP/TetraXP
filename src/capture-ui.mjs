// Records the real components on ui.xprmts.com (dark, previews paused) while the page's own Corners
// slider and accent swatches change. Writes ui/<accent>-<corners>-{wall,corners,accent}.png at 2x and
// ui/states.json (the order and timing of the loop). render-ui.mjs lays them into panels.html#ui.
import { open } from '/home/tetra/projects/qa-kit/index.mjs';
import { mkdirSync, writeFileSync } from 'node:fs';
const out = `${process.cwd()}/ui`; mkdirSync(out, { recursive: true });
const range = (a, b, s) => { const r = []; for (let v = a; s > 0 ? v <= b : v >= b; v += s) r.push(v); return r; };
// [accent value on the site, its name, corner sizes in order]; the first and last of each run are held
const RUNS = [['blue', 'Iris', range(12, 28, 2)], ['berry', 'Persimmon', range(28, 0, -2)], ['teal', 'Yuzu', range(0, 12, 2)]];
const qa = await open({ viewport: { width: 1280, height: 1300 }, label: 'gh-ui', context: { deviceScaleFactor: 2 } });
try {
  const p = qa.page;
  await p.goto('https://ui.xprmts.com/', { waitUntil: 'networkidle' });
  await p.locator('.xpui-theme-toggle__button').first().click();
  await p.getByRole('button', { name: /Stop the previews/ }).click();
  await p.waitForTimeout(1500);
  const box = async (sel, pad) => p.evaluate(([sel, pad]) => { const b = document.querySelector(sel).getBoundingClientRect(); return { x: Math.floor(b.x - pad), y: Math.floor(b.y - pad), width: Math.ceil(b.width + 2 * pad), height: Math.ceil(b.height + 2 * pad) }; }, [sel, pad]);
  const hero = await box('.library-hero', 0), grid = await p.evaluate(() => { const a = [...document.querySelectorAll('article.fr')].map(e => e.getBoundingClientRect()); return { x: Math.min(...a.map(b => b.x)), right: Math.max(...a.map(b => b.right)), y: a[0].y }; });
  const wall = { x: grid.x - 6, y: grid.y - 6, width: grid.right - grid.x + 12, height: 690 };
  const corners = await box('.dials .slide', 6);
  const accent = await p.evaluate(() => { const i = [...document.querySelectorAll('.dials input[type=radio]')].filter(e => e.getBoundingClientRect().width); let g = i[0].parentElement; while (!i.every(e => g.contains(e))) g = g.parentElement; const b = g.getBoundingClientRect(); return { name: i[0].name, x: Math.floor(b.x - 6), width: Math.ceil(b.width + 12) }; });
  accent.y = corners.y; accent.height = corners.height;   // the swatches and the name above them, level with the slider
  console.log(JSON.stringify({ hero, wall, corners, accent }));
  const states = [];
  for (const [value, name, sizes] of RUNS) {
    await p.locator(`.dials input[name=${accent.name}][value=${value}]`).check({ force: true });
    for (const r of sizes) {
      await p.evaluate((r) => { const s = document.querySelector('.dials input.xpui-slider__input'); Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(s, String(r)); s.dispatchEvent(new Event('input', { bubbles: true })); s.dispatchEvent(new Event('change', { bubbles: true })); }, r);
      await p.waitForTimeout(r === sizes[0] ? 700 : 260);
      const id = `${value}-${String(r).padStart(2, '0')}`;
      for (const [k, clip] of [['wall', wall], ['corners', corners], ['accent', accent]]) await p.screenshot({ path: `${out}/${id}-${k}.png`, clip: { x: clip.x, y: clip.y, width: clip.width, height: clip.height } });
      const color = await p.evaluate(() => { const i = document.body.appendChild(document.createElement('i')); i.style.color = 'var(--xpui-accent)'; const c = getComputedStyle(i).color; i.remove(); return c; });
      states.push({ id, accent: name, color, corners: r, ms: r === sizes[0] ? 900 : r === sizes.at(-1) ? 700 : 70 });
    }
  }
  const real = await p.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--xpui-radius'));
  writeFileSync(`${out}/states.json`, JSON.stringify({ wall: [wall.width, wall.height], corners: [corners.width, corners.height], accent: [accent.width, accent.height], count: await p.evaluate(() => document.querySelectorAll('article.fr').length), ground: await p.evaluate(() => getComputedStyle(document.body).backgroundColor), states }));
  console.log(states.length, 'states, last radius', real);
} finally { await qa.close(); }
