"""MAP24's look 1, "The Proving House" (machines open and shut the doors and count): art only, the slots of
tools/gfx_look24.py (read its docstring first; this file is the model for looks 2 and 3).

Dove-grey machine enamel, off-white, safety yellow and black, a little signal red, aluminium.
BEFORE (the site): the neighbours in yellow-grey stock brick with bands of steel-framed windows and concrete
lintels; the old building darker brick, its arched windows bricked up; the piers fresh board-marked concrete with
rebar starters at the top and a stencilled number; the brass pier the same with brass on it; the dig in rusty
steel trench sheets with a waling beam; ground of compacted grey hardcore.
THEN: off-white painted brick over a grey gloss dado with a black line (lobby, hall), grey perforated acoustic
panels (the test room), grey riveted steel sheet to 128 (the bays), white engineering tile and red-oxide pipes (the
pump bay), steel racking against the brick (the store); grey flecked lino, white ceiling tile with strip lights,
sealed concrete, red quarry tile, chequer plate. Lettering: black engraved laminate plates, white letters, four
screws.
NOW: the enamel flaked to plaster and brick, the yellow faded, oil stains, the floor paint worn to concrete;
drawn a little lighter than it would be, to read at light 120.
"""
import math
import random

from gfx_look24 import (BEFORE, FRAME_WORD, NOW, THEN, Img, draw_plan, flat, h32, mix, rust_run, shade,
                        sprite_img, text_width, write_lines)
from gfx import text

# --- the palette ------------------------------------------------------------------------------------------------
DOVE = (152, 158, 162)            # machine enamel
DOVE_D = (108, 114, 118)
OFFW = (226, 224, 212)            # off-white paint
BLACK = (30, 30, 32)
YELLOW = (222, 178, 44)           # safety yellow
RED = (196, 44, 34)               # signal red (small)
ALU = (198, 202, 206)
STEEL = (140, 146, 150)
PLASTER = (196, 186, 164)
BRICK = (150, 98, 74)             # common brick (under the paint NOW)
MORTAR = (170, 164, 150)
RUST = (126, 72, 40)
OCHRE = (160, 120, 62)
OIL = (64, 56, 44)
CONC = (184, 182, 174)
STOCK = (188, 174, 136)           # yellow-grey stock brick (the neighbours)
OLDB = (118, 70, 54)              # the old building's darker brick
BRASS = (196, 160, 72)
LAMIN = (34, 34, 36)              # black laminate
WHITE = (236, 236, 230)


def jt(c, x, z, s, a):
    return shade(c, 1 + (h32(x, z, s) - 0.5) * 2 * a)


# --- what forty years do (NOW) ------------------------------------------------------------------------------
def blob(x, z, seed, sx, sz):
    """Smooth value noise 0..1, cells sx by sz: the shape of a patch of damage, not a speckle."""
    gx, gz = x / sx, z / sz
    ix, iz = int(math.floor(gx)), int(math.floor(gz))
    fx, fz = gx - ix, gz - iz
    fx, fz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
    a = h32(ix, iz, seed) * (1 - fx) + h32(ix + 1, iz, seed) * fx
    b = h32(ix, iz + 1, seed) * (1 - fx) + h32(ix + 1, iz + 1, seed) * fx
    return a * (1 - fz) + b * fz


_Q = ((0.05, 0.777), (0.1, 0.726), (0.15, 0.686), (0.2, 0.653), (0.3, 0.596), (0.5, 0.497))   # blob's quantiles


def _cut(a):
    """The blob value above which a share `a` of a wall lies (measured)."""
    for (a1, t1), (a2, t2) in zip(_Q, _Q[1:]):
        if a <= a2:
            return t1 + (t2 - t1) * (max(a, a1) - a1) / (a2 - a1)
    return _Q[-1][1]


def flake(c, x, z, seed, under, amount=0.2, cx=6, cz=5):
    """Paint or enamel flaked off in patches (blobs some 4 cx by 4 cz, a ragged edge) down to `under` (a colour or
    fn(x, z)); `amount` about the share flaked."""
    v = 0.75 * blob(x, z, seed, cx * 4, cz * 4) + 0.25 * blob(x, z, seed + 1, cx, cz)
    t = _cut(amount)
    if v > t:
        u = under(x, z) if callable(under) else jt(under, x, z, seed + 2, 0.05)
        return shade(u, 0.8) if v < t + 0.015 else u        # the shadow at the paint's broken edge
    if v > t - 0.02:
        return shade(c, 1.06)                                  # the paint lifting at the edge
    return c


def aged(c, x, z, seed, dull=0.22, stain=OIL, low=40):
    """NOW: the colour dulled and a little lighter (it is seen at light 120), oil stains from the floor."""
    c = mix(c, (176, 170, 152), dull)
    if z < low and h32(x // 4, 0, seed) < 0.5:
        f = (1 - z / low) * 0.45 * h32(x // 2, z // 6, seed + 1)
        c = mix(c, stain, f)
    return c


def brick_at(x, z, base, mortar, seed, length=32, course=8):
    """Brick in stretcher bond by absolute height and world position."""
    row = (z - 1) // course
    bx = (x + (length // 2 if row % 2 else 0)) % length
    if (z - 1) % course == 0 or bx == 0:
        return jt(mortar, x, z, seed, 0.05)
    return jt(base, (x + (length // 2 if row % 2 else 0)) // length, row, seed, 0.07)


def painted_brick(x, z, seed=1, base=OFFW):
    """Brick under off-white paint: the joints only a shade darker."""
    row = (z - 1) // 8
    bx = (x + (16 if row % 2 else 0)) % 32
    if (z - 1) % 8 == 0 or bx == 0:
        return shade(base, 0.88)
    c = jt(base, x // 3, z // 3, seed, 0.012)
    return shade(c, 1.02) if (z - 1) % 8 == 7 else c


def bare_brick(x, z):
    return brick_at(x, z, BRICK, MORTAR, 11)


def dado(x, z, time, seed, top=48):
    """The grey gloss dado with its black line and a black skirting."""
    if z <= 6:
        c = jt(BLACK, x, z, seed, 0.05)
    elif z <= top:
        c = jt(DOVE, x // 2, z // 2, seed, 0.015)
        if z == top - 1:
            c = shade(c, 1.12)                                  # the gloss's highlight under the line
    else:
        c = BLACK                                               # the line (top..top + 3)
    if time == NOW:
        c = flake(c, x, z, seed + 3, lambda xx, zz: jt(PLASTER, xx, zz, seed + 4, 0.06), 0.22, 5, 4)
        c = aged(c, x, z, seed + 5)
    return c


def enamel_wall(x, z, time, seed):
    """Off-white paint on brick above the dado; NOW flaked to the plaster and the brick, yellowed."""
    c = painted_brick(x, z, seed)
    if time == NOW:
        c = flake(c, x, z, seed + 1, bare_brick, 0.13, 9, 7)
        c = mix(c, (204, 192, 150), 0.18)
        if h32(x // 2, 0, seed + 7) < 0.12:                    # a run from the ceiling
            c = mix(c, (150, 130, 96), 0.25)
    return c


def tray(x, z, time, ztop, seed):
    """A galvanised cable tray from ztop - 12 to ztop, cables above its lip."""
    zb = ztop - 12
    sag = int(3 * math.sin(x / 64 * math.pi)) if time == NOW else 0
    zt, zb = ztop - sag, zb - sag
    if not (zb < z <= zt):
        return None
    k = zt - z
    if k < 4:                                                   # the cables over the lip
        return (40, 40, 42) if (x // 3 + k) % 3 else (96, 98, 100)
    c = shade(ALU, 0.92 if k in (4, 11) else 0.82 + 0.02 * (k % 3))
    if x % 16 == 0:
        c = shade(c, 0.7)
    return mix(c, RUST, 0.45 * h32(x // 3, k, seed)) if time == NOW else c


def conduit(x, z, time, zc, seed):
    if zc - 2 <= z <= zc + 2:
        c = shade(STEEL, 1.15 if z == zc + 1 else 0.8 if z == zc - 2 else 1.0)
        if x % 64 in (20, 21, 22):
            c = shade(STEEL, 0.6)                               # its clips
        return mix(c, RUST, 0.55) if time == NOW else c
    return None


def rivets(w, c1, c2, z, every, col, start=4):
    for c in range(w.w):
        xw = (w.shift + c) % w.period % 64
        if (xw - start) % every == 0 and c1 <= xw < c2:
            w.at(c, z, col)
            w.at(c + 1, z - 1, shade(col, 0.5))


# === the site (BEFORE) ==========================================================================================
def neighbours(w, time):
    """The Institute's buildings round the courtyard: yellow-grey stock brick, two bands of steel-framed windows
    with concrete lintels and sills, a concrete cornice."""
    def fn(x, z):
        if z > 240:
            c = jt((206, 204, 194), x, z, 21, 0.02)
            return shade(c, 0.7) if z in (241, 242) else c       # the cornice and its shadow
        for lo, hi in ((40, 104), (144, 208)):
            xx = x % 64
            if 8 <= xx < 56 and hi < z <= hi + 8:
                return jt((204, 202, 192), x, z, 22, 0.02)       # the lintel
            if 10 <= xx < 54 and lo - 4 < z <= lo:
                return jt((196, 194, 184), x, z, 23, 0.02)       # the sill
            if 12 <= xx < 52 and lo < z <= hi:
                if xx in (12, 13, 50, 51) or xx in (31, 32) or z in (lo + 1, lo + 2, hi, hi - 1) or \
                        z in (lo + 40, lo + 41):
                    return (58, 60, 62)                          # the steel frames
                g = mix((70, 78, 84), (150, 156, 158), max(0, (z - lo) / (hi - lo) - 0.25 * (xx % 20) / 20))
                return g if h32(xx // 19, (z - lo) // 40, 24) < 0.8 else shade(g, 0.7)
        c = brick_at(x, z, STOCK, (170, 164, 146), 25, 32, 8)
        return shade(c, 0.94) if z < 8 else c
    w.fill(w.z0, w.bot, fn)


def old_building(w, time):
    """The old building: darker brick, arched windows bricked up with a paler brick, stone sills."""
    def fn(x, z):
        xx = x % 64
        if z > 248:
            return jt((150, 140, 122), x, z, 31, 0.03)           # its coping
        for lo, hi in ((40, 140), (168, 236)):
            r = 20
            cz = hi - r
            inarch = 12 <= xx < 52 and lo < z <= cz or (z > cz and (xx + 0.5 - 32) ** 2 + (z - cz) ** 2 <= r * r)
            rim = (z > cz and r * r < (xx + 0.5 - 32) ** 2 + (z - cz) ** 2 <= (r + 4) ** 2) or \
                  (xx in (8, 9, 10, 11, 52, 53, 54, 55) and lo < z <= cz)
            if 8 <= xx < 56 and lo - 6 < z <= lo:
                return jt((172, 164, 146), x, z, 32, 0.03)       # the stone sill
            if inarch:
                c = brick_at(x, z, (150, 104, 82), (150, 140, 124), 33, 24, 8)
                return shade(c, 0.9) if xx in (12, 13) else c    # the infill, set back a little
            if rim:
                return brick_at(x, z, shade(OLDB, 0.85), (100, 90, 80), 34, 16, 8)   # the arch's bricks on edge
        return brick_at(x, z, OLDB, (110, 100, 88), 35, 32, 8)
    w.fill(w.z0, w.bot, fn)


def concrete(x, z, seed):
    """Fresh board-marked concrete: boards 8 high, tie holes."""
    c = jt(CONC, x // 6, (z - 1) // 8, seed, 0.035)
    c = jt(c, x, z, seed + 1, 0.02)
    if (z - 1) % 8 == 0:
        c = shade(c, 0.9)
    if (x % 32 in (15, 16)) and (z % 48 in (23, 24)):
        c = (90, 88, 84)                                        # a tie hole
    return c


def pier(w, time, n=None, brass=False):
    """A frame's pier: board-marked concrete, rebar starters out of its top, a stencilled number low on it."""
    def fn(x, z):
        if z > 240:
            if x % 16 in (7, 8):
                return RUST if z < 254 else (98, 56, 30)         # the starters, standing out of the top
            return shade(concrete(x, z, 41), 0.85)
        if brass and (100 < z <= 122 or 228 < z <= 236):
            k = z % 6
            return shade(BRASS, 1.18 if k == 0 else 0.86 if k == 3 else 1.0)
        if brass and x % 64 in (0, 1, 2, 3):
            return shade(BRASS, 1.1 if x % 64 == 1 else 0.85)
        return concrete(x, z, 42)
    w.fill(w.z0, w.bot, fn)
    if n:
        s = str(n)
        for c in range(w.w):
            if (w.shift + c) % 64 == 10:
                w.text(s, c, 34, (44, 44, 46), 2)
                w.rect(c - 2, 36, c + text_width(s, 2) + 2, 35, (44, 44, 46))
                w.rect(c - 2, 22, c + text_width(s, 2) + 2, 21, (44, 44, 46))


def brass_pier(w, time):
    pier(w, time, None, brass=True)


def shoring(w, time):
    """The dig's and the pit's faces: rusty steel trench sheets, a waling beam across them."""
    def fn(x, z):
        if -76 < z <= -60 or -140 < z <= -124:
            k = (z + 200) % 64
            c = shade((92, 74, 60), 1.2 if k in (8, 71) else 0.8 if k in (13, 76) else 1.0)   # the waling
            return jt(c, x // 2, z, 51, 0.04)
        if z > -4:
            return shade((120, 84, 56), 0.75)                     # the sheets' tops
        u = x % 16
        f = 0.78 + 0.34 * (0.5 + 0.5 * math.cos(u / 16 * 2 * math.pi))
        c = shade(mix((134, 86, 52), (110, 96, 84), h32(x // 16, 0, 52)), f)
        if h32(x // 2, z // 9, 53) < 0.12:
            c = mix(c, (160, 100, 50), 0.4)                       # rust streaks
        return c
    w.fill(w.z0, w.bot, fn)


# === the lobby and the test room ===============================================================================
def lobby_wall(w, time):
    seed = 61 if time == THEN else 62
    def fn(x, z):
        if z <= 51:
            return dado(x, z, time, seed)
        if z > 248:
            return jt(OFFW, x, z, seed, 0.01) if time == THEN else jt((200, 194, 174), x, z, seed, 0.03)
        return enamel_wall(x, z, time, seed)
    w.fill(w.z0, w.bot, fn)


def test_wall(w, time):
    """Grey perforated acoustic panels over the dado, a cable tray near the top."""
    seed = 71
    def fn(x, z):
        if z <= 51:
            return dado(x, z, time, seed)
        t = tray(x, z, time, 238, seed)
        if t is not None:
            return t
        if z > 220:
            return painted_brick(x, z, seed) if time == THEN else enamel_wall(x, z, time, seed)
        xx, zz = x % 64, (z - 52) % 56
        if time == NOW and h32(x // 64, (z - 52) // 56, seed + 9) < 0.28:
            if xx in (0, 63) or zz in (0, 55):
                return (70, 66, 60)
            return bare_brick(x, z)                               # a panel gone: the brick behind
        if xx in (0, 63) or zz in (0, 55):
            c = (96, 100, 104)
        else:
            c = jt((170, 174, 176), x // 64, (z - 52) // 56, seed, 0.03)
            if x % 4 == 2 and z % 4 == 2:
                c = shade(c, 0.62)                                # the perforations
        return aged(c, x, z, seed + 2) if time == NOW else c
    w.fill(w.z0, w.bot, fn)


# === the hall and its bays =====================================================================================
def hall_wall(w, time, n=None, post=True, dir=1):
    """Off-white brick over the grey dado, a conduit and a cable tray under the ceiling, a grey steel stanchion
    every 256 (world x 100..112 mod 256) with its number."""
    seed = 81
    P = w.period

    def X(x):
        return x if dir > 0 else (-x - 1) % P
    def fn(x, z):
        if post and n is not None and 100 <= X(x) < 112:
            k = X(x) - 100
            c = shade(DOVE, 0.72 if k in (0, 11) else 0.9 if k in (1, 10) else 1.05)
            if time == NOW:
                c = flake(c, x, z, seed + 5, lambda a, b: jt(RUST, a, b, seed, 0.1), 0.3, 2, 6)
                c = aged(c, x, z, seed)
            return c
        if z <= 51:
            return dado(x, z, time, seed)
        t = tray(x, z, time, 240, seed)
        if t is not None:
            return t
        cd = conduit(x, z, time, 210, seed)
        if cd is not None:
            return cd
        return enamel_wall(x, z, time, seed)
    w.fill(w.z0, w.bot, fn)
    if post and n is not None:
        for c in range(w.w):
            if X((w.shift + c) % P) == 102:
                num = str(n - 2)
                col = YELLOW if time == THEN else mix(YELLOW, (170, 160, 130), 0.6)
                w.rect(c, 168, c + 8, 158, col)
                w.text(num, c + 2, 166, BLACK, 1)


def bay_wall(w, time, F=0, riser=False):
    """Grey riveted steel sheet from the place's floor F to F + 128, brick above; a riser: chequer plate."""
    seed = 91
    if riser:
        def fr(x, z):
            u, v = x % 8, z % 8
            c = shade(STEEL, 0.92)
            if (u, v) in ((1, 2), (2, 3), (3, 4), (5, 6), (6, 5), (7, 4)):
                c = shade(STEEL, 1.2)
            if time == NOW:
                c = mix(c, RUST, 0.25 + 0.4 * h32(x // 3, z // 3, seed))
            return c
        w.fill(w.z0, w.bot, fr)
        return
    def fn(x, z):
        if F < z <= F + 128:
            if z <= F + 4:
                c = shade(DOVE_D, 0.7)                            # the base angle
            elif F + 124 < z:
                c = shade(DOVE, 1.15 if z == F + 128 else 0.8)    # the capping angle
            else:
                xx = x % 64
                c = jt(DOVE, x // 64, (z - F) // 64, seed, 0.03)
                if xx in (0, 63) or (z - F) % 64 in (0, 1):
                    c = shade(c, 0.7)
            if time == NOW:
                c = mix(c, (200, 198, 186), 0.3)                  # NOW a little lighter: it is seen at light 120
                c = flake(c, x, z, seed + 1, lambda a, b: jt(RUST, a, b, seed, 0.12), 0.18, 5, 4)
                c = aged(c, x, z - F, seed + 2)
            return c
        if z <= F:
            return shade(DOVE_D, 0.8)
        return enamel_wall(x, z, time, seed)
    w.fill(w.z0, w.bot, fn)
    for zz in (F + 8, F + 60, F + 68, F + 120):
        rivets(w, 0, 64, zz, 8, shade(DOVE, 1.3) if time == THEN else (150, 120, 96))
    if time == NOW:
        for c in range(w.w):
            if (w.shift + c) % 32 == 6:
                rust_run(w, c, F + 60, 30 * h32(c, F, 3) + 8, RUST, 0.5, 1)


def strong_face(w, time):
    """The strongroom's blank wall seen from the hall: grey riveted plate with stencilled hatching."""
    seed = 101
    def fn(x, z):
        xx, zz = x % 64, z % 64
        c = jt((126, 130, 134), x // 64, z // 64, seed, 0.03)
        if xx in (0, 63) or zz in (0, 1):
            c = shade(c, 0.68)
        if 8 < z <= 32 or 204 < z <= 220:
            c = YELLOW if (x + z) % 16 < 8 else BLACK              # the hatching
            if time == NOW:
                c = mix(c, (150, 140, 118), 0.45)
        if time == NOW:
            c = flake(c, x, z, seed + 1, lambda a, b: jt(RUST, a, b, seed, 0.1), 0.14, 4, 4)
            c = aged(c, x, z, seed + 2)
        return c
    w.fill(w.z0, w.bot, fn)
    for zz in (4, 60, 68, 124, 132, 188, 196, 252):
        rivets(w, 0, 64, zz, 8, (176, 180, 184) if time == THEN else (150, 124, 100))


# === the wet bay ===============================================================================================
TIDE = -24


def wet_wall(w, time):
    """White engineering tile on a dark base course, red-oxide pipes with flanges; NOW rust and ochre below the
    tide line, the pipes rusted through."""
    seed = 111
    def fn(x, z):
        if 36 < z <= 52 or -60 < z <= -50:                        # two pipe runs
            lo, hi = (36, 52) if z > 0 else (-60, -50)
            k = (z - lo) / (hi - lo)
            fl = x % 64 < 5
            c = shade((132, 62, 40), 0.62 + 0.7 * math.sin(k * math.pi) * 0.75)
            if fl:
                c = shade(c, 0.8 if x % 64 in (0, 4) else 1.05)
            if time == NOW:
                c = mix(c, RUST, 0.5)
                if h32(x // 3, lo, seed) < 0.12:
                    return (34, 26, 20)                           # rusted through
            return c
        if z <= -96:
            c = brick_at(x, z, (60, 62, 64), (40, 40, 42), seed, 16, 8)
        else:
            c = brick_at(x, z, WHITE, (178, 180, 176), seed + 1, 16, 8)
            if (z - 1) % 8 == 7:
                c = shade(c, 1.04)
        if time == NOW:
            if z <= TIDE:
                f = 0.35 + 0.4 * h32(x // 5, z // 7, seed + 2)
                c = mix(c, OCHRE if h32(x // 9, z // 11, seed + 3) < 0.5 else RUST, f)
                if TIDE - 2 < z:
                    c = (86, 62, 40)                              # the tide line
            else:
                c = mix(c, (196, 190, 168), 0.25)
                if h32(x // 4, z // 30, seed + 4) < 0.06:
                    c = shade(c, 0.75)
        return c
    w.fill(w.z0, w.bot, fn)


# === the stores ================================================================================================
def store_wall(w, time):
    """Off-white brick with steel racking drawn against it; NOW the racks twisted, and below z 0 the footings
    laid bare: shuttered concrete, rebar showing."""
    seed = 121
    def fn(x, z):
        if z <= 0:
            c = jt((156, 154, 146), x // 5, (z - 1) // 12, seed, 0.04)
            if (z - 1) % 12 == 0:
                c = shade(c, 0.85)
            if z % 32 in (10, 11) or (x % 24 in (5, 6) and h32(x // 24, z // 40, seed) < 0.4):
                c = (112, 66, 40)                                 # rebar laid bare
            return c
        xx = x % 64
        bend = int(6 * math.sin(x / 23.0) * h32(x // 64, 1, seed)) if time == NOW else 0
        for zb in (56, 112, 168):
            zz = zb + (bend if time == NOW else 0)
            if zz < z <= zz + 5:
                c = shade(YELLOW, 1.05 if z == zz + 5 else 0.9) if time == THEN else mix(YELLOW, RUST, 0.55)
                return c
            if zz + 5 < z <= zz + 21 and 14 <= xx < 40 and time == THEN:
                return jt((150, 120, 84), x // 9, zb, seed, 0.06)   # cartons on the beam
        lean = int((z / 40) * h32(x // 64, 2, seed) * 3) if time == NOW else 0
        if (xx - lean) % 64 in (2, 3, 4, 5, 6, 7):
            c = shade(STEEL, 0.85 if (xx - lean) % 64 in (2, 7) else 1.0)
            if (xx - lean) % 64 in (4, 5) and z % 6 == 0:
                c = (60, 62, 64)                                  # its holes
            return mix(c, RUST, 0.5) if time == NOW else c
        return enamel_wall(x, z, time, seed)
    w.fill(w.z0, w.bot, fn)


def shelf_face(w, time):
    def fn(x, z):
        c = jt(DOVE, x // 2, z, 131, 0.02)
        if z > 36:
            c = shade(c, 1.15 if z == 40 else 0.8)
        if x % 32 in range(10, 22) and 22 < z <= 30:
            c = WHITE if x % 32 not in (10, 21) and z not in (23, 30) else (90, 92, 94)    # a label holder
        return c
    w.fill(w.z0, w.bot, fn)


def strong_wall(w, time):
    """The strongroom inside: lighter plate with brackets."""
    seed = 141
    def fn(x, z):
        xx, zz = x % 64, z % 64
        c = jt((182, 186, 186), x // 64, z // 64, seed, 0.025)
        if xx in (0, 63) or zz in (0, 1):
            c = shade(c, 0.72)
        if 116 < z <= 120 or (xx in (30, 31, 32, 33) and 100 < z <= 120):
            c = shade(STEEL, 0.85)                                # a bracket and its shelf's line
        if time == NOW:
            c = flake(c, x, z, seed + 1, lambda a, b: jt(RUST, a, b, seed, 0.1), 0.16, 4, 4)
            c = aged(c, x, z, seed + 2)
        return c
    w.fill(w.z0, w.bot, fn)
    for zz in (4, 60, 68, 124, 132, 188):
        rivets(w, 0, 64, zz, 8, (200, 204, 206) if time == THEN else (156, 128, 104))


def cellar_wall(w, time):
    """The old building's cellar: whitewashed brick, damp at the foot."""
    def fn(x, z):
        c = brick_at(x, z, (222, 220, 208), (196, 194, 182), 151, 24, 8)
        if h32(x // 7, z // 6, 152) < 0.12:
            c = mix(c, BRICK, 0.35)                               # the wash thin over a brick
        if z < -40:
            c = mix(c, (120, 112, 92), 0.4 * (-40 - z) / 24)
        return c
    w.fill(w.z0, w.bot, fn)


WALLS = {"SB": neighbours, "SO": old_building, "SP": pier, "SH": brass_pier, "SD": shoring,
         "LW": lobby_wall, "TW": test_wall, "HW": hall_wall, "BW": bay_wall, "HS": strong_face,
         "WW": wet_wall, "UW": store_wall, "QS": shelf_face, "RW": strong_wall, "CW": cellar_wall}


# === flats =====================================================================================================
def hardcore(time):
    def fn(x, y):
        r = h32(x // 3, y // 3, 201)
        c = jt((140, 138, 132), x, y, 202, 0.12)
        if r < 0.18:
            c = jt((178, 176, 168), x, y, 203, 0.06)
        elif r < 0.26:
            c = (96, 94, 90)
        return c
    return flat(fn)


def lino(time):
    """Grey flecked lino in 32 squares; NOW worn through to the screed."""
    def fn(x, y):
        c = jt((150, 152, 150), x // 2, y // 2, 211, 0.025)
        r = h32(x, y, 212)
        if r < 0.05:
            c = (220, 220, 214)
        elif r < 0.1:
            c = (70, 72, 74)
        if x % 32 == 0 or y % 32 == 0:
            c = shade(c, 0.82)
        if time == NOW:
            if tile_blob(x, y, 213, 16) > 0.62:
                c = jt((168, 160, 140), x, y, 214, 0.06)            # worn through to the screed
            c = mix(c, (176, 168, 146), 0.2)
            v = tile_blob(x, y, 215, 12)
            if v > 0.7:
                c = mix(c, OIL, min(0.5, (v - 0.7) * 4))              # a stain
        return c
    return flat(fn)


def tile_blob(x, y, seed, cell):
    """Smooth noise that tiles over a 64 flat (cell divides 64)."""
    n = 64 // cell
    gx, gy = x / cell, y / cell
    ix, iy = int(gx), int(gy)
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    g = lambda i, j: h32(i % n, j % n, seed)
    a = g(ix, iy) * (1 - fx) + g(ix + 1, iy) * fx
    b = g(ix, iy + 1) * (1 - fx) + g(ix + 1, iy + 1) * fx
    return a * (1 - fy) + b * fy


def ceiling_tiles(time, seed=221):
    """White ceiling tile (16 squares) with a strip light; NOW tiles gone to the dark, the strip dead."""
    def fn(x, y):
        if 28 <= x < 36 and 4 <= y < 60:
            if time == NOW:
                return (80, 80, 76)
            return (252, 252, 240) if 29 <= x < 35 else (160, 160, 156)
        if x % 16 == 0 or y % 16 == 0:
            return (156, 158, 156)
        c = jt((228, 228, 224), x, y, seed, 0.015)
        if (x * 3 + y * 7) % 13 == 0:
            c = shade(c, 0.88)
        if time == NOW:
            if h32(x // 16, y // 16, seed + 1) < 0.22:
                return jt((44, 42, 40), x, y, seed + 2, 0.1)
            c = mix(c, (150, 130, 96), 0.3 * h32(x // 6, y // 6, seed + 3))
        return c
    return flat(fn)


def sealed_concrete(time, seed=231):
    """Sealed concrete with joints every 64 (the grid's), a grey sheen; NOW the seal gone, stains."""
    def fn(x, y):
        c = jt((158, 160, 158), x // 3, y // 3, seed, 0.03)
        c = jt(c, x, y, seed + 1, 0.02)
        if x % 64 in (0, 63) or y % 64 in (0, 63):
            c = shade(c, 0.72)
        if time == NOW:
            c = mix(c, (170, 162, 142), 0.25)
            v = tile_blob(x, y, seed + 2, 16)
            if v > 0.66:
                c = mix(c, OIL, min(0.45, (v - 0.66) * 3))            # stains
        return c
    return flat(fn)


def quarry_tile(time):
    """Red quarry tile (16 squares) with a drain channel along x; NOW stained ochre, the grating rusted."""
    def fn(x, y):
        if 28 <= y < 36:
            if y in (28, 35):
                return (70, 70, 70)
            c = (50, 50, 52) if x % 4 < 2 else (130, 134, 136)
            return mix(c, RUST, 0.6) if time == NOW else c
        if x % 16 == 0 or y % 16 == 0:
            c = (110, 96, 84)
        else:
            c = jt((152, 76, 56), x // 16, y // 16, 241, 0.06)
            c = jt(c, x, y, 242, 0.03)
        if time == NOW:
            c = mix(c, OCHRE, 0.35 + 0.3 * h32(x // 7, y // 7, 243))
        return c
    return flat(fn)


def soffit(time, seed=251, lamp=False):
    """A concrete soffit (board marks along x); a strip light across it."""
    def fn(x, y):
        if lamp and 28 <= y < 36 and 4 <= x < 60:
            if time == NOW:
                return (70, 70, 68)
            return (250, 250, 236) if 29 <= y < 35 else (150, 150, 146)
        c = jt((176, 174, 166), x, y // 8, seed, 0.035)
        if y % 8 == 0:
            c = shade(c, 0.9)
        if time == NOW:
            c = mix(c, (110, 100, 80), 0.3 * h32(x // 6, y // 6, seed + 1))
        return c
    return flat(fn)


def shelf_top(time):
    def fn(x, y):
        c = jt(DOVE, x, y // 4, 261, 0.02)
        return shade(c, 0.8) if y % 32 in (0, 31) else c
    return flat(fn)


def chequer(time):
    """Steel chequer plate (the strongroom's floor)."""
    def fn(x, y):
        u, v = x % 12, y % 12
        c = shade(STEEL, 0.85)
        if (u, v) in ((2, 2), (3, 3), (4, 4), (8, 9), (9, 8), (10, 7)):
            c = shade(STEEL, 1.25)
        if x % 64 == 0 or y % 64 == 0:
            c = shade(c, 0.6)
        if time == NOW:
            c = mix(c, RUST, 0.3 + 0.35 * h32(x // 5, y // 5, 271))
        return c
    return flat(fn)


def cellar_floor(time):
    def fn(x, y):
        c = jt((132, 126, 112), x, y, 281, 0.1)
        if (y // 16) % 2 == 0 and x % 32 == 0 or y % 16 == 0:
            c = shade(c, 0.8)                                     # old brick paviors
        return c
    return flat(fn)


FLATS = {"SG": hardcore, "LF": lino, "LC": ceiling_tiles, "HF": sealed_concrete,
         "HC": lambda t: ceiling_tiles(t, 291), "WF": quarry_tile, "WC": lambda t: soffit(t, 301),
         "UF": lambda t: cellar_floor(t) if t == BEFORE else sealed_concrete(t, 311),
         "UC": lambda t: soffit(t, 321, lamp=t != BEFORE), "QT": shelf_top, "RF": chequer}


# === pictures: black engraved laminate, white letters, four screws ==============================================
def plate_img(wd, ht, lines, scales, time, seed, gap=3, ground=LAMIN, ink=WHITE, screws=True):
    """A laminate plate as an image (RGBA): its ground, a bevel, the lines centred, four screws."""
    im = Img(wd, ht, ground + (255,))
    im.frame(0, 0, wd, ht, shade(ground, 1.6), 1)
    if time == NOW:
        ink = (150, 148, 140)
    hh = sum(5 * s for s in scales) + gap * (len(lines) - 1)
    y = (ht - hh) // 2
    for s, sc in zip(lines, scales):
        text(im, s, (wd - text_width(s, sc)) // 2, y, ink, sc)
        y += 5 * sc + gap
    if screws:
        for sx, sy in ((2, 2), (wd - 3, 2), (2, ht - 3), (wd - 3, ht - 3)):
            im.set(sx, sy, (170, 172, 176))
    if time == NOW:
        r = random.Random(seed)
        for _ in range(max(2, wd * ht // 500)):
            x, y = r.randrange(wd), r.randrange(ht)
            im.disc(x, y, r.uniform(0.6, 1.6), (120, 112, 100, 255))      # chips to the core
        x = r.randrange(wd // 4, 3 * wd // 4)
        for y in range(ht):                                                 # a crack
            x += r.choice((-1, 0, 0, 1))
            im.set(x, y, (12, 12, 12))
    return im


def paste(w, im, c1, ztop, ang=0.0, pivot=None):
    """An image onto the wall, its top-left at column c1, height ztop; turned by `ang` (radians, clockwise as
    seen) about `pivot` (image coordinates), for a plate hanging by one screw."""
    if not ang:
        w.paste(im, c1, ztop)
        return
    px, py = pivot or (im.w / 2, 0)
    ca, sa = math.cos(ang), math.sin(ang)
    R = int(math.hypot(im.w, im.h)) + 2
    for dy in range(-R, R):
        for dx in range(-R, R):
            ix = ca * dx + sa * dy + px                 # the wall pixel (c1 + px + dx, row of ztop - py - dy) back
            iy = -sa * dx + ca * dy + py
            if 0 <= ix < im.w and 0 <= iy < im.h:
                p = im.px[int(iy) * im.w + int(ix)]
                if p[3]:
                    w.at(int(c1 + px + dx), int(ztop - py - dy), p[:3])


def shadow(w, c1, ztop, c2, zbot, a=0.35):
    w.rect(c1 + 1, ztop - 1, c2 + 1, zbot - 1, (20, 20, 20), a)


def p_letter(w, spec, time):
    letter, z = spec["letter"], spec.get("z", 96)
    cx = w.w // 2
    if time == BEFORE:                                         # stencilled black in a yellow square on the concrete
        c1, c2, zt, zb = cx - 22, cx + 22, z + 56, z + 12
        for c in range(c1, c2):
            for zz in range(zb + 1, zt + 1):
                if h32(c, zz, 501) > 0.04:                     # sprayed: a few specks missed
                    w.at(c, zz, YELLOW)
        lw = text_width(letter, 5)
        w.text(letter, cx - lw // 2, zt - 5, BLACK, 5)
        for c in range(cx - lw // 2, cx + lw // 2 + 1):        # the stencil's bridges
            w.at(c, zt - 17, YELLOW)
            w.at(c, zt - 18, YELLOW)
        w.centre(FRAME_WORD, cx, zt - 35, BLACK, 1)
        return
    im = plate_img(44, 46, (letter, FRAME_WORD), (5, 1), time, 502 + ord(letter), gap=5)
    if time == THEN:
        shadow(w, cx - 22, z + 58, cx + 22, z + 12)
        paste(w, im, cx - 22, z + 58)
    else:                                                      # cracked and hanging by a screw
        paste(w, im, cx - 22, z + 58, ang=0.32 if ord(letter) % 2 else -0.28,
              pivot=(2, 2) if ord(letter) % 2 else (41, 2))


def p_notice(w, spec, time):
    z, lines = spec.get("z", 96), list(spec["lines"])
    cx = w.w // 2
    if time == NOW:                                            # letters missing
        lines = ["ON TE T.", "D  NOT", "REM VE."]
    im = plate_img(58, 54, lines, (1, 1, 1), time, 511, gap=8)
    for x in range(8, 50):                                     # the red rule under ON TEST.
        im.set(x, 20, RED if time == THEN else (130, 80, 70))
        im.set(x, 21, RED if time == THEN else (130, 80, 70))
    im.rect(3, 3, 10, 10, WHITE if time == THEN else (150, 148, 140))     # the small A in its corner
    text(im, spec.get("letter", "A"), 4, 4, LAMIN, 1)
    if time == THEN:
        shadow(w, cx - 29, z + 62, cx + 29, z + 8)
        paste(w, im, cx - 29, z + 62)
    else:
        paste(w, im, cx - 29, z + 60, ang=0.12, pivot=(2, 2))


def counter(w, c1, ztop, digits, time):
    """A mechanical drum counter's window: white drums, black digits."""
    n = len(digits)
    w.rect(c1, ztop, c1 + n * 8 + 2, ztop - 11, (20, 20, 20))
    for k, d in enumerate(digits):
        x = c1 + 1 + k * 8
        if d == " ":
            continue
        drum = (232, 230, 220) if time == THEN else (170, 162, 140)
        w.rect(x, ztop - 1, x + 7, ztop - 10, drum)
        w.rect(x, ztop - 1, x + 7, ztop - 2, shade(drum, 0.75))
        w.rect(x, ztop - 9, x + 7, ztop - 10, shade(drum, 0.75))
        w.text(d, x + 1, ztop - 3, (20, 20, 20), 1)


def hammertone(w, c1, ztop, c2, zbot, time, seed):
    for c in range(c1, c2):
        for z in range(zbot + 1, ztop + 1):
            col = shade((116, 120, 122), 0.9 + 0.2 * h32(c // 2, z // 2, seed))
            if time == NOW:
                col = mix(col, RUST, 0.4 * h32(c // 3, z // 3, seed + 1))
            w.at(c, z, col)
    w.frame(c1, ztop, c2, zbot, (70, 72, 74), 1)


def p_record(w, spec, time):
    """A drum counter in a grey hammertone box with a red lamp; NOW stopped, the lamp dead, the glass cracked."""
    lines = spec["lines"]
    cx = w.w // 2
    c1, c2, zt, zb = cx - 38, cx + 38, 156, 92
    shadow(w, c1, zt, c2, zb)
    hammertone(w, c1, zt, c2, zb, time, 521)
    lab = plate_img(64, 11, (lines[0],), (1,), time, 522, screws=False)
    paste(w, lab, cx - 32, zt - 3)
    w.centre(lines[1], cx, zt - 18, WHITE if time == THEN else (170, 166, 150), 1)
    count = lines[2] if time == THEN else "9 131"
    counter(w, cx - (len(count) * 8 + 2) // 2, zt - 28, count, time)
    lamp = RED if time == THEN else (70, 44, 40)
    w.disc(c2 - 7, zb + 8, 3.2, (40, 40, 40))
    w.disc(c2 - 7, zb + 8, 2.4, lamp)
    if time == THEN:
        w.at(c2 - 8, zb + 9, (255, 190, 170))
    w.rect(c1 + 6, zb + 12, c1 + 26, zb + 5, (40, 40, 40))     # a cable gland, the reset key
    w.disc(c1 + 16, zb + 8, 2, (150, 152, 154))
    if time == NOW:
        r = random.Random(523)
        x = cx - 10
        for z in range(zt - 18, zt - 42, -1):
            x += r.choice((-1, 0, 1))
            w.at(x, z, (230, 230, 230))
        rust_run(w, c1 + 3, zb, 20, RUST, 0.5, 1)


def p_plan(w, spec, time):
    plan, title = spec["plan"], spec["title"]
    if time == BEFORE:                                         # a contractor's board, white, on the old building
        c1, c2, zt, zb = 2, w.w - 2, 204, 60
        shadow(w, c1, zt, c2, zb, 0.4)
        w.rect(c1, zt, c2, zb, (238, 238, 232))
        w.frame(c1, zt, c2, zb, (60, 60, 62), 1)
        w.rect(c1 + 1, zt - 1, c2 - 1, zt - 24, RED)
        write_lines(w, title[:2], w.w // 2, zt - 5, WHITE, (1, 1), 3)
        draw_plan(w, plan, c1 + 8, zt - 30, c2 - 8, zb + 16, BLACK, faint=(110, 110, 112), letters=WHITE)
        w.centre(title[2], w.w // 2, zb + 10, RED, 1)
        for c in (c1 + 12, c2 - 13):                           # its bolts
            w.disc(c, zt - 27, 1.2, (100, 100, 100))
        return
    c1, c2, zt, zb = 3, w.w - 3, 214, 108                      # a dyeline print in an aluminium frame
    paper = (236, 234, 222) if time == THEN else (208, 198, 160)
    ink = (64, 62, 128) if time == THEN else (110, 104, 130)
    shadow(w, c1, zt, c2, zb)
    w.rect(c1, zt, c2, zb, ALU if time == THEN else (150, 150, 146))
    w.rect(c1 + 3, zt - 3, c2 - 3, zb + 3, paper)
    w.centre(title[0], w.w // 2, zt - 7, ink, 1)
    w.rect(c1 + 8, zt - 14, c2 - 8, zt - 15, ink)
    draw_plan(w, plan, c1 + 7, zt - 18, c2 - 7, zb + 6, ink, faint=mix(ink, paper, 0.45), letters=paper)
    if time == NOW:
        for c in range(c2 - 30, c2 - 3):                       # a corner torn away
            for z in range(zb + 3, zb + 3 + (c - (c2 - 30)) // 2):
                w.at(c, z, (92, 90, 84))
        r = random.Random(531)
        c = c1 + 30
        for z in range(zt - 3, zb + 3, -1):                    # the glass cracked
            c += r.choice((-1, 0, 1, 1))
            w.at(c, z, (250, 250, 250))


def p_name(w, spec, time):
    im = plate_img(w.w - 8, 30, spec["lines"], (1, 1), time, 541, gap=6)
    shadow(w, 4, 190, w.w - 4, 160)
    paste(w, im, 4, 190, ang=0 if time == THEN else 0.05, pivot=(2, 2))


def p_sign(w, spec, time):
    s = spec["lines"][0]
    sc = 2 if text_width(s, 2) + 10 <= w.w else 1
    wd = min(w.w - 2, text_width(s, sc) + 12)
    ht = 5 * sc + 10
    z = spec.get("z", 0)
    ztop = z + (78 if z > 100 else 170)
    if z >= 150:                                               # on an upper over a way: low on it
        ztop = z + 6 + ht + 26
    im = plate_img(wd, ht, (s,), (sc,), time, 551 + len(s))
    c1 = (w.w - wd) // 2
    shadow(w, c1, ztop, c1 + wd, ztop - ht)
    paste(w, im, c1, ztop)


def p_pump(w, spec, time):
    """A gauge panel, its foot near the bay's floor: three gauges, KEEP DRY."""
    F = spec.get("z", -120)
    c1, c2, zt, zb = 12, w.w - 12, F + 84, F + 10
    shadow(w, c1, zt, c2, zb)
    box = DOVE if time == THEN else mix(OCHRE, RUST, 0.4)
    w.rect(c1, zt, c2, zb, box)
    w.frame(c1, zt, c2, zb, shade(box, 0.6), 1)
    for k in range(3):
        gx, gz = c1 + 18 + k * 34, zt - 22
        w.disc(gx, gz, 11, (40, 40, 40))
        w.disc(gx, gz, 9.5, WHITE if time == THEN else (150, 134, 100))
        for a in range(0, 270, 30):
            t = math.radians(225 - a)
            w.at(int(gx + 8 * math.cos(t)), int(gz + 8 * math.sin(t)), (40, 40, 40))
        ang = math.radians(225 - (60 + 70 * k) if time == THEN else 250)
        w.line(gx, gz, gx + 7 * math.cos(ang), gz + 7 * math.sin(ang), RED if time == THEN else (60, 40, 30))
        w.rect(gx - 1, zt - 34, gx + 2, zb, (90, 92, 94) if time == THEN else RUST)      # its pipe down
    im = plate_img(70, 14, spec["lines"], (1,), time, 561)
    paste(w, im, w.w // 2 - 35, zb + 22)
    if time == NOW:
        rust_run(w, c1 + 4, zb, 8, RUST, 0.6, 2)


def arrow(w, cx, zmid, d, col, size=4):
    for i in range(size):
        w.rect(cx + d * i, zmid + size - 1 - i, cx + d * i + 1, zmid - size + 1 + i, col)
    w.rect(min(cx, cx - d * size * 2), zmid + 1, max(cx, cx - d * size * 2) + 1, zmid - 1, col)


def p_valve(w, spec, time):
    F = spec.get("z", 128)
    im = plate_img(54, 26, spec["lines"], (1, 1), time, 571, gap=4)
    zt = F + 92
    shadow(w, 5, zt, 59, zt - 26)
    paste(w, im, 5, zt)
    w.rect(10, zt - 30, 54, zt - 42, YELLOW if time == THEN else mix(YELLOW, (150, 140, 120), 0.6))
    arrow(w, 16, zt - 36, -1, BLACK, 5)                         # to the lever, on the viewer's left


def p_hoist(w, spec, time):
    F = spec.get("z", 80)
    zt, ht = F + 96, 40
    c1, c2 = 4, w.w - 4
    shadow(w, c1, zt, c2, zt - ht)
    for c in range(c1, c2):                                     # a hazard border, black and yellow
        for z in range(zt - ht + 1, zt + 1):
            w.at(c, z, YELLOW if (c + z) // 4 % 2 else BLACK)
    if time == NOW:
        w.rect(c1, zt, c2, zt - ht, (150, 144, 128), 0.5)
    im = plate_img(c2 - c1 - 8, ht - 8, spec["lines"], (2, 1), time, 581, gap=4)
    paste(w, im, c1 + 4, zt - 4)


def p_chart(w, spec, time):
    """A wear curve on squared paper, clipped to a board (n 1: wear; 2: cycles a day); NOW torn, faded."""
    n = spec.get("n", 1)
    c1, c2, zt, zb = 8, w.w - 8, 196, 108
    paper = (240, 240, 232) if time == THEN else (206, 196, 158)
    grid = (190, 206, 200) if time == THEN else (176, 170, 140)
    ink = BLACK if time == THEN else (90, 84, 70)
    keep = zb if time == THEN else zb + 36                      # NOW the lower part torn away
    shadow(w, c1, zt, c2, keep)
    w.rect(c1 - 2, zt + 4, c2 + 2, zt - 4, (120, 96, 66) if time == THEN else (90, 76, 60))   # the board's rail
    for c in range(c1, c2):
        bottom = keep + (int(6 * h32(c // 3, 1, 591)) if time == NOW else 0)
        for z in range(bottom + 1, zt + 1):
            col = paper
            if (c - c1) % 8 == 0 or (zt - z) % 8 == 0:
                col = grid
            w.at(c, z, col)
    w.centre("WEAR" if n == 1 else "CYCLES A DAY", (c1 + c2) // 2, zt - 4, ink, 1)
    ox, oz = c1 + 8, zb + 10
    w.rect(ox, zt - 14, ox + 1, max(oz, keep), ink)             # the axes
    if time == THEN:
        w.rect(ox, oz + 1, c2 - 6, oz, ink)
    pts = []
    for k in range(c2 - 6 - ox):
        if n == 1:
            v = 60 * (1 - math.exp(-k / 40.0)) + 4 * math.sin(k / 5.0)
        else:
            v = 30 + 25 * (k // 12 % 3 == 1) + 12 * (k // 12 % 4 == 2)
        pts.append((ox + 1 + k, oz + 2 + int(v)))
    for (a, za), (b, zb2) in zip(pts, pts[1:]):
        if n == 2 and (a - ox) % 12 > 8:
            continue
        if za <= keep and time == NOW:
            continue
        if n == 1:
            w.line(a, za, b, zb2, RED if time == THEN else (140, 90, 80))
        else:
            w.rect(a, za, a + 1, oz + 1, ink)
    for c in (c1 + 10, c2 - 11):
        w.rect(c, zt + 5, c + 4, zt - 2, (170, 172, 176))       # the clips


PICTURES = {"letter": p_letter, "notice": p_notice, "record": p_record, "plan": p_plan, "name": p_name,
            "sign": p_sign, "pump": p_pump, "valve": p_valve, "hoist": p_hoist, "chart": p_chart}


# === sprites ======================================================================================================
def line(im, x1, y1, x2, y2, col, t=1):
    n = int(max(abs(x2 - x1), abs(y2 - y1)) * 2) + 1
    for i in range(n + 1):
        x = x1 + (x2 - x1) * i / n
        y = y1 + (y2 - y1) * i / n
        for d in range(t):
            im.set(int(round(x)) + d, int(round(y)), col)


def s_watcher(time):
    """BEFORE a surveyor's level on a wooden tripod; THEN a rig on a tripod (a grey box with a counter, a push
    arm, a lamp); NOW toppled and rusted."""
    if time == NOW:
        im = sprite_img(56, 30)
        leg = (96, 70, 50)
        for y0 in (20, 24, 27):
            line(im, 22, y0, 54, y0 + 1, leg, 2)
        box = mix((116, 120, 122), RUST, 0.55)
        im.rect(4, 8, 28, 28, box)
        im.rect(4, 8, 28, 10, shade(box, 1.2))
        im.rect(8, 14, 22, 20, (30, 28, 26))
        im.rect(10, 15, 20, 19, (120, 110, 90))
        line(im, 28, 12, 44, 4, mix(STEEL, RUST, 0.6), 2)       # the arm, bent up
        im.disc(5, 24, 2.5, (60, 40, 36))
        return im, (28, 29)
    im = sprite_img(44, 74)
    if time == BEFORE:
        wood = (164, 120, 66)
        for x2 in (5, 22, 39):
            line(im, 22, 30, x2, 73, wood, 2)
        im.rect(14, 26, 30, 31, shade(wood, 0.8))
        im.rect(10, 16, 34, 24, (214, 182, 60))                 # the level, yellow
        im.rect(6, 17, 10, 23, (40, 40, 40))                    # its lenses
        im.rect(34, 18, 37, 22, (40, 40, 40))
        im.rect(18, 12, 26, 16, (180, 150, 50))
        line(im, 22, 31, 22, 58, (220, 220, 220))               # the plumb line
        im.rect(21, 58, 24, 62, (150, 140, 110))
        return im, (22, 73)
    legs = (120, 124, 128)
    for x2 in (5, 22, 39):
        line(im, 22, 34, x2, 73, legs, 2)
    im.rect(6, 6, 38, 34, (118, 122, 124))                      # the box, hammertone grey
    im.frame(6, 6, 38, 34, (70, 72, 74), 1)
    im.rect(10, 12, 34, 20, (20, 20, 20))                       # its counter
    for k in range(4):
        im.rect(11 + k * 6, 13, 16 + k * 6, 19, (230, 228, 220))
        text(im, "3652"[k], 11 + k * 6, 14, (20, 20, 20), 1)
    im.disc(32, 27, 3, (40, 40, 40))
    im.disc(32, 27, 2.2, RED)                                   # its lamp
    im.rect(0, 24, 8, 27, STEEL)                                # the push arm, its rubber pad
    im.rect(0, 22, 3, 29, (30, 30, 30))
    return im, (22, 73)


def sack(im, x, y, w, h, col):
    im.rect(x + 1, y, x + w - 1, y + h, col)
    im.rect(x, y + 1, x + w, y + h - 1, col)
    im.rect(x + 2, y + 1, x + w - 2, y + 2, shade(col, 1.1))
    im.rect(x + 1, y + h - 2, x + w - 1, y + h - 1, shade(col, 0.75))


def s_heap(time):
    im = sprite_img(52, 42)
    if time == BEFORE:                                          # cement bags, a bundle of rebar
        for k, (x, y) in enumerate(((2, 30), (16, 30), (30, 30), (9, 20), (23, 20), (16, 10))):
            sack(im, x, y, 16, 11, (206, 202, 190) if k % 2 else (196, 194, 184))
            im.rect(x + 4, y + 4, x + 12, y + 7, (180, 60, 40) if k % 3 == 0 else (90, 90, 96))
        for k in range(6):
            line(im, 30, 40 - k, 51, 18 - k, RUST if k % 2 else shade(RUST, 1.2), 1)
        im.rect(38, 26, 41, 34, (60, 60, 60))                   # its tie wire
        return im, (26, 41)
    if time == THEN:                                            # drums and boxes of spares
        for x in (2, 18):
            im.rect(x, 12, x + 15, 42, (118, 124, 128))
            for y in (12, 22, 32):
                im.rect(x, y, x + 15, y + 2, (90, 94, 98))
            im.rect(x + 2, 14, x + 4, 40, (150, 156, 160))
        im.rect(34, 22, 52, 42, (150, 122, 84))
        im.rect(36, 10, 50, 22, (160, 132, 92))
        text(im, "S", 41, 30, (40, 40, 40), 1)
        im.rect(34, 22, 52, 23, (110, 90, 60))
        return im, (26, 41)
    r = random.Random(601)                                      # dull grey-brown rubble with a twisted bar
    dull = ((96, 88, 76), (84, 78, 68), (110, 100, 86), (104, 80, 64), (72, 66, 58), (120, 112, 98))
    for _ in range(90):
        x, y = r.uniform(4, 48), r.uniform(16, 40)
        if (x - 26) ** 2 / 500 + (y - 42) ** 2 / 500 > 1:
            continue
        col = r.choice(dull)
        im.disc(x, y, r.uniform(1.5, 3.5), col)
        im.set(int(x - 1), int(y - 1), shade(col, 1.15))       # its lit edge, a little
    for k in range(32):                                         # the bar, rusty, two wide
        x = 10 + k
        y = 24 - 10 * math.sin(k / 6.0)
        im.set(int(x), int(y), shade(RUST, 1.1))
        im.set(int(x), int(y) + 1, RUST)
        im.set(int(x), int(y) + 2, shade(RUST, 0.7))
    return im, (26, 41)


def s_barrow(time):
    if time == BEFORE:                                          # a steel wheelbarrow of concrete
        im = sprite_img(52, 40)
        tray_c = (96, 100, 104)
        for y in range(10, 28):
            x1, x2 = 6 + (y - 10) // 2, 40 - (y - 10) // 3
            im.rect(x1, y, x2, y + 1, shade(tray_c, 0.9 + 0.2 * (y == 10)))
        for y in range(4, 11):
            x1, x2 = 10 + (10 - y), 36 - (10 - y) // 2
            im.rect(x1, y, x2, y + 1, jt((150, 150, 144), y, 0, 611, 0.05))      # wet concrete heaped
        im.disc(14, 32, 7, (30, 30, 30))
        im.disc(14, 32, 3, (140, 140, 140))
        line(im, 34, 24, 51, 14, (120, 90, 60), 2)              # a handle
        im.rect(36, 27, 39, 39, (80, 80, 80))                   # its leg
        return im, (26, 39)
    im = sprite_img(52, 50)
    frame_c = (118, 122, 126) if time == THEN else mix((118, 122, 126), RUST, 0.6)
    if time == THEN:                                            # an instrument trolley with a chart recorder
        im.rect(4, 26, 48, 29, frame_c)
        im.rect(4, 42, 48, 44, frame_c)
        for x in (4, 45):
            im.rect(x, 18, x + 3, 46, frame_c)
        for x in (6, 44):
            im.disc(x, 47, 2.5, (30, 30, 30))
        im.rect(8, 6, 44, 26, (110, 114, 116))                  # the recorder
        im.rect(11, 9, 41, 22, (236, 234, 224))                 # its paper
        for x in range(11, 41):
            y = 15 + int(4 * math.sin(x / 3.0))
            im.set(x, y, RED)
        im.rect(11, 9, 41, 10, (60, 60, 60))
        im.rect(12, 32, 40, 40, (90, 94, 96))                   # a box of spares under it
        return im, (26, 49)
    im = sprite_img(56, 34)                                     # NOW: the trolley on its side
    im.rect(2, 20, 54, 23, frame_c)
    im.rect(2, 4, 5, 33, frame_c)
    im.rect(46, 4, 49, 33, frame_c)
    im.rect(10, 8, 34, 30, mix((110, 114, 116), RUST, 0.5))
    im.rect(13, 11, 31, 26, (150, 140, 110))
    im.disc(3, 3, 2.5, (40, 36, 34))
    im.disc(48, 3, 2.5, (40, 36, 34))
    return im, (28, 33)


SPRITES = {"watcher": s_watcher, "heap": s_heap, "barrow": s_barrow}
