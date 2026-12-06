"""Labeled review sheet: name/type, common art, SR art, battle sprite."""
import sys
from PIL import Image, ImageDraw, ImageFont

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        try: return ImageFont.truetype(p, sz)
        except OSError: pass
    return ImageFont.load_default()

def build(out, rows, title):
    sc, pad, lab = 3, 14, 200
    cw, ch = 140 * sc, 96 * sc
    sw = 150 * sc // 1.4
    W = int(lab + 2 * (cw + pad) + sw + pad * 2)
    H = 70 + len(rows) * (ch + 40)
    S = Image.new("RGB", (W, H), (28, 26, 38)); d = ImageDraw.Draw(S)
    d.text((pad, 16), title, font=font(30), fill=(255, 240, 200))
    for x, t in ((lab, "Common"), (lab + cw + pad, "Super Rare"), (lab + 2 * (cw + pad), "Battle sprite")):
        d.text((x, 50), t, font=font(18), fill=(190, 180, 210))
    for j, (name, types, c, r, b) in enumerate(rows):
        y = 76 + j * (ch + 40)
        d.text((pad, y + 10), name, font=font(24), fill=(255, 246, 221))
        d.text((pad, y + 42), types, font=font(17), fill=(170, 220, 160))
        S.paste(Image.open(c).resize((cw, ch), 0), (lab, y))
        S.paste(Image.open(r).resize((cw, ch), 0), (lab + cw + pad, y))
        bi = Image.open(b).convert("RGBA")
        k = min(sw / bi.width, ch / bi.height)
        bi = bi.resize((int(bi.width * k), int(bi.height * k)), 0)
        S.paste(bi, (int(lab + 2 * (cw + pad)), y + (ch - bi.height) // 2), bi)
    S.save(out)
