# The house look for tool READMEs, in one place. Each tool's media/build.py imports this and
# only supplies words and numbers, so every tool page reads as one family.
#
#   uv run --with fonttools --with brotli python media/build.py     (from inside a tool's repo)
#
# Pictures are SVG animated with SMIL only (no script). Fonts are embedded as subsets holding exactly
# the characters a picture uses, so GitHub draws them the same on every machine. Characters the
# fonts lack (✓ ✕ → ↗) are drawn as shapes in the cell the character would fill.
#
# Four pictures:
#   hero(...)      the name, two big lines, and a terminal that plays a real run
#   steps(...)     three panels that light up in turn: how it works
#   rows(...)      a numbered list where each row's example is struck out or ticked
#   terminal(...)  just the terminal, for output worth showing on its own
import base64, html, io, os, sys
from fontTools import subset
from fontTools.ttLib import TTFont

FONTS = os.environ.get("FONTS", os.path.dirname(os.path.abspath(__file__)))
# "d" and "g" set the headlines of the profile banners: Inter (XPRMTS, as on ui.xprmts.com) and Geist
# (tetraxp.com), both at weight 500. "s" and "i" are still what the tool README pictures below are drawn with.
FILES = {"s": "instrument-serif-normal-400.woff2", "i": "instrument-serif-italic-400.woff2",
         "m": "jetbrains-mono-normal-400.woff2", "d": "inter-normal-400-600.woff2", "g": "geist-latin.woff2"}
PIN = {"d": {"wght": 500}, "g": {"wght": 500}}   # where a variable font is fixed before it is cut

# one ground, one bone, one red; serif for the words, mono for the machine
BG, BONE, RED = "#0A0A0B", "246 243 238", "#E63946"
W = 720
DRAWN = "✓✕→↗"


def bone(a=1):
    return f"rgb({BONE}/{a})" if a < 1 else "#F6F3EE"


ROLE = {"dim": bone(.42), "half": bone(.5), "mid": bone(.6), "soft": bone(.82), "bone": bone(), "red": RED}


def glyph(ch, x, y, size, color):
    """A character the mono font lacks, drawn inside its cell. x is the cell's left edge, y the baseline."""
    w, u = size * 0.6, size / 19
    sw = f'stroke="{color}" stroke-width="{max(1.2, 1.9 * u):.2f}" fill="none"'
    if ch == "✓":
        return f'<path d="M{x + .5 * u:.1f} {y - 6 * u:.1f}l{4.5 * u:.1f} {5 * u:.1f}l{7.5 * u:.1f} {-11 * u:.1f}" {sw}/>'
    if ch == "✕":
        return (f'<path d="M{x + 1.5 * u:.1f} {y - 11 * u:.1f}l{8.5 * u:.1f} {10 * u:.1f}m0 {-10 * u:.1f}l{-8.5 * u:.1f} {10 * u:.1f}" {sw}/>')
    if ch == "→":
        return (f'<path d="M{x + .5:.1f} {y - 5.5 * u:.1f}h{w - 1:.1f}m{-4.5 * u:.1f} {-4 * u:.1f}l{4.5 * u:.1f} {4 * u:.1f}l{-4.5 * u:.1f} {4 * u:.1f}" '
                f'stroke="{color}" stroke-width="{max(1.1, 1.4 * u):.2f}" fill="none"/>')
    if ch == "↗":
        return (f'<path d="M{x + 1.5 * u:.1f} {y - 1.5 * u:.1f}l{8 * u:.1f} {-8 * u:.1f}m{-6 * u:.1f} 0h{6 * u:.1f}v{6 * u:.1f}" '
                f'stroke="{color}" stroke-width="{max(1.1, 1.3 * u):.2f}" fill="none"/>')
    raise ValueError(ch)


class Card:
    """One picture. Text goes through reg() so each font is cut down to what is used."""

    def __init__(self, h, label, loop):
        self.h, self.label, self.T, self.used, self.body, self.n = h, label, loop, {"s": set(), "i": set(), "m": set()}, [], 0

    def reg(self, font, text):
        self.used[font].update(text)
        return html.escape(text)

    def add(self, *parts):
        self.body.extend(parts)

    def uid(self):
        self.n += 1
        return f"c{self.n}"

    def appear(self, at, to=1):
        """Opacity animation: hidden until second `at`, then shown until the loop fades out."""
        a = max(at / self.T, .001)
        return (f'<animate attributeName="opacity" values="0;0;{to};{to};0" keyTimes="0;{a:.4f};{a + .012:.4f};.94;1" '
                f'dur="{self.T}s" repeatCount="indefinite"/>')

    def mono(self, x, y, text, size, color, anchor="start"):
        """Mono text at (x, y). Characters in DRAWN become shapes. Returns markup (no animation)."""
        cw = size * 0.6
        if anchor == "end":
            x -= len(text) * cw
        plain = "".join(" " if ch in DRAWN else ch for ch in text)
        out = [f'<text x="{x:.1f}" y="{y}" class="m" font-size="{size}" fill="{color}" xml:space="preserve">{self.reg("m", plain)}</text>'] if plain.strip() else []
        out += [glyph(ch, x + k * cw, y, size, color) for k, ch in enumerate(text) if ch in DRAWN]
        return "".join(out)

    def typed(self, x, y, text, size, start, per=0.13):
        """Mono text revealed one character at a time, with a red block cursor that follows it."""
        cid, cw, n, T = self.uid(), size * 0.6, len(text), self.T
        ks = [0] + [(start + per * k) / T for k in range(1, n + 1)]
        kt = ";".join(f"{k:.4f}" for k in ks)
        widths = ";".join(f"{cw * k:.1f}" for k in range(n + 1))
        xs = ";".join(f"{x + cw * k + 3:.1f}" for k in range(n + 1))
        gone = (start + per * n + 0.5) / T
        self.add(
            f'<clipPath id="{cid}"><rect x="{x}" y="{y - size}" width="0" height="{size * 1.5}">'
            f'<animate attributeName="width" calcMode="discrete" values="{widths}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>',
            f'<g clip-path="url(#{cid})">{self.mono(x, y, text, size, bone())}</g>',
            f'<rect x="{x + 3}" y="{y - size * .82:.1f}" width="{cw * .8:.1f}" height="{size:.1f}" fill="{RED}">'
            f'<animate attributeName="x" calcMode="discrete" values="{xs}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" calcMode="discrete" values="1;1;0;0;1" keyTimes="0;{gone - .001:.4f};{gone:.4f};.97;1" dur="{T}s" repeatCount="indefinite"/></rect>')
        return start + per * n

    def cells(self, x0, y0, lh, size, cells):
        """A terminal script. Each cell is (line, column, at, segments); a segment is (text, role).
        at=None is always visible. The role "type" types its text starting at `at`."""
        cw = size * 0.6
        for line, col, at, segs in cells:
            x, y, parts = x0 + cw * col, y0 + lh * line, []
            for text, role in segs:
                if role == "type":
                    self.typed(x, y, text, size, at)
                else:
                    parts.append(self.mono(x, y, text, size, ROLE[role]))
                x += cw * len(text)
            if parts:
                self.add("".join(parts) if at is None else f'<g opacity="0">{"".join(parts)}{self.appear(at)}</g>')

    def header(self, red, rest="", y=50):
        self.add(f'<text x="32" y="{y}" class="l" fill="{bone(.6)}" xml:space="preserve"><tspan fill="{RED}">{self.reg("m", red)}</tspan>'
                 f'{self.reg("m", ("  —  " + rest) if rest else "")}</text>')

    def svg(self, fonts):
        o, s, H = 10, 14, self.h
        ticks = "".join(f'<path d="{d}" stroke="{bone(.4)}" fill="none"/>' for d in (
            f"M{o} {o + s}V{o}H{o + s}", f"M{W - o - s} {o}H{W - o}V{o + s}", f"M{o} {H - o - s}V{H - o}H{o + s}", f"M{W - o - s} {H - o}H{W - o}V{H - o - s}"))
        face = "".join(f"@font-face{{font-family:'{n}';font-style:{st};src:url(data:font/woff2;base64,{fonts[k]}) format('woff2')}}"
                       for k, n, st in (("s", "IS", "normal"), ("i", "IS", "italic"), ("m", "JBM", "normal")) if k in fonts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(self.label)}">'
                f"<style>{face}.s{{font-family:'IS',serif}}.i{{font-family:'IS',serif;font-style:italic}}.m{{font-family:'JBM',monospace}}"
                f".l{{font-family:'JBM',monospace;font-size:12px;letter-spacing:.24em}}</style>"
                f'<defs><radialGradient id="glow" cx=".88" cy=".3" r=".8"><stop offset="0" stop-color="{RED}" stop-opacity=".17"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient></defs>'
                f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#glow)"/>{ticks}{"".join(self.body)}</svg>')


def cut(font, chars):
    """The font reduced to `chars`, as base64 woff2. Stops if a character has no glyph."""
    f = TTFont(os.path.join(FONTS, FILES[font]))
    if "fvar" in f:   # one plain face, drawn the same everywhere
        from fontTools.varLib import instancer
        f = instancer.instantiateVariableFont(f, {a.axisTag: PIN.get(font, {}).get(a.axisTag, a.defaultValue) for a in f["fvar"].axes})
    missing = sorted(c for c in chars if ord(c) not in f.getBestCmap() and c != " ")
    if missing:
        sys.exit(f"{FILES[font]} has no glyph for: {' '.join(missing)} (add it to DRAWN in toolkit.py or reword)")
    opt = subset.Options(); opt.flavor = "woff2"; opt.layout_features = ["kern", "liga"]; opt.notdef_outline = True
    sub = subset.Subsetter(opt); sub.populate(text="".join(chars)); sub.subset(f)
    out = io.BytesIO(); f.flavor = "woff2"; f.save(out)
    return base64.b64encode(out.getvalue()).decode()


def write(path, card):
    data = card.svg({k: cut(k, v) for k, v in card.used.items() if v})
    open(path, "w").write(data)
    print(f"{os.path.basename(path)} {len(data) // 1024} KB")


# ---------------------------------------------------------------- hero
def hero(path, name, line1, line2, accent, cells, foot, cta="", alt="", loop=11, size=19):
    """name: the small red label. line1 / line2: the two big lines; `accent` is the last word(s) of
    line 2, set in red italic. cells: the terminal script (see Card.cells). foot: small facts, bottom
    left. cta: bottom right, with an arrow."""
    lines = 1 + max(c[0] for c in cells)
    lh, ph = 30, 26 + 30 * lines
    H = 218 + ph + 40
    c = Card(H, alt or f"{name}: {line1} {line2} {accent}", loop)
    c.header(name.upper(), "OPEN SOURCE")
    c.add(f'<text x="30" y="126" class="s" font-size="58" fill="{bone()}">{c.reg("s", line1)}</text>',
          f'<text x="30" y="186" class="s" font-size="58" fill="{bone()}" xml:space="preserve">{c.reg("s", line2 + (" " if line2 else ""))}'
          f'<tspan class="i" fill="{RED}">{c.reg("i", accent)}</tspan></text>',
          f'<rect x="32.5" y="218.5" width="655" height="{ph}" fill="rgb(0 0 0/.42)" stroke="{bone(.16)}"/>')
    c.cells(52, 256, lh, size, cells)
    c.add(f'<text x="32" y="{H - 16}" class="l" font-size="11" fill="{bone(.6)}" xml:space="preserve">{c.reg("m", foot.upper())}</text>')
    if cta:
        c.add(f'<text x="672" y="{H - 16}" class="l" font-size="11" fill="{bone()}" text-anchor="end">{c.reg("m", cta.upper())}</text>',
              glyph("↗", 676, H - 16, 13, bone()))
    write(path, c)


# ---------------------------------------------------------------- how it works: three panels
def _box(c, px, a, b):
    """The panel frame, with a red outline while its phase (seconds a to b) is running."""
    T = c.T
    c.add(f'<rect x="{px + .5}" y="36.5" width="199" height="140" fill="rgb(0 0 0/.38)" stroke="{bone(.14)}"/>',
          f'<rect x="{px + .5}" y="36.5" width="199" height="140" fill="none" stroke="{RED}" opacity="0">'
          f'<animate attributeName="opacity" values="0;0;.9;.9;0;0" keyTimes="0;{a / T:.3f};{a / T + .02:.3f};{b / T:.3f};{b / T + .03:.3f};1" dur="{T}s" repeatCount="indefinite"/></rect>')


def icon_type(c, px, a, b, text, size=18):
    """A field with `text` being typed into it."""
    size = min(size, 150 / (len(text) * 0.6))
    c.add(f'<rect x="{px + 16.5}" y="86.5" width="167" height="40" fill="rgb(0 0 0/.5)" stroke="{bone(.3)}"/>')
    c.typed(px + 26, 106 + size * .36, text, round(size, 1), a + .1, per=min(.13, (b - a - .6) / max(len(text), 1)))


def icon_page(c, px, a, b, widths=(48, 67, 58, 67, 40, 67, 54, 30), scan=True):
    """A page. With scan=True a red line passes over it and the lines light up; otherwise the lines are written one by one."""
    T, m = c.T, (a + b) / 2
    c.add(f'<rect x="{px + 56.5}" y="50.5" width="87" height="112" fill="rgb(0 0 0/.5)" stroke="{bone(.34)}"/>')
    for j, w in enumerate(widths):
        y = 63 + 12 * j
        hit = (a + ((m if scan else b) - a) * (j + 1) / (len(widths) + 1)) / T
        lo = ".2" if scan else "0"
        c.add(f'<rect x="{px + 66}" y="{y}" width="{w}" height="3" fill="{bone()}" opacity="{lo}">'
              f'<animate attributeName="opacity" values="{lo};{lo};.75;.75;{lo}" keyTimes="0;{hit:.3f};{hit + .01:.3f};.94;1" dur="{T}s" repeatCount="indefinite"/></rect>')
    if scan:
        c.add(f'<rect x="{px + 48}" y="50" width="104" height="2" fill="{RED}" opacity="0">'
              f'<animate attributeName="y" values="50;50;161;50;50" keyTimes="0;{a / T:.3f};{m / T:.3f};{b / T:.3f};1" dur="{T}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{a / T:.3f};{a / T + .01:.3f};{b / T - .02:.3f};{b / T:.3f};1" dur="{T}s" repeatCount="indefinite"/></rect>')


def icon_list(c, px, a, b, marks="✓✓✓✓✓", widths=(118, 92, 130, 80, 106)):
    """Lines arriving one at a time, each with a tick or a cross. A crossed line is dimmer."""
    step = (b - a - .3) / len(marks)
    for j, mk in enumerate(marks):
        y = 62 + 22 * j
        dim = mk == "✕"
        c.add(f'<g opacity="0">{glyph(mk, px + 20, y + 8, 16, RED)}'
              f'<rect x="{px + 44}" y="{y}" width="{widths[j % len(widths)]}" height="4" fill="{bone(.35 if dim else .8)}"/>{c.appear(a + .1 + step * j)}</g>')


def icon_stop(c, px, a, b, text):
    """A command that gets struck out: something refused."""
    T, size = c.T, min(18, 150 / (len(text) * 0.6))
    w, y = len(text) * size * .6, 112
    k = (a + (b - a) * .45) / T
    c.add(f'<rect x="{px + 16.5}" y="86.5" width="167" height="40" fill="rgb(0 0 0/.5)" stroke="{bone(.3)}"/>',
          f'<g opacity="0">{c.mono(px + 26, y, text, round(size, 1), bone())}{c.appear(a + .1)}</g>',
          f'<rect x="{px + 22}" y="{y - size * .36:.1f}" width="0" height="1.8" fill="{RED}">'
          f'<animate attributeName="width" values="0;0;{w + 8:.1f};{w + 8:.1f};0" keyTimes="0;{k:.3f};{k + .03:.3f};.94;1" dur="{T}s" repeatCount="indefinite"/></rect>')


def icon_lines(c, px, a, b, lines, size=16):
    """Up to five short mono lines arriving one at a time. A line ending in " ✓" or " ✕" gets that mark in red."""
    size = round(min(size, 162 / (max(len(l) for l in lines) * 0.6)), 1)
    lh = size * 1.75
    y0 = 106 - lh * (len(lines) - 1) / 2 + size * .36
    step = (b - a - .3) / len(lines)
    for j, l in enumerate(lines):
        mark = l[-1] if l[-1] in "✓✕" else ""
        body = l[:-1] if mark else l
        m = glyph(mark, px + 19 + len(body) * size * .6, y0 + lh * j, size, RED) if mark else ""
        c.add(f'<g opacity="0">{c.mono(px + 19, round(y0 + lh * j, 1), body, size, bone(.9))}{m}{c.appear(a + .1 + step * j)}</g>')


def icon_meter(c, px, a, b, line=.6, to=.78):
    """A bar that fills. Past the marked line the fill turns red: something has grown too large."""
    T, x, w, y = c.T, px + 20, 160, 98
    m = a + (b - a) * .55
    c.add(f'<rect x="{x - .5}" y="{y - .5}" width="{w + 1}" height="17" fill="rgb(0 0 0/.5)" stroke="{bone(.3)}"/>',
          f'<rect x="{x}" y="{y}" width="0" height="16" fill="{bone(.8)}">'
          f'<animate attributeName="width" values="0;0;{w * line:.1f};{w * line:.1f};0" keyTimes="0;{a / T:.3f};{m / T:.3f};.94;1" dur="{T}s" repeatCount="indefinite"/></rect>',
          f'<rect x="{x + w * line:.1f}" y="{y}" width="0" height="16" fill="{RED}">'
          f'<animate attributeName="width" values="0;0;{w * (to - line):.1f};{w * (to - line):.1f};0" keyTimes="0;{m / T:.3f};{b / T:.3f};.94;1" dur="{T}s" repeatCount="indefinite"/></rect>',
          f'<path d="M{x + w * line:.1f} {y - 9}v34" stroke="{RED}" stroke-dasharray="2 3"/>')


def icon_phone(c, px, a, b):
    """A phone with a notification and two buttons; the left one (approve) is tapped."""
    T, k = c.T, (a + (b - a) * .6) / c.T
    c.add(f'<rect x="{px + 62.5}" y="44.5" width="75" height="124" rx="9" fill="rgb(0 0 0/.5)" stroke="{bone(.4)}"/>',
          f'<g opacity="0"><rect x="{px + 69}" y="60" width="62" height="46" fill="{bone(.1)}"/>'
          f'<rect x="{px + 75}" y="69" width="34" height="3" fill="{bone(.8)}"/><rect x="{px + 75}" y="79" width="50" height="3" fill="{bone(.4)}"/>'
          f'<rect x="{px + 75}" y="89" width="42" height="3" fill="{bone(.4)}"/>{c.appear(a + .2)}</g>',
          f'<g opacity="0"><rect x="{px + 69.5}" y="114.5" width="29" height="18" fill="none" stroke="{bone(.4)}"/>'
          f'<rect x="{px + 102.5}" y="114.5" width="29" height="18" fill="none" stroke="{bone(.4)}"/>'
          f'{glyph("✕", px + 113, 128, 11, bone(.6))}{c.appear(a + .5)}</g>',
          f'<rect x="{px + 69.5}" y="114.5" width="29" height="18" fill="{RED}" opacity="0">'
          f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{k:.3f};{k + .01:.3f};.94;1" dur="{T}s" repeatCount="indefinite"/></rect>',
          f'<g opacity="0">{glyph("✓", px + 80, 128, 11, bone())}{c.appear(a + .5)}</g>')


ICONS = {"phone": icon_phone, "type": icon_type, "page": icon_page, "list": icon_list, "stop": icon_stop, "lines": icon_lines, "meter": icon_meter}


def steps(path, panels, alt="", loop=10):
    """panels: three of (NAME, "Short sentence.", (icon, *args)). Icons: see ICONS; a callable also works
    and is called as fn(card, panel_x, start_second, end_second)."""
    c = Card(268, alt or "How it works: " + " ".join(p[1] for p in panels), loop)
    xs, phases = (32, 260, 488), ((0.4, 2.0), (2.2, 5.0), (5.2, 8.0))
    for k, (px, (name, line, icon)) in enumerate(zip(xs, panels)):
        a, b = phases[k]
        _box(c, px, a, b)
        fn, args = (icon[0], icon[1:]) if isinstance(icon, tuple) else (icon, ())
        (ICONS[fn] if isinstance(fn, str) else fn)(c, px, a, b, *args)
        c.add(f'<text x="{px}" y="208" class="l" fill="{bone(.6)}" xml:space="preserve"><tspan fill="{RED}">{c.reg("m", f"0{k + 1}")}</tspan>{c.reg("m", "  —  " + name.upper())}</text>',
              f'<text x="{px - 1}" y="242" class="s" font-size="23.5" fill="{bone()}">{c.reg("s", line)}</text>')
        if k < 2:
            c.add(f'<path d="M{px + 207} 106.5h14m-5-4l5 4l-5 4" stroke="{bone(.45)}" fill="none"/>')
    write(path, c)


# ---------------------------------------------------------------- a numbered list with verdicts
def rows(path, red, rest, items, alt="", loop=None, size=16.5):
    """items: up to six of (name, example, verdict). verdict "strike" strikes the example out in red,
    "tick" puts a tick after it, "cross" a cross, "" leaves it alone."""
    n = len(items)
    T = loop or (4 + 1.7 * n)
    c = Card(108 + 58 * n, alt or f"{red}: " + "; ".join(i[0] for i in items), T)
    c.header(red.upper(), rest.upper())
    cw = size * 0.6
    for k, (name, bad, verdict) in enumerate(items):
        y, a = 106 + 58 * k, (1.0 + 1.7 * k) / T
        right = 688 - (cw * 2 if verdict in ("tick", "cross") else 0)
        w = len(bad) * cw
        if k:
            c.add(f'<path d="M32 {y - 37.5}H688" stroke="{bone(.08)}"/>')
        c.add(f'<text x="32" y="{y - 3}" class="m" font-size="13" fill="{RED}">{c.reg("m", f"0{k + 1}")}</text>',
              f'<text x="70" y="{y}" class="s" font-size="26" fill="{bone()}">{c.reg("s", name)}</text>')
        if verdict == "strike":
            c.add(f'<g opacity=".8">{c.mono(right, y - 2, bad, size, bone(), "end")}'
                  f'<animate attributeName="opacity" values=".8;.8;.55;.55;.8" keyTimes="0;{a + .03:.3f};{a + .06:.3f};.95;1" dur="{T}s" repeatCount="indefinite"/></g>',
                  f'<rect x="{right - w - 4:.1f}" y="{y - 8}" width="0" height="1.6" fill="{RED}">'
                  f'<animate attributeName="width" values="0;0;{w + 8:.1f};{w + 8:.1f};0" keyTimes="0;{a:.3f};{a + .03:.3f};.95;1" dur="{T}s" repeatCount="indefinite"/></rect>')
        else:
            c.add(f'<g opacity=".8">{c.mono(right, y - 2, bad, size, bone(), "end")}</g>')
            if verdict in ("tick", "cross"):
                c.add(f'<g opacity="0">{glyph("✓" if verdict == "tick" else "✕", 688 - cw, y - 2, size, RED)}'
                      f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{a:.3f};{a + .02:.3f};.95;1" dur="{T}s" repeatCount="indefinite"/></g>')
    write(path, c)


# ---------------------------------------------------------------- a terminal on its own
def terminal(path, red, rest, cells, alt="", loop=12, size=17):
    lines = 1 + max(c[0] for c in cells)
    lh = round(size * 1.6)
    ph = 24 + lh * lines
    c = Card(74 + ph + 30, alt or red, loop)
    c.header(red.upper(), rest.upper())
    c.add(f'<rect x="32.5" y="74.5" width="655" height="{ph}" fill="rgb(0 0 0/.42)" stroke="{bone(.16)}"/>')
    c.cells(52, 74 + lh + 4, lh, size, cells)
    write(path, c)


# ---------------------------------------------------------------- real images side by side
def shots(path, red, rest, items, alt="", aspect=0.72, pixelated=False, loop=10, fit="slice"):
    """items: two to four of (image file, NAME, "Short sentence.", "small note"). The images are real
    output of the tool, embedded as they are. pixelated=True keeps enlarged pixels sharp. fit="meet" shows the whole image
    instead of filling the frame (never crop a picture whose edges are the point)."""
    n = len(items)
    gap = 16
    w = (656 - gap * (n - 1)) / n
    h = round(w * aspect)
    c = Card(74 + h + 104, alt or red, loop)
    c.header(red.upper(), rest.upper())
    mime = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp"}
    for k, (img, name, line, note) in enumerate(items):
        x = 32 + (w + gap) * k
        data = base64.b64encode(open(img, "rb").read()).decode()
        style = ' style="image-rendering:pixelated"' if pixelated else ""
        cid = c.uid()
        c.add(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="74" width="{w:.1f}" height="{h}"/></clipPath>',
              f'<g opacity="0"><image href="data:{mime[img.rsplit(".", 1)[-1].lower()]};base64,{data}" x="{x:.1f}" y="74" width="{w:.1f}" height="{h}" '
              f'preserveAspectRatio="xMidYMid {fit}" clip-path="url(#{cid})"{style}/>{c.appear(0.5 + 1.2 * k)}</g>',
              f'<rect x="{x + .5:.1f}" y="74.5" width="{w - 1:.1f}" height="{h - 1}" fill="none" stroke="{bone(.16)}"/>',
              f'<text x="{x:.1f}" y="{74 + h + 30}" class="l" fill="{bone(.6)}" xml:space="preserve"><tspan fill="{RED}">{c.reg("m", f"0{k + 1}")}</tspan>{c.reg("m", ("  —  " if n < 4 else "  ") + name.upper())}</text>',
              f'<text x="{x - 1:.1f}" y="{74 + h + 62}" class="s" font-size="{23.5 if n < 4 else 20}" fill="{bone()}">{c.reg("s", line)}</text>',
              c.mono(x, 74 + h + 84, note, 13 if n < 4 else 11.5, bone(.6)))
    write(path, c)
