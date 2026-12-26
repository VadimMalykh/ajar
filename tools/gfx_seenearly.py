"""Seen early, explained later (PLAN.md, "The seen-early props", 2026-12-26): what the fitters of MAP22 to MAP25 left in
the maps of part 1. The third of the props, the cinema's seventh poster, is gfx_cinema.poster(6).

MAP05, the lost property office's shelves (map_hinges5.py): the two blocks by the office's south wall, 96 x 32 and 64 high,
as open shelving with what nobody came back for. Bodies: a front and two ends each, the top the flat it was, things on it.
  AJ5LPA, AJ5LPB   the fronts of the west and of the east shelves, 96 x 64, drawn four dots to the unit (patches AJ5LPAH,
                   AJ5LPBH, textures.txt)
  AJ5LPE           an end, 32 x 64 (either end, either shelves)
  AJQT Q, R, S     a hatbox with a bowler on it, a kit bag, a railway hand lamp: on the tops (AjarTrialsProp, four dots to
                   the unit, so placed at seenearly.TOP_SCALE); each is round, so that a card that turns to the eye shows no side
The cards are the fitters' (gfx_dayreturn.fitters_tag_on, gfx_firstdoor.tag: the same card, letters, pencil and words):
two are read, FOUND IN THE YARD. / NOT OURS. (MAP22) on the suitcase and FOUND / HANGING. / NOT OURS. (MAP24) on the
umbrella; the others hang turned or too small to read.

MAP03, the booth (map_hinges3.py):
  AJQT P           the fitters' toolbox that MAP25 shows in this booth THEN (gfx_theatre25.s_toolbox), forty years on: the
                   same drawing, rusted through its paint

The shelves are ray-cast from a small model (Scene): boxes, cylinders and ellipsoids, one light over the counter, the
bays darker as they go in. The eye is a man's on the office's side of the counter's back (EYE), so the boards' tops and
the bays' sides are seen as they are from there."""
import math

from gfx import Img, shade, text
from gfx_dogs3 import vn
from gfx_power import h32, mix
from seenearly import D, DOTS, H, HANDLAMP, HATBOX, KITBAG, RUSTBOX, W

Q = DOTS
EYE = (48.0, -118.0, 46.0)
LIGHT = (-0.36, -0.72, 0.6)

WOOD, WOOD_IN = (134, 92, 56), (112, 76, 47)
CARD, PENCIL, STRING = (226, 204, 150), (52, 48, 60), (200, 190, 160)     # (gfx_dayreturn.fitters_tag_on's)
LEATHER, STRAP, BRASS = (146, 88, 46), (84, 48, 28), (204, 168, 84)
BLACK, FELT, NAVY, STEEL = (38, 38, 44), (52, 47, 46), (44, 56, 88), (150, 154, 158)


def _n(v):
    k = math.sqrt(sum(t * t for t in v)) or 1.0
    return tuple(t / k for t in v)


def _x(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


L = _n(LIGHT)
AO = [_n(v) for v in ((0, -1, 0.1), (0.8, -0.5, 0.3), (-0.8, -0.5, 0.3), (0.1, -0.4, 0.9), (0, -0.5, -0.85))]
AO_FAR = 9.0


# --- the bodies: each in its own axes (u, v, w), its middle at c ------------------------------------------------------
class Body:
    def __init__(self, c, col, turn=0.0, lean=0.0, axis=None, shine=0.0):
        """turn: about z, degrees; lean: then about its own depth (it leans to a side), degrees; axis: w along this
        instead (a cylinder's)."""
        self.c, self.col, self.shine = tuple(map(float, c)), col, shine
        if axis:
            w = _n(axis)
            u = _n(_x((0.0, 0.0, 1.0) if abs(w[2]) < 0.9 else (0.0, 1.0, 0.0), w))
            v = _x(w, u)
        else:
            a, b = math.radians(turn), math.radians(lean)
            v = (-math.sin(a), math.cos(a), 0.0)
            u0 = (math.cos(a), math.sin(a), 0.0)
            u = (u0[0] * math.cos(b), u0[1] * math.cos(b), -math.sin(b))
            w = (u0[0] * math.sin(b), u0[1] * math.sin(b), math.cos(b))
        self.u, self.v, self.w = u, v, w

    def local(self, o):
        p = (o[0] - self.c[0], o[1] - self.c[1], o[2] - self.c[2])
        return self.dirs(p)

    def dirs(self, p):
        return tuple(p[0] * a[0] + p[1] * a[1] + p[2] * a[2] for a in (self.u, self.v, self.w))

    def world(self, n):
        return tuple(n[0] * self.u[i] + n[1] * self.v[i] + n[2] * self.w[i] for i in range(3))


class Box(Body):
    def __init__(self, c, size, col, **k):
        super().__init__(c, col, **k)
        self.h = tuple(s / 2 for s in size)
        self.r = math.sqrt(sum(t * t for t in self.h))

    def hit(self, o, d):
        lo, hi, ax, sg = -1e9, 1e9, 0, 1
        for i in range(3):
            di, h = d[i], self.h[i]
            if -1e-9 < di < 1e-9:
                if abs(o[i]) > h:
                    return None
                continue
            a, b = (-h - o[i]) / di, (h - o[i]) / di
            s = -1
            if a > b:
                a, b, s = b, a, 1
            if a > lo:
                lo, ax, sg = a, i, s
            if b < hi:
                hi = b
            if lo > hi:
                return None
        if lo < 1e-4:
            return None
        return lo, (sg if ax == 0 else 0, sg if ax == 1 else 0, sg if ax == 2 else 0)


class Tube(Body):
    """A round thing about w: radius r1 at its low end, r2 at its high one."""
    def __init__(self, c, r1, r2, length, col, **k):
        super().__init__(c, col, **k)
        self.r1, self.r2, self.half = r1, r2, length / 2
        self.r = math.hypot(max(r1, r2), self.half)

    def hit(self, o, d):
        k = (self.r2 - self.r1) / (2 * self.half)
        m = (self.r1 + self.r2) / 2
        q, e = m + k * o[2], k * d[2]
        a = d[0] * d[0] + d[1] * d[1] - e * e
        b = o[0] * d[0] + o[1] * d[1] - q * e
        c = o[0] * o[0] + o[1] * o[1] - q * q
        best = None
        disc = b * b - a * c
        if disc > 0 and abs(a) > 1e-9:
            t = (-b - math.sqrt(disc)) / a
            z = o[2] + t * d[2]
            if t > 1e-4 and -self.half <= z <= self.half:
                x, y = o[0] + t * d[0], o[1] + t * d[1]
                g = math.hypot(x, y) or 1.0
                best = t, (x / g, y / g, -k)
        if abs(d[2]) > 1e-9:
            for s, r in ((-1, self.r1), (1, self.r2)):
                t = (s * self.half - o[2]) / d[2]
                if t > 1e-4 and (best is None or t < best[0]) and s * d[2] < 0:
                    x, y = o[0] + t * d[0], o[1] + t * d[1]
                    if x * x + y * y <= r * r:
                        best = t, (0, 0, s)
        return best


class Egg(Body):
    """An ellipsoid; `cut`: only what is over this w (a bowler's crown)."""
    def __init__(self, c, radii, col, cut=None, **k):
        super().__init__(c, col, **k)
        self.a, self.cut = radii, cut
        self.r = max(radii)

    def hit(self, o, d):
        p = [o[i] / self.a[i] for i in range(3)]
        q = [d[i] / self.a[i] for i in range(3)]
        a, b, c = sum(t * t for t in q), sum(s * t for s, t in zip(p, q)), sum(t * t for t in p) - 1
        disc = b * b - a * c
        if disc <= 0:
            return None
        t = (-b - math.sqrt(disc)) / a
        if t < 1e-4 or self.cut is not None and o[2] + t * d[2] < self.cut:
            return None
        return t, _n([(p[i] + t * q[i]) / self.a[i] for i in range(3)])


def wire(points, r, col, shine=0.0):
    """A round rod through the points, its joints rounded."""
    out = []
    for a, b in zip(points, points[1:]):
        c = [(p + q) / 2 for p, q in zip(a, b)]
        d = [q - p for p, q in zip(a, b)]
        out.append(Tube(c, r, r, math.sqrt(sum(t * t for t in d)), col, axis=d, shine=shine))
    return out + [Egg(p, (r, r, r), col, shine=shine) for p in points[1:-1]]


# --- the picture ----------------------------------------------------------------------------------------------------
def cast(bodies, w, h, eye, ground=None, deep=True):
    """The bodies seen from `eye` on the plane y = 0, w x h units (z up from the picture's foot), Q dots a unit. Each
    body is asked only in the part of the picture it can show in. `ground` None: clear where nothing is."""
    im = Img(w * Q, h * Q, (0, 0, 0, 0) if ground is None else ground)
    for b in bodies:
        b.eye = b.local(eye)
        n = b.r + 0.5
        k = [-eye[1] / max(1.0, b.c[1] + s * n - eye[1]) for s in (-1, 1)]
        xs = [eye[0] + (b.c[0] + s * n - eye[0]) * f for s in (-1, 1) for f in k]
        zs = [eye[2] + (b.c[2] + s * n - eye[2]) * f for s in (-1, 1) for f in k]
        b.see = min(xs), max(xs), min(zs), max(zs)

    def dark(p, d, far, me):
        """Is there a body between p and far along d."""
        for b in bodies:
            q = (b.c[0] - p[0], b.c[1] - p[1], b.c[2] - p[2])
            s = q[0] * d[0] + q[1] * d[1] + q[2] * d[2]
            if s < -b.r or s > far + b.r or q[0] * q[0] + q[1] * q[1] + q[2] * q[2] - s * s > b.r * b.r:
                continue
            t = b.hit(b.local(p), b.dirs(d))
            if t and 0.02 < t[0] < far:
                return True
        return False
    was = {}                                                # the light round about, asked once for each 2 x 2 dots of a face
    for row in range(im.h):
        z = h - (row + 0.5) / Q
        line = [b for b in bodies if b.see[2] <= z <= b.see[3]]
        for i in range(im.w):
            x = (i + 0.5) / Q
            d = (x - eye[0], -eye[1], z - eye[2])
            best = None
            for b in line:
                if b.see[0] <= x <= b.see[1]:
                    t = b.hit(b.eye, b.dirs(d))
                    if t and (best is None or t[0] < best[0]):
                        best = t[0], t[1], b
            if best is None:
                continue
            t, n, b = best
            p = tuple(eye[j] + t * d[j] for j in range(3))
            nw = b.world(n)
            c = b.col(*b.local(p), *n) if callable(b.col) else b.col
            p = tuple(p[j] + 0.05 * nw[j] for j in range(3))
            sun = nw[0] * L[0] + nw[1] * L[1] + nw[2] * L[2]
            if sun > 0 and dark(p, L, 60.0, b):
                sun *= 0.12
            near = was.get((row // 2, i // 2))
            if near and near[0] is b and near[1][0] * nw[0] + near[1][1] * nw[1] + near[1][2] * nw[2] > 0.96:
                air = near[2]
            else:
                open_ = got = 0.0
                for v in AO:
                    f = nw[0] * v[0] + nw[1] * v[1] + nw[2] * v[2]
                    if f > 0.05:
                        open_ += f
                        if not dark(p, v, AO_FAR, b):
                            got += f
                air = got / open_ if open_ else 0.5
                was[row // 2, i // 2] = b, nw, air
            f = 0.30 + 0.32 * air + 0.62 * max(0.0, sun)
            if deep:
                f *= 1 - 0.42 * min(1.0, max(0.0, p[1]) / D)
            c = [t_ * f for t_ in c]
            if b.shine and sun > 0:
                e = _n(d)
                g = sum(nw[j] * (L[j] - e[j]) for j in range(3)) / (math.sqrt(sum((L[j] - e[j]) ** 2 for j in range(3))) or 1)
                k = b.shine * max(0.0, g) ** 24
                c = [t_ + (255 - t_) * k for t_ in c]
            g = 1 + 0.07 * (h32(i // 2, row // 2, 4711) - 0.5)
            im.px[row * im.w + i] = [int(min(255, max(0, t_ * g))) for t_ in c] + [255]
    return im


# --- what they are made of --------------------------------------------------------------------------------------------
def boards(c, seed, along=0, wide=0.0):
    """Wood: its grain along the axis `along`; `wide`: boards this wide side by side, their joints dark."""
    def col(x, y, z, nx, ny, nz):
        q = (x, y, z)
        a = q[along]
        b, e = [q[i] for i in range(3) if i != along]
        s = b + e
        f = 1 + 0.26 * (vn(a * 0.5 + 40, s * 5 + 40, seed, 3) - 0.5) + 0.14 * (vn(a * 2, s * 11, seed + 1, 3) - 0.5)
        if wide:
            j = (s + 200) % wide
            f *= 0.55 if j < 0.35 else 0.93 + 0.14 * h32(int((s + 200) // wide), 3, seed)
        return shade(c, f)
    return col


def case_col(half, c, strap, seed):
    """A leather suitcase standing on its long side: stitched edges, two straps, capped corners."""
    def col(x, y, z, nx, ny, nz):
        f = 1 + 0.22 * (vn(x * 3 + 90, z * 3 + 90, seed, 5) - 0.5) + 0.1 * (h32(int(x * 4), int(z * 4), seed) - 0.5)
        ex, ez = half[0] - abs(x), half[2] - abs(z)
        if abs(abs(x) - half[0] * 0.56) < 1.5:
            return shade(strap, f * (0.75 if abs(abs(abs(x) - half[0] * 0.56) - 1.35) < 0.2 else 1))
        if ex + ez < 3.6 and ny:
            return shade(strap, f * (1.1 if ex + ez < 3.2 else 0.6))
        if ny and (0.7 < ex < 1.0 or 0.7 < ez < 1.0) and int((x + z) * 2) % 2:
            return shade(c, 1.35 * f)
        if nz and abs(y) < 0.35:                                       # the lid's joint
            return shade(c, 0.4)
        if ny and vn(x + 60, z + 60, seed + 5, 6) > 0.72:              # scuffed
            f *= 1.16
        return shade(c, f)
    return col


def paper(c, half, seed):
    """Brown paper with string both ways."""
    def col(x, y, z, nx, ny, nz):
        if abs(x + half[0] * 0.2) < 0.4 or (abs(z) < 0.4 if ny or nx else abs(y) < 0.4):
            return (214, 200, 164)
        f = 1 + 0.3 * (vn(x * 1.4 + 70, (z + y) * 1.4 + 70, seed, 4) - 0.5)
        if abs((x * 0.6 + z + 50 * h32(1, 2, seed)) % 7 - 3.5) < 0.16:   # creases
            f *= 0.8
        return shade(c, f)
    return col


def cloth(c, seed, rib=0.0, stripe=None):
    def col(x, y, z, nx, ny, nz):
        f = 1 + 0.2 * (vn(x * 4 + 80, z * 4 + 80, seed, 4) - 0.5)
        if rib:
            f *= 0.9 + 0.14 * math.cos(z * 2 * math.pi / rib)
        q = c
        if stripe and int((z + 100) // stripe[1]) % 3 == 0:
            q = stripe[0]
        return shade(q, f)
    return col


def frame_bodies(columns, shelves):
    """The shelving itself: the uprights at `columns` (their middles), a plinth, the shelves ((x1, x2, z of the top)), the
    top board, the back."""
    out = [Box((W / 2, D - 0.6, H / 2), (W, 1.2, H), boards(WOOD_IN, 51, along=2, wide=8)),
           Box((W / 2, D / 2, H - 1.2), (W, D, 2.4), boards(WOOD, 52)),
           Box((W / 2, D / 2 + 0.6, 1.2), (W, D - 1.2, 6.4), boards(shade(WOOD, 0.8), 53))]
    out += [Box((x, D / 2, H / 2), (2.6, D, H), boards(WOOD, 54 + k, along=2)) for k, x in enumerate(columns)]
    out += [Box(((a + b) / 2, D / 2 + 0.3, z - 0.9), (b - a, D - 0.6, 1.8), boards(WOOD, 60 + k))
            for k, (a, b, z) in enumerate(shelves)]
    return out


def suitcase(x, y, z, size, c, strap, seed, turn=0.0):
    w, dd, h = size
    half = (w / 2, dd / 2, h / 2)
    m = Box((x, y, z + h / 2), size, case_col(half, c, strap, seed), turn=turn, shine=0.12)
    s, k = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    at = lambda a, b, zz: (x + a * k - b * s, y + a * s + b * k, zz)
    out = [m] + wire([at(-4, 0, z + h), at(-3.6, 0, z + h + 2.4), at(3.6, 0, z + h + 2.4), at(4, 0, z + h)], 0.62, strap, 0.2)
    for a in (-w * 0.28, w * 0.28):                                      # the straps' buckles
        out.append(Box(at(a, -dd / 2 - 0.25, z + h * 0.62), (3.6, 0.6, 2.8), BRASS, turn=turn, shine=0.6))
        out.append(Box(at(a, -dd / 2 - 0.5, z + h * 0.62), (1.8, 0.6, 1.4), strap, turn=turn))
    return out


def bowler(x, y, z, r=5.4, turn=0):
    return [Tube((x, y, z + 0.45), r * 1.32, r * 1.42, 0.8, cloth(FELT, 71), shine=0.15),
            Egg((x, y, z + 0.8), (r, r * 0.96, r * 1.05), cloth(FELT, 72), cut=0.0, shine=0.3),
            Tube((x, y, z + 1.7), r * 1.012, r * 0.985, 1.7, (24, 22, 26), shine=0.2)]


def glove(x, y, z, c, turn):
    a = math.radians(turn)
    at = lambda u, v, zz: (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), zz)
    out = [Egg(at(0, 0, z + 0.9), (3.0, 2.3, 1.1), cloth(c, 74), turn=turn),
           Tube(at(4.2, 0, z + 1.0), 1.7, 2.1, 3.4, cloth(shade(c, 0.85), 75, rib=0.8), axis=(math.cos(a), math.sin(a), 0))]
    for k, (v, ln) in enumerate(((-1.7, 3.2), (-0.55, 4.0), (0.6, 3.9), (1.7, 3.0))):
        out += wire([at(-1.6, v, z + 0.9), at(-2.0 - ln, v * 1.15, z + 0.7)], 0.86, shade(c, 0.95 + 0.05 * (k % 2)))
        out.append(Egg(at(-2.0 - ln, v * 1.15, z + 0.7), (0.86, 0.86, 0.86), c))
    return out + wire([at(0.4, -1.8, z + 0.9), at(-1.4, -4.0, z + 0.7)], 0.7, c) + [Egg(at(-1.4, -4.0, z + 0.7), (0.7,) * 3, c)]


def umbrella(x, y, top, c, seed, length=40.0, cane=(150, 104, 58)):
    """Rolled, hung by its crook from the rail at (x, y, top)."""
    def folds(u, v, w, nx, ny, nz):
        a = math.atan2(v, u)
        f = 0.72 + 0.4 * abs(math.sin(a * 4 + w * 0.12))
        return shade(c, f)
    z = top
    r = 2.5
    hook = [(x + r * math.cos(t) - 0.0, y, z + r * math.sin(t) - r + 1.2) for t in
            (math.radians(a) for a in (200, 160, 120, 90, 60, 30, 0))]
    s = hook[-1]
    out = wire(hook + [(s[0], y, s[2] - 6)], 0.75, cane, 0.4)
    a, b = s[2] - 6, s[2] - length
    out.append(Tube((s[0], y, a - 0.4), 0.95, 0.95, 1.0, BRASS, shine=0.7))
    out.append(Tube((s[0], y, (a + b + 5) / 2), 0.9, 2.5, a - b - 5, folds, shine=0.18))
    out.append(Tube((s[0], y, a - (a - b) * 0.42), 2.02, 2.1, 1.0, shade(c, 0.55)))
    out.append(Tube((s[0], y, b + 3), 0.4, 0.55, 5, STEEL, shine=0.6))
    return out


def turned_card(x, y, z, turn, lean=0.0, size=(5.4, 3.6)):
    """A card on its string, hanging turned: its pencil is there, no word of it to be read."""
    def col(u, v, w, nx, ny, nz):
        if ny and abs(w) < size[1] * 0.32 and abs(u) < size[0] * 0.4 and int((w + 9) / 0.55) % 2 and h32(int(u * 3), int((w + 9) / 0.55), 77) > 0.35:
            return mix(CARD, PENCIL, 0.7)
        return shade(CARD, 0.9)
    return [Box((x, y, z - size[1] / 2), (size[0], 0.25, size[1]), col, turn=turn, lean=lean)] + \
        wire([(x, y, z), (x + 0.3, y + 0.5, z + 2.6)], 0.16, STRING)


def fitters_card(im, x, y, lines, w, h, nail):
    """The fitters' card drawn flat on the picture at the column x, the row y (four dots a unit): the depot's
    (gfx_dayreturn.fitters_tag_on) and pier A's (gfx_firstdoor.tag), the same letters a dot each; its string from `nail`."""
    for j in range(h):                                                      # its shadow on what it hangs before
        for i in range(w):
            xx, yy = x + i + 3, y + j + 4
            if 0 <= xx < im.w and 0 <= yy < im.h and (i >= w - 3 or j >= h - 4):
                p = im.px[yy * im.w + xx]
                im.px[yy * im.w + xx] = [int(t * 0.55) for t in p[:3]] + [255]
    for s in (-1, 1):
        ex, ey = x + w // 2 + s, y + 3
        n = max(1, ey - nail[1], abs(ex - nail[0]))
        for k in range(n + 1):
            im.set(round(nail[0] + (ex - nail[0]) * k / n), round(nail[1] + (ey - nail[1]) * k / n), STRING)
    for j in range(h):
        for i in range(w):
            if (i in (0, w - 1)) and (j in (0, h - 1)):
                continue
            f = 1.04 - 0.10 * (i / w) - 0.05 * (j / h) + 0.06 * (vn(i + 9, j + 9, 81, 7) - 0.5)
            im.set(x + i, y + j, shade(CARD, min(1.08, f)))
    im.frame(x + 1, y, x + w - 1, y + h, shade(CARD, 0.72), 1)
    im.disc(x + w // 2, y + 3, 2, shade(CARD, 0.6))
    for k, s in enumerate(lines):
        text(im, s, x + (w - (6 * len(s) - 1)) // 2, y + 8 + k * 8, PENCIL, 1)


YARD = ("FOUND IN THE YARD.", "NOT OURS.")          # gfx_dayreturn.fitters_tag_on
HANGING = ("FOUND", "HANGING.", "NOT OURS.")        # gfx_firstdoor.TAG


def front_a():
    """The west shelves: over the middle shelf, all along, the suitcase with the yard's card, a bowler and gloves; under it
    parcels and a travelling rug rolled in its straps, boots and a satchel."""
    s = 33.0
    m = frame_bodies((1.3, W - 1.3), [(2.6, W - 2.6, s)])
    m.append(Box((50, D / 2, (4.4 + s) / 2), (2.2, D, s - 4.4 - 1.8), boards(WOOD, 58, along=2)))
    m += suitcase(27, 13, s, (42, 11, 20.5), LEATHER, STRAP, 101, turn=-4)
    m += bowler(64, 12, s, 5.6)
    m += glove(81, 6.5, s, (128, 80, 48), 10) + glove(80.5, 11.5, s + 0.5, (116, 72, 42), -16)
    m += [Tube((87, 22, s + 6), 4.6, 4.6, 12, paper((168, 126, 78), (6, 6, 6), 104))]          # a jar in paper
    m += turned_card(73, 4.0, s - 2.6, 38, 6)
    # under: a parcel on a parcel, the rug along the front of them
    m += [Box((16, 18, 4.4 + 6), (24, 14, 12), paper((172, 128, 80), (12, 7, 6), 102), turn=5),
          Box((18, 19, 16.4 + 3.5), (17, 11, 7), paper((150, 112, 72), (8, 5, 3), 103), turn=-9)]
    m += turned_card(22, 10.0, 15.6, -30, -5)
    rug, roll = (58, 78, 66), 4.5

    def tartan(u, v, w, nx, ny, nz):
        a = math.atan2(v, u) * roll
        if abs(nz) > 0.5:                                                   # its end: the roll
            return shade(rug, 0.62 + 0.4 * ((math.hypot(u, v) * 1.1 + math.atan2(v, u) / 6.283) % 1))
        q = rug
        if (w + 40) % 5 < 1.5:
            q = mix(q, (150, 48, 42), 0.62)
        if (a + 40) % 5 < 1.5:
            q = mix(q, (150, 48, 42), 0.5)
        if (w + 42.8) % 5 < 0.4 or (a + 42.8) % 5 < 0.4:
            q = mix(q, (222, 206, 160), 0.6)
        return shade(q, 0.9 + 0.2 * h32(int(w * 4), int(a * 4), 109))
    m += [Tube((35, 8, 4.4 + roll), roll, roll, 21, tartan, axis=(1, 0.05, 0))]
    m += [Tube((x, 8 + (x - 35) * 0.05, 4.4 + roll), roll + 0.35, roll + 0.35, 1.7, STRAP, axis=(1, 0.05, 0), shine=0.2)
          for x in (29, 41)]
    m += [Box((x, 3.0, 4.4 + roll + 0.6), (2.4, 0.6, 2.2), BRASS, shine=0.6) for x in (29, 41)]
    # boots; a satchel leaning on the upright's side
    boot = (66, 42, 28)
    for bx, by, tr in ((58, 13, 100), (65, 14, 86)):
        a = math.radians(tr)
        fx, fy = -math.cos(a) * 3.2, -abs(math.sin(a)) * 3.2
        m += [Tube((bx, by + 2, 4.4 + 8), 2.5, 3.0, 12, cloth(boot, 105), shine=0.25),
              Egg((bx + fx * 0.4, by + fy * 0.7, 4.4 + 2.2), (2.6, 5.2, 2.5), cloth(boot, 106), shine=0.35),
              Box((bx + fx * 0.3, by + fy * 0.5, 4.4 + 0.5), (5.0, 9.4, 1.0), (30, 24, 22))]
        m += wire([(bx - 1.3, by - 0.9, 4.4 + 6 + k * 2.1) if k % 2 else (bx + 1.3, by - 0.9, 4.4 + 6 + k * 2.1)
                   for k in range(4)], 0.25, (190, 176, 140))
    satchel = (118, 84, 48)
    m += [Box((81, 15, 4.4 + 7), (19, 6, 14), cloth(satchel, 107), lean=7, shine=0.12),
          Box((81.6, 11.6, 4.4 + 9.4), (19.4, 1.0, 9.0), cloth(shade(satchel, 1.12), 108), lean=7, shine=0.12)]
    for x in (76.0, 86.5):
        m += [Box((x, 10.8, 4.4 + 6.6 - (x - 81) * 0.12), (1.8, 0.8, 6.4), STRAP, lean=7),
              Box((x - 0.2, 10.3, 4.4 + 5.2 - (x - 81) * 0.12), (2.6, 0.5, 2.0), BRASS, lean=7, shine=0.6)]
    m += turned_card(90, 7.5, 16.0, 52, 0)
    im = cast(m, W, H, EYE, (20, 14, 10))
    x, y = 96, (H - 52) * Q + 6
    fitters_card(im, x, y, YARD, 116, 28, (27 * Q + 4, (H - 55) * Q))
    return im


def front_b():
    """The east shelves: a tall bay with a rail, umbrellas and a stick hung on it, the one with pier A's card; beside it two
    shelves: books in a strap, a hatbox, a child's horn; a trunk and a scarf on it."""
    c, s = 35.0, 35.0
    m = frame_bodies((1.3, c, W - 1.3), [(c + 1.3, W - 2.6, s)])
    m += wire([(2.0, 10, 57.0), (c, 10, 57.0)], 0.8, STEEL, 0.6)
    m += umbrella(9, 10, 58.2, (58, 60, 72), 201, 44)
    m += umbrella(19, 10, 58.2, (96, 40, 44), 202, 40, (92, 58, 36))
    m += wire([(25.6 + 2.4 * math.cos(math.radians(a)), 10, 56.9 + 2.4 * math.sin(math.radians(a))) for a in
               (190, 140, 90, 40, 0)] + [(28.0, 10, 14.0)], 0.8, (122, 78, 42), 0.4)                    # a walking stick
    m += [Tube((28.0, 10, 13.6), 0.95, 0.95, 2.4, BLACK, shine=0.4)]
    m += [Tube((9, 19, 4.4 + 4.6), 4.6, 4.8, 9.2, (120, 128, 120), shine=0.25),                          # a paint kettle's shape: a pail
          Tube((9, 19, 4.4 + 9.0), 5.0, 5.0, 0.8, (150, 158, 150), shine=0.4)]
    # the upper shelf: books in a strap, a hatbox (its lid striped), an opera glass's case
    for k, (h, cc, ww) in enumerate(((3.0, (120, 44, 40), 15), (2.4, (48, 74, 66), 14), (3.4, (60, 62, 92), 13), (2.2, (150, 122, 70), 12))):
        z = s + sum((3.0, 2.4, 3.4, 2.2)[:k])
        m += [Box((48 + k * 0.4, 13, z + h / 2), (ww, 10, h), cloth(cc, 210 + k), turn=(-5, 3, -2, 7)[k], shine=0.1),
              Box((48 + k * 0.4, 12.6, z + h / 2), (ww + 0.1 - 1.2, 9.6, h - 0.9), (224, 212, 180), turn=(-5, 3, -2, 7)[k])]
    m += [Box((48, 12.6, s + 5.6), (1.8, 11.8, 11.5), STRAP, turn=0), Box((48, 6.4, s + 7), (3.0, 0.6, 2.4), BRASS, shine=0.6)]
    hb = (176, 150, 160)
    m += [Tube((71, 14, s + 6.2), 9.0, 9.0, 12.4, cloth(hb, 220), shine=0.08),
          Tube((71, 14, s + 12.4), 9.5, 9.5, 3.2, cloth(shade(hb, 0.8), 221), shine=0.08)]
    m += wire([(62.2, 11, s + 11.0), (66, 4.6, s + 6.4), (71, 3.9, s + 5.0), (76, 4.6, s + 6.4), (79.8, 11, s + 11.0)], 0.4, (120, 40, 60))
    m += turned_card(76, 3.4, s + 6.0, -34, 4)
    m += [Tube((88, 10, s + 3.2), 2.2, 2.6, 6.4, BLACK, shine=0.5), Tube((88, 10, s + 6.8), 2.8, 2.8, 1.0, STRAP, shine=0.4)]
    # under: a trunk with hoops, a scarf over its corner
    trunk = (52, 70, 62)
    m += [Box((66, 16, 4.4 + 9), (48, 20, 18), boards(trunk, 230, along=0, wide=4.4), shine=0.05)]
    for x in (45.5, 57, 75, 86.5):
        m += [Box((x, 16, 4.4 + 9), (2.2, 20.6, 18.6), (108, 84, 52), shine=0.3)]
    m += [Box((66, 5.7, 4.4 + 13.4), (7, 0.8, 5), BRASS, shine=0.6), Box((66, 5.2, 4.4 + 12.6), (2.0, 0.8, 3.0), shade(BRASS, 0.55), shine=0.3)]
    for x in (42.9, 89.1):
        for z in (6.0, 21.1):
            m += [Box((x, 7.2, z), (2.6, 3.4, 3.0), BRASS, shine=0.5)]
    red = cloth((164, 60, 48), 240, rib=0.9, stripe=((222, 206, 170), 2.4))
    m += [Box((81, 12, 23.2), (8.6, 14, 1.4), red), Box((81, 4.9, 16.6), (8.6, 0.9, 13.6), red)]
    m += [Box((81 - 3.7 + k * 1.5, 4.9, 8.8), (0.7, 0.5, 2.4), (164, 60, 48)) for k in range(6)]
    m += turned_card(50, 4.6, 19.6, 40, -4)
    im = cast(m, W, H, EYE, (20, 14, 10))
    fitters_card(im, 42, (H - 45) * Q, HANGING, 60, 33, (57, (H - 52) * Q))
    return im


def end():
    """An end: three boards on edge in a frame of two uprights and two rails, screwed; the front edge worn."""
    m = [Box((D / 2, 1.6, H / 2), (D, 1.2, H), boards(WOOD_IN, 301, along=2, wide=8.7))]
    m += [Box((x, 0.8, H / 2), (3.6, 1.6, H), boards(WOOD, 302 + k, along=2)) for k, x in enumerate((1.8, D - 1.8))]
    m += [Box((D / 2, 0.85, z), (D - 7.2, 1.5, h), boards(WOOD, 305 + k)) for k, (z, h) in enumerate(((2.6, 5.2), (33.0, 3.6), (H - 1.8, 3.6)))]
    m += [Egg((x, 0.1, z), (0.6, 0.35, 0.6), STEEL, shine=0.6) for x in (1.8, D - 1.8) for z in (2.8, 33.0, H - 1.8)]
    return cast(m, D, H, (D / 2, -200.0, H / 2), WOOD_IN, deep=False)


def hatbox():
    c = (124, 140, 156)
    m = [Tube((16, 12, 5.5), 10.4, 10.4, 11, cloth(c, 401), shine=0.08), Tube((16, 12, 11.4), 11, 11, 3, cloth(shade(c, 0.8), 402), shine=0.1)]
    m += bowler(16, 12, 12.9, 5.6)
    m += turned_card(19.5, 0.8, 8.4, 30, 5) + wire([(19.8, 1.3, 11.0), (17.5, 1.0, 12.4)], 0.16, STRING)
    return m, 32, 21


def kitbag():
    c = (104, 104, 74)
    m = [Tube((10, 10, 9), 6.8, 7.4, 18, cloth(c, 411), shine=0.03), Egg((10, 10, 1.2), (6.8, 6.8, 2.2), cloth(c, 412)),
         Egg((10, 10, 18), (7.4, 7.4, 3.4), cloth(c, 413)), Tube((10, 10, 21.4), 3.0, 2.4, 2.2, shade(c, 0.8)),
         Tube((10, 10, 23.4), 2.6, 4.2, 2.6, cloth(shade(c, 1.1), 414)), Tube((10, 10, 22.2), 2.9, 2.9, 0.7, STRING)]
    m += turned_card(12.5, 1.6, 17.6, -26, -4) + wire([(12.8, 2.1, 20.2), (11.2, 7.4, 22.2)], 0.16, STRING)
    return m, 20, 26


def handlamp():
    tin = (60, 62, 60)
    m = [Tube((9, 9, 1.2), 5.8, 5.6, 2.4, tin, shine=0.3), Tube((9, 9, 7.6), 4.9, 4.9, 10.6, tin, shine=0.35),
         Tube((9, 9, 14.2), 5.4, 2.6, 3.2, tin, shine=0.08), Tube((9, 9, 16.8), 2.9, 2.9, 2.0, tin, shine=0.3),
         Tube((9, 9, 18.2), 3.4, 1.4, 1.0, tin, shine=0.08)]
    m += [Tube((9, 4.0, 7.6), 3.6, 3.6, 1.6, BRASS, axis=(0, 1, 0), shine=0.6), Egg((9, 3.3, 7.6), (2.9, 1.2, 2.9), (134, 36, 34), shine=0.8)]
    m += wire([(9 + 6.2 * math.cos(math.radians(a)), 9, 15.4 + 7.2 * math.sin(math.radians(a))) for a in range(0, 181, 20)], 0.38, STEEL, 0.4)
    return m, 18, 24


# --- MAP03: the fitters' toolbox, forty years on -----------------------------------------------------------------------
RUST = ((58, 34, 24), (98, 56, 34), (138, 80, 44))


def rusted_toolbox():
    """gfx_theatre25.s_toolbox, dot for dot the same box, forty years in a shut room: the green left in patches on the
    front, rust through it from the edges, the seams and the foot up, the handle and catches brown, dust on the lid."""
    import gfx_theatre25
    new = gfx_theatre25.s_toolbox()
    im = Img(new.w, new.h, (0, 0, 0, 0))
    for y in range(new.h):
        for x in range(new.w):
            p = new.px[y * new.w + x]
            if not p[3]:
                continue
            c = tuple(p[:3])
            lum = sum(c) / (3 * 75)                                         # (75: the box's own colour's mean)
            metal = max(c) - min(c) < 12                                    # the handle, the catches
            edge = min(x - 2, 45 - x, y - 8, 23 - y) if y >= 8 else 0
            f = 0.62 * vn(x + 20, y * 1.3 + 20, 502, 7) + 0.38 * vn(x + 5, y + 5, 503, 3)
            f += 0.20 * max(0.0, 1 - edge / 3) + 0.16 * max(0.0, (y - 15) / 8) + (0.5 if metal else 0)
            r = mix(RUST[0], RUST[2], 0.25 + 0.7 * vn(x + 40, y + 40, 504, 4)) if not metal else RUST[1]
            g = sum(c) / 3
            paint = mix(mix(c, (g, g, g * 0.95), 0.32), (96, 92, 78), 0.12)
            q = mix(paint, shade(r, min(1.3, lum) if not metal else 0.8 if y < 10 else 1.35), min(1.0, max(0.0, (f - 0.54) * 5)))
            if y in (8, 9) and not metal:                                   # dust on the lid
                q = mix(q, (156, 146, 124), 0.42 + 0.2 * h32(x, y, 505))
            im.px[y * new.w + x] = [int(min(255, t * (1 + 0.1 * (h32(x, y, 506) - 0.5)))) for t in q] + [255]
    return im


def make(out):
    entries = []
    for name, im in (("AJ5LPA", front_a()), ("AJ5LPB", front_b()), ("AJ5LPE", end())):
        out[f"patches/{name}H.png"] = im.png()
        entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale {Q}.0\n\tYScale {Q}.0\n\tWorldPanning\n\tPatch "{name}H", 0, 0\n}}\n')
    out["textures.txt"] = out["textures.txt"] + ("\n// MAP05's lost property shelves (tools/gfx_seenearly.py), four dots to the unit\n"
                                                 + "".join(entries)).encode()
    for fr, thing in ((HATBOX, hatbox), (KITBAG, kitbag), (HANDLAMP, handlamp)):
        m, w, h = thing()
        im = cast(m, w, h, (w / 2, -150.0, 12.0), deep=False)
        out[f"sprites/AJQT{chr(65 + fr)}0.png"] = im.png(grab=(im.w // 2, im.h))
    im = rusted_toolbox()
    out[f"sprites/AJQT{chr(65 + RUSTBOX)}0.png"] = im.png(grab=(im.w // 2, im.h))
