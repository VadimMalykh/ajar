"""MAP28's look 2, "The depot's paint and tile" (tools/look28.py says what the slots are; PLAN.md "Look: MAP28"): the
transport company's own house style, kept up by its painters. Cream over bottle green, a thin line of the bus's red
between, black at the foot, blue enamel plates, hazard yellow at the hoist: the yard's dado and the buses, in five places.
THEN it is in use, clean and lit; NOW forty years on it has crazed, flaked, fallen and rusted, and what fell lies under
the place it fell from."""
import math

from ajarthen import NOW, THEN
from gfx_look28 import (K, Pic, bond, cloud, cloud2, from_png, mix, mul, rnd, round_bar, runs, soft, vn, vn2)

NAME = "The depot's paint and tile"

CREAM = (228, 218, 186)
GREEN = (43, 92, 64)                      # the yard's dado (AJJ1DB0)
RED = (186, 38, 34)                       # the buses
BLACK = (36, 38, 40)
YELLOW = (222, 174, 54)
BLUE = (38, 60, 124)                      # enamel
WHITE = (234, 231, 220)
QUARRY = (124, 74, 58)
RENDER = (134, 127, 113)                  # the bed under tile and paint
CONCRETE = (142, 138, 128)
STEEL = (92, 98, 98)
RUST = (130, 70, 36)
DARK = (22, 21, 22)
GLOW = (255, 222, 150)
GRIME = (74, 66, 50)
MOSS = (78, 92, 52)
KRAFT = (172, 134, 88)
BRICK = (120, 72, 58)


# =====================================================================================================================
# letters
# =====================================================================================================================
_F = {"A": ".###.#...##...########...##...##...#", "B": "####.#...##...#####.#...##...#####.", "C": ".###.#...##....#....#....#...#.###.",
      "D": "####.#...##...##...##...##...#####.", "E": "######....#....####.#....#....#####", "F": "######....#....####.#....#....#....",
      "G": ".###.#...##....#.####...##...#.###.", "H": "#...##...##...#######...##...##...#", "I": ".###...#....#....#....#....#...###.",
      "K": "#...##..#.#.#..##...#.#..#..#.#...#", "L": "#....#....#....#....#....#....#####", "M": "#...###.###.#.##.#.##...##...##...#",
      "N": "#...###..###..##.#.##..###..###...#", "O": ".###.#...##...##...##...##...#.###.", "P": "####.#...##...#####.#....#....#....",
      "R": "####.#...##...#####.#.#..#..#.#...#", "S": ".#####....#.....###.....#....#####.", "T": "#####..#....#....#....#....#....#..",
      "U": "#...##...##...##...##...##...#.###.", "V": "#...##...##...##...##...#.#.#...#..", "W": "#...##...##...##.#.##.#.###.###...#",
      "X": "#...##...#.#.#...#...#.#.#...##...#", "Y": "#...##...#.#.#...#....#....#....#..", "Z": "#####....#...#...#...#...#....#####",
      "0": ".###.#...##...##...##...##...#.###.", "1": "..#...##....#....#....#....#...###.", "2": ".###.#...#....#...#...#...#...#####",
      "3": ".###.#...#....#..##.....##...#.###.", "4": "...#...##..#.#.#..#.#####...#....#.", "5": "######....####.....#....##...#.###.",
      "6": ".###.#....#....####.#...##...#.###.", "7": "#####....#...#...#....#...#....#...", "8": ".###.#...##...#.###.#...##...#.###.",
      "9": ".###.#...##...#.####....#....#.###.", " ": "." * 35, ".": "." * 31 + "#...", "-": "." * 15 + ".###." + "." * 15,
      "<": ".......#...#...#######...#.....#....", ">": ".......#.....#..#####...#...#.......", ":": "." * 11 + "#...." * 1 + "....#...." + "." * 10}
_F["A"] = ".###.#...##...#######...##...##...#"
_F["<"] = "." * 5 + "..#.." + ".#..." + "#####" + ".#..." + "..#.." + "." * 5
_F[">"] = "." * 5 + "..#.." + "...#." + "#####" + "...#." + "..#.." + "." * 5
_F[":"] = "." * 10 + "..#.." + "." * 10 + "..#.." + "." * 5
assert all(len(v) == 35 for v in _F.values()), {k: len(v) for k, v in _F.items() if len(v) != 35}


def _twice(g):
    """A letter's dots at twice the size with its steps cut (EPX)."""
    h, w = len(g), len(g[0])
    at = lambda i, j: g[j][i] if 0 <= i < w and 0 <= j < h else 0        # noqa: E731
    out = [[0] * (2 * w) for _ in range(2 * h)]
    for j in range(h):
        for i in range(w):
            p, a, b, c, d = at(i, j), at(i, j - 1), at(i + 1, j), at(i - 1, j), at(i, j + 1)
            q = [p, p, p, p]
            if c == a and c != d and a != b:
                q[0] = a
            if a == b and a != c and b != d:
                q[1] = b
            if d == c and d != b and c != a:
                q[2] = c
            if b == d and b != a and d != c:
                q[3] = d
            out[2 * j][2 * i], out[2 * j][2 * i + 1], out[2 * j + 1][2 * i], out[2 * j + 1][2 * i + 1] = q
    return out


def wide(s, dot=0.5):
    return len(s) * 6 * dot - dot


def letters(p, s, x, y, ink, dot=0.5):
    """5 by 7 letters `dot` units a dot (their steps cut where a dot is more than a pixel); ink: a colour or fn(x, y, o)."""
    x, y = round(x * 2) / 2, round(y * 2) / 2
    for ch in s:
        g = [[int(q == "#") for q in _F[ch][5 * j:5 * j + 5]] for j in range(7)]
        d = dot
        while d >= 1:
            g, d = _twice(g), d / 2
        for j, row in enumerate(g):
            i = 0
            while i < len(row):
                n = i
                while n < len(row) and row[n]:
                    n += 1
                if n > i:
                    p.paint(ink if callable(ink) else lambda u, v, o: ink, (x + i * d, y + j * d, x + n * d, y + (j + 1) * d))
                i = max(n, i + 1)
        x += 6 * dot
    return x


def enamel(p, x, y, lines, ground=BLUE, ink=WHITE, dot=0.5, w=None, h=None, now=False, seed=221, gap=2, rim=True):
    """An enamel plate on the wall, its corners cut, an ink line inside its edge, a screw at each end; NOW chipped round
    its edge and its screws, the iron bare and running."""
    w = w or max(wide(s, dot) for s in lines) + 9
    step = 7 * dot + gap
    h = h or len(lines) * step - gap + 8
    p.shadow(x + 1, y + 1, x + w + 1.5, y + h + 2, 0.5)

    def f(u, v, o):
        a, b = min(u - x, x + w - u), min(v - y, y + h - v)
        if a + b < 1.5:
            return None
        e = min(a, b)
        c = ink if rim and 1 < e < 1.5 or rim and 1.5 < e and a + b < 4.2 and e < 2 else ground
        c = mul(c, 1.22 if v - y < 0.5 or u - x < 0.5 else 0.62 if y + h - v < 0.5 or x + w - u < 0.5 else 1.0)
        return mul(c, 1.0 + 0.10 * soft(1 - abs((u - x) - (v - y) * 0.6 - w * 0.3) / 5))              # the glaze's light
    p.paint(f, (x, y, x + w, y + h))
    top = y + (h - (len(lines) * step - gap)) / 2
    for n, s in enumerate(lines):
        letters(p, s, x + (w - wide(s, dot)) / 2, top + n * step, ink, dot)
    screws = [(x + 2.5, y + h / 2), (x + w - 2.5, y + h / 2)]
    for a, b in screws:
        p.rect(a - 0.5, b - 0.5, a + 0.5, b + 0.5, (170, 168, 158))
        p.rect(a, b, a + 0.5, b + 0.5, (90, 88, 84))
    if now:
        def chip(u, v, o):
            e = min(u - x, v - y, x + w - u, y + h - v)
            if min(u - x, x + w - u) + min(v - y, y + h - v) < 1.5:
                return None
            d = min(math.hypot(u - a, v - b) for a, b in screws)
            n = 0.7 * vn(u, v, 5, 5, seed) + 0.3 * vn(u, v, 1.5, 1.5, seed + 1) + 0.34 * soft(1 - e / 3.5) + 0.36 * soft(1 - d / 4)
            if n > 0.80:
                return mul(mix(RUST, (70, 42, 32), vn(u, v, 1.5, 1.5, seed + 2)), 0.75 + 0.5 * rnd(u * 2, v * 2, seed))
            if n > 0.765:
                return mix(o, (24, 24, 28), 0.6)                                     # the ground coat round the chip
            c = mix(o, (170, 160, 136), 0.22)
            return mix(c, RUST, 0.55 * soft((vn(u, 0, 2, 1, seed + 3) - 0.45) * 3) * soft((v - b) / 8) * (0.4 if d > 9 else 1))
        p.paint(chip, (x, y, x + w, y + h))
        streak(p, x + 1, y + h, x + w - 1, 26, seed + 4)
    return w, h


def streak(p, x1, y, x2, length, seed, k=0.75, c=RUST):
    """Rust run down the wall from under an iron thing."""
    def f(u, v, o):
        if o is None:
            return None
        n = vn(u, 0, 1.6, 1, seed, 64)
        return mix(o, c, k * soft((n - 0.35) * 2) * max(0.0, 1 - (v - y) / (length * (0.35 + 0.8 * n))))
    p.paint(f, (x1, y, x2, min(p.uh, y + length)))


# =====================================================================================================================
# glazed tile
# =====================================================================================================================
def glaze(u, v, w, h, base, s, x, y, joint=None):
    """One glazed tile at u, v in it: its joint, its lit and dark arrises, a light in the glaze; s 0..1 its own tone."""
    if u < 0.5 or v < 0.5:
        return mul(joint or mix(base, (96, 92, 84), 0.62), 0.92 + 0.12 * rnd(x * K, y * K, 7))
    c = mul(base, 0.955 + 0.09 * s)
    if u < 1 or v < 1:
        c = mix(c, (255, 255, 250), 0.24)
    elif u > w - 0.5 or v > h - 0.5:
        c = mul(c, 0.82)
    else:
        c = mul(c, 1.05 - 0.09 * (v / h) - 0.03 * (u / w))
        if 1.5 <= v < 2.5 and 1.5 <= u < 2.5 + 1.5 * s:                          # a window's or a lamp's light in it
            c = mix(c, (255, 255, 250), 0.34)
    return c


def tilewall(X, z, seed=3, per=64, u=None):
    """The company's tiled wall at X along it, z over the floor: a black foot of 8, three courses of green, a moulded cap,
    a line of red, cream above. (kind, i, j, colour)."""
    i = math.floor(X / 8)
    a = X - 8 * i
    i %= round(per / 8)
    if z < 8:
        return "foot", i, 0, glaze(a, 8 - z, 8, 8, BLACK, rnd(i, 0, seed), X, z, (58, 57, 54))
    if z < 32:
        j = math.floor((z - 8) / 8)
        return "green", i, j + 1, glaze(a, 8 - (z - 8 - 8 * j), 8, 8, GREEN, rnd(i, j + 1, seed), X, z, (26, 52, 40))
    if z < 35:                                                                     # the cap: a round moulding
        t = (35 - z) / 3
        c = mul(GREEN, (1.75 if t < 0.34 else 1.15 if t < 0.67 else 0.55))
        return "cap", i, 4, mul(c, 0.6) if a < 0.5 else c
    if z < 37:
        c = mul(RED, 1.18 if z > 36.5 else 0.8 if z < 35.5 else 1.0)
        return "red", i, 5, mul(c, 0.65) if a < 0.5 else c
    j = math.floor((z - 37) / 8)
    return "cream", i, j + 6, glaze(a, 8 - (z - 37 - 8 * j), 8, 8, CREAM, rnd(i, j + 6, seed), X, z)


def craze(x, y, seed, per=64):
    """0..1: the hair cracks of an old glaze."""
    a = abs(vn(x, y, 3.2, 3.2, seed, per) - 0.5)
    b = abs(vn(x, y, 4.6, 4.6, seed + 1, per) - 0.5)
    return 1.0 if min(a, b) < 0.028 else 0.0


def bed(x, y, seed, per=64):
    """What the tiles were set in: grey mortar combed level, the old joints' ridges in it, damp in it."""
    v = y % 2
    c = mul(RENDER, (1.10 if v < 0.5 else 0.78 if v > 1.5 else 0.94) * (0.80 + 0.36 * vn(x, y, 5, 3, seed, per)))
    if x % 8 < 0.7:
        c = mul(c, 1.16)
    return mix(c, (84, 74, 54), 0.5 * soft((cloud(x, y, 13, seed + 1, per) - 0.45) * 3))


def fallen(X, z, seed, amount, per=64, level=None):
    """Whether the tile there is off: whole tiles, in patches. amount 0..1, `level`: fn(X, z) that adds to it."""
    i, j = math.floor(X / 8), math.floor((z - 37) / 8) if z >= 37 else math.floor(z / 8) - 20 if z < 32 else -16
    cx, cz = 8 * i + 4, (8 * j + 41 if z >= 37 else 8 * (j + 20) + 4 if z < 32 else 34)
    n = 0.72 * vn(cx, cz + 40, 21, 19, seed, per) + 0.28 * rnd(i % round(per / 8), j, seed + 1)
    return n + (level(cx, cz) if level else 0) > 1 - amount


def oldtile(X, z, y, seed, amount, per=64, level=None, tide=None):
    """The tiled wall forty years on: crazed, dulled, tiles off in patches with the bed showing, a broken one at the edge
    of a patch, the tide's line where water stood."""
    kind, i, j, c = tilewall(X, z, per=per)
    off = fallen(X, z, seed, amount, per, level)
    if not off and fallen(X, z, seed, amount + 0.07, per, level):                   # a broken one: a corner of it left
        a, b = X % 8, (z - 37) % 8 if z >= 37 else z % 8
        r = rnd(i, j, seed + 2)
        off = (a if r < 0.5 else 8 - a) + (b if r * 2 % 1 < 0.5 else 8 - b) < 5 + 5 * r + 0.8 * rnd(X * K, z * K, seed)
    if off:
        c = bed(X, y, seed + 3, per)
        if not fallen(X, z + 1.2, seed, amount, per, level) or not fallen(X - 1.2, z, seed, amount, per, level):
            c = mul(c, 0.55)                                                       # in the thickness of its neighbour
    else:
        k = craze(X, y, seed + 5, per) * (1 if rnd(i, j, seed + 7) < 0.7 else 0.25)
        c = mix(c, (112, 98, 74), (0.26 if kind == "cream" else 0.20) * k)
        c = mix(c, (150, 136, 104) if kind == "cream" else (92, 100, 82), 0.18 + 0.34 * soft((cloud(X, y, 17, seed + 9, per) - 0.35) * 2.2))
        if fallen(X, z - 1.0, seed, amount, per, level):
            c = mul(c, 0.8)
    c = mix(c, GRIME, 0.5 * soft((vn(X, 0, 4, 1, seed + 11, per) - 0.55) * 3) * soft((cloud(X, y / 3, 12, seed + 12, per) - 0.3) * 2))
    if tide:
        c = watermark(X, z, c, tide, seed + 13, per)
    return c


def watermark(X, z, c, tide, seed, per=64):
    """Below `tide` over the floor the wall is what standing water left it: silt, green at the foot, a pale line at the top
    and older ones under it."""
    t = tide + 1.6 * (vn(X, 0, 9, 1, seed, per) - 0.5) * 2
    if z > t + 1.5:
        return c
    if z > t:
        return mix(c, (206, 198, 172), 0.55 * vn(X, z, 1.5, 1, seed + 1, per) + 0.15)
    c = mix(c, (86, 78, 56), 0.42 + 0.30 * vn(X, z, 7, 4, seed + 2, per))
    for d in (5, 12):
        if abs(t - z - d - 1.2 * vn(X, 0, 6, 1, seed + d, per)) < 0.4:
            c = mix(c, (176, 166, 134), 0.45)
    return mix(c, (60, 76, 44), 0.6 * soft((12 - z) / 12) * vn(X, z, 5, 4, seed + 4, per))


# =====================================================================================================================
# gloss paint
# =====================================================================================================================
def gloss(x, y, c, seed, per=64):
    """Gloss paint on render: hardly any grain, the wall's own hollows in soft lights."""
    a, b = cloud(x, y, 24, seed, per), cloud(x + 1.2, y + 1.2, 24, seed, per)
    return mul(c, 0.98 + 1.1 * (a - b) + 0.05 * (vn(x, y, 1.2, 1.2, seed + 3, per) - 0.5))


def flake(X, y, seed, edge, per=64, own=0, at=None):
    """How the paint has come off there: 0 it holds, 1 its curled lip, 2 the shade under the lip, 3 it is gone. edge: the
    more of it, 0..1. own: a bay's own seed (at its two ends it is as every bay, so that they join); at: (where its left end
    is in X, how wide it is)."""
    x0, w0 = at or (0, per)
    round_ = 64 * math.ceil(w0 / 64)

    def one(a, b, seed, per=per):
        return 0.55 * vn(a, b, 13, 17, seed, per) + 0.30 * vn(a, b, 6, 6, seed + 1, per) + 0.15 * vn(a, b, 2, 2, seed + 2, per)

    def n(a, b):
        t = one(a, b, seed)
        w = soft(min(a - x0, x0 + w0 - a) / 14) if own else 0
        return t + w * (one(a, b, own, round_) - t) if w else t
    here = n(X, y)
    if here < 1 - edge:
        return 1 if n(X + 0.9, y + 0.9) >= 1 - edge or n(X - 0.4, y + 0.9) >= 1 - edge else 0
    return 2 if n(X - 0.9, y - 1.1) < 1 - edge or n(X, y - 0.8) < 1 - edge else 3


def oldpaint(X, y, c, seed, edge, under, per=64, tone=(150, 134, 98), dull=0.25, own=0, at=None):
    """Paint c forty years on over `under` (a colour)."""
    k = flake(X, y, seed, edge, per, own, at)
    if k >= 2:
        return mul(under, 0.5 if k == 2 else 1.0)
    c = mix(c, tone, dull + 0.3 * soft((cloud(X, y, 19, seed + 5, per) - 0.4) * 2.5))
    if craze(X, y * 0.8, seed + 7, per) and vn(X, y, 14, 14, seed + 9, per) > 0.42:                # cracked before it falls
        c = mul(c, 0.72)
    return mix(c, (244, 238, 214), 0.42) if k == 1 else c


def hazard(x, y, now=False, seed=5, w=6.0):
    c = YELLOW if (x + y) % (2 * w) < w else (34, 33, 33)
    if now:
        n = vn(x, y, 4, 4, seed)
        c = mix(mul(c, 0.82), (110, 92, 66), 0.3)
        if n > 0.60:
            c = mul(RUST, 0.7 + 0.5 * vn(x, y, 1.5, 1.5, seed + 1))
    return c


# =====================================================================================================================
# THE ROAD
# =====================================================================================================================
def road_rgb(x, y, phase=0):
    """The subway's wall: its rows from the trunking's underside (88 over the floor)."""
    c = tilewall(x + phase, 88 - y)[3]
    c = mul(c, 1 - 0.34 * soft((5 - y) / 5))                                       # the trunking's shade
    return mul(c, 0.95 + 0.07 * vn(x + phase, y, 16, 12, 21))


def road_wall(out):
    return Pic(64, 96).paint(lambda x, y, o: road_rgb(x, y))


def road_step(out):
    """The trunking's face, 8 of it seen (its foot at row 12): green steel covers, a joint every 32, a screw each side."""
    def f(x, y, o):
        v, u = y - 4, x % 32
        if v < 0:
            return mul(CREAM, 0.7)
        c = mul(GREEN, 1.7 if v < 0.5 else 0.45 if v > 7.4 else 1.28 - 0.05 * v)
        if u < 0.5:
            return mul(GREEN, 0.4)
        if u < 1:
            return mul(c, 1.3)
        if 3 < v < 4.5 and (3 < u < 4.5 or 28 < u < 29.5):
            return (196, 192, 176) if (u % 1.5 < 0.8 and v < 3.8) else (92, 96, 88)
        return c
    return Pic(64, 12).paint(f)


def steel_under(out):
    return Pic(64, 64).paint(lambda x, y, o: mul(GREEN, 0.66 + 0.10 * cloud2(x, y, 16, 25)))


def road_ceil(out):
    """Painted concrete: cream, the shuttering's boards still in it, a joint every 64."""
    def f(x, y, o):
        i, u = math.floor(y / 8), y % 8
        c = mul(CREAM, 0.86 + 0.045 * rnd(i, 0, 27) + 0.05 * (cloud2(x, y, 16, 28) - 0.5))
        if u < 0.5:
            c = mul(c, 0.90)
        elif u < 1:
            c = mul(c, 1.05)
        if (x - 32 * (i % 2)) % 64 < 0.5:
            c = mul(c, 0.92)
        return c
    return Pic(64, 64).paint(f)


def quarry(x, y, now=False, seed=31, base=QUARRY):
    """Quarry tiles 8 square by the world, sealed and walked on."""
    i, j, u, v = math.floor(x / 8) % 8, math.floor(y / 8) % 8, x % 8, y % 8
    s = rnd(i, j, seed)
    if u < 0.5 or v < 0.5:
        return mul((70, 58, 50), 0.85 + 0.3 * rnd(x * K, y * K, seed + 1))
    c = mul(base, 0.86 + 0.26 * s)
    if rnd(i, j, seed + 2) > 0.86:
        c = mix(c, (86, 60, 58), 0.6)
    if u < 1 or v < 1:
        c = mul(c, 1.20)
    elif u > 7.5 or v > 7.5:
        c = mul(c, 0.80)
    c = mul(c, 0.94 + 0.12 * cloud2(x, y, 16, seed + 3))
    return mix(c, (214, 190, 168), 0.10 * soft((cloud2(x, y, 32, seed + 5) - 0.4) * 3)) if not now else c      # polish


def road_floor(out):
    return Pic(64, 64).paint(lambda x, y, o: quarry(x, y))


def kerb(out):
    """The kerb at the stream: columns 0..8 run along y, rows 48..56 along x: black bullnose tiles, a painted white line."""
    def f(x, y, o):
        down = x < 8 and not 48 <= y < 56
        a, b = (y, x) if down else (x, (y - 48) % 8)
        if b < 2.5:
            return mul((58, 60, 62), 1.5 if b < 0.5 else 0.9) if a % 8 > 0.5 else (26, 26, 26)
        if a % 16 < 0.5:
            return (74, 70, 64)
        worn = vn2(x, y, 2, 43) > 0.80
        c = WHITE if not worn else mul(CONCRETE, 0.95)
        return mul(c, (0.84 if b > 7.5 else 0.93) * (0.92 + 0.12 * vn2(x, y, 5, 44)))
    return Pic(64, 64).paint(f)


def kerb_side(out):
    def f(x, y, o):
        c = glaze(x % 8, y, 8, 8, BLACK, rnd(x // 8, 0, 45), x, y, (58, 57, 54))
        return mix(c, (52, 66, 46), 0.7 * soft((y - 3) / 5))
    return Pic(64, 8).paint(f)


def pipe(c, h, joint=32, seed=3, now=False, band=None, per=64):
    """A round pipe or conduit from the side, h high: a coupling every `joint`."""
    def make(out):
        def f(x, y, o):
            k = mul(c, round_bar(y, h) * (0.95 + 0.1 * vn(x, y, 6, 1, seed, per)))
            if now:
                n = vn(x, y, 4, 1.5, seed + 1, per)
                k = mix(k, mul(RUST, round_bar(y, h)), 0.9 if n > 0.38 else 0.35)
                if n > 0.8:
                    k = mul(k, 0.55)
            u = x % joint
            if u < 3:
                k = mul(k, 0.55 if u < 0.5 or u > 2.5 else 1.28)
            elif band and u < 7:
                k = mul(band, round_bar(y, h)) if not now else mix(mul(band, round_bar(y, h)), RUST, 0.5)
            return k
        return Pic(64, h).paint(f)
    return make


def flat(c, seed=3, var=0.25):
    return lambda out: Pic(64, 64).paint(lambda x, y, o: mul(c, 1 - var / 2 + var * vn2(x, y, 4, seed)))


def lamp_side(out):
    """The bulkhead lamp on the ceiling from the side, 16 by 6: an iron collar, opal glass bellied under it, the guard."""
    def f(x, y, o):
        if y < 1.5:
            return mul(GREEN, 1.7 if y < 0.5 else 1.0)
        c = mix((255, 250, 230), (232, 196, 122), abs(x - 8) / 8 * 0.7 + 0.25 * soft((y - 3) / 3))
        if x % 4 < 0.5:
            return (58, 60, 56)
        return (92, 92, 84) if y > 5.4 else c
    return Pic(16, 6).paint(f)


def lamp_under(out):
    """Its glass from under it, 4 by 4 between the guard's wires (it lies where it falls by the world: every 8 the same)."""
    def f(x, y, o):
        u, v = x % 4, y % 4
        if u < 0.5 or v < 0.5:
            return (74, 74, 66)
        return mix((255, 252, 236), (244, 214, 150), 0.5 * math.hypot(u - 2.25, v - 2.25) / 2)
    return Pic(64, 64).paint(f)


def saddle(out):
    """The conduit's saddle, 6 by 3."""
    return Pic(6, 3).paint(lambda x, y, o: mul(STEEL, 1.6 if y < 0.5 else 0.6 if y > 2.4 else 1.15) if not 2.5 < x < 3.5 or y > 2 else (200, 196, 180))


def road_plate(phase, lines, w=32, dot=2.0, now=False):
    """A piece of the subway's wall with a plate on it at eye height."""
    def make(out):
        p = Pic(w, 96).paint(lambda x, y, o: road_rgb(x, y, phase))
        pw = max(wide(s, dot) for s in lines) + 11
        ph = len(lines) * (7 * dot + 2) - 2 + 8
        enamel(p, round((w - pw)) / 2, round(29 - ph / 2), lines, dot=dot, w=pw, h=ph)
        return p
    return make


def _phase(s, w=32):
    """The tile's column at a picture's left end, the picture s..s+w along the walkway's wall."""
    if s < 352:
        return -(800 + s + w) % 64
    if s < 1376:
        return -(2448 + s - 352 + w) % 64
    return -(1152 + s - 1376 + w) % 64


_FIT = [56, 168] + [496 + 112 * k for k in range(8)] + [1416, 1528, 1640]
_TALLY = [(128, 0), (384, 1), (640, 2), (896, 3), (1152, 4), (1472, 5)]        # (s, figure - 1): look 1's places
_WAYS = {208: ("A", ("< GOODS", "  CELLAR"), 64), 688: ("B", ("< GOODS", "  HOIST"), 64), 1212: ("C", ("GOODS", "CELLAR"), 48), 1536: ("D", ("< WORKS", "  HALT"), 64)}

ROAD = dict(
    wall="AJ282RWL", floor="AJ282RFL", kerb="AJ282RKB", kerbside="AJ282RKS", ceil="AJ282RCE", step="AJ282RST",
    bands=[(6, 8, "AJ282RBA")], fitting=None,
    floats=[(12, 1652, 23, 25, 94, 96, "AJ282RCO", "AJ282STL")]
           + [(s - 8, s + 8, 18, 30, 90, 96, "AJ282RLP", "AJ282RLF") for s in _FIT]
           + [(s - 3, s + 3, 21, 27, 93, 96, "AJ282RSA", "AJ282STL") for s in range(32, 1640, 64) if all(abs(s - f) > 12 for f in _FIT)
              and not 320 < s < 384 and not 1344 < s < 1408],
    pictures=[(s, 32, f"AJ282RN{n + 1}") for s, n in _TALLY] + [(s, w, f"AJ282RW{k}") for s, (k, _, w) in _WAYS.items()],
    stair=dict(wall="AJ282CRW", side="AJ282CRI", floor="AJ282RFL", ceil="AJ282RCE"))


# =====================================================================================================================
# THE CELLAR
# =====================================================================================================================
def cellar_rgb(X, y):
    """The cellar's painted wall, a bay of 64 between flat piers of 16: cream to 58 over the floor, a red line, bottle green,
    a black foot. y from the ceiling, 144."""
    X %= 64
    z = 144 - y
    pier = X < 8 or X > 56
    if z > 58:
        c = CREAM
    elif z > 56:
        c = RED
    elif z > 8:
        c = GREEN
    else:
        c = BLACK
    c = gloss(X, y, c, 51)
    if z < 56:                                                                    # the gloss catches the lamps
        c = mix(c, (214, 226, 208), 0.13 * soft((vn(X, y, 10, 44, 53) - 0.45) * 3))
    if 55.5 < z < 56 or 7.5 < z < 8:
        c = mul(c, 0.7)
    if pier:
        c = mul(c, 1.05)
        if 56 < X < 56.6:
            c = mix(c, (255, 255, 246), 0.30)
        elif 7.4 < X < 8:
            c = mul(c, 0.62)
    elif X < 11:
        c = mul(c, 0.72 + 0.09 * (X - 8))
    elif X > 55.4:
        c = mul(c, 0.86)
    if z < 26:                                                                    # the crates' scuffs
        c = mix(c, (150, 160, 140), 0.45 * soft((vn(X, y, 9, 0.7, 55) - 0.74) * 6) * vn(X, y, 1, 0.5, 56))
    return mul(c, 1 - 0.18 * soft((8 - y) / 8))


def stencil(p, s, cx, y, dot, c=GREEN, seed=57):
    """Figures through a stencil: its bridge down each round one left out, the paint thin in places."""
    x0 = cx - wide(s, dot) / 2
    for k, ch in enumerate(s):
        left = round((x0 + 6 * dot * k) * 2) / 2

        def f(u, v, o, left=left, ch=ch):
            if ch not in "147" and abs(u - left - 2.5 * dot) < 0.8:
                return None
            return mix(o, c, 0.92 if vn(u, v, 1.5, 1.5, seed) > 0.16 else 0.55)
        letters(p, ch, left, y, f, dot)


def under_paint(x, y, seed, per=64):
    """Grey render, sand in it, the trowel's sweeps, damp."""
    c = mul(RENDER, 0.80 + 0.30 * cloud(x, y, 9, seed, per) + 0.12 * (rnd(x * K, y * K, seed + 1) - 0.5))
    c = mix(c, (92, 84, 66), 0.55 * soft((cloud(x, y, 21, seed + 2, per) - 0.42) * 3))
    return mul(c, 0.7) if abs(vn(x, y, 15, 22, seed + 3, per) - 0.5) < 0.012 else c          # (a crack in it)


def age_cellar(p, phase, seed=61, own=0):
    """A piece of the cellar's wall forty years on."""
    def f(x, y, o):
        X, z = (x + phase) % 64, 144 - y
        edge = 0.29 + 0.18 * soft((60 - z) / 40) + 0.10 * soft((z - 116) / 20)
        c = oldpaint(X, y, o, seed, edge, under_paint(X, y, seed + 20), own=own)
        c = mix(c, RUST, 0.65 * soft((vn(X, 0, 2.2, 1, seed + 30) - 0.62) * 4) * soft((z - 40) / 60) * soft((130 - z) / 14))    # under the main
        return watermark(X, z, c, 27, seed + 31)
    return p.paint(f)


def cellar_wall(now):
    def make(out):
        p = Pic(64, 144).paint(lambda x, y, o: cellar_rgb(x, y))
        return age_cellar(p, 0) if now else p
    return make


def bay_number(s, now):
    """A bay from pier to pier, its number over the racks; NOW each with its own patches."""
    def make(out):
        p = Pic(64, 144).paint(lambda x, y, o: cellar_rgb(x, y))
        stencil(p, s, 32, 37, 3.0 if len(s) == 1 else 2.0)
        return age_cellar(p, 0, own=400 + 10 * int(s)) if now else p
    return make


def plain_tile(h, now=False, shaft=False):
    """Cream tile and nothing else (it is laid from many heights); NOW crazed, some off; the shaft's greased and drier."""
    def make(out):
        def f(x, y, o):
            z = 37 + (h - y)
            if now:
                return oldtile(x, z, y, 71, 0.40)
            c = tilewall(x, z)[3]
            return mix(c, (70, 66, 56), 0.35 * soft((vn(x, 0, 5, 1, 73) - 0.5) * 3)) if shaft else c
        return Pic(64, h).paint(f)
    return make


def landing_tile(now):
    """The landing's wall, 96 high: the road's, to the ceiling."""
    return lambda out: Pic(64, 96).paint(lambda x, y, o: tilewall(x, 96 - y)[3])


def on_tile(name, box, phase):
    """One of the landing's own plates (the call button, the notice) taken off the rock and put on this tile."""
    def make(out):
        o = from_png(out[f"textures/{name}.png"])
        p = Pic(o.uw, 96).paint(lambda x, y, c: tilewall(x + phase, 96 - y)[3])
        x1, y1, x2, y2 = box
        p.shadow(x1 + 1, y1 + 1, x2 + 1.5, y2 + 2, 0.5)
        for j in range(y1 * 2, y2 * 2):
            for i in range(x1 * 2, x2 * 2):
                p.px[j * p.w + i] = o.px[j * o.w + i]
        return p
    return make


def post(p, x1, x2, y1, y2, now, seed=75):
    """A steel angle painted in hazard stripes up the edge of an opening."""
    def f(x, y, o):
        c = hazard(x, y, now, seed, 5.0)
        return mul(c, 1.3 if x < x1 + 0.5 else 0.55 if x > x2 - 0.5 else 1)
    p.shadow(x2, y1, x2 + 2, y2, 0.4)
    return p.paint(f, (x1, y1, x2, y2))


def under_sill(kind, now):
    """The walls round the car's mouth down in the cellar, 112 high from the sill's underside: tile with its dado; kind "W"
    64 of plain dado, "S" the wall beside the mouth, a hazard post at its right end."""
    def make(out):
        def f(x, y, o):
            return oldtile(x, 112 - y, y, 77, 0.36, tide=27) if now else tilewall(x, 112 - y)[3]
        p = Pic(64, 112).paint(f)
        if kind == "S":
            post(p, 57, 63, 0, 112, now)
        return p
    return make


def lintel(now):
    """Over the way to the hoist, 64 by 32 from the cellar's ceiling: a steel beam in hazard stripes, a plate on it."""
    def make(out):
        p = Pic(64, 32).paint(lambda x, y, o: cellar_rgb(16 + x / 3, y))
        if now:
            age_cellar(p, 16)
        p.shadow(0, 30, 64, 32, 0.4)

        def f(x, y, o):
            v = y - 20
            if v < 2 or v > 10:
                return mul(GREEN if not now else mix(GREEN, RUST, 0.8 * (vn(x, y, 3, 2, 79) > 0.4)), 1.6 if v < 0.5 or 10 < v < 10.5 else 0.8)
            return mul(hazard(x, y, now), 0.8 if v < 3 else 1)
        p.paint(f, (0, 20, 64, 32))
        plate = Pic(48, 13)
        enamel(plate, 0, 0, ("GOODS HOIST",), dot=0.5, w=44, h=11, now=now)
        p.stamp(plate, 10, 6)
        return p
    return make


def jamb(now):
    """8 of the cellar's south wall beside the way to the hoist: a hazard post up to the beam."""
    def make(out):
        p = Pic(8, 144).paint(lambda x, y, o: cellar_rgb(16 + x, y))
        if now:
            age_cellar(p, 16)
        return post(p, 1, 7, 20, 144, now)
    return make


def foot_wall(out):
    """The wall before the ramp's foot, 96 wide, 144 high: tile, the hazard post of the hoist's way at its right end."""
    p = Pic(96, 144).paint(lambda x, y, o: tilewall(x, 144 - y)[3])
    return post(p, 89, 95, 20, 144, False)


def _slope(y):
    """The line through the ramp's nosings at the cellar's own y (its height)."""
    return max(-256.0, min(-128.0, -235 + (y - 3184) * 21.4 / 32))


def ramp_wall(out):
    """The ramp's east wall from the head's ceiling (-32) to the cellar's floor, 208 wide from y 3360 south: the dado rakes
    with the steps, a handrail on brackets over it."""
    def f(x, y, o):
        Y, Z = 3360 - x, -32 - y
        return tilewall(x, Z - _slope(Y), per=208)[3]
    p = Pic(208, 224).paint(f)
    for x in range(12, 208, 32):
        y = -32 - _slope(3360 - x) - 44
        p.bevel(x - 1, y, x + 1, y + 5, STEEL, 1.5, 0.5)
    for d, c, t in ((2.2, None, 2.5), (0, (112, 74, 44), 2.4), (-0.7, (196, 146, 92), 0.6)):
        for k in range(208 * 2):
            x = k / 2
            y = -32 - _slope(3360 - x) - 44 + d
            p.paint(lambda u, v, o: mul(o, 0.72) if c is None else c, (x, y - t / 2, x + 0.5, y + t / 2))
    return p


def ramp_side(out):
    """The steps' ends seen from the cellar, 160 wide from y 3344 south, 128 high from -128: green gloss as the cellar's
    dado, the nosings' ends and a cream string under them."""
    steps = (-149, -171, -192, -213, -235)
    p = Pic(160, 128)

    def f(x, y, o):
        k = min(4, int(x // 32))
        Z = -128 - y
        d = steps[k] - Z
        z = Z + 256
        if d < 4:
            return mul(YELLOW, 1.2 if d < 0.6 else 0.6 if d > 3.4 else 0.95) if x % 32 > 0.5 or k == 4 else mul(YELLOW, 0.6)
        c = gloss(x, y, BLACK if z < 8 else GREEN, 81, 160)
        q = _slope(3344 - x) - 9 - Z
        if 0 < q < 2 and z > 8:
            c = CREAM
        elif 2 <= q < 3:
            c = mul(c, 0.75)
        return mul(c, 0.7) if d < 5.5 else c
    return p.paint(f)


def riser(now):
    """A step of the ramp: its nosing painted yellow, green gloss under it."""
    def make(out):
        def f(x, y, o):
            if y < 4:
                worn = vn(x, y, 5, 2, 83) > 0.66
                c = mul(CONCRETE if worn else YELLOW, 1.25 if y < 0.6 else 0.6 if y > 3.4 else 0.97)
            else:
                c = gloss(x, y, GREEN, 85)
                if y < 6:
                    c = mul(c, 0.62)
            if now:
                c = oldpaint(x, y, c, 87, 0.5, under_paint(x, y, 88))
            return c
        return Pic(64, 32).paint(f)
    return make


def cellar_floor(now):
    def make(out):
        def f(x, y, o):
            c = quarry(x, y, now)
            if now:
                i, j = math.floor(x / 8) % 8, math.floor(y / 8) % 8
                if rnd(i, j, 91) > 0.90:                                             # a tile gone, its bed
                    c = mul((98, 90, 76), 0.6 if x % 8 < 1.2 or y % 8 < 1.2 else 0.8 + 0.3 * vn2(x, y, 2, 92))
                elif rnd(i, j, 93) > 0.84 and abs((x % 8) - (y % 8) * 0.7 - 1 - 1.4 * vn2(x, y, 3, 94)) < 0.4:
                    c = mul(c, 0.45)                                                 # cracked across
                c = mix(c, (84, 76, 58), 0.30 + 0.45 * soft((cloud2(x, y, 24, 95) - 0.3) * 2.4))
                c = mix(c, (66, 80, 48), 0.55 * soft((cloud2(x, y, 14, 96) - 0.56) * 5))
                c = mul(c, 0.88)
            return c
        return Pic(64, 64).paint(f)
    return make


def land_floor(now):
    """The hoist's bay (x 880..944, y 3040..3152): the quarry floor, a drain channel along it under an iron grating, a yellow
    line on the floor before the car. Flats lie by the world: x 880 is column 48."""
    def make(out):
        def f(x, y, o):
            u = (x - 48) % 64
            if u < 4:
                return mix(o, hazard(x, y, now, 97, 4), 0.9 if vn2(x, y, 2, 98) > 0.22 else 0.4)
            if 8 <= u < 20:
                iron = RUST if now else STEEL
                if u < 9.5 or u >= 18.5:
                    return mul(iron, 1.45 if u % 1 < 0.5 and (u < 8.5 or 18.5 <= u < 19) else 0.95)
                v = y % 4
                if y % 32 < 1:
                    return mul(iron, 1.3)
                return mul(iron, 1.35 if v < 0.5 else 1.0) if v < 1.5 else mul((26, 25, 24), 1 + 0.4 * vn2(x, y, 4, 99))
            return o
        return cellar_floor(now)(out).paint(f)
    return make


def cellar_ceil(now):
    def make(out):
        def f(x, y, o):
            if not now:
                return o
            k = flake(x, y, 101, 0.31)                                                # (its noise goes round along x only: the rows
            c = under_paint(x, y, 102)                                                # are blended at the foot below)
            if k < 2:
                c = mix(mix(o, (150, 134, 100), 0.45), (244, 238, 214), 0.3 if k == 1 else 0)
            elif k == 2:
                c = mul(c, 0.7)
            c = mix(c, (92, 88, 64), 0.35 * soft((cloud2(x, y, 20, 103) - 0.52) * 4))
            c = mix(c, RUST, 0.5 * soft((cloud2(x, y, 12, 105) - 0.66) * 8))            # the bars in it
            return mul(c, 0.94)
        p = road_ceil(out).paint(f)
        if now:                                                                    # (round along y too)
            q = list(p.px)
            for j in range(p.h - 12, p.h):
                t = (j - (p.h - 12)) / 12
                for i in range(p.w):
                    a, b = q[j * p.w + i], q[(p.h - 1 - j) * p.w + i]
                    p.px[j * p.w + i] = (*mix(a, b, t), 255)
        return p
    return make


def joist(now):
    """A rolled joist under the ceiling, 10 deep."""
    def make(out):
        def f(x, y, o):
            base = GREEN
            if now:
                n = vn(x, y, 5, 3, 107)
                base = mul(RUST, 0.7 + 0.6 * vn(x, y, 1.5, 1.5, 108)) if n > 0.36 else mix(GREEN, (120, 116, 86), 0.4)
            k = 1.6 if y < 0.5 else 0.5 if 1.5 < y < 2.3 else 1.3 if 8.3 < y < 8.8 else 0.8 if y > 9.4 else 1.0 if y < 1.5 or y > 8.3 else 0.74
            if 3 < y < 7.5 and x % 32 < 4:                                            # a stiffener's plate and its rivets
                k *= 1.25
                if 1.5 < x % 32 < 2.5 and int(y) % 2:
                    k *= 1.4
            return mul(base, k)
        return Pic(64, 10).paint(f)
    return make


def _earth(x, y, seed, per=64):
    c = mul(mix((94, 70, 46), (56, 42, 32), soft(y / 110)), 0.78 + 0.44 * cloud(x, y, 12, seed, per))
    if vn(x, y, 4, 3, seed + 2, per) > 0.80:
        c = mul((128, 122, 110), 0.7 + 0.5 * vn(x, y, 1.5, 1.5, seed + 3, per))
    return c


def _slab_edge(x, v, h, seed, per=64):
    """A broken concrete floor or roof from its edge, v from its top: grey, its stones, the bars' ends rusted."""
    c = mul(CONCRETE, (0.72 + 0.4 * vn(x, v, 3, 2.5, seed, per)) * (1.15 if v < 1 else 0.6 if v > h - 1 else 0.9))
    if vn(x, v, 2, 2, seed + 1, per) > 0.78:
        c = mul((104, 98, 88), 0.8)
    u = x % 16
    if abs(u - 8 - 3 * rnd(x // 16 % 4, 0, seed)) < 0.8 and abs(v - h * 0.62) < 0.8:
        c = mul(RUST, 1.2)
    return c


def _roots(p, seed, start, reach, n=9):
    w = p.uw
    for k in range(n):
        x, y, a = w * (k + 0.5) / n, start + 14 * rnd(k, 0, seed), 0.0
        end = start + reach * (0.5 + 0.5 * rnd(k, 1, seed))
        while y < end:
            a = 0.7 * a + 1.5 * (rnd(k, int(y), seed + 1) - 0.5)
            nx, ny = x + a, y + 3
            for q in (-w, 0, w):
                p.line(x + q, y, nx + q, ny, mul((150, 116, 78), 0.7 + 0.5 * rnd(k, 3, seed + 2)), max(0.5, 1.4 * (1 - (y - start) / reach)))
            x, y = nx % w, ny


def hole_edge(out):
    """The fallen bay's edge, 176 from the sky down: turf, earth and roots, the cellar's roof slab broken off at the foot, a
    rag of the ceiling's cream paint on its underside."""
    def f(x, y, o):
        turf = 8 + 3 * vn(x, 0, 4, 1, 111)
        if y < turf:
            return mul((86, 128, 52), 0.6 + 0.7 * vn(x, y, 1, 4, 112))
        top = 150 + 2 * vn(x, 0, 9, 1, 113)
        if y > top:
            foot = 172 + 4 * vn(x, 0, 6, 1, 114)
            return _slab_edge(x, y - top, 26, 115) if y < foot else mul(CREAM, 0.72)
        return mul(_earth(x, y, 116), 0.7 if y < turf + 2 else 0.55 if y > top - 1.5 else 1.0)
    p = Pic(64, 176).paint(f)
    _roots(p, 117, 10, 150)
    return p


def shaft_break(out):
    """What the landing's roof broke through, 96 high from the bottom up: earth, then the roof's slab, tile still on its foot."""
    def f(x, y, o):
        if y < 72:
            return mul(_earth(x, y + 30, 121), 0.6 if y > 70.5 else 1)
        if y < 88:
            return _slab_edge(x, y - 72, 16, 122)
        return oldtile(x, 40 + 96 - y, y, 123, 0.5)
    p = Pic(64, 96).paint(f)
    _roots(p, 124, 0, 80, 7)
    return p


def fall_wall(w, phase):
    """The fallen landing's outer walls NOW, 320 high from the break's top (64): earth; the landing's roof slab; its tiled
    wall, half of it down; the broken edge of its floor along the wall; under it the bare footing with what the water left."""
    def make(out):
        per = 256

        def f(x, y, o):
            X = x + phase
            Z = 64 - y
            if Z > -22:
                turf = 8 + 3 * vn(X, 0, 4, 1, 131, per)
                if y < turf:
                    return mul((86, 128, 52), 0.6 + 0.7 * vn(X, y, 1, 4, 132, per))
                return mul(_earth(X, y, 133, per), 0.6 if Z < -20.5 else 1)
            if Z > -32:
                return _slab_edge(X, -22 - Z, 10, 134, per)
            edge = -128 - 1.5 * vn(X, 0, 7, 1, 135, per)
            if Z > edge:
                c = oldtile(X, Z + 128, y, 136, 0.42, per, lambda a, b: 0.10 * soft((40 - b) / 40))
                return mul(c, 0.62) if Z > -34 else c
            torn = -143 - 5 * vn(X, 0, 5, 1, 137, per)
            if Z > torn:
                return _slab_edge(X, edge - Z, 14, 138, per)
            z = Z + 256
            c = mul(CONCRETE, 0.62 + 0.30 * cloud(X, y, 14, 139, per) + 0.10 * (rnd(X * K, y * K, 140) - 0.5))
            if (y + 6) % 24 < 0.7:                                                    # the shuttering's lifts
                c = mul(c, 0.7)
            c = mix(c, (188, 180, 160), 0.35 * soft((vn(X, 0, 5, 1, 141, per) - 0.55) * 4) * soft((cloud(X, y / 2, 14, 142, per) - 0.35) * 3))
            c = mul(c, 0.55) if Z > torn - 2.5 else c
            return watermark(X, z, c, 27, 143, per)
        p = Pic(w, 320).paint(f)
        _roots(p, 144, 10, 80, w // 9)
        return p
    return make


def fall_top(out):
    """Over the cellar from the fall, where the landing's back wall was: its tile, 112 by 96, most of it down."""
    return Pic(112, 96).paint(lambda x, y, o: oldtile(x, 96 - y, y, 146, 0.5, 128))


def lump(p, cx, cy, w, h, a, tone, k, face=None):
    """A broken piece lying at an angle: its lit upper edge, its dark foot, its shadow; face: the colour of its good side."""
    ca, sa = math.cos(a), math.sin(a)
    cut = 0.25 + 0.4 * rnd(k, 9, 151)

    def f(x, y, o):
        u, v = (x - cx) * ca + (y - cy) * sa, -(x - cx) * sa + (y - cy) * ca
        if abs(u) > w / 2 or abs(v) > h / 2 or abs(u) / w + abs(v) / h > 0.5 + cut:
            u2, v2 = u - 0.6, v - 1
            return mul(o, 0.6) if o and abs(u2) < w / 2 and abs(v2) < h / 2 and abs(u2) / w + abs(v2) / h < 0.5 + cut else None
        if face and v < h * 0.12:
            return mul(face, 1.25 if v < -h / 2 + 0.6 else 0.86 + 0.2 * vn(x, y, 3, 3, 152))
        return mul(tone, (1.3 if v < -h / 2 + 0.6 else 0.6 if v > h / 2 - 0.6 else 1.0) * (0.84 + 0.3 * vn(x, y, 1.5, 1.5, 153 + k % 7)))
    p.paint(f, (cx - w, cy - w, cx + w, cy + w))


def spoil(p, n, seed, size=1.0, rows=True):
    """The place's own rubble strewn over p: roof slab, render with its paint, tiles."""
    for k in range(n):
        r = rnd(k, 0, seed)
        a = (rnd(k, 3, seed) - 0.5) * (1.7 if rows else 6.2)
        cx, cy = p.uw * rnd(k, 1, seed), p.uh * rnd(k, 2, seed)
        if r < 0.34:
            w, h, tone, face = 9 + 6 * rnd(k, 4, seed), 6 + 4 * rnd(k, 5, seed), mul(CONCRETE, 0.8 + 0.3 * rnd(k, 6, seed)), None
        elif r < 0.68:
            w, h, tone = 6 + 5 * rnd(k, 4, seed), 3.5 + 2.5 * rnd(k, 5, seed), mul(RENDER, 0.85 + 0.25 * rnd(k, 6, seed))
            face = mix(CREAM if rnd(k, 7, seed) < 0.68 else GREEN, (140, 124, 92), 0.3)
        elif r < 0.9:
            w, h, tone = 6.5, 4.5, mul((150, 128, 104), 0.9)
            face = mix(CREAM if rnd(k, 7, seed) < 0.6 else GREEN, (140, 124, 92), 0.18)
        else:
            w, h, tone, face = 8, 3.6, mul(BRICK, 0.9 + 0.3 * rnd(k, 6, seed)), None
        for q in (-p.uw, 0, p.uw):
            for s in ((-p.uh, 0, p.uh) if not rows else (0,)):
                if -9 < cx + q < p.uw + 9 and -9 < cy + s < p.uh + 9:
                    lump(p, cx + q, cy + s, w * size, h * size, a, tone, k, face)
    return p


def heap_face(own):
    def make(out):
        p = Pic(64, 64).paint(lambda x, y, o: mul((98, 84, 64), (0.6 + 0.6 * cloud(x, y, 8, 161)) * (1.2 if y < 1 else 1)))
        return spoil(p, 120 if own else 26, 162)
    return make


def heap_top(weeds):
    def make(out):
        p = Pic(64, 64).paint(lambda x, y, o: mul((112, 98, 76), 0.62 + 0.62 * cloud2(x, y, 10, 164)))
        spoil(p, 62, 165, rows=False)
        if weeds:
            tufts(p, 240, 166)
        return p
    return make


def tufts(p, n, seed, where=None, green=(98, 124, 58)):
    """Grass seen from above: short blades from their tufts, round the flat's edges."""
    for k in range(n):
        cx, cy = where(k) if where else (64 * rnd(k, 1, seed), 64 * rnd(k, 2, seed))
        a, r = 6.28 * rnd(k, 3, seed), 1.5 + 2.5 * rnd(k, 4, seed)
        c = mul(green, 0.6 + 0.6 * rnd(k, 5, seed))
        for q in (-64, 0, 64):
            for s in (-64, 0, 64):
                if -5 < cx + q < 69 and -5 < cy + s < 69:
                    p.line(cx + q, cy + s, cx + q + r * math.cos(a), cy + s + r * math.sin(a), c, 0.5)


# (the bays' numbers, sunwise from the way in: the south wall, the west, the north; each its picture's left end)
_BAYS = [("s", x) for x in (840, 776, 712, 648)] + [("w", y) for y in (3184, 3248, 3312)] + [("n", x) for x in (648, 712, 776, 840)]


def _numbers(s):
    out = []
    for k, (wall, c) in enumerate(_BAYS):
        a, b = c - 32, c + 32
        ends = {"n": ((a, 3344), (b, 3344)), "s": ((b, 3152), (a, 3152)), "w": ((608, a), (608, b))}[wall]
        out.append((*ends, f"AJ282C{s}{'0123456789AB'[k + 1]}"))
    return out


_LT = "AJ282CLD"
_CELLAR = dict(wall="AJ282CWL", raw="AJ282CRW", plain="AJ282CRW", shaft="AJ282CSH", riser="AJ282CRI", floor="AJ282CFL",
               landfloor="AJ282CLF", ceil="AJ282RCE", rampceil="AJ282RCE")


def _hoist(s):
    """What frames the car's mouth and the way to it from the cellar, both times."""
    return [((880, 3128), (880, 3152), "AJ282CU" + s), ((944, 3152), (944, 3136), "AJ282CU" + s),
            ((944, 3040), (880, 3040), "AJ282CX" + s, "bottom", -144), ((944, 3152), (880, 3152), "AJ282CH" + s, "top"),
            ((880, 3152), (872, 3152), "AJ282CK" + s)]


CELLAR = {
    THEN: dict(_CELLAR, button="AJ282CBU", notice="AJ282CNT",
               pictures=_numbers("T") + _hoist("T") + [
                   ((944, 3152), (944, 3040), "AJ282CUT", "bottom", -144), ((1040, 3152), (944, 3152), "AJ282CFW"),
                   ((944, 3136), (976, 3136), _LT), ((944, 3104), (944, 3136), _LT, "top"), ((880, 3104), (944, 3104), _LT, "top"),
                   ((1056, 2960), (784, 2960), _LT), ((784, 2960), (784, 3016), _LT), ((784, 3016), (792, 3016), _LT),
                   ((1040, 3360), (1040, 3152), "AJ282CRE", "mid", -32), ((944, 3344), (944, 3184), "AJ282CRS", "bottom", -128),
                   ((944, 3344), (944, 3456), _LT), ((944, 3456), (1056, 3456), _LT), ((1056, 3360), (1040, 3360), _LT)],
               bodies=[((608, y, 944, y + 8), (134, 144), "AJ282CJO", "AJ282CJF") for y in (3186, 3290)]
                      + [((608, 3338, 944, 3342), (118, 122), "AJ282CPI", "AJ282PIF")]),
    NOW: dict(_CELLAR, wall="AJ282CWN", raw="AJ282CRB", plain="AJ282CRN", shaft="AJ282CSN", riser="AJ282CRJ", floor="AJ282CFN",
              landfloor="AJ282CLN", ceil="AJ282CCN", rampceil="AJ282CCN", hole="AJ282CHO", light=142,
              heap=dict(B="AJ282CHB", E="AJ282CHE", T="AJ282CHP", W="AJ282CHW"),
              pictures=_numbers("N") + _hoist("N") + [
                  ((1056, 3248), (1056, 3008), "AJ282CFE", "mid", 64), ((1056, 3008), (880, 3008), "AJ282CFS", "mid", 64),
                  ((944, 3248), (1056, 3248), "AJ282CFT", "top", -32)],
              bodies=[((608, y, 944, y + 8), (134, 144), "AJ282CJN", "AJ282RSF") for y in (3186, 3290)]
                     + [((608, 3338, 762, 3342), (118, 122), "AJ282CPN", "AJ282RSF"), ((822, 3338, 944, 3342), (118, 122), "AJ282CPN", "AJ282RSF")]),
}


# =====================================================================================================================
# THE LANE
# =====================================================================================================================
COPE, BAND, SKIRT = 9, (100, 118), 212           # the parapet's coping; the tiled name band; where the painted plinth begins


def lane_rgb(x, y, phase=0, per=64):
    """The backs' wall as the painters keep it: a concrete coping, cream render, the name band of green tile between two
    ledges, cream again, a red line, the plinth in bottle green gloss, a black foot."""
    X = x + phase
    if y < COPE:
        c = mul(CONCRETE, (1.25 if y < 1 else 0.5 if y > COPE - 1 else 1.0) * (0.92 + 0.14 * cloud(X, y, 10, 201, per)))
        return mul(c, 0.55) if X % 32 < 0.5 else c
    if BAND[0] <= y < BAND[1]:
        v = y - BAND[0]
        if v < 2 or v >= 16:
            v = v if v < 2 else v - 16
            return mul(CREAM, 1.10 if v < 0.5 else 0.60 if v > 1.4 else 0.95)
        c = glaze(X % 8, (v - 2) % 7, 8, 7, GREEN, rnd(math.floor(X / 8) % round(per / 8), int((v - 2) // 7), 203), x, y, (26, 52, 40))
        return mul(c, 0.72) if v < 3 else c
    if y < SKIRT:
        c = mul(CREAM, 0.90 + 0.10 * cloud(X, y, 20, 205, per) + 0.055 * (vn(X, y, 1, 1, 206, per) - 0.5))
        for t in (COPE, BAND[1]):                                                  # the shade under a ledge
            if y >= t:
                c = mul(c, 1 - 0.38 * soft((t + 4.5 - y) / 4.5))
        return mul(c, 0.93) if X % 64 < 0.5 else c                                   # (the render's day joints)
    if y < SKIRT + 2:
        return mul(RED, 1.15 if y < SKIRT + 0.5 else 0.82)
    z = 256 - y
    c = gloss(X, y, GREEN if z > 6 else BLACK, 207, per)
    c = mul(c, 0.6) if y < SKIRT + 2.6 else mul(c, 1.35) if y < SKIRT + 3.2 else c           # it stands out a hand from the wall
    return mix(c, (128, 122, 106), 0.4 * soft((10 - z) / 10) * vn(X, y, 5, 3, 208, per))       # splashed


def brick_under(X, y, seed, per=64):
    """The wall's own brick where the render is off: soft red, its joints full of the render's backing."""
    c = bond(X, y, BRICK, seed, per=per, mortar=(150, 142, 126), var=0.12)
    n = vn(X, y, 7, 5, seed + 1, per)
    return mix(c, RENDER, 0.75 * soft((n - 0.60) * 6))


LONG = 1024                                        # the wear of a wall repeats after so much of it: no wall is as long


def age_lane(p, X0, seed=211, level=None, cracks=()):
    """The lane's wall forty years on: the render down to its brick in patches, the plinth's paint in flakes, tiles off
    the band, everything under a ledge run black. All of it lies where it is along the whole wall (X0: the place of the
    picture's left edge on it, seed: the wall's own), here thick and there hardly any, so that nothing comes twice in a
    view and the pieces of a wall join. level: more of the render off, fn(X, y); cracks: [((X, y), .. points)]."""
    per = LONG

    def off(X, y):
        t = 0.60 * vn(X, y, 21, 26, seed, per) + 0.27 * vn(X, y, 8, 8, seed + 1, per) + 0.13 * vn(X, y, 2.5, 2.5, seed + 2, per)
        return t - 0.735 + 0.34 * (vn(X, y, 73, 85, seed + 25, per) - 0.54) + (level(X, y) if level else 0)

    def f(x, y, o):
        X, z = x + X0, 256 - y
        if o is None:
            return None
        if y < COPE:
            return mix(o, (70, 76, 56), 0.65 * soft((vn(X, y, 6, 4, seed + 3, per) - 0.3) * 2))
        if BAND[0] + 2 <= y < BAND[0] + 16:
            v = y - BAND[0] - 2
            i, j = math.floor(X / 8), int(v // 7)
            gone = 0.7 * vn(8 * i + 4, 30 * j, 24, 60, seed + 5, per) + 0.3 * rnd(i, j, seed + 6)
            if gone > 0.66 and not _ink(o):
                return mul(bed(X, y, seed + 7, per), 0.6 if X % 8 < 1 or v % 7 < 1 else 0.9)
            c = mix(o, (104, 104, 86), 0.16 + 0.14 * vn(X, y, 32, 14, seed + 4, per))
            return mul(c, 0.7) if craze(X, y, seed + 8, per) and rnd(i, j, seed + 9) > 0.4 else c
        if y < SKIRT + 2:
            d = off(X, y)
            if d > 0:
                c = brick_under(X, y, seed + 11, per)
                if off(X - 0.8, y - 1.4) <= 0:                                        # in the thickness of the render over it
                    return mul(c, 0.42)
            else:
                stain = soft((cloud(X, y, 23, seed + 13, per) - 0.32) * 2)
                c = mix(o, (150, 140, 116), 0.30 + 0.30 * stain)
                black = 0.0
                for t, reach in ((COPE, 62), (BAND[1], 54)):
                    if y >= t:                                                         # where a joint of the ledge lets water by
                        n = vn(X, t, 3, 1, seed + 14, per)
                        wet = soft((vn(X, t, 39, 1, seed + 26, per) - 0.36) * 3)
                        black = max(black, (0.10 + 0.90 * wet) * soft((n - 0.30) * 2) * max(0, 1 - (y - t) / (reach * (0.3 + n) * (0.45 + 0.75 * wet))))
                c = mix(c, (74, 70, 60), 0.62 * black)
                if off(X, y + 1.0) > 0 or off(X + 0.8, y) > 0:
                    c = mix(c, (206, 198, 176), 0.5)                                     # its broken edge
            return mix(c, MOSS, 0.55 * soft((y - 182) / 34) * vn(X, y, 8, 8, seed + 17, per))
        c = oldpaint(X, y, o, seed + 19, 0.31 + 0.12 * soft((22 - z) / 20) + 0.14 * (vn(X, 0, 68, 1, seed + 27, per) - 0.45), mul(under_paint(X, y, seed + 21, per), 0.95), per, (104, 116, 92), 0.30)
        return mix(c, (68, 82, 46), 0.75 * soft((16 - z) / 16) * vn(X, y, 5, 5, seed + 23, per))
    p.paint(f)
    for pts in cracks:                                                                  # hair lines, one side of each lit
        for n, ((x1, y1), (x2, y2)) in enumerate(zip(pts, pts[1:])):
            t = 1.0 if n < 0.6 * len(pts) else 0.5
            if x2 - X0 > -4 and x1 - X0 < p.uw + 4 or x1 - X0 > -4 and x2 - X0 < p.uw + 4:
                p.line(x1 - X0 + 0.6, y1 + 0.5, x2 - X0 + 0.6, y2 + 0.5, (196, 188, 164), t * 0.6, 0.35)
                p.line(x1 - X0, y1, x2 - X0, y2, (58, 52, 44), t, 0.72)
    return p


def crack(X, y, deg, long, seed):
    """A crack of the render from (X, y) on toward deg (0 along the wall, 90 down): it keeps its way in short straight
    steps of its own, and throws a branch or two. A list of lines."""
    out, a, pts = [], math.radians(deg), [(X, y)]
    n = max(3, round(long / 6))
    for k in range(n):
        b = a + 1.5 * (rnd(k, 1, seed) - 0.5)
        d = 3.5 + 5 * rnd(k, 2, seed)
        X, y = X + d * math.cos(b), y + d * math.sin(b)
        if not COPE + 2 < y < SKIRT - 1 or BAND[0] - 1 < y < BAND[1] + 1:
            break
        pts.append((X, y))
        if long > 30 and 1 < k < n - 1 and rnd(k, 3, seed) < 0.24:
            out += crack(X, y, deg + (52 if rnd(k, 4, seed) < 0.5 else -52), long * 0.35, seed + 7 * k + 1)
    return [pts] + out


def _ink(c):
    return min(c) > 150                                                               # (a letter of the name band)


def lane_wall(now):
    def make(out):
        p = Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y))
        return age_lane(p, 0) if now else p                                    # (NOW only slivers wear it: the walls are `lane_now`'s)
    return make


def sash(p, x1, y1, x2, y2, cols, rows, lit, now, seed, vent=None):
    """A steel window in the render: a cream surround, the reveal's shade, green glazing bars, a hopper that opens; lit: the
    works' light behind it; NOW panes out, the bars bare and rusted."""
    p.paint(lambda x, y, o: mul(CREAM if not now else (168, 158, 132), 1.10 if y < y1 - 2.5 or x < x1 - 2.5 else 0.78 if x > x2 + 2.4 else 1.0), (x1 - 3, y1 - 3, x2 + 3, y2))
    gw, gh = (x2 - x1 - 3) / cols, (y2 - y1 - 3) / rows
    bar = (GREEN if not now else RUST)

    def f(x, y, o):
        if x < x1 + 2 or y < y1 + 2:                                                  # the reveal, in shade
            return mul(CREAM if not now else (150, 138, 112), 0.36 if y < y1 + 2 else 0.46)
        u, v = x - x1 - 2, y - y1 - 2
        i, j = min(cols - 1, int(u / gw)), min(rows - 1, int(v / gh))
        a, b = u - i * gw, v - j * gh
        edge = min(u, v, x2 - x - 0.5, y2 - y - 0.5)
        vb = vent and vent[0] <= i < vent[2] and vent[1] <= j < vent[3] and min(u - vent[0] * gw, v - vent[1] * gh, vent[2] * gw - u, vent[3] * gh - v) < 1.3
        if edge < 1 or a < 0.7 or b < 0.7 or vb:
            c = mul(bar, (1.75 if a < 0.4 or b < 0.4 else 1.1) if not vb else 1.45)
            if now:
                c = mix(c, (96, 104, 76), 0.6) if vn(x, y, 3, 3, seed) > 0.62 else mul(c, 0.85 + 0.3 * vn(x, y, 1, 1, seed + 1))
            return mul(c, 0.75 if lit else 1)
        n = rnd(i, j, seed)
        if now:
            r = rnd(i, j, seed + 2)
            cx, cy = gw * (0.3 + 0.4 * n), gh * (0.3 + 0.4 * r)
            ang = math.atan2(b - cy, a - cx)
            star = math.hypot(a - cx, b - cy) / (1.3 + 5.5 * r * r + 1.6 * math.sin(3 * ang + 9 * n) * r)
            dark = mul(DARK, 0.7 + 0.5 * vn(x, y, 5, 5, seed + 3))
            if n < 0.30:                                                             # clean out, a tooth of glass at its foot
                return (118, 126, 116) if b > gh - 1.6 + 1.2 * math.sin(a * 2.2) and r > 0.4 else dark
            if n < 0.62:
                return dark if star < 1 else mix((150, 158, 146), (84, 90, 80), soft((star - 1) * 5))
            c = mul((94, 98, 84), 0.7 + 0.5 * vn(x, y, 6, 6, seed + 4))                 # blind with dirt
            return mix(c, (138, 144, 128), 0.4) if abs(a + b - gw) < 0.5 else c
        if lit:
            k = 1.02 - 0.22 * soft((y - y1) / (y2 - y1)) - 0.05 * n
            c = mix(mul(GLOW, k), (236, 226, 188), 0.25 * soft((y1 + 14 - y) / 12))
            m, foot = (x - x1) / (x2 - x1), y2 - y                                       # the shop inside, through ribbed glass:
            lx = 0.3 + 0.4 * rnd(seed, 1, 5)
            if abs(m - lx) < 0.012 and y - y1 < 9 or y - y1 < 13 and y - y1 > 8 and abs(m - lx) * 44 < (y - y1 - 7.5) * 1.1:
                return mul(c, 0.55)                                                    # a lamp's shade on its flex
            if foot < 9 and y2 - y1 > 45 or foot < 6:                                       # the bench, what stands on it
                return mul(c, 0.50)
            q = int(m * 7)
            tall = (4 + 15 * rnd(q, 3, seed)) if y2 - y1 > 45 and rnd(q, 2, seed) > 0.35 else 0
            if foot < 9 + tall and 0.12 < m * 7 - q < 0.45 + 0.5 * rnd(q, 4, seed):
                return mul(c, 0.60)
            return c
        c = mul((46, 56, 70), 0.75 + 0.45 * n)
        d = (a + b * 0.8) - gw * 0.9
        return mix(c, (128, 146, 166), 0.42) if abs(d) < 0.8 else c
    p.paint(f, (x1, y1, x2, y2))
    p.bevel(x1 - 5, y2, x2 + 5, y2 + 3.5, mul(CONCRETE, 1.05 if not now else 0.8), 1.3, 0.55)
    p.shadow(x1 - 5, y2 + 3.5, x2 + 6, y2 + 7, 0.45)
    if now:
        streak(p, x1 - 2, y2 + 3.5, x2 + 2, 40, seed + 8, 0.8)
        p.paint(lambda x, y, o: mix(o, (66, 60, 50), 0.5 * vn(x, y, 3, 2, seed + 9)), (x1 - 5, y2, x2 + 5, y2 + 3.5))


GROUND, FIRST = (134, 192), (42, 80)                  # the two storeys' windows, top and sill


def _windows(p, c, lit, now, seed):
    sash(p, c - 22, GROUND[0], c + 22, GROUND[1], 4, 5, lit[0], now, seed, (1, 1, 3, 3))
    sash(p, c - 22, FIRST[0], c + 22, FIRST[1], 4, 3, lit[1], now, seed + 20, (1, 0, 3, 2))


def lane_piece(phase, lit=(0, 0), seed=220):
    """64 of the wall THEN: a tall steel window under a low one."""
    def make(out):
        p = Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y, phase))
        _windows(p, 32, lit, False, seed)
        return p
    return make


NAME_LIT = ((1, 0), (1, 1), (0, 0), (1, 0))


def _name(p, x):
    s = "DEPOT WORKS"
    letters(p, s, x + (256 - wide(s, 2)) / 2, BAND[0] + 2, lambda x, y, o: mul((238, 230, 204), 1.0 if y % 7 > 0.5 and x % 8 > 0.5 else 0.8), 2.0)


def lane_name(out):
    """256 of the north wall THEN: the works' four bays of windows with the depot's name in the tiles of the band over them."""
    p = Pic(256, 256).paint(lambda x, y, o: lane_rgb(x, y))
    _name(p, 0)
    for k, lit in enumerate(NAME_LIT):
        _windows(p, 32 + 64 * k, lit, False, 230 + 3 * k)
    return p


def loading_door(out):
    return _loading(Pic(80, 256).paint(lambda x, y, o: lane_rgb(x, y, 0)), False)


def _loading(p, now):
    """The loading door on the first floor, 80 by 256 (its foot 104 over the ground): two steel leaves painted bus red under
    a concrete hood, a white line across them, its iron sill."""
    x1, x2, top, foot = 13, 67, 66, 146
    p.shadow(x1 - 7, top - 5, x2 + 9, top + 3, 0.5)
    p.bevel(x1 - 8, top - 11, x2 + 8, top - 5, mul(CONCRETE, 1.1 if not now else 0.85), 1.25, 0.5)
    p.bevel(x1 - 3, top - 5, x2 + 3, foot, mul(GREEN, 0.9) if not now else mix(GREEN, RUST, 0.55), 1.5, 0.5)

    def leaf(x, y, o):
        u = (x - x1) % 27
        v = y - top
        if u < 0.6 and x > x1 + 1:
            return DARK
        c = RED
        if v < 0.6 or u < 1.2:
            c = mul(c, 1.45)
        elif u > 26.4 or v > foot - top - 0.6:
            c = mul(c, 0.5)
        panel = 4 < u < 23 and (4 < v < 36 or 41 < v < 74)
        if panel:
            e = min(u - 4, 23 - u, *( (v - 4, 36 - v) if v < 38 else (v - 41, 74 - v)))
            lit = (v - 4 if v < 38 else v - 41) < 0.8 or u - 4 < 0.8
            c = mul(c, (0.55 if lit else 1.3) if e < 0.8 else 0.90 + 0.08 * vn(x, y, 7, 20, 273))
        if 44 < v < 48 and not now or 44 < v < 48 and vn(x, y, 3, 2, 274) < 0.5:
            c = mix(c, WHITE, 0.8)
        if now:
            k = flake(x % 64, y, 275 + int(x > 40), 0.46)
            if k >= 2:
                return mul(mix(RUST, (84, 50, 34), vn(x, y, 3, 3, 277)), 0.5 if k == 2 else 0.8 + 0.4 * vn(x, y, 1.5, 1.5, 278))
            c = mix(c, (150, 110, 92), 0.42 if k == 0 else 0.7)
            if x < 40 and v > 74 - 9 * vn(x, 0, 6, 1, 279):                            # its foot rusted through
                return DARK
        return c
    p.paint(leaf, (x1, top, x2, foot))
    iron = STEEL if not now else RUST
    for v in (12, 62):
        for a, b in ((x1, x1 + 9), (x2 - 9, x2)):
            p.bevel(a, top + v, b, top + v + 3, iron, 1.5, 0.5)
    p.bevel(36, top + 36, 44, top + 39, iron, 1.7, 0.5)
    for a in (x1 + 20, x1 + 33):
        p.bevel(a, top + 46, a + 1.5, top + 56, iron, 1.7, 0.6)
    p.bevel(x1 - 6, foot, x2 + 6, foot + 5, iron, 1.5, 0.45)
    p.paint(lambda x, y, o: hazard(x, y, now, 281, 4), (x1 - 6, foot + 1, x2 + 6, foot + 4))
    p.shadow(x1 - 6, foot + 5, x2 + 8, foot + 10)
    if now:
        streak(p, x1 - 5, foot + 5, x2 + 5, 62, 283, 0.85)
    return p


def _plate(p, now, lines, ground=BLUE, ink=WHITE, y=146, dot=1.0, seed=221):
    w = max(wide(s, dot) for s in lines) + 11
    enamel(p, round(64 - w) / 2, y, lines, ground, ink, dot, w, now=now, seed=seed)


def plate_piece(phase, *plate):
    def make(out):
        p = Pic(64, 256).paint(lambda x, yy, o: lane_rgb(x, yy, phase))
        _plate(p, False, *plate)
        return p
    return make


def _birch(p):
    """A birch seeded in the coping 34 from the picture's left: a stem, twigs, leaves."""
    for k in range(7):                                                                  # the birch: a stem, twigs, leaves
        a = -1.57 + 0.34 * (k - 3) + 0.2 * rnd(k, 0, 293)
        x, y = 34.0, 9.0
        for n in range(9 + int(5 * rnd(k, 1, 293))):
            nx, ny = x + 2.0 * math.cos(a), y - 1.1 * math.sin(a) * (-0.9) + 0.45 * n
            p.line(x, y, nx, ny, (150, 144, 128) if n < 3 else (92, 76, 58), max(0.5, 1.5 - 0.13 * n))
            if n > 2:
                for q in range(3):
                    p.disc(nx + 5 * (rnd(k * 9 + q, n, 295) - 0.5), ny + 4 * (rnd(k * 9 + q, n, 297) - 0.5), 0.9 + 0.7 * rnd(k, n + q, 298),
                           mul(mix((92, 116, 48), (170, 156, 66), rnd(k + q, n, 299)), 0.75 + 0.4 * rnd(q, n + k, 300)))
            x, y = nx, ny
            a += 0.5 * (rnd(k, n, 301) - 0.5)


# The lane's walls NOW, each one picture from end to end (the rails' 96 a picture of their own), so that no crack, run or
# patch comes twice. X runs along a wall as one faces it: the north wall's x, the west wall's y, the south wall's SOUTH - x.
SOUTH = 6144
_WEAR = {"n": 1211, "s": 2311, "w": 3411}
_BREACH = (SOUTH - 2048, SOUTH - 1728)                     # the south wall's gap


def _shaken(X, y):
    """What fell at the breach shook the render off beside it, on the west side nearly to the parapet."""
    a, b = _BREACH[0] - X, X - _BREACH[1]
    return 0.42 * soft((78 - b) / 50) * soft((y - 12) / 50) if b >= 0 else 0.30 * soft((44 - a) / 34) * soft((y - 40) / 60)


# (from a window's corner, a door's, the breach's edge; X, y, which way, how long)
CRACKS = {
    "n": [(1526, 134, -62, 14), (1454, 60, 74, 70), (1610, 194, 128, 26), (1654, 80, 12, 50), (1660, 199, 40, 20), (1790, 192, 60, 24), (1962, 124, 82, 82), (1978, 30, 50, 34),
          (2050, 152, 36, 60), (2134, 42, -40, 26), (2200, 194, 150, 30), (1546, 160, 24, 40)],
    "s": [(_BREACH[1] + 60, 60, 20, 60), (_BREACH[1] + 74, 150, 34, 54), (4582, 40, 62, 60), (4530, 194, 60, 30), (4640, 194, 118, 28), (4680, 128, 96, 60),
          (_BREACH[0] - 6, 60, 168, 60), (_BREACH[0] - 4, 170, 200, 44), (3990, 192, 60, 30), (3930, 30, 100, 40)],
    "w": [(2216, 40, 60, 60), (2296, 132, -20, 50), (2318, 196, 140, 26), (2330, 24, 66, 72), (2436, 120, 100, 80), (2560, 30, 80, 60), (2580, 150, 110, 40)],
}


def _wall_now(p, wall, X0, level=None):
    seed = _WEAR[wall]
    level = _shaken if wall == "s" else level
    return age_lane(p, X0, seed, level, [c for n, at in enumerate(CRACKS[wall]) for c in crack(*at, seed + 100 * n)])


def _inset(p, x, w, draw):
    """A piece of the wall drawn as a picture of its own width and laid back."""
    q = Pic(w, 256)
    for j in range(q.h):
        q.px[j * q.w:(j + 1) * q.w] = p.px[j * p.w + x * K:j * p.w + (x + w) * K]
    draw(q)
    for j in range(q.h):
        p.px[j * p.w + x * K:j * p.w + (x + w) * K] = q.px[j * q.w:(j + 1) * q.w]


def lane_now(wall, X0, w, *things):
    """A wall NOW from X0 on, w long. things: (X, width, what draws it there)."""
    def make(out):
        p = Pic(w, 256).paint(lambda x, y, o: lane_rgb(x, y, X0, LONG))
        if wall == "n":
            _name(p, 1664 - X0)
        _wall_now(p, wall, X0)
        for X, ww, draw in things:
            _inset(p, X - X0, ww, draw)
        return p
    return make


def _win(seed):
    return lambda q: _windows(q, 32, (0, 0), True, seed)


def broken_end(out):
    """The wall's thickness at the breach, 16: its brick torn through, the render's edge at both faces, soot and moss."""
    def f(x, y, o):
        e = min(x, 16 - x)
        c = brick_under(x + 3 * math.floor(y / 6), y, 341)
        j, i = math.floor(y / 6), math.floor((x + 5.3 * (math.floor(y / 6) % 2)) / 10.67)
        n = rnd(i, j, 343)
        c = mul(c, 0.42 if n < 0.24 else 0.72 + 0.5 * n)                        # some torn out deeper, some stand out
        if y % 6 > 5.4 and n > 0.6:
            c = mul(c, 0.5)
        if e < 1.2 + 0.8 * vn(0 if x < 8 else 9, y, 1, 3, 345):
            c = mul((168, 158, 134), 0.65 + 0.3 * vn(x, y, 2, 3, 346)) if y < SKIRT else mul(GREEN, 0.7)
        if y < COPE:
            c = mul(CONCRETE, 0.6 + 0.3 * vn(x, y, 3, 3, 347))
        return mix(c, MOSS, 0.6 * soft((y - 200) / 50) * vn(x, y, 4, 6, 348))
    return Pic(16, 256).paint(f)


# --- the walls inside the breach NOW (2026-12-26): the fitters' shop's own pale brick (AJQB as THEN), forty years on. Each a
# picture as long as its wall; X along the wall, its bricks where AJQB's are by their place in the world. (name: how long, the
# rows it shows of the wall's 256 from the sky down, the place of its left edge, its seed, [(the board's picture, X, rows down)])
OLD_ROOF = 96                                         # the shop's ceiling THEN was so far under the wall's top
_SHOP = {
    "AJ282LIE": (336, (0, 256), -3216, 4111, ()),                               # east
    "AJ282LIW": (336, (0, 256), 2880, 4211, (("AJ28DTO", 128, 0),)),            # west, the tool board
    "AJ282LIN": (128, (0, 256), 1600, 4311, ()),                                # north, west of the breach
    "AJ282LIO": (128, (0, 256), 2048, 4311, ()),                                # ... and east of it
    "AJ282LIS": (576, (96, 256), -2176, 4411, (("AJ28DJN", 352, 96),)),         # south, under the roof: the job board
    "AJ282LIU": (576, (0, 96), -2176, 4511, ()),                                # the wall over the roof's broken edge
    "AJ282LIF": (320, (248, 256), -2048, 4611, ()),                             # the breach's foot, 8 high
    "AJ282LHW": (384, (0, 256), -3616, 4711, ()),                               # not the shop's: the halt's wall, halt_wall()
}


def _steps(X, y, n, way, seed):
    """A crack that goes down through the joints: a course down, half a brick on, now and then two. A list of points."""
    pts = [(X, y)]
    for k in range(n):
        y += 8
        pts.append((X, y))
        X += way * (8 if rnd(k, 1, seed) < 0.7 else -8 if rnd(k, 2, seed) < 0.4 else 0)
        pts.append((X, y))
    return pts


def shop_wall(name, whole=False):
    """`whole`: a wall that stands and is in use still (halt_wall): no brick is out of it, few faces are off, and no roof
    ever lay against it."""
    long, (r1, r2), X0, seed, boards_on = _SHOP[name]
    per = LONG
    blown = (0.022, 0.05) if whole else (0.055, 0.10)
    weather, soot, tone = ((0.34, 0.40), 0.74, 0.90) if whole else ((0.22, 0.34), 0.60, 1.0)      # (no brick out: older by its stain)

    def make(out):
        tile = from_png(out["textures/AJQB.png"])

        def brick(X, y):
            j = math.floor(y / 8)
            return math.floor((X - (8 if j % 2 else 0)) / 16), j

        def gone(i, j):
            return not whole and rnd(i, j, seed) < 0.010 + (0.34 if j == 0 else 0.07 if j == 1 else 0.05 if j == OLD_ROOF // 8 else 0)

        def f(x, y, o):
            X, y = x + X0, y + r1
            i, j = brick(X, y)
            u, v = X - 16 * i - (8 if j % 2 else 0), y - 8 * j
            c = tile.px[int(y % 64 * K) * tile.w + int(X % 64 * K)][:3]
            joint = u > 15 or v > 7
            stain = soft((cloud(X, y, 41, seed + 1, per) - 0.30) * 1.9)
            c = mix(c, (150, 142, 120), weather[0] + weather[1] * stain)                              # forty years of weather
            if not joint:
                c = mul(c, 0.93 + 0.13 * rnd(i, j, seed + 2))
                if gone(i, j):                                                            # a brick fallen out
                    deep = 0.34 + 0.12 * vn(X, y, 3, 2, seed + 3, per)
                    c = mul((150, 140, 122), deep * (0.55 if v < 1.5 or u < 1 else 1.5 if v > 6.3 else 1))
                elif rnd(i, j, seed + 4) < blown[0] + blown[1] * (z_low := soft((60 - (256 - y)) / 50)):       # its face blown off
                    n = vn(X, y, 3, 2, seed + 5, per)
                    if n > 0.30 - 0.15 * z_low:
                        c = mul(mix(c, (176, 160, 128), 0.5), 0.70 + 0.25 * n)
            elif vn(X, y, 26, 18, seed + 6, per) > 0.60:                                  # the joints washed out
                c = mul(c, 0.72)
            wet, n = soft((vn(X, 0, 37, 1, seed + 7, per) - 0.38) * 3), vn(X, 0, 3.2, 1, seed + 8, per)
            black = (0.15 + 0.85 * wet) * soft((n - 0.30) * 2) * max(0.0, 1 - y / (150 * (0.3 + n) * (0.4 + 0.8 * wet)))
            c = mix(c, (78, 74, 64), soot * black)                                        # run down from the open top
            if not whole and name not in ("AJ282LIS", "AJ282LIF"):                        # where the roof lay against it: its tar
                e = y - OLD_ROOF - 2.5 * (vn(X, 0, 11, 1, seed + 9, per) - 0.5)
                t = vn(X, y, 9, 4, seed + 10, per) - 0.44
                if -4 < e < 1.5 and t > 0:
                    c = mix(c, (66, 61, 55), min(0.55, 3.2 * t))
                elif 1.5 <= e < 26:
                    c = mix(c, (96, 88, 72), 0.34 * (1 - e / 26) * vn(X, 1, 5, 1, seed + 11, per))
            z = 256 - y                                                                   # over the ground
            tide = 34 + 16 * vn(X, 0, 29, 1, seed + 12, per)
            if z < tide:
                c = mix(c, (92, 98, 74), 0.20 + 0.42 * soft((tide - z) / tide) * (0.5 + 0.7 * vn(X, y, 8, 6, seed + 13, per)))
            elif z < tide + 4:
                c = mix(c, (214, 210, 196), 0.45 * vn(X, y, 4, 2, seed + 14, per))        # the salt the damp left
            if y < 14:
                c = mix(c, MOSS, 0.75 * soft((14 - y) / 12) * soft((vn(X, y, 7, 4, seed + 15, per) - 0.25) * 2))
            return mul(c, tone) if whole else c
        p = Pic(long, r2 - r1).paint(f)
        for k in range(max(1, long // 110)) if r2 - r1 > 90 and not whole else ():   # cracks, down through the joints
            i, j = brick(X0 + long * (k + 0.3 + 0.4 * rnd(k, 1, seed + 20)) / max(1, long // 110), 8 * (1 + int(9 * rnd(k, 2, seed + 20))))
            pts = _steps(16 * i + (8 if j % 2 else 0) - 0.5 - X0, 8 * j - 0.5 - (r1 if j * 8 >= r1 else 0), 5 + int(8 * rnd(k, 3, seed + 20)),
                         1 if rnd(k, 4, seed + 20) < 0.5 else -1, seed + 30 + k)
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                p.line(x1 + 0.5, y1 + 0.5, x2 + 0.5, y2 + 0.5, (206, 200, 180), 0.5, 0.35)
                p.line(x1, y1, x2, y2, (54, 50, 44), 0.9, 0.80)
        for pic, x, rows in boards_on:                                                    # its board, as it hung THEN, and the rust from it
            b = from_png(out[f"textures/{pic}.png"])
            h = b.uh
            y1, y2 = h - 124, h - 50                                                      # (gfx_return_depot.board_on_brick)
            q = Pic(118, y2 - y1)
            for jj in range(q.h):
                at = (jj + y1 * K) * b.w + 6 * K
                q.px[jj * q.w:(jj + 1) * q.w] = b.px[at:at + q.w]
            down = rows + y1 - r1
            p.paint(lambda x, y, o: mix(o, (96, 72, 48), 0.55 * runs(x, y - down - 72, seed + 40, per, 3.0, 44)), (x + 6, down + 72, x + 122, r2 - r1))
            p.stamp(q, x + 6, down)
        return p
    return make


def halt_wall(out):
    """The halt's wall at the lane's east end NOW (2026-12-28), 384 long, its left end the lane's north wall: the same brick
    as old, but whole, and the rust under the iron that hangs on it, each run from where the thing is (map_return_depot: the
    clock CLOCK_Y, the winder and the switch under it, the lines' plates over their mouths, LINES; the things themselves
    are night.zs's sprites). The lantern's bracket is in the picture (LANTERN: THEN the lantern hangs there)."""
    p = shop_wall("AJ282LHW", whole=True)(out)
    north = 2592                                                                          # (BACK's; x here = north - y)
    clock, winder, switch, lamp = north - 2448, north - 2432, north - 2464, north - 2400

    def rust(x, y, half, length, seed, k):
        """Rust run down from under a thing `half` wide each way of x: thickest under its middle, thin toward its sides."""
        def f(u, v, o):
            n = 0.6 * vn(u, 0, 1.8, 1, seed, 64) + 0.4 * vn(u, 0, 5.5, 1, seed + 1, 64)
            side = soft((1 - abs(u - x) / half) * 2.2)
            down = max(0.0, 1 - (v - y) / (length * (0.30 + 0.9 * n)))
            return mix(o, RUST, k * side * soft((n - 0.22) * 2.2) * down * (0.8 + 0.3 * vn(u, v, 3, 7, seed + 2, 64)))
        p.paint(f, (x - half, y, x + half, min(p.uh, y + length)))
    rust(clock, 154, 15, 84, 4731, 0.72)                                                  # (they begin behind the thing)
    for x, seed in ((winder, 4732), (switch, 4735)):
        rust(x, 212, 11, 44, seed, 0.75)
    for y in (2256, 2352, 2544):                                                          # a plate's ends: down to the lintel, and down the pier
        for s in (-1, 1):
            rust(north - y + 24 * s, 150, 5, 24, 4740 + y + s, 0.8)
            rust(north - y + 30 * s, 146, 5, 84, 4741 + y + s, 0.6)
    iron = (92, 56, 36)
    p.shadow(lamp - 9, 68, lamp + 11, 73, 0.4)
    rust(lamp, 69, 13, 62, 4751, 0.6)
    rust(lamp, 77, 4, 110, 4755, 0.9)
    p.bevel(lamp - 2, 68, lamp + 2, 79, iron, 1.4, 0.5)                                   # the back plate, the arm, the hook left of it
    p.bevel(lamp - 10, 66, lamp + 10, 70, mul(iron, 1.1), 1.5, 0.45)
    for a, b in ((-8, 71), (8, 71)):
        p.rect(lamp + a - 0.5, 70, lamp + a + 0.5, b + 1.5, mul(iron, 0.7))
    for b in (71, 76):
        p.rect(lamp - 0.5, b, lamp + 0.5, b + 1, mul(iron, 1.7))
    return p


_SX1, _SY1, _SX2, _SY2, _TOP = 1600, 1856, 2176, 2192, 32          # map_return_depot's SHOP; BL + SKY_H
INNER = [((_SX2, _SY2), (_SX2, _SY1), "AJ282LIE", "mid", _TOP), ((_SX1, _SY1), (_SX1, _SY2), "AJ282LIW", "mid", _TOP),
         ((_SX1, _SY2), (1728, _SY2), "AJ282LIN", "mid", _TOP), ((2048, _SY2), (_SX2, _SY2), "AJ282LIO", "mid", _TOP),
         ((_SX2, _SY1), (_SX1, _SY1), "AJ282LIS", "mid", _TOP - OLD_ROOF), ((_SX2, 2032), (_SX1, 2032), "AJ282LIU", "top", _TOP),
         ((2048, 2208), (1728, 2208), "AJ282LIF", "bottom", -216), ((1728, _SY2), (2048, _SY2), "AJ282LIF", "bottom", -216)]


def rails(now):
    """The hoist's guide rails up this wall, 96 wide (rails at x 0..8 and 56..64, the platform between them)."""
    def make(out):
        p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 2448, LONG) if now else lane_rgb(x, y, 16))
        iron = RUST if now else mul(GREEN, 1.05)
        if now:
            _wall_now(p, "w", 2448, lambda X, y: -0.6 * soft((26 - abs(X - 2480)) / 9) * soft((19 - abs(y - 192)) / 8))   # (it held under the plate)
            streak(p, 0, 168, 72, 88, 303, 0.7)
        p.paint(lambda x, y, o: mul(hazard(x, y, now, 304), 1.2 if y < 162.6 else 0.65 if y > 168.4 else 1), (8, 162, 56, 169))
        if now:
            for x in (18, 45):                                                          # where the plate was
                for y in (184, 197):
                    p.rect(x, y, x + 1, y + 1, (26, 22, 20))
            p.paint(lambda x, y, o: mul(o, 1.18), (15, 181, 49, 203))
        else:
            enamel(p, 12, 178, ("GOODS", "HOIST"), dot=1.0, w=40)
        for x in (0, 56):
            def f(u, v, o, x=x):
                t = u - x
                k = 1.7 if t < 1 else 0.45 if 3 < t < 5 else 0.7 if t > 7.2 else 1.05
                c = mul(iron, k * (0.85 + 0.3 * vn(u, v, 2, 6, 305)))
                if now and vn(u, v, 3, 9, 306) > 0.66:
                    c = mix(c, GREEN, 0.5)
                return mul(c, 0.55) if v % 24 < 1 else c
            p.shadow(x + 6, 150, x + 11, 256, 0.5)
            p.paint(f, (x, 148, x + 8, 256))
            for y in range(158, 256, 24):
                p.bevel(x - 2, y, x + 10, y + 3, mul(iron, 0.95), 1.5, 0.5)
        return p
    return make


def shop_door(out):
    """The shop's locked door in this wall, 96 by 256: the level's own steel leaf (AJBO0096, its lowest 96) in a green
    frame under a concrete hood, FITTERS over it."""
    leaf = from_png(out["textures/AJBO0096.png"])
    p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 32))
    for j in range(96 * 2):
        for i in range(p.w):
            p.px[(320 + j) * p.w + i] = leaf.px[(leaf.h - 96 * 2 + j) * leaf.w + i]
    p.bevel(0, 156, 96, 160, GREEN, 1.6, 0.5)
    p.bevel(0, 149, 96, 156, mul(CONCRETE, 1.08), 1.25, 0.5)
    p.shadow(0, 160, 96, 163, 0.5)
    enamel(p, 22, 128, ("FITTERS",), dot=1.0, w=52, h=15)
    return p


def pipe_side(now):
    """A cast-iron downpipe, 4 across, its joints and ears: painted green; NOW rusted, a rag of the paint left."""
    def make(out):
        def f(x, y, o):
            c = GREEN
            if now:
                c = mul(RUST, 0.75 + 0.5 * vn(x, y, 1.5, 5, 311)) if vn(x, y, 2, 9, 312) < 0.62 else mix(GREEN, (110, 112, 84), 0.4)
            c = mul(c, 1.25 * round_bar(x % 4, 4) * (0.94 + 0.12 * vn(x, y, 1, 6, 313)))
            j = y % 56
            return mul(c, 1.45 if j < 1 else 0.5 if 5 < j < 6 else 1.15) if j < 6 else c
        return Pic(8, 256).paint(f)
    return make


def hopper_side(now):
    def make(out):
        def f(x, y, o):
            c = GREEN if not now or vn(x, y, 3, 3, 315) > 0.66 else RUST
            c = mul(c, (1.7 if y < 1 else 0.5 if 3 < y < 3.8 else 1.45 if y < 3 else 1.2 - 0.05 * y) * (0.9 + 0.2 * vn(x, y, 2, 2, 316)))
            return mul(RED if not now else c, 1.25) if (x - 6) ** 2 + (y - 7.5) ** 2 < 2.4 else c
        return Pic(16, 14).paint(f)
    return make


def beam_side(now):
    """The hoist's beam, a rolled joist 8 deep, painted yellow."""
    def make(out):
        def f(x, y, o):
            c = YELLOW if not now or vn(x, y, 4, 3, 317) > 0.60 else RUST
            k = 1.35 if y < 0.5 else 0.45 if 1.5 < y < 2.2 else 1.2 if 6.5 < y < 7 else 0.7 if y > 7.4 else 0.95 if y < 1.5 or y > 6.5 else 0.72
            return mul(c, k * (0.9 + 0.2 * vn(x, y, 3, 2, 318)))
        return Pic(64, 8).paint(f)
    return make


def pulley(now):
    """The block under the beam's end with its rope and hook: 16 wide, 72 high, masked."""
    def make(out):
        p = Pic(16, 72)
        iron = RUST if now else STEEL
        p.bevel(6.5, 0, 9.5, 5, iron)
        p.disc(8, 9, 6, lambda x, y, o, d: mul(RED if not now and d <= 0.9 else iron, 1.5 if d > 0.9 else 0.5 if d > 0.72 else (1.15 if (math.atan2(y - 9, x - 8) * 3 / math.pi) % 1 < 0.3 or d < 0.25 else 0.35)))
        rope = (176, 152, 106) if not now else (118, 104, 80)
        end = 58 if not now else 33
        for x in (2, 13):
            stop = end if x == 13 else (24 if not now else 17)
            p.paint(lambda u, v, o: mul(rope, 0.7 + 0.5 * (((u - v * 0.7) % 2) < 1)) if v < stop - 3 * rnd(int(u * 2), 0, 319) * now else None, (x, 9, x + 1.5, stop))
        if not now:
            p.disc(13.5, 60, 2.6, lambda x, y, o, d: mul(RED, 1.4 if x + y < 72.5 else 0.8))      # the ball over the hook
            for a in range(0, 27):
                t = a / 26 * 4.4 - 0.6
                p.disc(12.4 + 2.6 * math.cos(t), 67 + 2.6 * math.sin(t), 0.7, mul(iron, 1.6))
            p.rect(13.4, 62, 14.4, 66, mul(iron, 1.4))
        return p
    return make


def weed_ground(out):
    """The lane's own paving NOW: silt in its hollows, its joints opened and grown."""
    base = from_png(out["textures/AJQAS.png"])
    w = base.uw
    q = Pic(64, 64)
    for j in range(q.h):
        for i in range(q.w):
            q.px[j * q.w + i] = base.px[(j % base.h) * base.w + i % base.w]

    def crack(x, y):
        """How far the paving's nearest crack is: two that wander across it both ways."""
        a = abs(y - 21 - 5 * math.sin(x * math.pi / 32) - 3 * math.sin(x * math.pi / 8 + 1) * 0.6)
        b = abs(x - 40 - 4 * math.sin(y * math.pi / 32 + 2) - 2 * math.sin(y * math.pi / 8))
        return min(a, b, 64 - b)

    def f(x, y, o):
        c = mix(o, (112, 104, 86), 0.40 * soft((cloud2(x, y, 20, 321) - 0.35) * 2.5))
        d = crack(x, y)
        if d < 0.7:
            return mul((40, 38, 32), 0.8 + 0.4 * rnd(x * K, y * K, 322))
        return mix(c, (70, 78, 52), 0.55 * soft((3.0 - d) / 3) * vn2(x, y, 8, 323))
    q.paint(f)

    def along(k):
        t = 64 * rnd(k, 8, 324)
        if rnd(k, 9, 324) < 0.55:
            return (t, 21 + 5 * math.sin(t * math.pi / 32) + 1.8 * math.sin(t * math.pi / 8 + 1) + 2 * (rnd(k, 10, 324) - 0.5))
        return (40 + 4 * math.sin(t * math.pi / 32 + 2) + 2 * math.sin(t * math.pi / 8) + 2 * (rnd(k, 10, 324) - 0.5), t)
    tufts(q, 70, 325, along, (78, 90, 54))
    return q


def crumbs(seed, brick=0.1):
    """What has come off the wall over it, lying at its foot: render with its paint on, tile, a brick. A flat."""
    def make(out):
        p = Pic(64, 64).paint(lambda x, y, o: mul((138, 128, 108), 0.62 + 0.55 * cloud2(x, y, 8, seed)))
        spoil(p, 70, seed + 1, 0.8, rows=False)
        tufts(p, 40, seed + 2)
        return p
    return make


def crumb_side(out):
    p = Pic(64, 8).paint(lambda x, y, o: mul((120, 110, 92), (0.55 + 0.6 * vn(x, y, 4, 3, 331)) * (1.25 if y < 0.7 else 1)))
    return spoil(p, 16, 332, 0.8)


def fallen_pipe(out):
    return Pic(64, 4).paint(lambda x, y, o: mul(RUST if vn(x, y, 7, 3, 335) < 0.62 else mix(GREEN, (110, 112, 84), 0.4),
                                                 round_bar(y, 4) * (0.85 + 0.3 * vn(x, y, 6, 1, 336)) * (0.55 if x % 28 < 1 else 1.25 if x % 28 < 4 else 1)))


def _pipe(x, now, wall):
    """A downpipe with its hopper head by the north or the south wall, x its left side."""
    s = "N" if now else "T"
    a, b, h1, h2 = (2588, 2592, 2584, 2592) if wall == "n" else (2208, 2212, 2208, 2216)
    top = "AJ282RSF" if now else "AJ282CJF"
    return [((x - 3, h1, x + 7, h2), (232, 246), "AJ282LH" + s, top), ((x, a, x + 4, b), (0, 240), "AJ282LP" + s, top)]


def _beam(now):
    return [((2021, 2552, 2027, 2592), (204, 212), "AJ282LB" + ("N" if now else "T"), "AJ282RSF" if now else "AJ282STL")]


def _crumbs(x1, x2, wall, h=5):
    """A low heap along the wall's foot: two levels, the lower one wider."""
    y = (lambda d: (2592 - d, 2592)) if wall == "n" else (lambda d: (2208, 2208 + d))
    out = []
    for a, b, d, z in ((x1, x2, 13, h * 0.4), (x1 + 7, x2 - 5, 9, h * 0.7), (x1 + 15, x2 - 16, 5, h)):
        if a < b:
            p, q = y(d)
            out.append(((a, p, b, q), round(z), "AJ282LCS", "AJ282LCR"))
    return out


LANE = {
    THEN: dict(wall="AJ282LWT", ground="AJQAS", rails="AJ282LRL", shopdoor="AJ282LSD",
               north=[(1472, 1536, "AJ282LWA"), (1600, 1664, "AJ282LWB"), (1664, 1920, "AJ282LNM"), (1984, 2064, "AJ282LDO"), (2064, 2128, "AJ282LPA"),
                      (2144, 2208, "AJ282LWE")],
               south=[(1472, 1536, "AJ282LWB"), (1600, 1664, "AJ282LWA"), (1728, 1792, "AJ282LPD"), (1984, 2048, "AJ282LWC"), (2112, 2176, "AJ282LWA")],
               west=[(2240, 2304, "AJ282LWC")],
               bodies=_pipe(1566, False, "n") + _pipe(1968, False, "n") + _pipe(1566, False, "s") + _pipe(2078, False, "s") + _beam(False),
               planes=[((2016, 2560, 2032, 2561), "s", "AJ282LPU", 134)]),
    NOW: dict(wall="AJ282LWN", ground="AJ282LGR", rails="AJ282LRN",
              north=[(1440, 2240, "AJ282LNN")], south=[(1440, 1728, "AJ282LSN"), (2048, 2240, "AJ282LSO")],
              west=[(2208, 2448, "AJ282LVN"), (2544, 2592, "AJ282LVO")], halt="AJ282LHW", broken="AJ282LBE", inner=INNER,
              bodies=_pipe(1566, True, "n") + _pipe(1566, True, "s") + _beam(True)
                     + [((1965, 2584, 1975, 2592), (232, 246), "AJ282LHN", "AJ282RSF"), ((1968, 2588, 1972, 2592), (150, 240), "AJ282LPN", "AJ282RSF"),
                        ((1936, 2566, 1998, 2570), 4, "AJ282LPF", "AJ282RSF")]
                     + _crumbs(1472, 1560, "n") + _crumbs(2068, 2124, "n", 4) + _crumbs(1490, 1552, "s", 4) + _crumbs(1626, 1724, "s", 7),
              planes=[((2016, 2560, 2032, 2561), "s", "AJ282LPV", 134)]),
}


# =====================================================================================================================
# THE COVERED WAY
# =====================================================================================================================
WAY_Z = 44                                            # the dado's height in the Institute's way (its cap and red line on it)


def way_tile(out):
    """The Institute's own wall (AJICO2, its upper 128) with the company's dado set on it, 64 wide by the world."""
    base = from_png(out["textures/AJICO2.png"])

    def f(x, y, o):
        z = 128 - y
        if z < 37 + 8:                                                                # the cream's first course, then the wall
            c = tilewall(x, z)[3]
            return mix(c, (255, 255, 250), 0.35) if z > 44.5 else c
        c = base.px[int(y * 2) * base.w + int(x * 2) % base.w][:3]
        return mul(c, 0.86) if z < 45.5 else c
    return Pic(64, 128).paint(f)


def blocks(out):
    """The high strip's glass, 112 by 32: glass blocks 8 square, the night in them; in the middle a steel light that opens,
    clear, on the night over the wood."""
    def f(x, y, o):
        i, j, u, v = int(x // 8), int(y // 8), x % 8, y % 8
        if 40 <= x < 72:
            return mix((15, 19, 40), (48, 58, 92), soft(y / 34))
        if u < 0.7 or v < 0.7:
            return mul((168, 168, 158), 0.7 if v < 0.7 else 0.82)
        d = max(abs(u - 4.3), abs(v - 4.3))
        c = mix((62, 84, 96), (30, 42, 62), soft(d / 3.4))
        c = mul(c, 0.82 + 0.4 * rnd(i, j, 341) + 0.25 * math.sin(u * 2.4) * (0.5 + 0.5 * soft(v / 8)))
        if d > 3.1:
            c = mix(c, (164, 188, 190), 0.55 if u < 4 and v < 4 or v < 1.4 else 0.2)             # the block's own thick edge
        if 1.7 < u < 3 and 1.7 < v < 2.6:
            c = mix(c, (232, 240, 232), 0.7)                                               # the way's lamp in it
        return c
    p = Pic(112, 32).paint(f)
    for k in range(9):
        cx, top = 41 + 31 * (k + 0.6 * rnd(k, 1, 343)) / 9, 14 + 12 * rnd(k, 2, 343)

        def fir(x, y, o, cx=cx, top=top, k=k):
            d = y - top
            w = min(5, 0.4 + d * 0.26) * (0.62 + 0.5 * (d % 4) / 4) + 0.6 * (rnd(int(y * 2), k, 345) - 0.5)
            return mul((12, 18, 24), 1.4 if x < cx and d % 4 < 1.4 else 1.0) if abs(x - cx) < w and 40.5 < x < 71.5 else None
        p.paint(fir, (cx - 7, top, cx + 7, 32))
    for k in range(5):
        x, y = 43 + 26 * rnd(k, 3, 343), 2 + 9 * rnd(k, 4, 343)
        p.rect(round(x * 2) / 2, round(y * 2) / 2, round(x * 2) / 2 + 0.5, round(y * 2) / 2 + 0.5, (206, 212, 230))
    return p


def strip_frame(out):
    """What holds it in the wall's plane, 112 by 32, masked: a green steel frame, the light in the middle with its bars and
    its stay."""
    p = Pic(112, 32)

    def bar(x1, y1, x2, y2, k=1.0, c=GREEN):
        p.paint(lambda x, y, o: mul(c, k * (1.8 if y < y1 + 0.5 or x < x1 + 0.5 else 0.5 if y > y2 - 0.5 or x > x2 - 0.5 else 1.15)), (x1, y1, x2, y2))
    for r in ((0, 0, 112, 1.5), (0, 30.5, 112, 32), (0, 0, 1.5, 32), (110.5, 0, 112, 32), (39, 1, 41, 31), (71, 1, 73, 31)):
        bar(*r)
    for r in ((41, 1.5, 71, 3), (41, 29, 71, 30.5), (55.2, 3, 56.8, 29), (41, 15.2, 71, 16.8)):
        bar(*r)
    bar(53, 27, 59, 29, 1.0, (190, 160, 86))
    bar(55.5, 28, 56.5, 31.5, 1.0, (210, 180, 100))
    return p


def frame_side(out):
    return Pic(16, 32).paint(lambda x, y, o: mul(CREAM, 0.72 + 0.012 * x))


def bench_front(out):
    """The wall bench from the front, 64 by 17 by the world (three lockers of 32 to a bench): oak slats' edge, the green lockers under the seat, louvres, brass knobs, a
    black foot."""
    def f(x, y, o):
        if y < 2.5:
            g = vn(x, y, 16, 0.6, 351, 64)
            return mul((168, 122, 72), (1.35 if y < 0.5 else 0.6 if y > 2 else 1.0) * (0.84 + 0.3 * g))
        if y < 3.5:
            return mul(GREEN, 0.38)
        if y > 14.5:
            return mul(BLACK, 1.3 if y < 15 else 0.9)
        u, v = (x + 16) % 32, y - 3.5
        c = GREEN
        if u < 1 or u > 31 or v < 1 or v > 10:
            return mul(c, 1.5 if u > 31.5 or v < 0.5 else 0.72)
        if u < 1.8 or v < 1.6:
            return mul(c, 1.7)
        if u > 30.4 or v > 9.4:
            return mul(c, 0.5)
        if 9 < u < 23 and v % 2 < 1.4 and 2.5 < v < 8.4:                                  # louvres
            return mul(c, 0.42 if v % 2 < 0.6 else 1.35)
        if (u - 27) ** 2 + (v - 5.5) ** 2 < 1.1:
            return mul((206, 164, 80), 1.25 if u + v < 32.4 else 0.75)
        return mul(c, 1.05)
    return Pic(64, 17).paint(f)


def bench_top(out):
    """Oak slats along y (the bench lies by the world: x -320..-312 and -200..-192, both columns 0..8 and 56..64)."""
    def f(x, y, o):
        u = x % 4
        if u < 0.8:
            return (58, 42, 28)
        return mul((172, 126, 76), (1.2 if u < 1.3 else 0.8 if u > 3.6 else 1.0) * (0.86 + 0.26 * vn(y, x, 12.8, 0.8, 353)))
    return Pic(64, 64).paint(f)


def rail_front(out):
    """The hooks' rail, 64 by 8: a varnished board, six double hooks of brass."""
    def f(x, y, o):
        c = mul((140, 92, 54), (1.4 if y < 0.5 else 0.5 if y > 7.4 else 1.0) * (0.84 + 0.3 * vn(x, y, 12, 0.7, 355)))
        u = (x - 5.3) % 10.67 - 5.3
        r = math.hypot(u, y - 3)
        if r < 1.7:
            return mul((204, 162, 80), 1.3 if u + y < 2.6 else 0.8)
        return mul((214, 172, 90), 1.25 if u < 0 else 0.7) if abs(u) < 0.6 and 3 < y < 7 else c
    return Pic(64, 8).paint(f)


def hook_front(out):
    """A hook's nose and what hangs behind it: brass, 2 by 3."""
    return Pic(2, 3).paint(lambda x, y, o: mul((214, 172, 90), 1.4 if y < 0.6 else 0.7 if y > 2.4 or x > 1.4 else 1.05))


def coat(k):
    """A platelayer's jacket on its hook, 20 by 40, masked: its loop, the shoulders fallen in, folds, a badge."""
    base = [(42, 52, 78), (92, 72, 48)][k]

    def make(out):
        def half(y):
            return 2.2 + 5.2 * soft((y - 1) / 9) + 1.6 * soft((y - 8) / 26)

        def f(x, y, o):
            u = x - 10
            w = half(y) + 0.35 * math.sin(y * 0.5 + k)
            if abs(u) > w or y > 38.5 - 0.8 * math.sin(x * 1.1):
                return None
            fold = math.sin(u * 1.15 + 0.9 * math.sin(y * 0.13 + k)) * soft((y - 6) / 16)
            c = mul(base, 0.92 + 0.32 * fold + 0.22 * soft(1 - abs(u + w * 0.35) / 3))
            c = mul(c, 0.6) if w - abs(u) < 0.6 else c
            seam = w - 3.4 + 0.3 * math.sin(y * 0.4)
            if abs(u) > seam and y > 8:                                                          # the sleeves, their cuffs
                if y > 33.5 - 0.5 * k or abs(u) < seam + 0.9 and y > 11:
                    return None if y > 34 - 0.5 * k and abs(u) > seam + 0.5 else mul(base, 0.32)
                c = mul(base, (1.25 if abs(u) < seam + 1.9 else 0.85) * (0.75 if 30.5 < y < 31.2 else 1))
            if abs(u) < 0.4 and y > 7:
                return mul(c, 0.5)
            if abs(u - 1.4) < 0.5 and y > 9 and y % 6 < 1:
                return (196, 160, 84)
            if y < 6 and abs(u) < 2.4 + 0.2 * y:                                               # the collar
                c = mul(base, 1.35 if abs(u) > 1.6 else 0.45)
            if k == 0 and 3 < u < 5 and 12 < y < 14:
                return (190, 40, 36)
            return c
        return Pic(20, 40).paint(f)
    return make


def notice_front(out):
    """The notice case, 72 by 38: a green steel case, glazed, a lamp's light across the glass; in it the works' orders on
    baize: a rota, a plan of the subway, a letter, a red card."""
    p = Pic(72, 38).paint(lambda x, y, o: mul(GREEN, 1.7 if y < 0.5 or x < 0.5 else 0.45 if y > 37.4 or x > 71.4 else 1.1))
    p.paint(lambda x, y, o: mul((96, 60, 44), 0.8 + 0.3 * vn(x, y, 1, 1, 361)), (3, 6, 69, 35))
    p.rect(3, 6, 69, 7, (22, 26, 24))
    p.rect(3, 6, 3.5, 35, (30, 34, 30))
    s = "STAFF NOTICES"
    letters(p, s, (72 - wide(s, 0.5)) / 2, 1.5, WHITE, 0.5)
    ink = (62, 60, 64)

    def sheet(x, y, w, h, c=(232, 226, 204)):
        p.shadow(x + 0.5, y + 0.5, x + w + 1, y + h + 1, 0.5)
        p.bevel(x, y, x + w, y + h, c, 1.06, 0.8, 0.02)
        p.rect(x + w / 2 - 0.5, y + 0.5, x + w / 2 + 0.5, y + 1.5, (190, 40, 34))
    sheet(5, 9, 19, 24)                                                                   # the rota
    letters(p, "ROTA", 9, 11, ink, 0.5)
    for j in range(8):
        for i in range(5):
            x, y = 6.5 + 3.3 * i, 16 + 2 * j
            p.rect(x, y + 1.5, x + 3.3, y + 2, (176, 170, 150))
            if i == 0 or rnd(i, j, 363) > 0.4:
                p.rect(x + 0.5, y + 0.5, x + (2.5 if i else 1.5), y + 1, ink if (i + j) % 4 else (176, 46, 40))
        p.rect(6.5 + 3.3 * (j % 5), 16, 7 + 3.3 * (j % 5), 32, (176, 170, 150))
    sheet(27, 9, 25, 16, (206, 216, 212))                                                    # the plan
    for a, b, c, d, col in ((29, 21, 36, 21, BLUE), (36, 21, 36, 13, BLUE), (36, 13, 49, 13, BLUE), (31, 15, 36, 15, RED), (31, 13, 31, 17, RED), (44, 13, 44, 20, GREEN)):
        p.line(a, b, c, d, col, 1.0)
    for a, b in ((29, 21), (36, 17), (49, 13), (44, 20)):
        p.disc(a, b, 1.2, WHITE)
        p.disc(a, b, 0.7, ink)
    sheet(28, 27, 11, 7)
    letters(p, "NO", 30, 28.5, RED, 0.5)
    p.rect(30, 32.5, 37, 33, ink)
    sheet(55, 9, 12, 17)                                                                    # a letter
    for j in range(7):
        x = 56.5
        while x < 65 - 3 * (j == 6):
            n = 0.5 + 0.5 * int(4 * rnd(int(x * 2), j, 365))
            p.rect(x, 13 + 1.5 * j, min(65.5, x + n), 13.5 + 1.5 * j, ink)
            x += n + 0.5
    p.rect(57, 11, 62, 11.5, BLUE)
    p.bevel(42, 27, 67, 33, (206, 170, 76), 1.1, 0.7)                                         # a pay card on its own
    letters(p, "PAY FRI", 44.5, 28.5, (54, 40, 26), 0.5)
    p.paint(lambda x, y, o: mix(o, (226, 240, 236), 0.16 if 0 < (x + y * 0.9) % 46 - 9 < 7 or 0 < (x + y * 0.9) % 46 - 18 < 2 else 0.03), (3, 6, 69, 35))
    p.bevel(35, 35.5, 37, 37.5, (206, 164, 80), 1.4, 0.7)
    return p


def _way_bodies():
    """West: a wall bench under the south strip, the hooks' rail beyond it with two jackets; east: the notice case in the
    middle, a bench under the north strip. 120 clear beside each bench."""
    w, e = -320, -192
    return ([((w, 3312, w + 8, 3408), 17, "AJ282WBF", "AJ282WBT"), ((e - 8, 3504, e, 3600), 17, "AJ282WBF", "AJ282WBT"),
             ((w, 3424, w + 1, 3488), (62, 70), "AJ282WRF", "AJ282WBT"), ((e - 3, 3420, e, 3492), (46, 84), "AJ282WNF", "AJ282CJF")]
            + [((w, y, w + 4, y + 2), (62, 65), "AJ282WHK", "AJ282WBR") for y in (3434, 3466)])


_STRIPS = [(s, y, y + 112) for s in "we" for y in (3304, 3496)]
WAY = dict(windows=dict(at=_STRIPS, sill=80, head=112, deep=6, frame="AJ282WFR", night="AJ282WNI", side="AJ282WSD", flat="AJ282WFL", light=144, under="AJ282WDA"),
           pictures=[(s, a, b, "AJ282WDA") for s in "we" for a, b in ((3296, 3304), (3416, 3496), (3608, 3616))], bodies=_way_bodies(),
           planes=[((-318, 3425, -317, 3445), "e", "AJ282WC1", 24), ((-318, 3457, -317, 3477), "e", "AJ282WC2", 24)])


# =====================================================================================================================
# THE STORE
# =====================================================================================================================
def cave_picture(w, draw, phase=0):
    """A piece of the cave's own wall (112 high) with something hung on it; phase: the wall's column at its left end."""
    def make(out):
        import map_hinges7 as H7
        base = from_png(out[f"textures/{H7.CAVEW}.png"])
        p = Pic(w, 112)
        for j in range(p.h):
            for i in range(p.w):
                p.px[j * p.w + i] = base.px[(j % base.h) * base.w + (i + 2 * phase) % base.w]
        draw(p)
        return p
    return make


def _parcel(p, x1, y1, x2, y2, k, now=False):
    """A parcel's front: kraft paper, a fold's light, string crossed over it, a label."""
    tone = mul([(178, 140, 94), (160, 122, 80), (190, 158, 114), (152, 134, 106)][k % 4], 0.86 + 0.24 * rnd(k, 1, 371))
    if now:
        tone = mix(mul(tone, 0.72), (86, 80, 56), 0.35)
    p.bevel(x1, y1, x2, y2, tone, 1.2, 0.6, 0.05, 373 + k)
    cx, cy = round((x1 + (x2 - x1) * (0.35 + 0.3 * rnd(k, 2, 371))) * 2) / 2, round((y1 + y2)) / 2
    s = (92, 72, 48) if k % 3 else (170, 60, 48)
    p.rect(cx, y1, cx + 0.5, y2, s)
    p.rect(x1, cy, x2, cy + 0.5, s)
    if x2 - x1 > 7 and y2 - y1 > 5:
        a = x1 + 1.5 if k % 2 else x2 - 5.5
        p.bevel(a, y1 + 1.5, a + 4, y1 + 4.5, (228, 220, 196), 1.05, 0.85)
        p.rect(a + 0.5, y1 + 2.5, a + 3, y1 + 3, (90, 80, 70))
        p.rect(a + 0.5, y1 + 3.5, a + 2, y1 + 4, (90, 80, 70))


def _case(p, x1, y1, x2, y2, k, now=False):
    """A suitcase from its side: fibre or leather, corners, straps, a handle, a label of the hotel's."""
    c = [(120, 72, 44), (70, 88, 82), (150, 116, 74)][k % 3]
    c = mix(mul(c, 0.7), (84, 78, 56), 0.35) if now else c
    p.bevel(x1, y1, x2, y2, c, 1.25, 0.55, 0.05, 381 + k)
    p.rect(x1, y1 + (y2 - y1) * 0.36, x2, y1 + (y2 - y1) * 0.36 + 0.5, mul(c, 0.5))
    for a in (x1, x2 - 1.5):
        for b in (y1, y2 - 1.5):
            p.rect(a, b, a + 1.5, b + 1.5, mul(c, 0.6))
    w = x2 - x1
    for a in (x1 + w * 0.22, x1 + w * 0.72):
        p.bevel(a, y1, a + 1, y2, mul(c, 0.62), 1.3, 0.7)
        p.rect(a, y1 + (y2 - y1) * 0.36 - 0.5, a + 1, y1 + (y2 - y1) * 0.36 + 1, (204, 168, 90) if not now else RUST)
    m = (x1 + x2) / 2
    p.line(m - 2, y1, m - 1.5, y1 - 1.2, mul(c, 0.55), 0.7)
    p.line(m - 1.5, y1 - 1.2, m + 1.5, y1 - 1.2, mul(c, 0.75), 0.7)
    p.line(m + 2, y1, m + 1.5, y1 - 1.2, mul(c, 0.55), 0.7)


SHELF = (0, 20, 40, 60)                                # the shelving's four shelves: their tops from the picture's foot, 80 high


def load(now):
    """What stands on the shelving, 128 by 80, masked nowhere: the wall's dark, parcels, cases, a crate of bottles, a roll."""
    def make(out):
        p = Pic(128, 80).paint(lambda x, y, o: mul((52, 62, 58), 0.45 + 0.35 * soft((y % 20) / 20)))
        for j in range(4):
            foot = 80 - SHELF[j] - 1.5
            x = 3.0
            n = 0
            while x < 118:
                k = j * 11 + n * 5
                r = rnd(k, 0, 391)
                w = 9 + 9 * rnd(k, 1, 391)
                h = 8 + 7 * rnd(k, 2, 391)
                if x < 64 < x + w + 1:
                    x = 66.0
                    continue
                w = min(w, 125 - x)
                if r < 0.10:
                    x += w * 0.7
                elif r < 0.62:
                    _parcel(p, x, foot - h, x + w, foot, k)
                    if h < 11:
                        _parcel(p, x + 1.5, foot - h - 5, x + w - 2, foot - h, k + 3)
                elif r < 0.86:
                    _case(p, x, foot - 11, x + max(15, w), foot, k)
                    w = max(15, w)
                else:                                                                    # letters and files on end
                    a = x
                    while a < x + w:
                        b = 9 + 4 * rnd(k, int(a * 2), 393)
                        t = 1 + 0.5 * int(3 * rnd(k, int(a * 2), 394))
                        p.bevel(a, foot - b, a + t, foot, mul([(214, 204, 178), (140, 62, 48), (74, 94, 116)][int(3 * rnd(k, int(a * 2), 395))], 0.9), 1.15, 0.7)
                        a += t
                x += w + 1
                n += 1
        return p
    return make


def shelving(out):
    """The steel shelving's front, 128 by 80, masked: slotted green angle posts, four shelves with a white label holder at
    each bay's quarter, the cross-brace's plates."""
    p = Pic(128, 80)
    for j in SHELF:
        y = 80 - j - 2
        p.paint(lambda x, v, o: mul(GREEN, 1.8 if v < y + 0.5 else 0.6 if v > y + 1.5 else 1.2), (0, y, 128, y + 2))
        for i in range(4):
            x = 10 + 31 * i
            p.bevel(x, y - 0.5, x + 11, y + 2.5, (230, 222, 196), 1.05, 0.75)
            p.rect(x + 1.5, y + 0.5, x + 8, y + 1, (70, 64, 62))
    p.paint(lambda x, y, o: mul(GREEN, 1.8 if y < 0.5 else 1.0), (0, 0, 128, 2))
    for x in (0, 62.5, 125):
        def post_(u, v, o, x=x):
            if 1 < u - x < 2 and v % 4 < 2:
                return DARK
            return mul(GREEN, 1.75 if u - x < 0.5 else 0.6 if u - x > 2.4 else 1.25)
        p.paint(post_, (x, 0, x + 3, 80))
    return p


def niche_back(now):
    """Behind it: the cave's wall in the shelving's shade; NOW the shelving's outline paler on it."""
    def draw(p):
        if not now:
            p.paint(lambda x, y, o: mul(o, 0.55))
            return
        def f(x, y, o):
            if y < 32:
                return mul(o, 0.8)
            line = min(abs(x - 1.5), abs(x - 64), abs(x - 126.5), *(abs(y - (112 - j - 1)) for j in SHELF))
            c = mix(mul(o, 0.92), (112, 122, 108), 0.25)
            c = mix(c, RUST, 0.55 * soft((2.2 - line) / 1.6) * vn(x, y, 3, 3, 397))
            return mix(c, RUST, 0.45 * soft((vn(x, 0, 2, 1, 398, 128) - 0.55) * 4) * soft((y - 40) / 40))
        p.paint(f)
    return draw


def shelving_now(out):
    """The shelving NOW, 128 by 80, masked: rust; the left bay still up with its shelves sagged and what is left on them; the
    middle post rusted through at its foot and kicked out, so that the right bay's shelves have dropped at that end and
    hang from the far post."""
    p = Pic(128, 80)
    iron = lambda x, y: mix(mul(RUST, 0.65 + 0.7 * vn(x, y, 3, 3, 401, 128)), mix(GREEN, (110, 112, 84), 0.4), 0.8 if vn(x, y, 7, 5, 402, 128) > 0.66 else 0)   # noqa: E731

    def shelf(xa, ya, xb, yb, sag):
        for i in range(int((xb - xa) * 2)):
            x = xa + i / 2
            t = (x - xa) / (xb - xa)
            y = ya + (yb - ya) * t + sag * 4 * t * (1 - t)
            p.paint(lambda u, v, o: mul(iron(u, v), 1.5 if v < y + 0.5 else 0.55 if v > y + 1.5 else 1.0), (x, y, x + 0.5, y + 2.2))
    # what is left on the left bay's shelves, sunk with them
    for j, items in ((0, ((8, 14, 6, 1), (26, 18, 8, 2))), (20, ((20, 13, 6, 5),)), (40, ((6, 12, 7, 3), (36, 15, 5, 6)))):
        for x, w, h, k in items:
            t = (x + w / 2) / 62
            y = 78 - j + (3 + j / 14) * 4 * t * (1 - t) - 0.3
            _parcel(p, x, y - h, x + w, y, k, True)
            p.paint(lambda u, v, o: mix(o, (62, 74, 46), 0.6 * vn(u, v, 3, 3, 403)) if o else None, (x, y - h, x + w, y))
    for j in SHELF:
        shelf(2, 78 - j, 63 + j / 12, 78 - j, 3 + j / 14)
    for j, drop in ((60, 15), (40, 13), (20, 11)):                                        # the right bay's, hanging
        shelf(70 + j / 12, 78 - j + drop, 126, 78 - j, 1.5)
    shelf(66, 78.4, 126, 78, 0)
    for x in (0, 125):
        p.paint(lambda u, v, o, x=x: DARK if 1 < u - x < 2 and v % 4 < 2 else mul(iron(u, v), 1.6 if u - x < 0.5 else 0.6 if u - x > 2.4 else 1.05), (x, 0, x + 3, 80))
    for i in range(160):                                                                  # the middle post, leaning, bent at its knee
        y = i / 2
        if y > 74 - 2 * rnd(i, 0, 404):
            break
        x = 62.5 + (0.055 * (62 - y) if y < 62 else 0.8 * (y - 62) * 0.5) + 1.5 * soft((y - 20) / 40)
        p.paint(lambda u, v, o: DARK if 1 < u - x < 2 and v % 4 < 2 else mul(iron(u, v), 1.6 if u - x < 0.5 else 0.6 if u - x > 2.4 else 1.05), (x, y, x + 3, y + 0.5))
    return p


def counter_front(now):
    """The counter's front, 64 by 32 by the world: the company's tile, a steel edge to the top; NOW half of it off."""
    def make(out):
        def f(x, y, o):
            if y < 2.5:
                c = STEEL if not now else mix(RUST, STEEL, 0.3)
                return mul(c, 1.6 if y < 0.5 else 0.6 if y > 2 else 1.1)
            z = 32 - y
            z = z * 34 / 29.5 if z > 8 else z                                               # (three courses and the red line in 29)
            if z > 32:
                c = mul(RED, 1.1)
            else:
                c = oldtile(x, min(z, 31.9), y, 411, 0.52) if now else tilewall(x, min(z, 31.9))[3]
            if now and z > 32:
                c = mix(c, (120, 84, 64), 0.4)
            return mul(c, 0.62) if y < 4 else c
        return Pic(64, 32).paint(f)
    return make


def lino(now):
    """The counter's top: brown linoleum; NOW curled, its boards showing."""
    def make(out):
        def f(x, y, o):
            c = mul((112, 66, 46), 0.88 + 0.16 * cloud2(x, y, 12, 415) + 0.05 * (rnd(x * K, y * K, 416) - 0.5))
            if now:
                n = cloud2(x, y, 14, 417)
                if n > 0.56:
                    c = mul((118, 104, 82), (0.45 if n < 0.585 else 1.0) * (0.8 + 0.3 * vn2(x, y, 3, 418)))
                c = mix(c, (88, 86, 66), 0.45)
            return c
        return Pic(64, 64).paint(f)
    return make


def lockers(now):
    """Five staff lockers from the front, 80 by 80: louvred green steel doors, their numbers on enamel discs, a handle; NOW
    rusted, the second and the fourth without their door (it hangs open beside: locker_door), what is inside."""
    def make(out):
        def f(x, y, o):
            i, u = int(x // 16), x % 16
            if y < 3:                                                                    # the cornice
                return mul(GREEN, 1.7 if y < 0.5 else 0.5 if y > 2.4 else 1.15)
            if y > 76:
                return mul(BLACK, 1.2 if y < 76.6 else 0.8)
            v = y - 3
            if now and i in (1, 3) and 1 < u < 15 and 1 < v < 72:                             # inside
                c = mul((58, 40, 30), 0.35 + 0.35 * soft((u - 1) / 12))
                if 13 < v < 14.5:
                    return mul(RUST, 1.1 if v < 13.6 else 0.6)
                if v < 13:
                    c = mul(c, 0.7)
                return c
            return _door(u, v, i, now)
        p = Pic(80, 80).paint(f)
        for i in range(5):
            if now and i in (1, 3):
                continue
            _disc(p, 16 * i + 8, 13, str(i + 1), now)
        if now:
            for i, c in ((1, (70, 76, 92)), (3, (112, 92, 66))):                                # a rag of a jacket; boots
                x = 16 * i + 8
                p.line(x, 17.5, x, 20, (150, 120, 70), 0.8)
                p.paint(lambda u, v, o: mul(c, (0.55 + 0.5 * vn(u, v, 1.6, 12, 421)) * (0.8 if abs(u - x) > 3 else 1))
                        if abs(u - x) < 1.5 + 3 * soft((v - 19) / 8) and v < 46 + 9 * vn(u, 0, 1.5, 1, 422) else None, (x - 5, 19, x + 5, 56))
            for a in (52, 57):
                p.bevel(a, 68, a + 4, 75, (52, 42, 36), 1.4, 0.6)
                p.bevel(a - 1.5, 72, a + 4, 75, (46, 38, 32), 1.3, 0.6)
            p.paint(lambda u, v, o: mix(o, (76, 64, 44), 0.7 * soft((v - 66) / 9) * vn(u, v, 5, 3, 423)), (0, 60, 80, 76))
        return p
    return make


def _door(u, v, i, now):
    c = GREEN
    if u < 0.8 or u > 15.5 or v < 0.6 or v > 72.4:
        return mul(DARK, 1.0)
    k = 1.0
    if u < 1.4 or v < 1.2:
        k = 1.7
    elif u > 14.8 or v > 71.8:
        k = 0.55
    elif (4 < v < 9 or 60 < v < 67) and 3.5 < u < 12.5 and (v % 1.7) < 1.2:                     # louvres
        k = 0.4 if v % 1.7 < 0.5 else 1.45
    elif 12.5 < u < 14 and 33 < v < 40:
        return mul((190, 188, 176) if not now else RUST, 1.3 if u < 13 else 0.7)
    else:
        k = 1.06 - 0.02 * u + 0.05 * vn(u + 16 * i, v, 5, 20, 425)
    if now:
        n = 0.6 * vn(u + 16 * i, v, 6, 9, 426, 96) + 0.4 * vn(u + 16 * i, v, 2, 2, 427, 96) + 0.28 * soft((v - 48) / 24)
        if n > 0.80:
            return mul(DARK, 0.9)                                                             # through
        if n > 0.44:
            c = mul(mix(RUST, (84, 48, 32), vn(u, v, 3, 3, 428)), 0.85)
        else:
            c = mix(GREEN, (112, 114, 88), 0.38)
    return mul(c, k)


def _disc(p, cx, cy, s, now):
    p.disc(cx, cy, 3.4, lambda x, y, o, d: mul(WHITE if d < 0.82 else (60, 60, 70), 1.0 if not now else 0.62))
    letters(p, s, cx - 1.25, cy - 1.75, (40, 44, 60), 0.5)


def locker_door(out):
    """A locker's door seen from its inside, hanging open: 14 by 72, masked: bare rusted steel, its louvres, holes."""
    def f(x, y, o):
        n = 0.6 * vn(x, y, 5, 8, 431) + 0.4 * vn(x, y, 2, 2, 432) + 0.30 * soft((y - 50) / 22)
        if n > 0.82:
            return None
        k = 1.5 if x < 0.6 or y < 0.6 else 0.55 if x > 13.4 or y > 71.4 else 1.0
        if 1.2 < x < 1.8 or 12.4 < x < 13:
            k = 0.6
        if (4 < y < 9 or 60 < y < 67) and 3 < x < 11 and y % 1.7 < 1.2:
            k = 1.4 if y % 1.7 < 0.5 else 0.45
        c = mix(RUST, (84, 50, 34), vn(x, y, 3, 4, 433)) if n > 0.36 else mix(GREEN, (112, 114, 88), 0.45)
        return mul(c, k * (0.85 + 0.25 * vn(x, y, 1, 1, 434)))
    p = Pic(14, 72).paint(f)
    return p


def locker_side(now):
    def f(x, y, o):
        c = GREEN
        if now:
            n = 0.6 * vn(x, y, 7, 10, 435) + 0.4 * vn(x, y, 2, 2, 436) + 0.2 * soft((y - 50) / 24)
            c = mul(mix(RUST, (84, 48, 32), vn(x, y, 3, 3, 437)), 0.9) if n > 0.45 else mix(GREEN, (112, 114, 88), 0.38)
        return mul(c, 1.6 if y < 0.6 else 0.5 if 2.4 < y < 3 else 0.6 if y > 76 else 1.0)
    return lambda out: Pic(64, 80).paint(f)


def big_sign(now):
    """PARCELS OFFICE in enamel, 72 wide: the bus red band, blue, white letters; the weights under it on white."""
    def draw(p):
        x, y = 4, 24
        enamel(p, x, y, ("",), BLUE, WHITE, 1.0, 64, 52, False, rim=True)
        p.rect(x + 2.5, y + 2.5, x + 61.5, y + 14.5, RED)
        letters(p, "PARCELS", x + (64 - wide("PARCELS", 1.0)) / 2, y + 5, WHITE, 1.0)
        letters(p, "WEIGHED AND PAID", x + (64 - wide("WEIGHED AND PAID", 0.5)) / 2, y + 17, WHITE, 0.5)
        p.rect(x + 4, y + 23, x + 60, y + 48, (232, 229, 216))
        for n, (a, b) in enumerate((("UP TO 1 KG", "20"), ("3 KG", "35"), ("5 KG", "50"), ("10 KG", "80"))):
            yy = y + 25 + 5.5 * n
            letters(p, a, x + 7, yy, BLUE, 0.5)
            letters(p, b, x + 57 - wide(b, 0.5), yy, RED, 0.5)
            p.rect(x + 6, yy + 4.5, x + 58, yy + 5, (176, 178, 184))
        if now:
            enamel_age(p, x, y, 64, 52, 441)
    return draw


def enamel_age(p, x, y, w, h, seed):
    holes = [(x + 2.5, y + h / 2), (x + w - 2.5, y + h / 2), (x + 20, y + 14), (x + 49, y + 40)]        # its screws, two knocks

    def f(u, v, o):
        a, b = min(u - x, x + w - u), min(v - y, y + h - v)
        if a + b < 1.5:
            return None
        d = min(math.hypot(u - p_, v - q) for p_, q in holes)
        n = 0.62 * vn(u, v, 7, 7, seed, 128) + 0.38 * vn(u, v, 2, 2, seed + 1, 128) + 0.34 * soft(1 - min(a, b) / 4) + 0.42 * soft(1 - d / 7)
        if n > 0.84:
            return mul(mix(RUST, (72, 44, 32), vn(u, v, 2, 2, seed + 2)), 0.8 + 0.4 * rnd(u * 2, v * 2, seed))
        if n > 0.80:
            return mix(o, (24, 24, 28), 0.65)
        r = max(soft(1 - abs(u - p_ - 0.6 * math.sin(v / 4)) / 1.6) * soft((v - q) / 3) * soft(1 - (v - q) / 34) for p_, q in holes)
        return mix(mix(o, (158, 148, 124), 0.30), RUST, 0.62 * r)
    p.paint(f, (x, y, x + w, y + h))


def clock(now):
    """The office's clock over the counter's end, a quarter to twelve as the halt's when the level begins: a green steel
    case, a white dial; NOW its glass gone, the dial rusted, its hands hanging at half past six."""
    def draw(p):
        cx, cy = 20, 38
        p.disc(cx + 1.5, cy + 2.5, 14.5, lambda x, y, o, d: mul(o, 0.5))
        rim = GREEN if not now else RUST
        p.disc(cx, cy, 14, lambda x, y, o, d: mul(rim, (1.7 if x + y < cx + cy - 8 else 0.7) if d > 0.93 else 1.15))
        dial = (236, 232, 216) if not now else (164, 150, 118)

        def face(x, y, o, d):
            c = mul(dial, 0.66 if d > 0.94 else 0.97 + 0.05 * (x + y < cx + cy))
            if now:
                n = vn(x, y, 5, 5, 451)
                c = mul(RUST, 0.7 + 0.5 * vn(x, y, 1.5, 1.5, 452)) if n + 0.25 * d > 0.82 else mix(c, (96, 82, 56), 0.5 * vn(x, y, 3, 8, 453))
            return c
        p.disc(cx, cy, 11.8, face)
        for h in range(12):
            a = h * math.pi / 6
            r = 8.3 if h % 3 == 0 else 9.2
            p.line(cx + r * math.sin(a), cy - r * math.cos(a), cx + 10.4 * math.sin(a), cy - 10.4 * math.cos(a), (36, 36, 40), 1.1 if h % 3 == 0 else 0.6)
        hands = ((11.75 * math.pi / 6, 6, 1.3), (45 * math.pi / 30, 9.2, 0.8)) if not now else ((6.4 * math.pi / 6, 6, 1.2), (31.2 * math.pi / 30, 9.2, 0.8))
        for a, r, t in hands:
            p.line(cx, cy, cx + r * math.sin(a), cy - r * math.cos(a), (28, 26, 28), t)
        p.disc(cx, cy, 1.1, RED if not now else (70, 44, 34))
        if now:
            streak(p, cx - 11, cy + 13, cx + 11, 40, 455, 0.7)
    return draw


def goods_board(now):
    """The board on the counter's other end: HAVE YOUR TICKET READY on white enamel, a hand pointing."""
    def draw(p):
        enamel(p, 4, 26, ("SHOW", "YOUR", "TICKET"), (232, 229, 216), RED, 0.5, 32, 24, False, gap=2.5)
        if now:
            enamel_age(p, 4, 26, 32, 24, 461)
    return draw


def trunk_side(now):
    """A cabin trunk's side, 32 by 20: canvas, wooden slats, brass corners and lock, labels; NOW sunk and mouldy."""
    def make(out):
        base = (74, 90, 78) if not now else (78, 80, 62)

        def f(x, y, o):
            c = mul(base, 0.9 + 0.2 * vn(x, y, 1, 1, 471))
            if 2 < y % 7 < 4 or x % 16 < 1.6 or x % 16 > 14.4:
                c = mul((158, 112, 66) if not now else (106, 86, 62), (1.25 if (y % 7) < 2.5 else 0.8) * (0.85 + 0.25 * vn(x, y, 10, 0.7, 472)))
            if y < 0.6:
                c = mul(c, 1.4)
            if 6.5 < y < 7.2:
                c = mul(c, 0.35)
            if (x < 2.5 or x > 29.5) and (y < 2.5 or y > 17.5) or 14.5 < x < 17.5 and 5 < y < 9.5:
                c = mul((206, 166, 84) if not now else RUST, 1.2 if y % 5 < 2.5 else 0.8)
            if now:
                c = mix(c, (70, 82, 52), 0.6 * soft((vn(x, y, 6, 5, 473) - 0.45) * 4))
            return c
        p = Pic(32, 20).paint(f)
        if not now:
            p.bevel(4, 9.5, 12, 14, (220, 196, 120), 1.1, 0.8)
            p.rect(5.5, 11, 10.5, 11.5, RED)
            p.disc(23.5, 13, 2.6, lambda x, y, o, d: BLUE if d > 0.8 else WHITE if d > 0.6 else RED)
        return p
    return make


def case_side(now):
    def make(out):
        p = Pic(24, 14)
        _case(p, 0, 0, 24, 14, 0, now)
        return p
    return make


def lid(c, now=False, slats=False):
    def f(x, y, o):
        k = mul(c, 0.88 + 0.2 * cloud2(x, y, 8, 475))
        if slats and x % 8 < 2:
            k = mul((158, 112, 66) if not now else (106, 86, 62), 1.15 if x % 8 < 0.6 else 0.85)
        return mix(k, (70, 82, 52), 0.55 * soft((cloud2(x, y, 9, 476) - 0.5) * 5)) if now else k
    return lambda out: Pic(64, 64).paint(f)


def weigher_side(now):
    c = GREEN if not now else RUST
    return lambda out: Pic(32, 6).paint(lambda x, y, o: mul(c, (1.7 if y < 0.6 else 0.5 if y > 5.3 else 1.1) * (0.85 + 0.3 * vn(x, y, 3, 2, 481))))


def weigher_top(now):
    def f(x, y, o):
        a, b = (x + y) % 6, (x - y) % 6
        k = 1.35 if (a < 1 and b < 3) or (b < 1 and a >= 3) else 0.9
        return mul((126, 130, 128) if not now else (124, 80, 52), k * (0.8 + 0.35 * cloud2(x, y, 12, 482)))
    return lambda out: Pic(64, 64).paint(f)


def weigher_head(now):
    """The parcels scale's dial, 18 by 18: green case, white face, the hand at nothing."""
    def make(out):
        c = GREEN if not now else RUST
        p = Pic(18, 18).paint(lambda x, y, o: mul(c, 1.7 if y < 0.6 or x < 0.6 else 0.6 if y > 17.3 or x > 17.3 else 1.1))
        p.disc(9, 9, 7.6, lambda x, y, o, d: mul((234, 230, 214) if not now else (150, 136, 106), 0.6 if d > 0.93 else 1 - (0.4 * vn(x, y, 3, 3, 483) if now else 0)))
        for k in range(11):
            a = -2.3 + 0.46 * k
            p.line(9 + 5.4 * math.sin(a), 9 - 5.4 * math.cos(a), 9 + 6.6 * math.sin(a), 9 - 6.6 * math.cos(a), (50, 46, 42), 0.5)
        a = -2.3 if not now else 2.7
        p.line(9, 9.6, 9 + 5.6 * math.sin(a), 9.6 - 5.6 * math.cos(a), RED if not now else (70, 46, 34), 0.8)
        p.disc(9, 9.4, 1.1, (48, 46, 44))
        return p
    return make


def weigher_post(now):
    c = GREEN if not now else RUST
    return lambda out: Pic(8, 48).paint(lambda x, y, o: mul(c, 1.2 * round_bar(x % 6, 6) * (0.9 + 0.2 * vn(x, y, 2, 6, 485))))


def plate_top(seed, y1, y2):
    """A shelf come down, seen from above, by the world, between the rows y1 and y2 of the level: a grey steel tray, rust
    from its edges in, its turned lips, the slots at its rims, what was on it stuck to it as a stain."""
    def make(out):
        def f(x, y, o):
            v = (64 - y - y1) % 64                                                       # (from its south lip)
            d = min(v, y2 - y1 - v)
            n = 0.6 * vn2(x, y, 9, seed) + 0.4 * vn2(x, y, 3, seed + 1) + 0.35 * soft(1 - d / 6)
            c = mul((112, 116, 108), 0.85 + 0.2 * vn2(x, y, 16, seed + 2))
            c = mix(c, mul(mix(RUST, (88, 52, 36), vn2(x, y, 5, seed + 3)), 0.8 + 0.35 * vn2(x, y, 2, seed + 4)), soft((n - 0.42) * 6))
            c = mix(c, (74, 62, 44), 0.6 * soft((cloud2(x, y, 14, seed + 5) - 0.55) * 7))
            if d < 0.8:
                return mul(c, 1.7)
            if d < 1.8:
                return mul(c, 0.5)
            return DARK if 2.6 < d < 3.8 and x % 4 < 2 else c
        return Pic(64, 64).paint(f)
    return make


def plate_side(seed):
    """What a fallen shelf lies on, 64 by 24: crushed parcels and cases, one against another, damp and dark at the foot."""
    def make(out):
        p = Pic(64, 24).paint(lambda x, y, o: mul((52, 42, 32), 0.5 + 0.5 * vn(x, y, 7, 4, seed)))
        for row, y2 in enumerate((11.0, 24.0)):
            x, k = 0.0, 10 * row
            while x < 60:
                w = min(8 + 8 * rnd(k, 1, seed), 63.5 - x)
                h = 9 + 4 * rnd(k, 2, seed)
                (_case if rnd(k, 3, seed) > 0.62 and w > 11 else _parcel)(p, x + 0.5, max(0.5, y2 - h), x + w, y2, k + seed, True)
                x += w
                k += 1
        return p.paint(lambda x, y, o: mix(mul(o, 1.25 - 0.4 * soft((y - 8) / 16)), (70, 80, 52), 0.45 * vn(x, y, 5, 4, seed + 1)))
    return make


def soft_side(out):
    """A rotted parcel's side, 64 by 12: kraft paper sunk in folds, string still round it, black at its foot."""
    def f(x, y, o):
        sag = y + 1.6 * math.sin(x * math.pi / 8 + 2 * vn(x, 0, 8, 1, 491))
        c = mul((164, 128, 84), (1.3 if y < 0.6 else 1) * (0.62 + 0.5 * vn(x, sag * 2, 16, 3, 492)))
        c = mix(c, (74, 82, 52), 0.6 * soft((vn(x, y, 7, 5, 493) - 0.5) * 4))
        return (74, 58, 40) if x % 12 < 0.6 else mul(c, 1 - 0.45 * soft((y - 3) / 6))
    return Pic(64, 12).paint(f)


def soft_top(out):
    def f(x, y, o):
        a, b = cloud2(x, y, 7, 495), cloud2(x + 0.7, y + 0.7, 7, 495)
        c = mul((172, 136, 92), 0.92 + 5.5 * (b - a) + 0.25 * (a - 0.5))
        c = mix(c, (76, 84, 54), 0.7 * soft((cloud2(x, y, 11, 496) - 0.53) * 6))
        return (80, 62, 42) if x % 12 < 0.6 or (y + 1) % 11 < 0.6 else c
    return Pic(64, 64).paint(f)


def strewn(seed, what):
    """The cave's own floor with what fell on it: "tile" the counter's tiles, whole and broken; "paper" labels and letters."""
    def make(out):
        import map_hinges7 as H7
        base = from_png(out[f"textures/{H7.ROCKF}.png"])
        p = Pic(64, 64)
        for j in range(p.h):
            for i in range(p.w):                                                             # (its rows go round at 128: 2624..2687, 2688..2751)
                p.px[j * p.w + i] = base.px[((j if what == "paper2" else j) % base.h) * base.w + i % base.w]
        p.paint(lambda x, y, o: mix(o, (112, 100, 78), 0.30 * soft((cloud2(x, y, 10, seed) - 0.4) * 3)))
        for k in range(26 if what == "tile" else 12):
            cx, cy, a = 64 * rnd(k, 1, seed), 64 * rnd(k, 2, seed), 3.1 * rnd(k, 3, seed)
            if what == "tile":
                w, h, tone = 7.5, (7.5 if rnd(k, 4, seed) > 0.6 else 4.5), mul((156, 136, 110), 0.9)
                face = mix(GREEN if rnd(k, 5, seed) < 0.72 else BLACK, (120, 112, 86), 0.18)
            else:
                w, h, tone = 6, 4, (160, 148, 118)
                face = mul((204, 192, 158), 0.75 + 0.25 * rnd(k, 5, seed))
            for q in (-64, 0, 64):
                for s in (-64, 0, 64):
                    if -8 < cx + q < 72 and -8 < cy + s < 72:
                        lump(p, cx + q, cy + s, w, h, a, tone, k, face)
        return p
    return make


def _weigher(now):
    """The parcels scale by the east wall: platform, post, dial (its face to the room)."""
    s = "N" if now else "T"
    top = "AJ282CJF" if not now else "AJ282RSF"
    return [((-706, 2690, -678, 2718), 6, "AJ282SW" + s, "AJ282SP" + s), ((-678, 2701, -672, 2707), 48, "AJ282SO" + s, top),
            ((-680, 2695, -672, 2713), (44, 62), "AJ282SD" + s, top)]


def _lockers(now):
    s = "N" if now else "T"
    top = "AJ282CJF" if not now else "AJ282RSF"
    return [((-896, 2671, -880, 2672), 80, "AJ282SZ" + s, top), ((-896, 2672, -880, 2752), 80, "AJ282SK" + s, top), ((-896, 2752, -880, 2753), 80, "AJ282SZ" + s, top)]


def _luggage(now):
    s = "N" if now else "T"
    if now:
        return [((-704, 2656, -672, 2672), 13, "AJ282STN", "AJ282SLM"), ((-701, 2658, -677, 2670), dict(z=19, rise=-0.12), "AJ282SQN", "AJ282SCM")]
    return [((-704, 2656, -672, 2672), 20, "AJ282STT", "AJ282SLL"), ((-701, 2658, -677, 2670), 34, "AJ282SQT", "AJ282SCL")]


def _come_down():
    """The store NOW. The counter's west half stands, half its tiles off and lying before it; its east half is under the
    shelving's right bay: two of its shelves slid off the post that broke, their west ends on the floor among what they
    held, their east ends caught against the wall. The way before it as it was: y 2752, only lower than 9 beyond it."""
    s, t = "AJ282SRS", "AJ282SRH"
    return [((-896, 2752, -792, 2768), 0, "AJ282SCS", "AJ282SGT"), ((-788, 2728, -672, 2756), 0, "AJ282SCS", "AJ282SGP"),
            ((-896, 2768, -804, 2800), 32, "AJ282SCN", "AJ282SLN"), ((-804, 2772, -797, 2800), 24, "AJ282SCN", "AJ282LCR"), ((-797, 2776, -788, 2800), 13, "AJ282SCS", "AJ282LCR"),
            ((-804, 2765, -768, 2800), 5, "AJ282SCS", "AJ282LCR"), ((-788, 2784, -772, 2800), 9, "AJ282SCS", "AJ282LCR"),
            ((-768, 2780, -684, 2796), dict(z=6, rise=0.0, east=0.40), "AJ282SFS", "AJ282SF1"), ((-684, 2776, -672, 2800), 17, s, t),
            ((-744, 2759, -688, 2775), dict(z=3, rise=0.06, east=0.27), "AJ282SFT", "AJ282SF2"),
            ((-760, 2796, -700, 2800), 22, "AJ282SFT", t), ((-776, 2760, -760, 2772), 8, s, t), ((-688, 2757, -674, 2769), 8, s, t),
            ((-752, 2744, -734, 2756), 6, s, t), ((-716, 2746, -704, 2756), 4, s, t)]


_NICHE = (-848, 2800, -720, 2816)
STORE = {
    THEN: dict(niche=dict(box=_NICHE, floor=32, flat="AJ282STL", side="AJ282SCT", back="AJ282SBK", cheek="AJ282SBC",
                          layers=[(2800, "AJ282SSH"), (2806, "AJ282SLO")]),
               pictures=[("n", -892, -852, "AJ282SCK"), ("n", -716, -676, "AJ282SGB"), ("e", 2716, 2788, "AJ282SSG")],
               counter=("AJ282SCT", "AJ282SLI"), bodies=_weigher(False) + _lockers(False) + _luggage(False)),
    NOW: dict(niche=dict(box=_NICHE, floor=32, flat="AJ282RSF", side="AJ282SCN", back="AJ282SBN", cheek="AJ282SBC", layers=[(2800, "AJ282SSN")]), light=148,
              pictures=[("n", -892, -852, "AJ282SCO"), ("n", -716, -676, "AJ282SGN"), ("e", 2716, 2788, "AJ282SSO")], counter=None,
              bodies=_weigher(True) + _lockers(True) + _luggage(True) + _come_down(),
              planes=[((-879, 2688, -865, 2689), "s", "AJ282SDR", 4), ((-879, 2720, -865, 2721), "s", "AJ282SDR", 4)]),
}


# =====================================================================================================================
def _rows():
    pics = {
        "AJ282STL": ("flat", 64, 64, flat(STEEL)), "AJ282RSF": ("flat", 64, 64, flat(RUST, 4, 0.5)), "AJ282PIF": ("flat", 64, 64, flat(mul(RED, 0.8), 5)),
        # the road
        "AJ282RWL": ("tile", 64, 96, road_wall), "AJ282RST": ("tile", 64, 12, road_step), "AJ282RBA": ("flat", 64, 64, steel_under),
        "AJ282RCE": ("flat", 64, 64, road_ceil), "AJ282RFL": ("flat", 64, 64, road_floor), "AJ282RKB": ("flat", 64, 64, kerb),
        "AJ282RKS": ("tile", 64, 8, kerb_side), "AJ282RCO": ("wall", 64, 2, pipe(STEEL, 2, 32)), "AJ282RLP": ("wall", 16, 6, lamp_side),
        "AJ282RLF": ("flat", 64, 64, lamp_under), "AJ282RSA": ("wall", 6, 3, saddle),
        **{f"AJ282RN{n + 1}": ("wall", 32, 96, road_plate(_phase(s), (str(n + 1),))) for s, n in _TALLY},
        **{f"AJ282RW{k}": ("wall", w, 96, road_plate(_phase(s, w), lines, w, 1.0)) for s, (k, lines, w) in _WAYS.items()},
        # the cellar
        "AJ282CWL": ("tile", 64, 144, cellar_wall(False)), "AJ282CWN": ("tile", 64, 144, cellar_wall(True)),
        "AJ282CRW": ("tile", 64, 96, plain_tile(96)), "AJ282CRN": ("tile", 64, 96, plain_tile(96, True)), "AJ282CRB": ("tile", 64, 96, shaft_break),
        "AJ282CSH": ("tile", 64, 96, plain_tile(96, shaft=True)), "AJ282CSN": ("tile", 64, 96, plain_tile(96, True)),
        "AJ282CRI": ("tile", 64, 32, riser(False)), "AJ282CRJ": ("tile", 64, 32, riser(True)),
        "AJ282CFL": ("flat", 64, 64, cellar_floor(False)), "AJ282CFN": ("flat", 64, 64, cellar_floor(True)),
        "AJ282CLF": ("flat", 64, 64, land_floor(False)), "AJ282CLN": ("flat", 64, 64, land_floor(True)), "AJ282CCN": ("flat", 64, 64, cellar_ceil(True)),
        "AJ282CLD": ("tile", 64, 96, landing_tile(False)), "AJ282CBU": ("wall", 32, 96, on_tile("AJ28HCL", (4, 28, 28, 64), 976 % 64)),
        "AJ282CNT": ("wall", 48, 96, on_tile("AJ28HNS", (1, 14, 47, 74), 1008 % 64)), "AJ282CFW": ("wall", 96, 144, foot_wall),
        "AJ282CRE": ("wall", 208, 224, ramp_wall), "AJ282CRS": ("wall", 160, 128, ramp_side),
        "AJ282CJO": ("wall", 64, 10, joist(False)), "AJ282CJN": ("wall", 64, 10, joist(True)), "AJ282CJF": ("flat", 64, 64, flat(mul(GREEN, 0.75), 6)),
        "AJ282CPI": ("wall", 64, 4, pipe(RED, 4, 64)), "AJ282CPN": ("wall", 64, 4, pipe(RED, 4, 64, now=True)),
        "AJ282CHO": ("tile", 64, 176, hole_edge), "AJ282CHB": ("wall", 64, 64, heap_face(True)), "AJ282CHE": ("wall", 64, 64, heap_face(False)),
        "AJ282CHP": ("flat", 64, 64, heap_top(False)), "AJ282CHW": ("flat", 64, 64, heap_top(True)),
        "AJ282CFE": ("wall", 240, 320, fall_wall(240, 0)), "AJ282CFS": ("wall", 176, 320, fall_wall(176, 240)), "AJ282CFT": ("wall", 112, 96, fall_top),
        # the lane
        "AJ282LWT": ("tile", 64, 256, lane_wall(False)), "AJ282LWN": ("tile", 64, 256, lane_wall(True)), "AJ282LGR": ("flat", 64, 64, weed_ground),
        "AJ282LRL": ("wall", 96, 256, rails(False)), "AJ282LRN": ("wall", 96, 256, rails(True)), "AJ282LSD": ("wall", 96, 256, shop_door),
        "AJ282LWA": ("wall", 64, 256, lane_piece(0, (1, 0), 220)), "AJ282LWB": ("wall", 64, 256, lane_piece(0, (0, 1), 223)),
        "AJ282LWC": ("wall", 64, 256, lane_piece(0, (0, 0), 226)), "AJ282LWE": ("wall", 64, 256, lane_piece(32, (1, 1), 229)),
        "AJ282LNM": ("wall", 256, 256, lane_name), "AJ282LDO": ("wall", 80, 256, loading_door),
        "AJ282LPA": ("wall", 64, 256, plate_piece(16, ("STORES", "2"))), "AJ282LPD": ("wall", 64, 256, plate_piece(0, ("WASH", "HANDS"), WHITE, RED)),
        "AJ282LNN": ("wall", 800, 256, lane_now("n", 1440, 800, (1472, 64, _win(220)), (1600, 64, _win(223)), *((1664 + 64 * k, 64, _win(230 + 3 * k)) for k in range(4)),
                                                (1984, 80, lambda q: _loading(q, True)), (2064, 64, lambda q: _plate(q, True, ("STORES", "2"))), (2144, 64, _win(229)))),
        "AJ282LSN": ("wall", 288, 256, lane_now("s", SOUTH - 1728, 288, (SOUTH - 1728, 64, _birch), (SOUTH - 1664, 64, _win(238)), (SOUTH - 1536, 64, _win(241)))),
        "AJ282LSO": ("wall", 192, 256, lane_now("s", SOUTH - 2240, 192, (SOUTH - 2176, 64, _win(244)))),
        "AJ282LVN": ("wall", 240, 256, lane_now("w", 2208, 240, (2240, 64, _win(226)))), "AJ282LVO": ("wall", 48, 256, lane_now("w", 2544, 48)), "AJ282LBE": ("wall", 16, 256, broken_end),
        **{n: ("wall", w, r2 - r1, shop_wall(n)) for n, (w, (r1, r2), _, _, _) in _SHOP.items()},
        "AJ282LHW": ("wall", 384, 256, halt_wall),
        "AJ282LPU": ("wall", 16, 72, pulley(False)), "AJ282LPV": ("wall", 16, 72, pulley(True)), "AJ282LPF": ("wall", 64, 4, fallen_pipe),
        "AJ282LCS": ("wall", 64, 8, crumb_side), "AJ282LCR": ("flat", 64, 64, crumbs(333)),
        # the way
        "AJ282WDA": ("tile", 64, 128, way_tile), "AJ282WNI": ("wall", 112, 32, blocks), "AJ282WFR": ("wall", 112, 32, strip_frame),
        "AJ282WSD": ("wall", 16, 32, frame_side), "AJ282WFL": ("flat", 64, 64, flat(mul(CREAM, 0.85), 7, 0.1)), "AJ282WBF": ("tile", 64, 17, bench_front),
        "AJ282WBT": ("flat", 64, 64, bench_top), "AJ282WRF": ("wall", 64, 8, rail_front), "AJ282WHK": ("wall", 2, 3, hook_front),
        "AJ282WBR": ("flat", 64, 64, flat((206, 164, 82), 8)), "AJ282WC1": ("wall", 20, 40, coat(0)), "AJ282WC2": ("wall", 20, 40, coat(1)),
        "AJ282WNF": ("wall", 72, 38, notice_front),
        # the store
        "AJ282SSH": ("wall", 128, 80, shelving), "AJ282SLO": ("wall", 128, 80, load(False)), "AJ282SSN": ("wall", 128, 80, shelving_now),
        "AJ282SBK": ("wall", 128, 112, cave_picture(128, niche_back(False), -848 % 64)), "AJ282SBN": ("wall", 128, 112, cave_picture(128, niche_back(True), -848 % 64)),
        "AJ282SBC": ("wall", 16, 112, cave_picture(16, lambda p: p.paint(lambda x, y, o: mul(o, 0.6)), 48)), "AJ282SLI": ("flat", 64, 64, lino(False)),
        "AJ282SLN": ("flat", 64, 64, lino(True)), "AJ282SDR": ("wall", 14, 72, locker_door),
        "AJ282SSG": ("wall", 72, 112, cave_picture(72, big_sign(False), -2788 % 64)), "AJ282SSO": ("wall", 72, 112, cave_picture(72, big_sign(True), -2788 % 64)),
        "AJ282SCK": ("wall", 40, 112, cave_picture(40, clock(False), -892 % 64)), "AJ282SCO": ("wall", 40, 112, cave_picture(40, clock(True), -892 % 64)),
        "AJ282SGB": ("wall", 40, 112, cave_picture(40, goods_board(False), -716 % 64)), "AJ282SGN": ("wall", 40, 112, cave_picture(40, goods_board(True), -716 % 64)),
        "AJ282SLL": ("flat", 64, 64, lid((74, 90, 78), slats=True)), "AJ282SLM": ("flat", 64, 64, lid((78, 80, 62), True, True)),
        "AJ282SCL": ("flat", 64, 64, lid((120, 72, 44))), "AJ282SCM": ("flat", 64, 64, lid((96, 66, 48), True)),
        "AJ282SF1": ("flat", 64, 64, plate_top(501, 2780 % 64, 2796 % 64 + 0)), "AJ282SF2": ("flat", 64, 64, plate_top(511, 2759 % 64, 2775 % 64)), "AJ282SCS": ("wall", 64, 8, crumb_side), "AJ282SFS": ("wall", 64, 24, plate_side(521)),
        "AJ282SFT": ("wall", 64, 24, plate_side(531)), "AJ282SRS": ("wall", 64, 12, soft_side), "AJ282SRH": ("flat", 64, 64, soft_top),
        "AJ282SGT": ("flat", 64, 64, strewn(541, "tile")), "AJ282SGP": ("flat", 64, 64, strewn(551, "paper")),
    }
    for s, now in (("T", False), ("N", True)):
        pics.update({f"AJ282CU{s}": ("tile", 64, 112, under_sill("W", now)), f"AJ282CX{s}": ("wall", 64, 112, under_sill("S", now)),
                     f"AJ282CH{s}": ("wall", 64, 32, lintel(now)), f"AJ282CK{s}": ("wall", 8, 144, jamb(now))})
        for n in range(1, 12):
            pics[f"AJ282C{s}{'0123456789AB'[n]}"] = ("wall", 64, 144, bay_number(str(n), now))
        pics.update({f"AJ282LH{s}": ("wall", 16, 14, hopper_side(now)), f"AJ282LP{s}": ("wall", 8, 256, pipe_side(now)), f"AJ282LB{s}": ("wall", 64, 8, beam_side(now)),
                     f"AJ282SW{s}": ("wall", 32, 6, weigher_side(now)), f"AJ282SP{s}": ("flat", 64, 64, weigher_top(now)), f"AJ282SO{s}": ("wall", 8, 48, weigher_post(now)),
                     f"AJ282SD{s}": ("wall", 18, 18, weigher_head(now)), f"AJ282SZ{s}": ("wall", 64, 80, locker_side(now)), f"AJ282SK{s}": ("wall", 80, 80, lockers(now)),
                     f"AJ282ST{s}": ("wall", 32, 20, trunk_side(now)), f"AJ282SQ{s}": ("wall", 24, 14, case_side(now)), f"AJ282SC{s}": ("tile", 64, 32, counter_front(now))})
    return pics


PICS = _rows()
