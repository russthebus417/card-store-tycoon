# Story creatures, batch 5: Galecrest (Gale)

v1 designs (Dec 2026). Design rule: **most story creatures big, powerful and imposing, with some sleek, agile or mystical ones mixed in that still feel rare and cool (never goofy)**. Original fantasy creatures, not real animals with props; bright and clean like Mosskip.
Galecrest mix: two heavyweights (Tempestrum, Cirrobaleen guardian), one regal mid-size (Dandeleon) and two sleek/agile ones (Spindrel, Origash).
Finished files: `tools/storyart/ready/172_*` … `176_*`. Review sheet: `tools/storyart/review/batch5-v1.png`.

## Pipeline (same as batches 1-4)

1. **Sprite first** with `GenerateImage`, 1:1, reference `ref/mosskip6x.png`. Flat magenta #FF00FF background, or flat green #00FF00 when the creature has pink/rose parts (Cirrobaleen).
2. **Common** and **SR** at 16:9 with the raw sprite + `ref/p1_6x.png`, `ref/p2_6x.png` (Common) or `ref/p177_6x.png`, `ref/p178_6x.png` (SR). Always end with: "Only this one creature, no other animals, no people, no text, no border. Wide 16:9."
3. Post-process: `pixelize.py sprite IN OUT --bright B [--flatten N] [--colors N]` and `pixelize.py card IN OUT --bright 0.2`.
4. Import is Claude's job (see `ready/HANDOFF.md`).

Shared sprite prefix (Claude's sprite spec):
> Chunky pixel-art battle sprite, same rendering as the attached moss-toad sprite: clean 16-bit pixel art as if drawn at about 144x126 pixels and scaled up, big crisp square pixels, solid 1-2 pixel dark outline in darker shades of its own colours (not pure black), smooth cel shading with 3-4 flat tones per colour, light from top-left, LARGE simple shapes, no noise, no speckles, no dithering, bright saturated clean colours.

Card prefixes are the same as `batch3-emberfall.md`.

**Overlap check** against the 151 roster, the Gale line especially: kite (Puffkite), cloud kit (Cloudkit), cloud llama (Skyllama), cloud ram (Nimbull), white antlered deer (Hailhart), many birds (Whiffwren, Kestrelace, Jetfeather, Parafinch, Cumulark, Whirligull, Thunderail), a teal wind serpent (Gyreling), a gliding marsupial (Glideroo). So: no stag (Hailhart), no hawk/bird, no flying squirrel (Glideroo), no plain cloud animal. Batches 1-4: Scythyst is the blade-mantis, Lumiathan the sea dragon, Terravast the back-landscape giant.

**Colour plan** (no shared dominant hue within the batch; avoids Duskmere's purples/navies): mint green / pearl silver-white / lemon yellow / cerulean sky blue / dawn rose-peach.

**Name checks:** no shared stem with the Gale roster (Whirl-, Gyre-, Glide-, Cloud-, Puff-, Thunder-, Static-, Zephyr-, Cyclon-), no "-crest" (region name), no "-gale" (Oakengale), no "-wyrm" (Veilwyrm), no clash with batch 1-4 or Duskmere renames (Crescendrake, Fenwraith, Augurion, Somnelle).

---

## 1. Spindrel — Gale  (#172, was Breezenut)  · sleek / agile
*Mint-green ferret-dragon wind spirit whose tail ends in a four-bladed pinwheel rotor; it spins the rotor to hover and whip up mini-tornadoes.*
Palette: dominant mint green + cream belly; accents white wind-swirl markings, glowing sky-blue rotor hub and eyes.
Brainstorm: **A (picked)** pinwheel-tailed wind ferret-dragon. B: flying squirrel (old concept; too close to Glideroo, a real animal). C: boomerang-shaped crescent glider (silhouette too abstract at 72px).
Renamed: no longer a nut/squirrel.

**Sprite** (magenta)
> RARE, sleek and agile, mystical, not cute, not a squirrel. ORIGINAL fantasy creature: Spindrel, a sleek wind-rotor spirit beast. A long lithe ferret-dragon body of bright MINT GREEN with creamy white belly and white wind-swirl markings, four nimble clawed legs. Its tail ends in a big four-bladed PINWHEEL ROTOR of broad mint and white feather-vanes with a glowing sky-blue hub, which spins so it can hover. Two swept-back fin-ears like small wings. A sharp narrow head with big fierce glowing sky-blue eyes and a confident grin. Leaping pose. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no glow, no text.

**Common**
> … It perches alertly on a windswept rocky ledge high in the mountains with a few tufts of grass, on a soft mottled pale sky-blue backdrop with faint wind swirls …

**Super Rare**
> … hovering mid-air on its spinning pinwheel rotor tail which blurs into a glowing ring, body twisting as it whips up a huge spiralling tornado of mint and white wind around it, leaves swirling, high above sunlit cloud tops with mountain peaks and bright light rays …

Post: sprite `--bright 0.15`.

---

## 2. Tempestrum — Gale / Ember  (#173, was Stormstag)  · heavyweight
*A hulking storm titan with a huge gold thunder drum grown into its back; it beats the drum with its gold-knobbed tail and every beat is a thunderclap.*
Palette: dominant pearl silver-white hide + white cloud mane; accents dark storm-slate face mask, gold lightning horns/drum/tail knob, electric-yellow eyes and lightning, orange rune band (Ember).
Brainstorm: **A (picked)** thunder-drum titan. B: lightning-antlered stag (old concept; Hailhart is already a white antlered deer, plus the Ember deer #43/#49). C: storm-cloud bull (Nimbull is already a cloud ram/bull).
Renamed: no longer a stag (tempest + drum).

**Sprite** (magenta; final = 4th try, previous drafts lost the face at 72px)
> Redraw … Tempestrum, RARE, POWERFUL, hulking. Smooth body and legs of bright PEARL-SILVER (white highlight, light silver base, blue-grey shadow), in big simple plates, not fluffy. A compact mane of a few big rounded white cloud puffs only around its neck. Its FACE is a bold dark STORM-SLATE armoured mask (deep blue-grey) so it stands out from the white, with very big glowing electric-yellow eyes and a fierce brow, two big gold zig-zag lightning horns. Its back is one huge round GOLD THUNDER DRUM with a cream drumskin and a glowing orange rune band. Only two or three thick bold yellow lightning zig-zags touching the drum, nothing floating. Tail ending in a round gold drumstick knob. Facing RIGHT …

**Common**
> … It stands on a windswept grassy plateau with tall bent grass, on a soft mottled slate-grey and pale gold backdrop …

**Super Rare**
> … standing on all four legs on a mountain plateau, swinging its gold-knob tail down onto the drum on its own back, a bright shockwave ring of sound bursting from the drum and huge electric-yellow lightning bolts shooting up into dark swirling storm clouds, glowing orange runes blazing, rain and sparks. Exactly one drum, attached to its back …

Post: sprite `--bright 0.05`.

---

## 3. Dandeleon — Gale / Grove  (#174, was Fluffseed)  · regal / mystical
*A flower-spirit beast in lemon-yellow petal armour with a great white seed-clock mane; when it roars, the mane bursts into a storm of seeds on the wind.*
Palette: dominant lemon yellow; accents white seed-puff mane, leaf-green claws/tail blade, emerald eyes (Grove).
Brainstorm: **A (picked)** dandelion-spirit "dande-lion" beast. B: dandelion-tailed bunny (old concept; mascot-cute and close to Pollenpuff). C: seed-sail moth (too close to the Gale/Dusk moths).
Renamed: no longer a fluffy bunny. (The first draft was a realistic lion with a halo of seeds; redrawn as a stylised petal-armoured beast.)

**Sprite** (magenta)
> RARE, regal and mystical, powerful, not cute, NOT a realistic lion, no realistic fur, no human-like face. ORIGINAL fantasy creature: Dandeleon, a flower-spirit beast of the wind meadows. A sleek, stylised feline-dragon body built from big smooth overlapping LEMON-YELLOW petal plates like armour (pale yellow highlights, warm golden shadows), slender strong legs with leaf-shaped green claws, a long tail ending in a serrated green dandelion-leaf blade. Its head is a narrow angular flower-mask with a short muzzle, two long swept-back petal horns, and big fierce glowing emerald-green eyes. Around its neck and shoulders a huge round puffball mane of pure WHITE seed parachutes, simple clean shapes, with three seeds drifting away. Confident prowling stance. Facing RIGHT …

**Common**
> … It stands proudly in short meadow grass with a few dandelions, on a soft mottled pale mint-green backdrop with a few drifting seeds …

**Super Rare**
> … leaping forward with a mighty roar while a swirling glowing gust of tiny white dandelion SEED FLUFFS (small white star-shaped wisps with thin stems, NOT parachutes, NOT balloons) streams off its mane in a spiral, over a golden summer meadow full of yellow wildflowers, warm sunlight and light rays …

Post: sprite `--bright 0.15`.

---

## 4. Origash — Gale  (#175, was Shearhawk)  · sleek / deadly
*A wind spirit that folded itself out of sky paper: a raptor-dragon of crisp cerulean origami planes whose crease edges cut like razors.*
Palette: dominant cerulean sky blue; accents white inner folds, glowing white-cyan eyes and cut-lines, silver claws.
Brainstorm: **A (picked)** origami paper raptor-dragon. B: blade-feathered hawk (old concept; the Gale roster has many birds). C: weathervane-winged wyvern (tried; spinning-blade gimmick doubled Spindrel's rotor and read as an anchor). A plain blue wind dragon was also tried and was too generic.
Renamed: no longer a hawk (origami + gash).

**Sprite** (magenta)
> RARE, sleek and deadly, fast, not cute, NOT a bird, not a normal dragon. ORIGINAL fantasy creature: Origash, a wind spirit that folded itself out of sky paper. A sleek four-legged raptor-dragon built entirely from big crisp FOLDED ORIGAMI planes of bright CERULEAN SKY BLUE paper with white inner folds, sharp angular facets with razor-sharp crease edges. Two huge angular folded wings like paper blades swept back, a long tail of folded segments ending in a sharp paper arrowhead, pointed folded claws. A sharp angular folded head with a long swept-back crest and big fierce glowing white-cyan eyes, glowing cyan wind lines along the folds. Crouched, ready to pounce. Facing RIGHT …

**Common**
> … It crouches on a weathered stone pillar top on a high windy ridge, on a soft mottled cool sky-blue backdrop …

**Super Rare**
> … diving at high speed with paper-blade wings swept back, slicing through the air and leaving glowing cyan cut-lines, cut paper shards and leaves flying, through a canyon of floating sky islands with waterfalls, bright sky, clouds far below …

Post: sprite `--bright 0.15`.

---

## 5. Cirrobaleen — Gale / Tide  (#176)  · LEGENDARY guardian
*Galecrest's guardian: a colossal dawn-rose sky whale with gold filigree, a billowing cloud mantle crowned with gold spires, and a living ribbon of aqua water spiralling around it.*
Palette: dominant dawn rose-peach + cream belly; accents gold filigree/spires, white cloud mantle and sail fins, glowing aqua water ribbon and eye (Tide).
Brainstorm: **A (picked)** dawn-rose sky leviathan with cloud mantle. B: white cloud whale (old concept; too close to Cloudkit/Skyllama/Nimbull cloud bodies, and white is used by Tempestrum). C: rose sky serpent-dragon (tried; read as a Lumiathan/Gyreling-style dragon, lost the whale).
Name kept (still a sky whale; cirrus + baleen). The first draft had angel wings and a halo, which looked stuck on, so they were replaced by the cloud mantle and sail fins.

**Sprite** (green background; redraw of draft 1)
> Redraw the sky whale … REMOVE the feathered angel wings and REMOVE the halo. Cirrobaleen: a huge stylised whale-leviathan of warm DAWN ROSE-PEACH colour (coral-pink highlights, deep rose shadows) with a cream grooved belly and bold gold filigree markings. On its back rises a great billowing crown-like MANTLE OF WHITE CLOUD with a few gold spires poking through it, streaming backward. Two very long sail-like pectoral fins of translucent white with gold ribs, spread wide. A glowing aqua-teal ribbon of water spirals from its blowhole around its body to its tail flukes. Wise ancient head, glowing aqua eye, long white whisker-barbels under its jaw. Gliding upward powerfully. Facing RIGHT …

**Common**
> … It floats majestically low over a grassy hilltop, on a soft mottled powder-blue and peach backdrop …

**Super Rare**
> … breaching upward out of a vast sea of clouds at sunset, trailing mist, the aqua water ribbon spiralling into a glowing rainbow arc, gold markings shining, huge golden-pink sky with sky islands in the distance and light rays. Epic legendary guardian mood … no birds …

Post: sprite `--bright 0.25 --flatten 7 --colors 32`.
