"""Shared scenery for story-creature card art (140x96)."""
import numpy as np
from px import Layer, Scene, hexrgb

CW, CH = 140, 96


def overlay(S, L):
    img = np.asarray(L.finish()).astype(float)
    k = img[..., 3] > 127
    S.rgb[k] = img[..., :3][k]


def common_bg(seed, base="#2f7a3c", ground="#4f8f34", ground_y=78, rock="#7d7a74",
              tuft="#6fb24a", flowers=("#f4f0d8", "#f7d34a")):
    """Simple print backdrop: mottled colour wall, ground strip, a few rocks."""
    S = Scene(CW, CH, seed)
    S.mottled(base, scale=7)
    S.hills(ground_y, 1.5, ground, freq=.09, tex=.5)
    S.blades(ground_y - 3, CH, ground, n=90, hmin=2, hmax=5)
    S.rocks([(10, ground_y + 6, 8, 5), (128, ground_y + 4, 9, 6)], rock)
    S.tufts(ground_y + 2, CH - 2, tuft, n=6)
    S.flowers(ground_y + 4, CH - 2, list(flowers), n=8)
    return S


def glade_sr(seed, sky=("#f6e8a8", "#9fd07a"), sun=(110, 4), pond=False, flowers=("#ffffff", "#f7d34a", "#f29ac8")):
    """Sunlit glade: layered trees, light rays, flowers, sparkles."""
    S = Scene(CW, CH, seed)
    S.gradient(sky[0], sky[1], 0, 60)
    S.glow(*sun, 70, "#fff6c8", .6)
    S.treeline(46, "#6aa65a", 26, seed=1, n=9)
    S.hills(52, 3, "#4f8f40", freq=.05, tex=.3)
    S.treeline(60, "#3a7a3c", 34, seed=2, n=7)
    S.trunk(7, 9, seed=1)
    S.trunk(133, 10, seed=2)
    S.canopy(14, "#2f6a30", seed=1)
    S.hills(70, 2, "#5aa83c", freq=.07, tex=.6)
    if pond:
        m = ((S.X - 100) / 34) ** 2 + ((S.Y - 84) / 8) ** 2 <= 1
        S.fill(m, ["#2c6a88", "#3f8fb0", "#7fd0e0"], np.clip(.4 + (S.Y - 78) / 16 * -.4 + (np.sin(S.X * .9) * .1), 0, .99))
        for x in (84, 104, 116):
            mm = ((S.X - x) / 4) ** 2 + ((S.Y - 85) / 1.6) ** 2 <= 1
            S.rgb[mm] = hexrgb("#5aae46")
    S.rays(sun[0], sun[1], "#fff4c0", n=4, alpha=.16, spread=50, start=70 if sun[0] > 70 else 30, width=5)
    S.blades(70, CH, "#6cbc48", n=160, hmin=3, hmax=7)
    S.flowers(74, CH - 1, list(flowers), n=26)
    S.sparkles(10, region=(0, 0, CW, 70))
    return S


def berry_thicket_sr(seed):
    """Warm late-afternoon bramble thicket full of berries."""
    S = Scene(CW, CH, seed)
    S.gradient("#ffd28a", "#e8925a", 0, 50)
    S.glow(24, 12, 60, "#fff0b0", .7)
    S.hills(40, 4, "#8a7a4a", freq=.05, tex=.3)
    S.treeline(56, "#4f6a34", 30, seed=3, n=10)
    S.hills(66, 3, "#6a8a3a", freq=.08, tex=.5)
    rng = np.random.default_rng(seed)
    L = Layer(CW, CH, seed)
    for i in range(16):
        x = rng.random() * CW
        y = 60 + rng.random() * 12
        L.curve((x, y), (x + 6, y - 8), (x + 12, y - 3), 1.6, .9, "#3d5a2e", n=5)
        L.leaf(x + 6, y - 7, 6, 2.2, -30 + rng.random() * 60, "#5a9a40")
    for i in range(22):
        L.ell(rng.random() * CW, 56 + rng.random() * 16, 1.6, 1.6, "#c0304a" if i % 3 else "#3a2a6a")
    overlay(S, L)
    S.rays(24, 8, "#fff0c0", n=4, alpha=.16, spread=40, start=25, width=5)
    S.blades(72, CH, "#7aa848", n=150, hmin=3, hmax=7)
    S.flowers(76, CH - 1, ["#c0304a", "#ffffff"], n=18)
    S.sparkles(8, col="#fff2c0", region=(0, 0, CW, 60))
    return S


def meadow_dusk_sr(seed):
    """Thistle meadow at pink dusk with drifting seeds."""
    S = Scene(CW, CH, seed)
    S.gradient("#3a3a78", "#f2a0b8", 0, 58)
    S.glow(70, 58, 60, "#ffd0a0", .7)
    S.sparkles(14, col="#fff8ff", region=(0, 0, CW, 30))
    S.hills(50, 3, "#6a5a8a", freq=.04)
    S.hills(58, 4, "#5a7a5a", freq=.06, tex=.3)
    S.hills(68, 2, "#6a9a4a", freq=.08, tex=.5)
    rng = np.random.default_rng(seed)
    L = Layer(CW, CH, seed)
    for i in range(12):
        x, y = rng.random() * CW, 64 + rng.random() * 14
        L.limb(x, y, x + rng.random() * 2 - 1, y - 9, .6, .5, "#4f7a40", line=False)
        L.poly([(x - 2.2, y - 9), (x - 1.4, y - 13), (x, y - 10.5), (x + 1.4, y - 13), (x + 2.2, y - 9)], "#c06ad8")
    overlay(S, L)
    S.blades(70, CH, "#5f9a48", n=150, hmin=3, hmax=7)
    S.flowers(74, CH - 1, ["#c06ad8", "#f0e0ff"], n=20)
    S.sparkles(12, col="#fff4d0", region=(0, 30, CW, 80), seed=3)
    return S


def night_grove_sr(seed):
    """Moonlit ancient wood with fireflies."""
    S = Scene(CW, CH, seed)
    S.gradient("#0e1a3a", "#2a4a5a", 0, 70)
    S.glow(108, 16, 26, "#e8f0ff", .9)
    m = np.hypot(S.X - 108, S.Y - 16) < 8
    S.rgb[m] = hexrgb("#f4f6ff")
    S.sparkles(12, col="#dfe8ff", region=(0, 0, CW, 34))
    S.treeline(56, "#1e3a3a", 34, seed=4, n=9)
    S.trunk(10, 14, "#3a3028", seed=3)
    S.trunk(128, 12, "#3a3028", seed=4)
    S.canopy(16, "#16302a", seed=2)
    S.hills(70, 2, "#2f5a34", freq=.07, tex=.5)
    S.rays(108, 16, "#a8c8ff", n=4, alpha=.22, spread=40, start=100)
    S.blades(70, CH, "#3f7a40", n=150, hmin=3, hmax=7)
    S.flowers(76, CH - 1, ["#bfe0ff", "#ffffff"], n=12)
    S.sparkles(16, col="#f8f080", region=(0, 20, CW, 90), seed=5)
    return S


def pond_sr(seed):
    """Still pond with stones and lily pads."""
    S = Scene(CW, CH, seed)
    S.gradient("#e9f2c0", "#a8d8a0", 0, 56)
    S.glow(100, 6, 70, "#fff6c8", .5)
    S.treeline(44, "#6aa65a", 24, seed=5, n=9)
    S.treeline(52, "#3a7a3c", 30, seed=6, n=6)
    m = S.Y >= 54
    t = np.clip((S.Y - 54) / 40 + np.sin(S.X * .7 + S.Y * 1.3) * .06, 0, .99)
    S.fill(m, ["#a8e0d8", "#6ab8c0", "#3f8fa8", "#2c6a88"], t)
    S.rocks([(18, 74, 14, 8), (120, 70, 12, 7), (64, 92, 40, 7)], "#8a867c")
    rng = np.random.default_rng(seed)
    for i in range(8):
        x, y = rng.random() * CW, 60 + rng.random() * 30
        mm = ((S.X - x) / 4.5) ** 2 + ((S.Y - y) / 1.8) ** 2 <= 1
        S.rgb[mm] = hexrgb("#5aae46")
        if i % 3 == 0:
            S.rgb[int(y), int(x) % CW] = hexrgb("#f7c0e0")
    S.rays(100, 4, "#fff4c0", n=3, alpha=.14, spread=30, start=100, width=5)
    S.sparkles(12, region=(0, 54, CW, 96), seed=6)
    return S


def fg_foliage(S, seed=0, col="#3f8a30"):
    """Foreground leaves in the bottom corners plus a vignette."""
    L = Layer(CW, CH, seed)
    for x, y, a in ((-2, 92, -40), (4, 96, -70), (10, 97, -20), (142, 92, 220), (136, 96, 250), (128, 98, 200)):
        L.leaf(x, y, 16, 5, a, col)
    img = np.asarray(L.finish(inner=False)).astype(float)
    k = img[..., 3] > 127
    S.rgb[k] = img[..., :3][k]
    S.vignette(.3)
    return S


def vignette(S, amt=.3):
    S.vignette(amt)
    return S
