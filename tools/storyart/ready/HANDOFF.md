# Story art handoff: batch 1 (Mossgate) final + batch 2 (Tidewater) v1

For Claude (code). The art side is finished art files plus the text below. **I did not touch the game code or data** for this drop. Wiring it in (names, types, field notes, moves, import) is yours. Russ still approves before anything goes to main.

Every folder holds finished `tools/storyart/pixelize.py` output, ready for `import_art.py --raw`:
- `sprite.png`: battle sprite, at most 144×126, with transparency
- `common.png`: Common card art, 145×96
- `sr.png`: Super Rare card art, 145×96

Print ids: Common = 340 + n and SR = 370 + n, where n is the story index (creature id − 151).

Review sheets: `tools/storyart/review/batch1-bright.png` (brightened #153 and #154, before and after, next to Mosskip) and `tools/storyart/review/batch2-v1.png` (Tidewater).

## Status

- **Batch 1 is already imported in commit `4a03f7c`.** That covers names, field notes, the "art ready" list, sprites and prints for 152–156. The exception is the **brightened #153 Briarbore and #154 Dolmaroth**: the files in `ready/153_Briarbore/` and `ready/154_Dolmaroth/` replace what is in the game now. Re-import just those two (commands below).
- `ready/152_Pebblewell`, `155_Thistleroll` and `156_Oakengale` are copies of what is already in the game, pulled from `assets/` and `illustratedPrints`. They are here so the folder is complete. **No need to re-import them.**
- **Batch 2 is not imported.** Three creatures are renamed, so update `storyCreatures`, `fieldNotes`, the `storyArtReady` entries and the `STORY` list in `tools/storyart/import_art.py` (line ~37, which still says "Pearlpaddle", "Foamare", "Tidecroon") **before** running the imports. `import_art.py` looks the creature id up with `STORY.index(name)`.

## Import commands (run from the repo root)

```
# batch 1: brightened re-import (only these two)
python3 tools/storyart/import_art.py Briarbore  --raw --sprite tools/storyart/ready/153_Briarbore/sprite.png  --common tools/storyart/ready/153_Briarbore/common.png  --sr tools/storyart/ready/153_Briarbore/sr.png
python3 tools/storyart/import_art.py Dolmaroth  --raw --sprite tools/storyart/ready/154_Dolmaroth/sprite.png  --common tools/storyart/ready/154_Dolmaroth/common.png  --sr tools/storyart/ready/154_Dolmaroth/sr.png

# batch 2 (rename first: Pearlpaddle→Pearlward, Foamare→Surgemare, Tidecroon→Conchorus)
python3 tools/storyart/import_art.py Pearlward  --raw --sprite tools/storyart/ready/157_Pearlward/sprite.png  --common tools/storyart/ready/157_Pearlward/common.png  --sr tools/storyart/ready/157_Pearlward/sr.png
python3 tools/storyart/import_art.py Beaconclaw --raw --sprite tools/storyart/ready/158_Beaconclaw/sprite.png --common tools/storyart/ready/158_Beaconclaw/common.png --sr tools/storyart/ready/158_Beaconclaw/sr.png
python3 tools/storyart/import_art.py Surgemare  --raw --sprite tools/storyart/ready/159_Surgemare/sprite.png  --common tools/storyart/ready/159_Surgemare/common.png  --sr tools/storyart/ready/159_Surgemare/sr.png
python3 tools/storyart/import_art.py Conchorus  --raw --sprite tools/storyart/ready/160_Conchorus/sprite.png  --common tools/storyart/ready/160_Conchorus/common.png  --sr tools/storyart/ready/160_Conchorus/sr.png
python3 tools/storyart/import_art.py Lumiathan  --raw --sprite tools/storyart/ready/161_Lumiathan/sprite.png  --common tools/storyart/ready/161_Lumiathan/common.png  --sr tools/storyart/ready/161_Lumiathan/sr.png
```

## Creatures

| id | name (old) | types | prints C / SR | field note |
|---|---|---|---|---|
| 152 | Pebblewell | Grove / Tide | 341 / 371 | (in game, unchanged) |
| 153 | Briarbore | Grove | 342 / 372 | (in game since 4a03f7c) "Charges straight through the thickest thorn walls behind its spiral horn, its bark plates shrugging off every bramble. Foragers follow its tunnels for the berries that ripen in its back-nest." |
| 154 | Dolmaroth (was Hengehop) | Grove / Stone | 343 / 373 | (in game since 4a03f7c) "Its back carries the standing stones of a forgotten circle. When a flower is about to bloom it goes still, and its runes glow until the petals open." |
| 155 | Thistleroll | Grove | 344 / 374 | (in game, unchanged) |
| 156 | Oakengale | Grove / Gale, guardian | 345 / 375 | (in game, unchanged) |
| 157 | **Pearlward** (was Pearlpaddle) | Tide | 346 / 376 | "Guards the Tidewater pearl beds. When it opens its scallop breastplate, the pearl's light can be seen from the far shore." |
| 158 | Beaconclaw (kept) | Tide / Ember | 347 / 377 | "A walking sea fortress. On storm nights its lighthouse blazes and its claws glow like forge coals, and no ship it watches over has ever been lost." |
| 159 | **Surgemare** (was Foamare) | Tide / Gale | 348 / 378 | "Born where a storm wave breaks under a full moon. It runs the crests ahead of the weather, and sailors who see it head for harbour." |
| 160 | **Conchorus** (was Tidecroon) | Tide | 349 / 379 | "Its conch horns carry its song across the whole bay. Each morning it sings, and the tide comes in to answer." |
| 161 | Lumiathan (kept) | Tide / Dusk, guardian | 350 / 380 | "Tidewater's ancient guardian. It rises from the deep under the full moon, and when its spots blaze the whole bay glows with it." |

Types and HP are unchanged from the current `storyCreatures`. Name checks: no clash with the 151 roster, batch 1 or the other renames. "Nacreward" was dropped because it echoes Velnacre.

## Suggestions (code side, your call / Russ's call)

- **Dolmaroth (#154) needs stronger moves.** It still has the old Hengehop set, "Spore Bump" (30) and "Lichen Lull" (46), which sound mild for a stone guardian behemoth. Ideas: "Rune Stomp", "Henge Quake", "Standing Stone Slam".
- **The batch 2 redesigns are all big, powerful creatures now**, so the old cute move names may not fit. Check them: Pearlward (pearl light, shell guard), Beaconclaw (molten pincers, beacon beam), Surgemare (wave-crest charge, storm gallop), Conchorus (tide song, conch roar), Lumiathan (abyssal glow, moonlit whirlpool).
- Tidecroon was 142 HP and is now a massive beast (Conchorus). Its HP may deserve a look. Same for Pearlpaddle's 116 now that it is a guardian-type design.
- `pixelize.py` gained `--bright` (art-side tool, committed alongside). It doesn't affect the game.
