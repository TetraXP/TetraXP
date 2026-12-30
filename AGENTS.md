# Design instructions for TETRA and XPRMTS

Use these rules for visual design, copy, and project documentation. The last section is specific to the GitHub profile.

## Start with the work

Before changing a layout, identify the visitor, the one thing they came to do, and the actual work that lets them do it. Write those three things in the working notes. Keep the notes off the page.

- **Art and music** · Start with a particular collage, sleeve, or recording. Preserve the image’s composition and give the listener a working play control. Use titles, dates, credits, and artist notes when they help someone look or listen.
- **Prints** · Show the piece at a useful size. Make dimensions, paper, edition, price, and availability easy to find before purchase.
- **Studio** · Lead with a finished project or a working tool. Explain one decision that changed the experience. Link directly to the result.
- **Engineering** · Show the system doing something. Pair a specific constraint with an implementation choice and a way to inspect it. Good evidence includes a runnable example, a source link, a real workflow, or an edge case with expected output.

For a new surface, sketch two genuinely different compositions before choosing one. A color or font swap counts as the same composition. Choose the one that best serves the work and the visitor. For a small fix, keep the existing design intact.

## Make the design specific

- Take a cue from the source material. A record sleeve can set the proportions. A sequence of works can determine the reading order. A command and its output can carry an entire project page.
- Give one element priority. Use type, negative space, and unequal scale to direct attention. Keep body text quiet and readable. Leave important parts of the art clear of copy.
- Avoid the recurring combination of a giant sans headline with a colored final word, widely spaced monospace labels, corner marks, decorative numbering, and three equal cards. Use a grid for a collection people need to compare, numbers for a real sequence, and monospace for actual code or data.
- Skip ornamental status lights, fake terminals, invented statistics, stock mockups, and filler badges. Never fabricate artwork, testimonials, or test results.
- Use motion when it reveals a layer, demonstrates behavior, or responds to input. The first frame must make sense on its own. Respect reduced motion. Keep core content usable without hover, sound, WebGL, or animation.
- Do not turn the current design into another template. The profile’s lettering, cream paper, and split layout belong to this particular piece. A new project gets its own composition.

## Write like the person who made it

Use first person for the artist and plain verbs for the software. Keep “At war with entropy.” as the TETRA signature. Avoid repeating it on every surface. Skip marketing promises and hype. Avoid em dashes.

| Cut | Give the reader instead |
| --- | --- |
| “Opens like a film.” | A direct link to the work or a control that plays it |
| “Built to be remembered.” | The project name, the constraint, and what changed |
| “Powerful monitoring.” | “A missing report is excluded from uptime. Zero means the whole day was online.” |

Check claims against the current code, public documentation, or a reproducible run. Omit counts that nobody maintains. Label example data. Keep private repositories, employer details, personal contact data, and credentials out of public examples.

## Review before shipping

1. **Cover the name.** What identifies this as TETRA or this specific tool? If only the logo or accent color does, change the composition or the content.
2. **Compare adjacent projects.** If two unrelated pages share the same opening, section rhythm, and calls to action, rework the weaker one around its own material.
3. **Remove decoration.** Delete anything that contributes neither meaning nor a deliberate visual relationship. Read each line aloud. Cut any sentence that could advertise a dozen unrelated products.
4. **Inspect the render.** Review at phone and desktop widths, in supported themes, with motion off. Check crops, legibility, wrapping, focus, contrast, and keyboard access. Confirm meaningful images have useful alt text.
5. **Follow the links.** Open the primary destination and try the example. Check calculations and diagram labels against the source. Verify the actual published page when publishing is in scope. Report any check you could not perform.

## GitHub profile maintenance

- Edit `README.md`, `frames/sleeve.svg`, and `frames/ci.svg` directly. The older scripts under `src/` generate legacy artwork. They do not rebuild the sleeve.
- Keep the SVG static and self-contained. Check `frames/ci.svg` against the [XPRMTS UI workflow](https://github.com/XPRMTS/xprmts-ui/blob/main/.github/workflows/ci.yml) before editing its labels. The current illustration comes from the 2023 section of `frames/archive-reel.svg`. Preserve the original aspect ratio and update both the description and README alt text when changing artwork.
- Keep navigation and project descriptions in native Markdown. Use collapsible details for optional engineering depth. No stacked promotional banners.
- Check the profile at roughly 320 and 800 pixels of content width. Inspect both light and dark backgrounds. Expand diagrams on GitHub and confirm their meaning is also available as text.
