"""The bus's doorways drawn (tools/look_busdoor.py says which, and where they hang): the reveals, the soffit, the floor and
the wall round a squeeze's hole, K pixels a unit, and the bodies, Wavefront models with a skin each, M pixels a unit.

A reveal's picture is measured from the bus's face inwards (d) and up from the ground (z): one picture from the face to
the portal line. A body's coordinates: x out of the bus's side from its face, y to the left of who looks out of it (the
mouth is y -32..32), z up. The light is painted: from over the pavement, a little from the left. In every painter `old`
is the bus forty years on: the same parts at the same places."""
import math

from gfx import Img
from gfx_bus import AMBER as AMBER0, CREAM, PLY, RED, RUST, faded
from gfx_dayreturn import AMBER, FRESH, STRIPE
from gfx_look28 import cloud, mix, mul, rnd, soft

K, M = 2, 4
PAINT = {"E": (FRESH, STRIPE), "F": (AMBER, STRIPE), "B": (faded(RED), faded(CREAM)), "C": (faded(AMBER0), faded(CREAM))}
RUBBER, SKIRT = (30, 30, 32), (30, 28, 28)
YELLOW = (232, 186, 40)
STEEL, STEEL_OLD = (150, 154, 160), (112, 100, 90)
BLACK, BLACK_OLD = (30, 32, 37), (40, 36, 33)
MAHOG, MAHOG_OLD = (112, 56, 34), (104, 82, 64)
GILT, GILT_OLD = (212, 170, 68), (134, 112, 70)
BRASS, BRASS_OLD = (206, 172, 88), (118, 104, 70)
MOSS = (64, 84, 44)


def img(w, h, k, fn):
    """fn(x, y) in units, from the left and the top."""
    im = Img(w * k, h * k)
    for j in range(h * k):
        for i in range(w * k):
            c = fn((i + 0.5) / k, (j + 0.5) / k)
            im.px[j * im.w + i] = [max(0, min(255, int(v))) for v in c] + [255]
    return im


def grain(x, y, k, seed, a=0.05):
    return 1 + a * 2 * (rnd(math.floor(x * k), math.floor(y * k), seed) - 0.5)


def rivet(x, y, r=0.8):
    """How a rivet's head at 0, 0 changes the light at x, y (x right, y up): None beside it."""
    d = math.hypot(x, y)
    if d <= r:
        return 1 + 0.75 * ((y - x) / r) * 0.7
    if d <= r + 0.45 and y - x < 0:
        return 0.6
    return None


def bevel(x, y, box, e=0.6, up=1.25, down=0.62):
    """A pressed panel's edge: 1 inside and outside, its top and left dark (sunk), its foot and right lit."""
    x1, y1, x2, y2 = box
    if not (x1 <= x < x2 and y1 <= y < y2):
        return 1.0
    if y >= y2 - e or x < x1 + e:
        return down
    if y < y1 + e or x >= x2 - e:
        return up
    return 1.06


def dirt(c, z, x, seed, old, high=30):
    """The road's dirt on a foot, and moss forty years on."""
    f = max(0.0, 1 - z / (high if old else high * 0.4))
    c = mix(c, (58, 50, 42), (0.6 if old else 0.28) * f * f * (0.6 + 0.8 * cloud(x, z, 7, seed)))
    if old and z < 6 * cloud(x, z * 0.3, 3, seed + 9) - 0.8 + 1.2 * rnd(math.floor(x * 2), 7, seed):
        c = mix(c, mul(MOSS, 0.7 + 0.5 * rnd(math.floor(x * 2), math.floor(z * 2), seed)), 0.6)
    return c


# =====================================================================================================================
# 1, "The bus's own door"
# =====================================================================================================================
def panels1(w):
    """The pressed panels of a reveal w deep: (d1, d2)."""
    return {16: ((4, 13),), 28: ((14.5, 25.5),), 72: ((10, 22), (27, 46), (49, 68))}[w]


def painted(livery, d, z, seed, old):
    """The livery at a height, as the bus's side has it: the waist's cream stripe, the black skirt."""
    paint, cream = PAINT[livery]
    c = cream if 39 <= z < 44 else mul(paint, 0.7) if 38 <= z < 39 else SKIRT if z < 10 else paint
    if old and z >= 10:
        n = cloud(d + 3 * seed, z, 9, seed + 4)
        c = mix(c, (206, 188, 176), 0.22 * soft((n - 0.45) * 4))                # chalk
    return c


def flaked(c, d, z, seed, old, edge=0.0):
    """The paint off, forty years on: the ply under it, its lip dark. `edge`: more of it there."""
    if not old:
        return c
    n = cloud(d + 11, z, 11, seed + 21) + 0.16 * cloud(d, z, 2.4, seed + 22) + edge
    if n > 0.79:
        return mul(PLY, 0.62 + 0.25 * cloud(d, z * 0.2, 3, seed + 5))
    return mul(c, 0.72) if n > 0.77 else c


def reveal1(d, z, w, livery, old):
    seed = 41 + ord(livery)
    if d < 1.6 or d > w - 1.6:                                                  # the mouth's rubber, and the leaf's seal
        u = (d if d < 1.6 else w - d) / 1.6
        c = mul(RUBBER, 0.7 + 1.0 * math.sin(math.pi * u))
        return dirt(mix(c, (92, 88, 82), 0.35 * cloud(d, z, 6, seed)) if old else c, z, d, seed, old)
    c = painted(livery, d, z, seed, old)
    k = 1.0
    if z >= 10:
        for d1, d2 in panels1(w):
            for z1, z2 in ((49, 90), (14, 35)):
                k *= bevel(d, z, (d1, z1, d2, z2))
        k *= 1.12 if 43.5 <= z < 44 else 1.0
    c = flaked(mul(c, k), d, z, seed, old, 0.05 if z < 20 else 0.0)
    if w == 28:                                                                 # the line's blind runs in two guides
        for g in (4.0, 12.0):
            u = abs(d - g)
            if u < 1.1:
                c = mul(STEEL_OLD if old else STEEL, 0.22 if u < 0.55 else 0.85 if d < g else 0.6)
    for z0 in (93, 46.5, 36.5, 11.8):
        for d0 in range(4, w - 2, 6):
            r = rivet(d - d0 - 0.2, z - z0)
            if r is not None and not (w == 28 and d0 < 14):
                c = mul(mix(c, STEEL, 0.45), r)
            elif old and abs(d - d0 - 0.2) < 0.6 and 0 < z0 - z < 5 + 5 * rnd(d0, z0, seed):
                c = mix(c, RUST, 0.45)
    c = dirt(c, z, d, seed, old)
    k = (1 - 0.2 * d / w) * (0.72 + 0.28 * soft((96 - z) / 9)) * (0.85 + 0.15 * soft((d - 1.2) / 3))
    return mul(c, k * grain(d, z, K, seed, 0.035))


def soffit1(x, y, livery, old):
    seed = 61 + ord(livery)
    c = PAINT[livery][1]
    if old:
        n = cloud(x, y, 13, seed)
        c = mix(c, (128, 96, 60), 0.6 * soft((n - 0.42) * 3))
        if cloud(x + 7, y, 8, seed + 3) > 0.7:
            c = mul(PLY, 0.6)
    v = y % 16
    c = mul(c, 0.55 if v < 0.5 else 1.1 if v < 1 else 1.0)
    r = rivet(x % 8 - 4, 3 - v)
    if r is not None:
        c = mul(mix(c, STEEL, 0.4), r)
    return mul(c, 0.74 * grain(x, y, K, seed, 0.03))


def floor1(x, d, w, old):
    seed = 71
    worn = soft(1.25 - abs(x - 32) / 24) * (0.75 + 0.5 * cloud(x, d, 7, seed))
    base = STEEL_OLD if old else STEEL
    if old:
        base = mix(base, RUST, 0.75 * soft((cloud(x, d, 12, seed + 2) - 0.4) * 4) * (1 - 0.6 * worn))
    if d < 3.2:
        c = mix(YELLOW if not old else mul(YELLOW, 0.72), base, min(1, worn * (0.95 if old else 0.35)))
        return mul(c, (1.1 if d < 0.8 else 1.0) * grain(x, d, K, seed))
    if d < 4:
        return mul(base, 0.35)
    r = (d % 2) / 2                                                            # ribs along the step
    k = (1.12 if r < 0.25 else 0.95 if r < 0.5 else 0.55)
    k += (0.95 - k) * 0.45 * min(1, worn)
    if x < 1.5 or x > 62.5:
        k = 0.6
    c = mul(base, k * 0.86)
    return dirt(mul(c, grain(x, d, K, seed)), 9 + 9 * min(1, worn), x, seed, old)


def wall1(x, z, livery, old):
    """The bulkhead with the squeeze's hole (x 8..56, up to 64): the livery, a rubber round the hole."""
    seed = 81 + ord(livery)
    dx, dz = max(0, 8 - x, x - 56), max(0, z - 64)
    e = max(dx, dz)
    if 0 < e < 1.8:
        return mul(RUBBER, 0.7 + 1.0 * math.sin(math.pi * e / 1.8))
    paint, cream = PAINT[livery]
    c = cream if z > 68 else painted(livery, x, z, seed, old)
    if old and z > 68:
        c = mix(c, (128, 96, 60), 0.5 * soft((cloud(x, z, 12, seed) - 0.45) * 3))
    k = bevel(x, z, (5, 71, 59, 90)) if z > 68 else 1.0
    k *= 0.5 if 68 <= z < 68.6 else 1.0
    c = flaked(mul(c, k), x, z, seed, old)
    for x0 in range(4, 64, 8):
        r = rivet(x - x0, z - 93)
        if r is not None:
            c = mul(mix(c, STEEL, 0.45), r)
    return mul(dirt(c, z, x, seed, old), (0.68 + 0.2 * soft((96 - z) / 12)) * grain(x, z, K, seed, 0.03))


# =====================================================================================================================
# 2, "Dark well"
# =====================================================================================================================
def black(x, y, seed, old, sheen=0.0):
    """Black sheet steel: a faint sheen; forty years on dust in it and rust."""
    c = mix(BLACK_OLD if old else BLACK, (92, 98, 110) if not old else (84, 74, 64), sheen)
    if old:
        n = cloud(x, y, 10, seed)
        c = mix(c, (74, 44, 28), 0.75 * soft((n - 0.5) * 4))
        c = mix(c, (92, 84, 72), 0.18 * cloud(x, y, 4, seed + 3))
    return c


def reveal2(d, z, w, old):
    seed = 141
    sheen = 0.34 * math.exp(-((d - 0.3 * w) / (0.12 * w)) ** 2) * (0.5 + 0.5 * soft(z / 60)) * (0.55 if old else 1)
    c = black(d, z, seed, old, sheen)
    k = 1.0
    for s in (48,):                                                             # the sheets' lap
        k *= 0.45 if s - 0.6 < z < s else 1.35 if s <= z < s + 0.6 else 1.0
    if d < 0.8:
        k *= 1.7                                                                # the edge that catches the street's light
    c = mul(c, k)
    rows = (92, 51, 44.5, 4)
    cols = (2.6, w - 3)
    for z0 in rows:
        d0 = round((d - 2.6) / 5.4) * 5.4 + 2.6
        if 2 < d0 < w - 1:
            r = rivet(d - d0, z - z0, 0.75)
            if r is not None:
                c = mul(mix(c, (110, 116, 126) if not old else (96, 70, 52), 0.42), r)
            elif old and abs(d - d0) < 0.6 and 0 < z0 - z < 6 * rnd(d0, z0, seed) + 2:
                c = mix(c, RUST, 0.4)
    for d0 in cols:
        z0 = round(z / 9) * 9
        if 4 < z0 < 92 and abs(z0 - 48) > 6:
            r = rivet(d - d0, z - z0, 0.75)
            if r is not None:
                c = mul(mix(c, (110, 116, 126) if not old else (96, 70, 52), 0.42), r)
    c = dirt(c, z, d, seed, old, 18)
    return mul(c, (1 - 0.45 * d / w) * grain(d, z, K, seed, 0.06))


def soffit2(x, y, old):
    c = black(x, y, 151, old)
    v = y % 16
    c = mul(c, 0.5 if v < 0.5 else 1.3 if v < 1 else 1.0)
    r = rivet(x % 8 - 4, 3 - v, 0.75)
    if r is not None:
        c = mul(mix(c, (110, 116, 126), 0.35), r)
    return mul(c, 0.8 * grain(x, y, K, 152, 0.05))


def floor2(x, d, w, old):
    """A chequered tread, worn bright where everybody steps."""
    seed = 161
    worn = soft(1.2 - abs(x - 32) / 22) * soft(1.3 - d / 26) * (0.7 + 0.6 * cloud(x, d, 7, seed))
    c = mix((58, 60, 64) if not old else (66, 54, 46), (150, 152, 154) if not old else (124, 108, 92), min(1, worn) * 0.75)
    if old:
        c = mix(c, RUST, 0.6 * soft((cloud(x, d, 11, seed + 2) - 0.45) * 4) * (1 - 0.7 * min(1, worn)))
    if d < 1.6:
        return mul(c, (1.5 if d < 0.8 else 0.7) * grain(x, d, K, seed))
    i, j = math.floor(x / 4), math.floor(d / 4)
    u, v = x % 4 - 2, d % 4 - 2
    if (i + j) % 2:
        u, v = v, u
    if abs(u) < 1.7 and abs(v) < 0.55:                                          # the raised lozenges
        c = mul(c, 1.35 if v < 0 else 0.9)
    elif abs(u) < 1.9 and 0.55 <= v < 1.0:
        c = mul(c, 0.6)
    return mul(c, grain(x, d, K, seed, 0.06) * (1 - 0.35 * d / max(w, 32)))


def wall2(x, z, old):
    seed = 171
    dx, dz = max(0, 8 - x, x - 56), max(0, z - 64)
    c = black(x, z, seed, old, 0.12 * soft((z - 60) / 30))
    e = max(dx, dz)
    if 0 < e < 0.8:
        c = mul(c, 1.7)
    for px, pz in [(4, z0) for z0 in range(5, 95, 9)] + [(60, z0) for z0 in range(5, 95, 9)] + \
                  [(x0, z0) for x0 in range(12, 56, 8) for z0 in (68, 92)]:
        r = rivet(x - px, z - pz, 0.8)
        if r is not None:
            c = mul(mix(c, (110, 116, 126) if not old else (96, 70, 52), 0.42), r)
    return mul(dirt(c, z, x, seed, old, 18), 0.85 * grain(x, z, K, seed, 0.05))


# =====================================================================================================================
# 3, "The line's frame"
# =====================================================================================================================
def wood(a, b, seed, old):
    """Mahogany: `a` along the grain, `b` across it; forty years in the weather its varnish gone, grey, split along."""
    n = 0.6 * cloud(b * 2.2, a / 14, 3, seed) + 0.4 * cloud(b * 5, a / 5, 2.5, seed + 1)
    if not old:
        c = mul(MAHOG, 0.72 + 0.6 * n)
        return mix(c, (196, 116, 74), 0.16 * soft((cloud(a / 6, b, 6, seed + 2) - 0.5) * 3))
    c = mul(MAHOG_OLD, 0.66 + 0.62 * n)
    c = mix(c, mul(MAHOG, 0.8), 0.6 * soft((cloud(a / 2, b, 9, seed + 3) - 0.52) * 5))      # where the varnish held
    s = b + 2.6 * cloud(a / 5, 1, 4, seed + 4)
    wide = 0.42 * (cloud(a / 4, math.floor(s / 4.3) * 9, 4, seed + 5) - 0.52)
    if abs(s % 4.3 - 2.1) < 1.6 * wide:
        c = mul(c, 0.42)                                                         # a split
    return c


def gilt(t, a, seed, old, gone=False):
    """A half-round bead: t 0..1 across it, a along it; `gone`: a stretch broken off, the gesso's line left."""
    if old and (gone or cloud(a, seed, 7, seed) > 0.62):
        return mul((150, 136, 112), 0.75 + 0.3 * rnd(math.floor(a * 2), 1, seed))
    k = 0.55 + 0.75 * math.sin(math.pi * min(1, max(0, t * 0.9 + 0.05)))
    return mul(GILT_OLD if old else GILT, k * (0.82 if a % 2 < 0.5 else 1.0))


def reveal3(d, z, w, old):
    seed = 241
    beads = {16: (0, 14.6), 28: (0, 12.4, 26.6), 72: (0, 23, 47, 70.6)}[w]
    for b in beads:
        if b <= d < b + 1.4:
            return mul(dirt(gilt((d - b) / 1.4, z, seed + int(b), old, 20 < z < 34 and b == 0), z, d, seed, old, 14), 1 - 0.25 * d / w)
    if z < 10:                                                                  # the plinth
        c = mul(wood(d, z, seed + 1, old), 0.78 * (1.3 if z > 9.4 else 1))
    else:
        c = wood(z, d, seed, old)
        for b1, b2 in zip(beads, beads[1:]):
            c = mul(c, bevel(d, z, (b1 + 3, 15, b2 - 1.6, 48), 0.6) * bevel(d, z, (b1 + 3, 52, b2 - 1.6, 90), 0.6))
        if z < 10.6:
            c = mul(c, 0.55)
    if w == 28 and any(abs(d - g) < 0.9 for g in (4.2, 11.4)):                   # the line's blind runs in two guides
        c = mul(BRASS_OLD if old else BRASS, 0.25 if min(abs(d - 4.2), abs(d - 11.4)) < 0.45 else 0.75)
    c = dirt(c, z, d, seed, old, 14)
    return mul(c, (1 - 0.25 * d / w) * (0.72 + 0.28 * soft((96 - z) / 8)) * grain(d, z, K, seed, 0.03))


def soffit3(x, y, old):
    v = y % 16
    if v < 1:
        return mul(gilt(v, x, 251, old), 0.7)
    return mul(wood(x, y, 252, old), 0.72 * (0.6 if v < 1.6 else 1.0))


def floor3(x, d, w, old):
    seed = 261
    worn = soft(1.2 - abs(x - 32) / 22) * (0.7 + 0.6 * cloud(x, d, 7, seed))
    if d < 4:
        c = mix(BRASS_OLD if old else BRASS, (236, 214, 150) if not old else (150, 132, 90), 0.5 * min(1, worn))
        return mul(c, (0.62 if d % 1.3 < 0.4 else 1.0) * (1.15 if d < 0.6 else 1) * grain(x, d, K, seed))
    c = mul(wood(x, d, seed, old), 0.8)
    c = mix(c, mul((158, 112, 78) if not old else (132, 116, 96), 0.9), 0.4 * min(1, worn))
    return dirt(mul(c, (0.45 if (d - 4) % 6 < 0.5 else 1.0) * grain(x, d, K, seed)), 8 + 8 * min(1, worn), x, seed, old)


def wall3(x, z, old):
    seed = 271
    dx, dz = max(0, 8 - x, x - 56), max(0, z - 64)
    e = max(dx, dz)
    if 0.4 < e < 1.8:
        return mul(gilt((e - 0.4) / 1.4, z + x, seed, old, 20 < z < 34 and x < 8), 0.85)
    if z > 65:
        c = mul(wood(x, z, seed, old), bevel(x, z, (6, 70, 30, 90)) * bevel(x, z, (34, 70, 58, 90)))
    else:
        c = wood(z, x, seed + 1, old)
        if z < 10:
            c = mul(c, 0.75)
    return mul(dirt(c, z, x, seed, old, 14), (0.7 + 0.15 * soft((96 - z) / 12)) * grain(x, z, K, seed, 0.03))


# =====================================================================================================================
# the bodies
# =====================================================================================================================
SUN = (0.60, 0.26, 0.76)
S = 1024                                # a skin's side, pixels


def lit(n):
    return 0.52 + 0.56 * max(0.0, sum(a * b for a, b in zip(n, SUN))) + 0.05 * n[2]


class Body:
    """A mesh and its skin: every face has a piece of the skin of its own, painted by the place on the body."""
    def __init__(self):
        self.v, self.t, self.n, self.f = [], [], [], []
        self.skin = Img(S, S, (40, 40, 40))
        self.x = self.y = self.row = 0

    def quad(self, p, n, col):
        """Corners p[0..3] in turn, its outside along n; col(point) its colour in full light."""
        dist = lambda a, b: math.sqrt(sum((i - j) ** 2 for i, j in zip(a, b)))
        w = max(1, math.ceil(max(dist(p[0], p[1]), dist(p[3], p[2])) * M))
        h = max(1, math.ceil(max(dist(p[1], p[2]), dist(p[0], p[3])) * M))
        if self.x + w + 2 > S:
            self.x, self.y, self.row = 0, self.y + self.row, 0
        x0, y0 = self.x + 1, self.y + 1
        self.x += w + 2
        self.row = max(self.row, h + 2)
        assert self.y + self.row <= S, "the skin is full"
        k = lit(n)
        for j in range(-1, h + 1):
            for i in range(-1, w + 1):
                a, b = min(1, max(0, (i + 0.5) / w)), min(1, max(0, (j + 0.5) / h))
                q = tuple((p[0][c] * (1 - a) + p[1][c] * a) * (1 - b) + (p[3][c] * (1 - a) + p[2][c] * a) * b for c in range(3))
                self.skin.px[(y0 + j) * S + x0 + i] = [max(0, min(255, int(v * k))) for v in col(q)] + [255]
        b = len(self.v)
        self.v += p
        self.t += [((x0 + u * w) / S, 1 - (y0 + v * h) / S) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
        self.n.append(n)
        for tri in ((0, 1, 2), (0, 2, 3)):
            if len({tuple(round(c, 3) for c in p[i]) for i in tri}) == 3:
                # once, turned outward, its normal given: laid both ways round, the two fought where a lamp lit one of them
                u, v = (tuple(p[tri[k]][c] - p[tri[0]][c] for c in range(3)) for k in (1, 2))
                out = sum(n[c] * (u[(c + 1) % 3] * v[(c + 2) % 3] - u[(c + 2) % 3] * v[(c + 1) % 3]) for c in range(3))
                self.f.append(([b + i for i in (tri if out > 0 else tri[::-1])], len(self.n)))

    def box(self, x1, x2, y1, y2, z1, z2, col, but=""):
        """`but`: the faces left out: f front, b back, l left (+y), r right, t top, u under."""
        for name, n, p in (("f", (1, 0, 0), ((x2, y1, z2), (x2, y2, z2), (x2, y2, z1), (x2, y1, z1))),
                           ("b", (-1, 0, 0), ((x1, y1, z2), (x1, y2, z2), (x1, y2, z1), (x1, y1, z1))),
                           ("l", (0, 1, 0), ((x1, y2, z2), (x2, y2, z2), (x2, y2, z1), (x1, y2, z1))),
                           ("r", (0, -1, 0), ((x1, y1, z2), (x2, y1, z2), (x2, y1, z1), (x1, y1, z1))),
                           ("t", (0, 0, 1), ((x1, y1, z2), (x1, y2, z2), (x2, y2, z2), (x2, y1, z2))),
                           ("u", (0, 0, -1), ((x1, y1, z1), (x1, y2, z1), (x2, y2, z1), (x2, y1, z1)))):
            if name not in but:
                self.quad(p, n, col)

    def tube(self, p, q, r, col, n=10):
        ax = tuple(b - a for a, b in zip(p, q))
        ln = math.sqrt(sum(c * c for c in ax))
        ax = tuple(c / ln for c in ax)
        u = (0, 0, 1) if abs(ax[2]) < 0.9 else (1, 0, 0)
        e1 = (ax[1] * u[2] - ax[2] * u[1], ax[2] * u[0] - ax[0] * u[2], ax[0] * u[1] - ax[1] * u[0])
        k = math.sqrt(sum(c * c for c in e1))
        e1 = tuple(c / k for c in e1)
        e2 = (ax[1] * e1[2] - ax[2] * e1[1], ax[2] * e1[0] - ax[0] * e1[2], ax[0] * e1[1] - ax[1] * e1[0])
        ring = [tuple(a * math.cos(t) + b * math.sin(t) for a, b in zip(e1, e2)) for t in (2 * math.pi * i / n for i in range(n + 1))]
        for i in range(n):
            a, b = ring[i], ring[i + 1]
            m = tuple((s + t) / 2 for s, t in zip(a, b))
            self.quad([tuple(c + r * d for c, d in zip(p, a)), tuple(c + r * d for c, d in zip(p, b)),
                       tuple(c + r * d for c, d in zip(q, b)), tuple(c + r * d for c, d in zip(q, a))], m, col)

    def obj(self):
        """The model's origin is its thing: 2 before the face (look_busdoor.late)."""
        out = ["# tools/gfx_busdoor.py", "o busdoor"]
        out += [f"v {x - 2:.3f} {z:.3f} {-y:.3f}" for x, y, z in self.v]
        out += [f"vt {u:.5f} {v:.5f}" for u, v in self.t]
        out += [f"vn {x:.4f} {z:.4f} {-y:.4f}" for x, y, z in self.n]
        out += ["f " + " ".join(f"{i + 1}/{i + 1}/{n}" for i in f) for f, n in self.f]
        return ("\n".join(out) + "\n").encode()


# the numerals of an enamel plate, their strokes in a box 1 wide and 1.6 high
FIGURES = {"N": [(0.06, 0.0), (0.06, 1.58), (0.94, 0.0), (0.94, 1.58)],
           2: [(0.04, 1.2), (0.12, 1.46), (0.34, 1.58), (0.62, 1.58), (0.88, 1.44), (0.95, 1.18), (0.86, 0.9), (0.04, 0.06), (0.98, 0.06)],
           4: [(0.72, 0.0), (0.72, 1.58), (0.02, 0.5), (1.0, 0.5)],
           5: [(0.9, 1.54), (0.2, 1.54), (0.12, 0.86), (0.36, 1.0), (0.62, 1.0), (0.88, 0.82), (0.96, 0.5), (0.86, 0.2), (0.6, 0.03), (0.32, 0.03), (0.04, 0.22)]}


def stroke(pts, x, y):
    best = 9.0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        t = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
        best = min(best, math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay)))
    return best


SIGN = {4: ("N", 4)}                        # what stands on the plate where it is not the number alone: the night line, N4


def plate(b, x, z, line, h=11.0):
    """The small white enamel plate with the line's number, `x` proud of the face, its middle at z. (On a plain head only: a
    bus of THEN, so it is new.)"""
    signs = SIGN.get(line, (line,))
    w, wide = (12.0, 4.4) if len(signs) == 1 else (17.0, 4.0)
    def col(p):
        u, v = p[1] + w / 2, p[2] - z + h / 2                                   # (from the left as one faces it)
        e = min(u, w - u, v, h - v)
        if e < 0.9:
            return (26, 26, 30)
        s = min(stroke(FIGURES[c], (u - w / 2 - 6.0 * (i - (len(signs) - 1) / 2)) / wide + 0.5, (v - 1.9) / 4.5)
                for i, c in enumerate(signs))
        if s < 0.145:
            return (24, 24, 28)
        for cx in (1.9, w - 1.9):
            if math.hypot(u - cx, v - h / 2) < 0.45:
                return (120, 120, 124)
        return mul((244, 242, 232), 0.96 + 0.06 * v / h)
    b.box(x - 0.9, x, -w / 2, w / 2, z - h / 2, z + h / 2, col, but="b")


def body1(livery, w, head, line):
    b, old, seed = Body(), livery in "BC", 311
    paint, cream = PAINT[livery]

    def rubber(p):
        c = mul(RUBBER, 1.25)
        if old:
            c = mix(c, (104, 98, 90), 0.5 * cloud(p[1] * 2, p[2], 6, seed))
            if rnd(round(p[2] / 1.7), 3, seed) > 0.86 and p[2] % 1.7 < 0.35:
                c = mul(c, 0.4)                                                 # cracked across
        return dirt(c, p[2], p[1], seed, old, 14)
    for y1, y2 in ((32.0, 33.8), (-33.8, -32.0)):                               # the rubber round the mouth: two steps, so
        b.box(0, 0.7, y1, y2, 0, 96, rubber, but="bu")                          # that it is round
        b.box(0.7, 1.3, y1 + 0.4, y2 - 0.4, 0, 96.4, rubber, but="bu")
    b.box(0, 0.7, -33.8, 33.8, 96, 97.6, rubber, but="b")
    b.box(0.7, 1.3, -33.4, 33.4, 96.4, 97.2, rubber, but="b")
    r, n = 5.0, 6                                                               # the mouth's rounded corners
    for s in (1, -1):
        arc = [(s * (32 - r + r * math.sin(t)), 96 - r + r * math.cos(t)) for t in (math.pi / 2 * i / n for i in range(n + 1))]
        for (y1, z1), (y2, z2) in zip(arc, arc[1:]):
            b.quad([(0.7, s * 32.0, 96.0), (0.7, y1, z1), (0.7, y2, z2), (0.7, s * 32.0, 96.0)], (1, 0, 0), rubber)
            m = (0, -s * ((abs(y1) + abs(y2)) / 2 - 32 + r) / r, -((z1 + z2) / 2 - 96 + r) / r)
            b.quad([(-2.5, y1, z1), (0.7, y1, z1), (0.7, y2, z2), (-2.5, y2, z2)], m, rubber)

    def gutter(p):
        c = cream
        if old:
            c = mix(c, RUST, 0.7 * soft((cloud(p[1], p[0], 5, seed + 3) - 0.45) * 4))
        return c
    b.box(0, 2.4, -36, 36, 97.7, 98.9, gutter, but="b")                         # the drip rail over the door
    for y in (-36, 36):
        b.box(0, 2.4, min(y, y * 0.978), max(y, y * 0.978), 96.6, 97.7, gutter, but="bt")

    def step(p):
        worn = soft(1.25 - abs(p[1]) / 24) * (0.75 + 0.5 * cloud(p[1] + 32, p[0], 7, seed))
        if p[2] < 1.15:                                                         # its front: ribbed rubber
            return mul(RUBBER, 1.9 if (p[1] % 1.5) < 0.75 else 1.0)
        c = mix(mul(YELLOW, 0.74) if old else YELLOW, STEEL_OLD if old else STEEL, min(1, worn * (1.05 if old else 0.3)))
        return mul(c, 0.8 if (p[0] + 9) % 1.2 < 0.3 else 1.0)                    # grooves along it
    b.box(-3.2, 2.4, -31.9, 31.9, 0, 1.2, step, but="u")

    def rail(p):
        if old:
            return mix((148, 142, 134), RUST, 0.85 * soft((cloud(p[2], p[1], 5, seed + 5) - 0.3) * 3))
        return (206, 212, 220)
    x = {16: -8.0, 28: -20.0, 72: -4.4}[w]
    for s in (1, -1):
        y = s * 29.2
        b.tube((x, y, 34), (x, y, 76), 0.8, rail)
        for z in (36.5, 73.5):
            b.tube((x, y, z), (x, s * 31.6, z), 0.6, rail, 8)
            b.box(x - 1.5, x + 1.5, min(s * 31.5, s * 31.9), max(s * 31.5, s * 31.9), z - 1.8, z + 1.8, rail, but="l" if s > 0 else "r")
        for z, up in ((34, -1), (76, 1)):                                       # its ends closed
            b.box(x - 0.6, x + 0.6, y - 0.6, y + 0.6, min(z, z + 0.3 * up), max(z, z + 0.3 * up), rail)
    if head == "plain":
        plate(b, 0.9, 113, line)
    return b


def body2(age, w, head, line):
    b, old, seed = Body(), age == "O", 321
    metal = (110, 116, 126) if not old else (96, 70, 52)

    def angle(p):
        """The mouth's edge: angle iron, a rivet every 11."""
        c = mul(black(p[1] + p[0], p[2], seed, old, 0.10), 1.15)
        up = abs(p[1]) >= 32 and p[2] < 96
        r = rivet(abs(p[1]) - 33.1, (p[2] + 5.5) % 11 - 5.5, 0.55) if up else rivet((p[1] + 5.5) % 11 - 5.5, p[2] - 97.1, 0.55)
        if r is not None and p[0] > 0.5:
            c = mul(mix(c, metal, 0.6), r)
        return c
    for y1, y2 in ((32.0, 34.2), (-34.2, -32.0)):
        b.box(0, 0.6, y1, y2, 0, 98.2, angle, but="bu")
    b.box(0, 0.6, -32, 32, 96, 98.2, angle, but="blr")

    def ring(p):
        """The dark mouth's inner edge, before the portal: a frame of black steel."""
        c = black(p[1] * 1.3, p[2], seed + 1, old, 0.05)
        e = min(abs(abs(p[1]) - 28.6), abs(p[2] - 91.6)) if p[2] < 92 else abs(p[2] - 91.6)
        if e < 0.35:
            c = mix(c, metal, 0.30)                                             # its lip
        for r in (rivet(abs(p[1]) - 30.3, (p[2] + 6) % 12 - 6, 0.6) if p[2] < 91 else None,
                  rivet((p[1] + 4) % 8 - 4, p[2] - 93.8, 0.6) if p[2] > 91.6 else None):
            if r is not None and p[0] > -w + 2.9:
                c = mul(mix(c, metal, 0.45), r)
        return mul(c, 0.85)
    x1, x2 = -w + 0.6, -w + 3.0
    b.box(x1, x2, 28.6, 31.9, 0, 95.8, ring, but="ul")
    b.box(x1, x2, -31.9, -28.6, 0, 95.8, ring, but="ur")
    b.box(x1, x2, -28.6, 28.6, 91.6, 95.8, ring, but="lrt")

    def step(p):
        worn = soft(1.25 - abs(p[1]) / 25) * (0.7 + 0.6 * cloud(p[1] + 32, p[0], 6, seed))
        c = mix((70, 72, 76) if not old else (74, 58, 48), (196, 198, 200) if not old else (150, 134, 116), min(1, worn))
        return mul(c, 0.62 if p[2] < 0.9 else 1.0)
    b.box(-1.8, 1.6, -31.9, 31.9, 0, 1.1, step, but="u")
    return b


def body3(age, w, head, line):
    b, old, seed = Body(), age == "O", 331
    full = head == "plain"
    top = 120.0 if full else 98.6
    z0 = 96.0 if full else 92.6                                                 # where the head begins
    post = lambda p: mul(wood(p[2], p[1] + 40, seed, old), 1.12)
    beam = lambda p: mul(wood(p[1] + 40, p[2], seed + 1, old), 1.12)
    y1, y2 = 29.4, 34.6                                                         # (MAP28's route plates begin 3 from the mouth)

    def low(col):
        return lambda p: dirt(col(p), p[2], p[1], seed, old, 16)

    def rosette(p):
        c = mul(wood(p[2], p[1] + 40, seed + 3, old), 0.95)
        cy, cz = (y1 + y2) / 2, (108.5 if full else (z0 + top) / 2)
        dy, dz = abs(p[1]) - cy, p[2] - cz
        d = math.hypot(dy, dz)
        r = 2.1
        if d < r and p[0] > 1.6:
            g = GILT_OLD if old else GILT
            if d < 0.55:
                return mul(g, 1.25)
            petal = 0.5 + 0.5 * math.cos(8 * math.atan2(dz, dy))
            return mul(g, (0.55 + 0.6 * petal) * (1.1 - 0.35 * d / r))
        if r <= d < r + 0.35:
            return mul(c, 0.5)
        e = min(p[2] - z0, top - p[2], abs(p[1]) - y1, y2 - abs(p[1]))
        return mul(c, 0.55) if 0.5 < e < 0.8 else c
    for s in (1, -1):
        side = lambda a, c: (a, c) if s > 0 else (-c, -a)
        b.box(0, 1.4, *side(y1, y2), 10, z0, low(post), but="tu")               # the architrave, its inner lip into the mouth
        b.box(-1.6, 0, *side(y1, 31.95), 0, z0, low(post), but="fu")
        b.box(0, 2.1, *side(y1 - 0.2, y2 + 0.2), 0, 10, low(lambda p: mul(post(p), 0.85)), but="bu")      # its plinth
        for k, (g1, g2) in enumerate(((30.0, 31.0), (33.1, 34.1))):              # two gilt beads
            gone = lambda z: k == 0 and s > 0 and 20 < z < 41
            b.box(1.4, 2.0, *side(g1, g2), 11, z0 - 1, lambda p: gilt((abs(p[1]) - g1) / (g2 - g1), p[2], seed + k, old, gone(p[2])), but="b")
        b.box(0, 1.9, *side(y1, y2), z0, top - (2.0 if full else 0), rosette, but="b" + ("t" if full else ""))
        b.quad([(0.12, *q) for q in ((s * y2, top), (s * (y2 + 0.6), top), (s * (y2 + 0.6), 0), (s * y2, 0))], (1, 0, 0), lambda p: (9, 8, 8))
    b.box(0, 1.4, -y1, y1, z0, top - (2.0 if full else 0), beam, but="blr")
    b.box(-1.6, 0, -y1, y1, z0, min(top, 95.9), beam, but="fblr" if full else "flrt")
    beads = ((97.2, 98.2), (114.6, 115.8)) if full else ((93.4, 94.3), (96.9, 97.8))
    for k, (g1, g2) in enumerate(beads):
        b.box(1.4, 2.0, -y1, y1, g1, g2, lambda p: gilt((p[2] - g1) / (g2 - g1), p[1] + 40, seed + 5 + k, old, k == 0 and 6 < p[1] < 17), but="blr")
    if full:                                                                    # the cornice, and the line's number
        b.box(0, 3.2, -y2 - 0.8, y2 + 0.8, 118.6, top, lambda p: mul(beam(p), 1.1), but="b")
        b.box(0, 2.3, -y2 - 0.2, y2 + 0.2, 117.6, 118.6, lambda p: mul(beam(p), 0.8), but="bt")
        plate(b, 2.1, 106.6, line)
    b.quad([(0.12, -y2 - 0.6, top + 0.6), (0.12, y2 + 0.6, top + 0.6), (0.12, y2 + 0.6, top), (0.12, -y2 - 0.6, top)], (1, 0, 0), lambda p: (9, 8, 8))

    def saddle(p):
        worn = soft(1.2 - abs(p[1]) / 24) * (0.7 + 0.6 * cloud(p[1] + 32, p[0], 6, seed))
        c = mix(BRASS_OLD if old else BRASS, (240, 220, 160) if not old else (158, 140, 96), 0.55 * min(1, worn))
        return mul(c, 0.66 if (p[0] + 9) % 1.3 < 0.4 and p[2] > 0.85 else 1.0)
    b.box(-3.4, 2.4, -29.2, 29.2, 0, 0.9, saddle, but="u")
    return b


# =====================================================================================================================
def halved(im):
    """The picture at one pixel a unit: each the mean of the K by K it stands for."""
    out = Img(im.w // K, im.h // K)
    for j in range(out.h):
        for i in range(out.w):
            four = [im.px[(j * K + b) * im.w + i * K + a] for a in range(K) for b in range(K)]
            out.px[j * out.w + i] = [sum(p[c] for p in four) // len(four) for c in range(4)]
    return out


def picture(look, part, livery, w, side):
    """(the picture, its width and height in units, a flat)."""
    old = livery in "BC" or livery == "O"
    if part == "R":
        fn = {1: lambda d, z: reveal1(d, z, w, livery, old), 2: lambda d, z: reveal2(d, z, w, old), 3: lambda d, z: reveal3(d, z, w, old)}[look]
        return img(w, 96, K, lambda x, y: fn(x if side == "L" else w - x, 96 - y)), w, 96, False
    if part == "P":
        fn = {1: lambda x, z: wall1(x, z, livery, old), 2: lambda x, z: wall2(x, z, old), 3: lambda x, z: wall3(x, z, old)}[look]
        return img(64, 96, K, lambda x, y: fn(x, 96 - y)), 64, 96, False
    if part == "S":
        fn = {1: lambda x, y: soffit1(x, y, livery, old), 2: lambda x, y: soffit2(x, y, old), 3: lambda x, y: soffit3(x, y, old)}[look]
        return img(64, 64, K, fn), 64, 64, True
    fl = {1: floor1, 2: floor2, 3: floor3}[look]
    fn = lambda x, d: fl(x, d + (4 if part == "G" else 0), w, old)
    if side in "WE":                                                            # (a mouth that looks west: d eastward)
        return img(128, 64, K, lambda x, y: fn(y, x if side == "W" else 128 - x)), 128, 64, True
    return img(64, 128, K, lambda x, y: fn(x, 128 - y if side == "S" else y)), 64, 128, True      # (one that looks south: d northward)


def make(out, look, used, bodies):
    entries = []
    for name, spec in sorted(used.items()):
        im, w, h, flat = picture(look, *spec)
        patch = "AP" + name[2:]
        out[f"patches/{patch}.png"] = im.png()
        entries.append(f'{"Flat" if flat else "WallTexture"} "{name}", {im.w}, {im.h}\n{{\n\tXScale {K}.0\n\tYScale {K}.0\n'
                       f'\tWorldPanning\n\tPatch "{patch}", 0, 0\n}}\n')
    defs = ["// the bodies round the bus's doorways (tools/look_busdoor.py, tools/gfx_busdoor.py; busdoor.zs)\n"]
    for key, frame in bodies.items():
        b = {1: body1, 2: body2, 3: body3}[look](*key)
        name = f"ajbusdoor{frame.lower()}"
        out[f"models/{name}.obj"], out[f"models/{name}.png"] = b.obj(), b.skin.png()
        defs.append(f'Model BusDoorBody\n{{\n\tPath "models"\n\tModel 0 "{name}.obj"\n\tSkin 0 "{name}.png"\n'
                    f'\tScale 1.0 1.0 1.2\n\tFrameIndex AJ8U {frame} 0 0\n}}\n')
    out["modeldef.busdoor"] = "".join(defs).encode()
    for frame in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":                                  # (without a sprite the engine puts its "unknown" there: never seen)
        out[f"sprites/AJ8U{frame}0.png"] = Img(4, 4, (120, 90, 60)).png()
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// the bus's doorways (tools/look_busdoor.py)\n" + "".join(entries)).encode()
