"""The round goods of MAP28's store in look 3 (tools/gfx_look28_3.py STORE, `models`): barrels, sacks, a coil of rope and
what forty years leave of the same ones at the same places. A sector's body has upright sides and one slope for a top; a
belly, a tied neck and a hoop want a mesh: Wavefront models as MAP28's check frame has them (tools/gfx_bench.py), a skin
each, drawn for the class Map28Goods (src/zscript/map28dress.zs), which nothing touches. What stops the player is the
low core that STORE's bodies lay inside each.
  A, B  the two barrels, 30 high, 21 across the head and 25 across the belly: twenty staves, four hoops, a head of boards
        in the chime with a bung; B's bung is out and lies by the hole
  C     three sacks: two stand against the wall, tied, one lies before them
  D     the coil of rope
  E     NOW the first barrel: its foot, the staves broken off in the two lower hoops, rot inside
  F     NOW the second: its bottom, its staves fallen out over the floor and against the wall, three hoops
  G     NOW the three sacks, rotted and sunk, what was in them run out and gone to dirt
  H     NOW two more, slid off the shelves with the counter's end
  I     NOW the coil, rotted flat
Coordinates are the map's from the thing's place at angle 0: x east, y north, z up from the store's floor. The light is
painted: every skin is made from the body itself, point for point (bake), lit from the lantern over the counter."""
import math

from gfx_look28 import K, Pic, cloud, mix, mul, rnd, soft, vn

S = 256                                 # a skin's side in units of a Pic (512 texels)
STAVES = 20
LAMP = (-0.66, 0.42, 0.62)              # the way to the light


def unit(v):
    n = math.sqrt(sum(a * a for a in v)) or 1.0
    return tuple(a / n for a in v)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def lit(n, p, foot=2.5, wall=None):
    """How bright a point p of a body is, its outside facing n: the lantern, the room's own light from above, the shade at
    the floor and (wall: x) by the wall behind it."""
    k = 0.50 + 0.52 * max(0.0, sum(a * b for a, b in zip(n, LAMP))) + 0.16 * n[2]
    k *= 0.60 + 0.40 * soft(p[2] / foot)
    if wall is not None:
        k *= 0.62 + 0.38 * soft((wall - p[0]) / 6)
    return k


class Body:
    """A mesh and its skin."""
    def __init__(self):
        self.v, self.t, self.f = [], [], []
        self.skin = Pic(S, S, (60, 50, 40))
        self.x = self.y = self.row = 0

    def region(self, w, h):
        """A free piece of the skin, w by h units: x, y, w, h."""
        if self.x + w > S:
            self.x, self.y, self.row = 0, self.y + self.row + 1, 0
        r = (self.x, self.y, w, h)
        self.x += w + 1
        self.row = max(self.row, h)
        assert self.y + h <= S, "the skin is full"
        return r

    def uv(self, r, a, b):
        x, y, w, h = r
        e = 0.5 / K
        return ((x + e + a * (w - 2 * e)) / S, 1 - (y + e + b * (h - 2 * e)) / S)

    def quad(self, pts, uvs):
        """Drawn from both sides."""
        k = len(self.v)
        self.v += pts
        self.t += uvs
        for tri in ((0, 1, 2), (0, 2, 3)):
            if len({tuple(round(c, 3) for c in pts[i]) for i in tri}) == 3:
                self.f.append([k + i for i in tri])
                self.f.append([k + i for i in reversed(tri)])

    def sheet(self, fn, nu, nv, r, a=(0, 1), b=(0, 1)):
        """The surface fn(a, b) in nu by nv faces, wearing the skin's piece r (a, b: the part of it laid)."""
        A = [a[0] + (a[1] - a[0]) * i / nu for i in range(nu + 1)]
        B = [b[0] + (b[1] - b[0]) * j / nv for j in range(nv + 1)]
        P = [[fn(p, q) for p in A] for q in B]
        for j in range(nv):
            for i in range(nu):
                self.quad([P[j][i], P[j][i + 1], P[j + 1][i + 1], P[j + 1][i]],
                          [self.uv(r, A[i], B[j]), self.uv(r, A[i + 1], B[j]), self.uv(r, A[i + 1], B[j + 1]), self.uv(r, A[i], B[j + 1])])

    def bake(self, fn, r, colour, **light):
        """The skin of fn's piece, a tube (a round it, b along it): colour(a, b, p) by the light on it there."""
        x0, y0, w, h = r
        d = 0.004
        mids = {}

        def mid(b):
            k = round(b * 100)
            if k not in mids:
                q = [fn(i / 12, k / 100) for i in range(12)]
                mids[k] = tuple(sum(c[i] for c in q) / 12 for i in range(3))
            return mids[k]

        def f(x, y, o):
            a, b = (x - x0) / w, (y - y0) / h
            p = fn(a, b)
            q, s = fn(a + d, b), fn(a - d, b)
            u, v = fn(a, min(1, b + d)), fn(a, max(0, b - d))
            n = unit(cross(tuple(i - j for i, j in zip(q, s)), tuple(i - j for i, j in zip(u, v))))
            if sum(i * (j - k) for i, j, k in zip(n, p, mid(b))) < 0:                       # away from the tube's middle
                n = tuple(-c for c in n)
            return mul(colour(a, b, p), lit(n, p, **light))
        self.skin.paint(f, (x0, y0, x0 + w, y0 + h))

    def flat(self, r, colour):
        """A piece of the skin painted by its own x, y (units)."""
        x0, y0, w, h = r
        self.skin.paint(lambda x, y, o: colour(x - x0, y - y0), (x0, y0, x0 + w, y0 + h))

    def obj(self):
        out = ["# tools/gfx_look28_goods.py", "o goods"]
        out += [f"v {x:.2f} {z:.2f} {-y:.2f}" for x, y, z in self.v]
        out += [f"vt {u:.4f} {v:.4f}" for u, v in self.t]
        out += ["f " + " ".join(f"{i + 1}/{i + 1}" for i in f) for f in self.f]
        return ("\n".join(out) + "\n").encode()


# =====================================================================================================================
# the barrel
# =====================================================================================================================
HIGH = 30.0
HOOPS = ((1.2, 3.6), (7.6, 9.8), (20.2, 22.4), (26.4, 28.8))


def belly(z):
    return 10.4 + 2.1 * math.sin(math.pi * min(1, max(0, z / HIGH)))


def ring(a, r, z, at=(0, 0)):
    t = 2 * math.pi * a
    return at[0] + r * math.cos(t), at[1] - r * math.sin(t), z


def wood(a, z, seed, now):
    """The barrel's side: each stave its own oak, the joints between them, the wet drawn down from the hoops; NOW grey,
    split, green at the foot."""
    import gfx_look28_3 as L
    n = a % 1 * STAVES
    i, u = math.floor(n), n % 1
    across = 3.9 * u
    c = L.grain(z, across + 9 * i, mul(L.GREY, 0.92) if now else mix(L.OAK, L.DARK, 0.5 * rnd(i, 1, seed)), seed + i, 1.0 if now else 0.0, False)
    c = mul(c, 0.86 + 0.26 * rnd(i, 2, seed))
    c = mul(c, 0.34 if across < 0.32 else 1.16 if across < 0.8 else 0.80 if across > 3.55 else 1.0)
    for z1, z2 in HOOPS:                                                                   # the shade under a hoop, its rust
        if z < z1:
            c = mul(c, 0.58 + 0.42 * soft((z1 - z) / 1.4))
            if now:
                c = mix(c, L.RUST, 0.6 * soft(1 - (z1 - z) / 7) * vn(16 * a * 4, 0, 1.6, 1, seed + 40))
            break
    if now:
        c = mix(c, mul(L.MOSS, 0.8), 0.7 * soft((9 - z) / 9) * soft((vn(64 * a, z, 6, 5, seed + 41) - 0.35) * 3))
    return mul(c, 0.72) if z > HIGH - 0.6 else c


def hoop_iron(a, b, now, seed=5):
    """A hoop's face: its edges, its lap with two rivets."""
    import gfx_look28_3 as L
    c = mul(L.iron(75 * a, 2.4 * b, 61 + seed, now), 0.84 if now else 1.0)
    c = mul(c, 1.75 if b < 0.16 else 0.55 if b > 0.86 else 1.25)
    x = 75 * (a - 0.56)
    if -0.4 < x < 0:
        return mul(c, 0.5)
    for q in (1.3, 3.0):
        d = math.hypot(x - q, 2.4 * (b - 0.5))
        if d < 0.7:
            return mul(c, 1.6 if d < 0.4 else 0.6)
    return c


def band(m, r, at, z1, z2, now, turn=None, wide=None, n=2 * STAVES):
    """A hoop round `at` from z1 to z2, tight on the belly (or `wide`, its radius, when it has come off), its face, its
    edges and its inside; turn: what is done to its points."""
    turn = turn or (lambda p: p)
    ra, rb = (belly(z2) + 0.40, belly(z1) + 0.40) if wide is None else (wide - 0.15, wide)
    out = lambda a, b: turn(ring(a, ra + (rb - ra) * b, z2 + (z1 - z2) * b, at))            # noqa: E731
    m.bake(out, r, lambda a, b, p: hoop_iron(a, b, now))
    m.sheet(out, n, 1, r)
    for z, rr in ((z2, ra), (z1, rb)):
        m.sheet(lambda a, b: turn(ring(a, rr - 0.6 * b, z, at)), n, 1, r, b=(0.0, 0.12))
    if wide is not None:
        m.sheet(lambda a, b: turn(ring(a, wide - 0.6, z2 + (z1 - z2) * b, at)), n, 1, r)


def head(m, at, z, r, now, seed, bung):
    """A barrel's head: five boards dowelled edge to edge in the chime, the cooper's bevel round it, the bung."""
    import gfx_look28_3 as L
    g = m.region(44, 44)

    def f(x, y):
        x, y = x - 22, y - 22
        d = math.hypot(x, y) / 22 * r
        u, v = x / 22 * r, y / 22 * r
        w = 4.3
        i, t = math.floor((v + 40) / w), (v + 40) % w
        c = L.grain(u + 32, v + 13 * i, mul(L.GREY, 0.8) if now else mix(L.OAK, L.DARK, 0.20 + 0.4 * rnd(i, 1, seed)), seed + i, 1.0 if now else 0.0, False)
        c = mul(c, (0.88 + 0.24 * rnd(i, 2, seed)) * (0.30 if t < 0.32 else 1.18 if t < 0.7 else 1.0))
        c = mul(c, 0.98 - 0.50 * soft((d - r + 2.6) / 2.6))                                      # in the chime's shade
        if now:
            c = mix(c, (44, 38, 30), 0.6 * vn(u + 20, v + 20, 5, 5, seed + 9))
        for k, q in enumerate(((3.1, 2.2),) if bung else ()):
            e = math.hypot(u - q[0], v - q[1])
            if e < 1.5:
                c = (26, 21, 18)
            elif e < 2.0:
                c = mul(c, 0.7)
        return c
    m.flat(g, f)
    n = 2 * STAVES
    for i in range(n):
        p, q = ring(i / n, r, z, at), ring((i + 1) / n, r, z, at)
        T = lambda s: m.uv(g, 0.5 + 0.5 * (s[0] - at[0]) / r, 0.5 - 0.5 * (s[1] - at[1]) / r)       # noqa: E731
        c = (at[0], at[1], z)
        m.quad([c, p, q, q], [T(c), T(p), T(q), T(q)])
    return g


def plug(m, at, z, r, h, now, lying=False):
    """A turned bung."""
    import gfx_look28_3 as L
    g = m.region(10, 4)
    side = (lambda a, b: ring(a, r - 0.25 * (1 - b), z + h * (1 - b), at)) if not lying else \
           (lambda a, b: (at[0] + h * (b - 0.5), at[1] + (r - 0.25 * b) * math.cos(2 * math.pi * a), z + r + (r - 0.25 * b) * math.sin(2 * math.pi * a)))
    m.bake(side, g, lambda a, b, p: mul(L.OAK, 1.15), foot=0.1)
    m.sheet(side, 10, 1, g)
    t = m.region(6, 6)
    m.flat(t, lambda x, y: mul(L.FRESH, 0.80 + 0.2 * (math.hypot(x - 3, y - 3) * 2.2 % 1)))
    for e in ((0,) if not lying else (0, 1)):
        for i in range(10):
            c = tuple(sum(side(j / 10, e)[k] for j in range(10)) / 10 for k in range(3))
            p, q = side(i / 10, e), side((i + 1) / 10, e)
            T = lambda j: m.uv(t, 0.5 + 0.48 * math.cos(j * math.pi / 5), 0.5 + 0.48 * math.sin(j * math.pi / 5))   # noqa: E731
            m.quad([c, p, q, q], [m.uv(t, 0.5, 0.5), T(i), T(i + 1), T(i + 1)])


def barrel(seed, turned, bung):
    m = Body()
    side = lambda a, b: ring(a, belly(HIGH * (1 - b)), HIGH * (1 - b))                        # noqa: E731
    r = m.region(170, 64)
    m.bake(side, r, lambda a, b, p: wood(a + turned, HIGH * (1 - b), seed, False), wall=13)
    m.sheet(side, 2 * STAVES, 8, r)
    for z1, z2 in HOOPS:
        band(m, m.region(170, 5), (0, 0), z1, z2, False)
    top = belly(HIGH)
    rim = m.region(150, 4)                                                                    # the chime: the staves' ends
    import gfx_look28_3 as L
    m.flat(rim, lambda x, y: mul(mix(L.OAK, L.FRESH, 0.35), (0.35 if x / 150 * STAVES % 1 < 0.09 else 1.0) * (0.86 + 0.2 * rnd(x * 2, y * 2, seed))))
    m.sheet(lambda a, b: ring(a, top - 1.2 * b, HIGH - 0.25 * b), 2 * STAVES, 1, rim)
    inner = m.region(150, 4)
    m.flat(inner, lambda x, y: mul(L.DARK, 0.85 - 0.12 * y))
    m.sheet(lambda a, b: ring(a, top - 1.2, HIGH - 0.25 - 1.6 * b), 2 * STAVES, 1, inner)
    head(m, (0, 0), HIGH - 1.8, top - 1.2, False, seed + 60, bung == "out")
    if bung == "in":
        plug(m, (3.1, -2.2), HIGH - 1.8, 1.7, 0.8, False)
    else:
        plug(m, (-2.6, 4.2), HIGH - 1.8, 1.3, 2.2, False, lying=True)
    return m


def stump(seed=811, turned=0.0):
    """The first barrel's foot: every stave broken off at its own height, split at the end, in what is left of its hoops."""
    import gfx_look28_3 as L
    m = Body()
    side = lambda a, b: ring(a, belly(HIGH * (1 - b)), HIGH * (1 - b))                        # noqa: E731
    inside = lambda a, b: ring(a, belly(HIGH * (1 - b)) - 1.1, HIGH * (1 - b))                # noqa: E731
    r = m.region(170, 64)

    def look(a, b, p):
        c = wood(a + turned, p[2], seed, True)
        return c
    m.bake(side, r, look, wall=13)
    q = m.region(170, 32)                                                                     # their insides: black with what was in it
    m.flat(q, lambda x, y: mul(mix((58, 46, 36), (30, 26, 22), y / 32), 0.7 + 0.6 * vn(x, y, 1.5, 9, 821)))
    e = m.region(40, 6)                                                                       # a break: the wood's pale fibres
    m.flat(e, lambda x, y: mul((176, 158, 124), 0.55 + 0.6 * rnd(x * 1.6, 1, 823)))
    for i in range(STAVES):
        if i in (6, 13):                                                                      # two gone altogether
            continue
        h = 9.0 + 11 * rnd(i, 1, 825) ** 1.2
        if rnd(i, 4, 825) < 0.2:
            h = 7.0
        tops = [h - 2.4 * rnd(i, 5, 825), h + 1.6 * rnd(i, 6, 825), h - 1.2 * rnd(i, 7, 825), h + 2.4 * (rnd(i, 8, 825) - 0.3), h - 2.8 * rnd(i, 9, 825)]
        a = [(i + 0.03 + 0.94 * k / 4) / STAVES for k in range(5)]
        for fn, g in ((side, r), (inside, q)):
            for k in range(4):
                for j in range(3):
                    row = lambda t, s: 1 - tops[t] * s / 3 / HIGH                               # noqa: E731
                    c = [(a[k], row(k, j + 1)), (a[k + 1], row(k + 1, j + 1)), (a[k + 1], row(k + 1, j)), (a[k], row(k, j))]
                    m.quad([fn(*s) for s in c], [m.uv(g, *s) for s in c])
        for k in range(4):                                                                    # the broken ends
            c = [side(a[k], 1 - tops[k] / HIGH), side(a[k + 1], 1 - tops[k + 1] / HIGH), inside(a[k + 1], 1 - tops[k + 1] / HIGH), inside(a[k], 1 - tops[k] / HIGH)]
            m.quad(c, [m.uv(e, 0.25 * k, 0), m.uv(e, 0.25 * k + 0.25, 0), m.uv(e, 0.25 * k + 0.25, 1), m.uv(e, 0.25 * k, 1)])
        for k in (0, 4):                                                                      # its edges
            t = 1 - tops[k] / HIGH
            m.quad([side(a[k], t), inside(a[k], t), inside(a[k], 1), side(a[k], 1)], [m.uv(q, 0.1, 0.5), m.uv(q, 0.11, 0.5), m.uv(q, 0.11, 1), m.uv(q, 0.1, 1)])
    for z1, z2 in HOOPS[:2]:
        band(m, m.region(170, 5), (0, 0), z1, z2, True)
    m.sheet(lambda a, b: ring(a, 9.0, 16 * (1 - b)), 24, 1, q, b=(0.6, 1))
    rot = m.region(44, 44)                                                                    # what lies in it: rot, splinters
    m.flat(rot, lambda x, y: mul(mix((66, 54, 40), L.MOSS, 0.6 * soft((vn(x, y, 9, 9, 827) - 0.5) * 5)), 0.45 + 0.6 * vn(x, y, 2.5, 2.5, 828)))
    pile = lambda a, b: ring(a, 10.3 * b, 6.2 + 1.8 * (1 - b) + 1.0 * (vn(20 * b * math.cos(6.28 * a) + 30, 20 * b * math.sin(6.28 * a) + 30, 6, 6, 829) - 0.5) * b)   # noqa: E731
    n = 20
    for j in range(3):
        for i in range(n):
            c = [(i / n, j / 3), ((i + 1) / n, j / 3), ((i + 1) / n, (j + 1) / 3), (i / n, (j + 1) / 3)]
            m.quad([pile(*s) for s in c], [m.uv(rot, 0.5 + 0.5 * s[1] * math.cos(6.283 * s[0]), 0.5 + 0.5 * s[1] * math.sin(6.283 * s[0])) for s in c])
    return m


def fallen():
    """The second barrel fallen apart where it stood: the bottom in its hoop, the staves out over the floor with their
    hollow up or down, three against the wall, two hoops shed over them. (The wall is at x 12, the first barrel's foot 24
    to the south.)"""
    import gfx_look28_3 as L
    m = Body()
    outer, inner = [], []
    for k in range(5):                                                                        # five staves' worth of skin
        for faces, dark in ((outer, 1.0), (inner, 0.62)):
            g = m.region(8, 60)

            def f(x, y, k=k, dark=dark):
                z = y / 60 * HIGH
                c = L.grain(z, x / 2 + 9 * k, mul(L.GREY, 0.95), 841 + k, 1.0, False)
                c = mul(c, (0.86 + 0.26 * rnd(k, 2, 843)) * dark * (0.55 if x < 0.6 else 1.15 if x < 1.4 else 0.75 if x > 7.4 else 1.0))
                for z1, z2 in HOOPS:                                                         # where the hoops sat: pale, rust at the edges
                    if z1 <= z <= z2 and dark == 1.0:
                        c = mix(mul(c, 0.72), (96, 66, 46), 0.35)
                        if min(z - z1, z2 - z) < 0.4:
                            c = mix(c, (92, 56, 36), 0.5)
                c = mix(c, mul(L.MOSS, 0.75), 0.55 * soft((vn(x + 9 * k, y, 5, 8, 845) - 0.55) * 5))
                return mul(c, 0.55) if y < 1 or y > 59 else c
            m.flat(g, f)
            faces.append(g)
    edge = m.region(30, 3)
    m.flat(edge, lambda x, y: mul(L.GREY, 0.45 + 0.35 * vn(x, y, 3, 1, 847)))

    def stave(k, foot, along, up, short=1.0, twist=0.0):
        """One stave from `foot` on along `along`, its outside toward `up`."""
        d = unit(along)
        s = unit(cross(up, d))
        u = cross(d, s)
        if twist:
            ct, st = math.cos(twist), math.sin(twist)
            s, u = tuple(ct * i + st * j for i, j in zip(s, u)), tuple(ct * j - st * i for i, j in zip(s, u))

        def at(a, b, deep):
            z = HIGH * short * b
            w = (a - 0.5) * 3.7 * belly(z) / 12.5
            bow = belly(z) - 10.4 - 0.22 * (2 * a - 1) ** 2 - deep
            return tuple(f0 + z * p + w * q + bow * t for f0, p, q, t in zip(foot, d, s, u))
        kk = k % 5
        for deep, g in ((0.0, outer[kk]), (1.0, inner[kk])):
            m.sheet(lambda a, b: at(a, b, deep), 2, 6, g, b=(0, 1))
        for a in (0, 1):
            m.sheet(lambda c, b: at(a, b, c), 1, 6, edge)
        for b in (0, 1):
            m.sheet(lambda a, c: at(a, b, c), 2, 1, edge)
    flat_, over = (0, 0, 1), (0, 0, -1)
    for k, (x, y, deg, up, lift, rise, short) in enumerate((
            (-3, 7, 98, flat_, 1.0, 0.0, 1.0), (-7, 5, 121, over, 2.2, 0.0, 1.0), (-8, 1, 146, flat_, 1.0, 0.0, 1.0),
            (-9, -3, 167, over, 2.2, 0.0, 0.8), (-7, -7, 188, flat_, 1.0, 0.0, 1.0), (4, 6, 72, over, 2.2, 0.0, 0.72),
            (-14, 12, 200, flat_, 3.4, -0.075, 1.0), (-20, 4, 84, flat_, 3.2, -0.07, 1.0), (-2, -4, 208, over, 3.3, -0.03, 0.66))):
        t = math.radians(deg)
        stave(k, (x, y, lift), (math.cos(t), math.sin(t), rise), up, short, 0.14 * (rnd(k, 1, 851) - 0.5))
    for k, (x, y, dy, tilt) in enumerate(((3.5, -6.5, -2.0, 0.26), (2.5, 0.5, 3.4, 0.29), (4.4, 8.8, -1.0, 0.22))):      # three on the wall
        stave(k + 2, (x, y, 0.2), (tilt * HIGH, dy, HIGH), (-1, 0, tilt), 1.0 if k != 2 else 0.78)
    head(m, (0, 0), 1.3, 9.2, True, 861, False)
    rim = m.region(120, 4)
    m.flat(rim, lambda x, y: mul(L.GREY, 0.40 + 0.3 * vn(x, y, 3, 1, 863)))
    m.sheet(lambda a, b: ring(a, 9.2, 1.3 * (1 - b)), 2 * STAVES, 1, rim)
    band(m, m.region(150, 5), (0.6, -0.4), 0.0, 2.3, True, wide=10.9)

    def tipped(cx, cy, cz, ax, ay):
        """A hoop shed: turned about its middle by ax north-south and ay east-west."""
        def f(p):
            x, y, z = p
            return cx + x * math.cos(ay), cy + y * math.cos(ax), cz + z + x * math.sin(ay) + y * math.sin(ax)
        return f
    band(m, m.region(150, 5), (0, 0), 0.0, 2.2, True, tipped(-17, 11, 3.6, 0.10, -0.12), wide=12.4)
    band(m, m.region(150, 5), (0, 0), 0.0, 2.2, True, tipped(-21, -3, 2.4, -0.06, 0.14), wide=11.6)
    return m


# =====================================================================================================================
# sacks and rope
# =====================================================================================================================
def _path(ts, vs, t):
    """vs at ts, a smooth curve through them."""
    n = len(ts)
    i = max(0, min(n - 2, sum(q <= t for q in ts) - 1))

    def slope(k):
        if k in (0, n - 1):
            k = 1 if k else 0
            return (vs[-1] - vs[-2]) / (ts[-1] - ts[-2]) if k else (vs[1] - vs[0]) / (ts[1] - ts[0])
        p, q = (vs[k] - vs[k - 1]) / (ts[k] - ts[k - 1]), (vs[k + 1] - vs[k]) / (ts[k + 1] - ts[k])
        return 0.0 if p * q <= 0 else 2 * p * q / (p + q)                                     # (it never swings past a point)
    h = ts[i + 1] - ts[i]
    u = max(0.0, min(1.0, (t - ts[i]) / h))
    return (vs[i] * (1 + 2 * u) * (1 - u) ** 2 + slope(i) * h * u * (1 - u) ** 2 + vs[i + 1] * u * u * (3 - 2 * u)
            - slope(i + 1) * h * u * u * (1 - u))


NECK = 0.86                              # where along a sack it is tied


def standing(at, wide, deep, high, seed, lean=(0, 0), flop=None):
    """A full sack on its bottom, sunk into itself, its neck gathered and tied, the cloth's end standing over the string.
    fn(a, b): a round it, b from the ear's end (0) down to the floor (1). flop: NOW, half empty: (which way, how far) its
    neck has gone over and hangs down its side."""
    def fn(a, b):
        t = 1 - b                                                                             # 0 the floor .. NECK .. 1 the ear's end
        th = 2 * math.pi * a
        r = _path((0, 0.05, 0.22, 0.45, 0.62, 0.75, NECK, 0.93, 1.0), (0.80, 0.97, 1.06, 1.0, 0.86, 0.56, 0.20, 0.30, 0.44), t)
        z = _path((0, 0.05, 0.22, 0.45, 0.62, 0.75, NECK, 1.0), (0.0, 0.03, 0.22, 0.50, 0.70, 0.83, 0.92, 1.12), t) * high
        c, s = math.cos(th), -math.sin(th)
        k = 1 / (abs(c) ** 2.7 + abs(s) ** 2.7) ** (1 / 2.7)                                  # squarer than round where it is full
        k = 1 + (k - 1) * soft((NECK - t) / 0.4)
        dent = (0.17 if not flop else 0.42) * (vn(64 * (a % 1), 40 * t, 16, 12, seed) - 0.5) + 0.07 * (vn(64 * (a % 1), 40 * t, 8, 5, seed + 1) - 0.5)
        pleat = 0.16 * math.cos(9 * th + 2 * vn(64 * (a % 1), 0, 16, 1, seed + 2)) * soft((t - 0.52) / 0.3)
        sag = 0.05 * math.sin(26 * t + 3 * math.cos(th + seed)) * soft((0.40 - t) / 0.3) * (1 if t > 0.03 else 0)
        r *= k * (1 + dent + pleat + sag)
        if flop:
            way, far = flop
            z = _path((0, 0.05, 0.22, 0.45, 0.60, 0.72, NECK, 1.0), (0.0, 0.10, 0.60, 0.90, 0.92, 0.80, 0.50, 0.24), t) * high
            go = _path((0, 0.35, 0.60, 0.72, NECK, 1.0), (0.0, 0.05, 0.34, 0.68, 1.12, 1.55), t) * far
            tilt = math.radians(74) * soft((t - 0.40) / 0.50)
            ux, uy = math.cos(way), math.sin(way)
            px, py = r * deep * c, r * wide * s
            u, v = px * ux + py * uy, py * ux - px * uy
            z = max(0.25, z - u * math.sin(tilt) * 0.62 + (0.10 * high * (vn(64 * (a % 1), 40 * t, 12.8, 9, seed + 6) - 0.5) if t > 0.03 else 0))
            u = u * math.cos(tilt) + go
            return at[0] + u * ux - v * uy, at[1] + u * uy + v * ux, z
        off = soft(t / 0.9) ** 1.5
        return at[0] + lean[0] * off + r * deep * c, at[1] + lean[1] * off + r * wide * s, z
    return fn


def lying(at, long, wide, high, seed, way=1, turn=0.0, droop=0.3):
    """A sack on its side along y (way 1: its neck to the north), sunk flat on the floor, its bottom seam's two corners
    out, the tied neck drooping. fn(a, b): a round it, b from the ear's end (0) to the bottom's seam (1)."""
    ct, st = math.cos(turn), math.sin(turn)

    def fn(a, b):
        t = 1 - b                                                                             # 0 the seam .. NECK .. 1
        th = 2 * math.pi * a
        w = _path((0, 0.12, 0.4, 0.62, 0.76, NECK, 1.0), (0.93, 0.98, 1.05, 0.96, 0.62, 0.22, 0.44), t) * wide
        h = _path((0, 0.06, 0.2, 0.45, 0.65, 0.77, NECK, 1.0), (0.10, 0.45, 0.90, 1.0, 0.88, 0.52, 0.24, 0.36), t) * high
        s = (_path((0, NECK, 1.0), (0.0, 0.88, 1.0), t) if t > 0.06 else 0.53 * t / 0.06 * 0.06 / 0.55) * long
        c, q = math.cos(th), math.sin(th)
        dent = 1 + 0.18 * (vn(64 * (a % 1), 40 * t, 16, 10, seed) - 0.5) + 0.12 * math.cos(9 * th) * soft((t - 0.58) / 0.25)
        corner = 0.10 * abs(c) ** 6 * soft((0.10 - t) / 0.1)
        x = w * (math.copysign(abs(c) ** 0.85, c) * dent + math.copysign(corner, c))
        low = 0.34 * h if t < 0.7 else 0.34 * h + 0.08 * high                                      # its flat underside
        z = max(0.0, low + (h - low) * q * dent if q > 0 else low + low * 1.3 * q)
        y = way * (s - long / 2) + 0.8 * (vn(64 * (a % 1), 30 * t, 16, 8, seed + 3) - 0.5)
        return at[0] + x * ct - y * st, at[1] + x * st + y * ct, z
    return fn


def cloth(seed, now, seam=0.06, long=30.0, round_=52.0, holes=()):
    """Sacking: its weave, folds that run to the neck, the sewn seam down the side, a dark band where the string bites.
    holes [(a, b, size)] rotted through."""
    import gfx_look28_3 as L
    tone = mix(L.SACK, ((160, 134, 96), (188, 166, 124), (170, 148, 112))[seed % 3], 0.7)

    def f(a, b, p):
        x, y, t = a % 1 * 64, b * long, 1 - b
        warp = ((x * round_ / 64 * 1.6) % 1 < 0.5) != ((y * 1.6) % 1 < 0.5)
        c = mul(tone, 0.95 + 0.07 * warp + 0.18 * (vn(x, y, 3, 2.2, seed + 11) - 0.5) + 0.16 * (cloud(x, y, 16, seed + 12) - 0.5))
        fold = math.cos(18 * math.pi * a + 2 * vn(x, 0, 16, 1, seed + 2))
        c = mul(c, 1 + 0.20 * fold * soft((t - 0.45) / 0.3))
        c = mul(c, 1 - 0.40 * soft(1 - abs(t - NECK) / 0.055))                                   # drawn in at the string
        d = ((a - seam + 0.5) % 1 - 0.5) * round_
        if abs(d) < 0.7 and t < NECK:                                                         # the seam: a ridge, its stitches
            c = mul(c, 1.16 if d < 0 else 0.62)
            if y % 2.2 < 0.8 and abs(d) < 0.55:
                c = mul((206, 192, 158), 0.95)
        if t < 0.035:
            c = mul(c, 0.72)
        if now:
            c = mul(mix(c, (96, 88, 70), 0.55), 0.80)
            n = cloud(x, y, 13, seed + 15)
            c = mix(c, (44, 38, 30), 0.75 * soft((n - 0.50) * 5))                                # black with damp
            c = mix(c, mul(L.MOSS, 0.6 + 0.6 * vn(x, y, 1.5, 1.5, seed + 17)), 0.75 * soft((cloud(x, y, 10, seed + 16) - 0.53) * 7))
            for ha, hb, size in holes:
                q = math.hypot(((a - ha + 0.5) % 1 - 0.5) * round_, (b - hb) * long) / size + 0.7 * (vn(x, y, 3, 3, seed + 18) - 0.5)
                if q < 1:
                    return mul((40, 33, 26), 0.6 + 0.6 * vn(x, y, 1.5, 1.5, seed + 19))
                if q < 1.22:
                    return mul(c, 1.35)
        return c
    return f


def rope_wire(m, pts, r, g, closed=False, n=6):
    """A rope through pts, wearing the skin's piece g (its lay runs on at each end)."""
    N = len(pts)
    rings = []
    for i, p in enumerate(pts):
        q0 = pts[(i - 1) % N] if closed or i else p
        q1 = pts[(i + 1) % N] if closed or i < N - 1 else p
        d = unit(tuple(b - a for a, b in zip(q0, q1)))
        s = unit(cross(d, (0, 0, 1)) if abs(d[2]) < 0.95 else (1, 0, 0))
        u = cross(s, d)
        rings.append([tuple(pi + r * (math.cos(t) * si + math.sin(t) * ui) for pi, si, ui in zip(p, s, u)) for t in (2 * math.pi * k / n for k in range(n + 1))])
    m_ = N if closed else N - 1
    for i in range(m_):
        A, B = rings[i], rings[(i + 1) % N]
        a1, a2 = (i % 8) / 8, (i % 8 + 1) / 8
        for k in range(n):
            m.quad([A[k], A[k + 1], B[k + 1], B[k]], [m.uv(g, a1, k / n), m.uv(g, a1, (k + 1) / n), m.uv(g, a2, (k + 1) / n), m.uv(g, a2, k / n)])


def rope_skin(m, long, now, w=64, h=12):
    """A piece of rope's face: three strands laid round it, `long` units of it; lit on its upper half (b 0.25)."""
    import gfx_look28_3 as L
    g = m.region(w, h)
    turns = max(1, round(long / 2.2))

    def f(x, y):
        a, b = x / w, y / h
        s = (a * turns + b) % 1 * 1.0
        c = mul(L.ROPE if not now else (104, 92, 68), (0.52 if s < 0.12 else 1.10 if 0.3 < s < 0.7 else 0.86) * (0.90 + 0.2 * rnd(x * 2, y * 2, 871)))
        if now:
            c = mix(c, mul(L.MOSS, 0.7), 0.6 * soft((vn(x, y, 8, 6, 873) - 0.45) * 5))
        return mul(c, 0.72 + 0.42 * math.sin(2 * math.pi * b))
    m.flat(g, f)
    return g


def put_sack(m, fn, seed, now, string, wall=None, holes=(), **k):
    g = m.region(120, 66)
    m.bake(fn, g, cloth(seed, now, holes=holes, **k), foot=3.0, wall=wall)
    m.sheet(fn, 36, 26, g)
    if string:                                                                                # the string, twice round, its two ends
        n = 16
        for db in (0.0, 0.018):
            ringp = [fn(i / n, 1 - NECK + db) for i in range(n)]
            mid = tuple(sum(p[i] for p in ringp) / n for i in range(3))
            rope_wire(m, [tuple(c + 1.20 * (q - c) for c, q in zip(mid, p)) for p in ringp], 0.38, string, True, 5)
        p = fn(0.55, 1 - NECK)
        for dy, dz in ((-1.6, -2.6), (1.0, -3.4)):
            z = max(0.4, p[2] + dz)
            rope_wire(m, [p, (p[0] - 1.0, p[1] + dy / 2, (p[2] + z) / 2 + 0.6), (p[0] - 1.3, p[1] + dy, z)], 0.30, string, False, 5)


def dirt_heap(m, at, rx, ry, h, seed, tone=(74, 62, 46)):
    """What ran out of a sack, forty years on: a low cone of dirt, green on it."""
    import gfx_look28_3 as L
    g = m.region(40, 40)
    m.flat(g, lambda x, y: mul(mix(tone, L.MOSS, 0.65 * soft((vn(x, y, 7, 7, seed) - 0.5) * 5)), (0.55 + 0.6 * vn(x, y, 1.6, 1.6, seed + 1)) * (1 - 0.35 * soft((math.hypot(x - 20, y - 20) - 13) / 7))))
    fn = lambda a, b: (at[0] + rx * b * math.cos(6.2832 * a) * (0.85 + 0.3 * vn(64 * (a % 1), 0, 12.8, 1, seed + 2)),            # noqa: E731
                       at[1] + ry * b * math.sin(6.2832 * a) * (0.85 + 0.3 * vn(64 * (a % 1), 0, 12.8, 1, seed + 2)), h * (1 - b) ** 1.4 + 0.1)
    n = 18
    for j in range(4):
        for i in range(n):
            c = [(i / n, j / 4), ((i + 1) / n, j / 4), ((i + 1) / n, (j + 1) / 4), (i / n, (j + 1) / 4)]
            m.quad([fn(*s) for s in c], [m.uv(g, 0.5 + 0.5 * s[1] * math.cos(6.2832 * s[0]), 0.5 + 0.5 * s[1] * math.sin(6.2832 * s[0])) for s in c])


def sacks():
    """Three full ones by the wall (it is at x 14 from the thing's place)."""
    m = Body()
    s = rope_skin(m, 9, False, 40, 6)
    put_sack(m, standing((6.4, -9.0), 8.6, 6.8, 21, 901, (1.6, 0.8)), 901, False, s, 14)
    put_sack(m, standing((6.2, 8.6), 8.4, 6.9, 19, 904, (1.2, -1.8)), 905, False, s, 14)
    put_sack(m, lying((-8.0, -0.6), 31, 7.4, 9.4, 908, 1, 0.07), 909, False, s)
    return m


def sacks_now():
    m = Body()
    s = rope_skin(m, 9, True, 40, 6)
    put_sack(m, standing((5.4, -9.0), 9.4, 7.8, 11.5, 901, flop=(3.5, 9.5)), 901, True, s, 14, [(0.52, 0.82, 3.4)])
    put_sack(m, standing((5.2, 8.8), 9.2, 8.0, 8.5, 904, flop=(2.2, 10.0)), 905, True, s, 14, [(0.62, 0.84, 3.0)])
    put_sack(m, lying((-8.4, -0.6), 31, 8.2, 4.6, 908, 1, 0.07), 909, True, s, None, [(0.30, 0.42, 4.6), (0.18, 0.66, 2.8)])
    dirt_heap(m, (-6.5, -10.5), 7.5, 6.0, 2.4, 921)
    dirt_heap(m, (-13.5, 3.5), 6.0, 8.0, 1.5, 923)
    return m


def sacks_slid():
    m = Body()
    s = rope_skin(m, 9, True, 40, 6)
    put_sack(m, lying((3.0, 1.0), 31, 8.2, 7.0, 931, 1, -1.42), 933, True, s, None, [(0.28, 0.5, 3.6)])
    put_sack(m, lying((-22.0, -5.5), 24, 6.6, 4.4, 935, -1, 0.5), 937, True, s, None, [(0.22, 0.35, 3.4)])
    dirt_heap(m, (-10.5, -6.5), 7.0, 5.0, 1.8, 939)
    return m


def coil(now):
    """Rope coiled on the floor in three rounds, its end out over the stones; NOW gone soft, the rounds sunk into one."""
    m = Body()
    g = rope_skin(m, 11, now, 48, 14)
    n, r = 32, 1.35
    for k in range(3):
        for i, q in enumerate((10.0, 7.3)):
            h = r + (2.35 * k if not now else 0.75 * k)
            dx, dy = 1.0 * (rnd(k, i, 941) - 0.5) * (1 if not now else 3), 1.0 * (rnd(k, i, 943) - 0.5) * (1 if not now else 3)
            rope_wire(m, [(dx + q * (1 + 0.03 * math.sin(3 * t + k)) * math.cos(t), dy + q * math.sin(t), h * (1 if not now else 0.8) + 0.25 * math.sin(2 * t + i)) for t in (2 * math.pi * j / n for j in range(n))], r, g, True)
    end = [(9.6, -3.0, 6.0 if not now else 2.4), (11.6, -5.5, 3.2 if not now else 1.4), (13.4, -8.0, 1.3), (16.2, -8.6, 1.3), (18.6, -6.6, 1.3), (20.6, -7.4, 1.3)]
    rope_wire(m, end, r * 0.95, g)
    return m


MODELS = {"A": lambda: barrel(801, 0.0, "in"), "B": lambda: barrel(805, 0.37, "out"), "C": sacks, "D": lambda: coil(False),
          "E": lambda: stump(), "F": fallen, "G": sacks_now, "H": sacks_slid, "I": lambda: coil(True)}


def make(frame):
    """(the model, its skin) of one frame."""
    m = MODELS[frame]()
    if frame in "ABCD":                                                                       # new, by the lantern: as bright as the counter
        m.skin.paint(lambda x, y, o: tuple(min(250, c * 1.26) for c in o))
    return m.obj(), m.skin
