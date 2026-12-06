"""Batch 1: Mossgate (Grove) story creatures."""
import sys
from px import Layer, Scene, crop_sprite, ramp, hexrgb, shift
from scenes import *
import numpy as np

W, H = 96, 80


def wellsprout(L, pose="idle"):
    fur, belly, leaf, bark = "#b9774a", "#f1d9a8", "#6fbf4a", "#7a5a3a"
    act = pose == "action"
    # far legs
    L.limb(8, -16, 9 if not act else 13, -1, 2.2, 1.5, fur, bright=-.18)
    L.limb(-8, -16, -9 if not act else -13, -1, 2.2, 1.5, fur, bright=-.18)
    L.dot(9 if not act else 13, -.5, "#3a2a20", .8)
    L.dot(-9 if not act else -13, -.5, "#3a2a20", .8)
    # tail
    L.ell(15, -24 if not act else -26, 3, 4, belly, rot=-30)
    # body
    L.ell(0, -20, 15, 9, fur, tex=.05)
    L.ell(-1, -16, 11, 4.5, belly, flat=True, bright=.1, line=False, keep=L.a.copy())
    for x, y in ((-2, -25), (3, -26), (8, -24), (0, -22), (6, -21), (-6, -24)):
        L.dot(x, y, "#fbeed0", .7)
    # near legs
    L.limb(10, -16, 11 if not act else 15, 0, 2.5, 1.6, fur)
    L.limb(-9, -15, -10 if not act else -6, 0, 2.5, 1.6, fur)
    L.dot(11 if not act else 15, 0, "#3a2a20", .9)
    L.dot(-10 if not act else -6, 0, "#3a2a20", .9)
    # neck + head
    hx, hy = (-15, -35) if not act else (-17, -33)
    L.limb(-9, -24, hx + 2, hy + 4, 5, 4, fur)
    # sapling antlers
    L.curve((hx + 2, hy - 5), (hx + 6, hy - 12), (hx + 3, hy - 19), 1.3, .9, bark)
    L.curve((hx - 2, hy - 5), (hx - 6, hy - 11), (hx - 9, hy - 16), 1.2, .8, bark)
    L.leaf(hx + 3, hy - 18, 8, 3, -60, leaf)
    L.leaf(hx + 5, hy - 12, 7, 2.6, 10, leaf)
    L.leaf(hx - 9, hy - 15, 7, 2.6, -130, leaf)
    L.leaf(hx - 6, hy - 10, 6, 2.2, 190, leaf, rib=False)
    # water droplet held at the antler tip
    L.ell(hx - 1, hy - 20, 3, 3.6, "#5fd3ee", bright=.1)
    L.dot(hx - 2, hy - 21.5, "#ffffff", .5)
    # ears
    L.leaf(hx + 3, hy - 4, 9, 3, -40, fur, rib=False)
    L.leaf(hx + 4, hy - 4.5, 6, 1.6, -40, "#f2b0a0", rib=False, line=False)
    L.ell(hx, hy, 6.5, 5.5, fur)
    L.ell(hx - 5, hy + 2.5, 3.5, 2.6, belly, flat=True, bright=.1)
    L.dot(hx - 8, hy + 1.6, "#2a1a1a", .8)
    L.leaf(hx - 3, hy - 3, 8, 2.8, -150, fur, rib=False)
    L.dot(hx - 7.5, hy - 5.2, "#f2b0a0", .6)
    L.eye(hx - 1.5, hy - .5, 2.1, iris="#3f8a3a", look=(-1, 0))
    L.dot(hx + 3, hy + 2.5, "#e89a80", .5)
    return L


def bramblebore(L, pose="idle"):
    hide, snout, thorn, berry = "#6b4a3c", "#c98d78", "#3d6b34", "#c0304a"
    act = pose == "action"
    # far legs
    L.limb(12, -12, 13, 0, 3.4, 2.6, hide, bright=-.2)
    L.limb(-10, -12, -11 if not act else -14, 0, 3.4, 2.6, hide, bright=-.2)
    # body
    L.ell(2, -17, 21, 12, hide, tex=.12)
    L.ell(0, -11, 15, 5, shift(hexrgb(hide), 0, .8, 1.2), flat=True, line=False, keep=L.a.copy())
    # bramble mane: thorny vines over the back
    for i, (x, y) in enumerate(((-12, -26), (-5, -29), (3, -30), (11, -28), (18, -24))):
        L.curve((x - 3, y + 3), (x, y - 5), (x + 4, y - 3), 1.8, 1.1, thorn, n=5)
        L.poly([(x, y - 4), (x + 1.5, y - 9), (x + 2.5, y - 4)], "#b9a46a")
        if i % 2 == 0:
            L.leaf(x + 3, y - 2, 6, 2.2, -20 - i * 15, "#5fae46")
    L.ell(-3, -30, 2, 2, berry); L.ell(9, -31, 1.8, 1.8, berry); L.ell(16, -27, 1.6, 1.6, berry)
    L.dot(-3.6, -30.6, "#ffb8c4", .4); L.dot(8.5, -31.6, "#ffb8c4", .4)
    # near legs
    L.limb(14, -10, 15, 0, 3.8, 2.8, hide)
    L.limb(-12, -10, -13 if not act else -9, 0, 3.8, 2.8, hide)
    for x in (15, -13 if not act else -9):
        L.ell(x, -.5, 3, 1.4, "#2e2420")
    # head
    hx, hy = (-20, -18) if not act else (-22, -15)
    L.ell(hx + 2, hy, 10, 9, hide, tex=.1)
    L.ell(hx - 7, hy + 3, 5, 4, snout)
    L.dot(hx - 9, hy + 2.5, "#3a2026", .7); L.dot(hx - 6.5, hy + 2.8, "#3a2026", .7)
    # tusks made of curled roots
    L.curve((hx - 4, hy + 6), (hx - 9, hy + 9), (hx - 12, hy + 1), 1.5, .6, "#efe4c0")
    # bristle stripe along the back
    for k in range(9):
        L.dot(-14 + k * 4, -28 + abs(k - 4) * .6, shift(hexrgb(hide), 0, 1, .7), .6)
    # ear
    L.poly([(hx + 4, hy - 6), (hx + 9, hy - 15), (hx + 10, hy - 5)], hide)
    L.poly([(hx + 6, hy - 7), (hx + 8.6, hy - 12), (hx + 9, hy - 6)], snout, shade="flat", line=False)
    L.eye(hx - 1, hy - 2, 2, iris="#e0a030", look=(-1, 0), angry=.9 if act else .5)
    # tail: a little vine curl
    L.curve((22, -20), (28, -24), (25, -28), 1.1, .7, thorn)
    return L


def mosshell(L, pose="idle"):
    skin, shell, moss, stone = "#8fae6a", "#7c6a58", "#5aa83c", "#9a948a"
    act = pose == "action"
    # foot (snail-like body under a stone shell)
    L.ell(-1, -4, 25, 5, skin, tex=.05)
    L.ell(22, -2.5, 5, 2.6, skin, rot=10, bright=-.05)
    # head stalk
    hx, hy = (-22, -16) if not act else (-25, -20)
    L.limb(-16, -6, hx, hy, 5, 4.5, skin)
    # eye stalks
    L.limb(hx - 1, hy - 3, hx - 4, hy - 13, 1.3, 1.1, skin)
    L.limb(hx + 2, hy - 3, hx + 3, hy - 12, 1.3, 1.1, skin, bright=-.1)
    L.eye(hx - 4, hy - 14, 2.2, iris="#e8c040", look=(-1, 0))
    L.eye(hx + 3, hy - 13, 2, iris="#e8c040", look=(-1, 0))
    L.ell(hx - 3, hy + 1, 1.6, .8, "#4a3a2a", flat=True, line=False)
    # shell: a domed cairn stone carrying a tiny garden
    L.ell(4, -18, 16, 14, shell, tex=.08)
    # spiral groove
    for i in range(22):
        a = i * .45
        r = 1 + i * .5
        L.dot(4 + np.cos(a) * r * 1.1, -18 + np.sin(a) * r, shift(ramp(shell)[0], 0, 1, 1.2), .45)
    # moss cap and garden
    L.ell(5, -29, 14, 5, moss, tex=.25, keep=L.a.copy())
    L.ell(4, -31, 12, 4, moss, tex=.3)
    for x, y in ((-4, -33), (1, -35), (7, -35), (12, -32)):
        L.dot(x, y, "#9bdc6a", .6)
    # tiny standing stones and a sprout
    L.poly([(-2, -33), (-1, -40), (1.5, -40), (2, -33)], stone, shade="side")
    L.poly([(8, -33), (8.5, -38), (11, -38), (11, -33)], stone, shade="side")
    L.limb(5, -34, 5, -42, .7, .6, "#4f8a36", line=False)
    L.leaf(5, -42, 5, 2, -40, "#7fd04f")
    L.leaf(5, -40, 5, 2, -150, "#7fd04f")
    L.dot(13.5, -36, "#f4e27a", .7); L.dot(-6, -35, "#f2a8d0", .7)
    return L


def thistlequill(L, pose="idle"):
    body, face, quill, bloom = "#8a6a8a", "#e8c8a8", "#7aa860", "#c06ad8"
    act = pose == "action"
    # feet
    L.ell(-6, -1.5, 3.5, 2, face, bright=-.15)
    L.ell(7, -1.5, 3.5, 2, face, bright=-.15)
    # quills: thistle spines in a fan behind
    import math
    n = 13
    for i in range(n):
        a = math.radians(-175 + i * (170 / (n - 1)))
        r0, r1 = 11, 22 + (i % 2) * 3 + (4 if act else 0)
        x0, y0 = 3 + math.cos(a) * r0, -14 + math.sin(a) * r0
        x1, y1 = 3 + math.cos(a) * r1, -14 + math.sin(a) * r1
        L.limb(x0, y0, x1, y1, 2.2, .5, quill if i % 3 else "#5d8a4c")
    # thistle blooms tipping some quills
    for i in (2, 5, 8, 11):
        a = math.radians(-175 + i * (170 / (n - 1)))
        r = 24 + (4 if act else 0)
        x, y = 3 + math.cos(a) * r, -14 + math.sin(a) * r
        L.ell(x, y + 1, 2, 1.6, "#5d8a4c")
        L.poly([(x - 2.4, y), (x - 1.5, y - 4), (x, y - 1.5), (x + 1.5, y - 4), (x + 2.4, y)], bloom, shade="grad")
    # round body
    L.ell(3, -12, 13, 11, body, tex=.18)
    # face mask
    L.ell(-6, -9, 8, 7, face)
    L.ell(-12, -7, 3, 2.4, face)
    L.ell(-14.5, -7.5, 1.3, 1.1, "#3a2430", flat=True)
    L.eye(-6, -11, 2.3, iris="#7a3ab0", look=(-1, .2), angry=.6 if act else 0)
    L.dot(-3, -6.5, "#f2a0a0", .8)
    # tiny paws
    L.ell(-8, -3, 2, 1.6, face)
    L.ell(-2, -2.5, 2, 1.6, face)
    return L


def oakwarden(L, pose="idle"):
    bark, breast, leaf, moss = "#6e5236", "#c9a878", "#4f9a3c", "#7cc04c"
    act = pose == "action"
    # wings
    if act:
        for sd in (-1, 1):
            for k in range(6):
                ang = -90 + sd * (50 + k * 13)
                L.leaf(sd * 9, -40 + k * 1.5, 30 - k * 2.5, 4.2, ang, bark, rib=False, bright=-.04 * k)
            L.ell(sd * 17, -40, 11, 7, bark, rot=-sd * 25, tex=.12)
            for k in range(4):
                L.leaf(sd * (14 + k * 4), -43 + k, 7, 2, -90 + sd * 30, leaf)
    else:
        L.ell(15, -27, 9, 18, bark, rot=-10, tex=.12, bright=-.12)
    # body
    L.ell(0, -26, 15, 20, bark, tex=.14)
    L.ell(-2, -22, 10, 14, breast, tex=.1, keep=L.a.copy())
    for y in range(-32, -10, 4):
        for x in range(-9, 6, 4):
            L.dot(x + (y // 4) % 2 * 2, y, shift(hexrgb(breast), 0, 1.2, .78), .5)
    if not act:
        L.ell(-14, -27, 8, 17, bark, rot=10, tex=.12)
        for k in range(4):
            L.leaf(-18 + k, -36 + k * 6, 7, 2, 100, leaf, bright=-.05)
    # head with leafy ear tufts
    L.ell(0, -48, 13, 11, bark, tex=.12)
    L.leaf(-8, -55, 10, 3, -115, leaf)
    L.leaf(8, -55, 10, 3, -65, leaf)
    L.leaf(-5, -58, 7, 2.4, -100, moss, rib=False)
    L.leaf(5, -58, 7, 2.4, -80, moss, rib=False)
    # facial disc rings like tree rings
    for s in (-1, 1):
        L.ell(s * 5.5, -47, 5.5, 5.5, "#d8b888")
        L.ell(s * 5.5, -47, 4.2, 4.2, "#c49a68", flat=True, line=False)
        L.eye(s * 5.5, -47, 3, iris="#f0b020", look=(0, .2), angry=.7 if act else .25)
    L.poly([(-1.8, -44), (1.8, -44), (0, -39)], "#e0b040")
    # moss mantle at the shoulders
    L.ell(0, -38, 12, 3, moss, tex=.35)
    # talons on a branch
    L.limb(-24, -3, 26, -4, 2.6, 2.4, "#5a3e28", tex=.1)
    for s in (-1, 1):
        for k in (-1.5, 0, 1.5):
            L.limb(s * 5 + k, -7, s * 5 + k * 1.5, -2, 1, .6, "#d4b060")
    L.leaf(20, -6, 7, 2.4, 30, leaf)
    return L


CREATURES = [
    {"name": "Wellsprout", "fn": wellsprout, "common": lambda: common_bg(21),
     "sr": lambda: glade_sr(31, pond=True), "sr_post": lambda s: fg_foliage(s, 1)},
    {"name": "Bramblebore", "fn": bramblebore, "common": lambda: common_bg(22, base="#3c6a34"),
     "sr": lambda: berry_thicket_sr(32), "sr_post": lambda s: fg_foliage(s, 2, "#335f2a"), "ch": 52, "sh": 64},
    {"name": "Mosshell", "fn": mosshell, "common": lambda: common_bg(23, base="#4a7a52"),
     "sr": lambda: pond_sr(33), "sr_post": vignette, "ch": 56, "sh": 66, "sg": 88},
    {"name": "Thistlequill", "fn": thistlequill, "common": lambda: common_bg(24, base="#57663c"),
     "sr": lambda: meadow_dusk_sr(34), "sr_post": lambda s: fg_foliage(s, 4, "#3a5a38"), "ch": 50, "sh": 62},
    {"name": "Oakwarden", "fn": oakwarden, "common": lambda: common_bg(25, base="#2c5a34"),
     "sr": lambda: night_grove_sr(35), "sr_post": lambda s: fg_foliage(s, 5, "#1f4a28"), "ch": 70, "sh": 82, "sg": 94, "sw": 136},
]
