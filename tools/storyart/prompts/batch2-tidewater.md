# Story creatures, batch 2: Tidewater (Tide)

v1 designs (Dec 2026). Standard: **rare, powerful creatures**: majestic, imposing, original (not real animals with things stuck on), bright and clean like Mosskip. Finished files: `tools/storyart/ready/157_*` … `161_*`. Review sheet: `tools/storyart/review/batch2-v1.png`; Surgemare/Lumiathan fixes in `review/fixes-v1.png`.

## Pipeline (same as batch 1)

1. **Sprite first** with `GenerateImage`, 1:1, reference `ref/mosskip6x.png` (Mosskip sprite at 6x on magenta). Background flat magenta #FF00FF, or flat green #00FF00 when the creature has pink/magenta parts (the cut samples the corners).
2. **Common** and **SR** at 16:9 with the raw sprite + `ref/p1_6x.png`, `ref/p2_6x.png` (Common) or `ref/p177_6x.png`, `ref/p178_6x.png` (SR). Always say "Only this one creature, no other animals".
3. Post-process: `python3 tools/storyart/pixelize.py sprite IN OUT --bright 0.3..0.6` and `pixelize.py card IN OUT --bright 0.3` (`--bright` lifts darks and saturation toward Mosskip's look; greys stay grey).
4. Then `import_art.py <Name> --raw --sprite … --common … --sr …` (done by Claude, see `ready/HANDOFF.md`).

Shared sprite prefix (paste before each sprite prompt):
> Chunky pixel-art battle sprite, same rendering as the attached moss-toad sprite: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, bold bright cel shading with LARGE simple shapes, very bright saturated clean colours and even bright lighting like the reference, minimal fine texture. RARE, POWERFUL, majestic creature, not cute.

Shared card prefixes:
> **Common:** Trading-card illustration in the exact chunky pixel-art style of the attached card art references (big visible square pixels, bold bright cel shading, rich saturated colours, painterly pixel background). Subject: the creature from the attached sprite, …
> **SR:** Special-rare trading-card illustration in the exact chunky pixel-art style of the attached SR card art references (big visible square pixels, bold cel shading, dramatic glowing effects, vivid colours). Subject: the creature from the attached sprite, …
> End both with: "Creature large, centred. Only this one creature, no other animals, no people, no text, no border. Wide 16:9."

---

## 1. Pearlward — Tide  (#157, was Pearlpaddle)

*A regal pearl-white tide guardian whose scallop-shell breastplate cradles a glowing pearl.*
Brainstorm: **A (picked)** pearl-armoured guardian beast · B giant pearl-oyster titan (too close to Rainclam #59 / clam #74) · C pearl-scaled manta (too close to Shellmanta). Name: "Nacreward" was dropped because it echoes Velnacre.

**Sprite** (green #00FF00 background because of the pink fins)
> ORIGINAL fantasy creature, NOT a dragon (no wings): Pearlward, a sleek four-legged tide guardian with smooth pearl-white hide shaded pale pink and aqua, a long elegant neck and a narrow proud head with a tall fan-shaped fin crest like a crown and long trailing fin-ears. Big smooth iridescent nacre shell plates armour its shoulders and haunches, and its chest is a half-open scallop-shell breastplate cradling a big glowing white pearl. A long tail ending in a broad fan fin, bold saturated aqua with rose tips. Webbed paws with pale claws. Fierce glowing aqua eyes, standing tall and regal. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid pure GREEN #00FF00 background, no shadow, no ground, no text.

**Common**
> … Pearlward … It stands tall and proud on a wet rocky shore with shells and sea foam, bright turquoise sea and soft blue sky behind.

**Super Rare**
> … Pearlward … It rears up on a rock in a sparkling turquoise lagoon at golden hour, its breastplate open and the great pearl blazing with white-gold light, a dome of shimmering water rising around it, sun glitter on the waves, coral below the clear water.

Post: sprite `--bright 0.3`, cards `--bright 0.3`. 32 green spill pixels were cleaned out of the sprite afterwards.

---

## 2. Beaconclaw — Tide / Ember  (#158, name kept)

*A hulking walking sea fortress with molten-glowing pincers and a blazing lighthouse rising from its back.*
Brainstorm: **A (picked)** lighthouse sea fortress · B lantern-lure anglerfish leviathan (too close to Glowtail / Lanternkit and Lumiathan's lure) · C basalt tide golem with an ember core (too close to golem #8 and Dolmaroth).

**Sprite** (magenta background)
> ORIGINAL fantasy creature, not a real animal: Beaconclaw, a hulking walking sea fortress. A heavy armoured body of bright orange-red carapace and pale barnacled stone, on four thick armoured legs, with two massive pincer arms whose tips glow molten orange-gold. Rising from its back is a sturdy white-and-red striped lighthouse tower, its crystal lamp blazing bright golden fire. Short armoured head with fierce glowing golden eyes and a heavy brow. Confident, braced stance. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.

**Common**
> … Beaconclaw … It stands braced on wet sand and black rocks at dusk, waves behind, warm lamp glow on the spray.

**Super Rare**
> … Beaconclaw … It stands on a jagged rock in a raging night storm, pincers raised and glowing like lava, its lighthouse lamp blazing a huge golden beam through rain and crashing waves, lightning behind. (no ships)

Post: sprite `--bright 0.3`, cards `--bright 0.3`.

---

## 3. Surgemare — Tide / Gale  (#159, was Foamare)  — **fix v1 redesign**

*A lean storm-surf predator shaped like a breaking wave: a huge curling white crest hoods its head and lightning crackles from its fin-horns.*
Fix v1 brainstorm (the v1 winged-steed read as a generic winged unicorn): **A (picked)** wave-shaped storm-surf predator, low and lunging, crest of solid surf over its head, lightning fin-horns, webbed fin-paws, wave-fin whip tail · B a storm-surf ray-serpent riding the wind (too close to Lumiathan's fins and Veilwyrm) · C a thunderhead sea-hound with a cloud mane (too close to the wolf #39 / Ember canines). No horse body, no wings, no horn. The noisy white water at the legs is gone: solid fin-paws, no spray or droplets.

**Sprite** (magenta background, shared sprite prefix with "not a horse, not a unicorn")
> RARE, POWERFUL, original creature, not a horse, not a unicorn. Surgemare, a storm-surf beast: a lean, sleek, four-legged predator built like a cresting wave. Its long body of glossy bright ocean-blue arcs forward like a breaking wave, with a huge curling white crest of solid surf sweeping from its back over its head like a hood. Long narrow head with a pale aqua beak-like snout and fierce glowing yellow storm eyes, two swept-back lightning-shaped fin-horns crackling pale yellow. Long legs with broad webbed fin-paws, clean solid shapes (no spray, no droplets). A long whip tail ending in a curled wave fin. Low, lunging, fast pose. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no splashes, no text.

**Common**
> … Surgemare … It prowls low along a wet rocky shore with breaking surf behind, bright blue sky. Only this one creature …

**Super Rare**
> … Surgemare … It sprints along the inside of a giant curling tube wave during a thunderstorm, lightning crackling from its horns into the spray, dark storm clouds and a bright break of light ahead. Only this one creature, no other animals, no birds …

Post: sprite `--bright 0.3`, cards `--bright 0.3`.

---

## 4. Conchorus — Tide  (#160, was Tidecroon)

*A massive tide-caller beast with spiral conch horns whose song-crystal throat calls the tide in.*
Brainstorm: **A (picked)** conch-horned tide-caller · B siren whale (too close to Siltwhale #60 / Cirrobaleen) · C singing tidal turtle titan (too close to turtle #70 / Wishtortle). Renamed because "Tidecroon" was the cute seal-pup concept.

**Sprite** (magenta background)
> ORIGINAL fantasy creature: Conchorus, a massive muscular four-legged tide-caller beast with a broad armoured silver-blue body, heavy shoulders and a pale cream plated belly. Two huge spiral conch-shell horns (cream with coral-pink inner whorls) curl from its head. A deep chest with a glowing aqua song-crystal set in its throat that sends out rings of sound. Strong jaw with two ivory tusks, roaring with its head raised. A ridge of sharp teal fins along its spine, a powerful fin-tipped tail, thick legs with fin spurs and pale claws. Menacing and grand, not goofy. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.

**Common**
> … Conchorus … It stands on a broad tide-pool rock shelf at low tide, bright morning sea and sky behind.

**Super Rare**
> … Conchorus … It roars a song from a sea cliff at sunrise, glowing aqua rings of sound rolling out over the sea, and the whole tide rising in a towering wall of water answering its call, pink and gold sky.

Post: sprite `--bright 0.6` (stray sound-ring specks removed afterwards), cards `--bright 0.3`.

---

## 5. Lumiathan — Tide / Dusk  (#161, guardian, name kept)  — **fix v1**

*Tidewater's ancient guardian: a winged abyssal sea dragon covered in blazing bioluminescent spots, hunting with a living anglerfish lure.*
Brainstorm: **A (picked)** abyssal sea dragon with fin-wings · B kraken (too close to Kelpurchin #53) · C plain sea serpent (too close to eel #73, Veilwyrm and Oakengale's serpent).

**Fix v1:** the lure read as a hanging lamp (round bulb + cap). It is now an organic esca: the brow stalk is the same navy spotted skin and swells into a glowing teardrop of living flesh with two small orange fin-frills. The SR now has the whirlpool filling the lower half.

**Sprite** (magenta background): redraw of the v1 sprite (`ref` = v1 sprite) with:
> Change ONLY the lure: delete the hanging bulb entirely. Instead, a long flexible fleshy stalk grows from its brow (same navy skin with cyan spots) and its tip swells smoothly into a glowing teardrop-shaped organ of the same living flesh, translucent glowing gold-cyan inside, with two small fleshy fin-frills on it, the skin continuous from stalk to tip like a deep-sea anglerfish esca. No cap, no ring, no metal, no glass, no light bulb shape, no tentacles hanging below.
(Base design: deep navy scales, long fanged angular head, crown of glowing cyan fin-frills, S-curve neck and tail, torn teal fin-wings, cyan underbelly and spots, golden eyes, no purple.)

**Common**
> … Lumiathan … and an organic anglerfish-style lure: a fleshy stalk from its brow ending in a glowing teardrop of living flesh with small orange fin-frills (no lamp, no bulb, no metal). It stands coiled on dark sea rocks in glowing turquoise shallows at twilight. Only this one creature …

**Super Rare**
> … Lumiathan … fin-wings spread wide, every bioluminescent spot blazing cyan, organic lure … It rises out of the centre of a HUGE glowing cyan whirlpool spiralling in the dark ocean below it, the spiral of glowing water clearly visible filling the lower half of the image, under a huge full moon. Epic legendary mood. Only this one creature …

Post: sprite `--bright 0.6`, cards `--bright 0.3`.

## Palette pass v1 (Dec 7 2026)

See `palette-v1.md` for the full dominant/accent table and `sprite-style-v2.md` for the sprite spec now used in every sprite prompt. How the recolours were made: GenerateImage with refs `ref/mosskip6x.png` plus the previous raw sprite, using the prompt "Redraw the SAME creature as the second attached image (same design, pose and shapes, facing right) in the chunky bright pixel rendering of the first attached sprite. RECOLOUR: <dominant> … Accents only: <type accent> …". Cards were redrawn with the new raw sprite plus the previous card as refs ("Redraw the second attached image (same layout/scene) but the creature must match the first attached image exactly …"), then `pixelize.py card --bright 0.4`. Sprites were run through `pixelize.py sprite --colors 40` (style v2).
- #158 Beaconclaw: coral carapace with cream barnacle plates; the lighthouse is white with sea-green stripes and a gold lamp. It is still front-facing (it was in the original design too). Sprite `--bright 0.25`.
- #159 Surgemare: burnished gold body, white surf crest, aqua webbing, lightning fin-horns. The SR prompt says "runs on the water itself; no surfboard" because the first SR tries invented a board. Sprite `--bright 0.2`.
- #160 Conchorus: deep sea-green body, cream/coral conch horns, aqua throat crystal. Sprite `--bright 0.2`.
