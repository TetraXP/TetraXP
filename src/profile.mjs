import { readFileSync, writeFileSync } from 'node:fs';

const dir = new URL('../frames/', import.meta.url);
const reel = readFileSync(new URL('archive-reel.svg', dir), 'utf8');
const art = Array.from(reel.matchAll(/<image href="(data:image\/jpeg;base64,[^"]+)"[^>]+width="(\d+)" height="(\d+)"/g),
  ([, href, w, h]) => ({ href, ratio: Number(w) / Number(h) }));
if (art.length !== 22) throw new Error('Update the artwork selection for this reel.');

function save(name, title, width, height, content, motion = '') {
  const xml = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img">
<title>${title}</title>
<style>
text { font-family: Arial, Helvetica, sans-serif; fill: #faf9f6 }
@media (prefers-reduced-motion: no-preference) { ${motion} }
</style>
<rect width="100%" height="100%" fill="#09090b"/>
${content}
</svg>\n`;
  writeFileSync(new URL(name + '.svg', dir), xml);
}

function masthead() {
  let width = 0;
  const frames = [10, 3, 17, 2, 14, 19, 1, 13, 16, 9, 8, 18, 21].map(i => {
    const x = width;
    const w = Math.round(232 * art[i].ratio);
    width += w + 6;
    return `<image x="${x}" width="${w}" height="232" href="${art[i].href}" preserveAspectRatio="xMidYMid slice"/>`;
  }).join('\n');
  save('tetra', 'TETRA. At war with entropy.', 1280, 240,
    `<defs><g id="film">${frames}</g></defs>
<g transform="translate(411 4)"><g id="reel"><use href="#film"/><use href="#film" x="${width}"/></g></g>
<path d="M0 0H411V240H0Z" fill="#09090b"/>
<text x="24" y="139" font-weight="900" font-size="106" letter-spacing="-7" textLength="350" lengthAdjust="spacingAndGlyphs">TETRA</text>
<text x="30" y="193" font-size="36" letter-spacing="-1.6">At war with entropy<tspan style="fill:#ff5920">.</tspan></text>`,
    `#reel {animation: roll 65s linear infinite} @keyframes roll {to {transform: translateX(-${width}px)}}`);
}

function banner(name, title, caption, visual, motion = '') {
  for (const compact of [false, true]) {
    const filename = compact ? name + '-small' : name;
    const label = compact
      ? `<text x="20" y="113" font-size="59" font-weight="700" letter-spacing="-3">${title}</text>`
      : `<text x="26" y="92" font-size="55" font-weight="700" letter-spacing="-3">${title}</text>
<text x="28" y="137" font-size="30" letter-spacing="-0.9" style="fill:#cccad0">${caption}</text>`;
    save(filename, title + ' / ' + caption, 640, 192,
    `<svg x="4" y="4" width="632" height="184" viewBox="0 0 632 184" overflow="hidden">
<rect width="632" height="184" fill="#101014"/>
${visual}
${label}
</svg>`, motion);
  }
}

function cover(index) {
  return `<defs><linearGradient id="fade"><stop stop-color="#101014"/><stop offset=".56" stop-color="#101014" stop-opacity="0"/></linearGradient></defs>
<image x="342" y="-9" width="290" height="202" href="${art[index].href}" preserveAspectRatio="xMidYMid slice"/>
<rect x="341" width="291" height="184" fill="url(#fade)"/>`;
}

const lines = (size, fn) => Array.from({ length: size }, (_, i) => fn(i)).join('\n');

const dial = lines(52, i =>
  `<ellipse rx="103" ry="${14 + i * .53}" transform="rotate(${i * 3.46})" stroke="hsl(${245 + i},90%,78%)" opacity=".68"/>`);
const waves = lines(25, i => {
  const points = Array.from({ length: 100 }, (_, j) => {
    const t = j / 99;
    const y = 92 + Math.sin(t * 12 + i * .14) * (22 + 58 * Math.sin(t * Math.PI));
    return (392 + 277 * t).toFixed(1) + ',' + y.toFixed(1);
  });
  return `<polyline points="${points.join(' ')}" stroke="hsl(${335 + i * 2},100%,66%)"/>`;
});
const pulse = lines(32, i => {
  const x = 376 + i * 8.4;
  const h = 10 + 119 * Math.pow(Math.cos(i * .28), 8) + 21 * Math.sin(i * .7);
  return `<path d="M${x.toFixed(1)} 166v-${Math.max(6, h).toFixed(1)}" style="animation-delay:-${(i * .088).toFixed(3)}s"/>`;
});

masthead();
banner('latency', 'TetraLatency', 'API latency tests', `<g stroke="#96f8b3" stroke-width="4">${pulse}</g>`,
  'path {transform-origin: 0 166px;animation: sweep 3.2s ease-in-out infinite alternate} @keyframes sweep {to {transform: scaleY(.38)}}');
banner('ui', 'XPRMTS UI', 'TypeScript library', `<g transform="translate(521 92)" fill="none"><g id="dial">${dial}</g></g>`,
  '#dial {animation: turn 28s linear infinite} @keyframes turn {to {transform: rotate(360deg)}}');
banner('archive', 'tetraxp.com', 'Cloudflare Workers', cover(20));
banner('key', 'TetraKey', 'Audio analysis', `<g fill="none" stroke-width="1.5" id="sound">${waves}</g>`,
  '#sound {animation: phase 4s ease-in-out infinite alternate} @keyframes phase {to {transform: translateX(-18px)}}');
banner('prints', 'xprmts.com', 'Print editions', cover(14));
banner('studio', 'xprmts.studio', 'Design studio', cover(6));
