"""BLUE's rack on The Chasm's far platform AFTER (PLAN.md, "MAP27: Doom's part follows its door, the full version, part 2",
point 1; src/zscript/rack27.zs): a stand for one door, a body: two brass posts on feet, a sill between them that the door
stands on, a bar behind it and a head over it, inlaid with BLUE as the trim of the brass frame that takes BLUE alone is
(gfx.py's AJXA2: the secret night room's frame); and the blue lamp on it, the same lamp over that frame. Wavefront models (src/modeldef.txt):
  models/ajrack.obj    the rack (sprite AJ7R A)
  models/ajracka.obj   the lamp on a short stem (AJ7R B), its foot at z 0: on the rack's head
  models/ajrackb.obj   the lamp on an arm from a wall at x 0 (AJ7R C): over the frame
and the lamp's glow, a sprite (AJ7R D). Coordinates are the game's at angle 0: x the way the rack faces, y along it, z up."""
import math

from gfx import unpng, Img
from gfx_fire27 import Mesh

SILL = 4                                # the door's foot stands so high (rack27.zs SILL)
HALF = 45                               # half the rack's length
HEAD = 112                              # its head's top (rack27.zs HEAD)
SKIN = 128
BRASS, BLUE, DARK = (0, 0), (64, 0), (0, 64)            # the skin's three fields, 64 by 64 texels
# the lamp's skin, 32 by 32: the glass on top, the brass under it


def uv(field, u, v):
    return ((field[0] + 1 + u % 62) / SKIN, 1 - (field[1] + 1 + v % 62) / SKIN)


def box(m, x0, y0, z0, x1, y1, z1, field=BRASS, at=None, cell=30):
    """A box, its long sides cut into cells so that the field's 64 texels (2 a unit) lie on it."""
    def cuts(a, b):
        n = max(1, math.ceil((b - a) / cell - 1e-6))
        return [a + (b - a) * i / n for i in range(n + 1)]
    at = at or (lambda s, t: uv(field, s, t))

    def face(p, sa, ta):
        for a, b in zip(sa, sa[1:]):
            for c, d in zip(ta, ta[1:]):
                w, h = (b - a) * 2, (d - c) * 2
                m.quad([p(a, c), p(b, c), p(b, d), p(a, d)], [at(0, h), at(w, h), at(w, 0), at(0, 0)])
    X, Y, Z = cuts(x0, x1), cuts(y0, y1), cuts(z0, z1)
    for x in (x0, x1):
        face(lambda s, t, x=x: (x, s, t), Y, Z)
    for y in (y0, y1):
        face(lambda s, t, y=y: (s, y, t), X, Z)
    for z in (z0, z1):
        face(lambda s, t, z=z: (s, t, z), X, Y)


def rack():
    m = Mesh()
    for s in (-1, 1):
        a, b = sorted((s * (HALF - 9), s * HALF))
        box(m, -4, a, 3, 4, b, HEAD)                                    # the post
        for x in (-4.4, 4):                                             # the inlay, front and back
            box(m, x, min(a, b) + 2, 14, x + 0.4, max(a, b) - 2, HEAD - 14, BLUE)
        box(m, -16, a - 1, 0, 16, b + 1, 5, DARK)                       # its foot, along the way it faces
        for x0, x1 in ((-13, -4), (4, 13)):                             # and the knee on it
            box(m, x0, a + 3, 5, x1, b - 3, 11)
    box(m, -6, -(HALF - 9), 0, 6, HALF - 9, SILL - 0.5)                 # the sill
    box(m, -4, -(HALF - 9), 48, -2, HALF - 9, 54, DARK)                 # the bar behind the door
    box(m, -5, -(HALF + 1), HEAD - 10, 5, HALF + 1, HEAD)               # the head
    for x in (-5.4, 5):
        box(m, x, -(HALF - 4), HEAD - 8, x + 0.4, HALF - 4, HEAD - 2, BLUE)
    return m


GLASS_R = 6.5


def lamp(arm):
    """Its glass a ball, its middle 13 over the foot (rack27.zs GLASS_Z), or 13 out of the wall."""
    m = Mesh()
    brass = lambda s, t: ((1 + s % 30) / 32, 1 - (17 + t % 14) / 32)
    c = (13, 0, 0) if arm else (0, 0, 13)
    if arm:
        box(m, 0, -5, -5, 1.5, 5, 5, at=brass, cell=14)
        box(m, 1.5, -1.5, -9, 14.5, 1.5, -6.5, at=brass, cell=14)
        box(m, 1.5, -1.5, -6.5, 3, 1.5, 0, at=brass, cell=14)
        box(m, 9, -4, -6.5, 17, 4, -4.5, at=brass, cell=14)
    else:
        box(m, -5, -5, 0, 5, 5, 2, at=brass, cell=14)
        box(m, -2, -2, 2, 2, 2, 7, at=brass, cell=14)
        box(m, -4, -4, 6.5, 4, 4, 8.5, at=brass, cell=14)
    N, K = 10, 6
    p = lambda i, k: (c[0] + GLASS_R * math.cos(2 * math.pi * i / N) * math.sin(math.pi * k / K),
                      c[1] + GLASS_R * math.sin(2 * math.pi * i / N) * math.sin(math.pi * k / K),
                      c[2] + GLASS_R * math.cos(math.pi * k / K))
    t = lambda i, k: ((1 + 30 * i / N) / 32, 1 - (1 + 14 * k / K) / 32)
    for i in range(N):
        for k in range(K):
            m.quad([p(i, k), p(i + 1, k), p(i + 1, k + 1), p(i, k + 1)], [t(i, k), t(i + 1, k), t(i + 1, k + 1), t(i, k + 1)])
    return m


def make(out):
    trim = unpng(out["textures/AJXA2.png"])
    plain = unpng(out["textures/AJXA.png"])
    im = Img(SKIN, SKIN, (60, 52, 40))
    for y in range(64):
        for x in range(64):
            im.px[y * SKIN + x] = list(plain.px[y * 64 + x])
            # (the trim's blue plate, its lit edge along the field's top)
            q = trim.px[(10 + (y if y < 2 else 2 + y % 13)) * 64 + x]
            im.px[y * SKIN + 64 + x] = list(q)
            p = plain.px[y * 64 + x]
            im.px[(64 + y) * SKIN + x] = [int(v * 0.55) for v in p[:3]] + [255]
    out["models/ajrack.png"] = im.png()
    lp = Img(32, 32, (150, 118, 56))
    lp.noise(6, 271)
    for y in range(16):
        f = max(0.0, 1 - abs(y - 7) / 7)                         # (a saturated blue, lighter about its middle: the lamp is
        for x in range(32):                                      # a clue by its colour; its small pale core is the glow's)
            lp.px[y * 32 + x] = [int(8 + 22 * f), int(28 + 52 * f), int(190 + 60 * f), 255]
    out["models/ajracklamp.png"] = lp.png()
    out["models/ajrack.obj"] = rack().obj()
    out["models/ajracka.obj"] = lamp(False).obj()
    out["models/ajrackb.obj"] = lamp(True).obj()
    flat = Img(4, 4, (150, 118, 56))                             # (the models' sprites: never seen)
    for f in "ABC":
        out[f"sprites/AJ7R{f}0.png"] = flat.png()
    g = Img(64, 64, (0, 0, 0))
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - 31.5, y - 31.5) / 32
            a = max(0.0, 1 - d)
            a = a * a * (0.55 + 0.45 * a)
            k = max(0.0, 1 - d / 0.11)                           # (the core)
            g.px[y * 64 + x] = [int(10 + 170 * k), int(44 + 150 * k), 255, int(255 * a)]
    out["sprites/AJ7RD0.png"] = g.png((32, 32))
