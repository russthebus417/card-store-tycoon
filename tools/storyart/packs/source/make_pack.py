#!/usr/bin/env python3
"""Build a Wellspring Rare Pack wrapper: 177x323 RGBA pixel art in the same format as the sports wrappers
(sportsWrapperArt in index.html). Art panel = AI render pixelised to 145x192; frame, crimps and lettering are
drawn here in PIL so the text is crisp.

usage: make_pack.py RAW.jpg OUT_PREFIX THEME   (THEME = A | B | C)
writes OUT_PREFIX.png (177x323) and OUT_PREFIX.enc.json ([palette_b64, runs_b64] ready for sportsWrapperArt)
"""
import sys, json, base64, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 177, 323
PANEL = (16, 74, 145, 192)       # x, y, w, h of art interior (matches the sports wrappers)
FONT_SERIF = "/usr/share/fonts/truetype/sand-box/google/Libre Baskerville/LibreBaskerville-VariableFont_wght.ttf"
FONT_MONO = "/usr/share/fonts/truetype/sand-box/google/Courier Prime/CourierPrime-Bold.ttf"

def hx(s): s = s.lstrip('#'); return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

THEMES = {
 # ground, stripe, line_light, line_mid, line_dark, title, title_shadow, crimp_a, crimp_b, gem
 "A": dict(ground="#062b23", stripe="#0a3a30", light="#ffe9a6", mid="#d9a73a", dark="#7a5a1c", title="#f6c453", shadow="#2a1c08",
           crimp_a="#d9a73a", crimp_b="#0d5a4d", gem="#6af6ea", foot="#ffe9a6", name="Grove Well"),
 "B": dict(ground="#0a1030", stripe="#121a4a", light="#e3f6ff", mid="#7fb7e6", dark="#2f4f86", title="#bff4ff", shadow="#050a20",
           crimp_a="#8fc6ee", crimp_b="#f6c453", crimp_c="#1b2a6b", gem="#62e8ff", foot="#bff4ff", name="Moonlit Deep"),
 "C": dict(ground="#d9a23c", stripe="#e8b957", light="#fff4c4", mid="#a8701c", dark="#5c3a0e", title="#3a1654", shadow="#f9dc8c",
           crimp_a="#5c3a0e", crimp_b="#f4cf6c", gem="#46d6e0", foot="#3a1654", name="Golden Dawn"),
}

def silhouette():
    a = np.array(Image.open(os.path.join(HERE, "silhouette.png")).convert("L")) > 0
    return a

def edge_dist(mask):
    """Distance (4-neighbour steps) of each pixel inside the mask from the outside of the mask."""
    d = np.where(mask, 99, 0)
    for _ in range(4):
        up = np.pad(d, 1, constant_values=0)
        m = np.minimum.reduce([up[:-2, 1:-1], up[2:, 1:-1], up[1:-1, :-2], up[1:-1, 2:]])
        d = np.where(mask, np.minimum(d, m + 1), 0)
    return d

def pixelise_panel(raw, colors=72):
    im = Image.open(raw).convert("RGB")
    w, h = im.size
    th = round(w * PANEL[3] / PANEL[2])
    top = (h - th) // 2
    im = im.crop((0, top, w, top + th))
    im = im.resize((PANEL[2] * 2, PANEL[3] * 2), Image.LANCZOS)
    im = im.filter(ImageFilter.MedianFilter(3))
    im = im.resize((PANEL[2], PANEL[3]), Image.BOX)
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=70, threshold=2))
    q = im.quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.Dither.NONE)
    return q.convert("RGB")

def text_mask(txt, font_path, size, width=None, spacing=0, var=None):
    f = ImageFont.truetype(font_path, size)
    if var:
        try: f.set_variation_by_axes([var])
        except Exception: pass
    # measure with letter spacing
    widths = [f.getlength(c) for c in txt]
    tw = int(sum(widths) + spacing * (len(txt) - 1)) + 4
    img = Image.new("L", (tw, size * 2), 0)
    d = ImageDraw.Draw(img)
    x = 2
    for c, cw in zip(txt, widths):
        d.text((x, size // 2), c, font=f, fill=255)
        x += cw + spacing
    bb = img.getbbox()
    return img.crop(bb)

def fit_text(txt, font_path, target_w, size0, spacing=0, var=None):
    size = size0
    while size > 6:
        m = text_mask(txt, font_path, size, spacing=spacing, var=var)
        if m.width <= target_w: return m
        size -= 1
    return m

def stamp(canvas, mask, cx, y, color, shadow=None, soft=None, offset=(1, 1)):
    """Binary text + optional 1px drop shadow + one mid tone for anti-aliased edge."""
    m = np.array(mask).astype(int)
    h, w = m.shape
    x0 = cx - w // 2
    c = np.array(canvas)
    def put(arr_mask, col, ox=0, oy=0):
        ys, xs = np.where(arr_mask)
        for yy, xx in zip(ys, xs):
            X, Y = x0 + xx + ox, y + yy + oy
            if 0 <= X < W and 0 <= Y < H: c[Y, X, :3] = col
    solid = m > 150
    edge = (m > 60) & ~solid
    if shadow is not None: put(solid | edge, shadow, *offset)
    if soft is not None: put(edge, soft)
    put(solid, color)
    return Image.fromarray(c)

def lerp(a, b, t): return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

def build(raw, theme_key):
    T = {k: (hx(v) if isinstance(v, str) and v.startswith('#') else v) for k, v in THEMES[theme_key].items()}
    sil = silhouette()
    ed = edge_dist(sil)
    img = np.zeros((H, W, 4), np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    # ground with diagonal foil stripes (echoes the existing Wildbound booster's diagonal stripes)
    stripe = (((xx + yy) // 9) % 4 == 0)
    ground = np.where(stripe[..., None], np.array(T["stripe"]), np.array(T["ground"]))
    img[..., :3] = ground
    img[..., 3] = np.where(sil, 255, 0)
    out = Image.fromarray(img, "RGBA")
    d = ImageDraw.Draw(out)
    # outer 2px light line along the silhouette
    c = np.array(out)
    c[(ed >= 1) & (ed <= 2), :3] = T["light"]
    out = Image.fromarray(c)
    d = ImageDraw.Draw(out)
    # crimp bands
    for (ya, yb) in [(2, 13), (309, 320)]:
        for x in range(1, W - 1):
            if sil[ya + 2, x] and (x % 5) in (1, 2, 3):
                col = T["crimp_a"]
                if "crimp_c" in T and (x // 5) % 2: col = T["crimp_b"]
                elif theme_key == "A" and (x // 5) % 4 == 2: col = T["crimp_b"]
                d.rectangle([x, ya + 1, x, yb - 1], fill=col)
        d.rectangle([1, ya, W - 2, ya], fill=T["dark"])
        d.rectangle([1, yb, W - 2, yb], fill=T["dark"])
    # inner double frame (gold)
    d.rectangle([10, 21, W - 11, H - 22], outline=T["mid"], width=2)
    d.rectangle([13, 24, W - 14, H - 25], outline=T["dark"], width=1)
    # corner gems on the inner frame
    for (gx, gy) in [(11, 22), (W - 12, 22), (11, H - 23), (W - 12, H - 23)]:
        d.rectangle([gx - 2, gy - 2, gx + 2, gy + 2], fill=T["light"])
        d.rectangle([gx - 1, gy - 1, gx + 1, gy + 1], fill=T["gem"])
    # panel frame: light outline + mid bars (like the sports wrappers)
    px, py, pw, ph = PANEL
    d.rectangle([px - 1, py - 4, px + pw, py + ph + 4], outline=T["light"])
    d.rectangle([px, py - 3, px + pw - 1, py - 1], fill=T["mid"])
    d.rectangle([px, py + ph, px + pw - 1, py + ph + 3], fill=T["mid"])
    panel = pixelise_panel(raw)
    out.paste(panel, (px, py))
    # corner brackets over the art (premium gilt)
    for (bx, by, sx, sy) in [(px, py, 1, 1), (px + pw - 1, py, -1, 1), (px, py + ph - 1, 1, -1), (px + pw - 1, py + ph - 1, -1, -1)]:
        for k in range(9):
            d.point((bx + sx * k, by), fill=T["light"]); d.point((bx, by + sy * k), fill=T["light"])
            if k < 7: d.point((bx + sx * k, by + sy), fill=T["mid"]); d.point((bx + sx, by + sy * k), fill=T["mid"])
    # title
    title = text_mask("WILDBOUND", FONT_SERIF, 21, spacing=1, var=700)
    title = title.resize((128, round(title.height * 128 / title.width * 1.0 * 1.55)), Image.LANCZOS)
    out = stamp(out, title, W // 2, 31, T["title"], shadow=T["shadow"], soft=lerp(T["title"], T["ground"], .45))
    d = ImageDraw.Draw(out)
    # rule with centre diamond
    d.rectangle([20, 60, W - 21, 60], fill=T["light"])
    d.polygon([(W // 2, 56), (W // 2 + 4, 60), (W // 2, 64), (W // 2 - 4, 60)], fill=T["mid"], outline=T["light"])
    d.rectangle([W // 2 - 1, 59, W // 2 + 1, 61], fill=T["gem"])
    # sparkles flanking the title (foil glint)
    def sparkle(cx, cy, r=3):
        for k in range(-r, r + 1):
            d.point((cx + k, cy), fill=T["light"] if abs(k) < r else T["mid"])
            d.point((cx, cy + k), fill=T["light"] if abs(k) < r else T["mid"])
        d.rectangle([cx - 1, cy - 1, cx + 1, cy + 1], fill=T["light"])
        d.point((cx, cy), fill=T["gem"])
    sparkle(19, 36, 4); sparkle(W - 20, 36, 4)
    for (sx, sy) in [(23, 30), (W - 24, 44), (15, 48)]:
        d.point((sx, sy), fill=T["light"])
    # footer: WELLSPRING RARE (+ small ornaments)
    foot = text_mask("WELLSPRING", FONT_MONO, 20, spacing=1)
    foot = foot.resize((100, round(foot.height * 100 / foot.width * 1.15)), Image.LANCZOS)
    out = stamp(out, foot, W // 2, 276, T["foot"], shadow=None, soft=lerp(T["foot"], T["ground"], .5))
    foot2 = text_mask("RARE PACK", FONT_MONO, 11, spacing=3)
    out = stamp(out, foot2, W // 2, 291, T["title"] if theme_key != "C" else T["foot"], shadow=None, soft=lerp(T["foot"], T["ground"], .5))
    d = ImageDraw.Draw(out)
    for sx in (21, W - 22):
        d.polygon([(sx, 285), (sx + 4, 290), (sx, 295), (sx - 4, 290)], fill=T["gem"], outline=T["light"])
    # re-apply silhouette alpha
    c = np.array(out)
    c[..., 3] = np.where(sil, 255, 0)
    return Image.fromarray(c, "RGBA")

def encode(img):
    a = np.array(img.convert("RGBA"))
    flat = [tuple(p) if p[3] else (0, 0, 0, 0) for p in a.reshape(-1, 4)]
    pal = {}
    idx = []
    for p in flat:
        if p not in pal: pal[p] = len(pal)
        idx.append(pal[p])
    assert len(pal) <= 256, len(pal)
    runs = bytearray()
    i = 0
    while i < len(idx):
        n = 1
        while i + n < len(idx) and idx[i + n] == idx[i] and n < 255: n += 1
        runs += bytes([n, idx[i]]); i += n
    colors = bytearray()
    for p in pal: colors += bytes(p)
    return [base64.b64encode(bytes(colors)).decode(), base64.b64encode(bytes(runs)).decode()], len(pal)

if __name__ == "__main__":
    raw, prefix, theme = sys.argv[1:4]
    im = build(raw, theme)
    im.save(prefix + ".png")
    enc, n = encode(im)
    json.dump(enc, open(prefix + ".enc.json", "w"))
    print(prefix, "colors", n, "enc bytes", sum(len(s) for s in enc))
