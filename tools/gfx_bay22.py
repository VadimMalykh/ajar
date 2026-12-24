"""What stands in MAP22's fitters' trial bay (tools/map_dayreturn.py, trial_bay; PLAN.md, "MAP22: the door found hanging
in the fitters' trial bay, the start as it was"): the fitters' bench and a trestle, bodies, as MAP28's calibration room
has its fittings (tools/gfx_bench.py: Wavefront models of Kit's parts, one skin a time; the class AjarBayPart,
src/zscript/map22.zs; src/modeldef.txt). THEN new and in use; NOW the same two at the same places after forty years in a
shut room: the wood dried grey, the iron rusted, the bench's front plank snapped and hanging, the trestle down on one end.
Coordinates are the game's at angle 0: x out of the wall the thing stands at, y along it, z up from the floor.
  A, C  the bench THEN and NOW: 72 long, 24 deep, its top 34 high; a vice on its front, a toolbox, a mallet, a brass
        hinge; on the shelf under it a box of parts and an oil can
  B, D  the trestle THEN and NOW: a beam 48 long at 28, on two pairs of splayed legs
Light is painted by the way a face looks (gfx_bench.LIGHT). Wood has its grain: a face takes a piece of a plank's picture as
long as itself (GRAIN dots a unit), so no two boards look the same."""
import math
import random

from gfx import Img, shade
from gfx_bench import LIGHT, Kit, cross, norm, sub
from gfx_dogs3 import vn
from gfx_power import h32, mix

SKIN = 512
SHADES, CELL_W, CELL_H = 16, 32, 12
IRON = {"steel": (132, 138, 142), "dark": (70, 76, 82), "paint": (74, 100, 122), "red": (168, 46, 36),
        "brass": (196, 156, 78), "oil": (58, 84, 62), "black": (40, 40, 44), "enamel": (236, 232, 214)}
ROWS = list(IRON)
WOODS = {"beech": (164, 130, 90), "deal": (190, 162, 116)}      # the bench's; the trestle's and the boxes'
TONES = 8                                                       # a wood's shades, each a plank's picture ...
PLANK_W, PLANK_H, GRAIN = 128, 24, 1.5                          # ... this big, GRAIN dots a unit
WOOD_Y = {"beech": 96, "deal": 152}                             # their places in the skin: four across, two down
TOP = (0, 216, 216, 72)                                         # the bench's top from above (3 dots a unit): column 0 at
                                                                # y -36, row 0 its back
RUST = ((58, 36, 26), (98, 58, 36), (134, 80, 46))
L, D, H, THICK = 72, 24, 34, 3                                  # the bench
VICE = -20                                                      # the vice's middle, y: on the part of the plank that holds


class Bay(Kit):
    def __init__(self):
        super().__init__()
        self.rnd = random.Random(2222)

    def quad(self, pts, uvs, n=None):
        """One face, seen from outside only (n: the way out). Mesh.quad draws both sides, two faces in one place whose
        normals are opposite: a dynamic light (the clocked door's) lights the one and not the other, and in the dim bay NOW
        every slanted board flickered between the two."""
        if n is None:
            return super().quad(pts, uvs)
        k = len(self.v)
        self.v += pts
        self.t += uvs
        for tri in ((0, 1, 2), (0, 2, 3)):
            a, b, c = (pts[i] for i in tri)
            w = cross(sub(b, a), sub(c, a))
            if any(w):
                self.f.append([k + i for i in (tri if sum(p * q for p, q in zip(w, n)) > 0 else reversed(tri))])

    def lit(self, n):
        a, b = norm(n), norm(LIGHT)
        return max(0.0, 0.5 + 0.5 * sum(p * q for p, q in zip(a, b)))

    def tone(self, mat, n, bright=False):
        k = 1.0 if bright else self.lit(n)                      # (bright: a lamp's own light)
        return min(SHADES - 1, int(k * SHADES)) * CELL_W, ROWS.index(mat) * CELL_H

    def face(self, pts, mat, n=None, bright=False):
        n = n or cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
        pts = list(pts) + [pts[-1]] * (4 - len(pts))
        if mat not in WOODS:
            x, y = self.tone(mat, n, bright)
            uv = ((x + 3, y + 3), (x + CELL_W - 3, y + 3), (x + CELL_W - 3, y + CELL_H - 3), (x + 3, y + CELL_H - 3))
        else:
            k = min(TONES - 1, int(self.lit(n) * TONES))
            x, y = (k % 4) * PLANK_W, WOOD_Y[mat] + (k // 4) * (PLANK_H + 2)
            a, b = math.dist(pts[0], pts[1]) * GRAIN, math.dist(pts[1], pts[2]) * GRAIN
            long, wide = min(max(a, b), PLANK_W - 2), min(min(a, b), PLANK_H - 2)
            u, v = x + 1 + self.rnd.uniform(0, PLANK_W - 2 - long), y + 1 + self.rnd.uniform(0, PLANK_H - 2 - wide)
            uv = ((u, v), (u + long, v), (u + long, v + wide), (u, v + wide))
            if a < b:                                               # (the grain runs along the face's longer side)
                uv = (uv[0], uv[3], uv[2], uv[1])
        self.quad(pts, [(p / SKIN, 1 - q / SKIN) for p, q in uv], n)

    def beam(self, c, a, b, d, mat, top=None):
        """A squared timber from the corner c along the vectors a, b, d. `top`: the part (x1, y1, x2, y2) of the skin on
        its face at c + d, its corner the first, a along the picture's columns, b down its rows."""
        q = lambda i, j, k: tuple(c[t] + i * a[t] + j * b[t] + k * d[t] for t in range(3))
        neg = lambda v: tuple(-t for t in v)
        out = lambda e, f, g: (lambda n: n if sum(p * r for p, r in zip(n, g)) > 0 else neg(n))(cross(e, f))
        for k in (0, 1):
            pts, n = [q(0, 0, k), q(1, 0, k), q(1, 1, k), q(0, 1, k)], out(a, b, d if k else neg(d))
            if k and top:
                x1, y1, x2, y2 = top
                self.quad(pts, [(x / SKIN, 1 - y / SKIN) for x, y in ((x1, y1), (x2, y1), (x2, y2), (x1, y2))], n)
            else:
                self.face(pts, mat, n)
            self.face([q(0, k, 0), q(1, k, 0), q(1, k, 1), q(0, k, 1)], mat, out(a, d, b if k else neg(b)))
            self.face([q(k, 0, 0), q(k, 1, 0), q(k, 1, 1), q(k, 0, 1)], mat, out(b, d, a if k else neg(a)))


def plank(m, k, y1, y2):
    """The bench's plank k (0 the back's) from y1 to y2, in its place."""
    x, (tx, ty, _, _) = k * D / 3, TOP
    m.beam((x + 0.15, y1, H - THICK), (0, y2 - y1, 0), (D / 3 - 0.3, 0, 0), (0, 0, THICK), "beech",
           top=(tx + (y1 + L / 2) * 3 + 0.5, ty + k * D + 0.5, tx + (y2 + L / 2) * 3 - 0.5, ty + (k + 1) * D - 0.5))


def vice(m, y, z, shut):
    """The fitters' vice, bolted down over the bench's front edge."""
    m.box(11, y - 6, z, 23, y + 6, z + 1.4, "dark")
    for a in (12.5, 21.5):
        for b in (-4.6, 4.6):
            m.rod((a, y + b, z + 1.4), (a, y + b, z + 2.1), 0.8, "steel", 6)
    m.box(12, y - 3.6, z + 1.4, 18, y + 3.6, z + 6, "paint")
    m.box(10.5, y - 2.4, z + 5, 13, y + 2.4, z + 8, "paint")                        # its anvil
    m.box(16, y - 5, z + 4, 19, y + 5, z + 9, "paint")
    m.box(18.4, y - 5, z + 7, 19.4, y + 5, z + 9.2, "steel")                        # the fixed jaw's face
    g = 19.6 if shut else 21.4
    m.box(18, y - 1.8, z + 3.4, g + 1, y + 1.8, z + 6.2, "steel")                   # the slide
    m.box(g, y - 5, z + 7, g + 1, y + 5, z + 9.2, "steel")
    m.box(g + 0.6, y - 5, z + 3, g + 4, y + 5, z + 9, "paint")
    m.rod((g + 4, y, z + 4.8), (g + 7.4, y, z + 4.8), 1.3, "steel", 8)
    c, a = (g + 6.4, y, z + 4.8), 0.5
    p = lambda s: (c[0], c[1] + s * 6 * math.sin(a), c[2] + s * 6 * math.cos(a))
    m.rod(p(-1), p(1), 0.55, "steel", 6)
    for s in (-1, 1):
        q = p(s)
        m.rod((q[0], q[1], q[2] - 0.7), (q[0], q[1], q[2] + 0.7), 1.0, "steel", 6)


def bench(now):
    m = Bay()
    leg = 4
    for x in (1, D - 1 - leg):
        for y in (-L / 2 + 2, L / 2 - 2 - leg):
            m.box(x, y, 0, x + leg, y + leg, H - THICK, "beech")
    for x in (1.6, D - 4.4):                                                        # the rails under the top, along it
        m.box(x, -L / 2 + 2 + leg, H - THICK - 5, x + 2.8, L / 2 - 2 - leg, H - THICK, "beech")
    for y in (-L / 2 + 2.6, L / 2 - 5.4):                                           # ... and across; the low ones
        m.box(1 + leg, y, H - THICK - 5, D - 1 - leg, y + 2.8, H - THICK, "beech")
        m.box(1 + leg, y, 6, D - 1 - leg, y + 2.8, 9, "beech")
    for k in range(3):                                                              # the shelf: three boards on them
        x = 1.5 + 7.2 * k
        cut = now and k == 1
        m.box(x, -L / 2 + 1 if k == 1 else -L / 2 + 6.6, 9, x + 6.6, (4 if cut else L / 2 - (1 if k == 1 else 6.6)), 10.2, "deal")
    plank(m, 0, -L / 2, L / 2)
    plank(m, 1, -L / 2, L / 2)
    if not now:
        plank(m, 2, -L / 2, L / 2)
        vice(m, VICE, H, False)
        # the toolbox, its lid shut, a bail over it; a mallet; a brass hinge laid open; a file
        m.box(4, 12, H, 14, 32, H + 7, "red")
        m.box(3.6, 11.6, H + 7, 14.4, 32.4, H + 8.2, "red")
        for y in (17, 27):
            m.box(14, y - 1, H + 5, 14.8, y + 1, H + 7.6, "steel")
        m.wire([(9, 17, H + 8), (9, 18, H + 10.6), (9, 26, H + 10.6), (9, 27, H + 8)], 0.5, "steel")
        m.beam((17, -4, H), (4, 1, 0), (-1.7, 6.8, 0), (0, 0, 4), "deal")
        m.rod((18, 2.6, H + 2), (18 + 14 * 0.24, 2.6 + 14, H + 2), 0.8, "beech", 8)
        m.box(3, -8, H, 6.4, -1, H + 0.5, "brass")
        m.box(7, -8, H, 10.4, -1, H + 0.5, "brass")
        m.rod((6.7, -8.4, H + 0.5), (6.7, -0.6, H + 0.5), 0.6, "brass", 8)
        m.box(3, 2, H, 4.2, 10, H + 0.5, "steel")
        parts, can = 10.2, True
    else:
        # the front plank snapped by the vice: the long piece in its place, the short one hanging from its nail at the
        # leg, its broken end on the floor
        plank(m, 2, -L / 2, 4)
        tx, ty, _, _ = TOP
        for a, b in ((0, 3.4), (3.4, 5.8), (5.8, 7.7)):                             # (the break: three splinters)
            m.box(2 * D / 3 + 0.15 + a, 4, H - THICK + a / 6, 2 * D / 3 + 0.15 + b, 4 + 2.6 - 0.25 * a, H - 0.5, "beech")
        m.beam((16.4, 35, H - 5), (1.4, -22, -28), (7.6, 0.4, 0), (0.2, 2, -1.6), "beech")
        vice(m, VICE, H, True)
        # the toolbox open, its lid back on the wall side; the hinge, green; the mallet's head, its handle gone with
        # the plank
        m.box(4, 12, H, 5, 32, H + 7, "red")
        m.box(13, 12, H, 14, 32, H + 7, "red")
        for y in (12, 31):
            m.box(5, y, H, 13, y + 1, H + 7, "red")
        m.box(5, 13, H, 13, 31, H + 1, "dark")
        m.beam((4, 11.6, H + 7), (-2.6, 0, 9.6), (0, 20.8, 0), (1, 0, 0.3), "red")
        m.box(3, -8, H, 6.4, -1, H + 0.5, "brass")
        m.box(7, -8, H, 10.4, -1, H + 0.5, "brass")
        m.rod((6.7, -8.4, H + 0.5), (6.7, -0.6, H + 0.5), 0.6, "brass", 8)
        m.beam((17, -4, H), (4, 1, 0), (-1.7, 6.8, 0), (0, 0, 4), "deal")
        parts, can = 10.2, False
    # the box of parts on the shelf: four sides, a floor, what is in it
    y0, y1 = (-29, -5)
    m.box(5, y0, parts, 19, y1, parts + 1, "deal")
    for a in (5, 18):
        m.box(a, y0, parts + 1, a + 1, y1, parts + 8, "deal")
    for b in (y0, y1 - 1):
        m.box(6, b, parts + 1, 18, b + 1, parts + 8, "deal")
    for i, (a, b, mat) in enumerate(((8, -26, "steel"), (13, -23, "brass"), (9, -19, "brass"), (14, -15, "steel"),
                                     (9, -12, "steel"), (13, -9, "brass"))):
        m.beam((a, b, parts + 1), (3.4, 1.4 - i % 3, 0.6), (-0.8, 3, 0), (0, 0, 3.6 + i % 2), mat)
    if can:
        m.rod((12, 12, 10.2), (12, 12, 17), 3.6, "oil", 12)
        m.rod((12, 12, 17), (12, 12, 20), 3.6, "oil", 12, r2=0.9)
        m.wire([(12, 12, 19.4), (12, 14, 22), (12, 18, 24.4)], 0.5, "steel")
    else:                                                                           # NOW fallen through to the floor
        m.rod((10, 14, 3.4), (15, 20, 3.4), 3.4, "oil", 12)
        m.rod((15, 20, 3.4), (17.2, 22.6, 3.4), 3.4, "oil", 12, r2=0.9)
        m.beam((7, 6, 0), (8, 24, 0.6), (5, -1.6, 0), (0, 0, 1.2), "deal")          # the shelf's middle board, its piece
    return m


def trestle(now):
    """The beam along y at x 8, its two pairs of legs splayed, a tie across each pair."""
    m = Bay()
    X, T, Z = 8, 28, 24                                                             # the beam's middle; its top and foot
    if not now:
        m.box(X - 2.5, -24, Z, X + 2.5, 24, T, "deal")
        pairs = ((-17, -1), (17, 1))
    else:                                                                           # one pair gone: that end on the floor
        a = math.atan2(Z - 4, 41)
        c, s = math.cos(a), math.sin(a)
        m.beam((X - 2.5, -24, Z + 3), (0, 48 * c, -48 * s), (5, 0, 0), (0, 4 * s, 4 * c), "deal")
        pairs = ((-17, -1),)
        m.beam((3, 4, 0), (4.6, 25, 0), (2.4, -0.5, 0), (0, 0, 2), "deal")            # its legs, lying
        m.beam((13, 0, 0), (-1.6, 25, 0), (2.4, 0.2, 0), (0, 0, 2), "deal")
    for y, s in pairs:
        for e in (-1, 1):
            m.beam((X + e * 1.6 - 1.2, y - 1.4, Z + 1), (e * 4.6, s * 3, -(Z + 1)), (2.4, 0, 0), (0, 2.8, 0), "deal")
        m.box(X - 4.4, y + s * 1.4 - 0.8, 10.5, X + 4.4, y + s * 1.4 + 0.8, 13.5, "deal")
    return m


def grain(w, h, c, seed, now):
    """A plank: its grain along it in long streaks, a knot or two; NOW dried grey, checked along the grain, dusty."""
    r, im = random.Random(seed), Img(w, h)
    if now:
        g = sum(c) / 3
        c = mix(c, (g * 0.98, g * 0.92, g * 0.82), 0.62)
        c = shade(c, 0.74)
    for y in range(h):
        for x in range(w):
            a = vn(x * 0.16, y * 1.4 + 1.5 * math.sin(x * 0.03), seed, 3) - 0.5
            b = vn(x * 0.5, y * 3, seed + 7, 4) - 0.5
            im.px[y * w + x] = [int(min(255, v * (1 + 0.3 * a + 0.14 * b))) for v in c] + [255]
    for _ in range(max(1, w * h // 1500)):
        kx, ky = r.randrange(4, w - 4), r.randrange(3, h - 3)
        for y in range(ky - 2, ky + 3):
            for x in range(kx - 4, kx + 5):
                if 0 <= y < h and 0 <= x < w and ((x - kx) / 4) ** 2 + ((y - ky) / 2) ** 2 <= 1:
                    im.px[y * w + x] = list(shade(im.px[y * w + x][:3], 0.72)) + [255]
    if now:
        for _ in range(w * h // 260):                                               # drying checks along the grain
            x0, y = r.randrange(0, w - 8), r.randrange(0, h)
            for x in range(x0, min(w, x0 + r.randrange(6, 26))):
                im.px[y * w + x] = list(shade(im.px[y * w + x][:3], 0.55)) + [255]
    return im


def top_picture(now):
    x, y, w, h = TOP
    im = Img(w, h)
    for k in range(3):
        g = grain(w, h // 3, shade(WOODS["beech"], (1.1, 1.17, 1.12)[k]), 2230 + k, now)
        for j in range(h // 3):
            for i in range(w):
                im.px[(k * h // 3 + j) * w + i] = list(g.px[j * w + i])
        for j, f in ((0, 1.2), (h // 3 - 2, 0.6), (h // 3 - 1, 0.5)):
            im.rect(0, k * h // 3 + j, w, k * h // 3 + j + 1, shade(g.px[0][:3], f))
        for i in (9, w - 10):                                                       # its two nails at each leg
            for j in (6, 17):
                im.disc(i, k * h // 3 + j, 1, (96, 60, 40) if now else (84, 84, 84))
    r = random.Random(2240)

    def blot(cx, cy, rad, c, f):
        for j in range(max(0, int(cy - rad)), min(h, int(cy + rad) + 1)):
            for i in range(max(0, int(cx - rad)), min(w, int(cx + rad) + 1)):
                q = math.hypot(i - cx, j - cy) / (rad * (0.8 + 0.3 * h32(i // 3 + 7, j // 3, 2241)))
                if q < 1:
                    im.px[j * w + i] = list(mix(im.px[j * w + i][:3], c, f * (1 - q * q))) + [255]
    for _ in range(7):
        blot(r.randrange(8, w - 8), r.randrange(8, h - 8), r.randrange(6, 16), (48, 38, 30), 0.5)
    for _ in range(9):                                                              # saw cuts and scores
        i, j = r.randrange(20, w - 30), r.randrange(6, h - 8)
        for t in range(r.randrange(6, 20)):
            im.px[j * w + i + t] = list(shade(im.px[j * w + i + t][:3], 0.6)) + [255]
    if now:
        for i in range(w * h):                                                      # the dust of forty years, thinner by the edges
            a, b = i % w, i // w
            im.px[i] = list(mix(im.px[i][:3], (146, 138, 120), 0.18 + 0.34 * vn(a, b, 2242, 17))) + [255]
    return im


def skin(now):
    im = Img(SKIN, SKIN, (60, 60, 64))
    for row, (mat, c) in enumerate(IRON.items()):
        for col in range(SHADES):
            k = 0.36 + 0.9 * col / (SHADES - 1)
            hot = max(0.0, col - 11) / 4 * (0.0 if now else 0.35 if mat in ("steel", "brass") else 0.1)
            for y in range(CELL_H):
                for x in range(CELL_W):
                    X, Y = col * CELL_W + x, row * CELL_H + y
                    q = tuple(c)
                    if now:
                        g = sum(q) / 3
                        if mat == "brass":                                          # brass goes brown and green, not to rust
                            q = mix(mix(q, (92, 74, 44), 0.6), (84, 118, 92), 0.5 * vn(X, Y, 2251, 5))
                        else:
                            q = mix(q, (g, g * 0.95, g * 0.88), 0.4)
                            f = vn(X, Y, 2252 + row, 7) + (0.3 if mat in ("steel", "dark", "black") else -0.02)
                            if f > 0.5:
                                q = mix(q, RUST[min(2, int(3 * vn(X, Y, 2262, 4)))], min(0.95, (f - 0.5) * 6))
                        q = mix(q, (146, 138, 120), 0.12)
                    v = [min(255, t * k) for t in q]
                    v = [t + (255 - t) * hot for t in v]
                    f = 1 + 0.06 * (h32(X, Y, 2250) - 0.5)
                    im.px[Y * SKIN + X] = [int(min(255, t * f)) for t in v] + [255]
    for w, (name, c) in enumerate(WOODS.items()):
        for k in range(TONES):
            g = grain(PLANK_W, PLANK_H, shade(c, 0.4 + 0.76 * k / (TONES - 1)), 2270 + 10 * w + k, now)
            x0, y0 = (k % 4) * PLANK_W, WOOD_Y[name] + (k // 4) * (PLANK_H + 2)
            for y in range(PLANK_H):
                im.px[(y0 + y) * SKIN + x0:(y0 + y) * SKIN + x0 + PLANK_W] = [list(q) for q in g.px[y * PLANK_W:(y + 1) * PLANK_W]]
    x0, y0, w, h = TOP
    t = top_picture(now)
    for y in range(h):
        im.px[(y0 + y) * SKIN + x0:(y0 + y) * SKIN + x0 + w] = [list(q) for q in t.px[y * w:(y + 1) * w]]
    return im


MODELS = {"A": ("ajbay22a", bench, False), "B": ("ajbay22b", trestle, False),
          "C": ("ajbay22c", bench, True), "D": ("ajbay22d", trestle, True)}


def make(out):
    out["models/ajbay22.png"], out["models/ajbay22n.png"] = skin(False).png(), skin(True).png()
    flat = Img(4, 4, IRON["steel"]).png()                                           # (the models' sprites: never seen)
    for frame, (name, build, now) in MODELS.items():
        out[f"models/{name}.obj"] = build(now).obj()
        out[f"sprites/AJ8B{frame}0.png"] = flat
