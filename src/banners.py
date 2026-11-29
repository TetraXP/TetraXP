# Builds frames/live-scan.svg, facts-check.svg, safe-fetch.svg: the three open-source banners (640x200). Same frame
# and type as the rest of the page, but each has its own work behind it and its own layout.
# Works are cropped by the window only, never stretched. SMIL only, fonts cut to the characters used.
#   uv run --with fonttools --with brotli --with pillow python banners.py
import base64, html, io, os
from PIL import Image
from toolkit import cut, glyph

TX = os.environ.get("TETRAXP", "/home/tetra/code/tetraxp.com")
W, H, RED, BG = 640, 200, "#E63946", "#0A0A0B"
BONE = "rgb(246 243 238/{})".format


def art(name, x, y, w):
    """A work at its true shape, `w` wide, its top-left corner at (x, y); only the rows on screen are embedded."""
    im = Image.open(f"{TX}/public/gallery/{name}.webp").convert("RGB"); k = im.width / w
    top, bot = max(0, int(-y * k)), min(im.height, int((H - y) * k) + 1)
    im = im.crop((0, top, im.width, bot)); hgt = im.height / k
    if im.width > w * 2: im = im.resize((int(w * 2), round(im.height * w * 2 / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=84, optimize=True)
    return f'<image href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" x="{x}" y="{y + top / k:.2f}" width="{w}" height="{hgt:.2f}"/>'


def fade(i, stops, x2=1, y2=0):
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{BG}" stop-opacity="{a}"/>' for o, a in stops) + "</linearGradient>")


def ticks():
    s, o = 14, 10
    return "".join(f'<path d="{d}" stroke="{BONE(.55)}" fill="none"/>' for d in (
        f"M{o} {o+s}V{o}H{o+s}", f"M{W-o-s} {o}H{W-o}V{o+s}", f"M{o} {H-o-s}V{H-o}H{o+s}", f"M{W-o-s} {H-o}H{W-o}V{H-o-s}"))


class B:
    def __init__(s): s.used, s.body, s.defs = {"s": set(), "i": set(), "m": set()}, [], ""

    def t(s, x, y, text, f, size, fill="#F6F3EE", track=0, anchor="start", extra=""):
        s.used[f].update(text)
        fam = {"s": "IS,serif", "i": "IS,serif", "m": "JBM,monospace"}[f]
        s.body.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-size:{size}px;letter-spacing:{track}em{";font-style:italic" if f == "i" else ""}" fill="{fill}" xml:space="preserve">{html.escape(text)}{extra}</text>')

    def foot(s, x, name, num, lx, ly):
        s.t(lx, ly, num, "m", 11, RED, .24); s.t(lx + 30, ly, "OPEN SOURCE", "m", 11, BONE(.8), .24)
        txt = f"{name} · VIEW CODE"; s.t(x, 180, txt, "m", 11, track=.2)
        s.body.append(glyph("↗", x + len(txt) * 8.8 + 5, 180, 11, "#F6F3EE"))

    def save(s, name, alt):
        face = lambda n, b, st="normal": f"@font-face{{font-family:'{n}';font-style:{st};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
        css = "".join((face("IS", cut("s", s.used["s"])) if s.used["s"] else "", face("IS", cut("i", s.used["i"]), "italic") if s.used["i"] else "", face("JBM", cut("m", s.used["m"]))))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(alt)}"><style>{css}</style>'
               f'<defs>{s.defs}<clipPath id="all"><rect width="{W}" height="{H}"/></clipPath></defs><g clip-path="url(#all)"><rect width="{W}" height="{H}" fill="{BG}"/>{"".join(s.body)}{ticks()}</g></svg>')
        open(f"../frames/{name}.svg", "w").write(svg); print(name, len(svg) // 1024, "KB")


def pop(i, n, T, base=.65):
    """Row i of n lights up in turn; never hidden, so the banner reads complete at any moment."""
    k = .08 + i * .16
    return f'<animate attributeName="opacity" values="{base};{base};1;1;{base}" keyTimes="0;{k:.2f};{k + .03:.2f};.94;1" dur="{T}s" repeatCount="indefinite"/>'


def mark(x, y, ok):
    c, d = ("#F6F3EE", f"M{x} {y - 6}l5 5 9 -11") if ok else ("#ff4d58", f"M{x + 1} {y - 11}l11 11m0 -11l-11 11")
    return f'<path d="{d}" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'


def scan():       # DROWNED IN MY ANGUISH: the eye reads a site, left to right, and the findings light up
    b = B(); T = 5
    b.defs = fade("g", ((.375, 1), (.58, .2), (.7, 0))) + fade("g2", ((.5, 0), (.78, .85), (1, .95)), 0, 1) + '<linearGradient id="bm"><stop offset="0" stop-color="#E63946" stop-opacity="0"/><stop offset="1" stop-color="#E63946" stop-opacity=".55"/></linearGradient>'
    b.body += [art("DROWNED IN MY ANGUISH", 236, -168, 410),
               f'<g><animateTransform attributeName="transform" type="translate" values="180 0;{W + 20} 0;{W + 20} 0" keyTimes="0;.5;1" dur="{T}s" repeatCount="indefinite"/><rect width="70" height="{H}" fill="url(#bm)"/><path d="M70 0V{H}" stroke="#ffd9dc" stroke-width="1.6"/></g>',
               f'<rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>']
    b.foot(30, "LIVE-SCAN", "04", 30, 42)
    b.t(28, 84, "Check any website", "s", 38); b.t(28, 120, "in a second.", "i", 38, "#ff4d58")
    b.t(30, 153, "iana.org", "m", 16, BONE(.6)); x = 138
    for i, l in enumerate(("secure", "fits a phone", "6 KB", "0.3 s")):
        b.body.append(f"<g>{pop(i, 4, T)}"); b.body.append(mark(x, 153, True)); b.t(x + 20, 153, l, "m", 16); b.body.append("</g>"); x += 20 + len(l) * 9.6 + 20
    b.save("live-scan", "live-scan, open source: check any website in a second. iana.org: secure, fits a phone, 6 KB, done in 0.3 seconds. Over DROWNED IN MY ANGUISH by Tetra.")


def facts():      # The Truth Is So Clear: one true price, and the page that disagrees with it
    b = B(); T = 5; X = 262
    b.defs = fade("g", ((.2, 0), (.42, 1)))
    b.body += [art("The Truth Is So Clear", -14, -96, 290), f'<rect width="{W}" height="{H}" fill="url(#g)"/>']
    b.foot(X, "FACTS", "05", X, 46)
    b.t(X - 2, 86, "Find every page that's", "s", 34); b.t(X + 256, 86, "wrong.", "i", 34, "#ff8a3c")
    b.body.append(f'<rect x="{X}" y="102" width="346" height="26" fill="#ff8a3c" fill-opacity=".16"/>')
    b.t(X + 10, 121, "the fact", "m", 17, "#ffb27a"); b.t(X + 150, 121, "price $18", "m", 17, "#ffb27a")
    b.body.append(f"<g>{pop(1, 2, T)}"); b.t(X + 10, 150, "faq.html", "m", 17); b.t(X + 150, 150, "price $15", "m", 17); b.body.append(mark(X + 262, 150, False)); b.t(X + 284, 150, "wrong", "m", 17, "#ff4d58"); b.body.append("</g>")
    b.body.append(f'<path d="M{X + 208} 144.500H{X + 246}" stroke="#ff4d58" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="60"><animate attributeName="stroke-dashoffset" values="0;60;60;0;0" keyTimes="0;.02;.3;.4;1" dur="{T}s" repeatCount="indefinite"/></path>')
    b.save("facts-check", "facts, open source: find every page that's wrong. The fact says price $18; faq.html says $15, which is wrong. Over The Truth Is So Clear by Tetra.")


def fetch():      # Lonesome Corridors, centred: one link walks in, the rest are turned away
    b = B(); T = 5
    b.defs = fade("g", ((0, .9), (.34, .72), (.47, 0), (.53, 0), (.66, .72), (1, .9)))
    b.body += [art("Lonesome Corridors", 0, -610, W), f'<rect width="{W}" height="{H}" fill="url(#g)"/>']
    b.foot(30, "SAFE-FETCH", "06", 30, 46)
    b.t(28, 94, "Open strange", "s", 42); b.t(28, 134, "links", "s", 42); b.t(107, 134, "safely.", "i", 42, "#ff4d58")
    for i, (a, ok) in enumerate((("iana.org", True), ("127.0.0.1", False), ("2130706433", False), ("0x7f000001", False))):
        y = 62 + i * 30; b.body.append(f"<g>{pop(i, 4, T)}"); b.body.append(mark(398, y, ok)); b.t(420, y, a, "m", 16)
        b.t(610, y, "opened" if ok else "refused", "m", 16, "#F6F3EE" if ok else "#ff6b74", anchor="end"); b.body.append("</g>")
    b.save("safe-fetch", "safe-fetch, open source: open strange links safely. iana.org is opened; 127.0.0.1, 2130706433 and 0x7f000001 are refused. Over Lonesome Corridors by Tetra.")


scan(); facts(); fetch()
