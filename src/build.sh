#!/usr/bin/env bash
# Rebuilds frames/*.webp: renders the type in panels.html (qa-kit Chromium), then lays it over the
# site recordings from xprmts-studio. Run from this folder: ./build.sh
set -euo pipefail
cd "$(dirname "$0")"
M=${MEDIA:-/home/tetra/code/xprmts-studio/public/assets/studio/media}
node render.mjs
# Frames go out as PNGs and img2webp packs them with every frame a keyframe (-kmax 1): ffmpeg's
# libwebp_anim and img2webp's default frame diffing both smear lossy frames into 8px blocks.
mk(){ local n=$1 src=$2 ss=$3 d=$4 H=$5 cy=${6:-'(ih-oh)/2'}; local fo t; fo=$(python3 -c "print($d-0.4)"); t=$(mktemp -d)
  ffmpeg -v error -y -ss "$ss" -t "$d" -i "$M/$src" -i "ov-$n.png" -filter_complex "[0:v]fps=20,scale=1280:-2:flags=lanczos,scale=w='max(1280,iw)':h='max($H,ih)':force_original_aspect_ratio=increase,crop=1280:$H:0:$cy,eq=saturation=1.08,fade=t=in:st=0:d=0.4,fade=t=out:st=$fo:d=0.4[v];[v][1:v]overlay=0:0" "$t/f%03d.png"
  img2webp -loop 0 -d 50 -kmax 1 -lossy -q 52 -m 4 "$t"/f*.png -o "../frames/$n.webp" >/dev/null
  rm -rf "$t"; echo "$n $(du -k "../frames/$n.webp" | cut -f1)KB"; }
mk hero tx4-door-60-w1600.mp4 0 4.5 540
mk tx tx4-theater-60-w960.mp4 6.2 4.8 640 0
mk xp xp4-60-w960.mp4 2.9 4.6 640
mk st hero-xp3-1600.mp4 0 5 640
cwebp -quiet -q 88 ov-scan.png -o ../frames/scan.webp
rm -f ov-*.png
