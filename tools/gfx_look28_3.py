"""MAP28's look 3, "Rock and timber" (tools/look28.py says what the slots are; PLAN.md "Look: MAP28"): what was cut into
the hill and built by carpenters before the works had brick: hewn rock, heavy timber, plank, iron straps and lanterns."""
import math

from ajarthen import NOW, THEN
from gfx_look28 import K, Pic, cloud, cloud2, from_png, mix, mul, rnd, round_bar, runs, soft, vn, vn2

NAME = "Rock and timber"

ROCK = (106, 107, 112)                   # the hill's (the ravine's grey, as this map shows it)
STAIN = (112, 84, 58)                    # iron out of the rock
OAK = (158, 114, 70)                     # sound timber
DARK = (108, 76, 48)                     # oiled
TAR = (92, 68, 50)                       # the lane's boards
GREY = (130, 125, 114)                   # forty years on
PALE = (108, 104, 96)                    # the lane's boards then
IRON = (60, 62, 68)
RUST = (126, 70, 40)
MOSS = (76, 96, 50)
EARTH = (88, 66, 46)
FRESH = (206, 166, 108)                  # a fresh cut


# =====================================================================================================================
# the brushes: hewn rock, timber
# =====================================================================================================================
def _facet(x, y, cx, cy, seed, per, pery):
    """The hewn face at x, y: (how far its edge is, its numbers i, j, x and y from its middle). Round every per by pery."""
    nx, ny = round(per / cx), round(pery / cy) if pery else 0
    u, v = x / cx, y / cy
    i0, j0 = math.floor(u), math.floor(v)
    a = b = (1e9, 0, 0, 0, 0)
    for j in (j0 - 1, j0, j0 + 1):
        for i in (i0 - 1, i0, i0 + 1):
            p, q = i % nx, j % ny if ny else j
            dx = (u - i - 0.5 - 0.8 * (rnd(p, q, seed) - 0.5)) * cx
            dy = (v - j - 0.5 - 0.8 * (rnd(p, q, seed + 1) - 0.5)) * cy
            t = (dx * dx * (cy / cx) ** 1.2 + dy * dy, p, q, dx, dy)
            if t[0] < a[0]:
                a, b = t, a
            elif t[0] < b[0]:
                b = t
    return math.sqrt(b[0]) - math.sqrt(a[0]), a[1], a[2], a[3], a[4]


def rubble(x, y, seed=1, tone=ROCK, per=64, pery=None, cx=16, cy=12, marks=1.0, stain=0.5):
    """The hill's stone laid dry: every stone its own, dark between them."""
    n = (lambda c, s: vn2(x, y, c, s, per)) if pery == per else (lambda c, s: vn(x, y, c, c * 0.8 if not pery else pery / round(pery / c), s, per))
    X, Y = x + 6 * (n(8, seed + 21) - 0.5) + 2 * (n(3.2, seed + 22) - 0.5), y + 6 * (n(8, seed + 23) - 0.5) + 2 * (n(3.2, seed + 24) - 0.5)
    e, i, j, dx, dy = _facet(X, Y, cx, cy, seed, per, pery)
    a = 6.28 * rnd(i, j, seed + 2)
    k = 1 + 0.020 * (math.cos(a) * dx + math.sin(a) * dy) + 0.26 * (rnd(i, j, seed + 3) - 0.5)
    if marks:
        b = 0.95 + 0.7 * (rnd(i, j, seed + 5) - 0.5)
        u, v = dx * math.cos(b) + dy * math.sin(b), dy * math.cos(b) - dx * math.sin(b)
        s = math.floor(u / 2.4)
        f, m = u / 2.4 - s, i * 31 + j * 7 + s
        if rnd(m, math.floor(v / 6 + 3 * rnd(m, 1, seed + 6)), seed + 4) < 0.42 * marks:
            k *= 0.80 if f < 0.24 else 1.15 if f < 0.48 else 1.0
    if e < 0.8:
        k *= 0.42 + 0.2 * n(4, seed + 7)
    elif e < 1.9:
        k *= 1.22 if dy < 0 else 0.80
    k *= 0.90 + 0.18 * n(1.28, seed + 8) + 0.06 * (rnd(x * K, y * K, seed + 9) - 0.5)
    c = mul(tone, k)
    c = mix(c, mul(STAIN, k), stain * soft((n(12.8, seed + 10) - 0.55) * 4))
    return c


def rock(x, y, seed=1, tone=ROCK, per=64, pery=None, cx=21.34, cy=24, marks=1.0, stain=0.5):
    """The living rock as the pick left it: broad faces that lie each its own way, smaller breaks on them, the pick's long
    strokes across, a crack here and there; no joints."""
    n = (lambda c, s: vn2(x, y, c, s, per)) if pery == per else (lambda c, s: vn(x, y, c, c * 0.8 if not pery else pery / round(pery / c), s, per))
    X, Y = x + 2.4 * (n(6.4, seed + 21) - 0.5), y + 2.4 * (n(6.4, seed + 23) - 0.5)
    if pery:
        cy = pery / max(2, round(pery / cy))
    e, i, j, dx, dy = _facet(X, Y, cx, cy, seed, per, pery)
    e2, i2, j2, ex, ey = _facet(X + 0.30 * Y if not pery else X, Y, cx / 2, cy / 3, seed + 31, per, pery)
    a, b = 6.28 * rnd(i, j, seed + 2), 6.28 * rnd(i2, j2, seed + 32)
    k = 1 + 0.017 * (math.cos(a) * dx + math.sin(a) * dy) + 0.30 * (rnd(i, j, seed + 3) - 0.5)
    k += 0.028 * (math.cos(b) * ex + math.sin(b) * ey) + 0.17 * (rnd(i2, j2, seed + 33) - 0.5)
    if e < 0.9:                                                          # an arris between two faces: lit, or a step's shade
        k *= 1.22 if rnd(i, j, seed + 12) > 0.45 else 0.72
    elif e2 < 0.6:
        k *= 1.13 if ey < 0 else 0.84
    if e < 0.5 and rnd(i + 2 * j, 5, seed + 13) > 0.62:                   # a crack
        k *= 0.42
    if marks:                                                            # the pick: strokes slanting down, all of a face one way
        t = 1.12 + 0.55 * (rnd(i, j, seed + 5) - 0.5)
        u, v = dx * math.sin(t) - dy * math.cos(t), dy * math.sin(t) + dx * math.cos(t)
        s = math.floor(u / 2.6)
        f, m = u / 2.6 - s, i * 31 + j * 7 + s
        if rnd(m, math.floor(v / 11 + 3 * rnd(m, 1, seed + 6)), seed + 4) < 0.50 * marks:
            k *= 0.74 if f < 0.20 else 1.20 if f < 0.42 else 1.0
    k *= 0.88 + 0.20 * n(1.28, seed + 8) + 0.08 * (rnd(x * K, y * K, seed + 9) - 0.5)
    return mix(mul(tone, k), mul(STAIN, k), stain * soft((n(12.8, seed + 10) - 0.55) * 4))


def grain(u, v, tone, seed, old=0.0, knots=True, per=64):
    """Timber's face: u along the grain (round every 64), v across it. old 0..1: grey, its grain standing out, split."""
    v += 1.0 * (vn(u, v, 12.8, 9, seed + 9, per) - 0.5)
    if knots:                                                            # a knot in some of the lengths, the grain round it
        q = math.floor(v / 7)
        ku, kv = per * rnd(q, 1, seed + 3), 7 * q + 3.5
        du = (u - ku + per / 2) % per - per / 2
        r = math.hypot(du / 2.0, v - kv)
        if r < 1.5 and rnd(q, 2, seed + 3) > 0.45:
            return mul(tone, 0.42 if r < 0.7 else 0.62 + 0.2 * r)
    k = 0.74 + 0.34 * vn(u, v, 16, 0.75, seed, per) + 0.16 * vn(u, v, 6.4, 0.5, seed + 1, per) + 0.05 * (rnd(u * K, v * K, seed + 2) - 0.5)
    s = vn(u, v, 12.8, 0.7, seed + 5, per)
    if s > 0.90 - 0.13 * old:
        k *= 0.62 - 0.22 * old                                           # a check, or a split
    elif old and s > 0.70:
        k *= 1.10
    return mul(tone, k)


def beam(u, v, w, tone, seed, old=0.0, soften=1.0, knots=True):
    """A squared timber w across: its arrises lit above, in shade below."""
    c = grain(u, v, tone, seed, old, knots)
    f = 1.34 if v < 0.5 else 1.14 if v < 1.5 else 0.48 if v > w - 0.5 else 0.74 if v > w - 1.5 else 1.0
    return mul(c, 1 + (f - 1) * soften)


def planks(u, v, w, tone, seed, old=0.0, per=64, nails=32, butt=True):
    """Planks w across, running along u: each its own tone, a gap between them, nailed every `nails`, a butt joint each."""
    i = math.floor(v / w)
    t, i = v - i * w, i % max(1, round(per / w))
    off = 64 * rnd(i, 7, seed)
    k = 0.84 + 0.30 * rnd(i, 0, seed)
    if t < 0.5:
        return mul(tone, 0.20)
    if butt:
        d = (u - nails * round(off / nails)) % 64
        if d < 0.5:
            return mul(tone, 0.24)
        k *= 0.92 + 0.16 * (d < 32)
    k *= 1.18 if t < 1 else 0.74 if t > w - 0.5 else 1.0
    if nails:
        d = (u + nails / 2) % nails if not butt else (u + 1.5) % nails
        if d < 0.6 and (abs(t - w * 0.25) < 0.35 or abs(t - w * 0.75) < 0.35):
            return mul(IRON if not old else (84, 54, 38), 0.8)
        if old and d < 1.4 and (abs(t - w * 0.25) < 0.9 or abs(t - w * 0.75) < 0.9):
            k *= 0.72
    return mul(grain(u, t + 11 * i, tone, seed + 11 * i, old, w >= 6, per), k)


def aged(x, y, c, seed, moss=0.5, wet=0.0, per=64, flat=False):
    """Moss and damp in patches."""
    n = (lambda q, s: cloud2(x, y, q, s, per)) if flat else (lambda q, s: cloud(x, y, q, s, per))
    c = mul(c, 1 - 0.30 * soft((n(16, seed) - 0.42) * 4) - wet)
    m = soft((n(12.8, seed + 3) - 0.54) * 7)
    return mix(c, mul(MOSS, 0.6 + 0.8 * vn(x, y, 1.28, 1.2, seed + 5, per)), moss * m)


def iron(x, y, seed=3, now=False):
    if now:
        return mul(mix(RUST, (84, 50, 36), vn(x, y, 3.2, 3, seed)), 0.72 + 0.5 * vn(x, y, 1.28, 1.3, seed + 1))
    return mul(IRON, 0.86 + 0.3 * vn(x, y, 3.2, 3, seed))


def strap(p, x1, y1, x2, y2, now=False, bolts=(), seed=3):
    """An iron strap laid on: its shadow, its edges, its bolts [(x, y)]."""
    p.shadow(x1 + 0.5, y1 + 0.5, x2 + 1.5, y2 + 1.5, 0.55)
    e = 0.5
    p.paint(lambda x, y, o: mul(iron(x, y, seed, now), 1.55 if y < y1 + e or x < x1 + e else 0.55 if y > y2 - e or x > x2 - e else 1.0), (x1, y1, x2, y2))
    for x, y in bolts:
        p.disc(x, y, 0.9, lambda u, v, o, d, x=x, y=y: mul(iron(u, v, seed, now), 1.9 if u + v < x + y else 0.7))


def timber(p, x1, y1, x2, y2, tone, seed, old=0.0, along="x", shade=True):
    """A squared timber laid on the picture."""
    if shade:
        p.shadow(x1 + 1, y1 + 1, x2 + 2, y2 + 2, 0.5)
    if along == "x":
        p.paint(lambda x, y, o: beam(x, y - y1, y2 - y1, tone, seed, old), (x1, y1, x2, y2))
    else:
        p.paint(lambda x, y, o: beam(y, x - x1, x2 - x1, tone, seed, old), (x1, y1, x2, y2))


def slant(p, x1, y1, x2, y2, w, tone, seed, old=0.0, shade=True):
    """A timber or a board w across from one point to another."""
    d = math.hypot(x2 - x1, y2 - y1)
    ca, sa = (x2 - x1) / d, (y2 - y1) / d
    if ca < 0:
        ca, sa, x1, y1 = -ca, -sa, x2, y2

    def f(x, y, o):
        u, v = (x - x1) * ca + (y - y1) * sa, (y - y1) * ca - (x - x1) * sa
        if not -0.2 <= u <= d + 0.2 or abs(v) > w / 2:
            if shade and o and -0.2 <= u - 1 <= d + 0.2 and abs(v - 1.2) < w / 2:
                return mul(o, 0.55)
            return None
        return beam(u, v + w / 2, w, tone, seed, old)
    return p.paint(f, (min(x1, x2) - w, min(y1, y2) - w - 1, max(x1, x2) + w + 2, max(y1, y2) + w + 2) if ca else None)


def fungus(p, x, y, r, seed):
    """Bracket fungus: two or three pale shelves over each other, their shade under them."""
    for k in range(3):
        cx, cy, q = x + r * 0.8 * (rnd(k, 1, seed) - 0.5), y + k * r * 0.75, r * (1 - 0.22 * k)

        def f(u, v, o, cx=cx, cy=cy, q=q):
            d = math.hypot((u - cx) / q, (v - cy) / (q * 0.45))
            if v > cy + q * 0.12:
                return mul(o, 0.5) if o and d < 1.3 and v < cy + q * 0.6 else None
            if d > 1:
                return None
            return mul((214, 190, 142), (1.05 if d > 0.82 else 0.72 + 0.28 * d) * (0.9 + 0.2 * vn(u, v, 1, 1, seed)))
        p.paint(f, (cx - 2 * q, cy - q, cx + 2 * q, cy + q))


def splinters(p, x1, x2, y, deep, seed, tone=FRESH, below=None):
    """A broken end: the picture's rows from y to y + deep torn along the grain; what is over the tear is `below`."""
    def f(x, y_, o):
        t = deep * (0.25 + 0.75 * vn(x, 0, 1.6, 1, seed) * (0.6 + 0.6 * rnd(int(x * 1.25), 3, seed)))
        if y_ < y + t:
            return below if below else mul((34, 28, 24), 0.8 + 0.3 * rnd(x, y_, seed))
        return mul(tone, 0.8 + 0.4 * rnd(int(x * 2), 5, seed)) if y_ < y + t + 1.5 else None
    return p.paint(f, (x1, y, x2, y + deep + 2))


# figures and letters as a carpenter cuts them: strokes on a grid of 4 by 6
STROKES = {"1": [(1, 1, 2, 0, 2, 6), (1, 6, 3, 6)], "2": [(0, 1, 1, 0, 3, 0, 4, 1, 4, 2, 0, 6, 4, 6)], "3": [(0, 0, 4, 0, 2, 2.4, 4, 4, 3, 6, 1, 6, 0, 5)],
           "4": [(3, 6, 3, 0, 0, 4, 4, 4)], "5": [(4, 0, 0, 0, 0, 2.6, 3, 2.4, 4, 4, 3, 6, 0, 6)], "6": [(3.6, 0, 1, 1.6, 0, 4, 1, 6, 3, 6, 4, 4.6, 3, 3, 0.4, 3.4)],
           "S": [(4, 0.6, 3, 0, 1, 0, 0, 1.4, 4, 4.4, 3, 6, 1, 6, 0, 5.4)], "T": [(0, 0, 4, 0), (2, 0, 2, 6)], "O": [(1, 0, 3, 0, 4, 1.5, 4, 4.5, 3, 6, 1, 6, 0, 4.5, 0, 1.5, 1, 0)],
           "R": [(0, 6, 0, 0, 3, 0, 4, 1, 4, 2, 3, 3, 0, 3), (2, 3, 4, 6)], "E": [(4, 0, 0, 0, 0, 6, 4, 6), (0, 3, 3, 3)], "G": [(4, 1, 3, 0, 1, 0, 0, 1.5, 0, 4.5, 1, 6, 4, 6, 4, 3.4, 2.4, 3.4)],
           "D": [(0, 0, 0, 6, 2.6, 6, 4, 4.4, 4, 1.6, 2.6, 0, 0, 0)], "H": [(0, 0, 0, 6), (4, 0, 4, 6), (0, 3, 4, 3)], "I": [(2, 0, 2, 6)], "C": [(4, 1, 3, 0, 1, 0, 0, 1.5, 0, 4.5, 1, 6, 3, 6, 4, 5)],
           "K": [(0, 0, 0, 6), (4, 0, 0, 3.4), (1.2, 2.6, 4, 6)], "A": [(0, 6, 2, 0, 4, 6), (0.8, 4, 3.2, 4)], "N": [(0, 6, 0, 0, 4, 6, 4, 0)], "L": [(0, 0, 0, 6, 4, 6)], " ": []}


def carve(p, s, x, y, h, c, t=0.9, gap=1.6):
    """The word s, letters h high from x, y, in strokes t thick; returns where it ends."""
    q = h / 6
    for ch in s:
        for st in STROKES[ch]:
            for n in range(0, len(st) - 2, 2):
                p.line(x + st[n] * q, y + st[n + 1] * q, x + st[n + 2] * q, y + st[n + 3] * q, c, t)
        x += (4 + gap) * q if ch != "I" else (4 + gap) * q
    return x


def long(s, h, gap=1.6):
    return (len(s) * (4 + gap) - gap) * h / 6


def wood_flat(tone, seed, old=0.0, along="x", w=None, moss=0.0):
    """A flat of timber: one beam's face, or planks w across."""
    def make(out):
        def f(x, y, o):
            u, v = (x, y) if along == "x" else (y, x)
            c = planks(u, v, w, tone, seed, old) if w else grain(u, v, tone, seed, old)
            return aged(x, y, c, seed + 40, moss, flat=True) if moss else c
        return Pic(64, 64).paint(f)
    return make


def beam_side(h, tone, seed, old=0.0, w=64, moss=0.0, knots=True):
    def make(out):
        return Pic(w, h).paint(lambda x, y, o: (lambda c: aged(x, y, c, seed + 40, moss) if moss else c)(beam(x, y, h, tone, seed, old, 1.0, knots)))
    return make


def flat_iron(now):
    return lambda out: Pic(64, 64).paint(lambda x, y, o: iron(x, y, 5, now))


def flat_of(fn):
    return lambda out: Pic(64, 64).paint(lambda x, y, o: fn(x, y))


def post(w, h, tone, seed, old=0.0, foot=10, strap_at=(), moss=0.0, tide=None, knots=True):
    """A standing post from its cap down: its arrises, a wedge under the cap, straps, its foot dark with wet."""
    def make(out):
        p = Pic(w, h).paint(lambda x, y, o: beam(y, x, w, tone, seed, old, 0.15, knots))
        p.paint(lambda x, y, o: mul(o, 0.62 + 0.38 * soft(y / 5)), (0, 0, w, 5))                     # the cap's shade
        p.paint(lambda x, y, o: mul(mix(o, (52, 50, 42), 0.5 * soft((y - h + foot) / foot)), 1 - 0.3 * soft((y - h + foot) / foot)), (0, h - foot, w, h))
        if moss:
            p.paint(lambda x, y, o: mix(o, mul(MOSS, 0.6 + 0.8 * vn(x, y, 1.28, 1.2, seed + 5)), moss * soft((cloud(x, y, 9, seed + 61) - 0.45) * 5) * soft((y - h * 0.4) / (h * 0.4))))
        if tide:
            p.paint(lambda x, y, o: mix(mul(o, 0.74), (66, 72, 48), 0.35) if y > h - tide else mix(o, (206, 200, 180), 0.45 * vn(x, y, 2, 1, seed + 7)) if y > h - tide - 1.5 else None)
        for y in strap_at:
            strap(p, 0, y, w, y + 3, bool(old), [(w * 0.3, y + 1.5), (w * 0.7, y + 1.5)])
        return p
    return make


def lantern(w, h, lit=True):
    """A miner's lantern from any side: an iron roof, four posts, the lit glass with its flame, the oil's base."""
    def make(out):
        now = not lit
        p = Pic(w, h).paint(lambda x, y, o: mul(iron(x, y, 7, now), 1.0))

        def glass(x, y, o):
            d = math.hypot((x - w / 2) / (w * 0.42), (y - h * 0.58) / (h * 0.36))
            if not lit:
                return mul((44, 44, 40), 0.7 + 0.5 * vn(x, y, 2, 2, 9)) if rnd(int(x), int(y), 9) > 0.15 else (92, 96, 88)
            return mix((255, 250, 214), (240, 168, 66), soft(d * 1.05)) if d < 1.5 else (150, 92, 38)
        p.paint(glass, (1, 3.5, w - 1, h - 2.5))
        if lit:
            p.paint(lambda x, y, o: (255, 255, 240) if math.hypot((x - w / 2) / 0.9, (y - h * 0.6) / 2.2) < 1 else None)
        for x in (1, w / 2 - 0.25, w - 1.5):
            if x != w / 2 - 0.25 or w > 8:
                p.rect(x, 3, x + 0.5, h - 2, (44, 42, 42))
        p.rect(0, h * 0.58, w, h * 0.58 + 0.5, (50, 46, 44))
        for y, k in ((0, 1.6), (0.5, 1.1), (2.5, 0.6), (h - 2.5, 1.5), (h - 0.5, 0.5)):
            p.paint(lambda x, yy, o, k=k: mul(o, k), (0, y, w, y + 0.5))
        return p
    return make


# =====================================================================================================================
# THE ROAD: an adit
# =====================================================================================================================
def road_rgb(x, y):
    c = rock(x, y, 11)
    c = mul(c, 1 - 0.30 * soft((10 - y) / 10))
    c = mul(c, 1 - 0.28 * runs(x, y, 71, length=110))                      # water down it
    d = soft((y - 70) / 24)
    c = mix(c, (52, 58, 50), 0.6 * d * (0.4 + 0.6 * vn(x, y, 8, 6, 73)))
    return mix(c, mul(MOSS, 0.8), 0.5 * soft((y - 78) / 14) * soft((vn(x, y, 5.33, 4, 75) - 0.5) * 5))


def road_roof(out):
    """The adit's roof: broken out by the wedge, not dressed: longer faces, darker, wet in the hollows."""
    def f(x, y, o):
        c = rock(x, y, 23, mul(ROCK, 0.80), pery=64, cx=21.34, cy=21.34, marks=0.3, stain=0.8)
        return mul(c, 1 - 0.34 * soft((cloud2(x, y, 21.3, 25) - 0.42) * 4))
    return Pic(64, 64).paint(f)


def road_floor(out):
    """The plank walkway: planks along x, trodden pale in the middle, wet between."""
    def f(x, y, o):
        c = planks(x, y, 8, (140, 106, 70), 31)
        w = cloud2(x, y, 21.3, 33)
        c = mul(c, 1.06 - 0.30 * soft((w - 0.44) * 4))
        return mix(c, (72, 70, 66), 0.25 * soft((cloud2(x, y, 12.8, 35) - 0.5) * 5))
    return Pic(64, 64).paint(f)


def kerb(out):
    """The baulk at the stream: columns 0..8 lie along y, rows 48..56 along x; an iron dog where two lengths meet."""
    def f(x, y, o):
        across = x < 8 and not 48 <= y < 56
        u, v = (y, x) if across else (x, y - 48)
        d = (u - 20) % 64
        if d < 0.5:
            return (30, 26, 22)
        c = beam(u, v % 8, 8, (168, 126, 80), 37)
        if (d < 7 or d > 57.5) and 3.2 < v % 8 < 4.4:
            c = mul(IRON, 1.6 if v % 8 < 3.7 else 0.9)
        return mix(c, (70, 84, 60), 0.3 * soft((vn(u, v, 9.14, 4, 39) - 0.5) * 5))
    return Pic(64, 64).paint(f)


def kerb_side(out):
    return Pic(64, 8).paint(lambda x, y, o: mix(beam(x, y, 8, DARK, 41), (44, 62, 46), 0.8 * soft((y - 2) / 5)))


def number_plate(n):
    """A set's number: a plate of pale wood, 8 by 18, on two nails, the number burnt in."""
    def make(out):
        p = Pic(8, 18).paint(lambda x, y, o: mul(FRESH, (0.90 + 0.16 * vn(y, x, 9, 0.8, 91 + n)) * (1.2 if y < 0.5 or x < 0.5 else 0.6 if y > 17.4 or x > 7.4 else 1)))
        carve(p, str(n), 0.9, 4.4, 8.4, (46, 28, 18), 1.3)
        for y in (1.5, 16):
            p.rect(3.5, y, 4.5, y + 1, (60, 52, 46))
        return p
    return make


_LAMPS = [56, 168] + [496 + 112 * k for k in range(8)] + [1384, 1528, 1640]
_NUMBERS = {112: 1, 384: 2, 664: 3, 888: 4, 1102: 5, 1472: 6}
_PLAIN = [251, 440, 552, 776, 1000, 1224, 1336, 1584]
_OPEN = [(864, 1040), (1264, 1361)]                       # no wall on the stream's side: the landing, the ramp's mouth
_TOP = 84                                                  # under a cap


def _sets():
    ribs, floats = [], []
    for s in sorted(_LAMPS + _PLAIN + list(_NUMBERS)):
        ribs.append((s - 5, 10, 12, "AJ283RCX" if s == 384 else "AJ283RCP"))
        n = _NUMBERS.get(s)
        # (the walkway's post; a number's is square, so that the number is whole on the side he comes by)
        floats.append((s - 5, s + 5, 1, 11 if n else 8, 0, _TOP, "AJ283RPA" if n or s % 3 else "AJ283RPB", "AJ283RCP"))
        if n:                                                                # its number, on a plate each way he comes
            floats += [(s - 6, s - 5, 2, 10, 36, 54, f"AJ283RN{n}", "AJ283RCP"), (s + 5, s + 6, 2, 10, 36, 54, f"AJ283RN{n}", "AJ283RCP")]
        if s != 384 and not any(a - 5 < s < b + 5 for a, b in _OPEN):
            floats.append((s - 5, s + 5, 88, 95, -8, _TOP, "AJ283RPC", "AJ283RCP"))
        if s in _LAMPS:                                                      # the lantern on its hook
            floats += [(s - 1, s + 1, 8, 14, 72, 75, "AJ283IRB", "AJ283IRN"), (s - 4, s + 4, 8, 16, 58, 72, "AJ283RLP", "AJ283IRN")]
    # over the two openings a lintel from post to post, the caps' ends on it
    floats += [(837, 1051, 87, 95, _TOP - 10, _TOP, "AJ283RHD", "AJ283RCX"), (1229, 1361, 87, 95, _TOP - 10, _TOP, "AJ283RHD", "AJ283RCX"),
               (1361, 1371, 88, 95, -8, _TOP, "AJ283RPC", "AJ283RCP")]
    return ribs, floats


_RIBS, _FLOATS = _sets()
ROAD = dict(wall="AJ283RWL", floor="AJ283RFL", kerb="AJ283RKB", kerbside="AJ283RKS", ceil="AJ283RCE", step="AJ283RST", fitting=None,
            ribs=_RIBS, floats=_FLOATS, stair=dict(wall="AJ283ROK", side="AJ283RSR", floor="AJ283RFL", ceil="AJ283RCE"))


# =====================================================================================================================
# THE CELLAR
# =====================================================================================================================
def raw(now):
    """Bare hewn rock, 96 high and round, for the landing, the ramp and under the sill."""
    def make(out):
        def f(x, y, o):
            c = rock(x, y, 45, pery=96)
            if now:
                c = mul(c, 0.94 - 0.30 * soft((cloud(x, y, 16, 47) - 0.45) * 4))
                c = mix(c, mul(MOSS, 0.7 + 0.5 * vn(x, y, 1.28, 1.2, 48)), 0.7 * soft((cloud(x, y, 21.3, 49) - 0.52) * 6))
            return c
        return Pic(64, 96).paint(f)
    return make


def bay(now):
    """The cellar's wall, 64 by 144: the wall-plate under the roof, hewn rock, from 60 down the plank lining behind its rail.
    NOW boards gone and the rock behind them, the others split and soft at the foot, the tide line, fungus."""
    def make(out):
        tone, old = (GREY, 1.0) if now else (OAK, 0.0)
        gone = (3,) if now else ()

        def behind(x, y):
            return mul(rock(x, y, 53), 0.42 if y > 66 else 0.3)

        def f(x, y, o):
            if y < 60:
                c = rock(x, y, 53)
                c = mul(c, 1 - 0.35 * soft((16 - y) / 6))
                if now:
                    c = mul(c, 1 - 0.35 * runs(x, y - 8, 55, length=80))
                    c = mix(c, mul(MOSS, 0.8), 0.6 * soft((cloud(x, y, 16, 57) - 0.55) * 6))
                return c
            i = math.floor(x / 8)
            foot = 144 - (4 + 13 * vn(x, 0, 4, 1, 59) if now else 0)                                  # rotted away from below
            if i in gone and y > 74 + 3 * vn(x, y, 2, 40, 61) or y > foot:
                return behind(x, y)
            c = planks(y, x, 8, tone, 63, old, per=64, nails=0, butt=False)
            for r in (70, 124):                                                                        # nailed to two ledges behind
                if abs(y - r) < 0.5 and (abs(x % 8 - 2) < 0.4 or abs(x % 8 - 6) < 0.4):
                    c = (56, 40, 32)
                elif now and 0 < y - r < 7 * rnd(i, r, 65) and (abs(x % 8 - 2) < 0.6 or abs(x % 8 - 6) < 0.6):
                    c = mix(c, RUST, 0.5)
            if now and y > foot - 2:
                return mul(c, 0.55)
            if not now:
                return mul(c, 1 - 0.34 * soft((y - 122) / 20))
            tide = 112 + 2.5 * vn(x, y, 8, 200, 67)
            if y > tide:
                c = mix(mul(c, 0.72), mul(MOSS, 0.8), 0.25 + 0.4 * vn(x, y, 6.4, 5, 69))
            elif y > tide - 2.5:
                c = mix(c, (212, 208, 190), 0.6 * vn(x, y, 2, 1.5, 71))
            return c
        p = Pic(64, 144).paint(f)
        p.shadow(0, 60, 64, 68, 0.45)
        for y1, y2, s in ((0, 11, 73), (58, 64, 75)):                                              # the wall-plate, the rail
            p.paint(lambda x, y, o: mul(o, 0.55), (0, y2, 64, y2 + 2))
            p.paint(lambda x, y, o: beam(x, y - y1, y2 - y1, mul(tone, 0.92), s, old), (0, y1, 64, y2))
        if now:
            fungus(p, 12, 104, 4.5, 77)
            fungus(p, 50, 92, 3.4, 79)
            p.paint(lambda x, y, o: mix(o, mul(MOSS, 0.7 + 0.5 * vn(x, y, 1.3, 1, 80)), 0.7 * soft((vn(x, y, 8, 9, 81) - 0.55) * 6)), (0, 0, 64, 11))
        else:
            for x in (15, 47):                                                                      # pegs through the plate
                p.disc(x, 5.5, 1.1, lambda u, v, o, d: mul(DARK, 0.6 if d > 0.7 else 1.1))
        return p
    return make


def riser(now):
    """A step of the ramp: a timber tread's nose with its nails, the rock under it."""
    def make(out):
        tone, old = (GREY, 1.0) if now else ((176, 132, 84), 0.0)

        def f(x, y, o):
            if y < 6:
                c = beam(x, y, 6, tone, 83, old)
                if (x % 32) < 0.5:
                    return mul(c, 0.35)
                return mul(IRON, 0.9) if abs(x % 16 - 3) < 0.5 and 2.5 < y < 3.5 else c
            return mul(rock(x, y, 85, mul(ROCK, 0.9)), 0.45 if y < 8 else 0.9)
        return Pic(64, 32).paint(f)
    return make


def riser_low(out):
    """A step of the squeeze stair, 24 high: a plank tread's nose, a riser board."""
    return Pic(64, 24).paint(lambda x, y, o: beam(x, y, 5, (170, 126, 80), 87) if y < 5 else mul(planks(x, y - 5, 9.5, DARK, 89, per=38, nails=0, butt=False), 0.5 if y < 7 else 0.9))


def flag(x, y, now):
    """The cellar's floor: slabs split from the hill, no two alike, their joints packed with grit."""
    X, Y = x + 3 * (vn2(x, y, 8, 91) - 0.5), y + 3 * (vn2(x, y, 8, 92) - 0.5)
    e, i, j, dx, dy = _facet(X, Y, 21.34, 21.34, 93, 64, 64)
    if e < 1.3:
        c = mul((64, 58, 50), 0.7 + 0.4 * vn2(x, y, 1.6, 94))
        return mix(c, mul(MOSS, 0.9), 0.75 * vn2(x, y, 5.33, 95)) if now else c
    k = 0.86 + 0.24 * rnd(i, j, 96)
    k *= (1.16 if dy < 0 else 0.78) if e < 2.2 else 1.0
    c = mul((124, 121, 114), k * (0.84 + 0.18 * cloud2(x, y, 16, 97) + 0.16 * vn2(x, y, 1.6, 98)))
    c = mix(c, (112, 90, 62), 0.30 * soft((cloud2(x, y, 21.3, 99) - 0.45) * 4))                          # earth trodden in
    if now:
        c = mul(mix(c, (76, 70, 56), 0.45), 0.86)
        c = mix(c, mul(MOSS, 0.6 + 0.6 * vn2(x, y, 1.6, 100)), 0.7 * soft((cloud2(x, y, 16, 101) - 0.54) * 7))
    return c


def land_floor(now):
    """The hoist's bay: the slabs, along the car's mouth a drain under loose boards."""
    def make(out):
        def f(x, y, o):
            u = (x - 48) % 64
            if not 5 <= u < 21:
                return flag(x, y, now)
            if u < 7 or u >= 19:
                return beam(y, u - (5 if u < 7 else 19), 2, GREY if now else OAK, 103, now)
            i = math.floor(y / 6.4)
            if (y % 6.4) < 1.0 or now and rnd(i, 3, 105) > 0.68:
                return (22, 22, 22) if u > 8 else (12, 12, 12)
            return mul(grain(u, y, GREY if now else DARK, 107 + i, now), (0.85 + 0.3 * rnd(i, 1, 105)) * (1.2 if y % 6.4 < 1.5 else 0.6 if y % 6.4 > 5.9 else 1))
        return Pic(64, 64).paint(f)
    return make


def lagging(now):
    """The cellar's roof: split logs laid close over the beams, flat side down; NOW two gone, rock and roots through."""
    def make(out):
        tone, old = (mul(GREY, 0.86), 1.0) if now else (mul(DARK, 1.02), 0.0)

        def f(x, y, o):
            w = 64 / 7
            i = math.floor(y / w)
            t = y - i * w + 0.8 * (vn(x, 0, 9.14, 1, 111 + i) - 0.5)
            hole = now and i in (2, 5) and (12 < x + 4 * vn(x, y, 3, 3, 113) < 44 if i == 2 else not 20 < x + 4 * vn(x, y, 3, 3, 113) < 52)
            if t < 0.9 or t > w - 0.3 or hole:
                c = mul(mix(rock(x, y, 115, pery=64), EARTH, 0.5), 0.50 if hole else 0.30)
                return mul(c, 0.5) if hole and (t < 2.4) else c
            c = mul(grain(x, y, tone, 117 + 5 * i, old), (0.62 + 0.55 * math.sin(math.pi * t / w)) * (0.86 + 0.28 * rnd(i, 1, 119)))
            return aged(x, y, c, 121, 0.6, flat=True) if now else c
        p = Pic(64, 64).paint(f)
        if now:
            for k in range(7):
                x, y = (14 + 4 * k, 20.0) if k < 5 else (56 + 3 * (k - 5), 48.0)
                a = 0.0
                for n in range(7):
                    a = 0.6 * a + 2.4 * (rnd(k, n, 123) - 0.5)
                    p.line(x, y, x + a, y + 1.6, (158, 130, 92), 0.7)
                    x, y = x + a, y + 1.6
        return p
    return make


def shaft(now):
    """The hoist's shaft: planks on edge round it, straps down them every 32, their bolts."""
    def make(out):
        tone, old = (GREY, 1.0) if now else (OAK, 0.0)
        p = Pic(64, 96).paint(lambda x, y, o: (lambda c: aged(x, y, c, 131, 0.55) if now else c)(planks(x, y, 12, tone, 133, old, per=96, nails=0, butt=False)))
        for x in (6, 38):
            strap(p, x, 0, x + 4, 96, now, [(x + 2, y + 6) for y in range(0, 96, 12)])
            if now:
                p.paint(lambda u, v, o: mix(o, RUST, 0.4 * vn(u, v, 1.3, 12, 135)), (x - 2, 0, x + 7, 96))
        return p
    return make


def on_rock(name, box):
    """One of the landing's own plates (the call button, the notice) on this rock, a board behind it."""
    def make(out):
        o = from_png(out[f"textures/{name}.png"])
        p = Pic(o.uw, 96).paint(lambda x, y, c: rock(x, y, 45, pery=96))
        x1, y1, x2, y2 = box
        a, b = max(0, x1 - 2.5), min(o.uw, x2 + 2.5)
        p.shadow(a + 1, y1, b + 1.5, y2 + 5, 0.6)
        p.paint(lambda x, y, c: planks(x, y - y1 + 3, 12, OAK, 137, nails=0, butt=False), (a, y1 - 3, b, y2 + 3))
        p.paint(lambda x, y, c: mul(c, 1.3 if y < y1 - 2.5 or x < a + 0.5 else 0.5 if y > y2 + 2.5 or x > b - 0.5 else 1), (a, y1 - 3, b, y2 + 3))
        for j in range(y1 * 2, y2 * 2):
            for i in range(x1 * 2, x2 * 2):
                p.px[j * p.w + i] = o.px[j * o.w + i]
        return p
    return make


def _root(p, x, y, end, seed, t=1.5, tone=(150, 118, 80), wrap=64):
    a = 0.0
    y0 = y
    while y < end:
        a = 0.7 * a + 1.6 * (rnd(int(y), 1, seed) - 0.5)
        k = max(0.5, t * (1 - (y - y0) / (end - y0 + 1)))
        for q in (-wrap, 0, wrap):
            p.line(x + q, y, x + a + q, y + 2.5, mul(tone, 0.75 + 0.4 * rnd(int(y), 2, seed)), k)
        if rnd(int(y), 3, seed) > 0.86 and k > 0.8:
            b = 6 * (rnd(int(y), 4, seed) - 0.5)
            p.line(x, y, x + b, y + 6, mul(tone, 0.8), 0.5)
        x, y = (x + a) % wrap, y + 2.5


def hole_edge(out):
    """The fallen bay's edge, 176 from the sky down: turf, earth and its stones, the hill's rock, last the roof's broken logs."""
    def f(x, y, o):
        turf = 7 + 3 * vn(x, 0, 4, 1, 141)
        bed = 62 + 16 * vn(x, 0, 21.3, 1, 143) + 6 * vn(x, 0, 6.4, 1, 144)
        if y < turf:
            return mul((86, 126, 54), 0.6 + 0.7 * vn(x, y, 1, 4, 145))
        if y > bed:
            c = rock(x, y, 147, mul(ROCK, 0.96), cy=20, marks=0, stain=1.0)
            return mul(c, 0.5) if y < bed + 1 else c
        c = mix((96, 70, 46), (62, 48, 36), soft((y - 8) / 60))
        c = mul(c, 0.76 + 0.46 * cloud(x, y, 12.8, 149))
        e, i, j, dx, dy = _facet(x, y, 8, 7, 151, 64, None)
        if rnd(i, j, 153) > 0.72 and math.hypot(dx, dy * 1.4) < 1.6 + 2 * rnd(i, j, 155):
            c = mul((126, 122, 114), 1.15 if dy < -0.5 else 0.8)
        return mul(c, 0.65) if y < turf + 2 else c
    p = Pic(64, 176).paint(f)
    for i in range(7):                                                      # the logs' ends, broken at their own lengths
        x, h = i * 64 / 7, 8 + 7 * rnd(i, 1, 157)
        p.shadow(x, 176 - h - 1, x + 10, 176 - h + 1.5, 0.6)

        def log(u, v, o, x=x, h=h, i=i):
            t = v - (176 - h) - 2.5 * vn(u, 0, 1.6, 1, 159 + i)
            if t < 0:
                return None
            return mul(FRESH, 0.75) if t < 1 else mul(grain(v, u, GREY, 161 + i, 1.0), 0.55 + 0.6 * math.sin(math.pi * (u - x) / (64 / 7)))
        p.paint(log, (x, 160, x + 64 / 7, 176))
    for k in range(9):
        _root(p, 3 + 7 * k, 8 + 12 * rnd(k, 0, 163), 80 + 92 * rnd(k, 1, 163), 165 + k, 1.8)
    return p


def _lump(p, cx, cy, w, h, a, tone, k, wrap=True):
    """A block of the hill: a broken outline, its upper face lit, its under side dark."""
    ca, sa = math.cos(a), math.sin(a)

    def f(x, y, o):
        u, v = (x - cx) * ca + (y - cy) * sa, (y - cy) * ca - (x - cx) * sa
        t = math.atan2(v / h, u / w)
        r = 0.40 + 0.12 * rnd(math.floor(t * 1.2 + 9), k, 171)
        d = math.hypot(u / w, v / h)
        if d > r:
            return mul(o, 0.55) if o and d < r + 0.10 and v > -h * 0.1 else None
        n = 1.28 if v < -h * 0.12 + 0.12 * u else 0.98 if u < w * 0.12 else 0.70
        return mul(tone, n * (0.86 + 0.28 * vn(x, y, 1.6, 1.6, 173 + k % 5)))
    p.paint(f, (cx - w, cy - w, cx + w, cy + w))


def heap(kind):
    """The fall: "B" the roof's rock in blocks, "E" earth with stones and splintered log in it, "T" its top, "W" with weeds.
    (B, E: the heap's faces are 5 to 11 high and show the picture's first rows: small stones packed from the top down.)"""
    def make(out):
        flat = kind in "TW"
        n = (lambda x, y, c, s: cloud2(x, y, c, s)) if flat else (lambda x, y, c, s: cloud(x, y, c, s))
        p = Pic(64, 64).paint(lambda x, y, o: mul((76, 60, 44), (0.42 if not flat else 0.60) + 0.62 * n(x, y, 9.14, 175)))
        for k in range({"B": 210, "E": 130, "T": 40, "W": 30}[kind]):
            w = (6 + 12 * rnd(k, 1, 177) ** 1.6) if flat else (3.5 + 7 * rnd(k, 1, 177) ** 1.8)
            cx, cy = 64 * rnd(k, 2, 177), 64 * rnd(k, 3, 177)
            tone = mul(mix(ROCK, STAIN, 0.4 * rnd(k, 5, 177)), 0.62 + 0.42 * rnd(k, 4, 177))
            if kind == "E" and k % 3 == 0:
                tone = mul((108, 84, 60), 0.7 + 0.4 * rnd(k, 4, 177))                                      # clods
            for q in (-64, 0, 64):
                for r in (-64, 0, 64) if flat else (0,):
                    if -12 < cx + q < 76 and -12 < cy + r < 76:
                        _lump(p, cx + q, cy + r, w, w * 0.72, 1.2 * (rnd(k, 6, 177) - 0.5), tone, k)
        if kind in "ET":
            for k in range(3):
                x, y = 8 + 18 * k, (14 if flat else 3) + 38 * rnd(k, 1, 179)
                slant(p, x, y, x + 14, y + 12 * (rnd(k, 2, 179) - 0.5), 3, GREY, 181 + k, 1.0)
        if kind == "W":
            _tufts(p, 240, 183)
        return p
    return make


def fall_side(out):
    """The landing's fall, its broken sides: the hill's rock in loose blocks, earth washed down between them, 96 high and round."""
    def f(x, y, o):
        c = rubble(x, y, 189, mul(ROCK, 0.92), pery=96, cx=16, cy=16, marks=0.2, stain=0.8)
        c = mix(c, mul((98, 76, 54), 0.7 + 0.5 * vn(x, y, 3.2, 3, 191)), 0.75 * soft((cloud(x, y, 16, 193) - 0.50) * 6))
        return mix(c, mul(MOSS, 0.8), 0.5 * soft((cloud(x, y, 21.3, 195) - 0.56) * 6))
    return Pic(64, 96).paint(f)


def _tufts(p, n, seed, where=None):
    """Grass from above."""
    for k in range(n):
        cx, cy = where(k) if where else (64 * rnd(k, 1, seed), 64 * rnd(k, 2, seed))
        a, r = 6.28 * rnd(k, 3, seed), 1.5 + 2.5 * rnd(k, 4, seed)
        c = mul((96, 122, 58), 0.6 + 0.6 * rnd(k, 5, seed))
        for q in (-64, 0, 64):
            for s in (-64, 0, 64):
                if -5 < cx + q < 69 and -5 < cy + s < 69:
                    p.line(cx + q, cy + s, cx + q + r * math.cos(a), cy + s + r * math.sin(a), c, 0.5)


def stump(out):
    """What is left of the post under the fall: 12 by 42, its head torn along the grain."""
    p = post(12, 42, GREY, 191, 1.0, foot=20, moss=0.8, tide=30)(out)
    return splinters(p, 0, 12, 0, 13, 193, (176, 150, 108))


def stall(out):
    """The partition between two bays: planks on edge behind a head rail, 24 by 60."""
    p = Pic(24, 60).paint(lambda x, y, o: planks(x, y - 5, 11, OAK, 197, per=66, nails=20, butt=False))
    timber(p, 0, 0, 24, 5, mul(OAK, 0.95), 199, shade=False)
    return p.paint(lambda x, y, o: mul(o, 1 - 0.4 * soft((y - 40) / 20)))


def gutter(now):
    def make(out):
        def f(x, y, o):
            c = mul((46, 46, 44), 0.7 + 0.5 * vn2(x, y, 5.33, 201))
            return mix(c, mul(MOSS, 0.7), 0.8 * vn2(x, y, 8, 203)) if now else mix(c, (70, 84, 96), 0.45 * soft((vn2(x, y, 6.4, 205) - 0.4) * 4))
        return Pic(64, 64).paint(f)
    return make


def gutter_side(out):
    return Pic(64, 8).paint(lambda x, y, o: mul(rock(x, y, 207), 0.6))


_BEAMS = (696, 776, 860)                                    # the roof beams (along y), a post at each end
S_, N_ = 3152, 3344                                         # the cellar's long walls


def _frame(now):
    """The timber frame: posts 12 square at the walls (hung bodies: they stand within 12 of the wall, no way is narrower),
    beams over the room, corbels; the tin over each fitting with its lantern."""
    t = "N" if now else "T"
    post_, side, flat, tin = f"AJ283CP{t}", f"AJ283CB{t}", f"AJ283CY{t}", f"AJ283IR{'R' if now else 'N'}"
    out = []
    for x in _BEAMS:
        fell = now and x == 696                              # NOW the first beam broke in the middle, its south post went
        for lamp in (700, 860):                              # the tin that covers the fitting on both sides of the beam
            if abs(lamp - x) < 16:
                out += [((lamp - 16, 3232, x - 6, 3264), (140, 144), tin, tin), ((x + 6, 3232, lamp + 16, 3264), (140, 144), tin, tin)]
                if fell:
                    out += [((x - 6, 3232, x + 6, 3264), (140, 144), tin, tin)]
        out.append(((x - 6, 3276 if fell else S_, x + 6, N_), (132, 144), side, flat))
        for wall in "sn":
            if fell and wall == "s":
                continue
            y1, y2 = (S_, S_ + 12) if wall == "s" else (N_ - 12, N_)
            c1, c2 = (S_ + 12, S_ + 26) if wall == "s" else (N_ - 26, N_ - 12)
            out += [((x - 6, y1, x + 6, y2), (0, 132), post_, flat), ((x - 5, c1, x + 5, c2), (122, 132), side, flat)]
        if x in (696, 860) and not fell:
            ln = "AJ283CLX" if now else "AJ283CLN"
            y = 3248
            out += [((x - 1, y - 1, x + 1, y + 1), (126, 132), "AJ283IRB", tin), ((x - 5, y - 5, x + 5, y + 5), (110, 126), ln, tin)]
    if not now:
        out.append(((692, S_ + 12, 696, S_ + 32), 60, "AJ283CST", flat))
    return out


_FALLEN = [((690, S_, 702, S_ + 12), (0, 42), "AJ283CPS", "AJ283CPE"),                                # the post's stump
           ((692, 3164, 704, 3180), dict(z=34, rise=-0.55), "AJ283CBN", "AJ283CYN"), ((692, 3180, 704, 3196), dict(z=25, rise=-0.55), "AJ283CBN", "AJ283CYN"),
           ((692, 3196, 704, 3224), 13, "AJ283CBN", "AJ283CYN")]
_CELLAR = dict(wall="AJ283CWL", raw="AJ283ROK", plain="AJ283ROK", shaft="AJ283CSH", riser="AJ283CRI", floor="AJ283CFL", landfloor="AJ283CLF",
               ceil="AJ283CCE", rampceil="AJ283RCE")
CELLAR = {
    THEN: dict(_CELLAR, button="AJ283CBU", notice="AJ283CNT",
               bodies=[((624, 3316, 880, 3323), -4, "AJ283CGS", "AJ283CGT")] + _frame(False),
               # (from the landing's floor) the headframe at the hoist's mouth, two beams under the landing's roof
               landing=[((880, 3030, 890, 3040), (0, 84), "AJ283RPA", "AJ283RCP"), ((880, 3040, 890, 3104), (84, 96), "AJ283RHD", "AJ283RCP"),
                        ((880, 3030, 890, 3040), (84, 96), "AJ283RHD", "AJ283RCP"),
                        ((784, 2972, 1056, 2982), (84, 96), "AJ283RHD", "AJ283RCX"), ((944, 3110, 1056, 3120), (84, 96), "AJ283RHD", "AJ283RCX"),
                        ((944, 3110, 954, 3120), (0, 84), "AJ283RPB", "AJ283RCX"), ((784, 2972, 791, 2982), (0, 84), "AJ283RPA", "AJ283RCX")]),
    NOW: dict(_CELLAR, wall="AJ283CWN", fallside="AJ283CFB", raw="AJ283RKN", plain="AJ283RKN", shaft="AJ283CSN", riser="AJ283CRJ", floor="AJ283CFN", landfloor="AJ283CLO",
              ceil="AJ283CCN", rampceil="AJ283CCN", hole="AJ283CHO", light=142, heap=dict(B="AJ283CHB", E="AJ283CHE", T="AJ283CHT", W="AJ283CHW"),
              bodies=[((624, 3316, 784, 3323), -4, "AJ283CGS", "AJ283CGN"), ((848, 3316, 880, 3323), -4, "AJ283CGS", "AJ283CGN")] + _frame(True) + _FALLEN)}


# =====================================================================================================================
# THE LANE: the backs of the works, boarded
# =====================================================================================================================
EAVE, SILL, PLINTH = 8, 200, 208          # the capping's foot; the ground sill's timber; where the rubble plinth begins
WHITE = (196, 190, 170)                    # the windows' old paint


def lane_rgb(x, y, phase=0, now=False, gone=()):
    """The wall at x, y: capping, weatherboards 8 deep lapped over each other, a cover strip every 64, the ground sill, the
    plinth of the hill's rubble. gone: [(x1, x2, first course, last)] where the boards are off: the studs and the dark."""
    X = x + phase
    if y < EAVE:
        c = beam(X, y, 5, mul(GREY, 0.9) if now else DARK, 211, now) if y < 5 else mul(TAR if not now else GREY, 0.36)
        return mix(c, mul(MOSS, 0.9), 0.7 * soft((vn(X, y, 8, 5, 213) - 0.5) * 5)) if now else c
    if y >= PLINTH:
        c = rubble(X, y, 215, mul(ROCK, 0.96), cx=16, cy=12, marks=0.4, stain=0.7)
        c = mul(c, 0.55 + 0.45 * soft((y - PLINTH) / 4))
        c = mix(c, (60, 60, 56), 0.35 * soft((y - 236) / 20))
        return mix(c, mul(MOSS, 0.6 + 0.7 * vn(X, y, 1.28, 1.2, 217)), 0.8 * soft((cloud(X, y, 16, 219) - 0.62 + (y - PLINTH) / 160) * 6)) if now else c
    if y >= SILL:
        return beam(X, y - SILL, PLINTH - SILL, mul(GREY, 0.86) if now else DARK, 221, now)
    j = math.floor((y - EAVE) / 8)
    v = y - EAVE - 8 * j
    for a, b, j1, j2 in gone:
        ea, eb = a + 5 * rnd(j, 1, 223), b - 5 * rnd(j, 2, 223)
        if j1 <= j <= j2 and ea < x < eb:
            if ea > x - 1 or eb < x + 1:                                     # the broken ends, still nailed
                return mul(GREY, 0.45)
            if (X - 2) % 32 < 5:
                return mul(beam(y, (X - 2) % 32, 5, GREY, 225, 1.0), 0.46 if j > j1 else 0.30)
            return mul((40, 36, 34), 0.45 + 0.5 * vn(X, y, 8, 9, 227) + 0.3 * (y > 180))
    if X % 64 < 4:                                                           # the strip over the butt joints
        c = beam(y, X % 64, 4, mul(GREY, 1.04) if now else mul(TAR, 1.12), 229, now)
        c = mul(IRON, 0.9) if abs(y % 32 - 12) < 0.4 and abs(X % 64 - 2) < 0.4 else c
        return mul(c, 0.75) if v < 0.8 else c
    q = j % 24
    tone = mul(mix(PALE, (122, 116, 104), rnd(q, 3, 231)) if now else TAR, 0.84 + 0.32 * rnd(q, 1, 231))
    lift = 1.2 * rnd(q, 4, 233) * soft((math.sin((X + 64 * rnd(q, 5, 233)) * math.pi / 32) - 0.2) * 1.5) if now else 0.0       # sprung at its lower edge
    c = grain(X, v + 13 * q, tone, 235 + q, 0.55 if now else 0.0, knots=True)
    k = 0.30 if v < 0.9 + lift else 0.62 if v < 1.8 + 1.6 * lift else 0.86 + 0.045 * v
    if v > 7.4:
        k = 1.32
    if 4 <= X % 64 < 5.5:
        k *= 0.62
    c = mul(c, k)
    if abs((X - 2) % 32 - 2.5) < 0.4 and abs(v - 5.5) < 0.4:
        return mul((150, 148, 142) if not now else (90, 54, 38), 0.8)
    if now:
        if abs((X - 2) % 32 - 2.5) < 0.7 and 5.5 < v:
            c = mix(c, RUST, 0.5)
        c = mul(c, 1 - 0.26 * runs(X, y - EAVE, 237, length=130))
        c = mix(c, mul(MOSS, 0.9), 0.55 * soft((cloud(X, y, 21.3, 239) - 0.72 + y / 640) * 6))
    else:
        c = mul(c, 1 - 0.22 * runs(X, y - EAVE, 237, length=100))
    return c


def lane_wall(now):
    return lambda out: Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y, 0, now))


def _casement(p, x1, top, x2, sill, lit, now, seed, cols=3, rows=4, shut=True):
    """A small-paned timber window in the boards: a hood board, painted frame and bars, a sill; plank shutters hooked back
    beside it (NOW one hangs by a hinge)."""
    paint_ = WHITE if not now else (150, 144, 128)
    old = 1.0 if now else 0.0
    w = 11
    for side in (0, 1) if shut else ():                                            # the shutters
        a = x1 - 3.5 - w if side == 0 else x2 + 3.5
        tone = (70, 92, 84) if not now else (112, 116, 106)
        if now and side == 1:                                                      # fallen off its upper hinge
            slant(p, a + w * 0.35, top + 8, a + w * 1.05, sill + 8, w, tone, seed + 31, 1.0)
            for v in (0.2, 0.8):
                px, py = a + w * (0.35 + 0.7 * v), top + 8 + (sill - top) * v
                slant(p, px - w * 0.45, py + 1, px + w * 0.45, py - 1, 3, mul(tone, 0.9), seed + 33, 1.0)
            strap(p, a, top + 7, a + 5, top + 9, True)
            continue
        p.shadow(a + 1, top + 1, a + w + 2, sill + 2, 0.5)
        p.paint(lambda x, y, o: planks(y, x - a, w / 3, tone, seed + 31 + side, old, per=w, nails=0, butt=False), (a, top, a + w, sill))
        for v in (0.18, 0.78):
            y = round((top + (sill - top) * v) * 2) / 2
            timber(p, a, y, a + w, y + 3.5, mul(tone, 1.08), seed + 35, old, shade=False)
            strap(p, a if side else a + 3, y + 1, a + 8 if side else a + w, y + 2.5, now, [(a + w / 2, y + 1.75)])
    p.paint(lambda x, y, o: mul(paint_, 0.9), (x1 - 3, top - 3, x2 + 3, sill))
    p.paint(lambda x, y, o: mul(grain(y, x, paint_, seed, old, False), 1.12 if x < x1 - 2.5 else 0.7 if x > x2 + 2.5 else 1), (x1 - 3, top - 3, x2 + 3, sill))
    gw, gh = (x2 - x1) / cols, (sill - top) / rows

    def f(x, y, o):
        u, v = x - x1, y - top
        i, j = min(cols - 1, math.floor(u / gw)), min(rows - 1, math.floor(v / gh))
        fu, fv = u - i * gw, v - j * gh
        if fu < 0.6 or fu > gw - 0.6 or fv < 0.6 or fv > gh - 0.6 or abs(u - (x2 - x1) / 2) < 1.2 and cols % 2 == 0:
            return mul(paint_, (1.0 if fv > gh - 0.6 or fu < 0.6 else 0.66) * (0.80 if not now else 0.72))
        n = rnd(i, j, seed)
        shade = 0.55 if v < 2 or u < 1.6 else 1.0                                  # the frame's shade on the glass
        if now:
            star = math.hypot(fu - gw * (0.3 + 0.4 * n), fv - gh * 0.5) + 2.2 * (vn(x, y, 2, 2, seed + 1) - 0.5)
            if n < 0.70 and star < 1.6 + 4.5 * rnd(i, j, seed + 2):
                return mul((20, 18, 18), 0.6 + 0.6 * vn(x, y, 3, 3, seed))
            return mul((96, 104, 96), shade * (0.6 + 0.5 * vn(x, y, 4, 4, seed + 3)))
        if lit:
            k = 0.86 + 0.28 * vn(x, y, 14, 18, seed + 5) - 0.10 * n
            d = math.hypot((x - x1 - (x2 - x1) * 0.55) / 9, (y - top - (sill - top) * 0.32) / 9)
            c = mix((255, 236, 176), (242, 176, 88), soft(d * 0.8))
            shelf = v > (sill - top) * 0.70 + 3 * (rnd(int(u / 4), 3, seed) > 0.5) + 2 * (rnd(int(u / 4), 4, seed) > 0.6)
            return mul(mul(c, k * shade), 0.42 if shelf else 1.0)                   # what stands on the bench inside
        c = mul((46, 56, 70), shade * (0.75 + 0.5 * rnd(i, j, seed + 6)))
        return mix(c, (122, 138, 158), 0.4) if abs(fu + fv - gw * 0.8) < 0.7 else c
    p.paint(f, (x1, top, x2, sill))
    timber(p, x1 - 6, top - 8, x2 + 6, top - 3, mul(DARK if not now else GREY, 1.1), seed + 41, old)
    timber(p, x1 - 5, sill, x2 + 5, sill + 4, mul(paint_, 0.98), seed + 43, old)
    if now:
        p.paint(lambda x, y, o: mix(o, mul(MOSS, 0.9), 0.7 * soft((vn(x, y, 5, 4, seed + 45) - 0.4) * 5)), (x1 - 5, sill, x2 + 5, sill + 4))


def lane_piece(w, phase, now, lit=(0, 0), seed=240, gone=(), upper=True, lower=True):
    def make(out):
        p = Pic(w, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now, gone))
        c = w / 2 + 1
        if lower:
            _casement(p, c - 14, 118, c + 14, 172, lit[0], now, seed)
        if upper:
            _casement(p, c - 11, 40, c + 11, 74, lit[1], now, seed + 50, 3, 3, shut=False)
        for a, b, j1, j2 in gone:                                                # one of the boards hangs by a nail beside the gap
            y = EAVE + 8 * j1
            slant(p, a + 7, y + 8 * (j2 - j1) + 9, b - 1, y + 5, 7, PALE, seed + 61, 1.0)
        return p
    return make


def _door(p, x1, top, x2, foot, now, seed, bar=True, tone=None):
    """A plank door in its timber frame: strap hinges, ledges' nails, a bar across it with a padlock."""
    tone, old = tone or (mul(OAK, 0.86) if not now else GREY), 1.0 if now else 0.0
    p.shadow(x1 - 6, top - 7, x2 + 8, top + 3, 0.5)
    timber(p, x1 - 5, top, x1, foot, mul(DARK if not now else GREY, 1.0), seed + 1, old, "y")
    timber(p, x2, top, x2 + 5, foot, mul(DARK if not now else GREY, 1.0), seed + 2, old, "y")
    timber(p, x1 - 8, top - 7, x2 + 8, top, mul(DARK if not now else GREY, 1.05), seed + 3, old)

    def f(x, y, o):
        ragged = foot - (3 + 9 * vn(x, 0, 3, 1, seed + 4) if now else 0.5)
        if y > ragged:
            return (18, 16, 15)
        i = math.floor((x - x1) / 7)
        c = planks(y, x - x1, 7, tone, seed + 5, old, per=70, nails=0, butt=False)
        if now and i == 4 and y > top + (foot - top) * (0.55 + 0.1 * rnd(int(x), 1, seed + 6)):
            return (22, 19, 18)                                                # a plank gone at the foot
        return mul(c, 0.5 if y < top + 2.5 or x < x1 + 1.5 else 1 - 0.3 * soft((y - foot + 14) / 14))
    p.paint(f, (x1, top, x2, foot))
    for y in (top + 10, foot - 20):
        strap(p, x1 - 2, y, x2 - 9, y + 3.5, now, [(x1 + 4 + 7 * k, y + 1.75) for k in range(int((x2 - x1 - 14) / 7) + 1)], seed)
        p.disc(x2 - 9, y + 1.75, 2.4, lambda u, v, o, d: mul(iron(u, v, seed, now), 1.4 if d > 0.6 else 0.9))
    if bar:
        y = (top + foot) / 2 + 2
        strap(p, x1 - 4, y, x2 + 4, y + 3, now, [(x1 - 1.5, y + 1.5), (x2 + 1.5, y + 1.5)], seed)
        p.shadow(x2 - 8, y + 3, x2 - 1, y + 11, 0.5)
        p.paint(lambda u, v, o: mul((168, 134, 60) if not now else RUST, 1.3 if u < x2 - 8 or v < y + 4 else 0.7 if u > x2 - 3.5 else 1), (x2 - 8.5, y + 3.5, x2 - 3, y + 9.5))
        p.rect(x2 - 6, y + 5.5, x2 - 5.5, y + 7.5, (30, 26, 22))
    if now:
        p.paint(lambda x, y, o: mix(o, RUST, 0.55 * runs(x, y - top - 13, seed + 7, length=70)), (x1, top + 13, x2, foot - 12))


def loading(phase, now):
    """Two doors over each other, 80 wide: the store's below, the loading door onto the gallery (its floor 114 up)."""
    def make(out):
        p = Pic(80, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now, [(4, 20, 8, 13)] if now else ()))
        _door(p, 18, 66, 62, 142, now, 251, bar=False, tone=(98, 116, 104) if not now else (124, 128, 118))
        for x in (30, 43):                                                      # (two leaves, their rings)
            p.disc(x + 3, 108, 2.2, lambda u, v, o, d: mul(iron(u, v, 5, now), 1.5) if d > 0.55 else None)
        p.rect(39.5, 68, 40, 141.5, (22, 20, 20))
        _door(p, 19, 166, 61, 256, now, 261)
        return p
    return make


def door_piece(phase, now):
    """A plank door alone, 64 wide, a lamp's iron arm over it."""
    def make(out):
        p = Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now, [(8, 52, 6, 9)] if now else ()))
        _door(p, 13, 162, 53, 256, now, 271)
        _casement(p, 24, 40, 44, 68, 0, now, 281, 3, 2, shut=False) if not now else None
        return p
    return make


def sign_piece(phase, now, lines):
    """A painted board on the wall: letters cut and filled white; NOW hung by one end, the paint gone but for the cuts."""
    def make(out):
        p = Pic(64, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, now))
        q = Pic(52, 25)
        ground = (44, 66, 92) if not now else (118, 118, 110)
        q.paint(lambda x, y, o: planks(x, y, 12.5, ground, 291, 1.0 if now else 0.0, per=50, nails=0, butt=False))
        q.paint(lambda x, y, o: mul(DARK if not now else GREY, 1.25 if y < 0.5 or x < 0.5 else 0.6) if min(x, y, 52 - x, 25 - y) < 1.5 else None)
        ink = (232, 226, 204) if not now else (92, 90, 84)
        for n, s in enumerate(lines):
            h = 7
            carve(q, s, (52 - long(s, h)) / 2, 3.5 + 10.5 * n, h, ink, 1.1)
        a = 0.16 if now else 0.0
        ca, sa = math.cos(a), math.sin(a)
        x0, y0 = 8, 138

        def f(dark):
            def g(x, y, o):
                u, v = x - x0 - 1.5 * dark, y - y0 - 1.5 * dark
                u, v = u * ca + v * sa, v * ca - u * sa
                if not (0 <= u < 52 and 0 <= v < 25):
                    return None
                return mul(o, 0.5) if dark else q.px[int(v * 2) * q.w + int(u * 2)][:3]
            return g
        p.paint(f(True)).paint(f(False))
        for x in (11, 56) if not now else (11,):
            p.disc(x, y0 + 3 + (x - 11) * sa, 1, lambda u, v, o, d: mul(IRON, 1.8 if d < 0.5 else 1))
        return p
    return make


def ivy(w, phase, seed=301):
    """The boards NOW under ivy from the ground: stems, then leaves over them, each with its own light."""
    def make(out):
        p = Pic(w, 256).paint(lambda x, y, o: lane_rgb(x, y, phase, True, [(20, 58, 9, 12)]))
        for k in range(int(w / 7)):
            x, y, a = w * (0.1 + 0.8 * rnd(k, 0, seed)), 256.0, 0.0
            top = 50 + 130 * rnd(k, 1, seed)
            while y > top:
                a = 0.8 * a + 1.3 * (rnd(k, int(y), seed + 1) - 0.5)
                p.line(x, y, x + a, y - 4, (84, 68, 48), 1.0)
                x, y = min(w - 3, max(3, x + a)), y - 4
        leaves = []
        for k in range(int(w * 24)):
            x, y = w * rnd(k, 2, seed), 256 - 220 * rnd(k, 3, seed) ** 1.3
            dens = (0.30 + 0.95 * vn(x, y, 16, 26, seed + 5, w)) * min(1.0, min(x, w - x) / 9) * (1.15 - 0.75 * (256 - y) / 220)
            if rnd(k, 4, seed) < dens * 1.1:
                leaves.append((y, x, k))
        for y, x, k in sorted(leaves, reverse=True):
            tone = mul(mix((52, 80, 40), (108, 138, 64), rnd(k, 5, seed)), 0.65 + 0.5 * rnd(k, 6, seed))
            r = 1.5 + 1.5 * rnd(k, 7, seed)

            def leaf(u, v, o, d, tone=tone, cx=x, cy=y, r=r):
                if d > 0.72 + 0.28 * math.cos(3 * math.atan2(v - cy, u - cx) + 1.5):
                    return mul(o, 0.55) if d < 0.9 and o else None
                return mul(tone, 1.25 if u + v < cx + cy - r * 0.3 else 0.85)
            p.disc(x, y, r, leaf)
        return p
    return make


def rails(now):
    """The hoist's wall, 96 wide: the road's mouth (THEN, 64..160 down) in its timber frame, the guide rails under it."""
    def make(out):
        p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 16, now))
        old, tone = (1.0, GREY) if now else (0.0, OAK)
        if not now:
            timber(p, 0, 52, 96, 64, tone, 311)
            timber(p, 0, 160, 96, 167, tone, 313)
        c = (112, 74, 48) if now else (76, 80, 86)
        for x in (0, 56):
            def f(u, v, o, x=x):
                t = u - x
                k = 1.5 if t < 1 else 0.45 if 3 < t < 5 else 0.7 if t > 7.2 else 1.0
                return mul(mul(c, k * (0.85 + 0.3 * vn(u, v, 2, 6, 315))), 0.55 if v % 24 < 0.8 else 1)
            p.shadow(x + 6, 168, x + 11, 256, 0.5)
            p.paint(f, (x, 167, x + 8, 256))
            for y in range(172, 256, 26):
                strap(p, max(0, x - 2), y, x + 10, y + 3, now, [(x + 9, y + 1.5)])
        p.paint(lambda x, y, o: mul((204, 168, 62) if (x + y) % 12 < 6 else (40, 36, 34), 0.95) if not now else
                mix(mul((150, 126, 70) if (x + y) % 12 < 6 else (60, 50, 44), 0.8), o, 0.45), (8, 170, 56, 176))
        if not now:
            p.shadow(12, 182, 55, 207, 0.55)
            p.paint(lambda x, y, o: planks(x, y - 181, 12, (206, 192, 152), 317, per=48, nails=0, butt=False), (11, 181, 53, 205))
            for n, s in enumerate(("GOODS", "HOIST")):
                carve(p, s, 32 - long(s, 7) / 2, 184 + 10.5 * n, 7, (52, 36, 26), 1.1)
        else:
            p.paint(lambda x, y, o: mul(o, 1.18), (11, 181, 53, 205))                       # (where the board hung)
            for x in (12, 51):
                p.rect(x, 184, x + 1, 185, (40, 30, 26))
            p.paint(lambda x, y, o: mix(o, RUST, 0.45 * runs(x, y - 176, 319, 64, 2.0, 80)), (0, 176, 70, 256))
        return p
    return make


def shop_door(out):
    """The shop's locked door in the boards: the level's own steel leaf (AJBO0096, its lowest 96) in a timber frame."""
    leaf = from_png(out["textures/AJBO0096.png"])
    p = Pic(96, 256).paint(lambda x, y, o: lane_rgb(x, y, 32, False))
    for j in range(96 * 2):
        for i in range(p.w):
            p.px[(320 + j) * p.w + i] = leaf.px[(leaf.h - 192 + j) * leaf.w + i]
    timber(p, 0, 149, 96, 160, OAK, 321, shade=False)
    p.shadow(0, 160, 96, 162, 0.5)
    for x in (10, 86):
        p.disc(x, 154.5, 1.6, lambda u, v, o, d: mul(IRON, 1.7 if d < 0.5 else 0.9))
    return p


def spout(now):
    """A wooden downpipe, 5 square: four boards, straps round it."""
    def make(out):
        tone, old = (mul(GREY, 0.95), 1.0) if now else (mul(DARK, 1.1), 0.0)
        p = Pic(8, 256).paint(lambda x, y, o: beam(y, x % 5, 5, tone, 323, old, 1.0))
        for y in range(10, 256, 44):
            strap(p, 0, y, 8, y + 3, now)
        return p
    return make


def deck_side(now, h=6):
    """The gallery's edge: the joist and the planks' ends over it."""
    def make(out):
        tone, old = (GREY, 1.0) if now else (OAK, 0.0)

        def f(x, y, o):
            if y < 2:
                return mul(tone, (0.35 if x % 8 < 0.5 else 1.25 if y < 0.5 else 0.95) * (0.85 + 0.3 * rnd(int(x // 8), 1, 325)))
            return mul(beam(x, y - 2, h - 2, mul(tone, 0.9), 327, old), 0.6 if y < 2.5 else 1)
        return Pic(64, h).paint(f)
    return make


def block(now):
    """The tackle under the hoist's beam, 16 by 72, masked: a wooden block, its sheave, the rope, the hook."""
    def make(out):
        p = Pic(16, 72)
        metal = RUST if now else IRON
        p.bevel(7, 0, 9, 4, metal)
        wood = GREY if now else OAK
        p.paint(lambda x, y, o: mul(wood, (1.3 if x + y < 11 else 0.7 if x + y > 19 else 1) * (0.85 + 0.3 * vn(y, x, 9, 1, 331)))
                if math.hypot((x - 8) / 5, (y - 9.5) / 6.5) < 1 else None)
        p.rect(7, 4, 9, 15, (36, 32, 30))
        p.disc(8, 9.5, 1.4, lambda x, y, o, d: mul(metal, 1.6 if d < 0.6 else 1))
        rope = (176, 150, 104) if not now else (124, 110, 86)
        end = 22 if now else 58
        p.paint(lambda x, y, o: mul(rope, 0.66 + 0.5 * (((x - y * 0.7) % 2) < 1)), (7.2, 15, 8.8, end))
        if not now:
            p.paint(lambda x, y, o: mul(rope, 0.66 + 0.5 * (((x - y * 0.7) % 2) < 1)), (12, 8, 13.2, 40))
            p.bevel(6.5, 58, 9.5, 61, metal)
            for a in range(0, 27):
                t = a / 26 * 4.4 - 0.6
                p.disc(7.4 + 2.7 * math.cos(t), 66 + 2.7 * math.sin(t), 0.75, mul(metal, 1.6))
            p.rect(8, 60, 9, 65, mul(metal, 1.4))
        return p
    return make


def lane_ground(out):
    """The lane's own paving NOW: earth over it, grass in its cracks."""
    b = from_png(out["textures/AJQAS.png"])
    q = Pic(64, 64)
    for j in range(q.h):
        for i in range(q.w):
            q.px[j * q.w + i] = b.px[(j % b.h) * b.w + i % b.w]
    q.paint(lambda x, y, o: mix(mix(mul(o, 1.12), (112, 98, 76), 0.42 * soft((cloud2(x, y, 21.3, 341) - 0.38) * 3)), mul(MOSS, 0.9),
                                0.6 * soft((cloud2(x, y, 12.8, 343) - 0.58) * 6)))

    def crack(k):
        a, b_ = 64 * rnd(k, 8, 345), math.floor(3 * rnd(k, 9, 345))
        c = (11 + 21 * b_ + 7 * math.sin(a / 64 * 2 * math.pi + 2 * b_) + 2 * (rnd(k, 10, 345) - 0.5)) % 64
        return (a, c) if b_ != 1 else (c, a)
    _tufts(q, 170, 347, crack)
    return q


def _spout(x, now, wall):
    t = "N" if now else "T"
    a, b, h1, h2 = (2587, 2592, 2582, 2592) if wall == "n" else (2208, 2213, 2208, 2218)
    flat = "AJ283WFN" if now else "AJ283WFT"
    pipe = [((x, a, x + 5, b), (0, 236), "AJ283LS" + t, flat)]
    return [((x - 4, h1, x + 9, h2), (234, 246), "AJ283LG" + t, flat)] + pipe


GX1, GX2, GY, GZ = 1936, 2112, 2564, 108                    # the gallery: over the loading door's foot, 28 deep


def _strut(x, t, flat, steps=range(18)):
    """A knee brace from the wall up to the gallery's edge: one slanting timber, in steps too small to be seen."""
    return [((x, 2591 - k, x + 5, 2592 - k), (72 + 2 * k, 80 + 2 * k), "AJ283LP" + ("G" if t == "T" else "H"), flat) for k in steps]


def _gallery(now):
    t = "N" if now else "T"
    flat, deck = "AJ283WF" + t, "AJ283LQ" + t
    x2 = 2018 if now else GX2
    out = [((GX1, GY, x2, 2592), (GZ, GZ + 6), "AJ283LE" + t, deck)]
    for x in (1942, 2021, 2101) if not now else (1942, 2008):
        out += _strut(x, t, flat)
    posts = [GX1, 1980, 2024, 2068, GX2 - 4] if not now else [GX1, 1980]
    for x in posts:
        out.append(((x, GY, x + 4, GY + 4), (GZ + 6, GZ + 44), "AJ283LP" + ("G" if t == "T" else "H"), flat))
    end = GX2 if not now else 2002                                               # NOW its rail broken off past the second post
    out += [((GX1 + 4, GY + 1, end - 4, GY + 3), (GZ + 39, GZ + 43), "AJ283LK" + t, flat), ((GX1 + 4, GY + 1, end - 4 - 10 * now, GY + 3), (GZ + 22, GZ + 25), "AJ283LK" + t, flat),
            ((GX1 + 1, GY + 4, GX1 + 3, 2592), (GZ + 39, GZ + 43), "AJ283LK" + t, flat), ((GX1 + 1, GY + 4, GX1 + 3, 2592), (GZ + 22, GZ + 25), "AJ283LK" + t, flat)]
    if not now:
        out += [((GX2 - 3, GY + 4, GX2 - 1, 2592), (GZ + 39, GZ + 43), "AJ283LKT", flat), ((GX2 - 3, GY + 4, GX2 - 1, 2592), (GZ + 22, GZ + 25), "AJ283LKT", flat)]
    else:
        # its east half down: the brace there rotted through (its foot is left in the wall), the deck leaning under its place,
        # one plank off it, the rail before it
        out += _strut(2101, t, flat, range(5)) + [((2026, 2552, 2106, 2592), dict(z=2, rise=1.25), "AJ283LFS", "AJ283LFD"),
                                                 ((2034, 2542, 2098, 2545), 3, "AJ283LKN", flat), ((2050, 2528, 2058, 2542), 2, "AJ283LKN", "AJ283LFB")]
    return out


def _hoist(now):
    t = "N" if now else "T"
    return [((2020, 2540, 2028, 2592), (210, 219), "AJ283LB" + t, "AJ283WF" + t)]


def fallen_deck(out):
    """The gallery's planks lying on its joists, 8 wide up the slope, some sprung, one gone, moss."""
    def f(x, y, o):
        i = math.floor(x / 8)
        if i in (2, 7):
            c = mul((44, 38, 32), 0.5 + 0.6 * vn2(x, y, 5.33, 351))
            return mul(GREY, 0.6) if (y % 21.3) < 3 else c
        c = planks(y, x, 8, mul(GREY, 1.02), 353, 1.0, nails=21.33, butt=False)
        return aged(x, y, c, 355, 0.8, flat=True)
    return Pic(64, 64).paint(f)


# The pieces of the walls: (from, to, picture); a picture's phase is the tile's column at its left end: north x, south -x.
_LANE_N = [(1472, 1536, "A"), (1728, 1792, "B"), (1856, 1920, "C"), (1984, 2064, "D"), (2112, 2176, "B")]
_L = {THEN: dict(A="AJ283LWA", B="AJ283LWB", C="AJ283LWA", D="AJ283LDO", P="AJ283LPD", S="AJ283LSG"),
      NOW: dict(A="AJ283LNA", B="AJ283LNB", C="AJ283LNC", D="AJ283LDN", P="AJ283LPN", S="AJ283LSH")}


def _pieces(when, row):
    return [(a, b, _L[when][k]) for a, b, k in row]


LANE = {
    THEN: dict(wall="AJ283LWT", ground="AJQAS", rails="AJ283LRL", shopdoor="AJ283LSD",
               north=_pieces(THEN, _LANE_N + [(1536, 1600, "S")]), south=_pieces(THEN, [(1472, 1536, "B"), (1600, 1664, "A"), (1664, 1728, "P"), (1984, 2048, "B")]),
               west=[(2240, 2304, "AJ283LWB")],
               bodies=_spout(1700, False, "n") + _spout(1560, False, "s") + _spout(2068, False, "s") + _gallery(False) + _hoist(False),
               planes=[((2016, 2546, 2032, 2547), "s", "AJ283LPU", 138)]),
    NOW: dict(wall="AJ283LWN", ground="AJ283LGR", rails="AJ283LRN",
              north=_pieces(NOW, _LANE_N + [(1536, 1600, "S")]), south=_pieces(NOW, [(1472, 1536, "B"), (1600, 1664, "A"), (1664, 1728, "P")]) + [(2064, 2192, "AJ283LIV")],
              west=[(2240, 2304, "AJ283LNB")],
              bodies=_spout(1560, True, "s") + _gallery(True) + _hoist(True)
              + [((1700, 2587, 1705, 2592), (120, 236), "AJ283LSN", "AJ283WFN"), ((1696, 2582, 1709, 2592), (234, 246), "AJ283LGN", "AJ283WFN"),
                 # the boards that are off the walls, on the ground under their places
                 ((1476, 2576, 1532, 2584), 2, "AJ283LKN", "AJ283LFB"), ((1500, 2568, 1540, 2576), 3, "AJ283LKN", "AJ283LFB"),
                 ((1858, 2592 - 56, 1866, 2560), 2, "AJ283LKN", "AJ283LFC"), ((1896, 2576, 1928, 2584), 3, "AJ283LKN", "AJ283LFB"),
                 ((1604, 2216, 1652, 2224), 2, "AJ283LKN", "AJ283LFB"), ((1632, 2224, 1684, 2232), 3, "AJ283LKN", "AJ283LFB"), ((1664, 2232, 1672, 2272), 2, "AJ283LKN", "AJ283LFC"),
                 ((2072, 2216, 2094, 2224), 2, "AJ283LKN", "AJ283LFB")],
              planes=[((2016, 2546, 2032, 2547), "s", "AJ283LPV", 138)]),
}


# =====================================================================================================================
# THE COVERED WAY: a carpenter's lining in the Institute's walls
# =====================================================================================================================
WAX = (150, 104, 62)                                         # the lining's wood


def wainscot(out):
    """Narrow tongued boards 4 wide with a bead (what cuts the wall stands on the grid of 4), 64 by 43, a skirting at the foot."""
    def f(x, y, o):
        u = x % 4
        c = grain(y, x, WAX, 401 + int(x // 4) % 8, knots=False)
        c = mul(c, (0.45 if u < 0.5 else 1.20 if u < 1 else 0.98) * (0.90 + 0.18 * rnd(int(x // 4), 1, 403)))
        if y > 36:
            return beam(x, y - 36, 7, mul(WAX, 0.86), 405, knots=False)
        return mul(c, 0.72 if y < 2 or y > 35.5 else 1)
    return Pic(64, 43).paint(f)


def night(out):
    """What the windows look on, 64 by 64: the hillside under the night, the ravine's rail, the wood behind."""
    def f(x, y, o):
        c = mix((15, 19, 40), (52, 62, 96), soft(y / 44))
        return mul(c, 0.94 + 0.12 * cloud(x, y, 21.3, 411))
    p = Pic(64, 64).paint(f)
    for k in range(12):
        x, y = round(128 * rnd(k, 1, 413)) / 2, round(56 * rnd(k, 2, 413)) / 2
        p.rect(x, y, x + 0.5, y + 0.5, mul((210, 216, 236), 0.5 + 0.5 * rnd(k, 3, 413)))
    p.disc(46, 10, 3.6, lambda x, y, o, d: mul((236, 234, 214), 0.86 + 0.14 * vn(x, y, 2, 2, 415)))          # the moon, her lit half
    p.disc(44.4, 9.4, 3.3, lambda x, y, o, d: (24, 29, 54))
    for lay, (n, base, tall, tone) in enumerate(((13, 42, 15, (27, 35, 54)), (9, 48, 21, (16, 23, 33)))):
        for k in range(n):
            cx, top, half = 64 * (k + 0.8 * rnd(k, lay, 417)) / n, base - tall * (0.4 + 0.7 * rnd(k, lay, 419)), 4 + 2 * lay
            for q in (-64, 0, 64):
                def fir(x, y, o, cx=cx + q, top=top, k=k):
                    d = y - top
                    w = min(half, 0.6 + d * 0.26) * (0.62 + 0.5 * (d % 5) / 5) + 0.8 * (rnd(int(y * 2), k, 421) - 0.5)
                    return mul(tone, 1.25 if x < cx and d % 5 < 2 else 1.0) if abs(x - cx) < w else None
                p.paint(fir, (cx + q - half - 2, top, cx + q + half + 2, 64))
    p.paint(lambda x, y, o: mul((40, 54, 46), (1.5 if y < 46.8 + 2 * math.sin(x * math.pi / 32) else 0.75) * (0.75 + 0.5 * vn(x, y, 1.28, 2, 423)))
            if y > 46 + 2 * math.sin(x * math.pi / 32) else None)
    return p


def casement(out):
    """The way's window, 64 by 64, masked: a timber frame, a mullion, two casements of six panes, their stay and catch."""
    p = Pic(64, 64)

    def bar(x1, y1, x2, y2, k=1.0, up=False):
        w = x2 - x1 if up else y2 - y1
        p.paint(lambda x, y, o: mul(beam(y, x - x1, w, WAX, 431) if up else beam(x, y - y1, w, WAX, 433), k), (x1, y1, x2, y2))
    for a in (4, 34):
        for i in (1, 2):
            bar(a + 26 * i / 3 - 0.75, 6, a + 26 * i / 3 + 0.75, 58, 1.1, True)
        for j in (1, 2, 3):
            bar(a, 4 + 56 * j / 4 - 0.75, a + 26, 4 + 56 * j / 4 + 0.75, 1.1)
        bar(a, 4, a + 2.5, 60, 1.05, True)
        bar(a + 23.5, 4, a + 26, 60, 0.95, True)
        bar(a, 4, a + 26, 6.5, 1.05)
        bar(a, 57, a + 26, 60, 1.05)
    bar(0, 0, 4, 64, 0.9, True)
    bar(60, 0, 64, 64, 0.9, True)
    bar(30, 0, 34, 64, 1.0, True)
    bar(0, 0, 64, 4, 0.95)
    bar(0, 60, 64, 64, 1.0)
    p.bevel(28.5, 30, 31, 35, (176, 146, 74), 1.4, 0.6)
    p.bevel(26, 32, 29, 33, (176, 146, 74), 1.4, 0.6)
    return p


def shutter(out):
    """A shutter folded back, 16 by 64: two panels of slats in a frame, its hinges."""
    def f(x, y, o):
        if x < 2.5 or x > 13.5:
            return beam(y, x if x < 2.5 else x - 13.5, 2.5, (84, 106, 92), 441)
        for a, b in ((0, 3), (30, 34), (60, 64)):
            if a <= y < b:
                return beam(x, y - a, b - a, (84, 106, 92), 443)
        v = (y - 3) % 3
        return mul((84, 106, 92), (1.25 if v < 0.5 else 1.0 if v < 1.5 else 0.72 if v < 2.5 else 0.34) * (0.9 + 0.2 * vn(x, y, 4, 1, 445)))
    p = Pic(16, 64).paint(f)
    for y in (8, 52):
        p.bevel(0, y, 4, y + 4, IRON, 1.6, 0.6)
    return p


def coil_on_peg(out):
    """A coil of rope on its peg, 20 by 24, masked."""
    p = Pic(20, 24)
    for n in range(7):
        r = 5.2 + 0.62 * n

        def ring(x, y, o, r=r, n=n):
            d = math.hypot((x - 10) / 0.86, y - 12.5 - 0.10 * n * (y > 12))
            if abs(d - r) > 0.55:
                return None
            a = math.atan2(y - 12, x - 10)
            return mul((182, 152, 102), (0.62 + 0.45 * ((a * 9 + n) % 1.6 < 0.8)) * (1.15 if y < 12 else 0.88))
        p.paint(ring)
    p.paint(lambda x, y, o: mul((182, 152, 102), 0.62 + 0.5 * ((x + y) % 1.6 < 0.8)), (7.5, 1, 12.5, 7))                # its turns round the neck
    p.rect(9.3, 0, 10.7, 2, mul(WAX, 1.3))
    return p


_WY = (3340, 3508)                                            # the windows, 64 wide, two a side
_WP = (3300, 3424, 3480, 3604)                                # the posts, 8 wide


def _way_bodies():
    wood, out = "AJ283WFW", []
    for side in "we":
        X = (lambda a, b: (-320 + a, -320 + b)) if side == "w" else (lambda a, b: (-192 - b, -192 - a))   # noqa: E731

        def put(a, b, y1, y2, z, tex, flat=wood, X=X):
            x1, x2 = X(a, b)
            out.append(((x1, y1, x2, y2), z, tex, flat))
        put(0, 2, 3296, 3616, (0, 43), "AJ283WWA")
        put(0, 3, 3296, 3616, (43, 48), "AJ283WCR")
        for y in _WY:
            for a in (y - 16, y + 64):
                put(0, 2, a, a + 16, (48, 112), "AJ283WSH")
            put(0, 4, y - 4, y + 68, (112, 116), "AJ283WCR")                                          # the head's drip board
        for y in _WP:
            put(0, 4, y, y + 8, (0, 117), "AJ283WPO")
            put(0, 12, y, y + 8, (109, 117), "AJ283WCR")                                          # a corbel under the beam
        put(0, 2, 3432, 3480, (77, 82), "AJ283WCR")                                                   # the pegs
        for y in (3436, 3448, 3460, 3472):
            put(2, 6, y, y + 4, (79, 81), "AJ283WCR")
        b1, b2 = (3396, 3516) if side == "w" else (3420, 3492)                                         # a bench of two planks
        put(3, 9, b1, b2, (16, 19), "AJ283WCR", "AJ283WBT")
        put(4, 8, b1 + 4, b2 - 4, (12, 16), "AJ283WCR")
        for y in (b1 + 8, (b1 + b2) // 8 * 4, b2 - 12):
            put(4, 8, y, y + 4, (0, 12), "AJ283WPO")
        for y in (3472,) if side == "w" else (3436, 3460):
            put(3, 11, y - 2, y + 6, (64, 77), "AJ283WLN", "AJ283IRN")
            put(6, 7, y, y + 4, (77, 80), "AJ283IRB", "AJ283IRN")
    for y in _WP:
        out.append(((-320, y, -192, y + 8), (117, 128), "AJ283WBM", "AJ283WFX"))
    return out


WAY = dict(windows=dict(at=[(s, y, y + 64) for s in "we" for y in _WY], sill=48, head=112, deep=14, frame="AJ283WFR", night="AJ283WNI",
                        side="AJ283WRV", flat="AJ283WFW", light=136),
           bodies=_way_bodies(), planes=[((-316, 3440, -315, 3460), "w", "AJ283WCO", 58)])


# =====================================================================================================================
# THE STORE: the carriers' store in the rock
# =====================================================================================================================
SACK = (176, 152, 110)
ROPE = (178, 148, 98)


def _sack(p, x, foot, w, h, k, now=False):
    """A full sack lying: its bulge lit above, folds to the tied ear, the weave."""
    tone = mul([SACK, (160, 136, 98), (186, 166, 128)][k % 3], 0.92 + 0.16 * rnd(k, 1, 451))
    cy = foot - h / 2

    def f(u, v, o):
        a, b = (u - x - w / 2) / (w / 2), (v - cy) / (h / 2)
        b2 = b - 0.10 * math.sin(a * 5 + k)
        r = abs(a) ** 3.2 + abs(b2) ** 2.6
        if r > 1:
            return mul(o, 0.55) if o and r < 1.5 and b > 0 else None
        c = 1.12 - 0.42 * max(0, b2) - 0.30 * abs(a) ** 3 + 0.16 * max(0, -b2)
        c *= 0.93 + 0.12 * vn(u, v, 3, 1.6, 453 + k) + 0.06 * (((u * 2) % 2 < 1) != ((v * 2) % 2 < 1)) - 0.03
        if abs(a) > 0.72 and vn(u, v, 9, 0.9, 455 + k) > 0.6:
            c *= 0.80                                                                                # folds at the ends
        return mul(tone, c)
    p.paint(f, (x - 1, foot - h - 1, x + w + 1, foot + 1.5))
    p.line(x + w * 0.5, foot - h * 0.86, x + w * 0.52, foot - h * 0.12, mul(tone, 0.66), 0.5)             # its seam


def _keg(p, x, foot, w, h, k):
    """A keg on end: staves, three hoops, bellied."""
    def f(u, v, o):
        t = (v - foot + h) / h
        half = w / 2 * (0.86 + 0.14 * math.sin(math.pi * t))
        a = (u - x - w / 2) / half
        if not (0 <= t < 1 and abs(a) <= 1):
            return None
        s = math.asin(a) * 4
        c = mul(mul(OAK, 0.94 + 0.12 * rnd(math.floor(s), k, 461)), (0.42 + 0.72 * math.sqrt(max(0, 1 - (a + 0.3) ** 2 / 1.7))) * (0.62 if s % 1 < 0.12 else 1))
        for q in (0.10, 0.34, 0.74):
            if q < t < q + 0.085:
                return mul(IRON, (0.6 + 1.3 * math.sqrt(max(0, 1 - (a + 0.35) ** 2 / 1.8))) * (1.2 if t < q + 0.025 else 0.85))
        return mul(c, 0.7) if t < 0.04 else c
    p.shadow(x + 1, foot - h + 2, x + w + 2, foot, 0.4)
    p.paint(f, (x - 1, foot - h, x + w + 1, foot))


def _box(p, x1, y1, x2, y2, k):
    """A small crate: boards, battens at its ends, nails."""
    tone = mul([OAK, (178, 140, 92), (146, 118, 84)][k % 3], 0.95 + 0.1 * rnd(k, 1, 471))
    p.shadow(x1 + 1, y1 + 1, x2 + 1.5, y2, 0.45)
    p.paint(lambda x, y, o: planks(x, y - y1, (y2 - y1) / 3, tone, 473 + k, per=y2 - y1, nails=0, butt=False), (x1, y1, x2, y2))
    for a in (x1, x2 - 2.5):
        timber(p, a, y1, a + 2.5, y2, mul(tone, 1.12), 475 + k, along="y", shade=False)
        for y in (y1 + 1.5, y2 - 2):
            p.rect(a + 1, y, a + 1.5, y + 0.5, (52, 48, 46))


def _coil(p, x, foot, w, k):
    """A coil of rope lying: five turns over each other."""
    for n in range(5):
        y = foot - 2.2 * n
        d = 0.8 * (rnd(k, n, 481) - 0.5) + 0.3 * n
        p.paint(lambda u, v, o: mul(ROPE, (0.66 + 0.42 * ((u * 0.9 + v) % 1.8 < 0.9)) * (1.15 if v < y - 1.5 else 0.8 if v > y - 0.6 else 1)
                                    * (1 - 0.35 * abs((u - x - w / 2) / (w / 2)) ** 3)), (x + d, y - 2.2, x + w - d, y))


_SHELF = (0, 28, 54)                                         # the shelves' tops under the frame's head, 80 high in all: the feet of what lies there


def shelves_front(now):
    """The shelves' front, 192 by 80, masked: four posts, the shelves' edges on their bearers, the head. NOW the first post is
    gone, the shelves there have dropped at that end."""
    def make(out):
        p = Pic(192, 80)
        tone, old = (GREY, 1.0) if now else (OAK, 0.0)
        for n, y in enumerate((26, 52, 77)):
            if not now or n == 2:
                timber(p, 0, y, 192, y + 3, tone, 491 + n, old, shade=False)
            else:
                timber(p, 62, y, 192, y + 3, tone, 491 + n, old, shade=False)
                slant(p, -2, y + 23 - 8 * n, 64, y + 1.5, 3, tone, 497 + n, 1.0, shade=False)
        timber(p, 0 if not now else 58, 0, 192, 4, mul(tone, 0.94), 501, old, shade=False)
        if now:
            slant(p, 4, 40, 60, 3, 4, mul(tone, 0.94), 503, 1.0, shade=False)
        for n, x in enumerate((0, 62, 125, 187)):
            if now and n == 0:
                timber(p, 0, 62, 5, 80, tone, 505, 1.0, "y", shade=False)                             # its stump
                continue
            timber(p, x, 0, x + 5, 80, tone, 505 + n, old, "y", shade=False)
            for y in (26, 52):
                p.bevel(x + 0.5, y - 1, x + 4.5, y + 3.5, RUST if now else IRON, 1.6, 0.5)
                p.rect(x + 2, y + 1, x + 3, y + 2, (170, 168, 160) if not now else (90, 52, 36))
        return p
    return make


def shelves_load(now):
    """What lies on them, before the planks at the back: sacks, kegs, crates, rope. NOW what is left where the shelves held; at
    the other end all of it slid down in a heap."""
    def make(out):
        tone, old = (mul(GREY, 0.7), 1.0) if now else (mul(DARK, 0.8), 0.0)
        p = Pic(192, 80).paint(lambda x, y, o: mul(planks(y, x, 12, tone, 511, old, per=192, nails=0, butt=False), 0.50))
        for y in (29, 55):
            p.paint(lambda x, yy, o, y=y: mul(o, 0.45 + 0.55 * soft((yy - y) / 11)), (0, y, 192, y + 11))
        row = [(77, [("k", 7, 15, 20), ("k", 23, 15, 20), ("k", 39, 16, 21), ("b", 69, 24, 14), ("b", 72, 17, 10, 14), ("b", 96, 25, 17), ("k", 132, 17, 21), ("k", 150, 17, 21), ("k", 168, 17, 20)]),
               (52, [("s", 7, 26, 11), ("s", 34, 26, 11), ("s", 18, 28, 10, 10), ("s", 69, 27, 11), ("s", 96, 26, 11), ("s", 82, 27, 9.5, 10), ("b", 132, 22, 13), ("c", 157, 25, 0)]),
               (26, [("c", 8, 22, 0), ("c", 33, 24, 0), ("b", 70, 20, 15), ("b", 92, 28, 11), ("s", 131, 27, 11), ("s", 159, 25, 10.5)])]
        k = 0
        for foot, things in row:
            for kind, x, w, h, *up in things:
                k += 1
                f = foot - (up[0] if up else 0)
                if now and (x < 62 or rnd(k, 1, 513) < 0.40):
                    continue
                if now:                                                                                 # rotted down, grey
                    h = h * 0.72
                {"k": lambda: _keg(p, x, f, w, h, k), "s": lambda: _sack(p, x, f, w, h, k), "b": lambda: _box(p, x, f - h, x + w, f, k),
                 "c": lambda: _coil(p, x, f, w, k)}[kind]()
        if now:
            p.paint(lambda x, y, o: mix(mul(o, 0.80), (96, 94, 84), 0.45) if x >= 62 else None)
            for n, (x, foot, w, h) in enumerate(((2, 79, 26, 10), (26, 79, 27, 11), (12, 71, 27, 10), (38, 70, 22, 9), (3, 62, 22, 9))):
                _sack(p, x, foot, w, h, n + 3)
            _box(p, 30, 50, 48, 62, 2)
            p.paint(lambda x, y, o: mix(mul(o, 0.72), (92, 90, 74), 0.40) if x < 62 else None)
            p.paint(lambda x, y, o: mix(o, mul(MOSS, 0.7 + 0.4 * vn(x, y, 1.5, 1.5, 515, 192)), 0.7 * soft((vn(x, y, 12, 10, 517, 192) - 0.52) * 6) * soft((y - 30) / 40)))
        return p
    return make


def counter_side(now):
    """The counter's front, 64 by 32: planks on edge between squared legs, a trestle's strut nailed over them, the sill."""
    def make(out):
        tone, old = (GREY, 1.0) if now else (OAK, 0.0)
        p = Pic(64, 32).paint(lambda x, y, o: mul(planks(x, y - 3, 9, mul(tone, 0.88), 521, old, per=36, nails=0, butt=False), 1 - 0.35 * soft((8 - y) / 5)))
        slant(p, 6, 29, 32, 6, 4, tone, 523, old)
        slant(p, 58, 29, 36, 6, 4, tone, 525, old)
        for x in (0, 32):
            timber(p, x - 0.0, 3, x + 6, 32, mul(tone, 1.05), 527 + x, old, "y")
            p.disc(x + 3, 7, 1, lambda u, v, o, d: mul(IRON, 1.7 if d < 0.5 else 0.9))
        timber(p, 0, 0, 64, 4, mul(tone, 1.08), 529, old)
        if now:
            p.paint(lambda x, y, o: mix(mul(o, 0.85), mul(MOSS, 0.8), 0.6 * soft((vn(x, y, 8, 6, 531) - 0.45) * 5)), (0, 12, 64, 32))
        return p
    return make


def staves(now, h=30):
    """A barrel's side (it stands on a plan of steps of 4: every stave 4 wide), its hoops, bellied by its light alone."""
    def make(out):
        tone, old = (mul(GREY, 0.95), 1.0) if now else (OAK, 0.0)

        def f(x, y, o):
            i, u = math.floor(x / 4), x % 4
            if now and y < 7 * rnd(i, 1, 541) ** 1.5 + 1.5 * rnd(int(x * 2), 2, 541):
                return (26, 23, 21)
            c = mul(grain(y, x, tone, 543 + i, old, False), (0.50 if u < 0.5 else 1.14 if u < 1 else 1.0) * (0.86 + 0.28 * rnd(i, 3, 545)) * (0.72 + 0.4 * math.sin(math.pi * (y + 5) / (h + 10))))
            for a in ((1.5, 8, 19, h - 4) if not now else (h - 4,)):
                if a <= y < a + 2.5:
                    return mul(iron(x, y, 547, now), 1.6 if y < a + 0.5 else 0.55 if y > a + 2 else 1.1)
            return c
        return Pic(64, h).paint(f)
    return make


def _round(x, y, z, side, flat, wall=False):
    """A barrel 24 across standing at x, y (its corner, on the grid of 4), z high: a plan of steps of 4. wall: close against
    the east wall, no gap behind it (the store's secret stays one sector)."""
    return ([((x + 12, y, x + 24, y + 24), z, side, flat)] if wall else []) + [((x + 4, y, x + 20, y + 24), z, side, flat), ((x, y + 4, x + 24, y + 20), z, side, flat)]


def barrel_heads(out):
    """The two barrels' heads by the world: boards in the chime's ring, one with its bung out and a tap's scoop on it."""
    p = Pic(64, 64).paint(lambda x, y, o: mul(DARK, 0.7))
    for n, cy in enumerate((44, 20)):
        def head(x, y, o, d, cy=cy, n=n):
            if d > 0.86:
                return mul(OAK, (1.2 if x + y < 20 + cy else 0.8) * (0.5 if (math.atan2(y - cy, x - 20) * 5) % 1 < 0.12 else 1))
            c = planks(x, y - cy + 16, 5.33, mul(OAK, 0.98), 551 + n, per=64, nails=0, butt=False)
            return mul(c, 0.45 if d > 0.78 else 0.94)
        p.disc(20, cy, 13.4, head)
        p.disc(23, cy + 3, 1.5, lambda x, y, o, d: (28, 24, 22) if d < 0.7 else mul(OAK, 1.3))
    return p


def sack_side(now):
    """A sack's side, 64 by 10: the cloth's bulge lit above and dark below, its folds hanging."""
    def make(out):
        def f(x, y, o):
            c = mul(SACK, (1.16 - 0.055 * y) * (0.80 + 0.40 * vn(x + 0.4 * y, y, 4, 9, 561)) + 0.05 * (((x * 2) % 2 < 1) != ((y * 2) % 2 < 1)))
            return mix(mul(c, 0.72), mul(MOSS, 0.7), 0.35 * vn(x, y, 5, 3, 563)) if now else c
        return Pic(64, 10).paint(f)
    return make


def sack_top(now):
    """Sacks from above, by the world: the cloth's long bulge across, its folds, a seam."""
    def make(out):
        def f(x, y, o):
            a, b = cloud2(x, y, 9.14, 563), cloud2(x + 0.7, y + 0.7, 9.14, 563)
            c = mul(SACK, 0.95 + 4.0 * (b - a) + 0.05 * (((x * 2) % 2 < 1) != ((y * 2) % 2 < 1)))
            if now:
                c = mix(mul(c, 0.66), mul(MOSS, 0.8), 0.7 * soft((cloud2(x, y, 10.7, 565) - 0.48) * 6))
            return c
        return Pic(64, 64).paint(f)
    return make


def coil_side(out):
    """The coil on the floor, 64 by 8: turns of rope over each other."""
    return Pic(64, 8).paint(lambda x, y, o: mul(ROPE, (0.64 + 0.42 * ((x * 0.5 + (y % 2) * 0.5) % 1 < 0.5)) * (0.55 if y % 2 < 0.5 else 1.15 if y % 2 < 1 else 0.95)))


def coil_top(out):
    """Its top: the turns round the hole (middle at x -884, y 2660: column 12, row 28 by the world)."""
    def f(x, y, o):
        d = math.hypot(x - 12, y - 28)
        if d < 3.6:
            return (26, 24, 24)
        a = math.atan2(y - 28, x - 12)
        return mul(ROPE, (0.62 + 0.45 * ((a * d * 0.45 + int(d / 1.9)) % 1 < 0.5)) * (0.5 if d % 1.9 < 0.45 else 1.1))
    return Pic(64, 64).paint(f)


def small_box(out):
    p = Pic(12, 10)
    _box(p, 0, 0, 12, 10, 1)
    return p


def pan_ropes(out):
    """The three cords of a scale's pan, up to its hook: 16 by 48, masked, the same from both sides."""
    p = Pic(16, 48)
    for x in (0.5, 8, 15.5):
        p.line(x, 47.5, 8, 4, ROPE, 0.6)
    p.disc(8, 3, 1.4, lambda x, y, o, d: mul(IRON, 1.7) if d > 0.4 else None)
    return p


def scale_iron(now, h=4):
    c = (150, 124, 66) if not now else (112, 84, 56)                                                        # brass
    return lambda out: Pic(64, h).paint(lambda x, y, o: mul(c, (1.45 if y < 0.6 else 0.5 if y > h - 0.6 else 1.0) * (0.84 + 0.3 * vn(x, y, 4, 2, 571))))


def cave_wall(w, draw, phase=0):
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


def tally(now):
    """The tally board: slates in a timber frame, for each kind of goods its shape in chalk and the strokes, five to a gate."""
    def draw(p):
        old = 1.0 if now else 0.0
        tone = GREY if now else OAK
        p.shadow(4, 24, 63, 82, 0.6)
        p.paint(lambda x, y, o: mul((48, 54, 58), 0.86 + 0.26 * vn(x, y, 8, 5, 581)), (3, 23, 61, 79))
        chalk = (222, 222, 212)

        def ch(x1, y1, x2, y2, t=0.8):
            p.line(x1, y1, x2, y2, chalk, t, 0.86)
        for y in (37, 50, 63):
            ch(7, y, 57, y, 0.5)
        for n, count in enumerate((13, 8, 17, 6)):
            y = 27.5 + 13 * n
            if n == 0:                                                      # a sack
                for a, b in (((8, y + 7), (7.4, y + 3)), ((7.4, y + 3), (10, y + 1)), ((10, y + 1), (13, y + 1)), ((13, y + 1), (15.6, y + 3)), ((15.6, y + 3), (15, y + 7)), ((15, y + 7), (8, y + 7)), ((10, y + 1), (9, y - 1)), ((13, y + 1), (14, y - 1))):
                    ch(*a, *b, 0.7)
            elif n == 1:                                                    # a barrel
                for a, b in (((9, y - 1), (14, y - 1)), ((9, y - 1), (8, y + 3)), ((8, y + 3), (9, y + 7)), ((14, y - 1), (15, y + 3)), ((15, y + 3), (14, y + 7)), ((9, y + 7), (14, y + 7)), ((8.4, y + 1.5), (14.6, y + 1.5)), ((8.4, y + 4.5), (14.6, y + 4.5))):
                    ch(*a, *b, 0.7)
            elif n == 2:                                                    # a crate
                for a, b in (((8, y - 0.5), (15, y - 0.5)), ((15, y - 0.5), (15, y + 6.5)), ((15, y + 6.5), (8, y + 6.5)), ((8, y + 6.5), (8, y - 0.5)), ((8, y + 6.5), (15, y - 0.5))):
                    ch(*a, *b, 0.7)
            else:                                                           # a coil
                for r in (3.8, 2.2):
                    for a in range(12):
                        t, s = a * math.pi / 6, (a + 1) * math.pi / 6
                        ch(11.5 + r * math.cos(t), y + 3 + r * math.sin(t), 11.5 + r * math.cos(s), y + 3 + r * math.sin(s), 0.6)
            x = 20.0
            for k in range(count):
                if k % 5 == 4:
                    ch(x - 8.4, y + 5.6, x - 0.6, y + 0.6)
                    x += 1.8
                else:
                    ch(x + 0.5 * (rnd(n, k, 583) - 0.5), y, x + 0.7 * (rnd(n, k, 585) - 0.5), y + 6.4)
                    x += 2.0
        if now:                                                              # the chalk washed off in runs, slates cracked, one out
            p.paint(lambda x, y, o: mix(o, mul((70, 76, 70), 0.8 + 0.3 * vn(x, y, 6, 5, 587)), 0.55 + 0.45 * soft((vn(x, y, 7, 20, 589) - 0.35) * 4)), (3, 23, 61, 79))
            p.paint(lambda x, y, o: mul((78, 92, 84), 0.55 + 0.3 * vn(x, y, 3, 3, 591)) if (x - 38) * 0.35 + 57 + 2 * vn(x, 0, 4, 1, 593) < y and x > 38 + (79 - y) * 0.2 else None, (3, 23, 61, 79))
            p.line(12, 30, 30, 56, (20, 22, 22), 0.7)
            p.line(30, 56, 38, 78, (20, 22, 22), 0.7)
        timber(p, 1, 20, 63, 24, tone, 595, old)
        timber(p, 1, 76, 63, 80, tone, 597, old)
        timber(p, 1, 20, 4.5, 80, tone, 599, old, "y")
        timber(p, 59.5, 20, 63, 80, tone, 601, old, "y")
    return draw


def on_floor(x1, y2, draw):
    """The cave's own floor in a square of 64 whose north-west corner is x1, y2 (NOW's numbers), something lying on it: a
    flat lies by the world, so the picture is laid round."""
    def make(out):
        import map_hinges7 as H7
        base = from_png(out[f"textures/{H7.ROCKF}.png"])
        p = Pic(64, 64)
        ox, oy = x1 % 64, -y2 % 128
        for j in range(p.h):
            for i in range(p.w):
                p.px[j * p.w + i] = base.px[((j + 2 * oy) % base.h) * base.w + (i + 2 * ox) % base.w]
        draw(p)
        q = Pic(64, 64)
        for j in range(p.h):
            for i in range(p.w):
                q.px[((j + 2 * oy) % 128) * q.w + (i + 2 * ox) % 128] = p.px[j * p.w + i]
        return q
    return make


def sprung(p):
    """A barrel fallen apart where it stood: its staves in a fan, two hoops rusted through, a stain where it leaked."""
    p.paint(lambda x, y, o: mix(o, (44, 38, 30), 0.65 * soft((1.15 - math.hypot(x - 44, y - 40) / 24 - 0.5 * vn2(x, y, 8, 611)) * 3)))
    for k in range(9):
        a = -0.4 + 0.42 * k + 0.25 * (rnd(k, 1, 613) - 0.5)
        r1, r2 = 5 + 4 * rnd(k, 2, 613), 21 + 5 * rnd(k, 3, 613)
        ca, sa = math.cos(a + 1.6), math.sin(a + 1.6)
        x1, y1, x2, y2 = 42 + r1 * ca, 36 + r1 * sa, 42 + r2 * ca, 36 + r2 * sa
        if 2 < min(x1, x2) and max(x1, x2) < 62 and 2 < min(y1, y2) and max(y1, y2) < 62:
            slant(p, x1, y1, x2, y2, 4, mul(GREY, 0.9 + 0.2 * rnd(k, 4, 613)), 615 + k, 1.0)
    for cx, cy, r, gap in ((38, 34, 11, 0.7), (24, 22, 9.5, 2.6)):
        def hoop(x, y, o, dark, cx=cx, cy=cy, r=r, gap=gap):
            x, y = x - dark, y - dark
            d, a = math.hypot(x - cx, (y - cy) * 1.15), math.atan2(y - cy, x - cx)
            if abs(d - r) > 0.9 or abs(a - gap) < 0.35:
                return None
            return mul(o, 0.5) if dark else mul(RUST, 1.35 if d < r else 0.8)
        p.paint(lambda x, y, o: hoop(x, y, o, 1)).paint(lambda x, y, o: hoop(x, y, o, 0))


def slid(out):
    """The counter's broken end by the world: its top's planks stove in, pale at the break, rotten sacking over them."""
    def f(x, y, o):
        c = planks(y, x + 1.5 * math.sin(y / 9), 9.14, mul(GREY, 1.05), 621, 1.0, nails=0, butt=False)
        i = math.floor((x + 1.5 * math.sin(y / 9)) / 9.14)
        if i in (1, 4) and 8 < (y + 5 * rnd(int(x), 1, 623)) % 64 < 30:
            return mul((38, 33, 28), 0.6 + 0.5 * vn2(x, y, 4, 625))
        s = soft((cloud2(x, y, 16, 627) - 0.52) * 12)
        if s > 0:
            a, b = cloud2(x, y, 6.4, 629), cloud2(x + 0.7, y + 0.7, 6.4, 629)
            c = mix(c, mul((128, 112, 82), 0.85 + 4.5 * (b - a)), s) if s > 0.9 else mul(c, 0.5)
        return aged(x, y, c, 631, 0.6, flat=True)
    return Pic(64, 64).paint(f)


def slid_side(out):
    """Its edge, 64 by 24: broken plank ends and what is crushed under them."""
    def f(x, y, o):
        i = math.floor(x / 8)
        end = 3 + 2.5 * rnd(i, 1, 641) + 1.5 * rnd(int(x * 2), 2, 641)
        if y < end:
            return mul((168, 150, 118), (1.2 if y < 0.6 else 0.85) * (0.4 if x % 8 < 0.5 else 1) * (0.8 + 0.35 * rnd(int(x * 2), int(y), 643)))
        return mul((92, 78, 56), (0.35 + 0.65 * soft((y - end) / 5)) * (0.55 + 0.6 * vn(x, y, 6.4, 4, 645)))
    return Pic(64, 24).paint(f)


_IRN, _IRR = "AJ283IRN", "AJ283IRR"


def _bench(now):
    """The weigh bench by the west wall, the beam scale over it; NOW the arm down across it, its hook left in the roof."""
    t = "N" if now else "T"
    flat = "AJ283WF" + t
    out = [((-896, 2684, -860, 2756), 14, "AJ283SBE" if not now else "AJ283SBO", "AJ283LQ" + t),
           ((-879, 2719, -877, 2721), (88 if not now else 78, 112), "AJ283IRB", _IRR if now else _IRN)]
    if not now:
        out += [((-880, 2692, -876, 2748), (84, 88), "AJ283SAR", "AJ283SAF"), ((-879, 2718, -877, 2722), (76, 84), "AJ283SAR", "AJ283SAF")]
        for y in (2696, 2744):
            out.append(((-886, y - 8, -870, y + 8), (34, 36), "AJ283SAR", "AJ283SAF"))
        out += [((-884, 2738, -873, 2750), (36, 46), "AJ283SX1", flat), ((-881, 2690, -877, 2694), (36, 42), _W, _IRN), ((-881, 2697, -876, 2702), (36, 44), _W, _IRN)]
    else:
        out += [*[((-882, 2650 + 2 * k, -878, 2652 + 2 * k), (k, k + 4), "AJ283SAO", "AJ283SAG") for k in range(28)],
                ((-852, 2660, -836, 2676), 2, "AJ283SAO", "AJ283SAG"), ((-880, 2730, -864, 2746), 16, "AJ283SAO", "AJ283SAG")]
    return out


_W = "AJ283IRB"
_PANS = [p for y in (2696, 2744) for p in (((-878, y - 8, -877, y + 8), "w", "AJ283SPR", 22), ((-886, y, -870, y + 1), "s", "AJ283SPR", 22))]
_SACKS = [s for x, y1, y2, z in ((-706, 2650, 2666, 0), (-706, 2668, 2684, 0), (-703, 2659, 2675, 10))
          for s in (((x, y1, -672, y2), z + 7, "AJ283SSK", "AJ283SSF"), ((x + 2, y1 + 2, -672, y2 - 2), z + 10, "AJ283SSK", "AJ283SSF"))]
_LANTERN = ((-789, 2779, -779, 2789), (74, 90))

STORE = {
    THEN: dict(niche=dict(box=(-880, 2800, -688, 2816), floor=32, flat="AJ283WFT", side="AJ283SWC", back="AJ283SBK", cheek="AJ283SBK",
                          layers=[(2800, "AJ283SFR"), (2808, "AJ283SLO")]),
               pictures=[("e", 2684, 2748, "AJ283STA")], counter=("AJ283SWC", "AJ283LQT"),
               bodies=_bench(False) + _SACKS + _round(-696, 2696, 30, "AJ283SBT", "AJ283SBH", True) + _round(-696, 2720, 30, "AJ283SBT", "AJ283SBH", True)
                      + _round(-896, 2648, 8, "AJ283SCO", "AJ283SCT") + [(*_LANTERN, "AJ283CLN", _IRN), ((-785, 2783, -783, 2785), (90, 112), _W, _IRN)],
               planes=_PANS),
    NOW: dict(niche=dict(box=(-880, 2800, -688, 2816), floor=32, flat="AJ283WFN", side="AJ283SWN", back="AJ283SBN", cheek="AJ283SBN",
                         layers=[(2800, "AJ283SFN"), (2808, "AJ283SLN")]), light=148,
              pictures=[("e", 2684, 2748, "AJ283STN")], counter=None,
              bodies=_bench(True) + [((-816, 2768, -672, 2800), 30, "AJ283SWN", "AJ283LQN"),
                                     # the counter's west end under what came down on it, the load slid off it over the floor
                                     ((-888, 2760, -852, 2800), dict(z=8, rise=0.55), "AJ283SLS", "AJ283SLF"), ((-852, 2764, -816, 2800), dict(z=5, rise=0.62), "AJ283SLS", "AJ283SLF"),
                                     ((-842, 2744, -808, 2760), 5, "AJ283SSN", "AJ283SSG"), ((-836, 2748, -812, 2764), 9, "AJ283SSN", "AJ283SSG"), ((-858, 2736, -846, 2750), 4, "AJ283SSN", "AJ283SSG"),
                                     ((-706, 2650, -672, 2683), 4, "AJ283SSN", "AJ283SSG"), ((-700, 2656, -674, 2674), 7, "AJ283SSN", "AJ283SSG"),
                                     ((-736, 2700, -672, 2764), 0, "AJ283SSN", "AJ283SFL")]
                     + _round(-696, 2696, 13, "AJ283SBS", "AJ283SDK", True)
                     + [((-724, 2738, -704, 2742), 2, "AJ283LKN", "AJ283WFN"), ((-692, 2726, -688, 2748), 3, "AJ283LKN", "AJ283WFN"),
                        (*_LANTERN, "AJ283CLX", _IRR), ((-785, 2783, -783, 2785), (90, 112), _W, _IRR)]),
}


# =====================================================================================================================
_WN = [(8, 58, 9, 11)]
PICS = {
    # what several wear: rock, iron, timber
    "AJ283ROK": ("tile", 64, 96, raw(False)), "AJ283RKN": ("tile", 64, 96, raw(True)),
    "AJ283IRN": ("flat", 64, 64, flat_iron(False)), "AJ283IRR": ("flat", 64, 64, flat_iron(True)),
    "AJ283IRB": ("wall", 16, 16, lambda out: Pic(16, 16).paint(lambda x, y, o: mul(iron(x, y, 651), 1.3 if x < 0.5 or y < 0.5 else 0.95))),
    "AJ283WFT": ("flat", 64, 64, wood_flat(OAK, 653)), "AJ283WFN": ("flat", 64, 64, wood_flat(GREY, 655, 1.0, moss=0.5)),
    # the road
    "AJ283RWL": ("tile", 64, 96, lambda out: Pic(64, 96).paint(lambda x, y, o: road_rgb(x, y))), "AJ283RCE": ("flat", 64, 64, road_roof),
    "AJ283RFL": ("flat", 64, 64, road_floor), "AJ283RKB": ("flat", 64, 64, kerb), "AJ283RKS": ("tile", 64, 8, kerb_side),
    "AJ283RST": ("tile", 64, 12, beam_side(12, OAK, 657)), "AJ283RCP": ("flat", 64, 64, wood_flat(mul(OAK, 0.86), 659, along="y")),
    "AJ283RCX": ("flat", 64, 64, wood_flat(mul(OAK, 0.86), 659)), "AJ283RHD": ("wall", 64, 12, beam_side(12, OAK, 661)),
    "AJ283RPA": ("wall", 10, 84, post(10, 84, OAK, 663)), "AJ283RPB": ("wall", 10, 84, post(10, 84, mul(OAK, 0.93), 665, strap_at=(8,))),
    "AJ283RPC": ("wall", 10, 92, post(10, 92, mul(OAK, 0.88), 667, foot=26)), "AJ283RLP": ("wall", 8, 14, lantern(8, 14)),
    "AJ283RSR": ("tile", 64, 24, riser_low), **{f"AJ283RN{n}": ("wall", 8, 18, number_plate(n)) for n in _NUMBERS.values()},
    # the cellar
    "AJ283CWL": ("tile", 64, 144, bay(False)), "AJ283CWN": ("tile", 64, 144, bay(True)), "AJ283CSH": ("tile", 64, 96, shaft(False)), "AJ283CSN": ("tile", 64, 96, shaft(True)),
    "AJ283CRI": ("tile", 64, 32, riser(False)), "AJ283CRJ": ("tile", 64, 32, riser(True)),
    "AJ283CFL": ("flat", 64, 64, flat_of(lambda x, y: flag(x, y, False))), "AJ283CFN": ("flat", 64, 64, flat_of(lambda x, y: flag(x, y, True))),
    "AJ283CLF": ("flat", 64, 64, land_floor(False)), "AJ283CLO": ("flat", 64, 64, land_floor(True)),
    "AJ283CCE": ("flat", 64, 64, lagging(False)), "AJ283CCN": ("flat", 64, 64, lagging(True)),
    "AJ283CBU": ("wall", 32, 96, on_rock("AJ28HCL", (4, 28, 28, 64))), "AJ283CNT": ("wall", 48, 96, on_rock("AJ28HNS", (1, 14, 47, 74))),
    "AJ283CFB": ("tile", 64, 96, fall_side), "AJ283CHO": ("tile", 64, 176, hole_edge), "AJ283CHB": ("wall", 64, 64, heap("B")), "AJ283CHE": ("wall", 64, 64, heap("E")),
    "AJ283CHT": ("flat", 64, 64, heap("T")), "AJ283CHW": ("flat", 64, 64, heap("W")),
    "AJ283CPT": ("wall", 12, 132, post(12, 132, OAK, 671, strap_at=(20,))), "AJ283CPN": ("wall", 12, 132, post(12, 132, GREY, 671, 1.0, foot=30, strap_at=(20,), moss=0.7, tide=32)),
    "AJ283CPS": ("wall", 12, 42, stump), "AJ283CPE": ("flat", 64, 64, flat_of(lambda x, y: mul((170, 146, 106), 0.55 + 0.7 * rnd(int(x * 1.5), int(y * 1.5), 673)))),
    "AJ283CBT": ("wall", 64, 12, beam_side(12, OAK, 675)), "AJ283CBN": ("wall", 64, 12, beam_side(12, GREY, 675, 1.0, moss=0.5)),
    "AJ283CYT": ("flat", 64, 64, wood_flat(OAK, 677, along="y")), "AJ283CYN": ("flat", 64, 64, wood_flat(GREY, 677, 1.0, along="y", moss=0.6)),
    "AJ283CLN": ("wall", 10, 16, lantern(10, 16)), "AJ283CLX": ("wall", 10, 16, lantern(10, 16, False)), "AJ283CST": ("wall", 24, 60, stall),
    "AJ283CGS": ("tile", 64, 8, gutter_side), "AJ283CGT": ("flat", 64, 64, gutter(False)), "AJ283CGN": ("flat", 64, 64, gutter(True)),
    # the lane
    "AJ283LWT": ("tile", 64, 256, lane_wall(False)), "AJ283LWN": ("tile", 64, 256, lane_wall(True)), "AJ283LGR": ("flat", 64, 64, lane_ground),
    "AJ283LRL": ("wall", 96, 256, rails(False)), "AJ283LRN": ("wall", 96, 256, rails(True)), "AJ283LSD": ("wall", 96, 256, shop_door),
    "AJ283LWA": ("wall", 64, 256, lane_piece(64, 0, False, (1, 0), 701)), "AJ283LWB": ("wall", 64, 256, lane_piece(64, 0, False, (0, 1), 711)),
    "AJ283LNA": ("wall", 64, 256, lane_piece(64, 0, True, seed=701, gone=_WN)), "AJ283LNB": ("wall", 64, 256, lane_piece(64, 0, True, seed=711)),
    "AJ283LNC": ("wall", 64, 256, lane_piece(64, 0, True, seed=721, gone=[(6, 46, 21, 23)])),
    "AJ283LDO": ("wall", 80, 256, loading(0, False)), "AJ283LDN": ("wall", 80, 256, loading(0, True)),
    "AJ283LPD": ("wall", 64, 256, door_piece(0, False)), "AJ283LPN": ("wall", 64, 256, door_piece(0, True)),
    "AJ283LSG": ("wall", 64, 256, sign_piece(0, False, ("STORE", "2"))), "AJ283LSH": ("wall", 64, 256, sign_piece(0, True, ("STORE", "2"))),
    "AJ283LIV": ("wall", 128, 256, ivy(128, 48)), "AJ283LST": ("wall", 8, 256, spout(False)), "AJ283LSN": ("wall", 8, 256, spout(True)),
    "AJ283LGT": ("wall", 16, 12, beam_side(12, mul(DARK, 1.15), 681, w=16)), "AJ283LGN": ("wall", 16, 12, beam_side(12, GREY, 681, 1.0, w=16)),
    "AJ283LET": ("wall", 64, 6, deck_side(False)), "AJ283LEN": ("wall", 64, 6, deck_side(True)), "AJ283LQT": ("flat", 64, 64, wood_flat(OAK, 683, along="y", w=8)), "AJ283LQN": ("flat", 64, 64, wood_flat(GREY, 683, 1.0, along="y", w=8, moss=0.6)),
    "AJ283LKT": ("wall", 64, 7, beam_side(7, mul(OAK, 0.96), 685)),
    "AJ283LKN": ("wall", 64, 7, beam_side(7, GREY, 685, 1.0, moss=0.4)), "AJ283LBT": ("wall", 64, 9, beam_side(9, DARK, 687)), "AJ283LBN": ("wall", 64, 9, beam_side(9, GREY, 687, 1.0)),
    "AJ283LPU": ("wall", 16, 72, block(False)), "AJ283LPV": ("wall", 16, 72, block(True)), "AJ283LFD": ("flat", 64, 64, fallen_deck),
    "AJ283LFB": ("flat", 64, 64, wood_flat(mul(GREY, 1.06), 689, 1.0, w=8)), "AJ283LFC": ("flat", 64, 64, wood_flat(mul(GREY, 1.06), 691, 1.0, along="y", w=8)),
    "AJ283LPG": ("wall", 16, 40, lambda out: Pic(16, 40).paint(lambda x, y, o: mul(grain(y, x, OAK, 697), 0.92))),
    "AJ283LPH": ("wall", 16, 40, lambda out: Pic(16, 40).paint(lambda x, y, o: mul(grain(y, x, GREY, 697, 1.0), 0.92))),
    "AJ283LFS": ("wall", 64, 64, lambda out: Pic(64, 64).paint(lambda x, y, o: beam(x, y, 6, GREY, 693, 1.0) if y < 6 else mul((52, 46, 40), 0.40 + 0.4 * vn(x, y, 8, 5, 695)))),
    # the way
    "AJ283WWA": ("wall", 64, 43, wainscot), "AJ283WCR": ("wall", 64, 8, beam_side(8, mul(WAX, 1.10), 751, knots=False)), "AJ283WFW": ("flat", 64, 64, wood_flat(mul(WAX, 1.05), 753, along="y")),
    "AJ283WFX": ("flat", 64, 64, wood_flat(mul(WAX, 0.92), 755)), "AJ283WPO": ("wall", 8, 117, post(8, 117, WAX, 757, foot=2, knots=False)), "AJ283WBM": ("wall", 64, 11, beam_side(11, WAX, 759)),
    "AJ283WBT": ("flat", 64, 64, wood_flat(mul(WAX, 1.15), 761, along="y", w=None)), "AJ283WSH": ("wall", 16, 64, shutter), "AJ283WFR": ("wall", 64, 64, casement), "AJ283WNI": ("wall", 64, 64, night),
    "AJ283WRV": ("wall", 16, 64, lambda out: Pic(16, 64).paint(lambda x, y, o: mul(grain(y, x, WAX, 763), 0.62 + 0.02 * x))), "AJ283WLN": ("wall", 8, 13, lantern(8, 13)),
    "AJ283WCO": ("wall", 20, 24, coil_on_peg),
    # the store
    "AJ283SFR": ("wall", 192, 80, shelves_front(False)), "AJ283SFN": ("wall", 192, 80, shelves_front(True)), "AJ283SLO": ("wall", 192, 80, shelves_load(False)),
    "AJ283SLN": ("wall", 192, 80, shelves_load(True)), "AJ283SBK": ("wall", 64, 112, lambda out: Pic(64, 112).paint(lambda x, y, o: mul(planks(y, x, 10.67, DARK, 765, per=112, nails=0, butt=False), 0.7))),
    "AJ283SBN": ("wall", 64, 112, lambda out: Pic(64, 112).paint(lambda x, y, o: mul(planks(y, x, 10.67, GREY, 765, 1.0, per=112, nails=0, butt=False), 0.6))),
    "AJ283SWC": ("tile", 64, 32, counter_side(False)), "AJ283SWN": ("tile", 64, 32, counter_side(True)), "AJ283SBT": ("tile", 64, 30, staves(False)), "AJ283SBS": ("tile", 64, 13, staves(True, 13)),
    "AJ283SBH": ("flat", 64, 64, barrel_heads), "AJ283SDK": ("flat", 64, 64, flat_of(lambda x, y: mul((58, 50, 40), 0.5 + 0.5 * vn2(x, y, 4, 767)))),
    "AJ283SBE": ("wall", 72, 14, beam_side(14, mul(OAK, 0.92), 769, w=72)), "AJ283SBO": ("wall", 72, 14, beam_side(14, GREY, 769, 1.0, w=72, moss=0.5)),
    "AJ283SAR": ("wall", 64, 4, scale_iron(False)), "AJ283SAF": ("flat", 64, 64, flat_of(lambda x, y: mul((150, 124, 66), 0.86 + 0.24 * vn2(x, y, 5.33, 771)))),
    "AJ283SAO": ("wall", 64, 4, lambda out: Pic(64, 4).paint(lambda x, y, o: mul(mix((112, 84, 56), RUST, 0.5 * vn(x, y, 4, 2, 571)), 0.8 + 0.4 * vn(x, y, 4, 2, 573)))), "AJ283SAG": ("flat", 64, 64, flat_of(lambda x, y: mul(mix((112, 84, 56), RUST, 0.5 * vn2(x, y, 4, 773)), 0.8 + 0.4 * vn2(x, y, 5.33, 771)))),
    "AJ283SPR": ("wall", 16, 48, pan_ropes), "AJ283SX1": ("wall", 12, 10, small_box),
    "AJ283SSK": ("wall", 64, 10, sack_side(False)), "AJ283SSN": ("wall", 64, 10, sack_side(True)), "AJ283SSF": ("flat", 64, 64, sack_top(False)), "AJ283SSG": ("flat", 64, 64, sack_top(True)),
    "AJ283SCO": ("tile", 64, 8, coil_side), "AJ283SCT": ("flat", 64, 64, coil_top), "AJ283STA": ("wall", 64, 112, cave_wall(64, tally(False), -2748 % 64)),
    "AJ283STN": ("wall", 64, 112, cave_wall(64, tally(True), -2748 % 64)), "AJ283SLF": ("flat", 64, 64, slid), "AJ283SLS": ("wall", 64, 24, slid_side), "AJ283SFL": ("flat", 64, 64, on_floor(-736, 2764, sprung)),
}
