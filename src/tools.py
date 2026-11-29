# Builds frames/scan.svg, frames/facts.svg and frames/fetch.svg: the three open-source cards
# (640x200, SMIL only, no script). Fonts are cut down to the characters used. The terminal lines are
# real output, shortened to fit the window: live-scan's iana.org findings (as in its README hero),
# facts from `facts check` in its example shop, safe-fetch from `node example.mjs`.
#   uv run --with fonttools --with brotli python tools.py
import html
from toolkit import cut, glyph

W, H = 640, 200
BONE = "rgb(246 243 238/{})".format


def ticks(c):
    s, o = 14, 10
    return "".join(f'<path d="{d}" stroke="{c}" fill="none" stroke-width="1"/>' for d in (
        f"M{o} {o+s}V{o}H{o+s}", f"M{W-o-s} {o}H{W-o}V{o+s}", f"M{o} {H-o-s}V{H-o}H{o+s}", f"M{W-o-s} {H-o}H{W-o}V{H-o-s}"))


def card(path, num, line1, accent, foot, lines, reds, alt, T=9.0):
    """lines[0] is the prompt and never leaves. `reds` are words drawn in red wherever they appear."""
    out = []
    for i, l in enumerate(lines):
        a = (0.5 + i * 0.9) / T
        txt = html.escape(l)
        for k in reds:
            txt = txt.replace(html.escape(k), f'<tspan fill="#E63946">{html.escape(k)}</tspan>')
        if i == 0:
            out.append(f'<text x="268" y="50" fill="{BONE(.42)}" xml:space="preserve">{txt}</text>')
            out.append(f'<rect x="{268+len(l)*7.5+5:.0f}" y="39" width="8" height="13" fill="#E63946"><animate attributeName="opacity" calcMode="discrete" values="1;0;1;0;1;0;1" keyTimes="0;.05;.1;.15;.93;.96;.99" dur="{T}s" repeatCount="indefinite"/></rect>')
            continue
        out.append(f'<text x="268" y="{50+i*22}" fill="{BONE(.82)}" opacity="0" xml:space="preserve">{txt}<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{a:.3f};{a+0.01:.3f};.93;1" dur="{T}s" repeatCount="indefinite"/></text>')
    ca = (0.5 + len(lines) * 0.9) / T
    label, footx = f"{num}  —  OPEN SOURCE", f"{foot} · VIEW CODE"
    mono = cut("m", set("".join(lines) + label + footx))
    face = lambda n, b, st="normal": f"@font-face{{font-family:'{n}';font-style:{st};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(alt)}">
<style>{face('IS', cut('s', set(line1)))}{face('IS', cut('i', set(accent)), 'italic')}{face('JBM', mono)}
text{{font-family:'JBM',monospace;font-size:12.5px}} .l{{font-size:11px;letter-spacing:.24em;fill:{BONE(.6)}}}</style>
<defs><radialGradient id="r" cx=".85" cy=".5" r=".7"><stop offset="0" stop-color="#E63946" stop-opacity=".16"/><stop offset="1" stop-color="#E63946" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#0A0A0B"/><rect width="{W}" height="{H}" fill="url(#r)"/>
{ticks(BONE(.4))}
<text x="32" y="50" class="l"><tspan fill="#E63946">{num}</tspan>  —  OPEN SOURCE</text>
<text x="30" y="100" fill="#F6F3EE" style="font-family:IS,serif;font-size:40px">{html.escape(line1)}</text>
<text x="30" y="140" style="font-family:IS,serif;font-size:40px;font-style:italic" fill="#E63946">{html.escape(accent)}</text>
<text x="32" y="186" class="l" style="font-size:10px;fill:#F6F3EE">{html.escape(footx)}</text>
{glyph("↗", 32 + len(footx) * (6 + 2.4) + 6, 186, 10, "#F6F3EE")}
<rect x="252.5" y="26.5" width="356" height="147" fill="rgb(0 0 0/.4)" stroke="{BONE(.16)}"/>
{''.join(out)}
<rect x="{268+len(lines[-1])*7.5+5:.0f}" y="{50+(len(lines)-1)*22-11}" width="8" height="13" fill="#E63946" opacity="0"><animate attributeName="opacity" values="0;0;1;0;1;0;1;0" keyTimes="0;{ca:.3f};{ca+.01:.3f};{ca+.06:.3f};{ca+.11:.3f};{ca+.16:.3f};.92;1" dur="{T}s" repeatCount="indefinite"/></rect>
</svg>'''
    open(path, "w").write(svg)
    print(path, len(svg) // 1024, "KB")


# (frame, repo, number, line one, accent, footer, terminal lines, red words, alt). social.py draws
# each repo's GitHub preview image from the same entries.
TOOLS = [
    ("scan", "live-scan", "04", "Watch it", "read.", "LIVE-SCAN",
         ["$ scan iana.org",
          "https        yes",
          "phone view   yes",
          "title        35 characters",
          "size         6,253 bytes",
          "done in 0.32 s"],
         ["yes", "done"],
         "live-scan, open source: type a website, watch it read"),

    ("facts", "facts", "05", "Say it", "once.", "FACTS",
         ["$ facts check",
          'faq.html  "candles start at $15"',
          '  but facts.json says "18"',
          'about.html  "Phone: 415.555.0100"',
          '  but facts.json says "415 555 0134"',
          "3 problems found. 6 statements agree."],
         ["$15", "415.555.0100", "3 problems"],
         "facts, open source: write each fact once, find every page that says something different"),

    ("fetch", "safe-fetch", "06", "Doors stay", "shut.", "SAFE-FETCH",
         ["$ node example.mjs",
          "ok       200  https://www.iana.org/",
          "refused  127.0.0.1         invalid_url",
          "refused  2130706433        invalid_url",
          "refused  0x7f000001        invalid_url",
          "refused  127.0.0.1.nip.io  blocked_host"],
         ["refused"],
         "safe-fetch, open source: fetch a link a stranger typed, keep your doors shut"),
]

if __name__ == "__main__":
    for frame, _repo, *rest in TOOLS:
        card(f"../frames/{frame}.svg", *rest)
