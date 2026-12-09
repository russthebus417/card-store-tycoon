# New categories: Gods and Ancients (art drop, Dec 9 2026)

For Claude (code). These are **art only**. No game code or data was touched. Wiring is yours, and Russ approves before anything goes to main.

Russ: "I want to add a new set of gods and ancients into the game... Gods should have SIR and SR only (a sprite as well) and ancients should have common and SR, I'll decide on a few to get SIRs later. Let's try 2 of each for now." Later: **"There should be 1 god for each type eventually."**

These are two new creature **categories**, separate from the 151 roster and the 30 story creatures. Rarity, pack odds, where they show up (special packs, story rewards, wilds) and any `category` flag are your call and Russ's. Suggestions:
- **Gods:** a `category: "god"` flag. Prints exist **only** as SR and SIR (no C/U/R). They are the strongest creature of their type, about 220 HP, a bit above the story guardians (184-192) and Crownmorrow (208). They could pull only from a future "Divine"/rare pack or a summit-shrine reward. One god per type is planned, so the set grows to 6 (Grove, Ember, Tide, Stone, Gale, Dusk). Aurora already has Crownmorrow as its unique light.
- **Ancients:** a `category: "ancient"` flag. Prints are **Common + SR** now, and Russ may add SIRs for a few later. Lore: revived from fossils dug out of the six regions. They're heavy, tanky mid-tier creatures (about 140-150 HP), and could come from a "fossil revive" mechanic or their own pack.

## Gods: shared pantheon signature (keep this for every future god)
- A **thick gold halo ring** floats right behind the head and holds **six round gems**, one per well/type. The god's **own type gem is the big one at the top** of the ring (Solenthos red, Thalassos aqua).
- A **gold three-spired circlet crown** on the brow.
- A regal, upright silhouette: chest forward, head held high, a flowing cape element (a flame mane for Solenthos, manta fins for Thalassos).
- Name pattern: Greek-style, ending in **-os** (Solenthos, Thalassos). Future gods could follow it, e.g. a Grove god "Dryanthos" or a Stone god "Petranos".
- In SIRs, the halo is drawn as a blazing sun/moon disc behind the head.

## Type coverage for the gods

| Type | God so far |
|---|---|
| Grove | — (not yet) |
| Ember | **Solenthos** ✓ |
| Tide | **Thalassos** ✓ |
| Stone | — (not yet) |
| Gale | — (not yet) |
| Dusk | — (not yet) |
| Aurora | special seventh light (Crownmorrow only, no well). Probably no god, Russ to decide |

## Ancients: shared signature
Cracked stone and fossil-bone armour (as if freshly cut from rock), plus a **glowing crack seam** where the revival energy shows through (turquoise for Osseodon, aqua for Gnathrok). They're kept clearly apart from #170 Ambryx (the amber fossil skeleton): ancients are living revived beasts in tan/steel, not amber skeletons.

## Suggested numbering (change freely)
- Creature ids: #182 Solenthos, #183 Thalassos, #184 Osseodon, #185 Gnathrok (after the story block 152-181).
- Prints (431+ are unused in `illustratedPrints` today):

| Creature | Print | Tier | File |
|---|---|---|---|
| Solenthos | WB-431 | SR | `ready/Solenthos/sr.png` |
| Solenthos | WB-432 | SIR (fullArtShift .017) | `ready/Solenthos/sir.png` |
| Thalassos | WB-433 | SR | `ready/Thalassos/sr.png` |
| Thalassos | WB-434 | SIR (fullArtShift .017) | `ready/Thalassos/sir.png` |
| Osseodon | WB-435 | C | `ready/Osseodon/common.png` |
| Osseodon | WB-436 | SR | `ready/Osseodon/sr.png` |
| Gnathrok | WB-437 | C | `ready/Gnathrok/common.png` |
| Gnathrok | WB-438 | SR | `ready/Gnathrok/sr.png` |

## File specs (same as the story drop)
- `sprite.png`: battle sprite, style 3 (`pixelize.py sprite --style 3`, sat 1.18), at most 144×126, binary alpha, faces right. Put it in `assets/wildbound/battle/<id>.webp` like the others.
- `common.png` / `sr.png`: 145×96 card art (`pixelize.py card --bright 0.2`, 56 colours). Story C/SR prints use the same format.
- `sir.png`: 384×538 RGB, re-pixelated to the original SIR metrics (`pixelize.py sir`). Solenthos: 136k colours, flat .267, block 35.7, clump 2.09, crisp .781. Thalassos: 124k, .287, 39.2, 2.40, .775. All within the WB-171/327-330 ranges. Framed for `fullArtShift: .017` (face y≈60-340, body within y≈55-380). Convert to WebP data URIs for `illustratedPrints` like the existing SIRs.
- `import_art.py` only knows story names (`STORY` list). For these you'll need to add them to the roster first, or copy the files by hand with `--raw` semantics (lossless copy).

## Holo foil note
The SIR holo `mix-blend-mode: color` layer turns Solenthos's scarlet body toward brown/olive on the card. The art itself is red (compare `sir.png` with `review/gods-ancients.png`). It's the same foil issue noted for Surgemare/Forgemaw. Lowering the foil opacity for `[data-rarity=SIR]` or switching it to `soft-light` would fix every warm SIR at once. That's a CSS decision for you and Russ.

Review sheet (sprites next to Mosskip at 3×, plus every card in the real card CSS): `tools/storyart/review/gods-ancients.png`. Prompts and design notes: `tools/storyart/prompts/gods-ancients.md`. Per-creature details are in each folder's `HANDOFF.md`.
