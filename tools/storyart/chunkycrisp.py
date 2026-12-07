"""Chunky-crisp look for battle sprites: bigger (2x) pixels with crisp texture.

Combines the two looks tried in review:
- chunkier pixels: the sprite is rebuilt on a half-size grid and shown at 2x, like classic pixel art
- crisp texture: hard shade steps, dark form lines and a bold outline, as in rostermatch.py

Small bright or high-contrast details (eyes, gems, glints) survive the shrink: in each 2x2 block, a
pixel that stands far out from the block's average wins over the average.

usage:  python3 chunkycrisp.py IN OUT
"""
import sys
import os
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rostermatch as R


def shrink2(img):
    a = np.asarray(img.convert("RGBA")).astype(float)
    h, w = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2
    a = a[:h, :w]
    blocks = a.reshape(h // 2, 2, w // 2, 2, 4).transpose(0, 2, 1, 3, 4).reshape(h // 2, w // 2, 4, 4)
    alpha = blocks[..., 3] > 0
    n = alpha.sum(-1)
    rgb = blocks[..., :3]
    mean = np.where(n[..., None] > 0, (rgb * alpha[..., None]).sum(-2) / np.maximum(n, 1)[..., None], 0)
    lum = rgb @ [.3, .59, .11]
    mlum = mean @ [.3, .59, .11]
    dev = np.where(alpha, np.abs(lum - mlum[..., None]), -1)
    pick = dev.argmax(-1)
    standout = np.take_along_axis(rgb, pick[..., None, None].repeat(3, -1), -2)[..., 0, :]
    big = np.take_along_axis(dev, pick[..., None], -1)[..., 0] > 85
    out = np.where(big[..., None], standout, mean)
    m = n >= 1
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), np.where(m, 255, 0)]).astype(np.uint8), "RGBA")


def chunky_crisp(img, crisp=.2, lines=.35, colors=40):
    img = img.convert("RGBA")
    w, h = img.size
    small = shrink2(img)
    # crisp texture, form lines and outline on the small grid (so lines and outline come out 2 px wide)
    small = R.match(small, lines=lines, crisp=crisp, colors=colors, outline=False)
    a = np.asarray(small).astype(float)
    m = a[..., 3] > 0
    # one dark ring on the small grid becomes the 2 px outline at full size
    r1 = R.ring(m)
    a[r1, :3] = R.OUTLINE
    big = Image.fromarray(a.astype(np.uint8), "RGBA").resize((small.width * 2, small.height * 2), Image.NEAREST)
    b = np.asarray(big).astype(float)
    bm = b[..., 3] > 0
    b[R.ring(bm), :3] = R.FRINGE  # thin magenta fringe outside, as on the roster
    out = Image.fromarray(b.astype(np.uint8), "RGBA")
    if out.size != (w, h):
        canvas = Image.new("RGBA", (w, h))
        canvas.paste(out, (0, 0))
        out = canvas
    return out


if __name__ == "__main__":
    chunky_crisp(Image.open(sys.argv[1])).save(sys.argv[2])
