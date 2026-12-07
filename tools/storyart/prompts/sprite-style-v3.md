# Sprite style v3: measured from the real roster (Dec 7 2026)

Russ: "the actual sprites don't look close enough to the sprite of Mosskip style-wise." This applies to **sprites only**; cards are fine.

## What the roster actually is (measured)

Sample: 8 roster battle sprites (`assets/wildbound/battle/`): #1 Mosskip, #21 log beast, #41 armadillo, #86 crystal golem, #96 tortoise, #106 fox, #121 beast, #131 dragon. Script: `/workspace/storyart-b1/measure.py`.

| Metric | Roster (range) | Our style-2 sprites |
|---|---|---|
| Size | ≤144×126, native (e.g. Mosskip 144×109) | ≤144×126 |
| Unique colours | **6,000–10,400** | 104–280 (quantized) |
| Alpha | binary (0/255) | binary |
| 2×2 block error (0 = hard 2x doubled grid) | **18–26** (no fixed grid) | **0.0** (every pixel doubled) |
| Edge autocorrelation lags 1-5 | smooth decay (≈0.4, 0.3, 0.27, 0.25, 0.25): no fixed period | 0, 0.49, 0, 0.41, 0: rigid 2-px grid |
| Edge period peak | 2.1 (Mosskip) to 4.0: soft, off-grid ~2-3 px clumps | exactly 2.0 |
| Mean neighbour diff | 66–106 | 47–53 |
| Near-equal neighbours (<15) | 0.23–0.40 | 0.64–0.66 (big flat areas) |
| Outer ring (ring 1) | **dark magenta fringe**, mean ≈(80,10,84), std ≈65; ~50-65% of pixels magenta-tinted, the rest near-black (it is background spill, not a flat line) | flat (45,5,45) on a 2x grid, outside a 1-art-px brown outline |
| Ring 2 | **dark outline tinted with the body hue** (Mosskip (40,34,22), #4 (97,46,62), #131 (81,51,76)); 50-90% of pixels dark | brown-black / dark shade, 2 px thick |
| Interior saturation | 0.40–0.85 (Mosskip 0.85) | 0.61–0.68 |

**The difference:** the roster sprites are pixel-art renders (pseudo-pixels ~2-3 sprite px, bold dark outline around every form, rounded 4-5-tone shading, top-left light with rim highlight). They were **LANCZOS-downscaled straight to native size**: no palette quantization and no 2x nearest-neighbour doubling, with an alpha threshold. That is what `import_art.finish_sprite` does. The resampling leaves the pixel clumps soft and off-grid and gives thousands of in-between colours, while the magenta background bleeds into the outermost ring. Our pipeline quantized to 40-48 colours and drew everything on a hard 72×63 grid shown at 2x, so our sprites came out crunchier, posterized and visibly lower-res. The old note in `pixelize.py` ("72x63 art grid shown 2x") was wrong: the roster has no fixed grid.

## Pipeline: `pixelize.py sprite IN OUT --style 3`

1. `cut_background` flood-fill (same as the roster import).
2. Light median (3) on the full-res render to drop specks.
3. Chunk pass: pixelate the render on a grid of size/2.3 cells (box to 3x, then `glow_sample`, which keeps thin glows and eyes). Blow it back up with NEAREST.
4. **Premultiplied LANCZOS downscale straight to native size** (fit 144×126). The non-integer 2.3 makes the cells land off-grid, so they read as soft ~2-px clumps like the roster rather than a hard 2x grid. No quantization, so colour counts end up 6-8k.
5. Binary alpha (>110), drop specks, remove background tint inside the art.
6. Punch: saturation 1.1, contrast 1.05.
7. Ring 2 → blend 75% toward a dark shade of the local body colour (it only ever darkens).
8. Ring 1 → roster-style fringe: about 55% of pixels (the least-covered ones) dark magenta (128,10,134)·0.8 + edge·0.2, and the rest near-black. This gives a measured mean ≈(85,22,80), close to the roster's (80,10,84).

Test results (`review/style-v3-test.png`): Pebblewell has 8.1k colours, block error 13 and ring 1 (86,21,77). Crescendrake has 6.6k colours, block error 18, neighbour diff 78 and ring 1 (83,25,102). All of these fall inside the roster ranges, except Pebblewell's lower neighbour diff (its stone body is mostly smooth).

## Prompt for new sprite renders (use roster refs, not just Mosskip)

References: 3+ roster sprites at 7x on magenta, e.g. `/workspace/storyart-b1/v3test/ref/roster1_7x.png`, `roster86_7x.png`, `roster131_7x.png`, plus `roster21/41/106_7x.png` for variety and big imposing bodies, plus the creature's own previous raw for its design.

> Pixel art battle sprite rendered in EXACTLY the same style as the attached reference sprites (existing game sprites): chunky pixel art with clearly visible square pixels, the creature about 70 pixels tall, bold dark outline around every major form and part, deep saturated colours, smooth rounded volumetric cel shading with 4-5 tones per colour, soft rounded clumps, warm top-left light with a bright rim highlight, deep rich shadows underneath. [Thick sturdy limbs/wings drawn as solid shapes, not thin lines.] The creature is <NAME>, exactly the design and colours of the last attached image: <design>. Facing right, three-quarter view, full body, only this one creature, centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.

Then: `python3 tools/storyart/pixelize.py sprite raw.jpg sprite.png --style 3`. Styles 1 and 2 are unchanged.

## Rollout (Dec 7 2026)

All 30 story sprites were redrawn with this pipeline. The batch call was `sprite_v3(src, out, sat=1.18)`, which nudges saturation toward Mosskip; the default is still 1.1. The source renders are in `/workspace/storyart-b1/v3all/src/` (not in the repo). Turning fixes: for Beaconclaw/Ashgeist/Augurion I left the old render out of the refs, because the model copies the reference's pose. A text-only design description plus roster refs (#41/#106 for side-on poses) turned them right.
