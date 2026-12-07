# Story creatures, batch 3: Emberfall (Ember)

v1 designs (Dec 2026). Design rule: **most story creatures big, powerful and imposing, with some smaller, sleek, agile or mystical ones mixed in that still feel rare and cool (never goofy)**. Original fantasy creatures, not real animals with things stuck on, bright and clean like Mosskip.
Emberfall mix: two heavyweights (Forgemaw, Glazarch guardian), one menacing mid-size spirit (Ashgeist), two sleek/mystical (Tallowyn, Scorchswift).
Finished files: `tools/storyart/ready/162_*` … `166_*`. Review sheet: `tools/storyart/review/batch3-v1.png`; #163-166 fixes in `review/fixes-v2.png`.

## Pipeline (same as batches 1-2)

1. **Sprite first** with `GenerateImage`, 1:1, reference `ref/mosskip6x.png`. Background flat magenta #FF00FF, or flat cyan #00FFFF when the creature is mostly orange/red/gold flame (keeps the fire edges off the key).
2. **Common** and **SR** at 16:9 with the raw sprite + `ref/p1_6x.png`, `ref/p2_6x.png` (Common) or `ref/p177_6x.png`, `ref/p178_6x.png` (SR). Always end "Only this one creature, no other animals, no people, no text, no border. Wide 16:9."
3. Post-process: `python3 tools/storyart/pixelize.py sprite IN OUT --bright B [--flatten N]` and `pixelize.py card IN OUT --bright B`. `--flatten` (new, default 5) is the median size used to flatten fine texture before sampling; 7 suits busy plates/scales/seams, 3 keeps thin glowing runes.
4. Import is Claude's job (see `ready/HANDOFF.md`).

Shared sprite prefix:
> Chunky pixel-art battle sprite, same rendering as the attached moss-toad sprite: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, bold bright cel shading with LARGE simple shapes, very bright saturated clean colours, minimal fine texture.

Shared card prefixes:
> **Common:** Trading-card illustration in the exact chunky pixel-art style of the attached card art references (big visible square pixels, bold bright cel shading, rich saturated colours, painterly pixel background). Subject: the creature from the attached sprite, …
> **SR:** Special-rare trading-card illustration in the exact chunky pixel-art style of the attached SR card art references (big visible square pixels, bold cel shading, dramatic glowing effects, vivid colours). Subject: the creature from the attached sprite, …

Overlap check done against the 151 roster (Ember line #26-50: bomb/rock critters, salamander-lizards #47, fire deer #43/#49, ember owl #40, manta-bat #44, mammoth #35, obelisk golem #48, wolf #39), batch 1 (Mossgate) and batch 2 (Tidewater). Name checks: no clash or shared stem with the roster or batches 1-2 (avoided -wisp, -wyrm, Cinder-/Sinder-, Pyre-, Kiln-, Flare-, -quill, -kite).

---

## 1. Tallowyn — Ember  (#162, was Candlemander)  · sleek / mystical

*A slender serpent spirit of living candle wax that floats through shrines, crowned with five ever-burning wicks.*
Brainstorm: **A (picked)** floating wax-serpent with a candle-wick crown · B salamander with a candle tail (the old concept; too close to the lizards #47 and too "animal + prop") · C lantern moth (too close to Wickmoth). Renamed: no longer a salamander.

**Sprite** (cyan background)
> RARE, mystical, sleek, elegant creature, not cute. ORIGINAL fantasy creature: Tallowyn, a slender floating serpent spirit made of glowing candle wax. Smooth creamy ivory wax body with warm amber translucent glow, coiling gracefully in the air in an S-shape, with drips of wax hanging from its underside. A crown of five tall lit candle wicks with bright orange-gold flames rises from its narrow elegant head like a crown of horns. Long flowing fins like wax ribbons, a tail that ends in a flame. Calm, fierce, glowing golden eyes. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid CYAN #00FFFF background, no shadow, no ground, no text.

**Common**
> … Tallowyn … It floats serenely in a warm candlelit stone shrine with many candles and soft golden light. Creature large, centred, whole body visible. Only this one creature …

**Super Rare**
> … Tallowyn … It spirals upward through a dark cathedral-like cavern, its crown flames flaring tall and bright, a swirling ribbon of golden flame and floating sparks trailing behind it, hundreds of tiny candle lights below. Mystical, majestic mood. Only this one creature …

Post: sprite `--bright 0.3` (then ~180 cyan-spill green pixels swapped for the nearest non-green neighbour), cards `--bright 0.3`.

---

## 2. Forgemaw — Ember / Stone  (#163, was Forgebear)  · heavyweight

*A hulking knuckle-walking forge titan with hammer fists, an anvil jaw and a furnace for a mouth.*
Brainstorm: **A (picked)** knuckle-walking forge titan, armoured in copper and bronze, chimneys on its back · B anvil-backed bear (the old concept; a real animal with a prop) · C molten-plated forge beetle (too close to the scarab/bomb critters). Bipedal knuckle-walker on purpose so it doesn't repeat the batch's quadrupeds. Renamed: no longer a bear.

**Sprite** (magenta background; redrawn once brighter from the first draft)
> RARE, POWERFUL, massive and imposing, not cute, not a bear. ORIGINAL fantasy creature: Forgemaw, a hulking knuckle-walking forge titan. Huge shoulders and enormous forearms ending in fists shaped like blacksmith hammers … head low and heavy with a jaw shaped like an anvil and a glowing furnace mouth. Two short stone chimneys on its back puff small clean flames. Short thick hind legs. Fierce glowing yellow eyes. Facing RIGHT …
> Brightening redraw: "armour plates of bright polished copper and warm bronze with pale gold highlights, dark iron only on the hammer heads and joints, ONLY a few thick glowing molten orange seams (chest core, jaw, hammer faces) … BIG smooth plates, no texture noise."

**Common**
> … Forgemaw … It stands in a warm-lit stone forge hall with anvils, glowing coals and hanging chains. Only this one creature …

**Super Rare**
> … Forgemaw … It slams both hammer fists onto a cracked volcanic ground, a shockwave of molten sparks and lava bursting outward, its furnace mouth roaring with fire, erupting volcano behind. Only this one creature …

Post: sprite `--bright 0.4 --flatten 7`, cards `--bright 0.5`.


**Fix v2 (final, replaces everything above for this creature).** The v1 copper hulk read too much like Beaconclaw (orange armoured hulk), so the body plan and palette changed. Forgemaw is now a **huge, low, four-legged forge beast** in dark gunmetal iron with bronze trim. Its back is a ribbed blast-furnace grille with one molten core, it has an anvil-shaped head with a furnace mouth, and its tail ends in a bronze forge hammer. Glow appears only on the core, the mouth and the eyes.
> Sprite: "RARE, POWERFUL, massive, not cute, not a bear, not a crab, not a robot. … a huge low four-legged forge beast. Long heavy body of dark gunmetal iron plates (pale steel-blue highlights, dark navy-iron shadows) with warm bronze trim. Its hunched back is an open blast furnace: a ribbed iron grille with ONE big bright glowing molten-yellow core showing through. Heavy head shaped like a blacksmith's anvil with a wide jaw, a glowing orange mouth and small fierce yellow eyes. Thick bowed legs with bronze claws. A long tail ending in a heavy bronze forge-hammer head. Only a few clean glow spots … Low, braced, menacing stance." (magenta)
> Common: "… stands in a big old blacksmith forge hall with stone furnaces, big iron anvils, hanging chains and buckets of glowing coals … No symbols, no crosses, no signs." (the first try put glowing crosses in the walls)
> SR: "… roars a blast of white-hot fire from its furnace mouth while its back furnace erupts with sparks, its hammer tail raised to strike, standing on cracked ground glowing with molten metal …"
Post: sprite `--bright 0.5`, cards `--bright 0.5`.

---

## 3. Scorchswift — Ember / Gale  (#164, was Phoenip)  · sleek / agile

*A slender phoenix swift built for speed, with crescent flame wings, an ash mask and two blazing streamer tails.*
Brainstorm: **A (picked)** sleek phoenix swift / dive-bomber · B fluffy phoenix chick (the old concept; too cute) · C flame-feathered sky serpent (too close to Tallowyn and Veilwyrm). Distinct from the ember owl #40 (round, perched) by its long crescent wings and streamers. Renamed: "Phoenip" read as a chick.

**Sprite** (cyan background)
> RARE, sleek, agile, fast creature, not cute, not a chick. Mythical fire bird: Scorchswift, a slender phoenix swift built for speed, with long sharp crescent wings of bright orange and gold flame-feathers swept back, a narrow sleek body of crimson feathers, a dark charcoal ash mask around fierce glowing white-gold eyes, a short hooked gold beak, and two very long streamer tail feathers ending in flames. Diving pose, wings swept. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid CYAN #00FFFF background, no shadow, no ground, no text.

**Common**
> … Scorchswift … It perches proudly on a jagged rock spire above a warm orange sunset sky over volcanic hills. Only this one creature, no other birds or animals …

**Super Rare**
> … Scorchswift … It dives at blazing speed through a canyon of volcanic rock, leaving a long blazing trail of fire across the sky and bursting through a ring of its own flame, embers swirling. Only this one creature, no other birds or animals …

Post: sprite `--bright 0.3`, cards `--bright 0.3`.


**Fix v2 (final, replaces everything above for this creature).** The v1 bird read as a classic phoenix, so it was redesigned as a **comet-dart raptor**: a compact crimson streamlined body with a cream-gold underside, a big glossy black obsidian arrowhead crest trimmed in gold, **four blade-shaped flame wings like a dragonfly**, small gold talons and a comet tail of fire. It has no feathers.
> Sprite: "RARE, sleek, agile, fierce creature, NOT a phoenix, not a normal bird. … a comet-dart raptor. A compact, muscular, streamlined crimson body that fills the middle of the image, with a cream-gold underside. Its head is covered by a large glossy black obsidian arrowhead helm trimmed in gold, with one fierce glowing white-gold eye. FOUR broad blade-shaped wings, two upper and two lower like a dragonfly, each a solid blade of bright yellow-orange flame with a white-hot edge … A thick comet tail of fire … One connected silhouette, no loose flame bits." (cyan). The first try had a tiny body under huge wings and didn't read at 72px.
> Common: "… hovers above a jagged volcanic ridge in a bright warm sunset sky, wings blurred with heat."
> SR: "… streaks across a dark twilight sky like a comet, a long blazing trail of fire curving behind it across the whole image, sparks and heat shimmer, volcanic peaks far below."
Post: sprite `--bright 0.3`, cards `--bright 0.3`.

---

## 4. Ashgeist — Ember / Dusk  (#165, was Sizzleflap)  · menacing / mystical

*A floating volcanic spirit with an obsidian mask and molten claws, its body a tail of smoke and embers.*
Brainstorm: **A (picked)** legless ash spirit-beast with obsidian mask · B ember-winged volcano bat (the old concept; too close to the manta-bat #44) · C smoke-tailed shadow lynx (too close to Waxlynx and the wolf #39). Renamed: "Sizzleflap" was the bat.

**Sprite** (cyan background; redrawn once with simpler smoke)
> RARE, mystical and menacing, not cute. ORIGINAL fantasy creature: Ashgeist, a floating volcanic spirit-beast. A hunched, powerful upper body … broad shoulders and two long arms ending in sharp glowing molten claws. Its face is a smooth polished black obsidian mask with two curving horns and fierce glowing orange eyes. No legs: its lower body tapers into a swirling tail of dark smoke and bright embers …
> Simplify redraw: "The smoke body is drawn as a few big smooth solid rounded lobes in slate grey with light grey highlights and dark plum shadows (no wispy noise). Bright glowing molten orange only on its claws, a glowing ember core in its chest and the eyes."

**Common**
> … Ashgeist … It hovers menacingly at the mouth of a glowing lava cave, warm orange light from below. Only this one creature …

**Super Rare**
> … Ashgeist … It rises out of a towering ash cloud above an erupting volcano at night, arms spread, its eyes and claws blazing, a vortex of embers and lightning in the ash swirling around it. Only this one creature …

Post: sprite `--bright 0.6 --flatten 7`, cards `--bright 0.5`.


**Fix v2 (sprite only; cards unchanged).** The design is the same, but the sprite is redrawn **on magenta** (the cyan background was tinting the smoke blue). It has a warm charcoal body with light warm-grey rim highlights, brown-black shadows, a thick outline, big shapes, and brighter yellow-orange claws, chest core, eyes and embers.
> "Redraw the SAME creature … much more READABLE: thick near-black outline around the whole silhouette, a few BIG smooth shapes, strong contrast. Recolour: smoke body in warm charcoal grey with clear light warm-grey rim highlights along the top edges and dark warm brown-black shadows (NO blue, no purple) …"
Post: sprite `--bright 0.6 --flatten 7`.

---

## 5. Glazarch — Ember  (#166, guardian, was Glazaries)  · heavyweight / legendary

*Emberfall's guardian: a kiln qilin of glazed cobalt-and-celadon porcelain with molten-gold seams, a fire mane and gold antlers.*
Brainstorm: **A (picked)** kiln qilin, four-legged and regal · B kiln-horned ram titan (the old concept; too close to Talusram and Brimhorn) · C armoured bipedal kiln dragon (a first draft came out this way; read as a mecha and doubled up Forgemaw's biped). Renamed: no longer a ram ("-aries"); "Glaz-arch" = glaze + monarch.

**Sprite** (magenta background)
> LEGENDARY guardian, majestic and regal. ORIGINAL fantasy creature inspired by a qilin, standing on ALL FOUR LEGS like a great hoofed beast (not bipedal, not a robot, not armour): Glazarch, a kiln qilin. A graceful powerful four-legged body covered in glossy glazed porcelain scales of cobalt blue and celadon green, with bright gold kintsugi seams glowing molten orange. A flowing mane and tail of bright orange-gold fire. A regal head with a single pair of tall gold-glazed antler-horns and a short beard of flame. A small glowing round firebox window in its chest. Slender strong legs with gold hooves. Proud stance, head high, fierce glowing orange eyes. Facing RIGHT, three-quarter side view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.

**Common**
> … Glazarch … It stands proudly on a terrace of an ancient pottery town with glowing kilns and stacks of glazed pots, warm evening light. Only this one creature …

**Super Rare**
> … Glazarch … It rears up on its hind legs on a mountaintop of glowing kilns, its fire mane flaring into a huge halo of flame, molten gold light pouring from its seams, sparks and swirling heat. Legendary guardian mood. Only this one creature …

Post: sprite `--bright 0.7 --flatten 7 --colors 56`, cards `--bright 0.3`.


**Fix v2 (sprite only; cards unchanged).** The design is the same, but the sprite is redrawn with a **smooth glossy porcelain hide**: no scale lattice and no gold lines across the body. Gold appears only on the antlers, hooves, collar band and firebox rim. It is now on **green** #00FF00, so no magenta fringe is left between the legs, and the red hoof pixels are gone. (Patching the old sprite one pixel at a time didn't work, because the gold lattice was being picked up as glow.)
Post: sprite `--bright 0.3`.

## Palette pass v1 (Dec 7 2026)

See `palette-v1.md` for the full dominant/accent table and `sprite-style-v2.md` for the sprite spec now used in every sprite prompt. How the recolours were made: GenerateImage with refs `ref/mosskip6x.png` plus the previous raw sprite, using the prompt "Redraw the SAME creature as the second attached image (same design, pose and shapes, facing right) in the chunky bright pixel rendering of the first attached sprite. RECOLOUR: <dominant> … Accents only: <type accent> …". Cards were redrawn with the new raw sprite plus the previous card as refs ("Redraw the second attached image (same layout/scene) but the creature must match the first attached image exactly …"), then `pixelize.py card --bright 0.4`. Sprites were run through `pixelize.py sprite --colors 40` (style v2).
- #163 Forgemaw: same `fix2/forgemaw_sprite.jpg` re-run through style v2 (`--bright 0.4 --colors 40`). Cards unchanged.
- #165 Ashgeist: violet smoke body, black obsidian horned mask, yellow-orange ember cracks. New Common (dusky lilac backdrop) and SR (lava crater) match the sprite. Sprite `--bright 0.3`.
- #166 Glazarch: smooth turquoise glazed hide, copper antlers/hooves/collar/spines, orange kiln-fire mane. New Common (terracotta backdrop) and SR (dragon kiln) match the sprite. Sprite `--bright 0.2`.
