# Gods & Ancients: design and prompt notes (Dec 9 2026)

The pipeline is identical to the story creatures: GenerateImage, then `pixelize.py`. Raw renders are kept outside the repo in `/workspace/storyart-gods/raw/`. The review mock is `/workspace/storyart-gods/mock2.mjs`, a copy of `/workspace/storyart-sir/mock/mock.mjs` that also renders non-full-art C/SR cards via a `tier` field. The sheet builder is `/workspace/storyart-gods/sheet.py`.

## Checks done
- Names grep-clean in `index.html` and tools: Solenthos, Thalassos, Osseodon, Gnathrok.
- Colours were picked against the 30 story sprites and the roster. Ancients avoid amber/orange so they stay clear of #170 Ambryx (amber fossil skeleton). Thalassos is light aquamarine, not Lumiathan's navy, and it's a legless manta-finned serpent, not a winged sea dragon. Solenthos is a hooved qilin, not a lion (Coronath) or a dragon.
- Types come from `families`: Grove, Ember, Tide, Stone, Gale, Dusk (+ Aurora, which is unique).

## Sprites (`sprite_v3(..., sat=1.18)`, refs `/workspace/storyart-b1/v3test/ref/roster{1,106,41,131}_7x.png`)
Roster sprite prefix from `sprite-style-v3.md`, then:
- **Solenthos:** "...the GOD of fire, mythic and regal, not cute, not a lion, not a dragon: a majestic sun-qilin deity standing tall and proud on four strong legs with black hooves, chest thrust forward, head held high. Smooth lacquered VERMILION-SCARLET body made of a few big smooth plates (no small scales), cream-gold chest, swept-back white-gold horns, fierce glowing golden eye, a short flowing mane and long tail of yellow-white sunfire. PANTHEON SIGNATURE: behind its head a very THICK chunky GOLD HALO RING, a small ring hugging close around the back of the head... six big round gems... a large glowing red gem at the top; plus a gold three-spired circlet crown..."
- **Thalassos:** "...the GOD of the ocean... NOT a dragon: no bat wings, no arms, no legs. A majestic legless sea-serpent sovereign rearing upright in a tall regal S-coil... AQUAMARINE body... pearl-white belly, two broad smooth rounded MANTA-RAY fins... like a royal cape... PANTHEON SIGNATURE: (same halo text, aqua top gem) + circlet."
- **Osseodon:** "ANCIENT prehistoric beast revived from a fossil... heavy low-slung sail-backed reptile... pale SANDSTONE TAN hide... chalky white fossil bone and cracked grey stone armour... tall fan SAIL of bone spines with a deep TEAL membrane veined with glowing turquoise crystal cracks..."
- **Gnathrok:** "ANCIENT armoured predator fish revived from a fossil... hauls itself on thick armoured bony fin-legs... dark GUNMETAL steel-blue fossil armour... bone-white jaw blades... glowing aqua crack seam..." (A strict pure-fish redo came out goofy, with duck-lipped jaws, so I kept the walking-fish version.)

**Lesson:** the first god renders had a thin halo that turned into a dark broken line after the 144×126 downscale. Ask for a "very THICK chunky gold halo ring, small, hugging close behind the head". Text-only prompts (no previous render as a ref) were needed, because the model copies a reference render too closely. With no colours specified, the model gave the six halo gems varied colours, which suits the "six wells" lore.

## Cards (`pixelize.py card --bright 0.2`)
Common refs: `/workspace/storyart-b1/ref/p1_6x.png`, `p2_6x.png`. SR refs: `p177_6x.png`, `p178_6x.png`. Plus the raw sprite. I used the batch3 card prefixes.
- Osseodon C: fossil quarry canyon ledge, with half-excavated bones in the walls. SR: bursting out of a cliff wall, sail blazing, twilight sky.
- Gnathrok C: crawling out of surf onto tide-pool rocks. SR: lunging from a storm wave, armour cracks blazing, glowing ammonite spiral.
- Solenthos SR: crowned on an erupting volcano rim, halo rays. Thalassos SR: rising from a glowing whirlpool before a full moon.

## SIRs (`pixelize.py sir`, refs `print330/329/171` for Ember, `print328/330/327` for Tide)
SIR prompt template from `sir-style.md`, with cool aurora skies (foil). Working composition phrase: "creature large and centred high in the frame, head about 22% down from the top, its WHOLE body ... between 8% and 55-58% of the image height; the entire lower 40-45% of the image is only <mountains/ocean>". The first Solenthos attempt (rearing on a summit) had its hooves at 73% of the height, so I redid it as a leap.

## Round 2 (Dec 9 2026)
- **Gods:** the same sprite prompt, using the halo/crown signature text verbatim, the six-gem halo ("six big round gems of different colours and a large glowing <TYPE> gem at the top"), and Solenthos's raw render as a 4th ref so the halo stays consistent. Aetheros (fuchsia) used a green #00FF00 background. Body plans: Dryanthos (biped elk-monarch), Petranos (marble behemoth), Aetheros (griffin-shaped four-winged sovereign; it rendered as a two-winged griffin), Umbranos (seated winged panther). For the SR/SIR, I added "a faint aurora shimmer of teal and violet" to every sky (the Aurora accent).
- **SIR composition** that worked on the first try for all four: "the creature is large and centred high in the frame, head about 22% down from the top, its WHOLE body ... between 8% and 55-58% of the image height; the entire lower 40-45% ... with no part of the creature."
- **Thalassos fix:** "smooth soft rounded triangles ... NO claws, NO hooks, NO thumbs". For the SIR, "drawn SMALLER and HIGH UP: it fits entirely inside the UPPER HALF ... middle 70% of the width" fixed both the tail overlapping the panel and the fin trim. The first attempt put a reflection of the creature in the water, so I added "no reflection of the creature".
- **Osseodon SR fix:** "stands roaring on a rocky ledge IN FRONT of the shattered cliff, its WHOLE body clearly visible ... nothing in front of it".
- **Ancients:** the docile ones needed "natural proportions, NOT chibi, NOT cartoony, no big cute eyes". Glyptarra's first render was a plain tortoise; "armoured MAMMAL ... short deep mammal head like a small bear or tapir" fixed the head, but the dome still reads somewhat tortoise-like. Volaskink's first render was a flat top-down pose; the kept version has its sails raised (it reads as a small rib-winged glider). Odonyx's smoky wings picked up the magenta background, so I neutralised the interior magenta pixels to smoky grey after `sprite_v3`.
