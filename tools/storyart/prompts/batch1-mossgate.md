# Story creatures, batch 1: Mossgate (Grove)

## How to use these

1. Start a new chat in ChatGPT or Grok and upload **`style-reference.png`** (in `tools/storyart/review/`). Paste the **Style block** once at the start.
2. For each creature, make the **battle sprite first**. It locks in the creature's design.
3. Then upload that sprite and paste the **Common** prompt, then the **Super Rare** prompt, so all three show the same creature.
4. Send me the images in any size or format. I'll crop, resize and clean them up for the game.

If a result drifts off-style, reply with: *"Closer to the reference: chunkier pixels, richer texture, warmer lighting."*

---

## Style block (paste once per chat)

> I'm making creature cards for a collectible card game. Match the art style of the attached reference image exactly: detailed 16-bit-era **pixel art** with visible chunky pixels (as if drawn at about 145×96 and scaled up), rich painterly pixel shading, textured fur, leaves and moss, warm natural light, and saturated but earthy colours. Creatures are cute but grounded, shown in a three-quarter view **facing right**. No text, no borders, no card frame, no UI.
>
> I'll ask for three kinds of image:
> - **Battle sprite:** just the creature, full body, on a flat solid **magenta (#FF00FF)** background, with no shadow, ground or scenery.
> - **Common card art:** wide 3:2 landscape, the creature centred on a simple soft mottled single-colour backdrop with a small strip of natural ground (grass, moss, a few stones), like the left column of the reference.
> - **Super Rare card art:** wide 3:2 landscape, the same creature in a different, more dynamic pose, inside a lush full scene with light rays, foreground foliage and lots of detail, like the middle column of the reference.

---

## 1. Pebblewell — Grove / Tide  (name set by the `STORY1_NAME` constant in index.html)

*A chubby living wellspring: a mossy stone basin on root-feet whose spout-tail pours water back into the pool on its back, so its drop from the Grove Well never runs dry.* (v3 concept; v2 pipeline approved for style)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) exactly in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, rich multi-tone cel shading, moss drawn as big clean rounded clumps with clear light and dark bands (not noisy speckles), very saturated, big glossy round eyes with thick dark rim, amber-orange iris and a square white shine. ORIGINAL fantasy creature, not any real animal: Pebblewell, a chubby little living wellspring. Round smooth pale-grey river-stone body wrapped in big clean moss clumps, standing on four stubby brown root-feet. Big cute eyes, rosy cheeks and a small happy open mouth on the front. The top of its back is an open basin holding a glowing pool of clear teal water with a tiny lily pad and a two-leaf sprout. A curling mossy stone spout-tail pours a sparkling ribbon of water back into its own pool, like a tiny fountain. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` (Mosskip sprite at 6x on magenta) + `review/style-reference.png` sheet of existing sprites.

**Common**
> Same rendering as the attached existing Common cards (Mosskip, Thimblefern at 6x): chunky ~145x96 pixel art, mottled deep-green backdrop with faint diagonal texture, strip of moss, clover and grey stones along the bottom. The same Pebblewell facing right, centred, about half the frame height. Only this one creature.

**Super Rare**
> Same rendering as the attached existing Super Rare cards (#177, #178 at 6x): chunky ~145x96 pixel art, lush full scene, golden light rays, foreground ferns and white flowers. The same Pebblewell hopping happily to the right in a sunlit forest glade, its spout-tail shooting a tall arcing fountain of glowing water that rains sparkling droplets and makes a small rainbow, puddles blooming with white flowers where drops land. Only this one creature, no other animals.

**Post-process (required):** `python3 tools/storyart/pixelize.py sprite IN OUT` (48 colours incl. 8 reserved accent colours, 72x63 grid shown 2x, median-flattened texture with glow details kept, outline + magenta fringe, moss clean-up on by default) and `pixelize.py card IN OUT [--focus x,y]` (145x96, 56 colours). SR used `--focus 0.64,0.5`.

---

## 2. Briarbore — Grove

*An armoured bramble beast that bores through thorn walls behind a spiral thorn horn, carrying a nest of glowing blackberries on its back.* (v4: same concept as v3, redrawn bolder and fiercer for the "rare, powerful creatures" standard)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, bold cel shading with LARGE simple shapes and clear light and dark bands, minimal fine texture. RARE, POWERFUL creature, fierce not cute. ORIGINAL fantasy creature: Briarbore, a heavy four-legged armoured bramble beast. Its body is big dark-brown bark armour plates bound by 3-4 thick green bramble cables (not a fine weave). A row of big cream thorn spines along its back and shoulders. One sharp green spiral thorn horn on its armoured green head, fierce amber eye, bared fangs. On its back an open bramble nest holding three big glowing purple blackberries. Thick braced clawed legs with cream claws, short thorny tail. Low, charging stance. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` only (text-only redesign; passing the old draft makes it copy the draft).

**Common**
> Same chunky pixel-art rendering as the attached existing Common cards (`ref/p1_6x.png`, `ref/p2_6x.png`) + the raw sprite. The same Briarbore charging low and powerful out of a tunnel it has bored through a dense thicket, splintered branches flying, dappled forest light. Creature large and centred, whole body visible. Only this one creature, no other animals.

**Super Rare**
> Same rendering as the attached SR cards (`ref/p177_6x.png`, `ref/p178_6x.png`) + the raw sprite. The same Briarbore, exactly one horn on its snout (no other horns, no drills on its legs), bursting head-first through a wall of giant thorny brambles, its horn glowing green with a spiral of energy, splinters and leaves flying, purple dusk sky. Only this one creature, no other animals.

**Brightened (Dec 2026, final in `ready/153_Briarbore/`):** re-ran the sprite through GenerateImage with refs `ref/mosskip6x.png` + the v4 raw sprite and the prompt "Redraw the SAME creature as the second attached image (same design, same pose, same silhouette, facing right) but recoloured and relit to match the first attached sprite (Mosskip): bright even lighting, light clean colours, high-key, big simple cel-shade bands, much less fine texture … warm medium-brown bark armour plates with bright tan highlights, vivid bright yellow-green bramble cables and head armour, pale cream thorn spines and claws, a bright green spiral horn, three big glossy bright purple blackberries". Then `pixelize.py sprite … --bright 1.0`. Cards are the v4 cards re-pixelized with `--bright 0.9`.

**Fix v1 (Dec 2026, final in `ready/154_Dolmaroth/`, sheet `review/fixes-v1.png`):** the bright sprite had blotchy beige/tan patches (warm stone + punch saturation). Redrawn from the bright sprite as reference: "Redraw the SAME creature … clean, bright rendering of Mosskip … flat clean cel shading with only 3 tones per material, big smooth shapes, NO cracks, NO speckle texture, NO roots … cool light blue-grey stone body in big smooth rounded slabs … three smooth pale blue-grey standing stones each carrying ONE huge simple glowing rune with VERY THICK strokes (a big glowing bright green circle with a vertical bar through it) … same thick glowing mark on the stone-mask forehead, big bright glowing green eyes." Post: `pixelize.py sprite … --bright 0.2 --flatten 3` (smaller flatten keeps the runes). Both cards were redone from the new sprite ("Redo the attached card … creature recoloured to exactly match the attached sprite … same scene and composition"), `pixelize.py card … --bright 0.4`, so card and sprite colours match.

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py Briarbore --raw ...`.

---

## 3. Dolmaroth — Grove / Stone

*A massive stone guardian behemoth carrying the standing stones of a forgotten circle on its back, their runes glowing green.* (v4: replaces the earlier walking-stone-circle concept. Runners-up: a wyrm coiled round one great rune menhir (too close to Oakengale's serpent shape), and a bipedal rune-stone sentinel (too close to the existing stone golem #8).)

**Battle sprite**
> Chunky pixel-art battle sprite, same rendering as the attached moss-toad sprite: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, bold cel shading with LARGE simple shapes, bright high-contrast colours, big readable features, minimal fine texture. RARE, POWERFUL legendary-style beast: Dolmaroth, a massive four-legged guardian behemoth with a heavy light-grey stone body in big smooth slabs, a short thick bright-green moss mane, and three tall standing stones rising from its back, each carved with ONE big bold glowing bright-green rune. Head is a horned stone mask with two large curved pale horns and two LARGE fiercely glowing bright-green eyes. Thick pillar legs with pale stone claws. Imposing, confident stance, head lowered. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` (+ the first Dolmaroth draft for layout).

**Common**
> Same chunky pixel-art rendering as the attached existing Common cards (`ref/p1_6x.png`, `ref/p2_6x.png`) + the raw sprite. Dolmaroth standing powerful and majestic in an ancient mossy forest clearing beside a ruined stone circle, soft green light, low heroic camera angle. Creature large and centred, whole body visible. Only this one creature, no other animals.

**Super Rare**
> Same rendering as the attached SR cards (`ref/p177_6x.png`, `ref/p178_6x.png`) + the raw sprite. Dolmaroth rearing its head and roaring at night inside a ring of ancient standing stones, green rune light erupting upward, swirling glowing leaves and sparks, epic legendary mood. Only this one creature, no other animals.

**Brightened (Dec 2026, final in `ready/154_Dolmaroth/`):** same recolour pass ("Redraw the SAME creature … recoloured and relit to match Mosskip … light warm-grey stone body in big smooth slabs with pale highlights, vivid bright yellow-green moss mane in big clean clumps, three pale grey standing stones with big bright glowing green runes, pale cream horns and claws, big bright glowing green eyes"), then `pixelize.py sprite … --bright 0.6`. Cards are the v4 cards re-pixelized with `--bright 0.9`.

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py Dolmaroth --raw ...`.

---

## 4. Thistleroll — Grove

*A round living thistle-head: a spiky green bract ball with a fluffy purple bloom mohawk.* (v3 concept, approved pipeline)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) exactly in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, rich multi-tone cel shading with big clean shapes and clear light and dark bands (not noisy speckles), very saturated, big glossy round eyes with thick dark rim and a square white shine. ORIGINAL fantasy creature, not any real animal: Thistleroll, a round living thistle-head. Its body is a chubby ball of overlapping spiky green thistle bracts with a big cute face, violet eyes and rosy cheeks. On top bursts a huge fluffy purple thistle-bloom mohawk with a few wisps of thistle down. Two spiky leaf arms and tiny green feet. **Use a flat CYAN background instead of magenta** (the purple bloom is too close to magenta for the background cut).
> References: `ref/mosskip6x.png` (+ Pebblewell's raw sprite for consistency).

**Common**
> Same rendering as the attached existing Common cards (Mosskip, Thimblefern at 6x): chunky ~145x96 pixel art, soft mottled backdrop with faint diagonal texture, strip of natural ground along the bottom. Muted-olive backdrop; short grass, wildflowers and stones. The same Thistleroll facing right, centred, about half the frame height. Only this one creature.

**Super Rare**
> Same rendering as the attached existing Super Rare cards (#177, #178 at 6x): chunky ~145x96 pixel art, lush full scene, light rays, foreground foliage, lots of detail. The same Thistleroll rolling fast to the right down a thistle-meadow hill at pink and purple dusk, leaving a long trail of white thistle down, glowing seeds drifting, first stars in the sky. Only this one creature, no other animals. (pixelize `--focus 0.6,0.5`)

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py <Name> --raw ...`.

---

## 5. Oakengale — Grove / Gale

*Mossgate's ancient guardian: a wind-spirit dragon made of swirling oak leaves with a carved bark mask and acorn lanterns.* (v3 concept, approved pipeline)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) exactly in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, rich multi-tone cel shading with big clean shapes and clear light and dark bands (not noisy speckles), very saturated, big glossy round eyes with thick dark rim and a square white shine. ORIGINAL fantasy creature, not any real animal: Oakengale, an ancient wind-spirit dragon whose long coiling body is a swirling stream of green and gold oak leaves bound by wisps of pale wind. Its head is a carved oak-bark mask with two huge glowing amber eyes, a mossy brow and short oak-branch antlers hung with two glowing acorn lanterns. Small leafy wing-fins; the tail trails into a curl of wind and leaves. Majestic but friendly, body coiled compactly. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` (+ Pebblewell's raw sprite for consistency).

**Common**
> Same rendering as the attached existing Common cards (Mosskip, Thimblefern at 6x): chunky ~145x96 pixel art, soft mottled backdrop with faint diagonal texture, strip of natural ground along the bottom. Dark forest-green backdrop; moss, roots and fallen oak leaves. The same Oakengale coiled and facing right, about two thirds of the frame height. Only this one creature.

**Super Rare**
> Same rendering as the attached existing Super Rare cards (#177, #178 at 6x): chunky ~145x96 pixel art, lush full scene, light rays, foreground foliage, lots of detail. The same Oakengale rising in a spiral of wind and oak leaves out of a giant ancient oak in a moonlit forest, a pale moon behind, fireflies in the deep blue night, roots and ferns in the foreground. Only this one creature, no other animals.

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py <Name> --raw ...`.

## Palette pass v1 (Dec 7 2026)

See `palette-v1.md` for the full dominant/accent table and `sprite-style-v2.md` for the sprite spec now used in every sprite prompt. How the recolours were made: GenerateImage with refs `ref/mosskip6x.png` plus the previous raw sprite, using the prompt "Redraw the SAME creature as the second attached image (same design, pose and shapes, facing right) in the chunky bright pixel rendering of the first attached sprite. RECOLOUR: <dominant> … Accents only: <type accent> …". Cards were redrawn with the new raw sprite plus the previous card as refs ("Redraw the second attached image (same layout/scene) but the creature must match the first attached image exactly …"), then `pixelize.py card --bright 0.4`. Sprites were run through `pixelize.py sprite --colors 40` (style v2).
- #152 Pebblewell: terracotta recolour was dropped after Russ's review (it read like a jack-o'-lantern). Restored to the approved v3 mossy pale-grey river-stone palette (warmer pale grey so it stays distinct from Dolmaroth's cool blue-grey); moss and aqua water are the accents. Files from `tools/storyart/review/creature1-v3/` copied into `ready/152_Pebblewell/`.
- #153 Briarbore: same `b1v4/briarbore_bright.jpg` source re-run through style v2 (`--bright 1.0 --colors 40`). Cards unchanged.
- #156 Oakengale: silver-birch body (white with dark birch bands), brown branch antlers, golden-green leaves, gold eyes. The sprite was re-rendered from text plus the Mosskip ref for a cleaner, less textured look (it is now upright and coiled). Sprite `--bright 0.15`.
