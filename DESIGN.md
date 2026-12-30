# Profile artwork

The strip links to the archive. Each small banner links directly to a repository, a build breakdown, or a site. Keep the name and one short description legible at half a phone’s width. Give the work room. Skip the sales pitch.

Use the original collages for the archive, shop, and studio. Draw on the software itself for the other banners. The bars and waveforms illustrate each tool’s purpose. Use measured data for benchmarks. Keep controls and essential text outside moving elements.

Run `node src/profile.mjs` from the repository root to rebuild the SVGs from `frames/archive-reel.svg`. No package install, browser, or network access is required. The older WebP posters have their own build in `src/build.sh`.

Check the actual profile at phone and desktop widths. Confirm every image has a descriptive link, every destination is public, and the first frame works with reduced motion. Explain constraints in code comments only when the implementation leaves them unclear.

The files under `social/` and the old `scan-site.svg` are historical artwork. Keep private projects out of public preview builds. Before adding a tool, check its default branch, run the example and compare the output with the caption. A test count or timing from an old screenshot can go stale.
