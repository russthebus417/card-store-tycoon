"""Nudge a finished story battle sprite toward the look of the original roster sprites.

Measured on the roster (assets/wildbound/battle/1-150.webp):
- a thick near-black outline (2 px) with a thin dark-magenta fringe outside it
- lots of dark line work inside the body that separates shapes (about 20-30% of interior pixels are dark)
- crisp single-pixel detail and hard steps between shades (no soft gradients), and saturation that rarely averages above ~0.75

The story sprites (pixelize.py style 3) have a thinner outline, little inner line work and busier
textures. This step, run on the 144x126 sprite:
1. crisper pixel texture: pixel-level sharpening, then hard shade steps from a small palette
2. tames very saturated sprites
3. draws dark form lines on the darker side of strong light/dark edges
4. rebuilds the outline: 1 px magenta fringe, then 2 px near-black

usage:  python3 rostermatch.py IN.png OUT.png [--lines 0.5] [--crisp 0.5] [--colors 36]
        python3 rostermatch.py --all            (every tools/storyart/ready/*/sprite.png -> sprite_rm.png)
"""
import argparse
import colorsys
import glob
import os
import numpy as np
from PIL import Image, ImageFilter

FRINGE = (46, 6, 44)
OUTLINE = (20, 11, 16)
LINE = np.array([34, 18, 26], float)


def ring(mask):
    """Pixels of the mask that touch the outside (4-neighbourhood)."""
    p = np.pad(mask, 1)
    inner = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    return mask & ~inner


def match(img, lines=.5, crisp=.5, colors=36, sat_cap=.74, outline=True):
    img = img.convert("RGBA")
    a = np.asarray(img).astype(float)
    m = a[..., 3] > 0
    rgb = a[..., :3].copy()
    # 1. Crisp pixel texture. The roster has ~3x more single-pixel detail than style-3 output and hard
    #    steps between shades instead of soft gradients: sharpen at the pixel level, then snap to a
    #    small palette (no dithering) so gradients become hard cel-shading bands. A pixel only takes the
    #    palette colour when it is close to it, so glows, eyes and accents keep their colour.
    if crisp:
        base = Image.fromarray(np.where(m[..., None], rgb, 0).astype(np.uint8), "RGB")
        sharp = np.asarray(base.filter(ImageFilter.UnsharpMask(radius=1, percent=int(crisp * 100), threshold=2))).astype(float)
        rgb = np.where(m[..., None], sharp, rgb)
        base = Image.fromarray(np.where(m[..., None], rgb, 0).astype(np.uint8), "RGB")
        q = np.asarray(base.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")).astype(float)
        dist = np.sqrt(((q - rgb) ** 2).sum(-1))
        rgb = np.where((m & (dist < 48))[..., None], q, rgb)
    # 2. Tame very saturated sprites.
    px = rgb[m] / 255
    hsv = np.array([colorsys.rgb_to_hsv(*c) for c in px])
    mean_s = hsv[:, 1].mean()
    if mean_s > sat_cap:
        k = sat_cap / mean_s
        hsv[:, 1] *= k
        rgb[m] = np.array([colorsys.hsv_to_rgb(*c) for c in hsv]) * 255
    # 3. Form lines on the darker side of strong edges.
    if lines:
        lum = rgb @ [.3, .59, .11]
        L = np.where(m, lum, -1)
        diff = np.zeros_like(lum)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nb = np.roll(np.roll(L, dy, 0), dx, 1)
            ok = np.roll(np.roll(m, dy, 0), dx, 1)
            diff = np.maximum(diff, np.where(ok, nb - lum, 0))
        edge = m & (diff > 38) & (lum < 170)
        t = np.clip(lines * (diff - 38) / 60 + lines * .55, 0, .9)[..., None]
        rgb = np.where(edge[..., None], rgb * (1 - t) + LINE * t, rgb)
    # 4. Outline: outer ring = fringe, next two rings = near-black.
    if not outline:
        out = np.dstack([np.clip(rgb, 0, 255), np.where(m, 255, 0)]).astype(np.uint8)
        return Image.fromarray(out, "RGBA")
    r1 = ring(m)
    m2 = m & ~r1
    r2 = ring(m2)
    r3 = ring(m2 & ~r2)
    rgb[r1] = FRINGE
    rgb[r2 | r3] = OUTLINE
    out = np.dstack([np.clip(rgb, 0, 255), np.where(m, 255, 0)]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="?"); ap.add_argument("dst", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--lines", type=float, default=.5)
    ap.add_argument("--crisp", type=float, default=.5)
    ap.add_argument("--colors", type=int, default=36)
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    jobs = [(p, os.path.join(os.path.dirname(p), "sprite_rm.png")) for p in sorted(glob.glob(os.path.join(here, "ready", "*", "sprite.png")))] if a.all else [(a.src, a.dst)]
    for src, dst in jobs:
        match(Image.open(src), a.lines, a.crisp, a.colors).save(dst)
        print(dst)


if __name__ == "__main__":
    main()
