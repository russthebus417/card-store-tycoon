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

**Post-process (required):** `python3 tools/storyart/pixelize.py sprite IN OUT` (48 colours, 72x63 grid shown 2x, outline + magenta fringe, moss clean-up on by default) and `pixelize.py card IN OUT [--focus x,y]` (145x96, 56 colours). SR used `--focus 0.64,0.5`.

---

## 2. Briarbore — Grove

*A stocky tunneller woven from bramble vines, with a spiral thorn drill-horn and a basket back full of blackberries.* (v3 concept, approved pipeline)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) exactly in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, rich multi-tone cel shading with big clean shapes and clear light and dark bands (not noisy speckles), very saturated, big glossy round eyes with thick dark rim and a square white shine. ORIGINAL fantasy creature, not any real animal: Briarbore, a stocky little four-legged tunnelling creature whose body is a tightly woven basket of brown bramble vines. On its snout is a big spiral drill-horn of twisted thorny green vines. Its hollow woven back is an open basket brimming with plump glowing purple blackberries, a few dangling from the weave. Big amber eyes, a determined grin, short sturdy legs with green claw-tips. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` (+ Pebblewell's raw sprite for consistency).

**Common**
> Same rendering as the attached existing Common cards (Mosskip, Thimblefern at 6x): chunky ~145x96 pixel art, soft mottled backdrop with faint diagonal texture, strip of natural ground along the bottom. Olive-green backdrop; grass, fallen leaves and stones. The same Briarbore facing right, centred, about half the frame height. Only this one creature.

**Super Rare**
> Same rendering as the attached existing Super Rare cards (#177, #178 at 6x): chunky ~145x96 pixel art, lush full scene, light rays, foreground foliage, lots of detail. The same Briarbore drilling head-first to the right through a dense bramble thicket at golden sunset, its spinning horn leaving a round leafy tunnel behind it, blackberries and leaves flying. Only this one creature, no other animals. (pixelize `--focus 0.55,0.5`)

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py <Name> --raw ...`.

---

## 3. Hengehop — Grove / Stone

*A tiny walking stone circle that guards one flower bud on its turf top.* (v3 concept, approved pipeline)

**Battle sprite**
> Chunky pixel-art battle sprite matching the attached moss-toad sprite (Mosskip) exactly in rendering: big square pixels (creature about 70 pixels tall, scaled up), thick near-black outline, rich multi-tone cel shading with big clean shapes and clear light and dark bands (not noisy speckles), very saturated, big glossy round eyes with thick dark rim and a square white shine. ORIGINAL fantasy creature, not any real animal: Hengehop, a tiny walking Stonehenge. Its body is a thin flat disc of bright green turf raised on a ring of five tall thin upright grey standing stones that are its legs, with gaps between them. A flat lintel stone across the front stones is its face, with two big amber eyes and a small smile. In the middle of the turf stands one closed pink flower bud with tiny yellow flowers and clover. Seen slightly from above so the ring of stones is visible. Facing RIGHT, three-quarter view, full body, alone and centred on a flat solid magenta #FF00FF background, no shadow, no ground, no text.
> References: `ref/mosskip6x.png` (+ Pebblewell's raw sprite for consistency).

**Common**
> Same rendering as the attached existing Common cards (Mosskip, Thimblefern at 6x): chunky ~145x96 pixel art, soft mottled backdrop with faint diagonal texture, strip of natural ground along the bottom. Sage-green backdrop; moss, clover and pebbles. The same Hengehop facing right, centred, about half the frame height. Only this one creature.

**Super Rare**
> Same rendering as the attached existing Super Rare cards (#177, #178 at 6x): chunky ~145x96 pixel art, lush full scene, light rays, foreground foliage, lots of detail. The same Hengehop standing perfectly still at dawn in a misty meadow ringed by tall ancient standing stones, while the bud on its back opens into a huge glowing pink flower, petals and pollen sparkles drifting in golden light rays. Only this one creature, no other animals.

**Post-process (required):** `pixelize.py sprite` / `pixelize.py card`, then `import_art.py <Name> --raw ...`.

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
