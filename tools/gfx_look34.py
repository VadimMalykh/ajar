"""MAP34's looks (tools/look34.py; PLAN.md, "Look: MAP34 (started 2026-12-27)"): what every look 1..3 has ("the base"), and
the tools its modules (tools/gfx_look34_<n>.py) draw with. Nothing here is imported with AJAR_LOOK34 unset.

  the walls     W(t, h): the Institute's lab wall (gfx_institute "LA", 2 THEN, 3 NOW) laid for a room h high, so that every
                room has it as rooms 2 and 3 do, 192 high: the plaster or tile from the ceiling down, the same courses at the
                floor. S, B: the same with a shutter's slats, a cell's bolted steel at its foot. FACE: a step's or a pit's
                side. LEVER, START: the rig's and the valve's wall pieces on it, each as high as its wall.
  the bodies    Mesh: boxes, tubes and sheets with a skin of its own, painted by materials (steel(), paint(), brass() ...:
                functions of a face's u, v in units), written as Wavefront models
  the letters   write(): capitals of round strokes, for plates, signs and boards

Names: J4W.. J4S.. J4B.. J4F.. J4L.. (walls), J40.. (the base's sprites, models, flats), J4<n>.. (look n's).
"""
import math

from gfx import Img, unpng
from gfx_look28 import cloud, mix, mul, rnd, soft, vn

# =====================================================================================================================
# colours
# =====================================================================================================================
STEEL, IRON, BLACK = (126, 134, 140), (74, 80, 86), (30, 31, 33)
GREEN, CREAM = (86, 112, 100), (214, 206, 180)              # the Institute's machine paint; its enamel
BRASS, INK = (188, 158, 86), (34, 32, 28)
YELLOW, WHITE = (214, 172, 44), (232, 232, 224)
RUST, RUST_D, RUST_L = (104, 62, 38), (62, 40, 28), (132, 84, 52)
DUST = (150, 142, 122)


# =====================================================================================================================
# letters: strokes on a field 4 wide, 6 high
# =====================================================================================================================
def _arc(cx, cy, rx, ry, a, b, n=8):
    return [(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy - ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]


STROKES = {
    "A": [[(0, 6), (2, 0), (4, 6)], [(0.8, 4), (3.2, 4)]],
    "B": [[(0, 0), (0, 6)], [(0, 0), (2.4, 0)] + _arc(2.4, 1.45, 1.4, 1.45, 90, -90) + [(0, 2.9)], [(2.4, 2.9)] + _arc(2.4, 4.45, 1.6, 1.55, 90, -90) + [(0, 6)]],
    "C": [_arc(2.1, 3, 2.1, 3, 45, 315, 14)],
    "D": [[(0, 0), (0, 6), (1.6, 6)] + _arc(1.6, 3, 2.4, 3, -90, 90, 10) + [(0, 0)]],
    "E": [[(3.7, 0), (0, 0), (0, 6), (3.7, 6)], [(0, 2.9), (3, 2.9)]],
    "F": [[(3.7, 0), (0, 0), (0, 6)], [(0, 2.9), (3, 2.9)]],
    "G": [_arc(2.1, 3, 2.1, 3, 45, 350, 14) + [(2.4, 3.4)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(2, 0), (2, 6)]],
    "J": [[(3.4, 0), (3.4, 4.4)] + _arc(1.8, 4.4, 1.6, 1.6, 0, -180)],
    "K": [[(0, 0), (0, 6)], [(3.8, 0), (0, 3.6)], [(1.4, 2.4), (4, 6)]],
    "L": [[(0, 0), (0, 6), (3.7, 6)]],
    "M": [[(0, 6), (0, 0), (2.2, 4), (4.4, 0), (4.4, 6)]],
    "N": [[(0, 6), (0, 0), (4, 6), (4, 0)]],
    "O": [_arc(2.1, 3, 2.1, 3, 0, 360, 18)],
    "P": [[(0, 6), (0, 0), (2.4, 0)] + _arc(2.4, 1.6, 1.5, 1.6, 90, -90) + [(0, 3.2)]],
    "Q": [_arc(2.1, 3, 2.1, 3, 0, 360, 18), [(2.6, 4.4), (4.2, 6.2)]],
    "R": [[(0, 6), (0, 0), (2.4, 0)] + _arc(2.4, 1.6, 1.5, 1.6, 90, -90) + [(0, 3.2)], [(2, 3.2), (4, 6)]],
    "S": [_arc(2, 1.55, 1.8, 1.55, 30, 270, 9) + _arc(2, 4.5, 1.9, 1.5, 90, -150, 9)],
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 6)]],
    "U": [[(0, 0), (0, 4)] + _arc(2, 4, 2, 2, 180, 360) + [(4, 0)]],
    "V": [[(0, 0), (2, 6), (4, 0)]],
    "W": [[(0, 0), (1.2, 6), (2.6, 1.4), (4, 6), (5.2, 0)]],
    "X": [[(0, 0), (4, 6)], [(4, 0), (0, 6)]],
    "Y": [[(0, 0), (2, 3), (4, 0)], [(2, 3), (2, 6)]],
    "Z": [[(0, 0), (4, 0), (0, 6), (4, 6)]],
    "0": [_arc(2, 3, 1.9, 3, 0, 360, 18)],
    "1": [[(0.8, 1.2), (2.2, 0), (2.2, 6)]],
    "2": [_arc(2, 1.7, 1.8, 1.7, 160, -30, 8) + [(0.1, 6), (3.9, 6)]],
    "3": [_arc(1.9, 1.5, 1.7, 1.5, 150, -90, 8) + _arc(1.9, 4.5, 1.9, 1.5, 90, -150, 8)],
    "4": [[(3, 6), (3, 0), (0, 4.2), (4.2, 4.2)]],
    "5": [[(3.6, 0), (0.5, 0), (0.3, 2.7)] + _arc(1.9, 4.1, 1.9, 1.9, 120, -140, 9)],
    "6": [_arc(2, 4.1, 1.8, 1.9, 0, 360, 14), [(0.2, 4), (1, 1.6), (3, 0)]],
    "7": [[(0, 0), (4, 0), (1.4, 6)]],
    "8": [_arc(2, 1.5, 1.6, 1.5, 0, 360, 12), _arc(2, 4.5, 1.9, 1.5, 0, 360, 12)],
    "9": [_arc(2, 1.9, 1.8, 1.9, 0, 360, 14), [(3.8, 2), (3, 4.6), (1, 6)]],
    ".": [[(0.4, 5.8), (0.5, 6)]], ":": [[(0.4, 1.8), (0.5, 1.8)], [(0.4, 4.8), (0.5, 4.8)]], "-": [[(0.4, 3.2), (2.6, 3.2)]],
    ">": [[(0, 3), (5.4, 3)], [(3.2, 0.8), (5.6, 3), (3.2, 5.2)]], "<": [[(0.2, 3), (5.6, 3)], [(2.4, 0.8), (0, 3), (2.4, 5.2)]],
    " ": [],
}
WIDTHS = {"I": 4 * 0.6, "M": 4.4, "W": 5.2, ".": 0.9, ":": 0.9, "-": 3, " ": 2.4, "1": 3, ">": 5.6, "<": 5.6}


def text_w(s, h, gap=1.5):
    """How long `s` is with capitals h high."""
    return (sum(WIDTHS.get(c, 4) + gap for c in s) - gap) * h / 6


def write(px, W, H, s, x, y, h, c, bold=0.95, k=1.0):
    """`s` into the pixels px (W by H of them, k a unit), its capitals h units high, their top left at x, y (units)."""
    f = h / 6 * k
    r = max(0.55, bold * f / 2)
    x, y = x * k, y * k
    for ch in s:
        ox = -0.8 if ch == "I" else 0
        for line in STROKES[ch]:
            pts = [(x + (p[0] + ox) * f, y + p[1] * f) for p in line]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                d2 = (x2 - x1) ** 2 + (y2 - y1) ** 2 or 1e-9
                for j in range(max(0, int(min(y1, y2) - r - 1)), min(H, int(max(y1, y2) + r + 2))):
                    for i in range(max(0, int(min(x1, x2) - r - 1)), min(W, int(max(x1, x2) + r + 2))):
                        t = max(0, min(1, ((i + 0.5 - x1) * (x2 - x1) + (j + 0.5 - y1) * (y2 - y1)) / d2))
                        a = r + 0.5 - math.hypot(i + 0.5 - x1 - t * (x2 - x1), j + 0.5 - y1 - t * (y2 - y1))
                        if a > 0:
                            o = px[j * W + i]
                            px[j * W + i] = mix(o, c, min(1, a)) + ((max(o[3], int(255 * min(1, a))),) if len(o) > 3 else ())
        x += (WIDTHS.get(ch, 4) + 1.5) * f


# =====================================================================================================================
# materials: f(u, v, w, h, seed) -> a colour, u and v units from a face's left and top, w and h its size
# =====================================================================================================================
def aged(c, u, v, seed, rust=0.6, dirt=0.3):
    """The colour c after forty years: rust in patches with a dark rim, runs down from them, a film of dirt."""
    n = cloud(u + 7 * seed, v, 13, seed + 3)
    c = mix(c, DUST, dirt * (0.4 + 0.6 * vn(u, v, 9, 9, seed + 5)))
    k = soft((n - 0.74 + 0.36 * rust) * 5) * (0.62 + 0.38 * vn(u, v, 2.5, 2.5, seed + 4))
    if k > 0:
        c = mix(c, mix(RUST_D, mix(RUST, RUST_L, rnd(u * 2, v * 2, seed)), soft((k - 0.3) * 1.6)), k)
    run = vn(u, 0, 2.2, 1, seed + 8)
    if run > 0.68:
        c = mix(c, RUST_D, (run - 0.68) * 1.6 * rust * (0.5 + 0.5 * vn(u, v, 3, 24, seed + 9)))
    return c


def metal(base, now=False, rust=0.6, grain=0.07, dirt=0.3):
    def f(u, v, w, h, s):
        c = mul(base, 1 - grain / 2 + grain * vn(u, v, 5, 1.2, s) + grain * (rnd(u * 2, v * 2, s) - 0.5))
        return aged(c, u, v, s, rust, dirt) if now else c
    return f


def riveted(base, now=False, step=8, inset=2.0, r=0.8, rust=0.6):
    """A plate with rivets along its edges."""
    m = metal(base, now, rust)

    def f(u, v, w, h, s):
        c = m(u, v, w, h, s)
        ex, ey = min(inset, w / 2), min(inset, h / 2)            # (a narrow plate: one row down its middle)
        nx, ny = (0 if q < 1 else max(1, round(q / step)) for q in (w - 2 * ex, h - 2 * ey))
        px, py = (w - 2 * ex) / nx if nx else 1, (h - 2 * ey) / ny if ny else 1
        i, j = round((u - ex) / px), round((v - ey) / py)
        if 0 <= i <= nx and 0 <= j <= ny and (i in (0, nx) or j in (0, ny)):
            dx, dy = u - ex - i * px, v - ey - j * py
            d = math.hypot(dx, dy)
            if d < r:
                return mul(c, 1.35 - 0.5 * (dx + dy) / r)
            if d < r + 0.5:
                return mul(c, 0.62)
        return c
    return f


def stripes(a=YELLOW, b=BLACK, now=False, wide=8, rust=0.22):
    """The hazard's slanting bars."""
    def f(u, v, w, h, s):
        c = a if (u + v) % (2 * wide) < wide else b
        c = mul(c, 0.94 + 0.1 * vn(u, v, 4, 4, s))
        if now:
            if cloud(u, v, 6, s + 2) > 0.62:                           # worn through to the iron
                c = mix(c, IRON, 0.8)
            c = aged(c, u, v, s, rust, 0.3)
        return c
    return f


def mesh_wire(step=6.0, t=0.55, c=(150, 156, 158), now=False):
    """Woven wire: clear between the wires."""
    def f(u, v, w, h, s):
        p, q = (u + v) % step, (u - v) % step
        d = min(p, step - p, q, step - q)
        if d > t * 1.42 / 2 + 0.2:
            return (0, 0, 0, 0)
        k = mul(c, 1.15 if d < 0.25 else 0.8)
        return aged(k, u, v, s, 0.7, 0.2) if now else k
    return f


def glass(tint=(170, 214, 214), a=46, now=False):
    """A pane: thin colour, two slanting glints, brighter at its rim; NOW blind with dirt."""
    def f(u, v, w, h, s):
        e = min(u, v, w - u, h - v)
        k = a + (60 if e < 0.8 else 0)
        c = tint
        q = (u * 1.0 + v * 0.62 + 9 * rnd(s, 1, 4)) % (h * 0.9)
        if q < 3.2 or 5.4 < q < 6.6:
            c, k = (250, 255, 255), 150 if q < 3.2 else 110
        if now:
            n = cloud(u, v, 14, s)
            c, k = mix(c, DUST, 0.75), 90 + 120 * n
        return (c[0], c[1], c[2], min(255, int(k)))
    return f


def wood(base=(120, 86, 54), now=False, board=8.0, along="u"):
    def f(u, v, w, h, s):
        p, q = (u, v) if along == "u" else (v, u)
        i, t = divmod(q, board)
        c = mul(base, 0.86 + 0.24 * rnd(i, 1, s))
        c = mul(c, 0.86 + 0.26 * vn(p + 31 * i, q, 17, 0.8, s) + 0.06 * rnd(p * 2, q * 2, s))
        if t < 0.5:
            c = mul(c, 0.5)
        if now:
            c = mix(mul(mix(c, (128, 122, 110), 0.6), 0.9), DUST, 0.45 * vn(u, v, 9, 7, s + 2))
        return c
    return f


def plain(c, grain=0.05):
    return lambda u, v, w, h, s: mul(c, 1 - grain / 2 + grain * rnd(u * 2, v * 2, s))


def lens(c):
    """A lamp's glass, lit: whitest in its middle."""
    def f(u, v, w, h, s):
        d = math.hypot(u - w / 2, (v - h / 2) * w / max(h, 0.1)) / (w / 2)
        return mix((255, 255, 246), c, soft(d))
    return f


def board(lines, base=BRASS, ink=INK, rim=None, now=False, pad=2.0, worn=0.1, scale=None, align="c"):
    """An enamelled or brass plate with its words: `lines` (text, height), in the middle, evenly down it."""
    cache = {}

    def paint(w, h, k, s):
        W, H = round(w * k), round(h * k)
        px = []
        r = rim or mul(base, 0.6)
        for j in range(H):
            for i in range(W):
                u, v = (i + 0.5) / k, (j + 0.5) / k
                e = min(u, v, w - u, h - v)
                c = mul(base, 0.95 + 0.07 * vn(u, v, 7, 5, s) + 0.03 * rnd(i, j, s))
                if 0.9 < e < 1.7:
                    c = r
                px.append(c)
        tall = sum(t[1] for t in lines)
        gap = (h - 2 * pad - tall) / (len(lines) + 1)
        y = pad + gap
        for t, th in lines:
            tw = text_w(t, th)
            assert tw <= w - 2 * pad + 0.5, f"{t}: {tw:.0f} wide on a plate {w:g}"
            write(px, W, H, t, (w - tw) / 2 if align == "c" else pad + 1.5, y, th, ink, 0.95, k)
            y += th + gap
        for x0, y0 in ((2.6, 2.6), (w - 2.6, 2.6), (2.6, h - 2.6), (w - 2.6, h - 2.6)):          # its screws
            for j in range(H):
                for i in range(W):
                    d = math.hypot((i + 0.5) / k - x0, (j + 0.5) / k - y0)
                    if d < 0.8:
                        px[j * W + i] = mul(r, 1.5 if d < 0.5 else 0.6)
        if now:
            for j in range(H):
                for i in range(W):
                    u, v = (i + 0.5) / k, (j + 0.5) / k
                    px[j * W + i] = aged(px[j * W + i], u, v, s, worn, 0.35)
        return px, W, H

    def f(u, v, w, h, s, k):
        key = (w, h, k, s)
        if key not in cache:
            cache[key] = paint(w, h, k, s)
        px, W, H = cache[key]
        return px[min(H - 1, int(v * k)) * W + min(W - 1, int(u * k))]
    f.exact = True
    return f


# =====================================================================================================================
# bodies
# =====================================================================================================================
LAMP = (0.42, -0.36, 0.83)
SKIN = 512


def unit(v):
    n = math.sqrt(sum(a * a for a in v)) or 1.0
    return tuple(a / n for a in v)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def light(n):
    return 0.66 + 0.40 * max(0.0, sum(a * b for a, b in zip(n, LAMP))) + 0.06 * n[2]


class Mesh:
    """A body and its skin. x out of the wall (or east), y to the right as one before it sees it, z up from the thing. `k`:
    texels a unit. Every face is drawn from both sides."""

    def __init__(self, k=2, now=False, dusty=0.0):
        self.k, self.now, self.dusty = k, now, dusty
        self.v, self.t, self.f = [], [], []
        self.x = self.y = self.row = 0
        self.rows = []
        self.n = 0
        self.same, self.mats = {}, []

    def region(self, w, h):
        w, h = max(1, w), max(1, h)
        assert w <= SKIN, f"a face {w} texels wide"
        if self.x + w > SKIN:
            self.x, self.y, self.row = 0, self.y + self.row + 1, 0
        r = (self.x, self.y, w, h)
        self.x += w + 1
        self.row = max(self.row, h)
        while len(self.rows) < self.y + self.row + 1:
            self.rows.append([(0, 0, 0, 0)] * SKIN)
        return r

    def face(self, pts, uvs):
        i = len(self.v)
        self.v += pts
        self.t += uvs
        for tri in ((0, 1, 2), (0, 2, 3)):
            if len({tuple(round(c, 3) for c in pts[q]) for q in tri}) == 3:
                self.f.append([i + q for q in tri])
                self.f.append([i + q for q in reversed(tri)])

    def painted(self, w, h, mat, n=None, edge=True, k=None, up=False, shade=1.0, normal=None):
        """A piece of the skin w by h units wearing `mat`: lit for the normal n (or normal(u, v)), its edges worn bright
        above and dark below."""
        k = k or self.k
        key = (id(mat), round(w, 2), round(h, 2), k, round(light(n) * shade, 2) if n else shade, edge, up)
        if normal is None and key in self.same:                     # (a face like one that is painted: the same piece)
            return self.same[key]
        self.mats.append(mat)                                       # (kept, so that no other gets its id)
        self.n += 1
        s = self.n * 17 % 251
        W, H = max(1, round(w * k)), max(1, round(h * k))
        r = self.region(W, H)
        exact = getattr(mat, "exact", False)
        lt = light(n) * shade if n else shade
        for j in range(H):
            row = self.rows[r[1] + j]
            for i in range(W):
                u, v = (i + 0.5) * w / W, (j + 0.5) * h / H
                c = mat(u, v, w, h, s, k) if exact else mat(u, v, w, h, s)
                if len(c) > 3 and c[3] == 0:
                    continue
                a = c[3] if len(c) > 3 else 255
                q = light(normal(u / w, v / h)) * shade if normal else lt
                if edge and min(w, h) > 1.4:
                    if v < 0.6 or u < 0.5:
                        q *= 1.22
                    elif v > h - 0.6 or u > w - 0.5:
                        q *= 0.68
                c = mul(c, q)
                if up and self.dusty:
                    c = mix(c, DUST, self.dusty * (0.55 + 0.45 * vn(u, v, 6, 5, s)))
                row[r[0] + i] = (c[0], c[1], c[2], a)
        if normal is None:
            self.same[key] = r
        return r

    def uv(self, r, a, b):
        return (r[0] + 0.5 + a * (r[2] - 1), r[1] + 0.5 + b * (r[3] - 1))

    def quad(self, p, w, h, mat, **o):
        """The points p: top left, top right, bottom right, bottom left as it is looked at."""
        n = unit(cross(tuple(a - b for a, b in zip(p[3], p[0])), tuple(a - b for a, b in zip(p[1], p[0]))))
        o.setdefault("n", n)
        r = self.painted(w, h, mat, **o)
        self.face(list(p), [self.uv(r, *q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))])

    def box(self, x1, y1, z1, x2, y2, z2, mat, faces="fblrtd", turn=None, **o):
        """A box; `faces`: f front (+x), b back, l left (-y), r right (+y), t top, d under it; mat one material or a dict
        by those letters ("*" the rest). turn(p): what is done to its points."""
        T = turn or (lambda p: p)
        F = {"f": ([(x2, y1, z2), (x2, y2, z2), (x2, y2, z1), (x2, y1, z1)], y2 - y1, z2 - z1),
             "b": ([(x1, y2, z2), (x1, y1, z2), (x1, y1, z1), (x1, y2, z1)], y2 - y1, z2 - z1),
             "l": ([(x1, y1, z2), (x2, y1, z2), (x2, y1, z1), (x1, y1, z1)], x2 - x1, z2 - z1),
             "r": ([(x2, y2, z2), (x1, y2, z2), (x1, y2, z1), (x2, y2, z1)], x2 - x1, z2 - z1),
             "t": ([(x1, y1, z2), (x1, y2, z2), (x2, y2, z2), (x2, y1, z2)], y2 - y1, x2 - x1),
             "d": ([(x2, y1, z1), (x2, y2, z1), (x1, y2, z1), (x1, y1, z1)], y2 - y1, x2 - x1)}
        for c in faces:
            p, w, h = F[c]
            if w <= 0 or h <= 0:
                continue
            mt = mat.get(c, mat.get("*")) if isinstance(mat, dict) else mat
            self.quad([T(q) for q in p], w, h, mt, up=c == "t", **o)

    def tube(self, p, q, r, mat, r2=None, n=10, caps=True, capmat=None, **o):
        """A round bar from p to q, r thick (r2 at q)."""
        r2 = r if r2 is None else r2
        d = unit(tuple(b - a for a, b in zip(p, q)))
        a = unit(cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0)))
        b = cross(d, a)
        ln = math.dist(p, q)
        ring = lambda t, c, rr: tuple(c[i] + rr * (math.cos(t) * a[i] + math.sin(t) * b[i]) for i in range(3))    # noqa: E731
        nor = lambda u, v: tuple(math.cos(2 * math.pi * u) * a[i] + math.sin(2 * math.pi * u) * b[i] for i in range(3))   # noqa: E731
        w = 2 * math.pi * max(r, r2)
        reg = self.painted(w, ln, mat, normal=nor, edge=False, **o)
        for i in range(n):
            t, s = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            self.face([ring(t, p, r), ring(s, p, r), ring(s, q, r2), ring(t, q, r2)],
                      [self.uv(reg, i / n, 0), self.uv(reg, (i + 1) / n, 0), self.uv(reg, (i + 1) / n, 1), self.uv(reg, i / n, 1)])
        if caps:
            for c, rr, m in ((p, r, -1), (q, r2, 1)):
                if rr > 0.2:
                    self.disc(c, tuple(m * v for v in d), rr, capmat or mat, n, **o)

    def disc(self, c, d, r, mat, n=12, **o):
        a = unit(cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0)))
        b = cross(d, a)
        o.setdefault("n", d)
        o.setdefault("edge", False)
        reg = self.painted(2 * r, 2 * r, mat, up=d[2] > 0.9, **o)
        P = lambda t: tuple(c[i] + r * (math.cos(t) * a[i] + math.sin(t) * b[i]) for i in range(3))    # noqa: E731
        U = lambda t: self.uv(reg, 0.5 + 0.5 * math.cos(t), 0.5 + 0.5 * math.sin(t))                    # noqa: E731
        for i in range(0, n, 2):
            t = [2 * math.pi * (i + j) / n for j in range(3)]
            self.face([tuple(c), P(t[0]), P(t[1]), P(t[2])], [self.uv(reg, 0.5, 0.5)] + [U(q) for q in t])

    def path(self, pts, r, mat, n=10, joint=None, **o):
        """A pipe through pts, with a collar (joint: its material) at each turn."""
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            self.tube(p, q, r, mat, n=n, caps=i in (0, len(pts) - 2), **o)
        for p in pts[1:-1]:
            self.ball(p, r * 1.22, joint or mat, **o)

    def ball(self, c, r, mat, n=8, m=6, squash=(1, 1, 1), **o):
        """A ball (an egg: squash)."""
        rr = r if isinstance(r, (int, float)) else max(r)
        fn = lambda a, b: (math.sin(math.pi * b) * math.cos(2 * math.pi * a), math.sin(math.pi * b) * math.sin(2 * math.pi * a), math.cos(math.pi * b))   # noqa: E731
        self.sheet(lambda a, b: tuple(c[i] + rr * squash[i] * fn(a, b)[i] for i in range(3)), n, m, 2 * math.pi * rr, math.pi * rr, mat,
                   normal=lambda a, b: fn(a, b), edge=False, **o)

    def sheet(self, fn, nu, nv, w, h, mat, **o):
        """The surface fn(a, b), a and b 0..1, in nu by nv faces, its skin w by h units."""
        reg = self.painted(w, h, mat, **o)
        P = [[fn(i / nu, j / nv) for i in range(nu + 1)] for j in range(nv + 1)]
        for j in range(nv):
            for i in range(nu):
                self.face([P[j][i], P[j][i + 1], P[j + 1][i + 1], P[j + 1][i]],
                          [self.uv(reg, a / nu, b / nv) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))])

    def files(self, name):
        """(the model, its skin)."""
        H = 16
        while H < len(self.rows):
            H *= 2
        assert H <= 2048, f"{name}: a skin {len(self.rows)} high"
        out = [f"# tools/gfx_look34.py {name}", "o " + name]
        out += [f"v {x:.2f} {z:.2f} {-y:.2f}" for x, y, z in self.v]
        out += [f"vt {u / SKIN:.5f} {1 - v / H:.5f}" for u, v in self.t]
        out += ["f " + " ".join(f"{i + 1}/{i + 1}" for i in f) for f in self.f]
        im = Img(SKIN, H, (0, 0, 0, 0))
        im.px = [tuple(max(0, min(255, int(c))) for c in p) for row in self.rows for p in row] + [(0, 0, 0, 0)] * (SKIN * (H - len(self.rows)))
        return ("\n".join(out) + "\n").encode(), im.png()


# =====================================================================================================================
# the walls
# =====================================================================================================================
DADO = {2: 0, 3: 58}            # how much of the wall's foot is laid from the floor up in a room lower or higher than 192
_LA = {}


def lab(out, t):
    if t not in _LA:
        im = unpng(out[f"textures/AJILA{t}.png"])
        _LA[t] = [[tuple(im.px[y * 64 + x][:3]) for x in range(64)] for y in range(256)]
    return _LA[t]


def wall_rows(out, t, h):
    """The lab wall for a room h high: its last row at the floor what rooms 2 and 3 (192 high) have there."""
    A = lab(out, t)
    if t == 2:                                  # tiles of 32, a steel strip under the ceiling
        rows = []
        for y in range(h):
            b = h - y                           # up from the floor
            q = 192 - b
            while q < 4:
                q += 32
            rows.append(A[y] if y < 3 else A[q])
        return rows
    foot = [A[y] for y in range(192 - DADO[3], 192)]
    top, need = [], h - DADO[3]
    for y in range(need):
        q = y
        if y > 100:                             # the plaster below its streaks, back and forth
            q = 100 + (y - 100) % 66
            q = q if q < 133 else 266 - q
        top.append(A[min(q, 132)])
    top[-1] = A[133]
    return top + foot


def whole(c):
    return tuple(max(0, min(255, int(v))) for v in c[:3]) + (255,)


def picture(rows):
    im = Img(64, len(rows))
    im.px = [whole(p) for r in rows for p in r]
    return im


def to(rows, f):
    return [[f(x, y, c) for x, c in enumerate(r)] for y, r in enumerate(rows)]


def wall(out, t, h):
    return picture(wall_rows(out, t, h))


def slats(t, x, y, n, c):
    """A roller shutter's slats, y rows down of n."""
    i, k = divmod(y, 8)
    q = mul(STEEL if t == 2 else mix(STEEL, DUST, 0.25), (0.96 if k else 0.5) * (1.22 if k == 1 else 0.8 if k == 7 else 1.0))
    if y > n - 9:
        q = mul(IRON, 1.2 if y == n - 8 else 0.9)
        if 22 <= x <= 41 and n - 6 <= y <= n - 3:
            q = (206, 206, 196) if t == 2 else (150, 140, 118)
    q = mul(q, 0.96 + 0.07 * rnd(x, y, 6))
    return aged(q, x, y, 41, 0.22, 0.35) if t == 3 else q


def shut(out, t, h, leaf=96):
    """The wall over a shutter 96 high, and the shutter."""
    return picture(to(wall_rows(out, t, h), lambda x, y, c: slats(t, x, y - h + leaf, leaf, c) if y >= h - leaf else
                      mul(IRON, 0.8 + 0.3 * (y - h + leaf + 4)) if y >= h - leaf - 3 else c))


def bolted(out, t, h, plate=72):
    """A cell's wall: the lab's over bolted steel plates, a rubbing strip between them."""
    m = riveted(mix(STEEL, IRON, 0.35), t == 3, 10, 5, 1.6, 0.35)

    def f(x, y, c):
        v = y - (h - plate)
        if v < -5:
            return mul(c, 0.9)
        if v < 0:
            return mul(IRON, 1.3 if v == -5 else 0.55 if v == -1 else 0.95)
        q = m(x + 0.5, v + 0.5, 64, plate, 9)
        return mul(q, 1.2 if v == 0 or x == 0 else 0.6 if v >= plate - 2 or x == 63 else 1)
    return picture(to(wall_rows(out, t, h), f))


def face(t, h, lip=None):
    """A step's or a pit's side, h high: concrete in shuttered lifts under a steel nosing; `lip` a material for the nosing."""
    base = (150, 152, 148) if t == 2 else (122, 116, 102)

    def f(x, y):
        c = mul(base, 0.9 + 0.2 * cloud(x, y, 21, 5) + 0.04 * rnd(x, y, 7))
        if y % 32 == 31:
            c = mul(c, 0.7)
        if (x % 32 in (7, 8)) and (y % 32 in (15, 16)):
            c = mul(c, 0.55)                                    # the ties' holes
        if t == 3:
            c = mix(c, (60, 54, 44), 0.7 * soft((vn(x, 0, 3, 1, 9) - 0.5) * 3) * (0.35 + 0.65 * vn(x, y, 4, 40, 8)))
            c = mul(c, 1 - 0.3 * soft((y - h + 40) / 40))
        if y < (lip[1] if lip else 5):
            c = lip[0](x + 0.5, y + 0.5, 64, lip[1], 3) if lip else metal(STEEL, t == 3)(x, y, 64, 5, 3)
            c = mul(c, 1.25 if y == 0 else 1)
        elif y == (lip[1] if lip else 5):
            c = mul(c, 0.45)
        return c
    return picture([[f(x, y) for x in range(64)] for y in range(h)])


def flat64(fn):
    im = Img(64, 64)
    im.px = [whole(fn(x + 0.5, y + 0.5)) for y in range(64) for x in range(64)]
    return im


# =====================================================================================================================
# the base's bodies: BASE name -> (function, how it is drawn: "" | "bright" | "clear"); a look puts its own in place of
# one by its REPLACE (same name)
# =====================================================================================================================
BASE = {}


def body(name, how=""):
    def f(fn):
        BASE[name] = (fn, how)
        return fn
    return f


# --- the arms hatch: its counter window (192 wide, from 40 to 112), the stand behind it, the rack's -----------------
@body("hatch")
def hatch():
    m = Mesh(2, True, 0.4)
    st = metal(STEEL, True, 0.35)
    for y1, y2 in ((-104, -95), (95, 104)):
        m.box(0, y1, 34, 4, y2, 120, riveted(STEEL, True, 12, 4.5, 1.1, 0.35))
    m.box(0, -104, 111, 4, 104, 120, riveted(STEEL, True, 12, 4.5, 1.1, 0.35))
    m.box(4, -98, 111, 9, 98, 119, metal(GREEN, True, 0.4), faces="flrtd")                      # the shutter's box
    m.box(-15, -96, 37, 12, 96, 41, metal(mix(STEEL, WHITE, 0.25), True, 0.25), faces="flrtd")   # the counter
    m.box(0, -104, 0, 3, 104, 37, riveted(GREEN, True, 13, 4, 1.2, 0.45), faces="flrt")          # its front
    for y in (-98, 98):
        m.box(3, y - 3, 0, 8, y + 3, 37, st, faces="flr")
    for y in (-32, 32):                                                                         # the mullions, the bar over the
        m.box(-3, y - 1.5, 41, 1, y + 1.5, 111, st)                                              # slot things are passed by
    m.box(-3, -96, 60, 1, 96, 63, st)
    m.box(-3, -96, 108, 1, 96, 111, st)
    return m


@body("hatchmesh")
def hatchmesh():
    m = Mesh(4, True)
    for y in (-94.5, -30.5, 33.5):
        m.quad([(-1, y, 108), (-1, y + 61, 108), (-1, y + 61, 63), (-1, y, 63)], 61, 45, mesh_wire(9, 0.6), edge=False)
    return m


def steps(rows, wide, now=True):
    """A stand of steps: rows (x from, x to, height), its front to +x."""
    m = Mesh(2, now, 0.3)
    for x1, x2, z in rows:
        m.box(x1, -wide / 2, 0, x2, wide / 2, z - 2, metal(mix(GREEN, IRON, 0.4), now, 0.3), faces="flr")
        m.box(x1, -wide / 2, z - 2, x2 + 1, wide / 2, z, {"t": wood((112, 84, 56), now, 20), "*": metal(STEEL, now, 0.3)})
    return m


@body("stand")
def stand():
    return steps(((-26, 0, 41), (-52, -26, 64), (-80, -52, 87)), 214)


@body("rack")
def rack():
    m = steps(((-12, 0, 1), (-24, -12, 24), (-38, -24, 46)), 222)
    for y in (-111, 111):
        m.box(-38, y - 1, 0, 1, y + 1, 72, metal(STEEL, True, 0.3))
    m.box(0, -118, -6, 4, 118, 2, riveted(STEEL, True, 14, 4, 1.1, 0.35))                       # the frame of its opening
    m.box(0, -118, 70, 4, 118, 78, riveted(STEEL, True, 14, 4, 1.1, 0.35))
    for y1, y2 in ((-118, -110), (110, 118)):
        m.box(0, y1, 2, 4, y2, 70, riveted(STEEL, True, 14, 4, 1.1, 0.35))
    return m


@body("tubelamp", "bright")
def tubelamp():
    """A tube under a ceiling or a shelf, 64 long, lit."""
    m = Mesh(2)
    m.box(-2, -31, -2.5, 2, 31, 0, plain((255, 250, 226), 0.02), edge=False)
    return m


@body("tubecase")
def tubecase():
    m = Mesh(2, True, 0.2)
    m.box(-4, -34, -1, 4, 34, 2, metal(CREAM, True, 0.35))
    for y in (-33, 33):
        m.box(-3, y - 1.5, -3.5, 3, y + 1.5, -1, metal(IRON, True, 0.4))
    return m


# --- the specimen's tank ----------------------------------------------------------------------------------------------
def tank_frame(paintc=GREEN, brass=BRASS):
    """64 square: a riveted plinth, four posts, a riveted cap with the feed's collar."""
    m = Mesh(2)
    st = riveted(STEEL, False, 9, 2.5, 0.9)
    m.box(-32, -32, 0, 32, 32, 4, riveted(IRON, False, 8, 2, 0.8))
    m.box(-30, -30, 4, 30, 30, 13, riveted(paintc, False, 7, 2.2, 0.9))
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(min(x * 30, x * 25), min(y * 30, y * 25), 13, max(x * 30, x * 25), max(y * 30, y * 25), 104, st)
    for a in (-1, 1):                                           # the rails round the panes, a middle one
        for z1, z2 in ((13, 15.5), (101, 104), (60, 61.6)):
            m.box(min(a * 29, a * 27), -25, z1, max(a * 29, a * 27), 25, z2, metal(STEEL), faces="fbtd")
            m.box(-25, min(a * 29, a * 27), z1, 25, max(a * 29, a * 27), z2, metal(STEEL), faces="lrtd")
    m.box(-32, -32, 104, 32, 32, 116, riveted(paintc, False, 7, 2.4, 0.9))
    m.box(-26, -26, 116, 26, 26, 120, riveted(IRON, False, 8, 2, 0.8))
    m.tube((0, 0, 120), (0, 0, 126), 10, metal(brass), n=16)
    for i in range(8):
        t = math.pi * i / 4
        m.tube((7.6 * math.cos(t), 7.6 * math.sin(t), 126), (7.6 * math.cos(t), 7.6 * math.sin(t), 127.5), 1.1, metal(IRON), n=6)
    return m


@body("tank")
def tank():
    return tank_frame()


@body("tankglass", "clear")
def tankglass():
    m = Mesh(3)
    g = glass()
    for z1, z2 in ((15.5, 60), (61.6, 101)):
        h = z2 - z1
        for a in (-1, 1):
            m.quad([(a * 28, -a * 25, z2), (a * 28, a * 25, z2), (a * 28, a * 25, z1), (a * 28, -a * 25, z1)], 50, h, g, edge=False, n=(0, 0, 1), shade=0.95)
            m.quad([(a * 25, a * 28, z2), (-a * 25, a * 28, z2), (-a * 25, a * 28, z1), (a * 25, a * 28, z1)], 50, h, g, edge=False, n=(0, 0, 1), shade=0.95)
    return m


@body("tanknow")
def tanknow():
    """What is left of it NOW, low enough to walk over: the plinth's plate, the bolts it was cut from, teeth of glass."""
    m = Mesh(3, True, 0.35)
    m.box(-32, -32, 0, 32, 32, 1.4, riveted(IRON, True, 8, 2, 0.9, 0.9), faces="fblrt")
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(min(x * 30, x * 25), min(y * 30, y * 25), 1.4, max(x * 30, x * 25), max(y * 30, y * 25), 3.4 + 1.2 * rnd(x + 2, y + 2, 7), metal(STEEL, True, 0.95))
    return m


@body("shards", "clear")
def shards():
    m = Mesh(3, True)
    g = glass((180, 206, 200), 120, True)
    for a in (-1, 1):
        for i in range(9):
            y = -24 + 5.4 * i
            h = 1.5 + 4.5 * rnd(i, a + 3, 8)
            m.quad([(a * 28, y + 2 * rnd(i, 1, a + 5), 1.4 + h), (a * 28, y + 2.2, 1.4 + h * 0.8), (a * 28, y + 5, 1.4), (a * 28, y, 1.4)], 5, h, g, edge=False)
            m.quad([(y + 2 * rnd(i, 2, a + 5), a * 28, 1.4 + h), (y + 2.2, a * 28, 1.4 + h * 0.7), (y + 5, a * 28, 1.4), (y, a * 28, 1.4)], 5, h, g, edge=False)
    for i in range(16):                                         # what lies about
        x, y, r = 70 * rnd(i, 1, 9) - 35, 70 * rnd(i, 2, 9) - 35, 2 + 3 * rnd(i, 3, 9)
        t = 6.28 * rnd(i, 4, 9)
        p = [(x + r * math.cos(t + q), y + r * math.sin(t + q) * 0.7, 1.7) for q in (0, 1.3, 2.9, 4.4)]
        m.quad(p, 5, 5, g, edge=False)
    return m


# --- the feed: the wheel on K's south wall (the thing on the wall at the lever's middle, facing north), its pipe --------
def wheel(now, rimc=(46, 48, 52)):
    """A hand wheel 26 across on its spindle; x out of the wall, its middle at the thing: it turns about x. Black iron, its hub
    brass (never red: RED is a door's colour); before the valve's body, whose front is 14 out."""
    m = Mesh(3, now, 0.0)
    rim = metal(mix(rimc, RUST, 0.6) if now else rimc, now, 1.0)
    hub = metal(mix(BRASS, RUST_D, 0.4) if now else BRASS, now, 0.7)
    n = 20
    P = lambda i, r=12.0, x=15.5: (x, r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n))    # noqa: E731
    for i in range(n):
        m.tube(P(i), P(i + 1), 1.35, rim, n=7, caps=False)
    for i in range(4):
        m.tube((14.6, 0, 0), P(i * 5), 1.0, rim, n=6, caps=False)
    m.tube((4, 0, 0), (17.0, 0, 0), 3.3, hub, n=12)
    m.tube((17.0, 0, 0), (18.4, 0, 0), 1.7, hub, n=6)                # its nut
    m.ball((15.5, 11.8, 0), 2.4, rim)
    return m


@body("wheel")
def wheel_then():
    return wheel(False)


@body("wheelnow")
def wheel_now():
    return wheel(True)


def feed(now, body_, band=None, bracket=IRON, end=None):
    """The pipe: up out of the floor by the wall, the valve's body behind the wheel (52 up), on up to 140, north to the
    tank's row, west to over its middle, down into the cap's collar. From the wheel's thing: x north (out of the wall), y
    west (to the right of one who faces it). NOW it is broken off on its way across the room."""
    m = Mesh(2, now, 0.3 if now else 0)
    pipe, col = metal(body_, now, 0.8), metal(IRON, now, 0.8)
    N, W, X = 128, 64, 8                                        # K's wall y 160, x 976 -> the tank's middle (912, 288)
    m.tube((X, 0, -52), (X, 0, -49), 8, riveted(IRON, now, 5, 1.4, 0.8), n=12)
    m.path([(X, 0, -49), (X, 0, 88), (end or N, 0, 88)] + ([] if end else [(N, W, 88), (N, W, 74)]), 3.4, pipe, joint=col)
    m.tube((X, 0, -8), (X, 0, 8), 6.0, metal(BRASS if not now else mix(BRASS, RUST_D, 0.4), now, 0.6), n=12)                 # the valve's body
    for z in (-9.5, 8):
        m.tube((X, 0, z), (X, 0, z + 1.6), 7.4, col, n=12)
    hang = metal(bracket, now)
    if not end:
        m.tube((N, W, 74), (N, W, 76), 8, col, n=12)
        for x in (36, 92):                                       # its hangers from the ceiling
            m.box(x - 1.5, -4.6, 84, x + 1.5, 4.6, 108, hang, faces="fblr")
        m.box(N - 4.6, 31, 84, N + 4.6, 34, 108, hang, faces="fblr")
    else:
        m.box(34.5, -4.6, 84, 37.5, 4.6, 108, hang, faces="fblr")
        m.tube((end, 0, 88), (end + 9, 1.5, 83), 3.3, metal(body_, now, 1.0), r2=2.2, n=9)         # the torn end, hanging
    if band:
        for p, q in band:
            m.tube(p, q, 3.75, metal(YELLOW if not now else mix(YELLOW, DUST, 0.35), now, 0.6), n=10, caps=False)
    return m


@body("pipe")
def pipe_then():
    return feed(False, STEEL)


@body("pipenow")
def pipe_now():
    return feed(True, mix(STEEL, RUST, 0.5), end=66)


# --- the creature's bones NOW: head to the north-west, on its side of the cell, forty years in dust ----------------------
BONE = (196, 184, 152)


def bone_mat(tone=1.0):
    def f(u, v, w, h, s):
        c = mul(BONE, tone * (0.88 + 0.2 * cloud(u, v, 5, s)))
        c = mix(c, (110, 94, 66), 0.75 * soft((cloud(u + 9, v, 7, s + 1) - 0.5) * 4))
        if vn(u, v, 1.1, 7, s + 6) > 0.86:
            c = mul(c, 0.72)                                    # cracks along it
        return c
    return f


@body("bones")
def bones():
    m = Mesh(3, True, 0.0)
    b, bd = bone_mat(), bone_mat(0.82)
    iron = metal(mix(IRON, RUST, 0.55), True, 0.95)
    long = lambda p, q, r: (m.tube(p, q, r, b, n=8), m.ball(p, r * 1.7, b), m.ball(q, r * 1.6, b))    # noqa: E731
    # the dust drifted round it
    def drift(u, v, w, h, s):
        a, b_ = u / w * 2 - 1, v / h * 2 - 1
        if math.hypot(a, b_) > 0.62 + 0.36 * cloud(u, v, 11, 5):
            return (0, 0, 0, 0)
        return mul((112, 104, 88), 0.85 + 0.3 * cloud(u, v, 9, s))
    m.quad([(-44, -47, 0.3), (-44, 47, 0.3), (44, 47, 0.3), (44, -47, 0.3)], 94, 88, drift, edge=False, n=(0, 0, 1))
    # the spine, from the pelvis (south) to the neck, bent
    S = [(-4 + 7 * math.sin(i / 12 * 2.6), -14 + 3.7 * i, 4.5 + 1.2 * math.sin(i * 0.5)) for i in range(13)]
    for p, q in zip(S, S[1:]):
        m.ball(tuple((i + j) / 2 for i, j in zip(p, q)), 2.9, b, squash=(1, 0.6, 1))
    # the ribs: arches over it, some fallen flat
    for i in range(7):
        p, k = S[3 + i], 1 - abs(i - 2.6) * 0.09
        for a in (-1, 1):
            end = 1.5 if (i, a) in ((1, 1), (4, 1), (5, -1)) else 2.85                          # (some broken off)
            arc = [(p[0] + a * 14 * k * math.sin(t), p[1] - 3.2 * math.sin(t / 2) - 0.8 * a, p[2] - 1.5 + 9.2 * k * (1 - math.cos(t)))
                   for t in (end * q / 9 for q in range(10))]
            for q, r in zip(arc, arc[1:]):
                m.tube(q, r, 1.05, b if i % 2 else bd, n=6, caps=False)
    for a in (-1, 1):                                           # the pelvis: two wings, a hole in each
        m.ball((-4 + a * 8, -19, 7.5), 8.5, b, n=10, m=6, squash=(0.85, 0.42, 0.8))
        m.ball((-4 + a * 7, -22.4, 5), 2.6, plain((40, 32, 24), 0.1), n=8, m=5)
    m.ball((-4, -17, 5), 4.6, b, squash=(1, 0.7, 1))
    # the skull, horned, on its jaw, turned to the south (to one who comes from H)
    sx, sy = -27, 35                                            # (come off, rolled aside)
    m.ball((sx, sy, 9.5), 8.6, b, n=12, m=8, squash=(1.0, 1.05, 0.86))
    m.ball((sx + 1.2, sy - 8.5, 6.0), 6.4, b, n=10, m=6, squash=(0.85, 1.25, 0.7))                 # the muzzle
    dark = plain((26, 20, 15), 0.1)
    for a in (-1, 1):
        m.ball((sx + a * 3.7, sy - 7.2, 10.4), 2.3, dark, n=8, m=6, squash=(1.1, 0.8, 0.75))       # the sockets, the brow over them
        m.tube((sx + a * 0.8, sy - 8.6, 11.6), (sx + a * 7.0, sy - 6.0, 14.0), 1.5, b, n=7)
        m.ball((sx + 1.5 + a * 1.4, sy - 15.2, 7.4), 1.1, dark, n=6, m=4)
        horn = [(sx + a * 7, sy + 1, 14), (sx + a * 12.5, sy + 1, 17), (sx + a * 16.5, sy - 2, 21), (sx + a * 17.5, sy - 6, 25.5), (sx + a * 15.5, sy - 9, 29)]
        if a > 0:                                                                                # one broken off
            horn = horn[:4]
        for i, (p, q) in enumerate(zip(horn, horn[1:])):
            r1, r2 = 3.2 - 0.68 * i, 3.2 - 0.68 * (i + 1)
            m.tube(p, q, r1, lambda u, v, w, h, s: mul((92, 78, 58), 0.7 + 0.5 * vn(u, v, 50, 1.4, s)), r2=r2, n=8)
    for i in range(6):                                                                          # its teeth
        m.tube((sx - 2.6 + 1.7 * i, sy - 14.4 + 0.6 * abs(i - 2.5), 4.0), (sx - 2.6 + 1.7 * i, sy - 14.8 + 0.6 * abs(i - 2.5), 1.4), 0.65, b, r2=0.25, n=5)
    # the arm of flesh: bones; the leg of flesh too
    long((-16, 17, 5), (-31, 9, 3), 1.7)
    long((-31, 9, 3), (-26, -5, 2.6), 1.4)
    for i in range(4):
        m.tube((-26 + 1.6 * i, -7, 2), (-27 + 2.6 * i, -14, 1.3), 0.7, b, n=5)
    long((-11, -20, 4), (-24, -33, 4), 2.1)
    long((-24, -33, 4), (-12, -43, 2.6), 1.7)
    # its gun arm and its metal leg: iron, rusted through, as they fell
    m.tube((17, 23, 5), (27, 12, 5), 3.4, iron, n=10)
    m.tube((27, 12, 5.6), (31, -14, 5), 5.4, iron, r2=4.8, n=12)
    for z in (0.25, 0.6, 0.92):
        y = 12 - 26 * z
        m.tube((27 + 4 * z, y, 5.5), (27.4 + 4 * z, y - 2.2, 5.5), 6.3, metal(mix(IRON, RUST_D, 0.4), True, 0.8), n=12)
    m.disc((31.05, -14.3, 5), (0.15, -1, 0), 3.4, plain((18, 15, 13), 0.1), n=12)
    m.box(4, -40, 0.5, 14, -20, 9, riveted(mix(IRON, RUST, 0.5), True, 4, 1.4, 0.7, 0.95))
    for a in (5.5, 12.5):
        m.tube((a, -20, 5), (a - 1, -10, 6), 1.1, metal(STEEL, True, 0.9), n=7)
    m.box(1, -47, 0.3, 20, -39, 5, riveted(mix(IRON, RUST, 0.6), True, 4, 1.2, 0.7, 0.95))
    return m


# --- the bait's places: a lamp and its sign hung over each -------------------------------------------------------------
def man(px, W, H, x, y, h, c, k):
    """The standing man of a sign, h high, his feet at y + h: a head, shoulders, legs."""
    f = h / 20
    for (x1, y1), (x2, y2), r in (((0, 2.2), (0, 2.2), 2.2), ((-2.4, 6.6), (2.4, 6.6), 1.7), ((0, 7), (0, 11.5), 2.6), ((-3.7, 7), (-3.7, 12.2), 1.05),
                                  ((3.7, 7), (3.7, 12.2), 1.05), ((-1.5, 11), (-1.5, 18.8), 1.25), ((1.5, 11), (1.5, 18.8), 1.25)):
        X1, Y1, X2, Y2, R = (x + x1 * f) * k, (y + y1 * f) * k, (x + x2 * f) * k, (y + y2 * f) * k, r * f * k
        d2 = (X2 - X1) ** 2 + (Y2 - Y1) ** 2 or 1e-9
        for j in range(max(0, int(min(Y1, Y2) - R - 1)), min(H, int(max(Y1, Y2) + R + 2))):
            for i in range(max(0, int(min(X1, X2) - R - 1)), min(W, int(max(X1, X2) + R + 2))):
                t = max(0, min(1, ((i + 0.5 - X1) * (X2 - X1) + (j + 0.5 - Y1) * (Y2 - Y1)) / d2))
                a = R + 0.5 - math.hypot(i + 0.5 - X1 - t * (X2 - X1), j + 0.5 - Y1 - t * (Y2 - Y1))
                if a > 0:
                    px[j * W + i] = mix(px[j * W + i], c, min(1, a))


def stand_here(base=YELLOW, ink=INK, now=True):
    """The sign's face: the man, an arrow down to his feet's place, STAND HERE."""
    cache = {}

    def f(u, v, w, h, s, k):
        if (w, h, s) not in cache:
            W, H = round(w * k), round(h * k)
            px = [mul(base, 0.94 + 0.1 * vn(i / k, j / k, 6, 6, s)) for j in range(H) for i in range(W)]
            for j in range(H):
                for i in range(W):
                    e = min((i + 0.5) / k, (j + 0.5) / k, w - (i + 0.5) / k, h - (j + 0.5) / k)
                    if 1.0 < e < 2.2:
                        px[j * W + i] = ink
            man(px, W, H, 12, 5, h - 12, ink, k)
            for i in range(-7, 8):                               # the mark under him
                for j in (0, 1, 2):
                    px[min(H - 1, round((h - 5.6) * k) + j) * W + round(12 * k) + i * 3 // 2] = ink
            write(px, W, H, "STAND", 23, 6, 10.5, ink, 1.1, k)
            write(px, W, H, "HERE", 23, h - 17, 10.5, ink, 1.1, k)
            if now:
                px = [aged(c, (n % W) / k, (n // W) / k, s, 0.02, 0.12) for n, c in enumerate(px)]
            cache[(w, h, s)] = (px, W, H)
        px, W, H = cache[(w, h, s)]
        return px[min(H - 1, int(v * k)) * W + min(W - 1, int(u * k))]
    f.exact = True
    return f


@body("baitrod")
def baitrod():
    """From the ceiling (192) down to the sign's box and the shade under it; the thing at the floor."""
    m = Mesh(2, True, 0.3)
    for y in (-20, 20):
        m.tube((0, y, 150), (0, y, 192), 1.2, metal(IRON, True, 0.4), n=7)
        m.tube((0, y, 189), (0, y, 192), 4, metal(IRON, True, 0.4), n=9)
    m.tube((0, 0, 117), (0, 0, 109), 5, metal(GREEN, True, 0.4), r2=13, n=16, caps=False)          # the shade
    return m


@body("baitsign", "bright")
def baitsign():
    m = Mesh(4, True)
    sq = 36
    face_ = stand_here()
    m.box(-sq, -sq, 118, sq, sq, 152, {"t": plain(IRON), "d": plain(IRON), "*": face_}, edge=False, shade=1.05, n=(0.4, -0.3, 0.8))
    m.disc((0, 0, 110.5), (0, 0, -1), 10.5, lens((255, 226, 150)), n=16, shade=1.3)
    return m


# --- the rig: over every post a lamp and its name, round its mark a painted square, the far board's frame, the screens --
POSTS = ("STAIR", "BRIDGE 2", "BRIDGE 1", "SPAN", "SHUTTER", "BOOTH DOOR")          # (puzzle34.ORDER's, as its board names them)


SIGN_TH = {"SHUTTER": 7.8}                      # (in the booth, 32 from its corner)


def sign_w(name):
    """A post's sign is square: how wide."""
    return max(56, text_w(name, SIGN_TH.get(name, 11.0)) + 8)


def post_sign(name, th=11.0, h=19, then=False):
    """Four faces with the post's name, lit from inside, a lamp under them; the thing at the box's middle foot."""
    m = Mesh(3, not then)
    w = sign_w(name)
    b = board([(name, th)], (236, 226, 190), INK, IRON, not then, 2.0, 0.14)
    m.box(-w / 2, -w / 2, 0, w / 2, w / 2, h, {"t": plain(IRON), "d": plain((58, 60, 62)), "*": b}, edge=False, n=(0.42, -0.36, 0.83), shade=1.02)
    m.disc((0, 0, -0.4), (0, 0, -1), 12, lens((255, 236, 180)), n=16, shade=1.3)
    return m


for _i, _n in enumerate(POSTS):
    body(f"post{_i + 1}", "bright")(lambda n=_n: post_sign(n, SIGN_TH.get(n, 11.0), then=n == "SPAN"))


def rods(up, now=True, w=20):
    m = Mesh(2, now, 0.2)
    for x, y in ((-w, -w), (w, w)):
        m.tube((x, y, 0), (x, y, up), 1.1, metal(IRON, now, 0.4), n=6, caps=False)
        m.tube((x, y, up - 2), (x, y, up), 4, metal(IRON, now, 0.4), n=8)
    return m


body("rods_hall")(lambda: rods(172))
body("rods_gallery")(lambda: rods(76))


def surround(name, box, base=YELLOW, ink=INK, now=True, bare=17):
    """The painted square round a post's mark (32 in the middle, left bare), clipped to `box` (x1, y1, x2, y2 about the
    spot, x away from the wall the post faces, y to the right of one who faces it); the name before the mark, read by one who
    walks up to it."""
    m = Mesh(3, now)
    x1, y1, x2, y2 = box
    k = 3
    W, H = round((y2 - y1) * k), round((x2 - x1) * k)
    px = []
    for j in range(H):
        for i in range(W):
            y, x = y1 + (i + 0.5) / k, x1 + (j + 0.5) / k
            d = max(abs(x), abs(y))
            c = None
            if bare < d < bare + 3 or 44 < d < 48:
                c = base
            elif bare + 3 <= d <= 44:
                c = mix(base, (60, 58, 50), 0.72)
            if 36 < abs(x) and 36 < abs(y) and d < 48:                  # full corners, seen from across the hall
                c = base
            px.append(c + (255,) if c else (0, 0, 0, 0))
    th = 9.5
    tw = text_w(name, th)
    mid = max(y1 + 5 + tw / 2, min(y2 - 5 - tw / 2, 0))          # (clipped by a wall: moved off it)
    write(px, W, H, name, mid - tw / 2 - y1, 32 - th / 2 - x1, th, WHITE, 1.15, k)
    if now:
        for n, c in enumerate(px):
            if c[3]:
                u, v = (n % W) / k, (n // W) / k
                if cloud(u, v, 5, 21) > 0.70 or rnd(n % W, n // W, 3) > 0.96:
                    px[n] = (0, 0, 0, 0)                               # walked off
                else:
                    px[n] = tuple(aged(c[:3], u, v, 5, 0.1, 0.22)) + (255,)

    def f(u, v, w, h, s, kk):
        return px[min(H - 1, int(v * k)) * W + min(W - 1, int(u * k))]
    f.exact = True
    m.quad([(x1, y1, 0.4), (x1, y2, 0.4), (x2, y2, 0.4), (x2, y1, 0.4)], y2 - y1, x2 - x1, f, edge=False, k=k, shade=0.95, n=(0, 0, 1))
    return m


# (the wall is 40 from E's, P5's spots, 32 from P1's and P4's; P2 stands 48 before the booth's wall, P3 64)
MARK_BOX = {1: (-39, -48, 48, 48), 2: (-31, -48, 48, 48), 3: (-39, -48, 48, 48), 4: (-31, -48, 48, 48), 5: (-46, -48, 48, 30), 6: (-48, -38, 48, 48)}
for _i, _n in enumerate(POSTS):
    body(f"mark{_i + 1}")(lambda n=_n, i=_i + 1: surround(n, MARK_BOX[i], now=n != "SPAN", bare=17 if i < 5 else 25))

FAR_W, FAR_H = 546, 190                         # the far board on F's wall (zs: Map34FarBoard; look34 asserts they agree)
FAR = dict(LampX=516, LampD=24, Row0=13, RowH=29, ROWS=6)


def far_board():
    """The crew board's six rows alone, 546 by 190: letters 23 high."""
    import gfx_rig
    import puzzle34
    k = 1.5
    W, H = round(FAR_W * k), round(FAR_H * k)
    px = []
    for j in range(H):
        for i in range(W):
            u, v = (i + 0.5) / k, (j + 0.5) / k
            r = (v - (FAR["Row0"] - 5)) / FAR["RowH"]
            c = (24, 38, 34) if int(r) % 2 else (34, 52, 46)
            px.append(mul(c, 0.95 + 0.1 * vn(u, v, 23, 9, 3)))
    th = 21
    for n, name in enumerate(puzzle34.ORDER):
        y = FAR["Row0"] + FAR["RowH"] * n
        write(px, W, H, puzzle34.NAMES[name], 14, y, th, (252, 246, 220), 1.2, k)
        s = gfx_rig.times(name)
        write(px, W, H, s, 300, y, th, (252, 246, 220), 1.2, k)
        assert 300 + text_w(s, th) < FAR["LampX"] - 14 and 14 + text_w(puzzle34.NAMES[name], th) < 292
        cx, cy = FAR["LampX"] * k, (y + th / 2) * k
        for j in range(H):
            for i in range(W):
                if math.hypot(i + 0.5 - cx, j + 0.5 - cy) < 14.5 * k:
                    px[j * W + i] = (10, 12, 11)
    im = Img(W, H)
    im.px = [whole(p) for p in px]
    return im, k


@body("boardframe")
def boardframe():
    m = Mesh(1.5, True, 0.2)
    w, h, st = FAR_W / 2, FAR_H, riveted(mix(STEEL, IRON, 0.4), True, 21, 3.5, 1.1, 0.4)
    for y in (-w - 7, 0):
        m.box(0, y, h, 5, y + w + 7, h + 6, st)
        m.box(0, y, -6, 5, y + w + 7, 0, st)
    for y in (-w - 7, w):
        m.box(0, y, 0, 5, y + 7, h, st)
    return m


@body("screen")
def screen():
    """A sighting screen THEN: a dark board on two feet, ruled for heights, before which the man on SPAN is watched."""
    m = Mesh(2)
    dark = (44, 56, 60)

    def f(u, v, w, h, s):
        c = mul(dark, 0.95 + 0.1 * vn(u, v, 9, 9, s))
        if v % 32 < 1 or u % 32 < 1:
            c = mix(c, WHITE, 0.22)
        return c
    m.box(-2, -88, 60, 2, 88, 196, f)
    st = metal(STEEL)
    m.box(-3.5, -91, 57, 3.5, 91, 60, st)
    m.box(-3.5, -91, 196, 3.5, 91, 199, st)
    for y in (-91, 88):
        m.box(-3.5, y, 0, 3.5, y + 3, 199, st)
        m.box(-22, y, 0, 22, y + 3, 4, st)
    return m


# =====================================================================================================================
# flats, and what a look's module may draw with besides
# =====================================================================================================================
def bait_flat(t=3):
    """The bait's 64 square: the painted square on the lab's floor, two feet's prints in its middle."""
    def foot(x, y, cx, cy):
        return math.hypot((x - cx) / 3.6, (y - cy) / 6.5) < 1 or math.hypot((x - cx) / 3.0, (y - cy - 10.5) / 3.4) < 1

    def f(x, y):
        d = max(abs(x - 32), abs(y - 32))
        c = (52, 50, 44)
        if d > 25:
            c = YELLOW if (x + y) % 16 < 8 else BLACK
        elif d > 23.5:
            c = YELLOW
        elif foot(x, y, 25, 27) or foot(x, y, 39, 27):
            c = WHITE
        c = mul(c, 0.94 + 0.1 * vn(x, y, 5, 5, 4))
        return aged(c, x, y, 6, 0.16, 0.16) if t == 3 else c
    return flat64(f)


def drops():
    """J4DR: A a drop as it falls, B to D its splash (map34look.zs: Map34Drop), at half scale."""
    out = {}
    im = Img(16, 34, (0, 0, 0, 0))
    for y in range(34):
        for x in range(16):
            u, v = (x - 7.5) / 7, (y - 24) / 9
            r = math.hypot(u, v) if v > 0 else math.hypot(u / max(0.02, (1 - (24 - y) / 24) ** 0.8), 0) if y < 24 else 9
            if r <= 1:
                c = mix((170, 206, 232), (70, 104, 140), soft(r))
                if math.hypot(x - 5, y - 22) < 2.4:
                    c = (250, 255, 255)
                if x > 10 and y > 26 and r > 0.7:
                    c = (150, 190, 215)
                im.px[y * 16 + x] = tuple(int(q) for q in c) + (255,)
    out["A"] = im
    for n, (rx, up) in enumerate(((9, 9), (16, 13), (22, 7))):
        im = Img(48, 32, (0, 0, 0, 0))
        for a in range(7 + 2 * n):
            t = math.pi * (a + 0.5) / (7 + 2 * n)
            X, Y = 24 + rx * math.cos(t), 28 - up * math.sin(t) * (0.6 + 0.4 * rnd(a, n, 3))
            for y in range(32):
                for x in range(48):
                    if math.hypot(x + 0.5 - X, y + 0.5 - Y) < 2.0 - 0.3 * n:
                        im.px[y * 48 + x] = (200, 226, 240, 255)
        out["BCD"[n]] = im
    return out
