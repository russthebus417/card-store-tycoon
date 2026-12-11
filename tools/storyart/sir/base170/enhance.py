# Punch up the three SIR paintings: colour grade, bloom, light rays from the light source, an energy burst
# behind the creature, a vignette, and crisp pixel sparkles/particles in each card's theme.
import numpy as np, random, sys
from PIL import Image, ImageFilter
SRC = 'tools/storyart/sir/base170/sheet_orchardusk_abyssail_altostrider.png'
OUT = 'tools/storyart/sir/base170/'
W, H = 384, 538
sheet = Image.open(SRC).convert('RGB')
boxes = [(1, 2, 610, 855), (613, 2, 1222, 855), (1226, 2, 1835, 855)]
# per card: creature centre, light source (fractions of the card), burst colour, particle kinds/colours
CFG = [
  dict(name='Orchardusk', num=170, c=(.49, .50), light=(.74, .13), burst=(255, 120, 210), ray=(220, 200, 255), sat=1.25,
       parts=[('petal', [(255, 120, 190), (255, 170, 220), (255, 90, 160)], 34), ('firefly', [(255, 230, 120), (255, 200, 90)], 30), ('star', [(255, 245, 255)], 10)]),
  dict(name='Abyssail', num=172, c=(.55, .44), light=(.48, -.05), burst=(150, 110, 255), ray=(140, 255, 245), sat=1.22,
       parts=[('bubble', [(170, 255, 250), (200, 240, 255)], 26), ('firefly', [(190, 120, 255), (120, 255, 240), (230, 170, 255)], 46), ('star', [(225, 255, 255)], 10)]),
  dict(name='Altostrider', num=174, c=(.56, .45), light=(.85, .37), burst=(255, 205, 120), ray=(255, 225, 160), sat=1.2,
       parts=[('feather', [(255, 250, 240), (230, 240, 255)], 14), ('firefly', [(255, 230, 150), (255, 255, 220)], 40), ('star', [(255, 250, 220)], 14)]),
]
def screen(a, b): return 1 - (1 - a) * (1 - b)
def rays(shape, cx, cy, n, seed, width=.5, falloff=1.0):
    h, w = shape; yy, xx = np.mgrid[0:h, 0:w]
    ang = np.arctan2(yy - cy, xx - cx); d = np.hypot(xx - cx, yy - cy) / max(w, h)
    rng = np.random.RandomState(seed); m = np.zeros(shape)
    for k in range(n):
        a0, wd, st = rng.uniform(-np.pi, np.pi), rng.uniform(.02, .07) * width, rng.uniform(.4, 1)
        da = np.angle(np.exp(1j * (ang - a0)))
        m += st * np.clip(1 - np.abs(da) / wd, 0, 1) ** 1.5
    return np.clip(m, 0, 1) * np.exp(-d * 2.2 * falloff)
def enhance(img, cfg, seed):
    a = np.asarray(img.resize((W, H), Image.LANCZOS)).astype(float) / 255
    # colour grade: saturation, contrast curve, local contrast
    g = a.mean(axis=2, keepdims=True); a = np.clip(g + (a - g) * cfg['sat'], 0, 1)
    a = np.clip(.5 + (a - .5) * 1.12, 0, 1)
    blur = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12))).astype(float) / 255
    a = np.clip(a + (a - blur) * .45, 0, 1)
    lum = a @ [.3, .59, .11]
    # bloom on the brightest parts
    br = np.clip((lum - .55) / .45, 0, 1)[..., None] * a
    bl = np.asarray(Image.fromarray((br * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(float) / 255
    a = screen(a, bl * .9)
    # light rays from the light source
    lx, ly = cfg['light'][0] * W, cfg['light'][1] * H
    r = rays((H, W), lx, ly, 26, seed, 1.0, .8)[..., None] * np.array(cfg['ray']) / 255
    a = screen(a, r * .42)
    # energy burst behind/around the creature: soft radial glow + thin rays
    cx, cy = cfg['c'][0] * W, cfg['c'][1] * H
    yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot((xx - cx) / W, (yy - cy) / H)
    glow = np.exp(-(d / .32) ** 2)[..., None] * np.array(cfg['burst']) / 255
    burst = rays((H, W), cx, cy, 40, seed + 7, .6, 1.4)[..., None] * np.array(cfg['burst']) / 255
    import cv2
    m = np.asarray(Image.open(OUT + 'mask_%d.png' % cfg['num'])).astype(np.uint8)
    mf = m.astype(float) / 255
    soft = cv2.GaussianBlur(mf, (0, 0), 16)
    outside = 1 - cv2.GaussianBlur(mf, (0, 0), 1.2)
    # dim the background so the creature pops, then the burst and an aura hugging the silhouette
    a = a * (.7 + .3 * np.clip(soft * 1.6, 0, 1))[..., None]
    a = screen(a, (glow * .32 + burst * .45) * outside[..., None])
    halo = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(float) / 255, (0, 0), 7)
    aura = np.clip(halo * 1.5, 0, 1) * outside
    a = screen(a, aura[..., None] * np.array(cfg['burst']) / 255 * .8)
    # rim light along the creature's edge
    edge = np.clip(mf - cv2.erode(m, np.ones((3, 3), np.uint8)).astype(float) / 255, 0, 1)
    edge = cv2.GaussianBlur(edge, (0, 0), .8)
    a = screen(a, edge[..., None] * np.array(cfg['ray']) / 255 * .75)
    # creature a touch richer
    g2 = a.mean(axis=2, keepdims=True); rich = np.clip(g2 + (a - g2) * 1.15, 0, 1)
    a = a + (rich - a) * mf[..., None]
    # vignette, so the middle pops
    v = np.clip(1 - (np.hypot((xx - cx) / W, (yy - cy) / H) - .3) * 1.2, .5, 1)[..., None]
    a = a * v
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    return sparkle(out, cfg, seed)
def put(px, x, y, col, al=1.0):
    if 0 <= x < W and 0 <= y < H:
        o = px[x, y]; px[x, y] = tuple(int(o[i] + (col[i] - o[i]) * al) for i in range(3))
def sparkle(img, cfg, seed):
    rng = random.Random(seed); px = img.load(); cx, cy = cfg['c'][0] * W, cfg['c'][1] * H
    for kind, cols, n in cfg['parts']:
        for _ in range(int(n * 1.5)):
            # particles cluster loosely around the creature, some anywhere
            if rng.random() < .65: x, y = int(rng.gauss(cx, W * .28)), int(rng.gauss(cy, H * .22))
            else: x, y = rng.randrange(W), rng.randrange(H)
            col = rng.choice(cols)
            if kind == 'star':      # 4-point twinkle
                L = rng.choice([2, 3, 3, 4, 5, 6, 8])
                for k in range(-L, L + 1):
                    al = 1 - abs(k) / (L + 1)
                    put(px, x + k, y, col, al); put(px, x, y + k, col, al)
                put(px, x, y, (255, 255, 255))
            elif kind == 'firefly': # glowing dot with a soft halo
                for dx in range(-2, 3):
                    for dy in range(-2, 3):
                        dd = abs(dx) + abs(dy)
                        if dd <= 2: put(px, x + dx, y + dy, col, [1, .55, .22][dd])
                put(px, x, y, (255, 255, 255), .8)
            elif kind == 'petal':   # little 3x2 petal shapes
                for dx, dy in [(0, 0), (1, 0), (1, 1), (2, 1)][: rng.choice([3, 4])]:
                    put(px, x + dx, y + dy, col, .95)
            elif kind == 'bubble':  # ring bubble
                R = rng.choice([2, 2, 3, 4])
                for t in range(24):
                    import math
                    put(px, int(round(x + R * math.cos(t / 24 * 6.283))), int(round(y + R * math.sin(t / 24 * 6.283))), col, .8)
                put(px, x - R // 2, y - R // 2, (255, 255, 255), .9)
            elif kind == 'feather': # small drifting feather: a slanted line with barbs
                L = rng.choice([5, 6, 7])
                for k in range(L):
                    put(px, x + k, y + k // 2, col, .9)
                    if k % 2: put(px, x + k, y + k // 2 - 1, col, .6)
    return img
seeds = [11, 23, 37]
for i, cfg in enumerate(CFG):
    src = sheet.crop(boxes[i])
    src.resize((W, H), Image.LANCZOS).save(OUT + 'before_%d.png' % cfg['num'])
    enhance(src, cfg, seeds[i]).save(OUT + 'after_%d.png' % cfg['num'])
# side-by-side preview
ims = [Image.open(OUT + n % c['num']) for c in CFG for n in ('before_%d.png', 'after_%d.png')]
pv = Image.new('RGB', (W * 3, H * 2))
for i, c in enumerate(CFG):
    pv.paste(Image.open(OUT + 'before_%d.png' % c['num']), (i * W, 0)); pv.paste(Image.open(OUT + 'after_%d.png' % c['num']), (i * W, H))
pv.save(OUT + 'preview.png')
print('ok')
