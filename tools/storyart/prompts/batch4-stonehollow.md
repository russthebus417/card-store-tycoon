# Story creatures, batch 4: Stonehollow (Stone)

v1 designs (Dec 2026). Design rule: **most story creatures big, powerful and imposing, with some sleek, agile or mystical ones mixed in that still feel rare and cool (never goofy)**. They should be original fantasy creatures, not real animals with props, and bright and clean like Mosskip.
Stonehollow mix: four heavyweights (Terravast, Razorfan, Ambryx, Sphynox guardian) and one sleek, deadly one (Scythyst).
Finished files: `tools/storyart/ready/167_*` … `171_*`. Review sheet: `tools/storyart/review/batch4-v1.png`.

## Pipeline (same as batches 1-3)

1. **Sprite first** with `GenerateImage`, 1:1, reference `ref/mosskip6x.png`. Use a flat magenta #FF00FF background, or flat green #00FF00 when the creature has violet, pink or magenta parts (Scythyst, Sphynox).
2. **Common** and **SR** at 16:9 with the raw sprite + `ref/p1_6x.png`, `ref/p2_6x.png` (Common) or `ref/p177_6x.png`, `ref/p178_6x.png` (SR). Always end with: "Only this one creature, no other animals, no people, no text, no border. Wide 16:9."
3. Post-process: `python3 tools/storyart/pixelize.py sprite IN OUT --bright B [--flatten N]` and `pixelize.py card IN OUT --bright B`.
4. Import is Claude's job (see `ready/HANDOFF.md`).

The shared sprite and card prefixes are the same as in `batch3-emberfall.md`.

**Overlap check** against the 151 roster, the Stone line especially:
- Already covered: many tortoises and armadillos (#76, 80, 89, 92, 94, 96, Granitortoise), a geode turtle #91, a pangolin #99, a rock cat (Cairncat), a crow #79 and a mummy #85.
- Batches 1-3: Dolmaroth is already the stone-circle guardian, so no monolith or standing stones here.

**Name checks:** none of the names share a stem with the Stone roster (Shale-, Slate-, Geode-, Cairn-, Granit-, Flint-, Talus-, Mesa-, Gem-), with Corallisk (-lisk), with Galecrest (-crest), or with the card-parallel name "Prism".

---

## 1. Scythyst — Stone  (#167, was Quartzvix)  · sleek / deadly

*A crystal blade-mantis spirit of amethyst with pink crystal scythes, a crown of crystal spikes and rainbow prism wings.*
Brainstorm:
- **A (picked):** amethyst blade-mantis spirit.
- B: crystal-tailed fox (the old concept; a real animal with a prop, and fox-shaped like Charfox).
- C: prism-shard gazelle (too close to the deer #43, #49 and #142).

Renamed: no longer a fox ("-vix"). "Prismantis" was dropped because "Prism" is a card parallel in the game.

**Sprite** (green background)
> RARE, sleek and deadly, mystical, not cute, not a normal insect. ORIGINAL fantasy creature: Prismantis [now Scythyst], a crystal blade-mantis spirit. A tall upright body of THICK faceted crystal: lilac-violet amethyst armour with white highlights and a glowing pink-violet crystal core in its chest. Two large raised scythe forearms, each a broad gleaming blade of bright pink-violet crystal. A sharp angular crowned head with a crest of three crystal spikes and two big glowing cyan gem eyes. Two pairs of broad prism wings of translucent pale cyan with bold rainbow facets, spread behind it like a fan. Four sturdy angular crystal legs (thick, not spindly). Poised to strike. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid green #00FF00 background, no shadow, no ground, no text.

(The first draft, a thin pale quartz mantis, was too spindly to read at 72px.)

**Common**
> … It stands poised on a crystal outcrop inside a sunlit amethyst cave, beams of light splitting into rainbows. Only this one creature, no other animals or insects …

**Super Rare**
> … It leaps forward slashing both crystal scythes, leaving two brilliant arcs of rainbow light, shards of crystal flying, in a huge glittering geode cavern with beams of light. Only this one creature …

Post: sprite `--bright 0.2`, cards `--bright 0.3`.

---

## 2. Terravast — Stone / Grove  (#168, was Wishtortle)  · heavyweight / gentle giant

*A colossal long-necked sandstone titan whose back is a terraced hillside with a waterfall, wildflowers and travellers' stone stacks.*
Brainstorm:
- **A (picked):** sauropod-shaped hillside titan.
- B: cairn-carrying tortoise (the old concept; there are about eight tortoises in the roster already).
- C: shrine-carrying stone elk (too close to Stormstag and the deer).

It keeps the old "travellers add a stone for luck" idea through the stone stacks on its back. Renamed: no longer a tortoise, and "Cairn-" is taken by Cairncat and Siroccairn.

**Sprite** (magenta background)
> RARE, POWERFUL, gentle giant, majestic, not cute, not a turtle. ORIGINAL fantasy creature: a colossal long-necked stone titan like a sauropod made of warm sandstone. Huge pillar legs of stacked rounded stone, a long graceful neck and long tail. Its broad back is a terraced green hillside: bright grass terraces, a small cascading waterfall, little pink and yellow wildflowers, and three small stacked stone cairns. Small calm wise head with glowing amber eyes and a short mossy beard. Walking stride. Facing RIGHT …

**Common**
> … It walks slowly through a sunny rocky highland valley with stone cairns along a path, blue sky and soft clouds …

**Super Rare**
> … It stands enormous among misty mountain peaks at golden sunrise, head raised high above the clouds, its back-waterfall glittering, the cairns on its back glowing softly golden, light rays breaking through the clouds. Epic, majestic …

Post: sprite `--bright 0.4`, cards `--bright 0.3`.

---

## 3. Razorfan — Stone  (#169, was Scaleplate)  · heavyweight / menacing

*A six-legged slate basilisk in overlapping armour plates, with glowing teal mineral veins and a huge fan crest of slate blades.*
Brainstorm:
- **A (picked):** six-legged slate basilisk with a blade-fan crest.
- B: rolling slate pangolin (the old concept; pangolin #99 exists).
- C: slate drill-worm (too close to Briarbore's tunnelling drill-horn).

Renamed: "Scaleplate" read as the pangolin. "Shalisk" and "Crestilisk" were dropped because of Shalepup, Corallisk and Galecrest.

**Sprite** (magenta background)
> RARE, POWERFUL, menacing, not cute, not a pangolin, not a turtle. ORIGINAL fantasy creature: a slate basilisk. A long, heavy, SIX-legged reptilian body armoured in big overlapping slate-grey plates (pale blue-grey highlights, dark slate shadows) with bright teal mineral veins between them. A huge fan-shaped crest of sharp slate blades flared up behind its head like a frill. Wedge-shaped armoured head, open jaws, fierce glowing amber eyes. Thick claws, a long tail ending in a slate blade. Low, coiled, ready to strike. Facing RIGHT …

**Common**
> … It crouches on layered slate ledges in a sunlit canyon quarry with scattered broken slate …

**Super Rare**
> … It rears up roaring as its blade crest flares wide and its veins blaze bright teal, the slate cliff around it cracking and shattering into flying shards, teal energy surging through the cracks, dramatic storm light …

Post: sprite `--bright 0.4`, cards `--bright 0.4`.

---

## 4. Ambryx — Stone / Ember  (#170, was Amberscarab)  · heavyweight

*A fossil beast of living amber: a prowling translucent amber body with an ancient skeleton visible inside, obsidian horns and a molten core.*
Brainstorm:
- **A (picked):** amber beast with a fossil skeleton inside.
- B: amber-shelled scarab (the old concept; a bug with a prop, and it would double up Scythyst as a second insect).
- C: amber sabre cat (a real animal, and too close to Waxlynx).

Renamed: no longer a scarab.

**Sprite** (magenta background)
> RARE, POWERFUL, imposing, not cute, not a beetle. ORIGINAL fantasy creature: a fossil beast of living amber. A powerful hunched four-legged body made of glowing translucent golden-orange amber, and clearly visible INSIDE it a pale cream ancient fossil skeleton (ribs, spine, skull). A row of black obsidian horn-spikes down its back, two long curved obsidian horns, heavy obsidian claws. A bright glowing molten-yellow heart inside its chest. Fierce glowing yellow eyes. Prowling, powerful stance. Facing RIGHT …

The model drew the core heart-shaped, so the card prompts say "a round glow, not a heart shape". Use that wording in the sprite prompt next time too.

**Common**
> … It prowls through a warm fossil-filled canyon with ancient bones in the rock walls and pools of glowing amber resin …

**Super Rare**
> … It bursts out of a cracking wall of ancient amber deep underground, golden light blazing from inside its body so its skeleton shows as a dark silhouette, amber shards and sparks flying …

Post: sprite `--bright 0.3`, cards `--bright 0.3`.

---

## 5. Sphynox — Stone / Dusk  (#171, guardian, was Monorune)  · legendary

*Stonehollow's guardian: a winged night-sphinx of sandstone and indigo stone, with a geode hollow full of stars in its chest and an eclipse ring floating above its head.*
Brainstorm:
- **A (picked):** winged night sphinx with a geode chest and an eclipse halo.
- B: living rune monolith (the old concept; too close to Dolmaroth's standing stones and the obelisk golem #48).
- C: hollow-mountain titan with a cave mouth (too close to Terravast in the same batch).

The first draft had a human pharaoh face, so it was redrawn with a stone beast face. Renamed: no longer a monolith. "Sphynox" = sphinx + nox (night).

**Sprite** (green background)
> LEGENDARY guardian, majestic and awe-inspiring, not cute. ORIGINAL fantasy creature: a night sphinx guardian. A great four-legged sphinx body of pale cream sandstone with deep indigo stone plates on its shoulders and legs, two large folded wings of dark slate stone feathers edged in gold. Its chest is an open geode hollow glittering with bright violet and cyan crystals and tiny stars. Above its head floats a dark stone ring like an eclipse with a glowing violet rim. Sitting tall and proud like a temple guardian. Facing RIGHT …
> Redraw: "NO human face … a fierce regal BEAST head: a carved stone feline-draconic mask with a heavy brow, a short strong muzzle with two small fangs, … fierce glowing violet eyes; a short mane of layered indigo stone plates."

**Common**
> … It sits proudly on the steps of an ancient sandstone temple carved into a canyon at dusk, purple sky with first stars …

**Super Rare**
> … It spreads its wings wide on top of a temple at midnight during a total solar eclipse, the eclipse ring above its head blazing violet, its geode chest pouring out a stream of glowing stars, swirling violet energy and runes in the sky. Legendary guardian mood …

Post: sprite `--bright 0.3`, cards `--bright 0.4`.

## Palette pass v1 (Dec 7 2026)

See `palette-v1.md` for the full dominant/accent table and `sprite-style-v2.md` for the sprite spec now used in every sprite prompt. How the recolours were made: GenerateImage with refs `ref/mosskip6x.png` plus the previous raw sprite, using the prompt "Redraw the SAME creature as the second attached image (same design, pose and shapes, facing right) in the chunky bright pixel rendering of the first attached sprite. RECOLOUR: <dominant> … Accents only: <type accent> …". Cards were redrawn with the new raw sprite plus the previous card as refs ("Redraw the second attached image (same layout/scene) but the creature must match the first attached image exactly …"), then `pixelize.py card --bright 0.4`. Sprites were run through `pixelize.py sprite --colors 40` (style v2).
- #167 Scythyst: rose-quartz mantis with gold veins and big gold eyes, side / three-quarter view **facing right**. It was re-rendered from text plus the Mosskip ref (the edit approach kept returning a front view). Sprite `--bright 0.1`. New Common (pale stone backdrop) and SR (rose geode cavern).
- #168 Terravast **redesign**: "Terravast: an ORIGINAL fantasy titan, a walking red-rock MESA. A colossal hulking four-legged beast … layered RUST-RED sandstone strata … broad back a flat-topped terraced plateau with green turf, two small stone hoodoo spires and a thin waterfall … legs massive pillar rock formations … SHORT thick neck, huge heavy blunt head like a carved rock mask with a jutting stone jaw and a crown of jagged stone spires; glowing green eyes and green crack veins … NOT a dinosaur, NOT a turtle, no long neck." Before pixelizing, the raw image's orange was hue-shifted toward red (−7 PIL hue) and darkened (×0.82 value) so it doesn't read like Ambryx's amber. Sprite `--bright 0.2`.
- #169 Razorfan: obsidian (blue-black with glassy violet-grey highlights), teal veins and eyes. Re-rendered from text plus the Mosskip ref for clean big plates. Sprite `--bright 0.4`.
