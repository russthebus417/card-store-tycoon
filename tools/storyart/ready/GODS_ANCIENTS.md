# New categories: Gods and Ancients (art drop, Dec 9 2026, rounds 1-3)

For Claude (code). These are **art only**. No game code or data was touched. Wiring is yours, and Russ approves before anything goes to main.

Russ: "I want to add a new set of gods and ancients into the game... Gods should have SIR and SR only (a sprite as well) and ancients should have common and SR, I'll decide on a few to get SIRs later." Later: **"There should be 1 god for each type eventually."** and **"The gods should all be dual type with aurora."** Round 2 (Dec 9) completes all six gods and adds four more ancients. **Round 3:** the halo/crown signature was redrawn to be identical on every god (sprite, SR and SIR), the Gale and Dusk gods were redesigned as **Anemos** and **Erebos** (the first versions were too similar), and ancients got a badge/border marker (`ready/_ancient_badge/`).

These are two new creature **categories**, separate from the 151 roster and the 30 story creatures. Rarity, pack odds, where they show up (special packs, story rewards, wilds) and any `category` flag are your call and Russ's. Suggestions:
- **Gods:** a `category: "god"` flag. Prints exist **only** as SR and SIR (no C/U/R). They are the strongest creature of their type, about 220 HP, a bit above the story guardians (184-192) and Crownmorrow (208). They could pull only from a future "Divine"/rare pack or a summit-shrine reward (the Aurora Summit fits the Aurora secondary type). All six are drawn (Grove, Ember, Tide, Stone, Gale, Dusk), and each is <type>/Aurora.
- **Ancients:** a `category: "ancient"` flag. Prints are **Common + SR** now, and Russ may add SIRs for a few later. Lore: revived from fossils dug out of the six regions. The formidable ones are heavy mid-tier creatures (about 130-150 HP). The docile/skittish ones (Glyptarra, Volaskink) are light early-game creatures (about 90-115 HP), and could come from a "fossil revive" mechanic or their own pack.

## Gods: shared pantheon signature (keep this for every future god)
Russ: "Gods were supposed to have an SR and an SIR. If you're dropping the halo/crown idea drop it for all of them." We **kept** it and made it consistent: every god now has the *same* halo and crown in the sprite, the SR and the SIR.
- **Dual type:** every god is **<its type> / Aurora**. Aurora (the seventh light where all six currents meet) is the shared secondary type of the whole pantheon.
- **Halo:** a **thick, complete, round gold ring** (dark outline, bright highlight) standing upright **behind the head and centred on it**, outer diameter about 1.7-2× the head length. It has **six round gems** at 60° spacing: the god's **own type gem is big at the top** (Solenthos red, Thalassos aqua, Dryanthos green, Petranos orange topaz, Anemos sky-blue, Erebos violet) and the other five types' gems sit around it. The ring is never hidden by wings, antlers, horns or the head (Dryanthos's antlers and Petranos's horn were trimmed back for that).
- **Crown:** a **single gold three-spired crown** with a gem in the god's type colour, sitting on the head in front of the halo (Dryanthos: between the antlers; Erebos: between the ears; Petranos: on the skull, not a second one floating in the ring).
- A regal, upright silhouette and a cape element (flame mane, manta fins, leaf-and-vine cape, stone mantle, tail streamers, starry cloak).
- Name pattern: Greek-style, ending in **-os**.
- In SR/SIR art the halo is a real ring, not a glow disc, and the skies carry a faint **teal-violet aurora shimmer** (the Aurora accent).
- Body plans are deliberately varied and now clearly distinct silhouettes: hooved qilin quadruped (Solenthos), legless coiled sea serpent (Thalassos), standing two-legged elk monarch (Dryanthos), heavy marble behemoth (Petranos), **airborne spread-wing storm bird (Anemos)**, **slim hovering hooded cloak figure (Erebos)**.
- Reference diagrams used while drawing (programmatic ring+gems+crown on a grey head) are in my work folder, not the repo; the rule above is enough to recreate them.

### Round 3: Gale and Dusk redesign
- **Anemos** (Gale/Aurora) replaces Aetheros (a two-winged griffin): a pure **storm bird / roc**, hot fuchsia-pink with white lightning-streaked wingtips and three ribbon tail streamers, airborne with wings fully spread. Sky-blue top gem.
- **Erebos** (Dusk/Aurora) replaces Umbranos (a seated winged panther): a **hooded night entity**, a tapering starry indigo cloak that frays into mist, a pale-silver **jackal** face with tall ears through the hood, glowing violet eyes, a floating lantern in one hand, **no wings, no cat**. Violet top gem.
- Silhouette check against the others: qilin (horizontal quadruped), serpent (coil), elk king (broad standing biped), marble beast (low heavy block), roc (wide X-shaped wings), cloak (tall thin triangle).

### Round 4: action SIRs
Russ: "There needs to be some more action in the SIRs. Too similar pose to the SR." All six god SIRs were redrawn as action shots of the god's signature move, from a different camera angle and pose than its SR: Solenthos rears and breathes fire under an eclipse (Eclipse Halo), Thalassos bursts out of a whirlpool (Abyssal Crown), Dryanthos lunges as roots erupt (World-Tree Bloom), Petranos charges head-on through erupting crystals (Geode Cataclysm), Anemos strikes talons-first down a tornado (Eye of the Cyclone), and Erebos sweeps forward pulling the stars into its lantern (Starless Eclipse). The halo and crown are unchanged. All six SIRs are inside the original metric ranges. Round 5 fixed two of them after Russ's feedback: Solenthos's flame now starts inside its open jaws as one connected stream, and Thalassos is a side-on diagonal lunge with its full-length S-coiled body (matching the SR and sprite). Sheet: `review/gods-sir-action.png` (SR | old SIR | new SIR per god); `review/gods-sir-fix2.png` (round 5 fixes); `review/gods-sir-holo-vs-plain.png` (holo vs plain).

## Type coverage for the gods

| Type | God | Main colour |
|---|---|---|
| Grove | **Dryanthos** ✓ (Grove/Aurora) | jade-emerald |
| Ember | **Solenthos** ✓ (Ember/Aurora) | vermilion-scarlet |
| Tide | **Thalassos** ✓ (Tide/Aurora) | aquamarine |
| Stone | **Petranos** ✓ (Stone/Aurora) | white marble, gold veins, amethyst |
| Gale | **Anemos** ✓ (Gale/Aurora) | hot fuchsia-pink, white wingtips |
| Dusk | **Erebos** ✓ (Dusk/Aurora) | indigo-midnight cloak, silver stars, violet gem |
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

**Marker:** Russ asked for "some kind of tag or marking on the card or border to let you know it's an ancient". Art + CSS options are in `ready/_ancient_badge/` (ammonite-spiral badge PNGs at 16/24/32 px, corner-crack PNGs, and CSS for a name-bar badge, an art-corner medallion, an "ANCIENT" ribbon and a bone/stone art frame). One class on the card root (`wb-ancient`) drives it. Sheet: `review/ancient-badge.png` (Osseodon and Glyptarra, Common and SR). Nothing is wired; it's Claude's and Russ's call which option to use.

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
| 188 | Anemos | God (Gale/Aurora) | SR WB-443 · SIR WB-444 |
| 189 | Erebos | God (Dusk/Aurora) | SR WB-445 · SIR WB-446 |
| 190 | Eurythrax | Ancient | C WB-447 · SR WB-448 |
| 191 | Odonyx | Ancient | C WB-449 · SR WB-450 |
| 192 | Glyptarra | Ancient | C WB-451 · SR WB-452 |
| 193 | Volaskink | Ancient | C WB-453 · SR WB-454 |

All SIRs use `fullArtShift: .017` (`sirFraming[432/434/440/442/444/446] = .017`). Files are `ready/<Name>/sprite.png`, plus `sr.png` + `sir.png` (gods) or `common.png` + `sr.png` (ancients).

## File specs (same as the story drop)
- `sprite.png`: battle sprite, style 3 (`pixelize.py sprite --style 3`, sat 1.18), at most 144×126, binary alpha, faces right. Put it in `assets/wildbound/battle/<id>.webp` like the others.
- `common.png` / `sr.png`: 145×96 card art (`pixelize.py card --bright 0.2`, 56 colours). Story C/SR prints use the same format.
- `sir.png`: 384×538 RGB, re-pixelated to the original SIR metrics (`pixelize.py sir`). Every SIR lands inside the original ranges (colours 111k-141k, flat .206-.322, block 30.9-42.1, clump 1.86-2.59, crisp .753-.798), (the round-4 action SIRs all land inside, including Thalassos). Per-god numbers are in each HANDOFF. Framed for `fullArtShift: .017` (face y≈60-340, body within y≈55-380). Convert to WebP data URIs for `illustratedPrints` like the existing SIRs.
- `import_art.py` only knows story names (`STORY` list). For these you'll need to add them to the roster first, or copy the files by hand with `--raw` semantics (lossless copy).

## Holo foil note
The SIR holo `mix-blend-mode: color` layer re-hues every SIR: Solenthos's scarlet goes brown/olive, Dryanthos's jade and Petranos's white marble wash out toward grey-teal, and Anemos's fuchsia shifts purple. **The foil also dulls the gold ring and the gems** (the ring reads grey-olive and the top gem goes dark), but the ring shape and the crown stay clear. That's the one place the signature is weaker than on the sprite and SR. The art itself is red (compare `sir.png` with `review/gods-ancients.png`). It's the same foil issue noted for Surgemare/Forgemaw. Lowering the foil opacity for `[data-rarity=SIR]` or switching it to `soft-light` would fix every warm SIR at once. That's a CSS decision for you and Russ.

Review sheets (sprites next to Mosskip at 3×, plus every card in the real card CSS): **`tools/storyart/review/gods-ancients.png`** (all 6 gods + 6 ancients), **`review/gods-signature.png`** (the six gods' sprites at 3× plus labelled SR and SIR rows; the best place to judge the halo/crown consistency), `review/gods-round2.png` (4 new gods, plus the fixed Thalassos/Osseodon cards next to the old ones), `review/ancients-round2.png` (4 new ancients). Prompts and design notes: `tools/storyart/prompts/gods-ancients.md`. Per-creature details are in each folder's `HANDOFF.md`.


**Ancient marker decision (Dec 9, 2026):** Russ picked the recommended combo (name-bar badge + bone/stone art frame + one crack corner). See `_ancient_badge/HANDOFF.md`.

## Holo vs plain SIR (Russ: "Be sure there are non holo versions of these SIRs too")
**`sir.png` is the plain art. It has no foil baked in.** The holo look is pure CSS: `.wb-card[data-finish="holo"] .wb-art-frame::after` (and the full-art variant, `.wb-card.wb-full-art[data-finish="holo"] .wb-art-frame::after`) paints a rainbow gradient with `mix-blend-mode: color` over the art. So a non-holo variant just means rendering the same card with `data-finish="standard"` (no foil layer, no "Holo Foil" label). Nothing needs to be redrawn.
- Renders (card mock, foil on and off, plus the raw art): `tools/storyart/review/gods-sir-nonholo/<Name>_sir_holo.png`, `<Name>_sir_plain.png`, `<Name>_sir_art.png`. Sheet: `review/gods-sir-holo-vs-plain.png` (holo on top, plain below). The plain versions show the true colours: Solenthos stays scarlet, Anemos stays fuchsia, the halo stays gold and the gems keep their colours.
- **How the game could offer both** (as of this branch, `index.html` forces every full-art print to holo: `print.fullArtShift ? "holo" : finish` at about lines 40154, 40171, 41257, 45182, 47455, 48019 and 54810, `finish: print.fullArtShift ? ["holo"] : ["standard","reverse","holo"]` at about 40145, and `fullArtShift` also zeroes the holo price multiplier at 10357). To add a plain SIR: let SIR prints use the same finish list as other prints, e.g. `(print.fullArtShift ? ["standard","holo"] : ["standard","reverse","holo"])`, and replace each `print.fullArtShift ? "holo" : finish` with `finish` (default `"holo"` for SIR pulls if you want the current behaviour to stay the default). The plain card then just gets `data-finish="standard"`; `.wb-card.wb-full-art` already styles the art/frame without the foil, so no new CSS is required. Price it like the standard finish times the SIR rarity (not the holo multiplier). The collection tag, the "Holo" label (about 40076/40955/41343/56053) and the ghost/variant keys (40145-40175) need the same one-line change. A cheaper alternative is a collection toggle that adds `data-finish="standard"` to a SIR the player owns (a cosmetic "foil off" switch). Both use the same `sir.png`. I did not touch `index.html`.

