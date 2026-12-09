# Wellspring Rare Pack: new pack art (art only)

Branch `claude/wellspring-pack-art` (from origin/main cf1ec7f). Nothing in `index.html` is changed on this branch.
Comparison sheet: `wellspring-pack-comparison.png`.

## How packs are drawn today (index.html, line numbers on cf1ec7f)
- Every sealed product is drawn on a 300x420 canvas by `Ji()` (l.15239) -> `rawCardRender()` (l.14845) -> `cS()` (l.14323), then scaled
  to the size the screen asks for (shop tile 120x150 `packTile` l.40680, rip animation 150x210 `ripNext` l.42033, inventory 88x124,
  inspect 300x420). Output is a PNG data URL. 3D shelf (WaxCase pips) uses the same sealed card image. Reward popups (`offerOpen`
  l.64952, `packLabel` l.64950) are text only, no pack image.
- Sports brands (fleetwood, topline, sandlot, donmore, neon) use real pixel art: `sportsWrapperArt` (l.14222), 177x323 RGBA, <=256 colours,
  stored as `[palette_b64 (RGBA x N), runs_b64 (count,index pairs)]`, decoded by `sportsWrapperCanvas()` (l.14231) and drawn by
  `drawSportsWrapper()` (l.14252) nearest-neighbour at min(w*.86/177, h*.91/323) = 1.18x on the 300x420 canvas.
- Wildbound packs are NOT pixel art. They go through the generic drawn fallback in `cS()` (dark green gradient, diagonal stripes, gold
  "WILDBOUND" text, crest from `Wildbound.drawCrest` l.49914, and a black "PACK / 5 CARDS" plate).
- The Wellspring Rare Pack (`wellsRarePack`, l.11555, id `wildbound-wells-rare`, const `RARE_PACK` l.56146) has NO art of its own. It renders
  pixel-for-pixel the same as the Wildbound Booster (verified by rendering both: identical). `productFormat()` (l.14147) only sees "PACK".
- Rip animation CSS: `.rip-top` is clipped to the top 23% of the image (the tear line), `.rip-bottom` the rest. The new art keeps the title
  band inside that top 23%, so the torn-off strip reads as "WILDBOUND".

## What was made
Three wrappers, native 177x323 RGBA (same silhouette as the sports wrappers: copied alpha, crimped ends), ~84 colours each, plus the
exact `[palette_b64, runs_b64]` encoding that goes into `sportsWrapperArt`:

| concept | png | encoded | idea |
|---|---|---|---|
| A Grove Well | `wellspring-rare-a-grove-well.png` | `.enc.json` | teal/green + gold, Pebblewell on a mossy well, pillar of light (closest to the Wildbound booster palette) |
| B Moonlit Deep | `wellspring-rare-b-moonlit-deep.png` | `.enc.json` | navy/silver, Lumiathan rising from a glowing spring under a full moon |
| C Golden Dawn | `wellspring-rare-c-golden-dawn.png` | `.enc.json` | gold-foil wrapper, Augurion over a golden fountain, plum lettering (stands out most from every other pack) |

`ingame/*.png` are the real in-game 300x420 renders (made by the game's own `Ji()` with the art patched in).
`source/` holds the raw AI renders (864x1152), `make_pack.py` (builds a wrapper from a raw render; frame, crimps, sparkles and lettering are
drawn in PIL, so the text is crisp, not AI text) and `silhouette.png`.

Text matches the existing packs: brand name on top ("WILDBOUND"), footer text ("WELLSPRING / RARE PACK" instead of "TRADING CARDS").

## How to swap it in (code is Claude's call; 3 small edits)
Quick way: `python3 tools/storyart/packs/swap_in.py A` (or B / C) applies exactly the edits below to `index.html`. It refuses to run twice.

1. Add the art as the first key of `sportsWrapperArt` (l.14222): `wellspring: ["<palette_b64>", "<runs_b64>"],` (contents of the chosen `.enc.json`, about 80 KB).
2. Add a helper above `cS()`:
   `function isWellspringRarePack(n){ const p = B.packs[n.packId] || n; return p.id === "wildbound-wells-rare" || /wellspring rare/i.test(p.name || n.name || ""); }`
   The shop tile and rip animation call `Ji()` with only `name` (no `packId`), real sealed items have `packId`, so both checks are needed.
3. In `cS()` (l.14323) add at the top: `if (isWellspringRarePack(n) && Object.hasOwn(sportsWrapperArt, "wellspring")) { drawSportsWrapper(t, e, i, n, "wellspring"); return; }`
   and give `drawSportsWrapper(ctx, width, height, product, artKey)` (l.14252) the line `const art = sportsWrapperCanvas(artKey || brand);`.
The Wildbound Booster and the bulk boxes keep the current drawn look.

Verified: patched copy of index.html loads with no page errors and `Ji()` returns the new wrapper at 300x420, 120x150 and 150x210.

## Notes
- Shop tile: `Ji(..., 120, 150)` squashes the 300x420 canvas to 0.8 aspect (all packs, existing behaviour); `.product-art` then letterboxes to 100px high. Not touched.
- The pack is sold nowhere (reward only), so the "Wilds Warden prize" tile label stays as is.
- Pebblewell (concept A) is the cutest of the three; B and C are the more "powerful creature" reads.
