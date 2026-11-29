# Builds frames/music.svg and frames/scan.svg: animated SVG cards (SMIL only, no script), fonts embedded as subsets.
import base64, json, html
B=lambda p: base64.b64encode(open(p,'rb').read()).decode()
F=lambda fam,f,style='normal': f"@font-face{{font-family:'{fam}';font-style:{style};src:url(data:font/woff2;base64,{B('svgfonts/'+f)}) format('woff2')}}"
W,H=640,200
def ticks(c):
    s=14;o=10
    return ''.join(f'<path d="{d}" stroke="{c}" fill="none" stroke-width="1"/>' for d in (
      f"M{o} {o+s}V{o}H{o+s}",f"M{W-o-s} {o}H{W-o}V{o+s}",f"M{o} {H-o-s}V{H-o}H{o+s}",f"M{W-o-s} {H-o}H{W-o}V{H-o-s}"))

# ---- music: ULTRAMARINE, real peaks from tetraxp.com src/data/waveforms.json
wf=json.load(open('/home/tetra/code/tetraxp.com/src/data/waveforms.json'))['ultramarine']
peaks=wf['peaks']; dur=wf['duration']; N=64
bars=[max(peaks[int(i*len(peaks)/N):int((i+1)*len(peaks)/N)] or [0]) for i in range(N)]
x0,x1,yb,hmax=200,608,166,58; step=(x1-x0)/N; bw=step*0.56
rects=''.join(f'<rect x="{x0+i*step:.1f}" y="{yb-max(2,b*hmax):.1f}" width="{bw:.1f}" height="{max(2,b*hmax):.1f}" rx="1"/>' for i,b in enumerate(bars))
loop=16
music=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Now playing: ULTRAMARINE by Tetra">
<style>{F('Bodoni','bodoni.woff2')}{F('GMono','gmono.woff2')}
.m{{font-family:'GMono',monospace;font-size:11px;letter-spacing:.24em;fill:rgb(236 230 218/.6)}}</style>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#ff5a1f"/><stop offset="1" stop-color="#4d6bff"/></linearGradient>
<clipPath id="cv"><rect x="32" y="32" width="136" height="136"/></clipPath>
<clipPath id="pl"><rect x="{x0}" y="0" width="0" height="{H}"><animate attributeName="width" values="0;{x1-x0};{x1-x0}" keyTimes="0;.94;1" dur="{loop}s" repeatCount="indefinite"/></rect></clipPath>
<radialGradient id="glow" cx=".1" cy=".5" r=".9"><stop offset="0" stop-color="#4d6bff" stop-opacity=".22"/><stop offset="1" stop-color="#4d6bff" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#08080a"/><rect width="{W}" height="{H}" fill="url(#glow)"><animate attributeName="opacity" values=".6;1;.6" dur="4s" repeatCount="indefinite"/></rect>
{ticks('rgb(236 230 218/.4)')}
<image href="data:image/jpeg;base64,{B('svgfonts/cover.jpg')}" x="32" y="32" width="136" height="136" clip-path="url(#cv)" preserveAspectRatio="xMidYMid slice"/>
<rect x="32.5" y="32.5" width="135" height="135" fill="none" stroke="rgb(236 230 218/.18)"/>
<path d="M200 42l7 4.5-7 4.5z" fill="#ff5a1f"><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></path>
<text x="214" y="50" class="m" style="fill:#ff5a1f">NOW PLAYING</text>
<text x="198" y="92" font-family="Bodoni,serif" font-size="38" fill="#ece6da" letter-spacing=".5">ULTRAMARINE</text>
<text x="608" y="50" class="m" text-anchor="end">{int(dur//60)}:{int(dur%60):02d}</text>
<g fill="rgb(236 230 218/.16)">{rects}</g>
<g fill="url(#g)" clip-path="url(#pl)">{rects}</g>
<text x="198" y="186" class="m" style="font-size:10px">TETRA · PROD. JOVEN</text>
<text x="608" y="186" class="m" style="font-size:10px;fill:#ece6da" text-anchor="end">LISTEN ↗</text>
</svg>'''
open('../frames/music.svg','w').write(music)

# ---- scan: real NDJSON from a local run against iana.org
lines=['$ scan iana.org','{"t":"step","name":"resolve"}','{"t":"step","name":"fetch"}','{"t":"step","name":"read"}','{"t":"html","https":true,"h1":1}','{"t":"done"}']
T=9.0; out=[]
for i,l in enumerate(lines):
    a=(0.5+i*0.9)/T
    col='rgb(246 243 238/.42)' if i==0 else 'rgb(246 243 238/.82)'
    txt=html.escape(l)
    for k in ('resolve','fetch','read','done'):
        txt=txt.replace(f'&quot;{k}&quot;',f'&quot;<tspan fill="#E63946">{k}</tspan>&quot;')
    if i==0:   # the prompt never leaves, so the window is never empty between loops
        out.append(f'<text x="268" y="50" fill="{col}">{txt}</text>')
        out.append(f'<rect x="{268+len(l)*7.5+5:.0f}" y="39" width="8" height="13" fill="#E63946"><animate attributeName="opacity" calcMode="discrete" values="1;0;1;0;1;0;1" keyTimes="0;.05;.1;.15;.93;.96;.99" dur="{T}s" repeatCount="indefinite"/></rect>')
        continue
    out.append(f'<text x="268" y="{50+i*22}" fill="{col}" opacity="0">{txt}<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{a:.3f};{a+0.01:.3f};.93;1" dur="{T}s" repeatCount="indefinite"/></text>')
ca=(0.5+len(lines)*0.9)/T
scan=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="live-scan, open source: type a website, watch it read">
<style>{F('IS','iserif.woff2')}{F('IS','iserifi.woff2','italic')}{F('JBM','jbm.woff2')}
text{{font-family:'JBM',monospace;font-size:12.5px}} .l{{font-size:11px;letter-spacing:.24em;fill:rgb(246 243 238/.6)}}</style>
<defs><radialGradient id="r" cx=".85" cy=".5" r=".7"><stop offset="0" stop-color="#E63946" stop-opacity=".16"/><stop offset="1" stop-color="#E63946" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#0A0A0B"/><rect width="{W}" height="{H}" fill="url(#r)"/>
{ticks('rgb(246 243 238/.4)')}
<text x="32" y="50" class="l"><tspan fill="#E63946">04</tspan>  —  OPEN SOURCE</text>
<text x="30" y="100" font-family="IS,serif" font-size="40" fill="#F6F3EE" style="font-family:IS,serif;font-size:40px">Watch it</text>
<text x="30" y="140" style="font-family:IS,serif;font-size:40px;font-style:italic" fill="#E63946">read.</text>
<text x="32" y="186" class="l" style="font-size:10px;fill:#F6F3EE">LIVE-SCAN  ·  VIEW CODE ↗</text>
<rect x="252.5" y="26.5" width="356" height="147" fill="rgb(0 0 0/.4)" stroke="rgb(246 243 238/.16)"/>
{''.join(out)}
<rect x="{268+len(lines[-1])*7.5+5:.0f}" y="{50+(len(lines)-1)*22-11}" width="8" height="13" fill="#E63946" opacity="0"><animate attributeName="opacity" values="0;0;1;0;1;0;1;0" keyTimes="0;{ca:.3f};{ca+.01:.3f};{ca+.06:.3f};{ca+.11:.3f};{ca+.16:.3f};.92;1" dur="{T}s" repeatCount="indefinite"/></rect>
</svg>'''
open('../frames/scan.svg','w').write(scan)
print('ok', len(music)//1024, 'KB', len(scan)//1024, 'KB')
