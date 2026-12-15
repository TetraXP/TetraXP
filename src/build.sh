#!/usr/bin/env bash
# Rebuilds every picture in frames/. Run from this folder: capped ./build.sh
# Needs ffmpeg, node (qa-kit Chromium) and ~/.venvs/media/bin/python with Pillow, fonttools and brotli.
# The pictures carry new file names whenever their look changes: GitHub keeps serving the old file under
# an old name. Change the name here and in ../README.md together.
set -euo pipefail
cd "$(dirname "$0")"
M=${MEDIA:-/home/tetra/projects/xprmts-studio/public/assets/studio/media}
TX=${TETRAXP:-/home/tetra/projects/tetraxp}
PY=${PY:-$HOME/.venvs/media/bin/python}
node render.mjs hero,postertx,pxp,pst   # the type in panels.html, as ov-<panel>.png
# Video frames go out as PNGs and pack.py packs them with every frame a keyframe: ffmpeg's libwebp_anim
# and libwebp's default frame diffing both smear lossy frames into 8px blocks.
# title card 1280x540: panel, picture, source, start, seconds, height
mk(){ local n=$1 out=$2 src=$3 ss=$4 d=$5 H=$6 cy=${7:-'(ih-oh)/2'}; local fo t; fo=$("$PY" -c "print($d-0.4)"); t=$(mktemp -d)
  ffmpeg -v error -y -ss "$ss" -t "$d" -i "$M/$src" -i "ov-$n.png" -filter_complex "[0:v]fps=20,scale=1280:-2:flags=lanczos,scale=w='max(1280,iw)':h='max($H,ih)':force_original_aspect_ratio=increase,crop=1280:$H:0:$cy,eq=saturation=1.08,fade=t=in:st=0:d=0.4,fade=t=out:st=$fo:d=0.4[v];[v][1:v]overlay=0:0" "$t/f%03d.png"
  "$PY" pack.py "../frames/$out.webp" 52 "$t"/f*.png
  rm -rf "$t"; echo "$out $(du -k "../frames/$out.webp" | cut -f1)KB"; }
mk hero title tx4-door-60-w1600.mp4 0 4.5 540
# posters 540x720: panel, picture, source, start, seconds, crop (w:h:x:y in the source)
pm(){ local n=$1 out=$2 src=$3 ss=$4 d=$5 crop=$6; local fo t; fo=$("$PY" -c "print($d-0.4)"); t=$(mktemp -d)
  ffmpeg -v error -y -ss "$ss" -t "$d" -i "$M/$src" -i "ov-$n.png" -filter_complex "[0:v]fps=20,crop=$crop,scale=540:720:flags=lanczos,eq=saturation=1.08,fade=t=in:st=0:d=0.4,fade=t=out:st=$fo:d=0.4[v];[v][1:v]overlay=0:0" "$t/f%03d.png"
  "$PY" pack.py "../frames/$out.webp" 55 "$t"/f*.png
  rm -rf "$t"; echo "$out $(du -k "../frames/$out.webp" | cut -f1)KB"; }
pm postertx poster-archive hero-tx4-m720.mp4 4.0 4.7 720:960:0:70
pm pxp poster-prints xp4-60-w960.mp4 2.9 2.4 450:600:255:0
pm pst poster-studio hero-xp3-m720.mp4 0 5 720:960:0:0
# XPRMTS UI 1280x540: the real components, recorded on ui.xprmts.com while its own controls retune them.
# UI=keep reuses the recording in ui/ (the live site is not opened again).
[ "${UI:-}" = keep ] && [ -f ui/states.json ] || node capture-ui.mjs
node render-ui.mjs
"$PY" pack.py ../frames/xprmts-ui.webp flat ui/states.json ui/f*.png; echo "xprmts-ui $(du -k ../frames/xprmts-ui.webp | cut -f1)KB"
"$PY" cards.py     # frames/now-playing.svg
"$PY" banners.py   # frames/scan-site.svg + facts-find.svg + fetch-safe.svg
# archive strip: 22 works sampled evenly by date from tetraxp.com, thumbnails at 2x the strip height
mkdir -p archive
node -e '
const a=require(process.argv[1]+"/src/data/works.json").slice().sort((x,y)=>x.date<y.date?-1:1), n=22, y=a.map(w=>w.year), fs=require("fs");
const pick=[...Array(n)].map((_,i)=>a[Math.round(i*(a.length-1)/(n-1))]).map(w=>({slug:w.slug,title:w.title,year:w.year,w:w.width,h:w.height,md:decodeURIComponent(w.md.split("?")[0])}));
fs.writeFileSync("archive/pick.json",JSON.stringify(pick)); fs.writeFileSync("archive/total.json",JSON.stringify({count:a.length,first:Math.min(...y),last:Math.max(...y)}));' "$TX"
"$PY" - "$TX" <<'E'
import json, sys
from PIL import Image
for w in json.load(open("archive/pick.json")):
    im = Image.open(sys.argv[1] + "/public" + w["md"]).convert("RGB")
    im.resize((round(im.width * 240 / im.height), 240), Image.LANCZOS).save(f"archive/{w['slug']}.jpg", quality=72, optimize=True)
E
"$PY" archive.py   # frames/archive-strip.svg
# Repo link previews (social/*.png, uploaded by hand in each repo: Settings → Social preview):
#   (cd src && uv run --with fonttools --with brotli python social.py)
rm -f ov-*.png ui/f*.png ui/look.png
