# New categories: Gods and Ancients (art drop, Dec 9 2026, rounds 1-2)

For Claude (code). These are **art only**. No game code or data was touched. Wiring is yours, and Russ approves before anything goes to main.

Russ: "I want to add a new set of gods and ancients into the game... Gods should have SIR and SR only (a sprite as well) and ancients should have common and SR, I'll decide on a few to get SIRs later." Later: **"There should be 1 god for each type eventually."** and **"The gods should all be dual type with aurora."** Round 2 (Dec 9) completes all six gods and adds four more ancients.

These are two new creature **categories**, separate from the 151 roster and the 30 story creatures. Rarity, pack odds, where they show up (special packs, story rewards, wilds) and any `category` flag are your call and Russ's. Suggestions:
- **Gods:** a `category: "god"` flag. Prints exist **only** as SR and SIR (no C/U/R). They are the strongest creature of their type, about 220 HP, a bit above the story guardians (184-192) and Crownmorrow (208). They could pull only from a future "Divine"/rare pack or a summit-shrine reward (the Aurora Summit fits the Aurora secondary type). All six are now drawn (Grove, Ember, Tide, Stone, Gale, Dusk), and each is <type>/Aurora.
- **Ancients:** a `category: "ancient"` flag. Prints are **Common + SR** now, and Russ may add SIRs for a few later. Lore: revived from fossils dug out of the six regions. The formidable ones are heavy mid-tier creatures (about 130-150 HP). The docile/skittish ones (Glyptarra, Volaskink) are light early-game creatures (about 90-115 HP), and could come from a "fossil revive" mechanic or their own pack.

## Gods: shared pantheon signature (keep this for every future god)
- **Dual type:** every god is **<its type> / Aurora**. Russ: "The gods should all be dual type with aurora." Aurora (the seventh light where all six currents meet) is the shared secondary type of the whole pantheon.
- A **thick gold halo ring** floats right behind the head and holds **six round gems**, one per well/type. The god's **own type gem is the big one at the top** of the ring (Solenthos red, Thalassos aqua, Dryanthos green, Petranos orange topaz, Aetheros sky-blue, Umbranos violet).
- A **gold three-spired circlet crown** on the brow.
- A regal, upright silhouette: chest forward, head high, and a cape element (flame mane, manta fins, leaf-and-vine cape, stone mantle, ribbon tail, folded wings).
- Name pattern: Greek-style, ending in **-os**.
- In SR/SIR art, the halo glows like a sun or moon disc behind the head. **Aurora accent:** the round-2 gods' SR and SIR skies all carry a teal-violet aurora shimmer. Solenthos's and Thalassos's SIRs already had aurora skies, so they weren't redone for this.
- Body plans are deliberately varied: qilin quadruped (Solenthos), legless sea serpent (Thalassos), biped monarch (Dryanthos), marble behemoth (Petranos), griffin-shaped flier (Aetheros), seated winged panther (Umbranos).

## Type coverage for the gods

| Type | God | Main colour |
|---|---|---|
| Grove | **Dryanthos** ✓ (Grove/Aurora) | jade-emerald |
| Ember | **Solenthos** ✓ (Ember/Aurora) | vermilion-scarlet |
| Tide | **Thalassos** ✓ (Tide/Aurora) | aquamarine |
| Stone | **Petranos** ✓ (Stone/Aurora) | white marble, gold veins, amethyst |
| Gale | **Aetheros** ✓ (Gale/Aurora) | fuchsia-rose |
| Dusk | **Umbranos** ✓ (Dusk/Aurora) | ink-black, silver stars, violet wings |
| Aurora | **no separate god.** Aurora is the shared secondary type of the whole pantheon. ⚠ *This is an assumption for Russ to confirm.* Crownmorrow stays Aurora's unique creature. | — |

**Code note:** Aurora isn't in `typeChart` today (it gets neutral 1× both ways), so a god's Aurora half adds no weakness or resistance unless Russ wants it to. In the card mock, Aurora shows as a second family pill using the Aurora colours from `families` (`#345762 / #b5eef0 / #ffe1a6`).

## Ancients: shared signature
Cracked stone and fossil-bone armour (as if freshly cut from rock), plus a **glowing crack seam** where the revival energy shows through, a different colour for each ancient. They're kept clearly apart from #170 Ambryx (the amber fossil skeleton): ancients are living revived creatures, not amber skeletons. Russ: "Some ancients should be less formidable looking," so the set mixes fierce ones with small, calm ones.

| Ancient | Type | Temperament | Main colour | Body plan |
|---|---|---|---|---|
| Osseodon | Stone / Ember | formidable | sandstone tan, teal sail | sail-backed reptile |
| Gnathrok | Tide / Stone | formidable | gunmetal blue, bone | walking armoured fish |
| Eurythrax | Dusk / Tide | formidable | plum-purple, bone | giant sea scorpion |
| Odonyx | Grove / Gale | formidable | copper-bronze, lime glow | giant predator dragonfly |
| Glyptarra | Grove / Stone | docile | sage-green dome, gold seams | small domed grazer (glyptodont-like) |
| Volaskink | Ember / Gale | skittish | cream bone, coral sails | small gliding lizard |

Sprites all fill the 144×126 box like every roster sprite. If Russ wants the docile ones to read smaller in battle, that's a render-scale choice in code.

## Suggested numbering (change freely)
Creature ids continue after the story block 152-181. Prints from 431 up are unused in `illustratedPrints` today.

| # | Creature | Category | Prints |
|---|---|---|---|
| 182 | Solenthos | God (Ember/Aurora) | SR WB-431 · SIR WB-432 |
| 183 | Thalassos | God (Tide/Aurora) | SR WB-433 · SIR WB-434 |
| 184 | Osseodon | Ancient | C WB-435 · SR WB-436 |
| 185 | Gnathrok | Ancient | C WB-437 · SR WB-438 |
| 186 | Dryanthos | God (Grove/Aurora) | SR WB-439 · SIR WB-440 |
| 187 | Petranos | God (Stone/Aurora) | SR WB-441 · SIR WB-442 |
| 188 | Aetheros | God (Gale/Aurora) | SR WB-443 · SIR WB-444 |
| 189 | Umbranos | God (Dusk/Aurora) | SR WB-445 · SIR WB-446 |
| 190 | Eurythrax | Ancient | C WB-447 · SR WB-448 |
| 191 | Odonyx | Ancient | C WB-449 · SR WB-450 |
| 192 | Glyptarra | Ancient | C WB-451 · SR WB-452 |
| 193 | Volaskink | Ancient | C WB-453 · SR WB-454 |

All SIRs use `fullArtShift: .017` (`sirFraming[432/434/440/442/444/446] = .017`). Files are `ready/<Name>/sprite.png`, plus `sr.png` + `sir.png` (gods) or `common.png` + `sr.png` (ancients).

## File specs (same as the story drop)
- `sprite.png`: battle sprite, style 3 (`pixelize.py sprite --style 3`, sat 1.18), at most 144×126, binary alpha, faces right. Put it in `assets/wildbound/battle/<id>.webp` like the others.
- `common.png` / `sr.png`: 145×96 card art (`pixelize.py card --bright 0.2`, 56 colours). Story C/SR prints use the same format.
- `sir.png`: 384×538 RGB, re-pixelated to the original SIR metrics (`pixelize.py sir`). Every SIR (all six gods) lands inside every original range (colours 126k-138k, flat .26-.30, block 31.8-36.2, clump 1.95-2.32, crisp .77-.79). All within the WB-171/327-330 ranges. Framed for `fullArtShift: .017` (face y≈60-340, body within y≈55-380). Convert to WebP data URIs for `illustratedPrints` like the existing SIRs.
- `import_art.py` only knows story names (`STORY` list). For these you'll need to add them to the roster first, or copy the files by hand with `--raw` semantics (lossless copy).

## Holo foil note
The SIR holo `mix-blend-mode: color` layer re-hues every SIR: Solenthos's scarlet goes brown/olive, Dryanthos's jade and Petranos's white marble wash out toward grey-teal, and Aetheros's fuchsia shifts purple. The art itself is red (compare `sir.png` with `review/gods-ancients.png`). It's the same foil issue noted for Surgemare/Forgemaw. Lowering the foil opacity for `[data-rarity=SIR]` or switching it to `soft-light` would fix every warm SIR at once. That's a CSS decision for you and Russ.

Review sheets (sprites next to Mosskip at 3×, plus every card in the real card CSS): **`tools/storyart/review/gods-ancients.png`** (all 6 gods + 6 ancients), `review/gods-round2.png` (4 new gods, plus the fixed Thalassos/Osseodon cards next to the old ones), `review/ancients-round2.png` (4 new ancients). Prompts and design notes: `tools/storyart/prompts/gods-ancients.md`. Per-creature details are in each folder's `HANDOFF.md`.
