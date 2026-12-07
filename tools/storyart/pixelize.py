"""Turn a high-res AI render into game-native chunky pixel art that matches the existing Wildbound art.

Measured from the existing art (assets/wildbound/battle/*.webp and illustratedPrints):
- Battle sprites: drawn on a ~72x63 art grid, shown 2x (1 art pixel = 2x2 sprite pixels) inside 144x126.
  Outline: 1 art px (2 sprite px) near-black brown (~#2a1c14), plus a 1 sprite-px dark magenta fringe (~#2d052d)
  outside it. Hard cel shading, ~32-48 colours per sprite.
- Card art: 145x96, ~1 art px per card px, crisp (no anti-aliasing), ~48-64 colours.

usage:
  python3 pixelize.py sprite IN.png OUT.png [--colors 40] [--grid 72x63]
  python3 pixelize.py card   IN.png OUT.png [--colors 56] [--focus 0.5,0.5] [--bright 0.6]
  (--bright lifts darks + saturation toward Mosskip's bright clean look; also on sprite)
  sprite --style 2 (default since Dec 2026): style spec v2 = background-tint removal anywhere inside the art,
    stray single-pixel removal (line-work + eye shine kept), near-black line-work re-tinted to a dark
    shade of the local colour, and a full 1-art-px outline in a dark shade of the neighbouring body colour
    (magenta fringe kept, matches Mosskip). --style 1 = previous behaviour. Use --colors 32 for 3-4 tones per colour.
  sprite --style 3: roster-matched mode (see prompts/sprite-style-v3.md): native-res LANCZOS downscale, no quantize,
    no 2x doubling, binary alpha, 1-px dark-magenta fringe + 1-px local-tinted dark outline. Use for all new sprites.
  sprite --flatten N: median size used to flatten fine texture before sampling (default 5; 7 for very busy scales/seams)
OUT for a sprite is the final 2x sprite (<=144x126); for a card it's the final 145x96 image.
"""
import argparse, os, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from import_art import cut_background

OUTLINE = (42, 28, 20)
FRINGE = (45, 5, 45)


def box_down(img, size):
    """Premultiplied box downscale (each art pixel = average of its source block)."""
    arr = np.asarray(img.convert("RGBA")).astype(float)
    arr[..., :3] *= arr[..., 3:4] / 255
    small = np.asarray(Image.fromarray(arr.astype(np.uint8), "RGBA").resize(size, Image.BOX)).astype(float)
    a = small[..., 3:4]
    small[..., :3] = np.where(a > 0, small[..., :3] * 255 / np.maximum(a, 1), 0)
    return Image.fromarray(np.clip(small, 0, 255).astype(np.uint8), "RGBA")


def _hsv_sv(arr):
    a = arr.astype(float) / 255
    mx, mn = a.max(-1), a.min(-1)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0), mx


def _nearest(flat, pal):
    out = np.empty(len(flat), int)
    for i in range(0, len(flat), 4096):
        d = ((flat[i:i + 4096, None, :] - pal[None, :, :]) ** 2).sum(-1)
        out[i:i + 4096] = d.argmin(1)
    return out


def quantize(rgb_img, colors, accents=8):
    """Median-cut palette, plus a few reserved 'accent' colours for whatever the median cut represents
    badly (small bright/saturated details: glowing runes, eyes, berries) so they keep their hue instead
    of being merged into the body colours."""
    arr = np.asarray(rgb_img.convert("RGB"))
    flat = arr.reshape(-1, 3).astype(int)
    base = rgb_img.convert("RGB").quantize(colors=colors - accents, method=Image.Quantize.MEDIANCUT,
                                           dither=Image.Dither.NONE)
    pal = np.array(base.getpalette()[:3 * (colors - accents)]).reshape(-1, 3)
    err = ((flat - pal[_nearest(flat, pal)]) ** 2).sum(-1)
    bad = flat[err > 40 ** 2]
    if len(bad) >= accents * 4:
        g = Image.fromarray(bad.reshape(1, -1, 3).astype(np.uint8)).quantize(colors=accents, method=Image.Quantize.MEDIANCUT)
        pal = np.vstack([pal, np.array(g.getpalette()[:3 * accents]).reshape(-1, 3)])
    return Image.fromarray(pal[_nearest(flat, pal)].reshape(arr.shape).astype(np.uint8))


def glow_sample(mid, flatten=5, thresh=.7):
    """Pick one pixel per 3x3 cell. Base = centre of a median-flattened copy (turns fine fur/moss/root
    texture into clean cel clumps like the hand-made sprites); but if the cell holds a much brighter,
    more saturated 'glow' pixel in the original (thin runes, eye shine), take that so it isn't lost."""
    base_img = mid
    if flatten:
        f = Image.fromarray(mid[..., :3].astype(np.uint8)).filter(ImageFilter.MedianFilter(flatten))
        base_img = mid.copy(); base_img[..., :3] = np.asarray(f)
    h, w = mid.shape[0] // 3, mid.shape[1] // 3
    cells = mid[:h * 3, :w * 3].reshape(h, 3, w, 3, -1).transpose(0, 2, 1, 3, 4).reshape(h, w, 9, -1)
    sat, val = _hsv_sv(cells[..., :3])
    score = sat * val
    c = cells[..., :3].astype(int)
    magenta = (c[..., 0] > c[..., 1] + 60) & (c[..., 2] > c[..., 1] + 60)
    if cells.shape[-1] == 4:
        score = np.where((cells[..., 3] > 220) & ~magenta, score, 0)
    else:
        score = np.where(~magenta, score, 0)
    best = score.argmax(-1)
    bcells = base_img[:h * 3, :w * 3].reshape(h, 3, w, 3, -1).transpose(0, 2, 1, 3, 4).reshape(h, w, 9, -1)
    centre = bcells[:, :, 4]
    bs, bv = _hsv_sv(centre[..., :3])
    pick = np.take_along_axis(cells, best[..., None, None], 2)[:, :, 0]
    use = (score.max(-1) > thresh) & (score.max(-1) > bs * bv + .35)
    return np.where(use[..., None], pick, centre)


def punch(img, sat=1.15, con=1.08):
    return ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(sat)).enhance(con)


def brighten(img, amount):
    """Lift mids/darks and saturation toward the bright, clean Mosskip look. amount 0 = off, ~1 = strong.
    Value gets a gamma lift (darks rise most), saturation scales up, near-black outline pixels stay dark."""
    if not amount:
        return img
    hsv = np.asarray(img.convert("HSV")).astype(float) / 255
    v = hsv[..., 2]
    lifted = v ** (1 - .35 * amount)
    hsv[..., 2] = np.where(v < .12, v, lifted)
    sat = hsv[..., 1]
    hsv[..., 1] = np.clip(sat * (1 + .3 * amount * np.clip((sat - .2) / .25, 0, 1)), 0, 1)   # greys stay grey
    return Image.fromarray((hsv * 255).astype(np.uint8), "HSV").convert("RGB")


def neighbours(mask):
    m = np.zeros_like(mask)
    m[1:] |= mask[:-1]; m[:-1] |= mask[1:]; m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
    return m


def fill_small_holes(alpha, rgb, max_px=8):
    """Close tiny transparent specks inside the silhouette (background leaks), keep real gaps."""
    h, w = alpha.shape
    seen = alpha.copy()
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0, x0]:
                continue
            comp, stack, border = [], [(y0, x0)], False
            seen[y0, x0] = True
            while stack:
                y, x = stack.pop(); comp.append((y, x))
                if y in (0, h - 1) or x in (0, w - 1): border = True
                for yy, xx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                    if 0 <= yy < h and 0 <= xx < w and not seen[yy, xx]:
                        seen[yy, xx] = True; stack.append((yy, xx))
            if not border and len(comp) <= max_px:
                for y, x in comp:
                    alpha[y, x] = True
                    nb = [rgb[yy, xx] for yy, xx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1))
                          if 0 <= yy < h and 0 <= xx < w and alpha[yy, xx]]
                    if nb: rgb[y, x] = np.median(nb, axis=0)
    return alpha, rgb


def drop_specks(alpha, min_px=3):
    """Remove detached opaque specks smaller than min_px art pixels (they'd get a stray fringe)."""
    h, w = alpha.shape
    seen = ~alpha
    out = alpha.copy()
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0, x0]:
                continue
            comp, stack = [], [(y0, x0)]
            seen[y0, x0] = True
            while stack:
                y, x = stack.pop(); comp.append((y, x))
                for yy in (y - 1, y, y + 1):
                    for xx in (x - 1, x, x + 1):
                        if 0 <= yy < h and 0 <= xx < w and not seen[yy, xx]:
                            seen[yy, xx] = True; stack.append((yy, xx))
            if len(comp) < min_px:
                for y, x in comp: out[y, x] = False
    return out


def despill(rgb, alpha, bg=(255, 0, 255)):
    """Pull leftover magenta tint out of pixels (R and B both well above G)."""
    r, g, b = [rgb[..., i].astype(int) for i in range(3)]
    band = alpha & neighbours(~alpha)          # only the outermost art pixels, where background bleeds in
    band = band | (alpha & neighbours(band))
    m = band & (r > g + 40) & (b > g + 40) & (r > 170) & (b > 170)
    out = rgb.copy()
    out[m, 0] = np.minimum(r[m], g[m] + 30); out[m, 2] = np.minimum(b[m], g[m] + 30)
    # any background-tinted pixel near the edge (non-magenta backgrounds too): take its inner neighbours' colour
    d = np.sqrt(((rgb.astype(float) - np.array(bg, float)) ** 2).sum(-1))
    tint = band & (d < 140)
    inner = alpha & ~tint
    for y, x in zip(*np.nonzero(tint)):
        nb = [rgb[yy, xx] for yy in (y - 1, y, y + 1) for xx in (x - 1, x, x + 1)
              if 0 <= yy < rgb.shape[0] and 0 <= xx < rgb.shape[1] and inner[yy, xx]]
        if nb: out[y, x] = np.median(nb, axis=0)
    return out


# ---- sprite style v2 (Russ/Claude spec, Dec 2026): tidy flat cel areas, no specks, self-coloured outline ----
def _rgb2hsv(c):
    return np.asarray(Image.fromarray(c.astype(np.uint8)[None]).convert("HSV"))[0].astype(float) / 255


def _dark_of(cols, v_mul=.34):
    """Darker shade of a colour (same hue, a bit more saturated), for outlines/line-work."""
    if len(cols) == 0:
        return np.array(OUTLINE)
    c = np.median(np.array(cols), axis=0)
    hsv = _rgb2hsv(c[None])[0]
    hsv[1] = min(1, hsv[1] * 1.15 + .15) if hsv[1] > .12 else hsv[1]
    hsv[2] = max(.08, min(.30, hsv[2] * v_mul))
    out = np.asarray(Image.fromarray((hsv[None, None] * 255).astype(np.uint8), "HSV").convert("RGB"))[0, 0]
    return out.astype(int)


def debg(rgb, alpha, bg):
    """Background-tinted pixels anywhere inside the art (enclosed gaps, spill): take inner neighbours' colour."""
    rgb = rgb.astype(int).copy()
    d = np.sqrt(((rgb - np.array(bg)) ** 2).sum(-1))
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if tuple(bg) == (255, 0, 255):
        hue = (r > g + 50) & (b > g + 50) & (np.abs(r - b) < 35) & (r > 140) & (b > 140)   # bright magenta tint only; violet/purple bodies survive
    elif tuple(bg) == (0, 255, 0):
        hue = (g > r + 80) & (g > b + 80) & (g > 150)
    else:
        hue = np.zeros_like(alpha)
    bad = alpha & ((d < 110) | hue)
    H, W = alpha.shape
    for _ in range(3):
        for y, x in zip(*np.nonzero(bad)):
            nb = [rgb[yy, xx] for yy in range(y - 2, y + 3) for xx in range(x - 2, x + 3)
                  if 0 <= yy < H and 0 <= xx < W and alpha[yy, xx] and not bad[yy, xx]]
            if len(nb) >= 3:
                rgb[y, x] = np.median(nb, axis=0); bad[y, x] = False
    return rgb.astype(np.uint8)


def tidy(rgb, alpha, passes=1):
    """Remove stray single pixels: a lone pixel whose colour no 4-neighbour shares takes the commonest
    colour around it. Dark line-work and eye shine (very bright next to very dark) are kept."""
    rgb = rgb.copy(); H, W = alpha.shape
    key = (rgb[..., 0].astype(np.int64) << 16) | (rgb[..., 1].astype(np.int64) << 8) | rgb[..., 2]
    lum = rgb.astype(int).sum(-1)
    for _ in range(passes):
        seen = ~alpha.copy()
        for y0 in range(H):
            for x0 in range(W):
                if seen[y0, x0]:
                    continue
                k = key[y0, x0]; comp, st = [], [(y0, x0)]; seen[y0, x0] = True
                while st and len(comp) <= 3:
                    y, x = st.pop(); comp.append((y, x))
                    for yy, xx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                        if 0 <= yy < H and 0 <= xx < W and not seen[yy, xx] and alpha[yy, xx] and key[yy, xx] == k:
                            seen[yy, xx] = True; st.append((yy, xx))
                if len(comp) > 1 or st:
                    continue
                for y, x in comp:
                    nbk = [key[yy, xx] for yy in range(y-1, y+2) for xx in range(x-1, x+2)
                           if (yy, xx) != (y, x) and 0 <= yy < H and 0 <= xx < W and alpha[yy, xx] and key[yy, xx] != k]
                    if not nbk:
                        continue
                    if lum[y, x] < 200:
                        continue   # line-work / pupils stay
                    me = rgb[y, x].astype(int)
                    alike = sum(1 for yy in range(y-1, y+2) for xx in range(x-1, x+2)
                                if (yy, xx) != (y, x) and 0 <= yy < H and 0 <= xx < W and alpha[yy, xx]
                                and np.abs(rgb[yy, xx].astype(int) - me).sum() < 60)
                    if alike >= 2:
                        continue   # part of a thin line / soft gradient, not a speck
                    if lum[y, x] > 660 and min(lum[yy, xx] for yy in range(max(0, y-1), min(H, y+2))
                                               for xx in range(max(0, x-1), min(W, x+2))) < 200:
                        continue   # eye shine
                    vals, cnt = np.unique(nbk, return_counts=True); nk = vals[cnt.argmax()]
                    newc = np.array([(nk >> 16) & 255, (nk >> 8) & 255, nk & 255])
                    if np.abs(newc - rgb[y, x].astype(int)).sum() < 90:
                        continue   # soft shading step, not a speck
                    key[y, x] = nk
                    rgb[y, x] = [(nk >> 16) & 255, (nk >> 8) & 255, nk & 255]
        lum = rgb.astype(int).sum(-1)
    return rgb


def tint_lines(C, A, dark_lum=170):
    """Near-black line-work -> darker shade of the neighbouring colour (no pure black)."""
    out = C.copy(); H, W = A.shape
    lum = C.astype(int).sum(-1)
    dark = A & (lum < dark_lum)
    # only thin line-work (<=5 dark px in its 3x3): big intentional black areas (obsidian masks, pupils) stay
    cnt = sum(np.roll(np.roll(dark, dy, 0), dx, 1).astype(int) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    dark = dark & (cnt <= 5)
    for y, x in zip(*np.nonzero(dark)):
        for r in (1, 2, 3):
            nb = [C[yy, xx] for yy in range(y - r, y + r + 1) for xx in range(x - r, x + r + 1)
                  if 0 <= yy < H and 0 <= xx < W and A[yy, xx] and not dark[yy, xx]]
            if nb:
                out[y, x] = _dark_of(nb); break
    return out


def sprite(src, out, colors=48, grid=(72, 63), clean=True, bright=0.0, flatten=5, style=2):
    cut, bgc = cut_background(Image.open(src))
    a = np.asarray(cut)[..., 3]
    ys, xs = np.nonzero(a > 40)
    cut = cut.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    gw, gh = grid[0] - 2, grid[1] - 2              # leave room for the outline
    k = min(gw / cut.width, gh / cut.height)
    tw, th = max(1, round(cut.width * k)), max(1, round(cut.height * k))
    mid = np.asarray(box_down(cut, (tw * 3, th * 3)))
    s = glow_sample(mid, flatten).copy()
    s[..., 3] = np.asarray(box_down(cut, (tw, th)))[..., 3]
    alpha = s[..., 3] > 128
    alpha, fixed = fill_small_holes(alpha.copy(), s[..., :3].copy())
    alpha = drop_specks(alpha)
    s = s.copy(); s[..., :3] = despill(fixed, alpha, tuple(bgc))
    if style >= 2:
        s[..., :3] = debg(s[..., :3], alpha, tuple(int(v) for v in bgc))
    rgb = np.asarray(quantize(brighten(punch(Image.fromarray(s[..., :3]), 1.2, 1.12), bright), colors))
    if clean:
        # tidy texture into cleaner clumps: majority filter, but keep very dark/bright pixels (lines, eye shine)
        moded = np.asarray(Image.fromarray(rgb).filter(ImageFilter.ModeFilter(3)))
        lum = rgb.astype(int).sum(-1)
        sat, val = _hsv_sv(rgb)
        keep = (lum < 150) | (lum > 640) | ((sat > .55) & (val > .65))
        rgb = np.where(keep[..., None], rgb, moded)
    if style >= 2:
        rgb = debg(rgb, alpha, tuple(int(v) for v in bgc))
        rgb = tidy(rgb, alpha)
    # pad 1 art px all round, then add the dark outline where the edge isn't already dark
    h, w = alpha.shape
    A = np.zeros((h + 2, w + 2), bool); A[1:-1, 1:-1] = alpha
    C = np.zeros((h + 2, w + 2, 3), np.uint8); C[1:-1, 1:-1] = rgb
    edge = A & ~(np.roll(A, 1, 0) & np.roll(A, -1, 0) & np.roll(A, 1, 1) & np.roll(A, -1, 1))
    dark = C.astype(int).sum(-1) < 200
    ring = neighbours(A) & ~A
    # outer ring gets outline only next to light edge pixels (source art often has its own outline)
    add = ring & ~(neighbours(edge & dark) & ~neighbours(edge & ~dark))
    if style >= 2:
        # v2: 1-art-px outline (added where the source edge isn't already dark, so it stays 1 art px like
        # Mosskip), coloured as a dark shade of the local body colour; existing near-black line-work and
        # edge pixels are re-tinted the same way
        C = tint_lines(C, A)
        Cn = C.copy()
        for y, x in zip(*np.nonzero(add)):
            nb = [C[yy, xx] for yy in range(y - 2, y + 3) for xx in range(x - 2, x + 3)
                  if 0 <= yy < A.shape[0] and 0 <= xx < A.shape[1] and A[yy, xx] and C[yy, xx].astype(int).sum() > 170]
            Cn[y, x] = _dark_of(nb, .28)
        C = Cn
    else:
        C[add] = OUTLINE
    A = A | add
    art = np.dstack([C, A * 255]).astype(np.uint8)
    big = np.asarray(Image.fromarray(art, "RGBA").resize((art.shape[1] * 2, art.shape[0] * 2), Image.NEAREST)).copy()
    # 1 sprite-px dark magenta fringe outside the outline, like the existing sprites
    BA = big[..., 3] > 0
    ext = ~BA
    H2, W2 = BA.shape
    outside = np.zeros_like(BA); stack = [(y, x) for y in range(H2) for x in (0, W2 - 1)] + [(y, x) for x in range(W2) for y in (0, H2 - 1)]
    while stack:
        y, x = stack.pop()
        if outside[y, x] or not ext[y, x]: continue
        outside[y, x] = True
        if y: stack.append((y - 1, x))
        if y < H2 - 1: stack.append((y + 1, x))
        if x: stack.append((y, x - 1))
        if x < W2 - 1: stack.append((y, x + 1))
    fr = neighbours(BA) & outside
    big[fr] = (*FRINGE, 255)
    img = Image.fromarray(big, "RGBA")
    ys, xs = np.nonzero(np.asarray(img)[..., 3])
    img = img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    if img.width > 144 or img.height > 126:     # never resample: trim the fringe if it overflows
        img = img.crop((0, 0, min(144, img.width), min(126, img.height)))
    img.save(out)
    return img


ROSTER_FRINGE = (80, 10, 84)   # measured: outermost opaque ring of roster sprites averages ~(68-88, 8-16, 75-95)


def sprite_v3(src, out, box=(144, 126), sat=1.1, con=1.05, outline=.75, fringe=True, smooth=3, chunk=2.3):
    """Style 3 (Dec 2026): match the measured house style of the 151 roster sprites.
    Measured on 8 roster sprites: native 1:1 resolution (NO 2x pixel doubling, no fixed pixel grid),
    6-10k colours (smooth resampled shading, no palette quantization), binary alpha, a 1-px opaque
    dark-magenta fringe as the outermost ring, then a 1-px dark outline tinted with the local body colour.
    Pipeline = what import_art.finish_sprite did for the original roster: flood-fill background cut,
    premultiplied LANCZOS downscale straight to native size, alpha threshold 110, then fringe + outline."""
    cut, bgc = cut_background(Image.open(src))
    if smooth:   # roster sprites are a bit smoother (more near-equal neighbours) than raw renders: flatten specks first
        c = np.asarray(cut).copy()
        c[..., :3] = np.asarray(Image.fromarray(c[..., :3]).filter(ImageFilter.MedianFilter(smooth)))
        cut = Image.fromarray(c, "RGBA")
    a = np.asarray(cut)[..., 3]
    ys, xs = np.nonzero(a > 40)
    cut = cut.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    k = min(box[0] / cut.width, box[1] / cut.height)
    size = (max(1, round(cut.width * k)), max(1, round(cut.height * k)))
    if chunk and chunk > 1:
        # roster sprites show soft, off-grid ~2-2.5 px pixel clumps (measured edge period 2.1-4, no fixed grid):
        # pixelate the source on a coarse grid (chunk sprite-px per cell), blow back up with NEAREST, and let the
        # final LANCZOS downscale land those cells off-grid so they read as soft chunky pixels, not a hard 2x grid.
        gw, gh = max(1, round(size[0] / chunk)), max(1, round(size[1] / chunk))
        # centre-sample (crisp cells, like hand pixel art) rather than averaging, which went soft/blurry
        mid = np.asarray(box_down(cut, (gw * 3, gh * 3)))
        ca = glow_sample(mid, 3).astype(np.uint8).copy()
        ca[..., 3] = np.where(np.asarray(box_down(cut, (gw, gh)))[..., 3] > 100, 255, 0)
        cut = Image.fromarray(ca, "RGBA").resize((gw * 7, gh * 7), Image.NEAREST)
    arr = np.asarray(cut).astype(float)
    arr[..., :3] *= arr[..., 3:4] / 255
    small = np.asarray(Image.fromarray(arr.astype(np.uint8), "RGBA").resize(size, Image.LANCZOS)).astype(float)
    al = small[..., 3:4]
    small[..., :3] = np.where(al > 0, small[..., :3] * 255 / np.maximum(al, 1), 0)
    cover = small[..., 3].copy()
    A = small[..., 3] > 110
    A = drop_specks(A)
    rgb = np.clip(small[..., :3], 0, 255).astype(np.uint8)
    rgb = debg(rgb, A, tuple(int(v) for v in bgc))
    rgb = np.asarray(punch(Image.fromarray(rgb), sat, con)).copy()
    H, W = A.shape
    ring1 = A & ~erode(A)                     # outermost opaque ring -> fringe
    inner = A & ~ring1
    ring2 = inner & ~erode(inner)             # next ring -> local-tinted dark outline
    lum = rgb.astype(int).sum(-1)
    out_rgb = rgb.copy()
    deep = erode(inner)
    for y, x in zip(*np.nonzero(ring2)):
        nb = [rgb[yy, xx] for yy in range(y - 2, y + 3) for xx in range(x - 2, x + 3)
              if 0 <= yy < H and 0 <= xx < W and deep[yy, xx]]
        dk = _dark_of(nb, .30)
        if lum[y, x] > dk.sum():               # only darken, never lighten existing line-work
            out_rgb[y, x] = np.round(rgb[y, x] * (1 - outline) + dk * outline).astype(np.uint8)
    if fringe:
        # measured: outer ring is ~50-65% magenta-tinted with large spread (it's background spill, not a flat line):
        # blend the edge colour toward magenta by how little of the pixel the creature covered
        # roster ring1: ~55% magenta-tinted (~(145,14,150)) and the rest near-black, mean ~(80,10,84), std ~65
        ys1, xs1 = np.nonzero(ring1)
        cv = cover[ys1, xs1]
        thr = np.percentile(cv, 55)
        for y, x, c in zip(ys1, xs1, cv):
            e = out_rgb[y, x].astype(float)
            out_rgb[y, x] = (np.array([128, 10, 134]) * .8 + e * .2) if c <= thr else (e * .18 + np.array([14, 6, 16]) * .82)
    img = Image.fromarray(np.dstack([out_rgb, A * 255]).astype(np.uint8), "RGBA")
    img.save(out)
    return img


def erode(m):
    o = m.copy(); o[1:] &= m[:-1]; o[:-1] &= m[1:]; o[:, 1:] &= m[:, :-1]; o[:, :-1] &= m[:, 1:]
    return o


def card(src, out, colors=56, focus=(.5, .5), size=(145, 96), bright=0.0):
    img = Image.open(src).convert("RGB")
    w, h = img.size
    t = size[0] / size[1]
    if w / h > t:
        nw = round(h * t); x0 = round(min(max(focus[0] * w - nw / 2, 0), w - nw)); img = img.crop((x0, 0, x0 + nw, h))
    else:
        nh = round(w / t); y0 = round(min(max(focus[1] * h - nh / 2, 0), h - nh)); img = img.crop((0, y0, w, y0 + nh))
    mid = np.asarray(img.resize((size[0] * 3, size[1] * 3), Image.BOX))
    small = Image.fromarray(glow_sample(mid, flatten=3).astype(np.uint8))   # crisp centre sample, keeps glow details
    small = quantize(brighten(punch(small, 1.12, 1.06), bright), colors)
    small.save(out)
    return small


def sir_v1(src, out, focus=(.5, .5), size=(384, 538), sat=1.05, sharpen=50):
    """First SIR pass (kept for reference): plain LANCZOS downscale. Too fine/busy next to the original SIRs."""
    from PIL import ImageFilter, ImageEnhance
    im = _sir_crop(src, focus, size).resize(size, Image.LANCZOS)
    if sharpen:
        im = im.filter(ImageFilter.UnsharpMask(radius=.8, percent=sharpen, threshold=2))
    if sat != 1:
        im = ImageEnhance.Color(im).enhance(sat)
    im.save(out)
    return im


def _sir_crop(src, focus, size=(384, 538)):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    tw, th = size
    if w / h > tw / th:
        cw, ch = round(h * tw / th), h
    else:
        cw, ch = w, round(w * th / tw)
    x = min(max(round(w * focus[0] - cw / 2), 0), w - cw)
    y = min(max(round(h * focus[1] - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))


# Measured on the original SIR art (WB-171, 327, 328, 329, 330), see prompts/sir-style.md "Pixel style".
SIR_RANGES = {"colors": (111000, 141000), "flat": (.206, .322), "block": (30.9, 42.1), "clump": (1.86, 2.59), "crisp": (.753, .798)}


def sir_metrics(im):
    """colors: unique RGB; flat: share of horizontal neighbours with summed |dRGB| < 12; block: mean summed |dRGB| from
    the 2x2 block mean; clump: luminance autocorrelation (after removing a 6px blur) drops below .5 at this lag = typical
    pixel-clump width; crisp: for strong 2px luminance changes, share carried by the biggest 1px step (1 = hard stair-step)."""
    from PIL import ImageFilter
    a = np.asarray(im.convert("RGB")).astype(np.int32)
    H, W, _ = a.shape
    colors = len(np.unique(a.reshape(-1, 3) @ np.array([65536, 256, 1])))
    flat = float((np.abs(a[:, 1:] - a[:, :-1]).sum(2) < 12).mean())
    b = a[:H // 2 * 2, :W // 2 * 2].reshape(H // 2, 2, W // 2, 2, 3).astype(float)
    block = float(np.abs(b - b.mean((1, 3), keepdims=True)).sum(-1).mean())
    lum = np.array([.299, .587, .114])
    L = a @ lum
    hp = L - np.asarray(im.convert("RGB").filter(ImageFilter.GaussianBlur(6))).astype(float) @ lum
    hp -= hp.mean()
    acs = [(hp[:, d:] * hp[:, :W - d]).mean() / (hp * hp).mean() for d in range(1, 9)]
    clump, prev = 8.0, 1.0
    for d in range(1, 9):
        if acs[d - 1] < .5:
            clump = (d - 1) + (prev - .5) / (prev - acs[d - 1]); break
        prev = acs[d - 1]
    d1 = L[:, 1:] - L[:, :-1]; d2 = L[:, 2:] - L[:, :-2]; m = np.abs(d2) > 60
    crisp = float(np.clip(np.maximum(np.abs(d1[:, 1:]), np.abs(d1[:, :-1]))[m] / np.abs(d2[m]), 0, 1).mean())
    return {"colors": colors, "flat": round(flat, 3), "block": round(block, 1), "clump": round(float(clump), 2), "crisp": round(crisp, 3)}


def _sir_score(m):
    s = 0.0
    for k, (lo, hi) in SIR_RANGES.items():
        span = hi - lo; a, b = lo + .12 * span, hi - .12 * span   # aim inside the range, not on its edge
        v = m[k]
        s += (max(a - v, 0, v - b) / span) ** 2 * (100 if not lo <= v <= hi else 1)
        s += .02 * ((v - (lo + hi) / 2) / span) ** 2
    return s


def sir_pixel(src, focus=(.5, .5), size=(384, 538), chunk=2.4, poster=0, sharpen=60, med=0, sat=1.05, grain=0, seed=0, gmed=0, gsharp=0, soft=False, blur=0):
    """Pixel-art SIR: crop 5:7, LANCZOS down to a coarse grid (size/chunk; a non-integer chunk gives off-grid 2-3px
    clumps like style 3), optional median-cut palette, nearest x4 up, LANCZOS back to 384x538 (soft clump edges, as the
    originals were downscaled pixel art), unsharp for stair-step crispness, saturation nudge."""
    from PIL import ImageFilter, ImageEnhance
    im = _sir_crop(src, focus, size)
    if med:
        im = im.filter(ImageFilter.MedianFilter(med))
    gw, gh = round(size[0] / chunk), round(size[1] / chunk)
    g = im.resize((gw, gh), Image.LANCZOS)
    if gmed:    # edge-preserving flatten on the coarse grid: clean flat areas like the originals
        g = g.filter(ImageFilter.MedianFilter(gmed))
    if gsharp:  # clump-level contrast: crisp, high-contrast stair-step edges between clumps
        g = g.filter(ImageFilter.UnsharpMask(radius=1.2, percent=gsharp, threshold=1))
    if grain:   # per-clump value jitter on the coarse grid: the hand-placed clump texture of painted pixel art
        rng = np.random.default_rng(seed)
        ga = np.asarray(g).astype(float) + rng.normal(0, grain, (gh, gw, 1))
        g = Image.fromarray(np.clip(ga, 0, 255).astype(np.uint8))
    if poster:
        g = g.quantize(poster, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = g.resize((gw * 4, gh * 4), Image.NEAREST).resize(size, Image.BICUBIC if soft else Image.LANCZOS)
    if sharpen:
        out = out.filter(ImageFilter.UnsharpMask(radius=.8, percent=sharpen, threshold=2))
    if blur:
        out = out.filter(ImageFilter.GaussianBlur(blur))
    if sat != 1:
        out = ImageEnhance.Color(out).enhance(sat)
    return out


def sir(src, out, focus=(.5, .5), size=(384, 538), verbose=False):
    """Special Illustration Rare full-art (pixel pass, Dec 2026). Searches chunk / palette / sharpen per image so the
    result lands inside the measured ranges of the original SIRs (SIR_RANGES) on every metric; busy renders get bigger
    clumps and a palette, calm ones smaller clumps. See prompts/sir-style.md."""
    import itertools
    best = None
    for chunk, poster, sharpen, gsharp, soft, blur in itertools.product((2.15, 2.3, 2.45, 2.6, 2.8), (0, 256), (0, 40), (0, 50, 100, 160, 230), (False, True), (0, .25, .4, .55)):
        im = sir_pixel(src, focus, size, chunk, poster, sharpen, 0, gsharp=gsharp, soft=soft, blur=blur)
        m = sir_metrics(im); s = _sir_score(m)
        if best is None or s < best[0]:
            best = (s, im, m, dict(chunk=chunk, poster=poster, sharpen=sharpen, gsharp=gsharp, soft=soft, blur=blur))
    s, im, m, params = best
    im.save(out)
    if verbose:
        print(out, params, m, "score %.3f" % s)
    return im, m, params


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["sprite", "card", "sir"]); ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--colors", type=int); ap.add_argument("--grid", default="72x63"); ap.add_argument("--focus", default=".5,.5"); ap.add_argument("--no-clean", action="store_true"); ap.add_argument("--bright", type=float, default=0.0); ap.add_argument("--flatten", type=int, default=5); ap.add_argument("--style", type=int, default=2)
    a = ap.parse_args()
    if a.kind == "sir":
        sir(a.src, a.out, tuple(float(v) for v in a.focus.split(",")), verbose=True)
    elif a.kind == "sprite" and a.style == 3:
        sprite_v3(a.src, a.out)
    elif a.kind == "sprite":
        sprite(a.src, a.out, a.colors or 48, tuple(int(v) for v in a.grid.split("x")), not a.no_clean, a.bright, a.flatten, a.style)
    else:
        card(a.src, a.out, a.colors or 56, tuple(float(v) for v in a.focus.split(",")), bright=a.bright)
    print("wrote", a.out)
