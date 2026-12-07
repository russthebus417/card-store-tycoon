# Story SIR (Special Illustration Rare) style guide, v1 test (Dec 7 2026)

Russ: "Want to work on some SIRs for these to fit on an in game card?" This covers full-art SIR cards for the 30 story creatures (#152-181). This file is the art side only; wiring it into the game is code work.

## How SIRs work in the game (index.html)

- **Prints.** `sir = [25,50,75,100,125,150]` become prints WB-170..175. WB-327..330 are SIRs for creatures 24, 73, 118 and 151. `sirFraming = {171:.017, 173:.033, 175:.033, 327:.017, 328:.017, 329:.033, 330:.033}` sets `print.fullArtShift`. `availablePrints` only keeps SIRs that have a `fullArtShift`, so WB-170/172/174 have no art and never show up in packs. The support-card SIRs WB-331/332 use `.017`. Story prints today are only C (WB-341+n) and SR (WB-371+n). Story SIRs need new print numbers plus `sirFraming` entries (code).
- **Art storage.** `illustratedPrints[printNumber]` holds an inline `data:image/webp;base64` string. Every SIR image is **384×538 RGB WebP** (5:7, the card's aspect ratio). Story SR/C art is 145×96.
- **Rendering** (`creatureCard`, CSS `.wb-card.wb-full-art` around line 47017):
  - When a print has `fullArtShift`, the card gets class `wb-full-art` and is forced to finish = holo.
  - `.wb-art-frame` is `position:absolute; inset:0`. The art fills the whole card (`object-fit:cover`, `image-rendering:pixelated`) with `transform: translateY(shift·100%) scale(1+2.15·shift)`. With .017 that is a 1.7% shift and 1.037× scale; with .033 it is 3.3% and 1.071×. The shift pushes the art down slightly and zooms it, so the top edge stays covered.
  - The identity bar (top), moves box and footer (bottom) are semi-transparent dark panels on top of the art (`#151823ad`, `#171a24ad`, `#161a23b3`, about 68-70% opaque).
  - A **holo foil overlay** (`.wb-full-art[data-finish=holo] .wb-art-frame::after`) is drawn over the whole art with `mix-blend-mode: color`. It is a rainbow gradient (pink, violet, cyan, green, orange, purple) at about 35-55% alpha. It shifts hues a lot: orange fire turns yellow-green and yellow turns lime. This affects every SIR, the existing ones included (WB-171's lava reads green-gold in the card). The art keeps its value and contrast but loses its exact hue.
  - Lore: "Special Illustration prints show a keeper's favorite moment with their creature."

## Safe zones (measured in headless Chrome with the real CSS, 300×420 card, two moves)

Panel boxes as a fraction of card height:
- identity: 0.019-0.097
- moves: 0.747-0.929
- footer: 0.932-0.981
- side margin: 2.7%

Mapped to art pixels (384×538) after the shift and scale:

| | shift .017 | shift .033 |
|---|---|---|
| clear window (no panel) | y ≈ 48 → 390 | y ≈ 47 → 378 |
| as % of art height | 9% → 72% | 9% → 70% |

- **Keep the creature's face and eyes within y ≈ 60-340** (11-63%) and its whole body within about y 55-380. Moves with long effect text make the moves box taller, so its top edge can rise to about 70% of the card.
- Keep important things out of x < 15 and x > 369, because cover cropping and the scale trim the sides.
- **The top 9% and bottom 30% are covered** (only about 30% shows through the panels). Fill them with sky, ground, water or reflections. That matches the existing SIRs: a sky at the top, scenery at the bottom.
- Recommend `fullArtShift: .017` for the story SIRs. It gives the largest clear window.

## Style of the existing SIRs (WB-171/173/175/327-330)

- **Scene:** an epic, dramatic, painterly landscape filling the full frame. The creature is the hero in the upper-middle, 40-60% of the card width, with no human keeper shown. Typical backdrops: eclipse/sun, aurora, moon, storm, ocean wave, lava rivers and waterfalls, a distant lake or mountains, sparkles and particles. Light is strongly backlit with glow and rim light.
- **Pixel feel:** "painterly pixel art". Generated pixel art at about 3-4 px pseudo-pixels in the 384 image, with no fixed grid (2×2 block error 7-14) and no palette quantization: **90-140k colours**. Mean saturation is 0.51-0.71, mean value 0.30-0.72, and mean neighbour difference 27-59, so the detail is dense.
- **Compared with our SR cards** (145×96 landscape, quantized to 56 colours, creature plus a simple backdrop): SIRs are 2.6× wider, about 15× the pixels, portrait instead of landscape, and use full colour. The scene is a story moment, not a portrait.

## Pipeline: `pixelize.py sir SRC OUT [--focus x,y]`

1. Generate a **3:4** render (about 768×1024) with 3 existing SIRs as style references (`/workspace/storyart-sir/ref/print330.png`, `print327.png`, plus `print171.png` or `print173.png`) and the creature's high-res sprite render as the design reference.
2. `sir()` crops it to 5:7 around `--focus` (default centre), applies a **LANCZOS downscale to 384×538**, then an unsharp mask (radius 0.8, 50%, threshold 2) and saturation ×1.05. There is no quantization.
3. Output is 384×538 RGB PNG. For the game, convert it to WebP and put it in `illustratedPrints` under the new SIR print number (code).
4. Check it in the card. `/workspace/storyart-sir/mock/mock.mjs spec.json out.png` renders the real game CSS (pulled from index.html) in headless Chrome, holo overlay included. It also prints panel boxes.

Stats of the test SIRs after the pipeline: 0.57-0.70 saturation, 0.42-0.67 value, neighbour difference 34-47. All inside the reference ranges.

## Prompt template

> Full-art Special Illustration Rare trading card illustration, portrait, in EXACTLY the same art style as the first three attached reference cards: richly detailed painterly pixel art with small visible pixels, dense luminous detail, dramatic glowing sky, deep saturated colours, epic panoramic scenery filling the whole frame, no border, no text. Scene: 'a keeper's favourite moment' - <NAME>, the creature from the last attached image (<design + colours; "ONE single head" for dragons>), <dynamic action, facing right three-quarter> <signature set piece tied to its type/lore>. <Backdrop: sky phenomenon + far landscape>. COMPOSITION: the creature is large and centred in the upper-middle (head about 25-30% down from the top, whole body between 12% and 62% of the height); the bottom 30-35% is <ground/water/flowers> only.

Test scenes:
- **#177 Crescendrake:** soaring past a giant golden crescent moon, with staves of music notes swirling like an aurora above a moonlit lake village.
- **#163 Forgemaw:** on a giant anvil in a colossal forge cavern, with a fountain of sparks and molten rivers.
- **#174 Dandeleon:** leaping off a sunrise hilltop as its tail puff bursts into a spiral seed storm, windmills below.

## Watch-outs

- Dragons sometimes got a second head on a wing's leading edge (Crescendrake attempt 1). Say "ONE single head, plain pointed wingtips".
- Creatures placed too low end up with their legs under the moves box (Dandeleon attempt 1). Ask for "whole body between 12% and 60%" or a leaping pose.
- Monochrome warm palettes (all-orange forge) get recoloured by the holo `color` blend into yellow-green. Scenes with some cool contrast (violet sky or shadows) survive the foil better. Alternatively the code side could lower the foil alpha for story SIRs. That's a code/CSS decision.

## Rollout (all 30, Dec 7 2026)

Applied tweaks after the 3-creature test:
- Warm-dominant scenes get cool colour (indigo/violet sky, cool blue shadows/moonlight), because the holo foil (`mix-blend-mode: color`) turns big warm areas lime/green-gold. Small warm accents (forge, candles, embers) survive fine.
- Creature framed large: 45-65% of the card width, hero in the upper-middle. Prompt phrase that works: "its whole body including feet is between 10% and 58% of the image height; the entire lower 40% of the image is only <ground> with no part of the creature" - a pedestal/ledge/staircase lifts ground-bound creatures out of the moves panel (Conchorus, Glazarch, Tallowyn needed this redo).
- Dragons / multi-limbed: "ONE single head" in every prompt; checked visually.
- Face within y 60-340, whole creature within y 55-380 of 384x538; `fullArtShift .017` for all.
- Every result checked in `mock.mjs` with foil on (review sheet `review/sir-all.png`).
- `pixelize.py sir` accepts `--focus x,y` to slide the 5:7 crop sideways when the creature sits off-centre (Glazarch used `.6,.5`).
- Design refs: the high-res style-3 sprite renders (one per creature), plus 3 existing SIRs as style refs (cool scenes: WB-330, WB-327, WB-173 for Grove; WB-328/329/330 for Tide; WB-329/330 + WB-171 for Ember).

## Pixel style (re-pixelation pass, Dec 7 2026)

Russ: "make sure these are all pixelated in the same style as the original SIRs". The first pass (plain LANCZOS, now `sir_v1`) was finer and busier than the originals. Measured (`pixelize.sir_metrics`) on WB-171, 327, 328, 329, 330:

| metric | what | originals | first pass |
|---|---|---|---|
| colors | unique RGB | 111k-141k | 142k-174k |
| flat | share of horizontal neighbours with summed abs dRGB < 12 | 0.206-0.322 | 0.16-0.25 |
| block | mean summed abs dRGB from the 2x2 block mean | 30.9-42.1 | 30-50 |
| clump | lag where luminance autocorrelation (6px blur removed) drops below 0.5 = clump width | 1.86-2.59 px | 1.1-1.5 px |
| crisp | share of a strong 2px edge carried by the biggest 1px step | 0.753-0.798 | ~0.79-0.80 |

The main difference was clump size: the originals are downscaled pixel art with roughly 2-2.6px soft clumps and clean flats, while the first pass kept 1px painterly noise.

`pixelize.py sir` now: 5:7 crop, then LANCZOS down to a coarse grid (384/chunk, chunk 2.15-2.8, non-integer, so clumps land off-grid like style 3), then a 256-colour median-cut palette, then unsharp on the grid (clump-edge contrast), then nearest x4 and LANCZOS/BICUBIC back to 384x538, then optional unsharp, a 0.25-0.55 px blur and a saturation of 1.05. It grid-searches those parameters per image and keeps the result closest to the middle of the originals' ranges (`SIR_RANGES`, `_sir_score`). It takes about 1-2 min per image. All 30 land inside every range; table in `review/sir-pixel-check.png`. #167 Scythyst needed a hand-picked palette of 224 colours (chunk 2.45, sharpen 10, gsharp 50, bicubic, blur .33) and sits on the flat/block edges.
