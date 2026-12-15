# Packs PNG frames into an animated WebP that loops for ever (this machine has no img2webp).
#   python pack.py <out.webp> <quality> <frame.png>...            every frame a keyframe, 50 ms each
#   python pack.py <out.webp> flat <states.json> <frame.png>...   flat interface frames: lossless, only what
#                                                                  changed is stored, timing from states.json
# Video frames are keyframes only (kmax=1): libwebp's lossy frame diffing smears them into 8px blocks.
import json, sys
from PIL import Image

out, mode, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
if mode == "flat":
    ms = [s["ms"] for s in json.load(open(rest[0]))["states"]]; files = rest[1:]
    opt = dict(lossless=True, quality=90, method=6, minimize_size=True)
else:
    files = rest; ms = 50
    opt = dict(lossless=False, quality=int(mode), method=4, kmax=1, allow_mixed=False)
ims = [Image.open(f).convert("RGB") for f in files]
assert mode != "flat" or len(ms) == len(ims), (len(ms), len(ims))
ims[0].save(out, save_all=True, append_images=ims[1:], duration=ms, loop=0, **opt)
