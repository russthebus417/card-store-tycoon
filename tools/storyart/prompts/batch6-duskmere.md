# Story creatures, batch 6: Duskmere (Dusk)

v1 designs (Dec 2026). Design rule: **most story creatures big, powerful and imposing, with some sleek, agile or mystical ones mixed in that still feel rare and cool (never goofy)**. Original fantasy creatures, not real animals with props; bright and clean like Mosskip even though they are night creatures.
Duskmere mix: two heavyweights (Augurion, Coronath guardian), one sleek hunter (Crescendrake) and two tall mystical ones (Fenwraith, Somnelle).
Finished files: `tools/storyart/ready/177_*` … `181_*`. Review sheet: `tools/storyart/review/batch6-v1.png`.

## Pipeline (same as batches 1-4)

1. **Sprite first** with `GenerateImage`, 1:1, reference `ref/mosskip6x.png` (in `/workspace/storyart-b1/ref/`). Flat magenta #FF00FF background, or flat green #00FF00 when the creature has violet/pink/magenta parts (Somnelle).
2. **Common** and **SR** at 16:9 with the raw sprite + `ref/p1_6x.png`, `ref/p2_6x.png` (Common) or `ref/p177_6x.png`, `ref/p178_6x.png` (SR). Always end with: "Only this one creature, no other animals, no people, no text, no border. Wide 16:9."
3. Post-process: `python3 tools/storyart/pixelize.py sprite IN OUT --bright B` (style v2 default) and `pixelize.py card IN OUT --bright 0.25`.
4. Import is Claude's job (see `ready/HANDOFF.md`).

Shared sprite prefix (Russ/Claude spec v2):
> Chunky pixel-art battle sprite, same rendering as the attached moss-toad sprite: big square pixels (creature about 70 pixels tall, scaled up), solid 1-2 pixel dark outline in darker shades of its own colours (not pure black), smooth cel shading with 3-4 flat tones per colour, light from top-left, LARGE simple shapes, no noise, no speckles, no dithering, very bright saturated clean colours.

Card prefixes are the same as in `batch3-emberfall.md`.

**Colour plan** (each creature its own dominant hue; Dusk shown through accents like stars, moons, glow and gold):

| # | Name | Dominant body colour | Accents |
|---|---|---|---|
| 177 | Crescendrake | silver-moon (white / pale silver-blue) | cobalt star-field wings, cobalt eyes |
| 178 | Fenwraith | midnight teal (willow cloak) | lime-green wisp flames, pale driftwood bone |
| 179 | Augurion | sapphire blue | gold eye markings, gold constellation lines, pale teal chest, silver legs |
| 180 | Somnelle | plum purple | gold crescent moon, aqua eyes and dream-orbs |
| 181 | Coronath | crimson | black obsidian belly and horns, gold flame-fins, black sun with gold corona |

**Overlap check** against the 151 roster (Dusk line #126-150 is mostly purple: moth #127, moon-orb #128, owl #133, crescent eel #137, fawn #142, toad, comet critters), and story creatures 152-171:
- No cat (Cairncat, Lanternkit, Waxlynx), no fox (Charfox), no plain crow/raven (#79), no owl (Hushowl), no lion.
- Sphynox #171 is already the winged night-sphinx with a lion-like face and an eclipse halo, so the eclipse guardian became a serpentine dragon holding a black sun (no mane, no halo, no wings).
- Lumiathan #161 (navy sea dragon with lure) and Oakengale #156 (leaf wind dragon) are the other dragons; Coronath is crimson, land/sky, coiled, with a black sun, so it reads differently.

**Name checks:** no clash or shared stem with the roster (avoided Luna-/Lunar- (Lunarkettle), Selen- (Selenodule), Dream- (Dreamleech), Hush- (Hushowl), -wisp (Ripplewisp, Minnowisp), Drift- (Driftwing), Eclipse- (Eclipseel), -umbra (Penumbra), Noct- (Nocturnewt)), with story renames 152-171, or with Galecrest (-crest).

---

## 1. Crescendrake — Dusk  (#177, was Moonmew)  · sleek / agile

*A slender lunar drake whose whole body arches into a crescent moon, silver hide with smooth crater marks, wings of starry night sky and a crescent-blade tail. It waxes and wanes with the moon: strongest and fastest at full moon.*
Brainstorm:
- **A (picked):** crescent-shaped silver moon drake.
- B: star-speckled moon cat (the old concept; a real animal with a forehead mark, and there are already three cats).
- C: moon-phase serpent with eight orbiting phase-orbs (too close to Sphynox's eclipse ring and Orbitail).

Renamed: no longer a cat ("-mew"). "Crescendrake" = crescent + drake (and a crescendo as the moon fills).

**Sprite** (magenta background, `--bright 0.2`)
> … RARE, sleek, agile and mystical, not cute. ORIGINAL fantasy creature: Crescendrake, a slender lunar drake whose whole body arches into the shape of a crescent moon. Bright SILVER-MOON hide (white highlights, pale silver-blue base, cool grey shadows) with a few large smooth round crater markings. Two swept-back wings whose membranes are deep cobalt-blue night sky with a few big bright white star points. A long tail ending in a sharp silver crescent blade. Narrow elegant horned head with two swept crescent horns and big glowing cobalt-blue eyes. Four lean clawed legs, poised mid-pounce. Facing RIGHT …

**Common**
> … It stands poised on a moonlit rocky ledge with a few pale night flowers, on a soft mottled deep blue backdrop …

**Super Rare**
> … It dives in a fast curving arc across a giant glowing full moon, its body bent into a crescent shape, trailing a bright silver crescent-shaped streak of moonlight, stars and silver sparks, a misty lake reflecting the moon far below. Only this one creature …

---

## 2. Fenwraith — Dusk  (#178, was Wanderglow)  · tall / mystical

*A tall stilt-legged marsh phantom cloaked in teal willow fronds, wearing a driftwood bone mask. Its hollow ribcage is a lantern cage holding the will-o'-wisps of travellers it led astray; it beckons with one wisp on its fingertip.*
Brainstorm:
- **A (picked):** willow-cloaked marsh phantom with a wisp-lantern ribcage.
- B: three-tailed ghost fox (the old concept; a fox, and Charfox exists).
- C: wisp-tailed swamp serpent (too close to the eels and Vespercoil).

Renamed: "Wanderglow" read as cute and the creature is no longer a glowing fox. "Fenwraith" = fen (marsh) + wraith.

**Sprite** (magenta background, `--bright 0.2`)
> … RARE, tall, eerie and mystical, not cute, not a fox, not a human. ORIGINAL fantasy creature: Fenwraith, a tall stilt-legged marsh phantom. Its body is a hooded cloak of long hanging willow fronds in bright MIDNIGHT TEAL (light aqua-teal highlights, teal base, deep teal shadows). Its chest is an open hollow ribcage of pale driftwood bones like a lantern cage, with three bright lime-green will-o'-wisp flames swirling trapped inside. A long beak-like bone mask with two big glowing lime-green eyes under the hood. Very long thin stilt legs of pale driftwood with root toes, long arms with one clawed hand raised beckoning, a single lime wisp floating above its fingertip. Facing RIGHT …

**Common**
> … It stands in misty marsh grass beckoning with one wisp above its fingers, on a soft mottled dark teal backdrop with reeds … (the model made the backdrop green; acceptable)

**Super Rare**
> … It strides across a moonlit swamp at night with arms spread, releasing a swirling trail of dozens of bright lime-green and aqua will-o'-wisp flames that light up twisted willow trees, hanging moss and dark mirror-like water. Only this one creature …

---

## 3. Augurion — Dusk / Gale  (#179, was Omencaw)  · heavyweight / mystical

*A great three-legged augur bird of fate (one leg each for past, present and future). Sapphire plumage, one huge golden watching eye on each wing, gold constellation lines and a glowing third eye; its tail ends in three stars.*
Brainstorm:
- **A (picked):** three-legged augur bird with eye-marked wings.
- B: glossy star-speckled raven (the old concept; a real crow with a forehead mark, crow #79 exists).
- C: four-winged eye-covered seraph bird (tried: too busy, it fell apart at 72px and read front-on).

Renamed: no longer a crow ("-caw"). "Augurion" = augur + the grand "-ion".

**Sprite** (magenta background, `--bright 0.1`). Two drafts were dropped (front-facing four-winged black bird, then a tall many-eyed peacock bird that turned to mush in pixelize); this simpler one survives the downscale.
> Very chunky low-resolution pixel-art battle sprite … creature only about 60 pixels tall … VERY LARGE SIMPLE SHAPES, no individual feather texture … RARE, POWERFUL, mystical, not cute. ORIGINAL fantasy creature: Augurion, an augur bird of fate standing in side three-quarter view facing RIGHT. A stout powerful body of bright SAPPHIRE BLUE with a smooth pale teal chest. ONE pair of big broad wings raised high behind it, each wing a simple solid shape with ONE HUGE golden eye marking and a bold gold zig-zag constellation line along the wing edge. Large head in clear profile: a tall swept crest of three blue plumes, a big hooked silver beak, one large fierce gold eye and a glowing gold diamond third eye on the brow. A long tail of three ribbon feathers ending in three gold stars. THICK strong silver legs with big talons …
(The model gave it three legs; we kept that as the gimmick.)

**Common**
> … It perches proudly on a gnarled dead branch, on a soft mottled dusky violet backdrop with a few faint stars …

**Super Rare**
> … It soars with wings spread wide above an ancient ruined stone tower under a deep starry sky, its third eye and wing eyes blazing gold, glowing gold constellation lines drawn across the sky, stardust trailing from its tail. Only this one creature …

---

## 4. Somnelle — Dusk / Tide  (#180, was Lullajelly)  · mystical / floating

*A great crowned sky-jelly that drifts over sleeping towns. A crescent moon sleeps inside its plum bell, a serene lilac mask hides its face, and its ribbon tentacles shed dream-motes that put whole villages to sleep.*
Brainstorm:
- **A (picked):** crowned dream-jelly with a moon inside the bell.
- B: sleepy-faced ghost jelly (the old concept; too mascot-cute, first draft had big round cartoon eyes).
- C: floating sleep-lantern squid (overlaps Lanternkit and Lunarkettle).

Renamed: "Lullajelly" was cute filler. "Somnelle" = somnus (sleep) + a soft "-elle".

**Sprite** (GREEN background because of the plum/purple body, `--bright 0.2`)
> … RARE, majestic, ancient and mystical, NOT cute, no round cartoon eyes. ORIGINAL fantasy creature: Somnelle, a colossal floating dream-jelly leviathan seen in three-quarter view drifting to the RIGHT, its bell tilted forward. The bell is a tall ornate PLUM-PURPLE dome (pale lilac highlights, rich plum base, deep plum shadows) with a crown of long curved spires on top and a frilled rim, and inside the translucent bell glows a bright pale-gold crescent moon. On the front of the bell a narrow serene face-mask of pale lilac with two narrow half-lidded glowing aqua eyes. Long elegant ribbon tentacles trailing back to the left, plum and bright aqua, tipped with glowing aqua dream-orbs …

**Common**
> … It hovers above a small patch of dark mossy ground with night flowers, on a soft mottled midnight-blue backdrop …

**Super Rare**
> … It drifts huge and serene high above a sleeping village at night, its moon blazing gold, its tentacles scattering tiny round glowing aqua sparkles like gentle snow over the dark rooftops. Only this one creature, no other jellyfish, no small creatures, no faces on the sparkles … (the first SR added a crowd of little jellies, so it was redone with this wording)

---

## 5. Coronath — Dusk / Ember  (#181, guardian, was Coronaleo)  · legendary

*Duskmere's guardian: a colossal crimson serpent-dragon that holds a captive black sun ringed in golden corona fire. When it raises the black sun, day turns to eclipse over the whole mere.*
Brainstorm:
- **A (picked):** crimson eclipse serpent-dragon holding a black sun.
- B: eclipse-maned lion (the old concept; a real lion, and too close to Sphynox's lion face + eclipse halo).
- C: six-winged black-sun moth titan (too close to Wickmoth #127 and Murkmonarch).

Renamed: no longer a lion ("-leo"). "Coronath" keeps the corona and adds a heavy, ancient ending.

**Sprite** (magenta background, `--bright 0.2`)
> … LEGENDARY guardian, colossal, awe-inspiring, not cute, not a lion. ORIGINAL fantasy creature: Coronath, an eclipse dragon. A huge serpentine dragon with bright CRIMSON scales (warm red highlights, crimson base, deep wine-red shadows) and a black obsidian underbelly, coiled in a great loop, holding a floating BLACK SUN orb in its front claws with a blazing ring of golden-orange corona fire around it. A row of tall golden flame-fins down its spine. Powerful horned draconic head, two big swept-back black horns, fierce glowing golden eyes. Regal, rearing pose. Facing RIGHT …

**Common**
> … It is coiled proudly on a dark rock, on a soft mottled deep wine-red and black-purple backdrop …

**Super Rare**
> … It rises roaring above a cliff top, raising its black sun high as a total solar eclipse darkens the sky behind it, the corona blazing gold and orange, golden light rays, stars in the twilight sky, a vast dark lake landscape below. Legendary guardian mood. Only this one creature …
