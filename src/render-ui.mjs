// Lays each recorded state (ui/, from capture-ui.mjs) into panels.html#ui and writes ui/f<nn>.png, 1280x540.
import { open } from '/home/tetra/projects/qa-kit/index.mjs';
import { readFileSync } from 'node:fs';
const dir = process.cwd(), { states, count } = JSON.parse(readFileSync(`${dir}/ui/states.json`, 'utf8'));
const only = process.argv[2];
const qa = await open({ viewport: { width: 1280, height: 800 }, label: 'gh-panels' });
try {
  const p = qa.page;
  await p.goto(`file://${dir}/panels.html`, { waitUntil: 'networkidle' });
  await p.evaluate(() => { document.body.dataset.p = 'ui'; return document.fonts.ready; });
  for (const [n, s] of states.entries()) {
    if (only && s.id !== only) continue;
    await p.evaluate(async ([s, count]) => {
      document.getElementById('uicount').textContent = count; document.getElementById('ui').style.setProperty('--acc', s.color);
      await Promise.all(['wall', 'corners', 'accent'].map((k) => { const i = document.getElementById('ui' + k); i.src = `ui/${s.id}-${k}.png`; return i.decode(); }));
    }, [s, count]);
    await p.locator('#ui').screenshot({ path: `${dir}/ui/${only ? 'look' : 'f' + String(n).padStart(2, '0')}.png` });
  }
  console.log(only || states.length + ' frames');
} finally { await qa.close(); }
