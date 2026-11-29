#!/usr/bin/env bash
# Rebuilds frames/*.webp: renders the type in panels.html (qa-kit Chromium), then lays it over the
# site recordings from xprmts-studio. Run from this folder: ./build.sh
set -euo pipefail
cd "$(dirname "$0")"
M=${MEDIA:-/home/tetra/code/xprmts-studio/public/assets/studio/media}
node render.mjs hero,postertx,pxp,pst
# Frames go out as PNGs and img2webp packs them with every frame a keyframe (-kmax 1): ffmpeg's
# libwebp_anim and img2webp's default frame diffing both smear lossy frames into 8px blocks.
mk(){ local n=$1 src=$2 ss=$3 d=$4 H=$5 cy=${6:-'(ih-oh)/2'}; local fo t; fo=$(python3 -c "print($d-0.4)"); t=$(mktemp -d)
  ffmpeg -v error -y -ss "$ss" -t "$d" -i "$M/$src" -i "ov-$n.png" -filter_complex "[0:v]fps=20,scale=1280:-2:flags=lanczos,scale=w='max(1280,iw)':h='max($H,ih)':force_original_aspect_ratio=increase,crop=1280:$H:0:$cy,eq=saturation=1.08,fade=t=in:st=0:d=0.4,fade=t=out:st=$fo:d=0.4[v];[v][1:v]overlay=0:0" "$t/f%03d.png"
  img2webp -loop 0 -d 50 -kmax 1 -lossy -q 52 -m 4 "$t"/f*.png -o "../frames/$n.webp" >/dev/null
  rm -rf "$t"; echo "$n $(du -k "../frames/$n.webp" | cut -f1)KB"; }
mk hero tx4-door-60-w1600.mp4 0 4.5 540
# posters 540x720: name, source, start, seconds, crop (w:h:x:y in the source)
pm(){ local n=$1 src=$2 ss=$3 d=$4 crop=$5; local fo t; fo=$(python3 -c "print($d-0.4)"); t=$(mktemp -d)
  ffmpeg -v error -y -ss "$ss" -t "$d" -i "$M/$src" -i "ov-$n.png" -filter_complex "[0:v]fps=20,crop=$crop,scale=540:720:flags=lanczos,eq=saturation=1.08,fade=t=in:st=0:d=0.4,fade=t=out:st=$fo:d=0.4[v];[v][1:v]overlay=0:0" "$t/f%03d.png"
  img2webp -loop 0 -d 50 -kmax 1 -lossy -q 55 -m 4 "$t"/f*.png -o "../frames/$n.webp" >/dev/null
  rm -rf "$t"; echo "$n $(du -k "../frames/$n.webp" | cut -f1)KB"; }
pm postertx hero-tx4-m720.mp4 4.0 4.7 720:960:0:70
pm pxp xp4-60-w960.mp4 2.9 2.4 450:600:255:0
pm pst hero-xp3-m720.mp4 0 5 720:960:0:0
python3 cards.py   # frames/music.svg
uv run --with fonttools --with brotli --with pillow python banners.py   # frames/live-scan.svg + facts-check.svg + safe-fetch.svg
# archive strip: 22 works sampled evenly by date from tetraxp.com, thumbnails at 2x the strip height
TX=${TETRAXP:-/home/tetra/code/tetraxp.com}; mkdir -p archive
node -e '
const a=require(process.argv[1]+"/src/data/works.json").slice().sort((x,y)=>x.date<y.date?-1:1), n=22, y=a.map(w=>w.year), fs=require("fs");
const pick=[...Array(n)].map((_,i)=>a[Math.round(i*(a.length-1)/(n-1))]).map(w=>({slug:w.slug,title:w.title,year:w.year,w:w.width,h:w.height,md:decodeURIComponent(w.md.split("?")[0])}));
fs.writeFileSync("archive/pick.json",JSON.stringify(pick)); fs.writeFileSync("archive/total.json",JSON.stringify({count:a.length,first:Math.min(...y),last:Math.max(...y)}));' "$TX"
jq -r '.[]|"\(.slug)\t\(.md)"' archive/pick.json | while IFS=$'\t' read -r s p; do convert "$TX/public$p" -resize x240 -strip -quality 72 "archive/$s.jpg"; done
python3 archive.py   # frames/archive.svg
# Repo link previews (social/*.png, uploaded by hand in each repo: Settings → Social preview):
#   (cd src && uv run --with fonttools --with brotli python social.py)
rm -f ov-*.png
