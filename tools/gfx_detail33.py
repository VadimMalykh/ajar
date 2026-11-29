"""MAP33's detail pass, the art (the map's side: tools/detail33.py). The slots here are filled for every look by
one painter each, in the look's palette (PAL), so that AJAR_POWER=1, 2, 3 and the mix all build; a look module
that fills a slot itself (gfx_power<n>.WALLS or FLATS) wins over the painter here (tools/gfx_power.py, wall_image
and make). Walls are painted by absolute height as the looks' are (gfx_power.Wall); flats are 64 square.
Nothing here is yellow, green or red (the parts' colours): hazard stripes are white on black.

Sprites (AJ3D, src/zscript/decor33.zs): A a floodlight, B a lamp hanging on its cord, C a valve wheel.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gfx_power as G
from gfx import Img
from gfx_power import h32, jit, mix, shade

SLOTS = {
    "YL": dict(w=256, what="a yard's wall drawn up over its sky to `top` (a lift strip): the wall as it is to 448, "
                           "above it the bulk behind (kind: block, parapet, bh the boiler house, store, tower)"),
    "BM": dict(w=64, what="a beam's or a rib's face under a ceiling (kind: plaster, rib)"),
    "PP": dict(w=64, what="a pipe run's face along a ceiling (kind: conduit, main)"),
    "LN": dict(w=32, what="a bulkhead lamp's niche: its back, the lamp in its cage"),
    "LF": dict(w=32, what="a lamp niche's sides: the steel frame"),
    "NW": dict(w=64, what="a niche's sides and back (dark varnished boards)"),
    "PH": dict(w=128, what="the gatekeeper's key cabinet: pigeonholes and hooks with keys"),
    "TC": dict(w=128, what="the time clock between two racks of cards"),
    "RA": dict(w=64, what="a cast-iron radiator in its niche"),
    "GA": dict(w=128, what="the conveyor gallery's side (352 to 448): cladding, a strip of windows"),
    "GT": dict(w=128, what="the tripper house's side (336 to 448)"),
    "SI": dict(w=64, fit=True, what="a coal silo's shell (beyond the coal yard's north wall)"),
    "HT": dict(w=128, what="the hopper tower's walls (beyond the coal yard's north wall)"),
    "RD": dict(w=96, what="a roller door in a bay (the yard's wall over it to the bay's sky; F, part)"),
    "LV": dict(w=96, what="louvres in a bay (the yard's wall over them; F, part)"),
    "RG": dict(w=256, what="the coal yard's rail gate: a big roller door in the west wall (F, part)"),
    "WN": dict(w=64, what="a tall lit window high in the boiler house's walls"),
    "GB": dict(w=128, what="a gauge board: dials, a gauge glass, a nameplate (z: its top)"),
    "FD": dict(w=64, what="a flue duct's side: riveted plate (z: its top)"),
    "TX": dict(w=128, what="a roof truss: a lattice girder, a middle texture with holes (304 to 384)"),
    "SV": dict(w=128, what="shelves in a niche: boxes, tins, buckets"),
    "CK": dict(w=64, what="a facet of the chimney: its shaft with a ladder or an ash door (kind)"),
}
FLATS = {
    "LC": "a lamp coffer: a lit diffuser in a frame", "BU": "a beam's underside", "BD": "a dark terrazzo border",
    "MT": "a coir mat", "RN": "a rubber runner, its ribs along x", "RM": "a rubber runner, its ribs along y",
    "RL": "rails on sleepers, along x", "BF": "a buffer stop's plate: white and black chevrons",
    "HZ": "hazard stripes, white on black", "DR": "a drain grating", "AC": "the ash channel: ash under bars",
    "QB": "a border of dark quarry tiles", "GU": "a gallery's underside: steel decking on joists",
    "PX": "two pipes along x, seen from under", "PY": "two pipes along y, seen from under",
    "FU": "a flue duct's underside: riveted plate", "NB": "a niche's sill and head: varnished board",
    "WL": "a window's sill and head: stone",
}

# the looks' palettes: 1 the 1930s, 2 the 1960s, 3 long after
PAL = {
    1: dict(wall=(196, 184, 160), dark=(70, 60, 50), metal=(96, 104, 96), metal2=(150, 140, 110), wood=(112, 70, 40),
            lit=(255, 236, 190), glass=(70, 80, 74), plaster=(214, 206, 188), conc=(168, 158, 140),
            clad=(150, 120, 96), paint=(64, 86, 74), brass=(184, 150, 84)),
    2: dict(wall=(206, 204, 196), dark=(60, 60, 58), metal=(124, 124, 120), metal2=(188, 188, 184),
            wood=(132, 100, 70), lit=(246, 238, 214), glass=(50, 52, 50), plaster=(222, 220, 212),
            conc=(170, 166, 158), clad=(214, 212, 204), paint=(92, 92, 88), brass=(188, 188, 184)),
    3: dict(wall=(120, 116, 108), dark=(40, 38, 36), metal=(92, 84, 76), metal2=(120, 100, 84), wood=(84, 64, 48),
            lit=(220, 214, 190), glass=(36, 38, 36), plaster=(142, 138, 128), conc=(124, 120, 112),
            clad=(108, 104, 98), paint=(70, 70, 66), brass=(120, 104, 70)),
}


def _lk(look):
    n = look.__name__[-1]
    return int(n) if n.isdigit() else 1


def painter(look, slot):
    """The painter of `slot` for the look module `look` (for gfx_power.wall_image)."""
    fn = WALLS[slot]
    return lambda w, **params: fn(w, look, PAL[_lk(look)], **params)


def flat_painter(look, slot):
    return lambda: FLAT[slot](PAL[_lk(look)])


# =====================================================================================================================
# walls
# =====================================================================================================================
def _yard(w, look, F=0, part=1, damp=0, top=None):
    """The look's own yard wall (YD) with its sky at `top` (by default the texture's top)."""
    old = G.SKY_TOP
    G.SKY_TOP = top if top is not None else w.z0
    try:
        look.WALLS["YD"](w, F=F, part=part, **({"damp": damp} if damp else {}))
    finally:
        G.SKY_TOP = old


def w_YL(w, look, P, top=448, kind="block", F=0, part=1, damp=0, **_):
    """The wall to 448 as it is (its own painter, sky at 448), and above: the bulk of what stands behind."""
    _yard(w, look, F, part, damp, top=448)
    if top <= 448:
        return
    Wd = w.period
    if kind == "chimney":           # the boiler house to 640, the chimney's shaft over it, banded, capped
        w_YL(w, look, P, top=640, kind="bh", F=F, part=part, damp=damp)
        brick = look.WALLS["CH"]
        old = w.z0
        sub = G.Wall(w.w, top - 640, top, w.shift, w.period)
        brick(sub)
        for r in range(sub.H):
            w.im.px[r * w.w:(r + 1) * w.w] = sub.im.px[r * w.w:(r + 1) * w.w]
        assert old == w.z0
        return
    if kind == "bh":                # the boiler house: high cladding, a second strip of windows, a roof edge
        base = P["clad"]
        w.fill(top, 448, lambda x, z: jit(shade(base, 0.9 + 0.12 * ((x // 8) % 2) - (0.08 if x % 8 == 0 else 0)),
                                          x // 4, z // 4, 61, 0.04))
        w.fill(560, 520, lambda x, z: shade(P["lit"] if (x % 32) not in (0, 1, 2) and h32(x // 32, 0, 62) > 0.3
                                            else P["glass"], 0.9 if z % 20 else 0.6))
        w.fill(522, 518, lambda x, z: shade(P["metal2"], 0.8))
        w.fill(top, top - 16, lambda x, z: shade(P["metal"], 1.25 if z == top - 1 else 0.7 if z == top - 15 else 1.0))
    elif kind in ("block", "store", "tower"):
        base = P["wall"] if kind != "store" else P["conc"]

        def f(x, z):
            if kind == "block":     # brick or block courses
                c = shade(base, 0.92 + 0.1 * h32(x // 32 + (z // 16) % 2, z // 16, 63))
                if z % 16 == 0 or (x + 16 * ((z // 16) % 2)) % 32 == 0:
                    c = shade(c, 0.78)
                return c
            c = jit(shade(base, 0.95), x // 4, z // 4, 64, 0.05)
            if kind == "tower" and x % 64 < 3:
                c = shade(c, 0.7)
            if kind == "store" and z % 48 < 2:
                c = shade(c, 0.8)
            return c
        w.fill(top, 448, f)
        if kind == "block":         # windows of an upper floor
            for x0 in range(32, Wd, 128):
                w.rect(x0, 520, x0 + 48, 464, P["glass"])
                w.rect(x0 + 2, 518, x0 + 46, 466, shade(P["glass"], 1.3))
                w.rect(x0 + 23, 518, x0 + 25, 466, P["dark"])
                w.rect(x0 - 2, 466, x0 + 50, 462, shade(base, 1.15))
        if kind == "store":         # a hopper's slope painted on, a high door
            for x in range(Wd):
                zz = 500 + abs((x % 128) - 64) // 2
                w.rect(x, zz, x + 1, zz - 3, P["dark"])
        if kind == "tower":         # a water tank on top
            w.fill(top, top - 40, lambda x, z: shade(P["metal"], 0.85 + 0.15 * math.sin(x / 10)))
        w.fill(top, top - 8, lambda x, z: shade(base, 1.25 if z == top - 1 else 0.75 if z == top - 7 else 1.05))
    else:                           # a parapet: a coping over the wall
        w.fill(top, top - 10, lambda x, z: shade(P["conc"], 1.2 if z == top - 1 else 0.7 if z == top - 9 else 1.0))
        w.fill(top - 10, top - 14, lambda x, z: shade(P["dark"], 1.0))
        for x0 in range(0, Wd, 32):
            w.rect(x0, top - 14, x0 + 3, 448, shade(P["metal"], 0.9))


def w_BM(w, look, P, kind="plaster", z=None, **_):
    top = w.z0 if z is None else z
    if kind == "rib":
        def f(x, zz):
            c = shade(P["metal"], 1.0)
            if zz == w.bot + 1:
                return shade(c, 0.6)
            if zz == top:
                return shade(c, 1.2)
            if x % 16 == 8 and (zz - w.bot) == 6:
                return shade(c, 1.4)                 # a rivet
            return jit(c, x // 2, zz // 2, 70, 0.04)
    else:
        def f(x, zz):
            c = P["plaster"]
            if zz <= w.bot + 2:
                return shade(c, 0.78)
            if (top - zz) in (3, 4):
                return shade(c, 0.86)                # a moulding
            return jit(c, x // 3, zz // 3, 71, 0.025)
    w.fill(w.z0, w.bot, f)


def w_PP(w, look, P, kind="conduit", z=None, **_):
    H = max(1, w.H)
    base = P["metal"] if kind == "main" else P["metal2"]

    def f(x, zz):
        t = (zz - w.bot) / H
        c = shade(base, 0.55 + 0.7 * math.sin(math.pi * min(1, max(0, t))))
        if x % 64 < 4:                           # a bracket
            c = shade(P["dark"], 1.1 if x % 64 == 1 else 0.9)
        if kind == "main" and x % 64 in (30, 31):  # a flange
            c = shade(c, 1.25)
        return c
    w.fill(w.z0, w.bot, f)


def w_LN(w, look, P, c=None, **_):
    cz = (w.z0 + w.bot) / 2 if c is None else c      # (c: the lamp's middle, the same texture at every floor)
    w.fill(w.z0, w.bot, lambda x, z: jit(P["dark"], x // 2, z // 2, 72, 0.06))
    for x in range(w.w):
        for z in range(w.bot, w.z0 + 1):
            d = ((x + 0.5 - 16) / 11) ** 2 + ((z - cz) / 11) ** 2
            if d <= 1:
                c = shade(P["lit"], 1.0 - 0.25 * d)
                if abs(x - 16) < 1 or abs(z - cz) < 1:
                    c = shade(P["metal"], 0.8)          # the cage
                w.at(x, z, c)
            elif d <= 1.35:
                w.at(x, z, shade(P["metal"], 1.0))


def w_LF(w, look, P, **_):
    w.fill(w.z0, w.bot, lambda x, z: shade(P["metal"], 0.85 + 0.1 * ((x // 4) % 2)))


def w_NW(w, look, P, **_):
    def f(x, z):
        c = shade(P["wood"], 0.85 + 0.15 * h32(x // 16, 0, 73))
        if x % 16 == 0:
            c = shade(c, 0.6)
        return jit(c, x, z // 6, 74, 0.05)
    w.fill(w.z0, w.bot, f)


def w_PH(w, look, P, **_):
    w_NW(w, look, P)
    lo, hi = w.bot + 8, w.z0 - 8
    rows = max(2, (hi - lo) // 20)
    for r in range(rows):
        z1 = hi - r * (hi - lo) // rows
        z2 = hi - (r + 1) * (hi - lo) // rows
        for c in range(4, w.w - 4, 15):
            w.rect(c + 1, z1 - 1, c + 14, z2 + 1, shade(P["dark"], 0.8))
            if h32(c, r, 75) < 0.5:              # a key on its hook, a tag
                w.rect(c + 7, z1 - 3, c + 8, z1 - 9, P["brass"])
                w.rect(c + 5, z1 - 9, c + 10, z1 - 13, (200, 196, 180))
            elif h32(c, r, 76) < 0.4:            # papers in the hole
                w.rect(c + 2, z2 + 6, c + 13, z2 + 1, (210, 204, 186))
    w.text("KEYS", 52, w.z0 - 1, P["brass"])


def w_TC(w, look, P, **_):
    w_NW(w, look, P)
    lo, hi = w.bot, w.z0
    for c0 in (4, 92):                           # the card racks
        for z in range(hi - 12, lo + 24, -9):
            w.rect(c0, z, c0 + 32, z - 2, shade(P["metal"], 0.9))
            for k in range(4):
                if h32(c0 + k, z, 77) < 0.7:
                    w.rect(c0 + 2 + 8 * k, z + 6, c0 + 7 + 8 * k, z, (226, 220, 200))
    # the clock: a cabinet, a dial
    w.rect(44, hi - 16, 84, lo + 40, shade(P["wood"], 1.2))
    w.frame(44, hi - 16, 84, lo + 40, shade(P["wood"], 0.6))
    cz = hi - 34
    w.disc(64, cz, 13, (232, 228, 214))
    w.ring(64, cz, 12, 14, P["brass"])
    for k in range(12):
        a = 2 * math.pi * k / 12
        w.at(64 + 10 * math.sin(a), cz + 10 * math.cos(a), P["dark"])
    w.line(64, cz, 64, cz + 8, P["dark"])
    w.line(64, cz, 70, cz - 2, P["dark"])
    w.rect(56, cz - 22, 72, cz - 28, P["dark"])  # the card slot


def w_RA(w, look, P, **_):
    def f(x, z):
        if z > w.z0 - 4 or z < w.bot + 10:
            return jit(P["dark"], x, z, 78, 0.05)
        u = x % 8
        c = shade(P["metal2"] if _lk(look) != 3 else P["metal"], (0.6, 0.85, 1.05, 1.15, 1.1, 1.0, 0.85, 0.65)[u])
        return c
    w.fill(w.z0, w.bot, f)


def w_GA(w, look, P, **_):
    base = P["clad"]

    def f(x, z):
        c = shade(base, 0.92 + 0.1 * ((x // 6) % 2))
        return jit(c, x // 3, z // 3, 79, 0.03)
    w.fill(w.z0, w.bot, f)
    zt, zb = w.bot + 64, w.bot + 36                       # a strip of windows
    for c in range(4, w.w, 32):
        w.rect(c, zt, c + 26, zb, P["glass"])
        w.rect(c + 1, zt - 1, c + 25, zb + 1, shade(P["glass"], 1.25))
    w.fill(w.bot + 4, w.bot, lambda x, z: shade(P["dark"], 1.0))
    w.fill(w.z0, w.z0 - 4, lambda x, z: shade(P["metal"], 1.1))
    for c in range(0, w.w, 64):
        w.rect(c, w.z0, c + 4, w.bot, shade(P["metal"], 0.85))


def w_GT(w, look, P, **_):
    w_GA(w, look, P)
    w.rect(40, w.bot + 30, 88, w.bot, shade(P["dark"], 0.8))          # the chute's mouth
    w.text("TRIPPER", 22, w.z0 - 10, shade(P["dark"], 1.2))


def w_SI(w, look, P, **_):
    base = P["conc"]

    def f(x, z):
        c = shade(base, 0.9 + 0.08 * math.sin((x / 64) * math.pi))
        if z % 96 < 3:
            c = shade(c, 0.78)                    # a pour joint
        if 28 <= x <= 36 and (x in (28, 36) or z % 12 == 0):
            c = shade(P["metal"], 0.9)            # its ladder
        if z > w.z0 - 12:
            c = shade(P["metal"], 1.0 if z != w.z0 - 11 else 0.6)
        return jit(c, x // 3, z // 4, 80, 0.04)
    w.fill(w.z0, w.bot, f)


def w_HT(w, look, P, **_):
    base = P["clad"]

    def f(x, z):
        c = shade(base, 0.88 + 0.1 * ((x // 8) % 2))
        if z % 64 < 2:
            c = shade(c, 0.75)
        return jit(c, x // 4, z // 4, 81, 0.04)
    w.fill(w.z0, w.bot, f)
    for c in range(16, w.w, 64):
        w.rect(c, w.z0 - 40, c + 32, w.z0 - 64, P["glass"])
        w.rect(c + 2, w.z0 - 42, c + 30, w.z0 - 62, shade(P["lit"], 0.8))
    w.fill(w.z0, w.z0 - 6, lambda x, z: shade(P["metal"], 1.15))


def _door(w, P, c1, c2, zb, zt, slats=True):
    w.rect(c1 - 4, zt + 6, c2 + 4, zb, shade(P["dark"], 1.0))            # the frame
    w.rect(c1 - 6, zt + 10, c2 + 6, zt + 6, shade(P["metal"], 1.1))       # the box over it
    for z in range(zb, zt):
        for c in range(c1, c2):
            k = (z - zb) % 6
            g = (0.8, 0.95, 1.05, 1.08, 1.0, 0.86)[k] if slats else 1.0
            w.at(c, z + 1, jit(shade(P["metal2"], g), c // 4, z, 82, 0.03))


def w_RD(w, look, P, F=0, part=1, **_):
    _yard(w, look, F, part)
    zb = w.bot
    _door(w, P, 12, w.w - 12, zb, min(w.z0 - 16, zb + 168))


def w_LV(w, look, P, F=0, part=1, **_):
    _yard(w, look, F, part)
    zb = w.bot + 24
    zt = min(w.z0 - 16, zb + 128)
    w.rect(12, zt + 4, w.w - 12, zb - 4, shade(P["dark"], 1.0))
    for z in range(zb, zt):
        k = (z - zb) % 8
        for c in range(16, w.w - 16):
            w.at(c, z + 1, shade(P["metal"], (0.5, 0.7, 0.9, 1.05, 1.15, 1.1, 0.9, 0.6)[k]))


def w_RG(w, look, P, F=0, part=1, **_):
    _yard(w, look, F, part)
    zb = w.bot
    zt = min(w.z0 - 24, 288)
    _door(w, P, 24, w.w - 24, zb, zt)
    w.text("NO 1 SIDING", 96, zt + 20, shade(P["plaster"], 1.05))
    for c in range(24, w.w - 24, 96):            # its guides
        w.rect(c - 2, zt, c + 2, zb, shade(P["dark"], 1.2))


def w_WN(w, look, P, **_):
    def f(x, z):
        if x < 6 or x > 57 or z > w.z0 - 6 or z < w.bot + 6:
            return jit(P["wall"] if _lk(look) == 2 else P["conc"], x // 2, z // 2, 83, 0.05)
        if x < 9 or x > 54 or z > w.z0 - 9 or z < w.bot + 9 or x in (31, 32) or (z - w.bot) % 24 < 2:
            return shade(P["metal"], 0.8)
        c = shade(P["lit"], 0.82 + 0.18 * h32(x // 23, (z - w.bot) // 24, 84))
        return c
    w.fill(w.z0, w.bot, f)


def w_GB(w, look, P, z=None, **_):
    top = w.z0 if z is None else z
    w.fill(w.z0, w.bot, lambda x, zz: jit(P["paint"], x // 3, zz // 3, 85, 0.04))
    w.frame(2, top - 2, w.w - 2, w.bot + 2, shade(P["metal"], 1.1), 2)
    cz = top - 34
    for k, cx in enumerate((24, 64, 104)):
        r = 14 if k != 1 else 18
        w.disc(cx, cz, r, (230, 226, 212))
        w.ring(cx, cz, r - 1, r + 1, P["brass"])
        a = h32(k, 1, 86) * 4 - 2
        w.line(cx, cz, cx + (r - 4) * math.sin(a), cz + (r - 4) * math.cos(a), P["dark"])
    for cx in (44, 84):                          # gauge glasses
        w.rect(cx - 3, cz - 20, cx + 3, cz - 70, P["metal"])
        w.rect(cx - 1, cz - 22, cx + 1, cz - 68, shade(P["glass"], 1.6))
        w.rect(cx - 1, cz - 46, cx + 1, cz - 68, (120, 140, 150))
    w.rect(48, cz - 82, 80, cz - 90, shade(P["metal2"], 1.1))


def w_FD(w, look, P, z=None, **_):
    def f(x, zz):
        c = shade(P["metal"], 0.9)
        if x % 64 < 2 or (zz - w.bot) % 32 < 2:
            c = shade(c, 0.7)
        elif (x % 64 in (4, 60) or (zz - w.bot) % 32 in (4, 28)) and x % 8 == 4:
            c = shade(c, 1.3)                    # rivets
        return jit(c, x // 2, zz // 2, 87, 0.05)
    w.fill(w.z0, w.bot, f)


def w_TX(w, look, P, **_):
    top, bot = w.z0, w.bot
    H = top - bot
    im = w.im
    col = P["metal"] if _lk(look) != 1 else P["paint"]
    for r in range(w.H):
        z = top - r
        for c in range(w.w):
            u = c % 64
            chord = z > top - 8 or z <= bot + 8
            post = u < 4
            t = (z - bot - 8) / max(1, H - 16)
            diag = abs(u - (4 + 56 * t)) < 3 or abs(u - (60 - 56 * t)) < 3
            if chord or post or diag:
                k = shade(col, 1.15 if z in (top, bot + 8) else 0.75 if z in (top - 7, bot + 1) else 1.0)
                im.px[r * w.w + c] = [k[0], k[1], k[2], 255]
            else:
                im.px[r * w.w + c] = [0, 0, 0, 0]


def w_SV(w, look, P, **_):
    w_NW(w, look, P)
    for z in range(w.bot + 4, w.z0, 26):
        w.rect(0, z, w.w, z - 3, shade(P["wood"], 1.25))
        c = 2
        while c < w.w - 10:
            bw = 6 + int(h32(c, z, 88) * 16)
            bh = 8 + int(h32(c, z, 89) * 14)
            kind = h32(c, z, 90)
            col = (P["metal2"] if kind < 0.3 else (176, 156, 120) if kind < 0.7 else P["dark"])
            w.rect(c, z + bh, c + bw, z, shade(col, 0.9 + 0.2 * h32(c, z, 91)))
            c += bw + 2 + int(h32(c, z, 92) * 6)


def w_CK(w, look, P, kind="ladder", **_):
    look.WALLS["CH"](w)
    if kind == "ladder":
        for z in range(w.bot + 40, w.z0 - 8):
            w.at(24, z, shade(P["metal"], 0.8))
            w.at(40, z, shade(P["metal"], 0.8))
            if z % 12 == 0:
                w.rect(24, z, 41, z - 1, shade(P["metal"], 1.0))
            if z % 48 == 0 and z > 160:      # its cage's hoops
                w.rect(18, z, 47, z - 1, shade(P["metal"], 0.7))
    else:
        w.rect(14, w.bot + 104, 50, w.bot + 32, shade(P["dark"], 1.0))
        w.rect(16, w.bot + 102, 48, w.bot + 34, shade(P["metal"], 0.75))
        for z in (w.bot + 90, w.bot + 50):
            w.rect(16, z, 48, z - 2, shade(P["metal"], 0.55))
        w.rect(42, w.bot + 72, 46, w.bot + 64, P["brass"])


WALLS = {"YL": w_YL, "BM": w_BM, "PP": w_PP, "LN": w_LN, "LF": w_LF, "NW": w_NW, "PH": w_PH, "TC": w_TC,
         "RA": w_RA, "GA": w_GA, "GT": w_GT, "SI": w_SI, "HT": w_HT, "RD": w_RD, "LV": w_LV, "RG": w_RG,
         "WN": w_WN, "GB": w_GB, "FD": w_FD, "TX": w_TX, "SV": w_SV, "CK": w_CK}
assert set(WALLS) == set(SLOTS)


# =====================================================================================================================
# flats
# =====================================================================================================================
def flat(fn):
    return G.flat(fn)


def f_LC(P):
    def f(x, y):
        if x < 4 or x > 59 or y < 4 or y > 59:
            return shade(P["metal"], 0.9)
        if x % 12 == 0 or y % 12 == 0:
            return shade(P["lit"], 0.82)
        return shade(P["lit"], 1.0 - 0.06 * h32(x // 12, y // 12, 93))
    return flat(f)


def f_BU(P):
    return flat(lambda x, y: jit(P["plaster"], x // 3, y // 3, 94, 0.03))


def f_BD(P):
    def f(x, y):
        c = jit(shade(P["dark"], 1.4), x, y, 95, 0.12)
        if h32(x, y, 96) < 0.08:
            c = shade(P["plaster"], 0.9)
        return c
    return flat(f)


def f_MT(P):
    return flat(lambda x, y: jit((124, 96, 62), x, y // 2, 97, 0.16))


def f_RN(P):
    return flat(lambda x, y: shade(P["dark"], 1.15 if y % 4 == 0 else 1.0))


def f_RM(P):
    return flat(lambda x, y: shade(P["dark"], 1.15 if x % 4 == 0 else 1.0))


def f_RL(P):
    def f(x, y):
        c = jit((84, 78, 70), x // 2, y // 2, 98, 0.12)          # ballast
        if x % 32 < 10 and 4 <= y < 60:
            c = jit(shade(P["wood"], 0.7), x // 2, y, 99, 0.08)   # a sleeper
        if y in (13, 14, 15, 48, 49, 50):
            c = shade(P["metal2"], 1.25 if y in (14, 49) else 0.85)
        return c
    return flat(f)


def f_BF(P):
    return flat(lambda x, y: (232, 230, 222) if ((x + y) // 8) % 2 else (34, 34, 32))


def f_HZ(P):
    return flat(lambda x, y: jit((214, 210, 200) if ((x + y) // 16) % 2 else (40, 40, 38), x, y, 100, 0.06))


def f_DR(P):
    def f(x, y):
        if x % 8 < 3:
            return (24, 24, 22)
        return shade(P["metal"], 0.85 + 0.1 * (x % 8 == 3))
    return flat(f)


def f_AC(P):
    def f(x, y):
        if y % 16 < 3:
            return shade(P["metal"], 0.8)
        return jit((112, 108, 104), x // 2, y // 2, 101, 0.15)
    return flat(f)


def f_QB(P):
    def f(x, y):
        if x % 16 == 0 or y % 16 == 0:
            return (70, 52, 42)
        return jit((112, 70, 52), x // 16, y // 16, 102, 0.08)
    return flat(f)


def f_GU(P):
    def f(x, y):
        if x % 32 < 5:
            return shade(P["metal"], 0.65 if x % 32 in (0, 4) else 0.85)
        return jit(shade(P["metal"], 0.75 + 0.08 * (y % 4 < 2)), x // 4, y, 103, 0.04)
    return flat(f)


def _pipes(P, u, v):
    c0 = P["metal"]
    for k, (a, b) in enumerate(((6, 26), (36, 58))):
        if a <= v < b:
            t = (v - a) / (b - a)
            c = shade(c0, 0.5 + 0.75 * math.sin(math.pi * t))
            return shade(c, 1.25) if u % 64 in (20, 21) else c
    return shade(P["dark"], 0.9)


def f_PX(P):
    return flat(lambda x, y: _pipes(P, x, y))


def f_PY(P):
    return flat(lambda x, y: _pipes(P, y, x))


def f_FU(P):
    def f(x, y):
        c = shade(P["metal"], 0.8)
        if x % 32 < 2 or y % 32 < 2:
            return shade(c, 0.7)
        if x % 32 == 4 and y % 8 == 4:
            return shade(c, 1.3)
        return jit(c, x // 2, y // 2, 104, 0.05)
    return flat(f)


def f_NB(P):
    return flat(lambda x, y: jit(shade(P["wood"], 0.9 + 0.1 * (y % 8 == 0)), x // 8, y, 105, 0.06))


def f_WL(P):
    return flat(lambda x, y: jit(P["conc"], x // 2, y // 2, 106, 0.05))


FLAT = {"LC": f_LC, "BU": f_BU, "BD": f_BD, "MT": f_MT, "RN": f_RN, "RM": f_RM, "RL": f_RL, "BF": f_BF,
        "HZ": f_HZ, "DR": f_DR, "AC": f_AC, "QB": f_QB, "GU": f_GU, "PX": f_PX, "PY": f_PY, "FU": f_FU,
        "NB": f_NB, "WL": f_WL}
assert set(FLAT) == set(FLATS)


# =====================================================================================================================
# sprites (AJ3D)
# =====================================================================================================================
def sprites(out):
    P = PAL[2]
    a = Img(28, 22, (0, 0, 0, 0))                 # A: a floodlight on its bracket, facing out and down
    a.rect(12, 0, 16, 8, P["metal"] + (255,))
    for y in range(6, 20):
        for x in range(2, 26):
            if (x - 14) ** 2 / 144 + (y - 13) ** 2 / 49 <= 1:
                a.set(x, y, shade(P["metal"], 0.8))
    for y in range(9, 18):
        for x in range(5, 23):
            if (x - 14) ** 2 / 81 + (y - 13) ** 2 / 16 <= 1:
                a.set(x, y, (255, 250, 228))
    out["sprites/AJ3DA0.png"] = a.png(grab=(14, 22))
    b = Img(14, 40, (0, 0, 0, 0))                 # B: a lamp hanging on its cord
    b.rect(6, 0, 8, 26, (40, 40, 38, 255))
    for y in range(24, 34):
        h = (y - 24) * 6 // 10 + 1
        b.rect(7 - h, y, 7 + h, y + 1, P["metal"] + (255,))
    b.rect(3, 34, 11, 37, (255, 240, 200, 255))
    out["sprites/AJ3DB0.png"] = b.png(grab=(7, 40))
    c = Img(18, 18, (0, 0, 0, 0))                 # C: a valve wheel on its spindle
    for y in range(18):
        for x in range(18):
            d = math.hypot(x - 8.5, y - 8.5)
            if 6.5 <= d <= 8.5 or (d < 7 and (abs(x - 8.5) < 1 or abs(y - 8.5) < 1)) or d < 2:
                c.set(x, y, (70, 70, 66) if d > 6 else (150, 136, 96))
    out["sprites/AJ3DC0.png"] = c.png(grab=(9, 18))


# part 2's slots (tools/gfx_detail33_p2.py: names ending in 2), joined to these
import gfx_detail33_p2 as _p2                          # noqa: E402
for _d, _e in ((SLOTS, _p2.SLOTS), (FLATS, _p2.FLATS), (WALLS, _p2.WALLS), (FLAT, _p2.FLAT)):
    assert not set(_d) & set(_e), set(_d) & set(_e)
    _d.update(_e)

# part 3's slots (tools/gfx_detail33_p3.py: names ending in 3) and its sprites (W to Z), joined to these
import gfx_detail33_p3 as _p3                          # noqa: E402
for _d, _e in ((SLOTS, _p3.SLOTS), (FLATS, _p3.FLATS), (WALLS, _p3.WALLS), (FLAT, _p3.FLAT)):
    assert not set(_d) & set(_e), set(_d) & set(_e)
    _d.update(_e)
_sprites12 = sprites


def sprites(out):                                      # noqa: F811
    _sprites12(out)
    _p3.sprites(out)
