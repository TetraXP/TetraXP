# Builds social/<repo>.png: the 1280x640 picture GitHub shows when a repo link is shared (X, Discord,
# Slack). Same words and real output as the profile cards (TOOLS in tools.py), laid out for 2:1 and
# drawn still, with the terminal finished. Upload by hand: repo Settings → Social preview.
#   uv run --with fonttools --with brotli python social.py
import html, os, subprocess
from toolkit import cut
from tools import TOOLS

W, H, BONE, RED = 1280, 640, "rgb(246 243 238/{})".format, "#E63946"
OUT = os.path.abspath("../social")


def ticks(c, s=28, o=28):
    return "".join(f'<path d="{d}" stroke="{c}" fill="none" stroke-width="2"/>' for d in (
        f"M{o} {o+s}V{o}H{o+s}", f"M{W-o-s} {o}H{W-o}V{o+s}", f"M{o} {H-o-s}V{H-o}H{o+s}", f"M{W-o-s} {H-o}H{W-o}V{H-o-s}"))


def preview(repo, line1, accent, lines, reds):
    label, foot = f"OPEN SOURCE  —  {repo.upper()}", f"github.com/TetraXP/{repo}"
    mono = cut("m", set("".join(lines) + label + foot))
    face = lambda n, b, st="normal": f"@font-face{{font-family:'{n}';font-style:{st};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
    bx, by, bw, lh, fs = 640, 150, 572, 54, 21
    rows = []
    for i, l in enumerate(lines):
        t = html.escape(l)
        for k in reds:
            t = t.replace(html.escape(k), f'<tspan fill="{RED}">{html.escape(k)}</tspan>')
        rows.append(f'<text x="{bx+34}" y="{by+62+i*lh}" fill="{BONE(.42 if i == 0 else .86)}" xml:space="preserve">{t}</text>')
    cx = bx + 34 + len(lines[-1]) * fs * .6 + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>{face('IS', cut('s', set(line1)))}{face('IS', cut('i', set(accent)), 'italic')}{face('JBM', mono)}
text{{font-family:'JBM',monospace;font-size:{fs}px}} .l{{font-size:19px;letter-spacing:.24em;fill:{BONE(.6)}}}</style>
<defs><radialGradient id="r" cx=".82" cy=".5" r=".7"><stop offset="0" stop-color="{RED}" stop-opacity=".18"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#0A0A0B"/><rect width="{W}" height="{H}" fill="url(#r)"/>
{ticks(BONE(.4))}
<text x="84" y="178" class="l">{html.escape(label)}</text>
<text x="78" y="330" fill="#F6F3EE" style="font-family:IS,serif;font-size:112px">{html.escape(line1)}</text>
<text x="78" y="440" style="font-family:IS,serif;font-size:112px;font-style:italic" fill="{RED}">{html.escape(accent)}</text>
<text x="84" y="540" class="l" style="font-size:18px;letter-spacing:.06em;fill:#F6F3EE">{html.escape(foot)}</text>
<rect x="{bx}.5" y="{by}.5" width="{bw}" height="{len(lines)*lh+44}" fill="rgb(0 0 0/.45)" stroke="{BONE(.18)}" stroke-width="1.5"/>
{''.join(rows)}
<rect x="{cx:.0f}" y="{by+62+(len(lines)-1)*lh-17}" width="12" height="21" fill="{RED}"/>
</svg>'''


os.makedirs(OUT, exist_ok=True)
for _f, repo, _n, line1, accent, _foot, lines, reds, _alt in TOOLS:
    open(f"{OUT}/{repo}.svg", "w").write(preview(repo, line1, accent, lines, reds))
subprocess.run(["node", "render-social.mjs", OUT] + [t[1] for t in TOOLS], check=True)
