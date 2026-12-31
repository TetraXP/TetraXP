# Profile artwork

The top strip links to the archive. Each banner below it links to a project or its build notes. At half a phone screen wide, the compact banners show just the project names.

Use original collages for the archive, shop and studio. The bars and waveforms on the software banners are illustrations. Use measured data for benchmarks.

## Current profile

Run `node src/profile.mjs` from the repository root. It reads the 22 images embedded in `frames/archive-reel.svg` and writes the strip and both sizes of each banner. It needs no packages or network access.

Check the links, alt text and first frame at phone and desktop widths with reduced motion enabled. Before linking a new tool, check that its repository is public and run its example against the default branch.

## Repository previews

Run `uv run --with fonttools --with brotli python social.py` from `src/` with `puppeteer-core` available to Node. Set `CHROMIUM` if the executable lives outside `/usr/bin/chromium`.

The entries in `src/tools.py` produce 1280 × 640 PNGs in `social/`. Use the offline demo for TetraLatency, the shop fixture for facts and the rollout test for rollcheck. Upload each PNG in the matching repository’s social preview settings. Committing a file here does not update those settings.

## Older artwork

The WebP posters, `frames/scan-site.svg` and `social/live-scan.png` are historical artwork. The poster build uses local inputs that aren't included here.

`src/build.sh` rebuilds the posters and archive reel. Set `MEDIA` to the video directory, `TETRAXP` to the archive checkout and `QA_KIT` to the directory containing a Playwright helper that exports `open()` from `index.mjs`. The build uses Node, Chromium, FFmpeg and a Python interpreter with Pillow, fonttools and brotli. Set `PY` to that interpreter. The poster build loads Google Fonts and captures the live UI gallery.
