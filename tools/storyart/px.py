"""Tiny pixel-art renderer for the Wildbound story creatures.

Creatures are built from shaded primitives (ellipsoids, tapered limbs, polygons,
leaves) on a low-resolution canvas, then outlined. Backgrounds are procedural.
Run batch scripts (e.g. grove.py) to produce card art and battle sprites.
"""
import colorsys
import math
import numpy as np
from PIL import Image

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5
LIGHT = np.array([-.55, -.7, .55])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def shift(rgb, dh=0., ds=1., dv=1.):
    h, s, v = colorsys.rgb_to_hsv(*(np.clip(rgb, 0, 255) / 255))
    h = (h + dh / 360) % 1
    return np.array(colorsys.hsv_to_rgb(h, min(1, s * ds), min(1, v * dv))) * 255


def toward(h, target, amt):
    """Move hue h (0..1) toward target hue (deg) by amt degrees."""
    t = target / 360
    d = ((t - h + .5) % 1) - .5
    return math.copysign(min(abs(d) * 360, amt), d)


def ramp(col):
    """5 tones: deep shadow, shadow, base, light, highlight (hue-shifted)."""
    rgb = hexrgb(col) if isinstance(col, str) else np.array(col, float)
    h, s, v = colorsys.rgb_to_hsv(*(rgb / 255))
    cool, warm = toward(h, 250, 22), toward(h, 55, 14)
    return [
        shift(rgb, cool, 1.15, .48),
        shift(rgb, cool * .55, 1.08, .7),
        rgb,
        shift(rgb, warm * .6, .86, 1.16),
        shift(rgb, warm, .62, 1.32),
    ]


def tone_index(t):
    return np.select([t < .25, t < .45, t < .7, t < .9], [0, 1, 2, 3], 4)


class Layer:
    """A sprite layer: per-pixel colour, id and front-ness for outlines."""

    def __init__(self, w, h, seed=1):
        self.w, self.h = w, h
        self.rgb = np.zeros((h, w, 3))
        self.a = np.zeros((h, w), bool)
        self.id = np.zeros((h, w), int)
        self.dark = np.zeros((h, w, 3))  # outline colour per pixel
        self.noline = np.zeros((h, w), bool)
        self.n = 0
        yy, xx = np.mgrid[0:h, 0:w]
        self.X, self.Y = xx + .5, yy + .5
        self.bay = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
        self.rng = np.random.default_rng(seed)
        self.T = (0, 0, 1, False)  # ox, oy, scale, flip

    # --- transform: shapes are given in local units --------------------
    def place(self, ox, oy, scale=1., flip=False):
        self.T = (ox, oy, scale, flip)

    def tx(self, x, y):
        ox, oy, s, f = self.T
        return (ox + (-x if f else x) * s, oy + y * s)

    def ts(self, r):
        return r * self.T[2]

    def local(self):
        """Local coordinates of every pixel centre."""
        ox, oy, s, f = self.T
        lx = (self.X - ox) / s
        if f:
            lx = -lx
        return lx, (self.Y - oy) / s

    # --- painting ------------------------------------------------------
    def paint(self, mask, t, col, tex=0., line=True, keep=None):
        if not mask.any():
            return
        self.n += 1
        r = ramp(col)
        t = t + self.bay * .07
        if tex:
            t = t + (self.rng.random(t.shape) - .5) * tex
        idx = tone_index(np.clip(t, 0, 1))
        pal = np.array(r)
        out = pal[idx]
        m = mask if keep is None else mask & keep
        self.rgb[m] = out[m]
        self.a[m] = True
        self.id[m] = self.n
        self.dark[m] = shift(r[0], 0, 1.1, .55)
        self.noline[m] = not line

    def ell(self, cx, cy, rx, ry, col, rot=0., tex=0., flat=False, bright=0., line=True, keep=None):
        lx, ly = self.local()
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        dx, dy = lx - cx, ly - cy
        u = (dx * c + dy * s) / rx
        v = (-dx * s + dy * c) / ry
        d2 = u * u + v * v
        mask = d2 <= 1
        if flat:
            t = np.full(d2.shape, .58 + bright)
        else:
            nz = np.sqrt(np.clip(1 - d2, 0, 1))
            # rotate normal back to screen
            nx, ny = u * c - v * s, u * s + v * c
            if self.T[3]:
                nx = -nx
            d = nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]
            t = .5 + .55 * d + bright
        self.paint(mask, t, col, tex, line, keep)
        return mask

    def limb(self, x1, y1, x2, y2, r1, r2, col, tex=0., bright=0., line=True, cap=True):
        lx, ly = self.local()
        vx, vy = x2 - x1, y2 - y1
        L2 = vx * vx + vy * vy or 1e-6
        t = np.clip(((lx - x1) * vx + (ly - y1) * vy) / L2, 0, 1)
        px, py = x1 + vx * t, y1 + vy * t
        r = r1 + (r2 - r1) * t
        dx, dy = lx - px, ly - py
        d = np.sqrt(dx * dx + dy * dy)
        mask = d <= r
        if not cap:
            tt = ((lx - x1) * vx + (ly - y1) * vy) / L2
            mask &= (tt >= 0) & (tt <= 1)
        nn = np.clip(d / np.maximum(r, 1e-6), 0, 1)
        nx, ny = dx / np.maximum(d, 1e-6) * nn, dy / np.maximum(d, 1e-6) * nn
        if self.T[3]:
            nx = -nx
        nz = np.sqrt(np.clip(1 - nn * nn, 0, 1))
        sh = .5 + .55 * (nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]) + bright
        self.paint(mask, sh, col, tex, line)
        return mask

    def chain(self, pts, radii, col, tex=0., bright=0., line=True):
        for i in range(len(pts) - 1):
            self.limb(*pts[i], *pts[i + 1], radii[i], radii[i + 1], col, tex, bright, line)

    def curve(self, p0, p1, p2, r0, r1, col, n=8, tex=0., bright=0., line=True):
        pts = []
        for i in range(n + 1):
            t = i / n
            pts.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                        (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
        radii = [r0 + (r1 - r0) * i / n for i in range(n + 1)]
        self.chain(pts, radii, col, tex, bright, line)
        return pts

    def poly(self, pts, col, shade="grad", tex=0., bright=0., line=True):
        lx, ly = self.local()
        mask = np.zeros(lx.shape, bool)
        n = len(pts)
        j = n - 1
        for i in range(n):
            xi, yi = pts[i]
            xj, yj = pts[j]
            cond = ((yi > ly) != (yj > ly)) & (lx < (xj - xi) * (ly - yi) / ((yj - yi) or 1e-9) + xi)
            mask ^= cond
            j = i
        ys = [p[1] for p in pts]
        y0, y1 = min(ys), max(ys)
        if shade == "grad":
            t = .72 - (ly - y0) / max(1e-6, y1 - y0) * .38 + bright
        elif shade == "side":
            xs = [p[0] for p in pts]
            x0, x1 = min(xs), max(xs)
            k = (lx - x0) / max(1e-6, x1 - x0)
            if self.T[3]:
                k = 1 - k
            t = .78 - k * .4 - (ly - y0) / max(1e-6, y1 - y0) * .15 + bright
        else:
            t = np.full(lx.shape, .58 + bright)
        self.paint(mask, t, col, tex, line)
        return mask

    def leaf(self, x, y, length, width, ang, col, rib=True, bright=0., line=True):
        a = math.radians(ang)
        c, s = math.cos(a), math.sin(a)
        pts = []
        for i in range(13):
            t = i / 12
            w = math.sin(t * math.pi) ** .8 * width
            pts.append((t * length, -w))
        for i in range(12, -1, -1):
            t = i / 12
            w = math.sin(t * math.pi) ** .8 * width
            pts.append((t * length, w))
        P = [(x + px * c - py * s, y + px * s + py * c) for px, py in pts]
        lx, ly = self.local()
        m = self.poly(P, col, "flat", 0, bright, line)
        # lighter upper half for volume
        side = ((lx - x) * -s + (ly - y) * c) < 0
        hi = m & side
        if hi.any():
            r = ramp(col)
            self.rgb[hi] = r[3]
        if rib:
            tpos = ((lx - x) * c + (ly - y) * s)
            dpos = np.abs((lx - x) * -s + (ly - y) * c)
            rm = m & (dpos < .5 / self.T[2] + .25) & (tpos > length * .08) & (tpos < length * .85)
            self.rgb[rm] = ramp(col)[1]
        return m

    def dot(self, x, y, col, r=0.):
        """Flat pixel(s) drawn on top, no outline."""
        X, Y = self.tx(x, y)
        rr = self.ts(r)
        m = (self.X - X) ** 2 + (self.Y - Y) ** 2 <= max(rr, .5) ** 2 + .01
        rgb = hexrgb(col) if isinstance(col, str) else col
        self.rgb[m] = rgb
        self.a[m] = True
        self.noline[m] = True
        return m

    def eye(self, x, y, r, iris="#e8a020", pupil="#1a1020", look=(0, 0), lid=None, angry=0., shine=True):
        """Glossy round eye."""
        X, Y = self.tx(x, y)
        R = self.ts(r)
        d = np.sqrt((self.X - X) ** 2 + (self.Y - Y) ** 2)
        ring = d <= R + .55
        self.rgb[ring] = hexrgb("#16121e")
        self.a[ring] = True
        self.noline[ring] = True
        self.n += 1
        self.id[ring] = self.n
        inner = d <= R - .15
        ir = ramp(iris)
        ty = (self.Y - (Y - R)) / max(2 * R, 1)
        self.rgb[inner] = np.array(ir)[np.clip((4 - ty * 3.2).astype(int), 1, 4)][inner]
        lxo, lyo = look
        fx = -1 if self.T[3] else 1
        P = (self.X - (X + lxo * R * .35 * fx)) ** 2 + (self.Y - (Y + lyo * R * .35)) ** 2 <= (R * .5) ** 2
        self.rgb[P & inner] = hexrgb(pupil)
        if shine:
            hx, hy = X - R * .38 * fx, Y - R * .4
            sm = (self.X - hx) ** 2 + (self.Y - hy) ** 2 <= max(R * .26, .5) ** 2
            self.rgb[sm & inner] = 255
        if lid:
            lm = inner & (self.Y < Y - R + 2 * R * lid)
            self.rgb[lm] = hexrgb("#16121e") if lid > .9 else ramp(self.lidcol)[2] if hasattr(self, "lidcol") else hexrgb("#16121e")
        if angry:
            # slanted brow cut: hide top inner corner
            k = (self.Y - (Y - R * .2)) < -(self.X - X) * fx * angry
            self.rgb[inner & k] = hexrgb("#16121e")

    def finish(self, outline=True, inner=True):
        """Return RGBA image with outlines."""
        rgb, a = self.rgb.copy(), self.a.copy()
        if inner:
            # darken back-part pixels touching a part drawn in front
            ids = self.id
            edge = np.zeros(a.shape, bool)
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                sh = np.roll(np.roll(ids, dy, 0), dx, 1)
                edge |= (sh > ids) & a & np.roll(np.roll(a, dy, 0), dx, 1) & ~self.noline & ~np.roll(np.roll(self.noline, dy, 0), dx, 1)
            rgb[edge] = rgb[edge] * .62 + self.dark[edge] * .38
        if outline:
            out = np.zeros(a.shape, bool)
            col = np.zeros(rgb.shape)
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                sa = np.roll(np.roll(a, dy, 0), dx, 1)
                sd = np.roll(np.roll(self.dark, dy, 0), dx, 1)
                new = sa & ~a & ~out
                col[new] = sd[new]
                out |= new
            rgb[out] = col[out]
            a = a | out
        img = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
        return Image.fromarray(img, "RGBA")


# ---------------------------------------------------------------- scenery
def noise(w, h, scale, seed):
    rng = np.random.default_rng(seed)
    gw, gh = int(w / scale) + 3, int(h / scale) + 3
    g = rng.random((gh, gw))
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((int(gw * scale), int(gh * scale)), Image.BICUBIC)
    return np.asarray(im, float)[:h, :w] / 255


class Scene:
    def __init__(self, w=128, h=96, seed=3):
        self.w, self.h = w, h
        self.rgb = np.zeros((h, w, 3))
        yy, xx = np.mgrid[0:h, 0:w]
        self.X, self.Y = xx + .5, yy + .5
        self.rng = np.random.default_rng(seed)
        self.seed = seed
        self.bay = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]

    def fill(self, mask, cols, t):
        """Paint mask with a list of colours indexed by t in 0..1 (dithered)."""
        pal = np.array([hexrgb(c) if isinstance(c, str) else c for c in cols])
        idx = np.clip(((t + self.bay * .9 / len(cols)) * len(cols)).astype(int), 0, len(cols) - 1)
        self.rgb[mask] = pal[idx][mask]

    def gradient(self, top, bottom, y0=0, y1=None, steps=6):
        y1 = self.h if y1 is None else y1
        t = np.clip((self.Y - y0) / max(1, y1 - y0), 0, 1)
        cols = [hexrgb(top) * (1 - k / (steps - 1)) + hexrgb(bottom) * k / (steps - 1) for k in range(steps)]
        m = (self.Y >= y0) & (self.Y < y1)
        self.fill(m, cols, t)

    def mottled(self, base, amt=.12, scale=6, diag=True):
        """Painterly backdrop like the common prints: base tones with soft streaks."""
        n = noise(self.w, self.h, scale, self.seed) * .6 + noise(self.w, self.h, scale / 2.5, self.seed + 1) * .4
        if diag:
            n = n * .7 + (np.sin((self.X + self.Y) * .35) * .5 + .5) * .3
        r = ramp(base)
        self.fill(np.ones((self.h, self.w), bool), [r[1], shift(r[2], 0, 1, .9), r[2], shift(r[2], 0, .95, 1.07)], n)

    def hills(self, y, amp, col, freq=.06, seed=0, tex=.0):
        ph = self.rng.random() * 6
        top = y + np.sin(self.X[0] * freq + ph) * amp + np.sin(self.X[0] * freq * 2.7 + ph * 2) * amp * .35
        m = self.Y >= top[None, :]
        r = ramp(col)
        t = np.clip((self.Y - top[None, :]) / 18, 0, 1)
        t = 1 - t * .6 + (noise(self.w, self.h, 3, self.seed + seed) - .5) * tex
        self.fill(m, [r[1], r[2], r[3]], np.clip(t, 0, .999))
        # rim light
        rim = m & (self.Y - top[None, :] < 1.2)
        self.rgb[rim] = r[3]
        return top

    def treeline(self, y, col, h=16, seed=0, n=10):
        rng = np.random.default_rng(self.seed + seed)
        r = ramp(col)
        for i in range(n):
            cx = rng.random() * self.w
            hh = h * (.6 + rng.random() * .6)
            rad = hh * .45
            m = ((self.X - cx) / rad) ** 2 + ((self.Y - (y - hh * .55)) / (hh * .6)) ** 2 <= 1
            m |= (np.abs(self.X - cx) < 1) & (self.Y > y - hh * .3) & (self.Y < y + 2)
            t = .6 - (self.X - cx) / rad * .25 - (self.Y - (y - hh)) / hh * .2
            self.fill(m, [r[0], r[1], r[2]], np.clip(t, 0, .999))

    def rays(self, x, y, col, n=5, alpha=.22, spread=50, start=40, width=3.5):
        """Soft god-rays: lighten bands fanning down from (x, y)."""
        ang = np.degrees(np.arctan2(self.Y - y, self.X - x))
        band = np.zeros(ang.shape)
        for i in range(n):
            a0 = start + i * spread / max(1, n - 1) + self.rng.random() * 4
            band = np.maximum(band, np.clip(1 - np.abs(ang - a0) / (width * (1 + i % 2 * .5)), 0, 1))
        fade = np.clip(1 - np.hypot(self.X - x, self.Y - y) / (self.w * 1.05), 0, 1)
        k = band * alpha * fade
        k = np.round((k + self.bay * .1) * 5) / 5
        c = hexrgb(col)
        self.rgb = self.rgb + (c - self.rgb) * k[..., None]

    def trunk(self, x, w, col="#5a4028", top=0, bottom=None, seed=0):
        bottom = self.h if bottom is None else bottom
        n = noise(self.w, self.h, 2, self.seed + 300 + seed)
        m = (np.abs(self.X - x - np.sin(self.Y * .08 + seed) * 1.5) < w / 2) & (self.Y >= top) & (self.Y < bottom)
        r = ramp(col)
        t = np.clip(.8 - (self.X - x + w / 2) / w * .65 + (n - .5) * .5, 0, .999)
        self.fill(m, [r[0], r[1], r[2], r[3]], t)

    def canopy(self, y, col, seed=0, n=14):
        """Leaf masses hanging along the top edge."""
        rng = np.random.default_rng(self.seed + 400 + seed)
        r = ramp(col)
        for i in range(n):
            cx = rng.random() * self.w
            cy = y * (.3 + rng.random() * .8)
            rad = 7 + rng.random() * 9
            m = ((self.X - cx) / rad) ** 2 + ((self.Y - cy) / (rad * .7)) ** 2 <= 1
            t = .55 - (self.Y - cy) / rad * .35 - (self.X - cx) / rad * .1 + (noise(self.w, self.h, 1.5, self.seed + i) - .5) * .5
            self.fill(m, [r[0], r[1], r[2], r[3]], np.clip(t, 0, .999))

    def glow(self, x, y, rad, col, alpha=.5):
        d = np.hypot(self.X - x, self.Y - y) / rad
        k = np.clip(1 - d, 0, 1) ** 1.5 * alpha
        q = np.round((k + self.bay * .12) * 4) / 4
        self.rgb = self.rgb * (1 - q[..., None]) + hexrgb(col) * q[..., None]

    def blades(self, y0, y1, col, n=60, hmin=3, hmax=8, seed=0):
        rng = np.random.default_rng(self.seed + 50 + seed)
        r = ramp(col)
        for _ in range(n):
            x = rng.random() * self.w
            y = y0 + rng.random() * (y1 - y0)
            hh = hmin + rng.random() * (hmax - hmin)
            lean = (rng.random() - .5) * 3
            for k in range(int(hh)):
                px, py = int(x + lean * k / hh), int(y - k)
                if 0 <= px < self.w and 0 <= py < self.h:
                    self.rgb[py, px] = r[3] if k > hh * .6 else r[2] if k > hh * .25 else r[1]

    def tufts(self, y0, y1, col, n=12, seed=0):
        rng = np.random.default_rng(self.seed + 80 + seed)
        for _ in range(n):
            x = rng.random() * self.w
            y = y0 + rng.random() * (y1 - y0)
            for j in range(5):
                self.blade(x + (j - 2) * 1.2, y, 4 + rng.random() * 5, (j - 2) * .7, col)

    def blade(self, x, y, hh, lean, col):
        r = ramp(col)
        for k in range(int(hh)):
            px, py = int(x + lean * (k / hh) ** 1.5 * 3), int(y - k)
            if 0 <= px < self.w and 0 <= py < self.h:
                self.rgb[py, px] = r[3] if k > hh * .55 else r[2] if k > hh * .2 else r[1]

    def stamp(self, img, x, y, shadow=True):
        """Composite an RGBA sprite with its bottom-centre at (x, y)."""
        a = np.asarray(img).astype(float)
        h, w = a.shape[:2]
        x0, y0 = int(round(x - w / 2)), int(round(y - h))
        if shadow:
            m = ((self.X - x) / (w * .36)) ** 2 + ((self.Y - (y - 1)) / 2.6) ** 2 <= 1
            self.rgb[m] = self.rgb[m] * .62 + hexrgb("#10101a") * .38
        for yy in range(h):
            ty = y0 + yy
            if not 0 <= ty < self.h:
                continue
            for xx in range(w):
                tx = x0 + xx
                if 0 <= tx < self.w and a[yy, xx, 3] > 127:
                    self.rgb[ty, tx] = a[yy, xx, :3]

    def rocks(self, pts, col):
        for x, y, rw, rh in pts:
            L = Layer(self.w, self.h, self.seed)
            L.ell(x, y, rw, rh, col, tex=.15)
            L.ell(x - rw * .2, y - rh * .35, rw * .5, rh * .35, shift(hexrgb(col), 0, .8, 1.15), flat=True, bright=.15, line=False)
            im = np.asarray(L.finish(inner=False)).astype(float)
            m = im[..., 3] > 0
            # only keep top half (bottom sinks into ground)
            m &= self.Y < y + rh * .5
            self.rgb[m] = im[..., :3][m]

    def flowers(self, y0, y1, cols, n=14, seed=0, size=1):
        rng = np.random.default_rng(self.seed + 120 + seed)
        for _ in range(n):
            x = int(rng.random() * self.w)
            y = int(y0 + rng.random() * (y1 - y0))
            c = hexrgb(cols[rng.integers(len(cols))])
            for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)) if size else ((0, 0),):
                if 0 <= x + dx < self.w and 0 <= y + dy < self.h:
                    self.rgb[y + dy, x + dx] = c
            if 0 <= x < self.w and 0 <= y < self.h:
                self.rgb[y, x] = hexrgb("#ffe27a")

    def sparkles(self, n, col="#fffbe0", seed=0, region=None):
        rng = np.random.default_rng(self.seed + 200 + seed)
        x0, y0, x1, y1 = region or (0, 0, self.w, self.h)
        for _ in range(n):
            x = int(x0 + rng.random() * (x1 - x0))
            y = int(y0 + rng.random() * (y1 - y0))
            big = rng.random() < .35
            pts = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)] + ([(2, 0), (-2, 0), (0, 2), (0, -2)] if big else [])
            for dx, dy in pts:
                if 0 <= x + dx < self.w and 0 <= y + dy < self.h:
                    self.rgb[y + dy, x + dx] = hexrgb(col) if (dx, dy) == (0, 0) or not big or abs(dx) + abs(dy) == 1 else \
                        self.rgb[y + dy, x + dx] * .4 + hexrgb(col) * .6

    def vignette(self, amt=.35):
        d = np.hypot((self.X - self.w / 2) / (self.w / 2), (self.Y - self.h / 2) / (self.h / 2))
        k = np.clip(d - .7, 0, 1) * amt
        q = np.round((k + self.bay * .1) * 6) / 6
        self.rgb = self.rgb * (1 - q[..., None]) + hexrgb("#0c0a14") * q[..., None]

    def image(self):
        return Image.fromarray(np.clip(self.rgb, 0, 255).astype(np.uint8), "RGB")


def crop_sprite(img, pad=1):
    a = np.asarray(img)[..., 3]
    ys, xs = np.nonzero(a)
    return img.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), xs.max() + 1 + pad, ys.max() + 1 + pad))
