# Ancient marker: badge + border accent (art + CSS suggestions, nothing wired)

Russ: "Can ancients have some kind of tag or marking on the card or border to let you know it's an ancient."

**Review sheet:** `tools/storyart/review/ancient-badge.png`. It shows Osseodon and Glyptarra, Common and SR, in the real card CSS (patched copy of `game.css` in the mock only; `index.html` untouched), in 3 placement options plus a recommended combo. These cards are all non-full-art (C/SR). The same CSS also works on an ancient SIR, because every selector hangs off the card root.

## Assets (all native-pixel PNGs; show with `image-rendering: pixelated`)
| File | Size | Use |
|---|---|---|
| `ancient-badge-24.png` | 24×24 | **main badge**: a coiled ammonite-fossil spiral in sandstone and bone, with a thin glowing turquoise revival crack (the same "crack seam" that is the Ancients' shared signature). Dark `#2a1c14` outline like the sprites. |
| `ancient-badge-16.png` | 16×16 | smaller variant for tiny cards / the collection grid / list rows |
| `ancient-badge-32.png` | 32×32 | larger variant for the card-zoom modal and the pack-reveal card |
| `ancient-crack-tl.png`, `ancient-crack-br.png` | 32×32 | optional decorative crack that runs in from the card's top-left / bottom-right corner (transparent PNG, dark outline + teal glow) |
| `make_badge.py` | | the generator (re-run to tweak the palette/size: `python3 make_badge.py`) |

Suggested home: `assets/wildbound/ui/` (new folder), e.g. `assets/wildbound/ui/ancient-badge-24.png`. Convert to WebP or data URIs like the other art if you prefer; keep it lossless (`-lossless`) so the pixels stay crisp.

## The only markup needed
Add one class to the card root for ancients (`category === "ancient"`):

```html
<article class="wb-card wb-ancient ..." data-rarity="SR" ...>
```

Everything below is CSS keyed on `.wb-ancient`. It uses only `::before` / `::after` on existing elements (the game's own `::after` on `.wb-art-frame[data-finish=holo]` is untouched), so no extra DOM nodes are required. Note `.wb-card` is already `container-type: inline-size`, so `cqw` units inside its descendants scale the badge with the card (the pseudo-elements of the card root itself can't use `cqw` of themselves, so those use fixed px).

## Shared variables (put once)
```css
.wb-card.wb-ancient {
  --wb-badge: url("assets/wildbound/ui/ancient-badge-24.png");
  --wb-crack-tl: url("assets/wildbound/ui/ancient-crack-tl.png");
  --wb-crack-br: url("assets/wildbound/ui/ancient-crack-br.png");
  --wb-bone: #eadcb8; --wb-stone: #5b4a38;
  position: relative;
}
```

## RECOMMENDED: name-bar badge + bone/stone art frame + one crack corner
Reads at a glance on every card size, doesn't cover any art, and still lets the rarity rim (silver for SR, family colour for C) carry the rarity.
```css
.wb-card.wb-ancient .wb-card-identity::before {
  content: ""; flex: 0 0 auto; align-self: center; order: -1;
  width: clamp(16px, 8.5cqw, 24px); aspect-ratio: 1; margin-right: 1px;
  background: var(--wb-badge) center / contain no-repeat; image-rendering: pixelated;
}
.wb-card.wb-ancient .wb-card-identity { flex-wrap: nowrap; justify-content: flex-start; column-gap: 4px; }
.wb-card.wb-ancient .wb-card-identity > strong { margin-right: auto; }
.wb-card.wb-ancient .wb-art-frame { outline: 2px solid var(--wb-bone); outline-offset: -2px; box-shadow: 0 0 0 1px var(--wb-stone); }
.wb-card.wb-ancient::after {
  content: ""; position: absolute; z-index: 4; pointer-events: none; bottom: -3px; right: -3px;
  width: 32px; height: 32px; background: var(--wb-crack-br) no-repeat center / contain; image-rendering: pixelated;
}
```
(The name bar's `.wb-identity-meta` stays pushed right by `margin-right: auto` on the name. On a very long name the bar would stay on one line, so check `Gnathrok`/`Eurythrax`. They fit at 260 px card width in the mock.)

## OPTION 1: name-bar badge only
Same first three rules as the recommended one, nothing else. Cleanest, smallest.

## OPTION 2: art-corner medallion + frame + crack corners
```css
.wb-card.wb-ancient .wb-art-frame::before {
  content: ""; position: absolute; z-index: 3; top: 4px; left: 4px;
  width: clamp(22px, 11.5cqw, 32px); aspect-ratio: 1;
  background: var(--wb-badge) center / contain no-repeat; image-rendering: pixelated;
  filter: drop-shadow(0 1px 0 #000c) drop-shadow(0 0 4px #000a);
}
.wb-card.wb-ancient .wb-art-frame { outline: 2px solid var(--wb-bone); outline-offset: -2px; box-shadow: 0 0 0 1px var(--wb-stone); }
.wb-card.wb-ancient::before, .wb-card.wb-ancient::after {
  content: ""; position: absolute; z-index: 4; pointer-events: none; width: 32px; height: 32px;
  background-repeat: no-repeat; background-size: 100% 100%; image-rendering: pixelated;
}
.wb-card.wb-ancient::before { top: -3px; left: -3px; background-image: var(--wb-crack-tl); }
.wb-card.wb-ancient::after  { bottom: -3px; right: -3px; background-image: var(--wb-crack-br); }
```
It does cover a corner of the art (top-left), which is fine for these compositions but could clip a halo or a head on future art.

## OPTION 3: "ANCIENT" ribbon on the art (real CSS lettering, always crisp)
```css
.wb-card.wb-ancient .wb-art-frame::before {
  content: "ANCIENT"; position: absolute; z-index: 3; left: 0; bottom: 5px;
  display: flex; align-items: center; min-height: clamp(14px, 8cqw, 20px);
  padding: 1px clamp(10px, 6cqw, 16px) 1px clamp(22px, 12cqw, 30px);
  font: 800 clamp(7px, 4.3cqw, 11px)/1 system-ui, sans-serif; letter-spacing: .16em; color: #3d2f21;
  text-shadow: 0 1px 0 #fff8e0aa;
  background: var(--wb-badge) left clamp(3px,1.6cqw,5px) center / clamp(14px,8cqw,20px) no-repeat,
    linear-gradient(180deg, #f3e8c9, #cdb98d 62%, #a89270);
  clip-path: polygon(0 0, 100% 0, calc(100% - 7px) 50%, 100% 100%, 0 100%);
  filter: drop-shadow(0 1px 0 #2a1c14);
  image-rendering: pixelated;
}
```
It spells the word out (best for new players), but it sits over the bottom-left of the art, so it can cover a creature's feet. It can combine with the name-bar badge if you want both.

## Notes for the SIR (full-art) case
A SIR is `wb-full-art`: the art frame is absolutely positioned behind everything with `z-index: -1`, so the art-frame-based pieces (frame outline, medallion, ribbon) would sit under the translucent name bar and moves panel. For a future ancient SIR use only the name-bar badge (works as is, the bar is `#151823ad`) and the corner crack on the card root.

## Things I did not do
- No badge baked into the card art itself: the marker is a separate overlay, so the same art works with or without it.
- No change to `index.html`, `families`, `typeChart` or the rarity rims.


## Russ's decision (Dec 9, 2026)

Russ picked the **recommended combo**: the name-bar badge, the bone/stone art frame and one crack corner. Use that for all Ancients.
