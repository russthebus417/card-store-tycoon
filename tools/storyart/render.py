"""Render story creatures to card art (common + SR) and battle sprites.

usage: python3 render.py <batch> <outdir> [--sheet]
"""
import importlib
import math
import sys
import numpy as np
from PIL import Image
from px import Layer, Scene, crop_sprite, hexrgb

CW, CH = 140, 96  # card art size (same proportions as the existing prints)


def bbox(fn, pose):
    L = Layer(320, 240)
    L.place(160, 220, 1, True)
    fn(L, pose)
    ys, xs = np.nonzero(L.a)
    return xs.min() - 160, xs.max() + 1 - 160, ys.min() - 220, ys.max() + 1 - 220


def draw(fn, pose, w, h, x, y, s):
    L = Layer(w, h)
    L.place(x, y, s, True)
    fn(L, pose)
    return L.finish()


def sprite(fn, pose="idle", maxw=140, maxh=118):
    x0, x1, y0, y1 = bbox(fn, pose)
    s = min(maxh / (y1 - y0), maxw / (x1 - x0))
    w, h = int(math.ceil((x1 - x0) * s)) + 6, int(math.ceil((y1 - y0) * s)) + 6
    img = draw(fn, pose, w, h, 3 - x0 * s, 3 - y0 * s, s)
    return crop_sprite(img)


def fit(fn, pose, height, maxw):
    x0, x1, y0, y1 = bbox(fn, pose)
    return min(height / (y1 - y0), maxw / (x1 - x0)), (x0, x1, y0, y1)


def card(fn, pose, scene, height, ground, cx=None, maxw=118):
    s, (x0, x1, y0, y1) = fit(fn, pose, height, maxw)
    cx = CW / 2 - (x0 + x1) / 2 * s if cx is None else cx
    img = draw(fn, pose, CW, CH, cx, ground, s)
    scene.stamp_full(img, cx, ground, (x1 - x0) * s)
    return scene


def _stamp_full(self, img, cx, ground, width):
    a = np.asarray(img).astype(float)
    m = ((self.X - cx - 2) / (width * .42)) ** 2 + ((self.Y - ground) / 2.8) ** 2 <= 1
    self.rgb[m] = self.rgb[m] * .6 + hexrgb("#10101a") * .4
    k = a[..., 3] > 127
    self.rgb[k] = a[..., :3][k]


Scene.stamp_full = _stamp_full


def sheet(rows, path, scale=3):
    """rows: list of [images]; lays them out on a review sheet."""
    pad = 6
    cols = max(len(r) for r in rows)
    cw = max(im.width for r in rows for im in r) * scale
    ch = max(im.height for r in rows for im in r) * scale
    S = Image.new("RGBA", (cols * (cw + pad) + pad, len(rows) * (ch + pad) + pad), (34, 30, 44, 255))
    for j, r in enumerate(rows):
        for i, im in enumerate(r):
            im = im.convert("RGBA").resize((im.width * scale, im.height * scale), Image.NEAREST)
            S.alpha_composite(im, (pad + i * (cw + pad) + (cw - im.width) // 2, pad + j * (ch + pad) + (ch - im.height) // 2))
    S.save(path)


if __name__ == "__main__":
    batch, out = sys.argv[1], sys.argv[2]
    mod = importlib.import_module(batch)
    rows = []
    for spec in mod.CREATURES:
        name, fn = spec["name"], spec["fn"]
        c = card(fn, "idle", spec["common"](), spec.get("ch", 62), spec.get("cg", 84)).image()
        r = card(fn, "action", spec["sr"](), spec.get("sh", 74), spec.get("sg", 90), maxw=spec.get("sw", 128))
        r = spec.get("sr_post", lambda sc: sc)(r).image()
        sp = sprite(fn, "idle")
        c.save(f"{out}/{name}_c.png")
        r.save(f"{out}/{name}_sr.png")
        sp.save(f"{out}/{name}_battle.png")
        rows.append([c, r, sp])
    if "--sheet" in sys.argv:
        sheet(rows, f"{out}/{batch}_sheet.png")
