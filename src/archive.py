# Builds frames/archive-strip.svg: a film strip of 22 works sampled evenly across the archive (2020 to now),
# each at its true aspect ratio (never cropped), scrolling on a seamless SMIL loop. No script.
# Inputs: archive/pick.json + archive/<slug>.jpg (made by build.sh from tetraxp.com thumbnails).
import base64, json
B=lambda p: base64.b64encode(open(p,'rb').read()).decode()
pick=json.load(open('archive/pick.json'))
total=json.load(open('archive/total.json'))
W,H=1280,236
FY,FH,GAP=70,120,18              # frame top, frame height, gap between frames
SPEED=22                         # px per second

def strip(dx):
    out=[]; x=dx
    for i,w in enumerate(pick):
        fw=round(FH*w['w']/w['h'])
        out.append(f'<image href="data:image/jpeg;base64,{B("archive/"+w["slug"]+".jpg")}" x="{x}" y="{FY}" width="{fw}" height="{FH}" preserveAspectRatio="xMidYMid meet"/>')
        out.append(f'<rect x="{x+.5}" y="{FY+.5}" width="{fw-1}" height="{FH-1}" fill="none" stroke="rgb(236 230 218/.12)"/>')
        out.append(f'<text x="{x}" y="210" class="e"><tspan fill="#ff5a1f">{i+1:02d}</tspan>  {w["year"]}</text>')
        x+=fw+GAP
    return ''.join(out), x-dx

one,setw=strip(0)
# each set is drawn once per copy; the strip images are embedded once and reused with <use>
dur=round(setw/SPEED,1)
copies=2+W//setw
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="The archive: {total['count']} works, {total['first']} to {total['last']}">
<style>@font-face{{font-family:'GM';src:url(data:font/woff2;base64,{B('svgfonts/gmono-arch.woff2')}) format('woff2')}}
text{{font-family:'GM',monospace}} .h{{font-size:11px;letter-spacing:.24em;fill:rgb(236 230 218/.6)}} .e{{font-size:10px;letter-spacing:.18em;fill:rgb(236 230 218/.5)}}</style>
<defs>
<pattern id="sp" width="22" height="7" patternUnits="userSpaceOnUse"><rect x="6" width="10" height="7" rx="1.5" fill="#08080a"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#08080a"/><stop offset=".09" stop-color="#08080a" stop-opacity="0"/><stop offset=".91" stop-color="#08080a" stop-opacity="0"/><stop offset="1" stop-color="#08080a"/></linearGradient>
<g id="set">{one}<rect x="0" y="54" width="{setw}" height="7" fill="url(#sp)"/><rect x="0" y="220" width="{setw}" height="7" fill="url(#sp)"/></g>
</defs>
<rect width="{W}" height="{H}" fill="#08080a"/>
<text x="32" y="30" class="h"><tspan fill="#ff5a1f">08</tspan>  —  THE ARCHIVE</text>
<text x="{W-32}" y="30" class="h" text-anchor="end">{total['count']} WORKS  ·  {total['first']}–{total['last']}  ·  <tspan fill="#ece6da">ENTER ↗</tspan></text>
<rect y="46" width="{W}" height="{H-46}" fill="#141418"/>
<g><animateTransform attributeName="transform" type="translate" from="0 0" to="{-setw} 0" dur="{dur}s" repeatCount="indefinite"/>
{''.join(f'<use href="#set" xlink:href="#set" x="{k*setw}"/>' for k in range(copies))}</g>
<rect y="46" width="{W}" height="{H-46}" fill="url(#fade)"/>
</svg>'''
open('../frames/archive-strip.svg','w').write(svg)
print('archive-strip.svg', len(svg)//1024, 'KB, set', setw, 'px, loop', dur, 's')
