# Story art handoff: batches 1-4 (Mossgate, Tidewater, Emberfall, Stonehollow)

For Claude (code). The art side is finished art files plus the text below. **I did not touch the game code or data** for this drop. Wiring it in (names, types, field notes, moves, import) is yours. Russ still approves before anything goes to main.

Every folder holds finished `tools/storyart/pixelize.py` output, ready for `import_art.py --raw`:
- `sprite.png`: battle sprite, at most 144×126, with transparency
- `common.png`: Common card art, 145×96
- `sr.png`: Super Rare card art, 145×96

Print ids: Common = 340 + n and SR = 370 + n, where n is the story index (creature id − 151).

Review sheets: `tools/storyart/review/batch1-bright.png` (brightened #153 and #154), `tools/storyart/review/batch2-v1.png` (Tidewater), `tools/storyart/review/batch3-v1.png` (Emberfall), `tools/storyart/review/batch4-v1.png` (Stonehollow), `tools/storyart/review/fixes-v1.png` (#154 / #159 / #161) `tools/storyart/review/fixes-v2.png` (#163-166, new vs previous, with Beaconclaw for comparison), **`tools/storyart/review/lineup-v1.png` (all 20 sprites by region, same zoom), `tools/storyart/review/recolor-v1.png` (palette pass: new sprite | Common | SR, old sprite beside), `tools/storyart/review/pebblewell-restore.png` (restored #152 sprite) and `tools/storyart/review/batch6-v1.png` (Duskmere).

## SIR drop: Special Illustration Rares for all 30 story creatures (Dec 7 2026)

Art only; code is yours. Spec and style notes: `tools/storyart/prompts/sir-style.md`. Review (real card CSS, holo foil on): `tools/storyart/review/sir-all.png`.

- **Files:** `ready/<id>_<Name>/sir.png`, 384x538 RGB PNG (5:7, same size as the existing SIR art). Not quantized (painterly pixel art, ~100k colours like WB-171/327-330). Convert to WebP data URIs the same way as the existing `illustratedPrints` entries.
- **Framing:** every one is composed for `fullArtShift: .017` (face within art y 60-340, whole creature within y 55-380, clear of the identity/moves/footer panels).
- **Proposed print numbers:** WB-401..430 = 400 + story index (#152 -> WB-401 ... #181 -> WB-430). 401-430 are unused in `illustratedPrints` today.
- **Code side, suggested:**
  - `sirFraming`: add `401: .017, 402: .017, ... 430: .017`.
  - Print list: append like the WB-327..330 block, e.g. `[152..181].map((creatureId, i) => ({ id: "WB-" + (401 + i), number: 401 + i, creatureId, tier: "SIR", fullArtShift: sirFraming[401 + i] }))` (only prints with `fullArtShift` go into packs via `availablePrints`).
  - `illustratedPrints`: `401: "data:image/webp;base64,..."` ... `430: ...` from the files below.
- **Holo foil note:** the SIR holo layer uses `mix-blend-mode: color`, which re-hues the whole art (big gold/cream/orange areas drift to olive/lime: visible on Surgemare's gold body, Tallowyn's wax, Forgemaw's sword glow; it also hits the existing SIRs). Scenes were given cool skies/shadows to limit it. If Russ wants truer colours, it is a CSS option: lower that layer's opacity on `[data-rarity=SIR]`, or switch it to `mix-blend-mode: overlay`/`soft-light`.

Spruce-up pass (Russ: more intense poses/backgrounds): #152, 155, 156, 157, 160, 162 redone with action poses and stormier scenes (old versions kept outside the repo as `/workspace/storyart-sir/out/<id>_v1.png`). #167-181 come from the second worker's `/workspace/storyart-sir/out2/` as of 03:21 EST.

| Creature | Print | File |
|---|---|---|
| #152 Pebblewell | WB-401 | `ready/152_Pebblewell/sir.png` |
| #153 Briarbore | WB-402 | `ready/153_Briarbore/sir.png` |
| #154 Dolmaroth | WB-403 | `ready/154_Dolmaroth/sir.png` |
| #155 Thistleroll | WB-404 | `ready/155_Thistleroll/sir.png` |
| #156 Oakengale | WB-405 | `ready/156_Oakengale/sir.png` |
| #157 Pearlward | WB-406 | `ready/157_Pearlward/sir.png` |
| #158 Beaconclaw | WB-407 | `ready/158_Beaconclaw/sir.png` |
| #159 Surgemare | WB-408 | `ready/159_Surgemare/sir.png` |
| #160 Conchorus | WB-409 | `ready/160_Conchorus/sir.png` |
| #161 Lumiathan | WB-410 | `ready/161_Lumiathan/sir.png` |
| #162 Tallowyn | WB-411 | `ready/162_Tallowyn/sir.png` |
| #163 Forgemaw | WB-412 | `ready/163_Forgemaw/sir.png` |
| #164 Scorchswift | WB-413 | `ready/164_Scorchswift/sir.png` |
| #165 Ashgeist | WB-414 | `ready/165_Ashgeist/sir.png` |
| #166 Glazarch | WB-415 | `ready/166_Glazarch/sir.png` |
| #167 Scythyst | WB-416 | `ready/167_Scythyst/sir.png` |
| #168 Terravast | WB-417 | `ready/168_Terravast/sir.png` |
| #169 Razorfan | WB-418 | `ready/169_Razorfan/sir.png` |
| #170 Ambryx | WB-419 | `ready/170_Ambryx/sir.png` |
| #171 Sphynox | WB-420 | `ready/171_Sphynox/sir.png` |
| #172 Spindrel | WB-421 | `ready/172_Spindrel/sir.png` |
| #173 Tempestrum | WB-422 | `ready/173_Tempestrum/sir.png` |
| #174 Dandeleon | WB-423 | `ready/174_Dandeleon/sir.png` |
| #175 Origash | WB-424 | `ready/175_Origash/sir.png` |
| #176 Cirrobaleen | WB-425 | `ready/176_Cirrobaleen/sir.png` |
| #177 Crescendrake | WB-426 | `ready/177_Crescendrake/sir.png` |
| #178 Fenwraith | WB-427 | `ready/178_Fenwraith/sir.png` |
| #179 Augurion | WB-428 | `ready/179_Augurion/sir.png` |
| #180 Somnelle | WB-429 | `ready/180_Somnelle/sir.png` |
| #181 Coronath | WB-430 | `ready/181_Coronath/sir.png` |

## Earlier drop: all story sprites are now style 3 (Dec 7 2026)

Russ approved the style-3 test. **Every story battle sprite (#152-181) is now redrawn in style 3**, so they match the roster (Mosskip etc.). Only the sprites changed. `common.png` and `sr.png` are untouched.

- Each creature got a new source render, made with roster refs (#1 Mosskip, #86, #131, plus #41/#106 where they fit) and its previous render as the design reference. Each render then went through `pixelize.py sprite --style 3` (sat 1.18). The spec and measurements are in `tools/storyart/prompts/sprite-style-v3.md`, the test is in `review/style-v3-test.png` and the full lineup (all 30, including Galecrest) is in `review/lineup-v3.png`.
- Fixes in this pass: #158 Beaconclaw is the upright coral lighthouse crab-golem from its cards, now turned three-quarter right; #161 Lumiathan is pushed to deep navy; #180 Somnelle has solid tentacles; #156 Oakengale is three-quarter right (see `review/fixes-v3.png`), #165 Ashgeist is turned three-quarter right, #179 Augurion is a less cartoony, fierce griffin-owl, and #153 Briarbore and #163 Forgemaw come from fresh renders.
- **Import: re-import ALL story sprites with `import_art.py --raw`, including ones already in the game (#152 Pebblewell, #153 Briarbore, #156 Oakengale).** Style-3 sprites already have binary alpha and native size, so `--raw` keeps them pixel-exact.

## Earlier drop (Pebblewell restore + Duskmere batch 6, Dec 7 2026)

Russ approved the palette-pass lineup except #152: "Change Pebblewell colors, the rest looks good." (He typed pebblepot; he means #152.) The terracotta recolour read like a jack-o'-lantern, so **#152 Pebblewell is restored** to the approved v3 mossy pale-grey river-stone palette (`tools/storyart/review/creature1-v3/` copied into `ready/152_Pebblewell/`: grey stone body, green moss, aqua water, warmer pale grey so it stays distinct from Dolmaroth's cool blue-grey). Sprite check: `tools/storyart/review/pebblewell-restore.png`. Palette table updated in `prompts/palette-v1.md`. Re-import Pebblewell if the terracotta files were already imported; otherwise this is the approved v3 art again.

**Duskmere (batch 6, #177-181) was also approved.** Art drop below.

## Previous drop (palette pass v1 + sprite style v2, Dec 7 2026)

Russ: "make them a little different color-wise". Rule now: every story creature has its **own dominant body colour**; the type shows through an **accent** (glow, eyes, veins, flames, runes), not the whole body. No two creatures in a region share a dominant hue. Full palette table: `tools/storyart/prompts/palette-v1.md`. Sprite look spec: `tools/storyart/prompts/sprite-style-v2.md`.

**Recoloured (sprite + Common + SR replaced, designs kept):** #152 Pebblewell was terracotta in this pass (later restored to v3 grey — see Latest drop), #156 Oakengale (silver birch), #158 Beaconclaw (coral), #159 Surgemare (gold), #160 Conchorus (sea-green), #165 Ashgeist (violet smoke), #166 Glazarch (turquoise + copper).
**Pending fixes done:** #167 Scythyst is now rose quartz and **faces right (side / three-quarter)**; #168 Terravast is **redesigned** as a walking red-rock mesa titan (layered sandstone, turf plateau back with hoodoos and a waterfall, rock-mask head). It's no longer a long-neck dinosaur. #169 Razorfan is now obsidian with teal veins. The #165 and #166 cards now match their sprites.
**Sprite-only cleanup (style v2):** #153 Briarbore, #163 Forgemaw (cards unchanged).

**Re-import needed for the batch-1 creatures already in the game:** Briarbore (style-v2 sprite) and Oakengale (recoloured). Pebblewell is restored to v3 grey: re-import it only if the terracotta files were already imported. The note further down that says 152/156 need no re-import is out of date for Oakengale. Everything else (157-171) still hasn't been imported, so just use the current `ready/` files. Field-note wording to check: Oakengale's colour is now silver-white birch with green leaves; Beaconclaw is coral; Surgemare is gold; Conchorus is sea-green; Ashgeist is violet smoke; Glazarch is turquoise glaze with copper; Scythyst is rose quartz; Terravast is a red-rock mesa (new field note below); Razorfan is obsidian.

Terravast new field note suggestion: "A mesa that got up and walked. Hoodoos grow on its back, a spring spills from its flank, and canyon birds nest in it for generations without ever noticing it moves."

```
# palette pass: re-import the batch-1 creatures already in the game
python3 tools/storyart/import_art.py Pebblewell --raw --sprite tools/storyart/ready/152_Pebblewell/sprite.png --common tools/storyart/ready/152_Pebblewell/common.png --sr tools/storyart/ready/152_Pebblewell/sr.png
python3 tools/storyart/import_art.py Briarbore  --raw --sprite tools/storyart/ready/153_Briarbore/sprite.png  --common tools/storyart/ready/153_Briarbore/common.png  --sr tools/storyart/ready/153_Briarbore/sr.png
python3 tools/storyart/import_art.py Oakengale  --raw --sprite tools/storyart/ready/156_Oakengale/sprite.png  --common tools/storyart/ready/156_Oakengale/common.png  --sr tools/storyart/ready/156_Oakengale/sr.png
```

## Previous drop (fixes v2 + batch 4)

- **#163 Forgemaw:** redesigned as a dark-iron, four-legged furnace beast (it no longer looks like Beaconclaw). Sprite, Common and SR are all new.
- **#164 Scorchswift:** redesigned as a comet-dart raptor with four flame blade-wings (no longer a classic phoenix). Sprite, Common and SR are all new.
- **#165 Ashgeist:** new sprite only (more readable, warm charcoal, no blue tint). The cards are unchanged.
- **#166 Glazarch:** new clean sprite only (no gold/orange flecks, no red or magenta hoof pixels). The cards are unchanged.
- **Batch 4 Stonehollow (#167-171):** all new, and **all five renamed** (see the table). Not imported.
- Batch 3 hasn't been imported either, so just use the current `ready/` files for 162-166.

## Older drop (fixes v1 + batch 3)

- **#154 Dolmaroth:** new sprite (clean cool blue-grey stone, no beige blotches, thick glowing runes) **and new Common/SR** recoloured to match it. All three files in `ready/154_Dolmaroth/` replace what is in the game. Re-import Dolmaroth (command below).
- **#159 Surgemare:** redesigned (wave-shaped storm-surf predator, no longer a winged horse). All three files are new. The name and field note stay the same.
- **#161 Lumiathan:** organic anglerfish lure (not a lamp) on all three files, and the SR now has the whirlpool. All three files are new.
- **Batch 3 Emberfall (#162-166):** all new, **all five renamed** (see the table). Not imported.

## Status

- **Batch 1 is already imported in commit `4a03f7c`.** That covers names, field notes, the "art ready" list, sprites and prints for 152–156. The exception is the **brightened #153 Briarbore and #154 Dolmaroth**: the files in `ready/153_Briarbore/` and `ready/154_Dolmaroth/` replace what is in the game now. Re-import just those two (commands below).
- `ready/152_Pebblewell`, `155_Thistleroll` and `156_Oakengale` are copies of what is already in the game, pulled from `assets/` and `illustratedPrints`. They are here so the folder is complete. *(Superseded: Oakengale was recoloured, so re-import it. Pebblewell is back to the approved v3 grey; re-import only if terracotta was already imported. See Latest drop.)*
- **Batch 2 is not imported.** Three creatures are renamed, so update `storyCreatures`, `fieldNotes`, the `storyArtReady` entries and the `STORY` list in `tools/storyart/import_art.py` (line ~37, which still says "Pearlpaddle", "Foamare", "Tidecroon") **before** running the imports. `import_art.py` looks the creature id up with `STORY.index(name)`.

## Import commands (run from the repo root)

```
# batch 1: re-import Briarbore (brightened) and Dolmaroth (fix v1: new sprite + cards)
python3 tools/storyart/import_art.py Briarbore  --raw --sprite tools/storyart/ready/153_Briarbore/sprite.png  --common tools/storyart/ready/153_Briarbore/common.png  --sr tools/storyart/ready/153_Briarbore/sr.png
python3 tools/storyart/import_art.py Dolmaroth  --raw --sprite tools/storyart/ready/154_Dolmaroth/sprite.png  --common tools/storyart/ready/154_Dolmaroth/common.png  --sr tools/storyart/ready/154_Dolmaroth/sr.png

# batch 2 (rename first: Pearlpaddle→Pearlward, Foamare→Surgemare, Tidecroon→Conchorus)
python3 tools/storyart/import_art.py Pearlward  --raw --sprite tools/storyart/ready/157_Pearlward/sprite.png  --common tools/storyart/ready/157_Pearlward/common.png  --sr tools/storyart/ready/157_Pearlward/sr.png
python3 tools/storyart/import_art.py Beaconclaw --raw --sprite tools/storyart/ready/158_Beaconclaw/sprite.png --common tools/storyart/ready/158_Beaconclaw/common.png --sr tools/storyart/ready/158_Beaconclaw/sr.png
python3 tools/storyart/import_art.py Surgemare  --raw --sprite tools/storyart/ready/159_Surgemare/sprite.png  --common tools/storyart/ready/159_Surgemare/common.png  --sr tools/storyart/ready/159_Surgemare/sr.png
python3 tools/storyart/import_art.py Conchorus  --raw --sprite tools/storyart/ready/160_Conchorus/sprite.png  --common tools/storyart/ready/160_Conchorus/common.png  --sr tools/storyart/ready/160_Conchorus/sr.png
python3 tools/storyart/import_art.py Lumiathan  --raw --sprite tools/storyart/ready/161_Lumiathan/sprite.png  --common tools/storyart/ready/161_Lumiathan/common.png  --sr tools/storyart/ready/161_Lumiathan/sr.png

# batch 3 (rename first: Candlemander→Tallowyn, Forgebear→Forgemaw, Phoenip→Scorchswift, Sizzleflap→Ashgeist, Glazaries→Glazarch)
python3 tools/storyart/import_art.py Tallowyn    --raw --sprite tools/storyart/ready/162_Tallowyn/sprite.png    --common tools/storyart/ready/162_Tallowyn/common.png    --sr tools/storyart/ready/162_Tallowyn/sr.png
python3 tools/storyart/import_art.py Forgemaw    --raw --sprite tools/storyart/ready/163_Forgemaw/sprite.png    --common tools/storyart/ready/163_Forgemaw/common.png    --sr tools/storyart/ready/163_Forgemaw/sr.png
python3 tools/storyart/import_art.py Scorchswift --raw --sprite tools/storyart/ready/164_Scorchswift/sprite.png --common tools/storyart/ready/164_Scorchswift/common.png --sr tools/storyart/ready/164_Scorchswift/sr.png
python3 tools/storyart/import_art.py Ashgeist    --raw --sprite tools/storyart/ready/165_Ashgeist/sprite.png    --common tools/storyart/ready/165_Ashgeist/common.png    --sr tools/storyart/ready/165_Ashgeist/sr.png
python3 tools/storyart/import_art.py Glazarch    --raw --sprite tools/storyart/ready/166_Glazarch/sprite.png    --common tools/storyart/ready/166_Glazarch/common.png    --sr tools/storyart/ready/166_Glazarch/sr.png

# batch 4 (rename first: Quartzvix→Scythyst, Wishtortle→Terravast, Scaleplate→Razorfan, Amberscarab→Ambryx, Monorune→Sphynox)
python3 tools/storyart/import_art.py Scythyst  --raw --sprite tools/storyart/ready/167_Scythyst/sprite.png  --common tools/storyart/ready/167_Scythyst/common.png  --sr tools/storyart/ready/167_Scythyst/sr.png
python3 tools/storyart/import_art.py Terravast --raw --sprite tools/storyart/ready/168_Terravast/sprite.png --common tools/storyart/ready/168_Terravast/common.png --sr tools/storyart/ready/168_Terravast/sr.png
python3 tools/storyart/import_art.py Razorfan  --raw --sprite tools/storyart/ready/169_Razorfan/sprite.png  --common tools/storyart/ready/169_Razorfan/common.png  --sr tools/storyart/ready/169_Razorfan/sr.png
python3 tools/storyart/import_art.py Ambryx    --raw --sprite tools/storyart/ready/170_Ambryx/sprite.png    --common tools/storyart/ready/170_Ambryx/common.png    --sr tools/storyart/ready/170_Ambryx/sr.png
python3 tools/storyart/import_art.py Sphynox   --raw --sprite tools/storyart/ready/171_Sphynox/sprite.png   --common tools/storyart/ready/171_Sphynox/common.png   --sr tools/storyart/ready/171_Sphynox/sr.png
```

**Renames to apply before the batch 3 imports:** `storyCreatures` (index.html ~line 47251), `fieldNotes` keys (~line 48250), any `storyArtReady` entries, and the `STORY` list in `tools/storyart/import_art.py` line ~38 (`"Candlemander", "Forgebear", "Phoenip", "Sizzleflap", "Glazaries"` → `"Tallowyn", "Forgemaw", "Scorchswift", "Ashgeist", "Glazarch"`). Same order, so the ids don't move.

**Renames to apply before the batch 4 imports:** `storyCreatures` (index.html ~line 47253), `fieldNotes` keys (~line 48255), any `storyArtReady` entries, and `STORY` in `import_art.py` line ~39 (`"Quartzvix", "Wishtortle", "Scaleplate", "Amberscarab", "Monorune"` → `"Scythyst", "Terravast", "Razorfan", "Ambryx", "Sphynox"`). Same order, so the ids (167-171) don't move.

## Creatures

| id | name (old) | types | prints C / SR | field note |
|---|---|---|---|---|
| 152 | Pebblewell | Grove / Tide | 341 / 371 | (in game; palette-pass terracotta was dropped, v3 grey restored — re-import only if terracotta was already imported) |
| 153 | Briarbore | Grove | 342 / 372 | (in game since 4a03f7c) "Charges straight through the thickest thorn walls behind its spiral horn, its bark plates shrugging off every bramble. Foragers follow its tunnels for the berries that ripen in its back-nest." |
| 154 | Dolmaroth (was Hengehop) | Grove / Stone | 343 / 373 | (in game since 4a03f7c) "Its back carries the standing stones of a forgotten circle. When a flower is about to bloom it goes still, and its runes glow until the petals open." |
| 155 | Thistleroll | Grove | 344 / 374 | (in game, unchanged) |
| 156 | Oakengale | Grove / Gale, guardian | 345 / 375 | (in game; palette pass: re-import) |
| 157 | **Pearlward** (was Pearlpaddle) | Tide | 346 / 376 | "Guards the Tidewater pearl beds. When it opens its scallop breastplate, the pearl's light can be seen from the far shore." |
| 158 | Beaconclaw (kept) | Tide / Ember | 347 / 377 | "A walking sea fortress. On storm nights its lighthouse blazes and its claws glow like forge coals, and no ship it watches over has ever been lost." |
| 159 | **Surgemare** (was Foamare; redesigned in fixes v1) | Tide / Gale | 348 / 378 | "Born where a storm wave breaks under a full moon. It runs the crests ahead of the weather, and sailors who see it head for harbour." |
| 160 | **Conchorus** (was Tidecroon) | Tide | 349 / 379 | "Its conch horns carry its song across the whole bay. Each morning it sings, and the tide comes in to answer." |
| 161 | Lumiathan (kept) | Tide / Dusk, guardian | 350 / 380 | "Tidewater's ancient guardian. It rises from the deep under the full moon, and when its spots blaze the whole bay glows with it." (optional extra line for the new lure: "Its living lure draws whole shoals into the whirlpools it stirs.") |
| 162 | **Tallowyn** (was Candlemander) | Ember | 351 / 381 | "A spirit of living candle wax that drifts through Emberfall's shrines. Its five wicks have never gone out, and keepers say a wish spoken under them is kept." |
| 163 | **Forgemaw** (was Forgebear; redesigned in fixes v2) | Ember / Stone | 352 / 382 | "A forge that walks on four legs. Its back furnace never cools, and blades quenched in its breath never dull. Every swing of its hammer tail rings across the valley." |
| 164 | **Scorchswift** (was Phoenip; redesigned in fixes v2) | Ember / Gale | 353 / 383 | "The fastest thing in Emberfall's skies. Watchers mistake it for a falling star until it turns, and its four fire-blade wings leave the air shimmering for an hour." |
| 165 | **Ashgeist** (was Sizzleflap) | Ember / Dusk | 354 / 384 | "Rises from fresh ash after an eruption. Miners say if you see its mask glow in the tunnels, turn back." |
| 166 | **Glazarch** (was Glazaries) | Ember, guardian | 355 / 385 | "Emberfall's guardian. Every kiln in the valley was first lit from its mane, and its porcelain hide is fired hotter with each passing year." |
| 167 | **Scythyst** (was Quartzvix) | Stone | 356 / 386 | "Hunts in Stonehollow's crystal caves. Its scythes split the light into rainbows, and by the time you see the colours it has already struck." |
| 168 | **Terravast** (was Wishtortle) | Stone / Grove | 357 / 387 | "A walking hillside. Travellers add a stone to the stacks on its back for luck, and the oldest stacks are older than the roads it wanders." |
| 169 | **Razorfan** (was Scaleplate) | Stone | 358 / 388 | "When it flares its crest, the slate blades ring like struck bells. Quarry workers down tools at the sound." |
| 170 | **Ambryx** (was Amberscarab) | Stone / Ember | 359 / 389 | "A beast of living amber with the bones of something far older sealed inside. No one knows whose skeleton it carries." |
| 171 | **Sphynox** (was Monorune) | Stone / Dusk, guardian | 360 / 390 | "Stonehollow's guardian. It answers to no keeper. Each eclipse it opens the geode in its chest, and the stars inside are said to be every keeper who passed the hollow." |

Types and HP are unchanged from the current `storyCreatures`. Name checks: no clash with the 151 roster, batches 1-3 or the other renames. "Nacreward" was dropped because it echoes Velnacre. Batch 3 avoided the -wisp, -wyrm, Cinder-/Sinder-, Pyre-, Kiln-, Flare-, -quill and -kite stems already in use.

## Suggestions (code side, your call / Russ's call)

- **Dolmaroth (#154) needs stronger moves.** It still has the old Hengehop set, "Spore Bump" (30) and "Lichen Lull" (46), which sound mild for a stone guardian behemoth. Ideas: "Rune Stomp", "Henge Quake", "Standing Stone Slam".
- **The batch 2 redesigns are all big, powerful creatures now**, so the old cute move names may not fit. Check them: Pearlward (pearl light, shell guard), Beaconclaw (molten pincers, beacon beam), Surgemare (wave-crest charge, storm gallop), Conchorus (tide song, conch roar), Lumiathan (abyssal glow, moonlit whirlpool).
- Tidecroon was 142 HP and is now a massive beast (Conchorus). Its HP may deserve a look. Same for Pearlpaddle's 116 now that it is a guardian-type design.
- **Batch 3 moves/HP:** the old sets were built for a candle salamander, a bear cub, a phoenix chick, a bat and a ram. Ideas: Tallowyn (Wick Crown, Wax Veil, Votive Flare), Forgemaw (Hammerfall, Anvil Bite, Furnace Roar), Scorchswift (Scorch Dive, Flame Ring, Tailwind Streak), Ashgeist (Ash Veil, Molten Rake, Eruption Shroud), Glazarch (Kiln Blaze, Glaze Guard, Molten Halo). Forgemaw is a heavyweight at 152 HP, which fits. Tallowyn (102) and Scorchswift (106) are meant as the sleek/agile ones, so low HP is fine (maybe more speed). Ashgeist (110) could go a little higher.
- **Batch 4 moves/HP:** the old sets were built for a crystal fox, a tortoise, a pangolin, a scarab and a monolith. Ideas:
  - Scythyst: Crystal Scythe, Prism Slash, Refract
  - Terravast: Landslide Stride, Waterfall Crash, Cairn Ward
  - Razorfan: Blade Crest, Slate Rake, Fault Roar
  - Ambryx: Amber Lock, Fossil Fang, Resin Burst
  - Sphynox: Eclipse Ring, Star Geode, Riddle Gaze

  On HP: Terravast (160) fits a gentle giant. Scythyst (114) is the sleek one, so it should stay low (maybe more speed). Razorfan (136) and Ambryx (124) are now heavyweights, so they may deserve more.
- **Forgemaw/Scorchswift moves (fixes v2):** Forgemaw is now a four-legged furnace beast (Hammer Tail, Furnace Breath, Anvil Bite). Scorchswift is a comet-dart (Comet Dive, Blade Wing, Flare Streak).
- **Surgemare's moves** should now suit a storm-surf predator, e.g. "Crest Lunge" or "Riptide Bolt", rather than a galloping horse.
- `pixelize.py` gained `--bright` and, in this drop, `--flatten` (art-side tools, committed alongside). Neither affects the game.


---

## Batch 6 Duskmere (#177-181) — art drop v1

All new, **all five renamed**, not imported. Files: `tools/storyart/ready/177_Crescendrake` … `181_Coronath` (sprite.png ≤144×126 with transparency, common.png and sr.png 145×96; pixelize.py style v2 output, ready for `import_art.py --raw`). Review sheet: `tools/storyart/review/batch6-v1.png`. Designs, palettes and prompts: `tools/storyart/prompts/batch6-duskmere.md`.

Print ids (n = id − 151): Common = 340 + n, SR = 370 + n.

| # | New name (was) | Type | Prints C / SR | Suggested field note |
|---|---|---|---|---|
| 177 | **Crescendrake** (was Moonmew) | Dusk | 366 / 396 | "Its body bends into the shape of tonight's moon. Keepers time their hunts by it: at full moon it is too fast to see." |
| 178 | **Fenwraith** (was Wanderglow) | Dusk | 367 / 397 | "Follow the light on its fingertip and you will never find the path again. The wisps in its ribs are said to be the travellers who tried." |
| 179 | **Augurion** (was Omencaw) | Dusk / Gale | 368 / 398 | "It stands on three legs: one in the past, one in the present, one in the future. The eyes on its wings see each of them." |
| 180 | **Somnelle** (was Lullajelly) | Dusk / Tide | 369 / 399 | "A moon sleeps inside its bell. When it drifts over a town, the whole town sleeps with it." |
| 181 | **Coronath** (was Coronaleo) | Dusk / Ember, guardian | 370 / 400 | "Duskmere's guardian. It keeps a captive black sun, and when it raises it, noon turns to eclipse across the mere." |

Rename checklist: update `storyCreatures`, `fieldNotes`, `storyArtReady` and the `STORY` list in `tools/storyart/import_art.py` (Moonmew→Crescendrake, Wanderglow→Fenwraith, Omencaw→Augurion, Lullajelly→Somnelle, Coronaleo→Coronath) **before** importing. Moves for the old cat/fox/jelly/lion concepts may need retheming (e.g. no "Pounce"/"Mane" moves on Coronath) — that is Claude's call.

```
# batch 6 (rename first)
python3 tools/storyart/import_art.py Crescendrake --raw --sprite tools/storyart/ready/177_Crescendrake/sprite.png --common tools/storyart/ready/177_Crescendrake/common.png --sr tools/storyart/ready/177_Crescendrake/sr.png
python3 tools/storyart/import_art.py Fenwraith    --raw --sprite tools/storyart/ready/178_Fenwraith/sprite.png    --common tools/storyart/ready/178_Fenwraith/common.png    --sr tools/storyart/ready/178_Fenwraith/sr.png
python3 tools/storyart/import_art.py Augurion     --raw --sprite tools/storyart/ready/179_Augurion/sprite.png     --common tools/storyart/ready/179_Augurion/common.png     --sr tools/storyart/ready/179_Augurion/sr.png
python3 tools/storyart/import_art.py Somnelle     --raw --sprite tools/storyart/ready/180_Somnelle/sprite.png     --common tools/storyart/ready/180_Somnelle/common.png     --sr tools/storyart/ready/180_Somnelle/sr.png
python3 tools/storyart/import_art.py Coronath     --raw --sprite tools/storyart/ready/181_Coronath/sprite.png     --common tools/storyart/ready/181_Coronath/common.png     --sr tools/storyart/ready/181_Coronath/sr.png
```

Known weak spots (v1, pending Russ's review): Augurion's head eye is small at sprite size; Somnelle's crown spires end in round knobs (slightly jester-like); Coronath's black sun reads mostly as an orange fireball in the sprite (clear on the cards); Crescendrake's cobalt wings sit close to Augurion's sapphire.

## Batch 5 Galecrest (#172-176), v1

All new art, **four of five renamed**. Not imported. Files in `tools/storyart/ready/172_Spindrel` … `176_Cirrobaleen` (sprite.png ≤144×126 with transparency, common.png and sr.png 145×96, all `pixelize.py` output, ready for `--raw`). Designs, palettes and prompts: `tools/storyart/prompts/batch5-galecrest.md`. Review sheet: `tools/storyart/review/batch5-v1.png`.

| id | old name | new name | types | concept |
|---|---|---|---|---|
| 172 | Breezenut | **Spindrel** | Gale | mint ferret-dragon wind spirit with a pinwheel-rotor tail it hovers on |
| 173 | Stormstag | **Tempestrum** | Gale / Ember | hulking pearl-silver storm titan with a gold thunder drum grown into its back |
| 174 | Fluffseed | **Dandeleon** | Gale / Grove | lemon-yellow dandelion-lion: sleek armoured petal-plate head with two long swept-back petal horns and a green leaf gem, a ring of dandelion-flower petals as its mane, leafy green paws and back crest, and its tail ends in a white seed-clock puffball (both stages of the flower) |
| 175 | Shearhawk | **Origash** | Gale | white/ivory origami paper raptor-dragon (pale periwinkle/lavender-blue folds and shading, ink-navy creases, glowing cyan eye-line) with razor crease edges |
| 176 | Cirrobaleen | Cirrobaleen (kept) | Gale / Tide | guardian: dawn-rose sky whale with gold filigree, cloud mantle and an aqua water ribbon |

Code to-do (Claude): rename in `storyCreatures`, `fieldNotes`, the `storyArtReady` entries and the `STORY` list in `tools/storyart/import_art.py` **before** importing. Types are unchanged from the current `storyCreatures` entries. Field notes for the four renamed creatures should be rewritten to match the new concepts (the old notes describe a squirrel, stag, bunny and hawk). Suggested move flavour: Spindrel (Rotor Gust / Twister Spin), Tempestrum (Drumroll / Thunderclap Beat), Dandeleon (Seedstorm / Petal Roar), Origash (Paper Cut / Crease Dive), Cirrobaleen (Cloud Breach / Skytide).

```
# batch 5 (rename first: Breezenut→Spindrel, Stormstag→Tempestrum, Fluffseed→Dandeleon, Shearhawk→Origash)
python3 tools/storyart/import_art.py Spindrel    --raw --sprite tools/storyart/ready/172_Spindrel/sprite.png    --common tools/storyart/ready/172_Spindrel/common.png    --sr tools/storyart/ready/172_Spindrel/sr.png
python3 tools/storyart/import_art.py Tempestrum  --raw --sprite tools/storyart/ready/173_Tempestrum/sprite.png  --common tools/storyart/ready/173_Tempestrum/common.png  --sr tools/storyart/ready/173_Tempestrum/sr.png
python3 tools/storyart/import_art.py Dandeleon   --raw --sprite tools/storyart/ready/174_Dandeleon/sprite.png   --common tools/storyart/ready/174_Dandeleon/common.png   --sr tools/storyart/ready/174_Dandeleon/sr.png
python3 tools/storyart/import_art.py Origash     --raw --sprite tools/storyart/ready/175_Origash/sprite.png     --common tools/storyart/ready/175_Origash/common.png     --sr tools/storyart/ready/175_Origash/sr.png
python3 tools/storyart/import_art.py Cirrobaleen --raw --sprite tools/storyart/ready/176_Cirrobaleen/sprite.png --common tools/storyart/ready/176_Cirrobaleen/common.png --sr tools/storyart/ready/176_Cirrobaleen/sr.png
```

### Sprite style-3 redraw (Dec 7 2026)

All five battle sprites were redrawn in the roster-matched style 3 (`pixelize.py sprite --style 3`, see `prompts/sprite-style-v3.md`). Cards for Spindrel, Tempestrum and Cirrobaleen are unchanged; Dandeleon and Origash got new cards (below). Two design changes affect field notes:

- **Dandeleon**: redesigned so it no longer resembles a Jolteon-style spiky fox. It keeps the original sharp armoured petal-plate head (two long swept-back petal horns, green leaf gem on the brow, emerald eyes), but the neck mane is now a ring of blooming dandelion-flower petals, it has leafy green paws and a leaf cape/crest, and the white seed-clock is a puffball at the tip of its tail. Field note should say something like: "A ring of dandelion petals blooms around its neck; when it roars, the seed-clock on its tail bursts into a storm of seeds on the wind."
- **Origash**: main colour changed from cerulean (too close to Glazarch's turquoise) to **white/ivory folded paper with pale periwinkle and lavender-blue folds and shading and ink-navy creases**, so it reads as an air type. The glowing cyan eye-line stays as the Gale accent. (A crimson version was tried and rejected because it looked like a fire type.) Any field note that says "sky-blue/cerulean paper" should say "white paper", e.g. "It folded itself from sheets of sky-white paper; its crease edges cut like razors."
- **New cards**: Common and Super Rare cards for #174 Dandeleon and #175 Origash were redrawn to match the new sprites (`pixelize.py card --bright 0.2`, 145×96). Staged in `/workspace/storyart-b5/v3/174_Dandeleon/` and `175_Origash/` (`common.png`, `sr.png`), alongside the v3 sprites `/workspace/storyart-b5/v3/<id>_<Name>.png`. They replace the files in `ready/174_*` and `ready/175_*` when merged.

## Gods & Ancients drop (Dec 9 2026)

New categories: 2 gods (Solenthos, Ember; Thalassos, Tide) and 2 ancients (Osseodon, Stone/Ember; Gnathrok, Tide/Stone). The folders are `ready/Solenthos/`, `ready/Thalassos/`, `ready/Osseodon/` and `ready/Gnathrok/` (no print number in the folder name). Full notes, the type-coverage table for the gods and the suggested ids are in **`ready/GODS_ANCIENTS.md`**. Review sheet: `review/gods-ancients.png`.

**Round 2 (Dec 9 2026):** I added the four remaining gods (Dryanthos Grove, Petranos Stone, Aetheros Gale, Umbranos Dusk (both later replaced in round 3 by Anemos and Erebos)). **All six gods are now <type>/Aurora.** I also added four more ancients (Eurythrax, Odonyx, Glyptarra, Volaskink) and redrew Thalassos's SR/SIR and Osseodon's SR. See `ready/GODS_ANCIENTS.md` (ids #182-193, prints WB-431..454). Review: `review/gods-ancients.png`, `review/gods-round2.png`, `review/ancients-round2.png`.

**Round 3 (Dec 9 2026):** (1) **Signature pass:** all six gods' sprites, SRs and SIRs were redrawn so the gold ring halo (six gems, big type gem on top) and the single three-spired crown are the same and unmistakable on every god at sprite, SR and SIR size. Sheet: `review/gods-signature.png` (sprites at 3×, then labelled SR and SIR rows in the real card mock). (2) **Gale and Dusk gods redesigned** because they were too similar: **Anemos** (Gale, fuchsia storm-bird roc, `ready/Anemos/`) replaces Aetheros, and **Erebos** (Dusk, hooded jackal-faced night entity with a lantern, `ready/Erebos/`) replaces Umbranos. Old folders removed; ids #188/#189 and prints WB-443..446 stay the same slots. (3) **Ancient marker:** badge + border art and CSS suggestions in `ready/_ancient_badge/HANDOFF.md`, sheet `review/ancient-badge.png`. Notes in `ready/GODS_ANCIENTS.md`.
