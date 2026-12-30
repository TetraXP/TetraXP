# pack.py OUT.webp QUALITY FRAME.png... | OUT.webp flat states.json FRAME.png...
# Use full keyframes to prevent block artifacts in lossy WebP loops.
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
