"""MAP27's big run (PLAN.md, "MAP27: the keepers' things on the eve, as built", "The big run"): the cellar's cave as a run
of the keepers' house, its front in the make of MAP23's big run. Only MAP23's own painters (tools/gfx_dogs3.py, the look in
the game): the gate's leaf is gate_leaf's planks, ledges, braces, straps and bolt, the front the same without the ironwork,
the posts gate_reveal's oak over tar, the beam the gateway's, the card p_card's, unchanged. The cave is 160 high, MAP23's
gates 176 and more, so the leaf is cut over its third ledge (H).

TORN: what is left of it AFTER once Doom is out: ten years dry and dusty, not the ruin of MAP23's NOW.

The parts go into gfx_eve27body.PARTS (sprites AJEP..); tools/eve27.py run27() and run27_torn() place them.
"""
import random

import gfx_dogs3 as D
from gfx import Img
from gfx_power import Wall, h32, mix, shade

H = 132                             # the front and its gate: MAP23's leaf as far as over its third ledge (120..130)
POST_H = 140
CARD_Z = 61                         # the card's foot: as MAP23 hangs it (p_card: its top at 87)
PANEL, LEAF = 58, 88                # a panel between two posts; the gate's leaf (the opening)
LEDGES = [z for z in D.GL_LEDGES if z[1] <= H]
DUST = (150, 142, 126)


def clear(w, h, period=None):
    p = Wall(w, h, h, 0, period or w)
    p.im = Img(w, h, (0, 0, 0, 0))
    return p


def boards(w, leaf=False):
    """The front, w wide: gate_leaf's planks and ledges, its brace drawn to this width; leaf: its straps and bolt too."""
    p = Wall(w, H, H, 0, w)

    def fn(x, z):
        ledge = any(a < z <= b for a, b in LEDGES)
        c = D.plank_gate(x, z, True, 121, LEDGES if ledge else ())
        if z > 48 and not ledge:
            for (_a, b1), (a2, _b) in zip(LEDGES, LEDGES[1:]):
                if b1 < z <= a2 and 4 <= x <= w - 4:
                    d = z - (b1 + (x - 4) * (a2 - b1) / (w - 8))
                    if abs(d) <= 4:
                        c = shade(D.jt(shade(D.WOOD, 1.06), x, z // 4, 124, 0.04), 0.7 if abs(d) > 3.2 else 1)
        return shade(c, 1.2) if z == H else c
    p.fill(H, 0, fn)
    if leaf:
        old = p.w
        p.period = 1000                                              # (straps and bolt once, over the whole width)
        for a, b in LEDGES[1:]:
            zc = (a + b) // 2
            for c in range(0, 63):
                t = 2 if c < 52 else 1 + (62 - c) // 6
                p.rect(c, zc + t, c + 1, zc - t - 1, D.IRON)
                if c % 10 == 6:
                    p.at(c, zc, shade(D.IRON, 1.9))
            p.rect(0, zc + 4, 2, zc - 5, shade(D.IRON, 0.7))
        s = old - 64                                                 # gate_leaf's bolt, at the latch side
        p.rect(46 + s, 94, 63 + s, 90, D.IRON)
        p.rect(52 + s, 98, 54 + s, 93, D.IRON)
        for c in (47, 61):
            p.rect(c + s, 96, c + s + 1, 88, shade(D.IRON, 1.6))
    return p.im


def flip(im):
    out = Img(im.w, im.h, (0, 0, 0, 0))
    out.px = [list(im.px[y * im.w + im.w - 1 - x]) for y in range(im.h) for x in range(im.w)]
    return out


def leaf():
    """The gate's leaf as it hangs open, its hinges at the right."""
    return flip(boards(LEAF, True))


def leaf_end():
    p = Wall(5, H, H, 0, 5)
    p.fill(H, 0, lambda x, z: D.tar(x, z, True, 125) if z <= 48 else shade(D.jt(D.WOOD, 3, z // 7, 126, 0.05), 0.8))
    return p.im


def post(w=10, h=POST_H):
    p = Wall(w, h, h, 0, w)

    def fn(x, z):
        c = D.tar(x, z, True, 131) if z <= 48 else D.jt(D.OAK, x // 2, z // 6, 132, 0.05)
        return shade(c, 1.2 if z == h else 0.75 if x in (0, w - 1) else 1)
    p.fill(h, 0, fn)
    return p.im


def flat(w, d, base, seed):
    im = Img(w, d)
    for y in range(d):
        for x in range(w):
            edge = y in (0, d - 1)
            im.set(x, y, shade(D.jt(base, x // 9, y, seed, 0.05), 0.75 if edge else 1.1))
    return im


def beam(w=108, h=10):
    """gateway()'s black beam, over the gate."""
    p = Wall(w, h, h, 0, w)
    p.fill(h, 0, lambda x, z: shade(D.jt((28, 28, 28), x, z, 102, 0.08), 2 if z == h else 1))
    return p.im


def card():
    """MAP23's card by the big run's hatch, THEN (gfx_dogs3.p_card), cut out of its wall."""
    p = clear(64, 100)
    D.p_card(p, dict(run="big"), True)
    im = p.im
    xs = [i % im.w for i, q in enumerate(im.px) if q[3]]
    ys = [i // im.w for i, q in enumerate(im.px) if q[3]]
    x0, y0 = min(xs), min(ys)
    out = Img(max(xs) + 1 - x0, max(ys) + 1 - y0, (0, 0, 0, 0))
    for y in range(out.h):
        for x in range(out.w):
            out.px[y * out.w + x] = list(im.px[(y + y0) * im.w + x + x0])
    return out


# === ten years on, torn ===============================================================================================
def aged(c, x, y, seed):
    """Ten years dry: the wood gone a quarter to grey dust, the tar less (it stays black); a fleck here and there."""
    c = (c[0], c[1], c[2])
    c = mix(c, DUST, (0.08 if sum(c) < 150 else 0.24) + 0.1 * h32(x // 3, y // 5, seed))
    return shade(c, 0.86 if h32(x, y // 2, seed + 1) < 0.1 else 0.95)


def broken(im, tops, seed, flecks=True):
    """im with each column kept only up to tops[x] over the foot, its splintered end pale; aged."""
    out = Img(im.w, im.h, (0, 0, 0, 0))
    for x in range(im.w):
        for y in range(im.h):
            z = im.h - y
            if z <= tops[x]:
                c = aged(im.px[y * im.w + x], x, y, seed)
                if z > tops[x] - 3:
                    c = mix(c, (204, 178, 132), 0.6)
                out.set(x, y, c)
    return out


def splinters(w, plank, heights, seed):
    """Each plank's own height (heights: a function of its number), its end split in spikes."""
    r = random.Random(seed)
    tops = []
    for x in range(w):
        k = x // plank
        if x % plank == 0:
            tops.append(0)                                           # (the gap between two planks)
            base = heights(k)
            spike = [r.randint(-9, 4) for _ in range(plank)]
        else:
            tops.append(max(0, base + (spike[x % plank] if base else 0)))
    return tops


TORN_S = (124, 118, 121, 84, 52, 0, 22, 12)        # the south wall's: high at the wall (left, from the keepers' way)
TORN_N = (30, 74, 112, 120)                            # the north wall's: high at the right


def torn_s():
    return broken(boards(PANEL), splinters(PANEL, 8, lambda k: TORN_S[min(k, 7)], 2701), 2702)


def torn_n():
    return broken(boards(29), splinters(29, 8, lambda k: TORN_N[min(k, 3)], 2703), 2704)


def stump(h, seed):
    im = post(10, h)
    r = random.Random(seed)
    return broken(im, [h - r.randint(0, h // 3) for _ in range(10)], seed + 1)


def torn_leaf():
    """The leaf on the floor, seen from above: a corner's planks snapped off, two planks out of it."""
    im = boards(LEAF, True)
    ends = {0: 118, 4: 124, 7: 96, 8: 70, 9: 58, 10: 40}
    out = broken(im, splinters(LEAF, 8, lambda k: ends.get(k, 132), 2707), 2708)
    for y in range(im.h):                                            # one plank gone between the lower ledges
        z = im.h - y
        if 24 < z <= 64 + 3 * (y % 3):
            for x in range(41, 48):
                out.px[y * im.w + x] = [0, 0, 0, 0]
    return out


def torn_card():
    im = card()
    for y in range(im.h):
        for x in range(im.w):
            q = im.px[y * im.w + x]
            if q[3]:
                im.set(x, y, aged(q, x, y, 2710))
            if x + y < 9 + (x % 3) or (x - y > im.w - 6):            # two corners off
                im.px[y * im.w + x] = [0, 0, 0, 0]
    return im


def torn_plank():
    """A plank of the front lying on the floor, along the picture's height, both ends splintered."""
    im = Img(8, 74)
    for y in range(74):
        for x in range(8):
            z = 74 - y
            im.set(x, y, D.tar(x, z, True, 129) if z <= 30 else D.jt(D.WOOD, x // 7, z // 7, 128, 0.07))
    r = random.Random(2711)
    out = broken(im, [74 - r.randint(0, 10) for _ in range(8)], 2712)
    for x in range(8):
        for y in range(74 - r.randint(0, 6), 74):
            out.px[y * 8 + x] = [0, 0, 0, 0]
    return out


PARTS = [
    ("run_panel", lambda: boards(PANEL), "wall"), ("run_panel37", lambda: boards(37), "wall"),
    ("run_panel27", lambda: boards(27), "wall"),
    ("run_leaf", leaf, "wall"), ("run_leafend", leaf_end, "wall"), ("run_post", post, "wall"),
    ("run_beam", beam, "wall"), ("run_beamunder", lambda: flat(108, 10, (28, 28, 28), 134), "flat"),
    ("run_cap", lambda: flat(PANEL, 8, D.WOOD, 135), "flat"),
    ("run_card", card, "wall"),
    ("torn_s", torn_s, "wall"), ("torn_n", torn_n, "wall"), ("torn_stump30", lambda: stump(30, 2720), "wall"),
    ("torn_stump17", lambda: stump(17, 2730), "wall"), ("torn_leaf", torn_leaf, "flat"),
    ("torn_card", torn_card, "flat"), ("torn_plank", torn_plank, "flat"),
]
