"""The brushes MAP28's looks are painted with (tools/gfx_look28_<n>.py; tools/look28.py puts the pictures together). A Pic
is measured in map units and painted K times as large; x and y are in units, from its left and its top."""
import math

from gfx import Img, digit, text  # noqa: F401 (digit and text for the looks)

K = 2


def rnd(i, j, s):
    """A number 0..1 of its own for each whole i, j and seed."""
    n = (int(i) * 374761393 + int(j) * 668265263 + int(s) * 2147483647 + 12345) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    n = ((n ^ (n >> 15)) * 2246822519) & 0xffffffff
    return (n ^ (n >> 16)) / 4294967295.0


def soft(t):
    return 0.0 if t <= 0 else 1.0 if t >= 1 else t * t * (3 - 2 * t)


def vn(x, y, cx, cy, seed, per=64):
    """Soft noise 0..1 in cells cx by cy units, round every `per` units along x."""
    n = max(1, round(per / cx))
    u, v = x / per * n, y / cy
    i, j = math.floor(u), math.floor(v)
    a, b = soft(u - i), soft(v - j)
    p, q = i % n, (i + 1) % n
    t = rnd(p, j, seed) * (1 - a) + rnd(q, j, seed) * a
    w = rnd(p, j + 1, seed) * (1 - a) + rnd(q, j + 1, seed) * a
    return t * (1 - b) + w * b


def vn2(x, y, c, seed, per=64):
    """The same round along y as well (flats)."""
    n = max(1, round(per / c))
    u, v = x / per * n, y / per * n
    i, j = math.floor(u), math.floor(v)
    a, b = soft(u - i), soft(v - j)
    t = rnd(i % n, j % n, seed) * (1 - a) + rnd((i + 1) % n, j % n, seed) * a
    w = rnd(i % n, (j + 1) % n, seed) * (1 - a) + rnd((i + 1) % n, (j + 1) % n, seed) * a
    return t * (1 - b) + w * b


def cloud(x, y, c, seed, per=64):
    return 0.62 * vn(x, y, c, c, seed, per) + 0.26 * vn(x, y, c / 2, c / 2, seed + 1, per) + 0.12 * vn(x, y, c / 4, c / 4, seed + 2, per)


def cloud2(x, y, c, seed, per=64):
    return 0.62 * vn2(x, y, c, seed, per) + 0.26 * vn2(x, y, c / 2, seed + 1, per) + 0.12 * vn2(x, y, c / 4, seed + 2, per)


def mix(a, b, t):
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)


def mul(c, f):
    return (c[0] * f, c[1] * f, c[2] * f)


class Pic:
    def __init__(self, w, h, c=None):
        self.uw, self.uh, self.w, self.h = w, h, w * K, h * K
        self.px = [(c[0], c[1], c[2], 255) if c else (0, 0, 0, 0)] * (self.w * self.h)

    def paint(self, fn, box=None):
        """fn(x, y, colour below or None) -> a colour, or None to leave the pixel."""
        x1, y1, x2, y2 = box or (0, 0, self.uw, self.uh)
        for j in range(max(0, round(y1 * K)), min(self.h, round(y2 * K))):
            for i in range(max(0, round(x1 * K)), min(self.w, round(x2 * K))):
                o = self.px[j * self.w + i]
                c = fn((i + 0.5) / K, (j + 0.5) / K, o[:3] if o[3] else None)
                if c is not None:
                    self.px[j * self.w + i] = (c[0], c[1], c[2], 255)
        return self

    def rect(self, x1, y1, x2, y2, c):
        return self.paint(lambda x, y, o: c, (x1, y1, x2, y2))

    def bevel(self, x1, y1, x2, y2, c, up=1.3, down=0.6, grain=0.05, seed=5):
        """A slab of one colour, its top and left edges lit, its bottom and right ones dark."""
        e = 1 / K

        def f(x, y, o):
            k = up if y < y1 + e or x < x1 + e else down if y > y2 - e or x > x2 - e else 1.0
            return mul(c, k * (1 + grain * (rnd(x * K, y * K, seed) - 0.5) * 2))
        return self.paint(f, (x1, y1, x2, y2))

    def shadow(self, x1, y1, x2, y2, a=0.45):
        """What is below darkened, softly toward the box's right and bottom."""
        def f(x, y, o):
            if o is None:
                return None
            t = min(1, (x2 - x) / 2, (y2 - y) / 2)
            return mul(o, 1 - a * max(0, t))
        return self.paint(f, (x1, y1, x2, y2))

    def clear(self, x1, y1, x2, y2):
        for j in range(round(y1 * K), round(y2 * K)):
            for i in range(round(x1 * K), round(x2 * K)):
                self.px[j * self.w + i] = (0, 0, 0, 0)

    def line(self, x1, y1, x2, y2, c, t=0.5, a=1.0):
        """A line t units thick."""
        d = math.hypot(x2 - x1, y2 - y1) or 1e-9

        def f(x, y, o):
            s = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / (d * d)))
            if math.hypot(x - x1 - s * (x2 - x1), y - y1 - s * (y2 - y1)) <= t / 2 + 0.05:
                return c if a >= 1 or o is None else mix(o, c, a)
            return None
        return self.paint(f, (min(x1, x2) - t, min(y1, y2) - t, max(x1, x2) + t, max(y1, y2) + t))

    def disc(self, cx, cy, r, fn):
        """fn: a colour, or fn(x, y, o, distance from the middle 0..1)."""
        def f(x, y, o):
            d = math.hypot(x - cx, y - cy)
            if d > r:
                return None
            return fn(x, y, o, d / r) if callable(fn) else fn
        return self.paint(f, (cx - r - 1, cy - r - 1, cx + r + 1, cy + r + 1))

    def stamp(self, im, x, y):
        """Another Pic (or an Img of the same scale) laid on at x, y; what is clear in it stays."""
        for j in range(im.h):
            for i in range(im.w):
                p = im.px[j * im.w + i]
                u, v = round(x * K) + i, round(y * K) + j
                if p[3] and 0 <= u < self.w and 0 <= v < self.h:
                    self.px[v * self.w + u] = tuple(p)

    def write(self, s, x, y, c, k=1):
        """gfx.text at k pixels a dot; x, y in units."""
        im = Img(self.w, self.h, (0, 0, 0, 0))
        text(im, s, round(x * K), round(y * K), c, k)
        for n, p in enumerate(im.px):
            if p[3]:
                self.px[n] = tuple(p)

    def img(self):
        im = Img(self.w, self.h)
        im.px = [[max(0, min(255, int(p[0] + 0.5))), max(0, min(255, int(p[1] + 0.5))), max(0, min(255, int(p[2] + 0.5))), p[3]]
                 for p in self.px]
        return im

    def png(self):
        return self.img().png()


def from_png(data, k=K):
    """A picture of the game's own (1 pixel a unit) as a Pic."""
    from gfx import unpng
    im = unpng(data)
    p = Pic(im.w, im.h)
    p.px = [tuple(im.px[(j // k) * im.w + i // k]) for j in range(im.h * k) for i in range(im.w * k)]
    return p


# --- masonry -----------------------------------------------------------------------------------------------------------
RED = (128, 67, 53)
BLUE = (74, 82, 100)
LIME = (150, 138, 122)                  # mortar


def bond(x, y, base=RED, seed=1, phase=0, course=6.0, top=0.0, per=64, mortar=LIME, var=0.13, age=0.0, first=0):
    """Brick in English bond at x, y: a course of stretchers (three in 64), a course of headers (six), over each other's
    middles. `phase`: the place of the picture's left edge along the wall, so that a piece fits the tile round it.
    `age` 0..1: arrises gone, faces blown."""
    x += phase
    j = math.floor((y - top) / course)
    v = y - top - j * course
    if (j + first) % 2 == 0:
        L, off = 64 / 3, 0.0
    else:
        L, off = 32 / 3, 16 / 3
    i = math.floor((x - off) / L)
    u = x - off - i * L
    i %= round(per / L)
    s = rnd(i, j, seed)
    e = 0.5
    if v < e or u < e:                                                     # the joint, in the shade of the brick over it
        f = 0.60 if v < e else 0.72
        return mul(mortar, f * (0.92 + 0.16 * rnd(x * K, y * K, seed + 3)))
    c = mul(base, 1 + var * (s - 0.5) * 2)
    t = rnd(i, j, seed + 1)
    if t < 0.12:                                                             # burnt headers
        c = mix(c, (72, 52, 58), 0.55)
    elif t > 0.88:
        c = mix(c, (176, 104, 70), 0.35)
    if v < 2 * e or u < 2 * e:
        c = mul(c, 1.14)
    elif v > course - e or u > L - e:
        c = mul(c, 0.80)
    c = mul(c, 0.94 + 0.12 * vn(x, y, 2, 1.5, seed + 5, per) + 0.05 * (rnd(x * K, y * K, seed + 7) - 0.5))
    if age and rnd(i, j, seed + 11) < age:                                   # its face blown off
        n = vn(x, y, 3, 2, seed + 13, per)
        if n > 0.35:
            c = mul(mix(c, (150, 96, 74), 0.4), 0.72 + 0.3 * n)
    return c


def dirt(x, y, c, seed, amount=0.3, cell=16, per=64):
    """Soot and damp in soft clouds."""
    return mul(c, 1 - amount * soft((cloud(x, y, cell, seed, per) - 0.35) * 1.8))


def runs(x, y, seed, per=64, cell=3.0, length=60):
    """0..1: streaks that run down from the top."""
    n = vn(x, 0, cell, 1, seed, per)
    return max(0.0, (n - 0.55) / 0.45) * max(0.0, 1 - y / (length * (0.4 + n)))


def flags(x, y, base, seed, rows, per=64, joint=0.5):
    """Stone flags: rows [(height, [widths])] that fill per by per."""
    v = y % per
    for j, (h, widths) in enumerate(rows):
        if v < h:
            break
        v -= h
    u = (x + rnd(j, 5, seed) * 0) % per
    for i, w in enumerate(widths):
        if u < w:
            break
        u -= w
    if v < joint or u < joint:
        return mul((62, 58, 54), 0.8 + 0.3 * rnd(x * K, y * K, seed))
    c = mul(base, 0.88 + 0.24 * rnd(i, j, seed + 1))
    if v < 2 * joint or u < 2 * joint:
        c = mul(c, 1.12)
    elif v > h - joint or u > w - joint:
        c = mul(c, 0.82)
    return mul(c, 0.86 + 0.22 * cloud2(x, y, 16, seed + 2, per) + 0.10 * (vn2(x, y, 2, seed + 4, per) - 0.5))


def boards(x, y, c, w=6.0, seed=1, along="y"):
    """Timber boards w wide, their grain along y."""
    if along == "x":                                                       # (round every 64 along the boards)
        x, y = y, x
    i = math.floor(x / w)
    u = x - i * w
    k = 0.86 + 0.26 * rnd(i, 0, seed)
    if u < 0.5:
        k *= 0.5
    elif u < 1.0:
        k *= 1.14
    g = vn(y, x, 12.8, 0.8, seed + 2) if along == "x" else vn(x, y, 0.8, 14, seed + 2, 256)
    return mul(c, k * (0.86 + 0.26 * g))


def round_bar(u, w):
    """The light on a round bar, u across its width w."""
    t = (u / w) * 2 - 1
    return 0.55 + 0.75 * max(0.0, 1 - (t + 0.35) ** 2)
