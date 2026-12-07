"""Import AI-generated art for a story creature into the game.

usage: python3 tools/storyart/import_art.py <Name> --sprite S.png --common C.png --sr R.png [--html index.html] [--raw]

--raw: the images are finished output of tools/storyart/pixelize.py and are copied unchanged (lossless).
       This is the approved pipeline for story art; the non-raw path is the old auto-crop/resize.
                                            [--crop-common x0,y0,x1,y1] [--crop-sr ...] [--focus-common 0.5,0.5]

- Battle sprite: magenta (or any flat) background removed, edges cleaned, cropped,
  scaled to fit 144x126, saved as assets/wildbound/battle/<id>.webp.
- Card art: cropped to the 145:96 card window (centred on --focus), scaled to 145x96,
  inlined into index.html (illustratedPrints) as WebP.
- The creature's name is added to storyArtReady, which makes it appear in the game.
Any of the three images can be given on its own (e.g. to replace one).
"""
import argparse
import base64
import io
import os
import re
import sys
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def _story1_name():
    """Story creature #1's name comes from the single STORY1_NAME constant in index.html."""
    try:
        html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
        return re.search(r'const STORY1_NAME = "([^"]+)";', html).group(1)
    except Exception:
        return "Pebblewell"


STORY1 = _story1_name()
STORY = [STORY1, "Briarbore", "Dolmaroth", "Thistleroll", "Oakengale", "Pearlward", "Beaconclaw", "Surgemare", "Conchorus", "Lumiathan", "Tallowyn", "Forgemaw", "Scorchswift", "Ashgeist", "Glazarch", "Scythyst", "Terravast", "Razorfan", "Ambryx", "Sphynox", "Spindrel", "Tempestrum", "Dandeleon", "Origash", "Cirrobaleen", "Crescendrake", "Fenwraith", "Augurion", "Somnelle", "Coronath"]
CARD_W, CARD_H = 145, 96
SPRITE_W, SPRITE_H = 144, 126


def cut_background(img, tol=60):
    """Remove the flat background colour (sampled from the corners) by flood fill from the edges."""
    rgb = np.asarray(img.convert("RGB")).astype(int)
    h, w = rgb.shape[:2]
    corners = np.array([rgb[0, 0], rgb[0, -1], rgb[-1, 0], rgb[-1, -1]])
    bg = np.median(corners, axis=0)
    dist = np.sqrt(((rgb - bg) ** 2).sum(-1))
    near = dist < tol
    # flood fill from the border through near-background pixels
    mask = np.zeros((h, w), bool)
    stack = [(y, x) for x in range(w) for y in (0, h - 1)] + [(y, x) for y in range(h) for x in (0, w - 1)]
    while stack:
        y, x = stack.pop()
        if mask[y, x] or not near[y, x]:
            continue
        mask[y, x] = True
        if y > 0: stack.append((y - 1, x))
        if y < h - 1: stack.append((y + 1, x))
        if x > 0: stack.append((y, x - 1))
        if x < w - 1: stack.append((y, x + 1))
    alpha = (~mask).astype(float)
    # soften the edge: partially transparent where colour is close to background
    edge = (~mask) & (dist < tol * 1.8)
    alpha[edge] = np.clip((dist[edge] - tol) / (tol * .8), .15, 1)
    # despill: pull background tint out of edge pixels
    out = rgb.astype(float)
    a = alpha[..., None]
    spill = (1 - a) * .9
    out = np.clip((out - bg * spill) / np.maximum(1 - spill, .1), 0, 255)
    rgba = np.dstack([out, alpha * 255]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA"), bg


def finish_sprite(img):
    a = np.asarray(img)[..., 3]
    ys, xs = np.nonzero(a > 40)
    img = img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    k = min(SPRITE_W / img.width, SPRITE_H / img.height)
    size = (max(1, round(img.width * k)), max(1, round(img.height * k)))
    # premultiply so edges don't pick up background colour while shrinking
    arr = np.asarray(img).astype(float)
    arr[..., :3] *= arr[..., 3:4] / 255
    small = Image.fromarray(arr.astype(np.uint8), "RGBA").resize(size, Image.LANCZOS)
    s = np.asarray(small).astype(float)
    al = s[..., 3:4]
    s[..., :3] = np.where(al > 0, s[..., :3] * 255 / np.maximum(al, 1), 0)
    s[..., 3] = np.where(s[..., 3] > 110, 255, 0)  # crisp pixel-art edge
    return Image.fromarray(np.clip(s, 0, 255).astype(np.uint8), "RGBA")


def card_crop(img, box=None, focus=(.5, .5)):
    img = img.convert("RGB")
    if box:
        img = img.crop(box)
    w, h = img.size
    target = CARD_W / CARD_H
    if w / h > target:
        nw = round(h * target)
        x0 = round(min(max(focus[0] * w - nw / 2, 0), w - nw))
        img = img.crop((x0, 0, x0 + nw, h))
    else:
        nh = round(w / target)
        y0 = round(min(max(focus[1] * h - nh / 2, 0), h - nh))
        img = img.crop((0, y0, w, y0 + nh))
    img = img.resize((CARD_W, CARD_H), Image.LANCZOS)
    return img.filter(ImageFilter.UnsharpMask(radius=.6, percent=60, threshold=2))


def webp_b64(img, quality=88):
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=quality, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def set_art(html, number, uri):
    start = html.index("const illustratedPrints = {")
    end = html.index("\n  };", start)
    block = html[start:end]
    entry = re.compile(r'\n    %d: "data:image/[^"]*",?' % number)
    if entry.search(block):
        block = entry.sub(lambda m: '\n    %d: "%s",' % (number, uri), block, count=1)
    else:
        head = "const illustratedPrints = {"
        block = head + '\n    %d: "%s",' % (number, uri) + block[len(head):]
    return html[:start] + block + html[end:]


def mark_ready(html, name):
    m = re.search(r"const storyArtReady = new Set\(\[(.*?)\]\);", html)
    names = [n for n in re.findall(r'"([^"]+)"', m.group(1)) if n in STORY]
    if "STORY1_NAME" in m.group(1):
        names.append(STORY1)
    if name not in names:
        names.append(name)
    names = sorted(set(names), key=STORY.index)
    # story creature #1 is written as the STORY1_NAME constant so its name lives in one place
    items = ["STORY1_NAME" if n == STORY1 else '"%s"' % n for n in names]
    return html[:m.start()] + "const storyArtReady = new Set([" + ", ".join(items) + "]);" + html[m.end():]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name", choices=STORY)
    ap.add_argument("--sprite"); ap.add_argument("--common"); ap.add_argument("--sr")
    ap.add_argument("--sir", help="Special Illustration Rare art: a full-card WebP/PNG (about 384x538), inlined as print 400+n unchanged")
    ap.add_argument("--html", default=os.path.join(ROOT, "index.html"))
    ap.add_argument("--assets", default=os.path.join(ROOT, "assets", "wildbound", "battle"))
    ap.add_argument("--crop-common"); ap.add_argument("--crop-sr")
    ap.add_argument("--focus-common", default=".5,.5"); ap.add_argument("--focus-sr", default=".5,.5")
    ap.add_argument("--preview", help="folder to write the processed images for checking")
    ap.add_argument("--no-ready", action="store_true", help="don't mark the creature as ready")
    ap.add_argument("--raw", action="store_true",
                    help="images are finished pixelize.py output: copy them unchanged (lossless WebP, no cut/crop/resize/sharpen)")
    ap.add_argument("--no-touchup", action="store_true",
                    help="skip chunkycrisp.py (the standard sprite look: 2x pixels, crisp texture, dark outline)")
    a = ap.parse_args()
    idx = STORY.index(a.name) + 1
    cid = 151 + idx
    html = open(a.html, encoding="utf-8").read()
    box = lambda v: tuple(int(x) for x in v.split(",")) if v else None
    foc = lambda v: tuple(float(x) for x in v.split(","))
    if a.sprite and a.raw:
        sp = Image.open(a.sprite).convert("RGBA")
        assert sp.width <= SPRITE_W and sp.height <= SPRITE_H, "raw sprite must fit 144x126"
        if not a.no_touchup:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import chunkycrisp
            sp = chunkycrisp.chunky_crisp(sp)
        sp.save(os.path.join(a.assets, "%d.webp" % cid), "WEBP", lossless=True, quality=100, method=6)
        if a.preview: sp.save(os.path.join(a.preview, a.name + "_sprite.png"))
        print("sprite (raw)", sp.size)
    elif a.sprite:
        cut, bg = cut_background(Image.open(a.sprite))
        sp = finish_sprite(cut)
        sp.save(os.path.join(a.assets, "%d.webp" % cid), "WEBP", quality=92, method=6)
        if a.preview: sp.save(os.path.join(a.preview, a.name + "_sprite.png"))
        print("sprite", sp.size, "background", bg.astype(int).tolist())
    if a.sir:
        raw = open(a.sir, "rb").read()
        if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
            uri = "data:image/webp;base64," + base64.b64encode(raw).decode()
        else:
            buf = io.BytesIO(); Image.open(a.sir).convert("RGB").save(buf, "WEBP", lossless=True, quality=100, method=6)
            uri = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
        html = set_art(html, 400 + idx, uri)
        print("sir -> print", 400 + idx)
    for kind, path, crop, focus, number in (("common", a.common, a.crop_common, a.focus_common, 340 + idx),
                                             ("sr", a.sr, a.crop_sr, a.focus_sr, 370 + idx)):
        if not path:
            continue
        if a.raw:
            art = Image.open(path).convert("RGB")
            assert art.size == (CARD_W, CARD_H), "raw card art must be 145x96"
            buf = io.BytesIO(); art.save(buf, "WEBP", lossless=True, quality=100, method=6)
            html = set_art(html, number, "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode())
        else:
            art = card_crop(Image.open(path), box(crop), foc(focus))
            html = set_art(html, number, webp_b64(art))
        if a.preview: art.save(os.path.join(a.preview, a.name + "_" + kind + ".png"))
        print(kind, "-> print", number)
    if not a.no_ready:
        html = mark_ready(html, a.name)
    open(a.html, "w", encoding="utf-8").write(html)
    print("done:", a.name, "creature #%d" % cid)


if __name__ == "__main__":
    main()
