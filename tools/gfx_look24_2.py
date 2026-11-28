"""MAP24's look 2, "The Long Watch" (years: nobody touches the doors; clerks watch them and write down that nothing
has changed): art only, the slots of tools/gfx_look24.py (read its docstring first; gfx_look24_1.py is the model).

A registry, a reading room, a long experiment kept by bookkeepers. Dark oak, cream distemper, brass, oxblood, black
iron, red brick: warm, hand-made, quiet.
BEFORE (the site): the neighbours in red brick, English bond, with white sash windows, stone sills, a stone band and
a cornice; the old building the same brick soot-darkened, with blind arches, stone imposts and keystones; the piers
new red brick in pale fresh mortar, a slate damp course, toothed at the top; the brass pier with a stone cap and
brass bands; the dig shored with upright poling boards, walings and strut ends; ground of trodden clay and straw.
THEN: the lobby a raised-and-fielded oak dado under cream distemper, a picture rail and a plain frieze; the test
room oak panelled to the ceiling with glazed cases of ledgers; the hall a brown glazed-brick dado, a stencilled
oxblood band, cream above, a plaster pilaster where look 1 has a stanchion (a brass bay number on it); the bays the
same under cream-painted brick with an oxblood cast-iron column; oak risers with brass nosings; the strongroom
rusticated stone with iron studs outside, oxblood plate and deed boxes inside; the pump bay brown salt-glazed brick
and brass pipes; the store limewashed brick with oak shelving and ledger boxes. Herringbone parquet, a moulded
plaster ceiling, red and black quarry tile, beams, paviours, boards and joists. Lettering: brass plates engraved
black on dark wood backs; the record a ledger page under glass in an oak frame.
NOW: panelling split and panels gone to the brick, distemper off in sheets, parquet blocks lifted and gone, brass
dull, the boxes rotten, the store's shelves down; damage in a few irregular patches per 128; drawn lighter than it
would be, to read at light 120.
"""
import math
import random

from gfx_look24 import (BEFORE, FRAME_WORD, NOW, THEN, Img, draw_plan, flat, h32, mix, shade, sprite_img,
                        text_width)
from gfx import text

# --- the palette ------------------------------------------------------------------------------------------------
OAK = (108, 70, 40)              # dark oak
OAK_L = (140, 96, 56)
OAK_D = (64, 40, 24)
OAK_N = (152, 130, 102)          # oak forty years on: greyed, and lighter to read at 120
CREAM = (230, 218, 184)          # distemper
CREAM_N = (208, 198, 168)
PLASTER = (186, 176, 152)
BRASS = (204, 166, 84)
BRASS_HI = (242, 218, 146)
BRASS_D = (136, 102, 46)
BRASS_N = (156, 136, 96)         # dull
OXB = (108, 46, 38)              # oxblood (a brown red: never scarlet)
OXB_N = (146, 100, 84)
IRON = (40, 38, 38)
IRON_N = (104, 98, 92)
BRICK = (152, 82, 60)
BRICK_N = (170, 118, 94)
MORTAR = (198, 188, 164)
FRESH = (228, 222, 204)          # fresh pale mortar (the piers)
SOOT = (98, 62, 50)              # the old building's brick
STONE = (206, 196, 170)
STONE_D = (150, 140, 118)
GLAZE = (116, 74, 42)            # brown glazed brick
SALT = (128, 88, 54)             # salt-glazed brick
LIME = (232, 228, 214)
INK = (36, 28, 22)
PAPER = (236, 226, 194)
PAPER_N = (204, 184, 140)
SLATE = (62, 64, 70)
CLAY = (160, 132, 88)
DARK = (26, 20, 16)
WOOD = (150, 112, 70)            # deal (the site's timber)
LIGHT = (226, 220, 204)


def jt(c, x, z, s, a):
    return shade(c, 1 + (h32(x, z, s) - 0.5) * 2 * a)


def sm(t):
    return t * t * (3 - 2 * t)


def vnp(x, z, cx, cz, seed, per):
    """Smooth value noise, cells cx by cz, periodic in x with `per` (cx divides per): no seam where a wall wraps."""
    n = max(1, per // cx)
    gx, gz = x / cx, z / cz
    i, j = math.floor(gx), math.floor(gz)
    fx, fz = sm(gx - i), sm(gz - j)
    a, b = h32(i % n, j, seed), h32((i + 1) % n, j, seed)
    c, d = h32(i % n, j + 1, seed), h32((i + 1) % n, j + 1, seed)
    return (a + (b - a) * fx) * (1 - fz) + (c + (d - c) * fx) * fz


def patches(x, z, seed, per, cx=32, cz=24):
    """The measure of a patch of damage (a few per 128, ragged edged): high where something has gone."""
    return 0.8 * vnp(x, z, cx, cz, seed, per) + 0.2 * vnp(x, z, 8, 6, seed + 1, per)


_Q = ((0.03, 0.818), (0.05, 0.79), (0.1, 0.741), (0.15, 0.703), (0.2, 0.671), (0.3, 0.61), (0.5, 0.498))


def cut(share):
    """The value of `patches` above which a share of a wall lies (measured)."""
    for (a1, t1), (a2, t2) in zip(_Q, _Q[1:]):
        if share <= a2:
            return t1 + (t2 - t1) * (max(share, a1) - a1) / (a2 - a1)
    return _Q[-1][1]


def lift(c, f=0.14):
    """NOW: a little lighter than it would be, to read at light 120."""
    return mix(c, LIGHT, f)


def grain(c, along, across, seed, a=0.07):
    """Wood: streaks along the grain (along: the length of the board, across: across it)."""
    k = h32(across, along // 11, seed)
    s = math.sin(across * 1.3 + 5 * h32(across // 3, along // 29, seed + 1))
    return shade(c, 1 + (k - 0.5) * a + s * a * 0.6)


def oak_now(c, x, z, seed, per):
    """Oak forty years on: greyed and lighter, a darker stain here and there."""
    c = mix(c, OAK_N, 0.62)
    v = vnp(x, z, 16, 12, seed, per)
    return shade(c, 1 - 0.18 * max(0.0, v - 0.55))


# --- brick ----------------------------------------------------------------------------------------------------
def stretcher(x, z, base, mortar, seed, per, length=32, high=8, var=0.08):
    """Stretcher bond by absolute height (a course at one height on every wall)."""
    row = (z - 1) // high
    off = length // 2 if row % 2 else 0
    bx, bz = (x + off) % length, (z - 1) % high
    if bz == 0 or bx == 0:
        return jt(mortar, x, z, seed, 0.04)
    k = ((x + off) // length) % max(1, per // length)
    c = jt(base, k, row, seed, var)
    c = jt(c, x, z, seed + 1, 0.03)
    if bz == high - 1:
        c = shade(c, 1.07)
    elif bz == 1 or bx == length - 1:
        c = shade(c, 0.9)
    return c


def english(x, z, base, mortar, seed, per, var=0.09):
    """English bond: a course of stretchers (32), one of headers (16), 8 high."""
    row = (z - 1) // 8
    bw, off = (32, 0) if row % 2 == 0 else (16, 8)
    bx, bz = (x + off) % bw, (z - 1) % 8
    if bz == 0 or bx == 0:
        return jt(mortar, x, z, seed, 0.04)
    k = ((x + off) // bw) % max(1, per // bw)
    r = h32(k, row, seed)
    c = base
    if r < 0.15:
        c = mix(base, shade(base, 0.7), 0.6)
    elif r > 0.86:
        c = mix(base, (196, 120, 80), 0.35)
    c = jt(c, k, row, seed + 1, var * 0.6)
    c = jt(c, x, z, seed + 2, 0.03)
    if bz == 7:
        c = shade(c, 1.07)
    elif bz == 1 or bx == bw - 1:
        c = shade(c, 0.88)
    return c


def bare_brick(x, z, per, seed=7):
    """The brick behind a panel or the distemper, NOW (lighter, to read)."""
    return lift(stretcher(x, z, (140, 102, 84), MORTAR, seed, per), 0.1)


def glazed(x, z, per, time, seed, base=GLAZE):
    """Brown glazed brick: each brick's face with a sheen along its top; NOW crazed and dull."""
    row = (z - 1) // 8
    off = 16 if row % 2 else 0
    bx, bz = (x + off) % 32, (z - 1) % 8
    if bz == 0 or bx == 0:
        c = (176, 164, 140)
    else:
        k = ((x + off) // 32) % max(1, per // 32)
        c = jt(base, k, row, seed, 0.06)
        if bz == 6:
            c = mix(c, (236, 210, 170), 0.35)                       # the glaze's highlight
        elif bz == 5:
            c = shade(c, 1.1)
        elif bz == 1:
            c = shade(c, 0.82)
    if time == NOW:
        c = lift(mix(c, (150, 120, 92), 0.3), 0.12)
        if h32(x, z, seed + 3) < 0.04:
            c = shade(c, 0.78)                                      # the glaze crazed
    return c


def distemper(x, z, time, seed, per, under=None, amount=0.12, brick_courses=False, pv=None):
    """Cream distemper (soft, brushy); NOW chalky and off in sheets to the plaster, the brick under that."""
    if brick_courses:
        row = (z - 1) // 8
        bx = (x + (16 if row % 2 else 0)) % 32
        c = shade(CREAM, 0.9) if (z - 1) % 8 == 0 or bx == 0 else jt(CREAM, x // 3, z // 4, seed, 0.012)
    else:
        c = jt(CREAM, x // 2, z // 3, seed, 0.014)
        c = shade(c, 1 + 0.02 * math.sin(x * 0.7 + z * 0.13 + 3 * h32(z // 9, 0, seed)))
    if time != NOW:
        return c
    c = mix(c, CREAM_N, 0.7)
    v = patches(x, z, seed + 5, per) if pv is None else pv
    t, tb = cut(amount), cut(amount / 3)
    if v > t:
        if v > tb or under == "brick":
            return bare_brick(x, z, per, seed + 6)
        p = jt(PLASTER, x // 2, z // 2, seed + 7, 0.05)
        return shade(p, 0.8) if v < t + 0.012 else lift(p, 0.1)
    if v > t - 0.015:
        return shade(c, 0.86)                                       # the edge of a sheet, lifting
    if h32(x // 3, 0, seed + 8) < 0.07 + 0.05 * h32(x // 16, 1, seed):
        c = mix(c, (168, 146, 110), 0.18 * min(1.0, (256 - z) / 120 + 0.3))       # a run from above
    return c


# === the site (BEFORE) ==========================================================================================
def sash(x, z, x1, x2, lo, hi):
    """A white sash window (six over six) in a reveal; the glass dark with the sky in it."""
    xx = x - x1
    wd = x2 - x1
    if xx < 2 or z > hi - 2:
        return (54, 40, 34)                                         # the reveal's shadow
    if xx < 4 or xx >= wd - 2 or z <= lo + 2 or z > hi - 4:
        return (232, 228, 216)                                      # the box frame
    mid = (lo + hi) // 2
    if mid - 1 <= z <= mid + 1:
        return (232, 228, 216)                                      # the meeting rails
    pw = (wd - 6) / 3
    k = (xx - 4) / pw
    if abs(k - round(k)) * pw < 0.6 and 0 < round(k) < 3:
        return (220, 216, 204)                                      # the glazing bars
    ph = (hi - lo - 6) / 4
    m = (z - lo - 3) / ph
    if abs(m - round(m)) * ph < 0.6 and round(m) not in (0, 2, 4):
        return (220, 216, 204)
    f = max(0.0, min(1.0, (z - lo) / (hi - lo) - 0.3 * (xx % 14) / 14))
    return mix((46, 44, 46), (148, 150, 150), f * 0.8)


def neighbours(w, time):
    """The Institute's buildings round the courtyard: red brick, English bond; white sashes with stone sills and
    gauged brick heads, a stone band between the floors, a stone cornice."""
    P = w.period

    def fn(x, z):
        if z > 240:
            if z <= 243:
                return shade(STONE, 0.62)                           # the cornice's shadow
            c = jt(STONE, x, z, 21, 0.02)
            return shade(c, 1.1 if z > 252 else 0.9 if z in (244, 245) else 1.0)
        if 136 < z <= 144:
            return shade(jt(STONE, x // 4, z, 22, 0.02), 1.08 if z == 144 else 0.85 if z == 137 else 1.0)
        if z <= 12:
            return english(x, z, shade(BRICK, 0.72), MORTAR, 23, P)  # a dark plinth
        xx = x % 64
        for lo, hi in ((40, 112), (164, 228)):
            if 13 <= xx < 51 and lo - 5 < z <= lo:
                return shade(jt(STONE, x, z, 24, 0.02), 1.08 if z == lo else 1.0)    # the sill
            if 13 <= xx < 51 and lo - 7 < z <= lo - 5:
                return shade(BRICK, 0.55)                           # its shadow
            if 16 <= xx < 48 and lo < z <= hi:
                return sash(xx, z, 16, 48, lo, hi)
            if 14 <= xx < 50 and hi < z <= hi + 8:
                c = jt((178, 98, 66), xx // 3, hi, 25, 0.06)        # the gauged head, rubbed brick
                return shade(c, 0.8) if xx % 3 == 0 else c
        return english(x, z, BRICK, MORTAR, 26, P)
    w.fill(w.z0, w.bot, fn)


def old_building(w, time):
    """The old building: the same brick soot-dark and older, blind arches with stone imposts and keystones, a stone
    plinth, a string course and a coping."""
    P = w.period

    def fn(x, z):
        xx = x % 64
        if z > 246:
            return shade(jt(STONE_D, x, z, 31, 0.03), 1.1 if z > 253 else 0.95)
        if 238 < z <= 246:
            return shade(SOOT, 0.55) if z <= 240 else shade(STONE_D, 0.9)
        if 206 < z <= 214:
            return shade(jt(STONE_D, x // 4, z, 32, 0.03), 1.1 if z == 214 else 0.8 if z == 207 else 0.98)
        if z <= 16:
            c = jt(STONE_D, x // 16, 0, 33, 0.05)
            return shade(c, 1.08 if z == 16 else 0.9 if x % 32 == 0 else 1.0)
        r, cz, lo = 20, 172, 72
        d = math.hypot(xx + 0.5 - 32, z - 0.5 - cz)
        if 28 <= xx < 36 and z > cz and r - 2 < d <= r + 9 and z <= cz + r + 9:
            return shade(jt(STONE, x, z, 34, 0.02), 1.08 if z >= cz + r + 8 else 0.9 if xx in (28, 35) else 1.0)
        if z > cz and r < d <= r + 5:
            a = math.atan2(z - cz, xx + 0.5 - 32)
            c = jt(shade(SOOT, 1.08), int(a * 12), 0, 35, 0.07)
            return shade(c, 0.7) if abs(a * 12 - round(a * 12)) < 0.12 else c     # bricks on edge
        if (6 <= xx < 12 or 52 <= xx < 58) and cz - 6 < z <= cz + 2:
            return shade(jt(STONE, x, z, 36, 0.02), 1.08 if z == cz + 2 else 0.9)  # the imposts
        if 12 <= xx < 52 and lo < z <= cz or (z > cz and d <= r):
            c = english(x, z, shade(SOOT, 0.92), (96, 88, 78), 37, P)   # the arch's back, set in a little
            if xx < 14 or (z > cz and d > r - 3):
                c = shade(c, 0.74)                                   # its shadow
            return c
        if 10 <= xx < 54 and lo - 5 < z <= lo:
            return shade(jt(STONE_D, x, z, 38, 0.02), 1.1 if z == lo else 0.95)
        c = english(x, z, SOOT, (104, 96, 84), 39, P)
        v = vnp(x, 0, 8, 1, 40, P)
        if v > 0.6 and z > 238 - 300 * (v - 0.6):
            c = shade(c, 0.84)                                       # soot run down from the coping
        return c
    w.fill(w.z0, w.bot, fn)


def pier(w, time, n=None, brass=False):
    """A frame's pier: new red brick in pale fresh mortar, a slate damp course near the foot, toothed at the top
    where the wall will join; its number painted white."""
    P = w.period

    def fn(x, z):
        if brass and z > 236:
            if z <= 239:
                return shade(STONE, 0.6)
            c = jt(STONE, x, z, 41, 0.02)
            return shade(c, 1.12 if z > 252 else 0.88 if z < 242 else 1.0)          # the stone cap
        if 16 < z <= 19:
            return jt(SLATE, x // 6, z, 42, 0.06) if z < 19 else shade(SLATE, 1.3)   # the damp course
        c = english(x, z, shade(BRICK, 1.06), FRESH, 43, P, 0.07)
        if not brass and z > 232:
            row = (z - 1) // 8
            if row % 2 == 1 and ((x + 8) // 16) % 2 == 0:
                return shade(c, 0.42) if (z - 1) % 8 > 1 else shade(FRESH, 0.6)     # the toothing's pockets
        if brass:
            xx = x % 64
            if 112 < z <= 122 or 220 < z <= 228:
                k = z % 10
                return shade(BRASS, 1.2 if k in (2, 8) else 0.8 if k in (0, 4) else 1.0)
            if xx < 3 and 19 < z <= 236:
                return shade(BRASS, 1.18 if xx == 1 else 0.82)       # brass angles at the corners
        return c
    w.fill(w.z0, w.bot, fn)
    if brass:
        for c in range(w.w):
            if (w.shift + c) % 16 == 8:
                for zb in (117, 225):
                    w.disc(c, zb + 1, 1.6, BRASS_D)
                    w.at(c, zb + 1, BRASS_HI)
    if n:
        s = str(n)
        for c in range(w.w):
            if (w.shift + c) % 64 == 12:
                for i, ch in enumerate(s):
                    w.text(ch, c + i * 12, 40, (236, 232, 222), 2)


def brass_pier(w, time):
    pier(w, time, None, brass=True)


def shoring(w, time):
    """The dig's and the pit's faces: upright poling boards, two walings across them, the struts' ends."""
    P = w.period

    def fn(x, z):
        xx = x % 64
        for zt in (-58, -122):
            if zt - 18 < z <= zt:
                if 24 <= xx < 40 and zt - 18 < z <= zt:
                    u, v = xx - 31.5, z - (zt - 8.5)
                    rr = math.hypot(u, v)
                    if abs(u) > 7 or abs(v) > 8:
                        return shade(WOOD, 0.55)
                    c = mix((196, 164, 110), (150, 112, 70), (rr % 3) / 3)            # a strut's end grain
                    return shade(c, 1.1 if v > 6 else 0.85 if v < -6 else 1.0)
                if zt - 2 < z <= zt:
                    return shade(WOOD, 1.2)
                if z <= zt - 16:
                    return shade(WOOD, 0.6)
                return grain(shade(WOOD, 0.88), x, z, 51)
            if zt - 21 < z <= zt - 18:
                return shade(WOOD, 0.45)                             # the waling's shadow
        if z > -3:
            return jt(CLAY, x, z, 52, 0.08)
        if x % 16 == 0:
            return (52, 40, 30)
        c = jt(WOOD, x // 16, 0, 53, 0.1)
        c = grain(c, z, x, 54)
        if x % 16 == 15:
            c = shade(c, 0.84)
        if z < -150:
            c = mix(c, (88, 70, 50), 0.4)
        return c
    w.fill(w.z0, w.bot, fn)


# === the lobby and the test room ===============================================================================
def raised_panel(x, z, x1, x2, z1, z2, col, seed):
    """A raised-and-fielded panel in the box x1..x2 (x2 out), z1..z2 (z1 out): bevels lit from above left."""
    dl, dr, db, dt = x - x1, x2 - 1 - x, z - z1 - 1, z2 - z
    d = min(dl, dr, db, dt)
    if d == 0:
        return shade(col, 0.5) if dt == 0 or dl == 0 else shade(col, 0.78)
    if d <= 5:
        f = {dt: 1.2, dl: 1.08, db: 0.74, dr: 0.86}[d]
        return grain(shade(col, f), z, x, seed, 0.05)
    return grain(shade(col, 1.03), z, x, seed)


def panelling(x, z, time, seed, per, top=96, bottom=0, pw=64):
    """Oak panelling from `bottom` to `top`: a skirting, stiles every `pw`, rails, raised-and-fielded panels, a
    moulded cap. NOW: split, a panel gone here and there to the brick."""
    if z <= bottom + 8:
        c = shade(OAK_D, 1.1 if z == bottom + 8 else 1.0)
        return oak_now(c, x, z, seed, per) if time == NOW else c
    if z > top - 6:
        k = top - z
        c = shade(OAK_L, 1.25 if k == 0 else 1.0 if k < 3 else 0.62 if k == 5 else 0.85)   # the cap
        return oak_now(c, x, z, seed, per) if time == NOW else c
    pid = (x // pw, 0)
    xx = x % pw
    if time == NOW and h32(pid[0] % max(1, per // pw), bottom, seed + 9) < 0.3 and bottom + 16 < z <= top - 14 \
            and 6 <= xx:
        if z > top - 17 or xx < 9:
            return (58, 42, 32)                                     # the gap's shadow
        return bare_brick(x, z, per, seed)                          # a panel gone
    if xx < 6:
        c = grain(OAK, z, x, seed + 1)
        c = shade(c, 1.1 if xx == 0 else 0.86 if xx == 5 else 1.0)
    elif z <= bottom + 18:
        c = grain(OAK, x, z, seed + 2)
        c = shade(c, 1.12 if z == bottom + 18 else 1.0)
    elif z > top - 14:
        c = grain(OAK, x, z, seed + 3)
        c = shade(c, 0.7 if z == top - 13 else 1.0)
    else:
        c = raised_panel(xx, z, 6, pw, bottom + 18, top - 14, jt(OAK, pid[0], 0, seed + 4, 0.05), seed + 5)
    if time == NOW:
        c = oak_now(c, x, z, seed + 6, per)
        sx = 14 + int(h32(pid[0] % max(1, per // pw), bottom, seed + 7) * 40)
        if xx == sx and h32(pid[0] % max(1, per // pw), bottom, seed + 8) < 0.6:
            c = (60, 46, 36)                                        # split along the grain
        if z < bottom + 30 and h32(x // 3, z // 4, seed + 9) < 0.3 * (1 - (z - bottom) / 30):
            c = shade(c, 0.82)                                      # scuffed
    return c


def lobby_wall(w, time):
    """A raised-and-fielded oak dado to 96, cream distemper over it, a picture rail at 192, a plain frieze."""
    seed = 61
    P = w.period

    def fn(x, z):
        if z <= 96:
            return panelling(x, z, time, seed, P)
        if 188 < z <= 194:
            k = 194 - z
            c = shade(OAK_L, 1.2 if k == 0 else 0.62 if k == 5 else 0.95)
            if time == NOW:
                c = oak_now(c, x, z, seed, P)
                if vnp(x, 0, 32, 8, seed + 1, P) > 0.68:
                    return distemper(x, z, time, seed + 2, P)        # the rail gone here
            return c
        if 186 < z <= 188:
            return shade(CREAM, 0.78) if time == THEN else shade(CREAM_N, 0.8)     # the rail's shadow
        if z > 244:
            k = z - 244
            c = shade(CREAM, 1.04 if k > 9 else 0.8 if k < 2 else 0.95 if k < 5 else 1.0)  # the cornice
            return lift(c, 0.0) if time == THEN else mix(c, CREAM_N, 0.6)
        c = distemper(x, z, time, seed + 3, P)
        if z > 194 and (time == THEN or c[0] > 190):
            c = shade(c, 1.03)                                      # the frieze, a shade lighter
        return c
    w.fill(w.z0, w.bot, fn)


def ledgers(per, seed, tiers, now):
    """Spines on shelves: for each tier a list of (x1, x2, top, colour, bands) across the period."""
    r = random.Random(seed)
    cols = (OXB, (84, 56, 36), (150, 108, 62), (44, 38, 36), (196, 178, 136), (112, 84, 60), (92, 44, 36))
    out = []
    for lo, hi in tiers:
        row = []
        x = 0
        while x < per:
            wd = r.choice((3, 4, 4, 5, 5, 6, 7))
            top = hi - r.randint(3, 10)
            col = r.choice(cols)
            gone = now and r.random() < 0.38
            if r.random() < 0.06 and not now:
                gone = True
            row.append((x, min(per, x + wd), top, col, gone, r.random()))
            x += wd
        out.append(row)
    return out


def test_wall(w, time):
    """Oak panelling to the ceiling, glazed cases of ledgers to 160 (rows of spines, gilt bands), a cornice over
    them. NOW: panes gone, the ledgers thinned and faded, the panelling split."""
    seed = 71
    P = w.period
    tiers = ((34, 74), (77, 117), (120, 154))
    books = ledgers(P, seed, tiers, time == NOW)
    at = []
    for row in books:
        m = [None] * P
        for b in row:
            for x in range(b[0], b[1]):
                m[x] = b
        at.append(m)

    def fn(x, z):
        if z <= 8:
            return panelling(x, z, time, seed, P, 96)
        if z <= 28:
            c = grain(OAK, x, z, seed + 1)
            c = shade(c, 1.22 if z == 28 else 0.7 if z == 26 else 1.0)
            return oak_now(c, x, z, seed, P) if time == NOW else c
        if z <= 160:
            xx = x % 64
            if xx < 4 or xx >= 61 or z <= 32 or z > 155:
                c = grain(OAK_L if xx < 2 or z > 159 else OAK, z if xx < 4 or xx >= 61 else x, x, seed + 2)
                return oak_now(c, x, z, seed + 3, P) if time == NOW else c
            if xx in (32, 33):
                c = shade(OAK, 1.1 if xx == 32 else 0.8)            # the glazing bar
                return oak_now(c, x, z, seed + 3, P) if time == NOW else c
            c = None
            for k, (lo, hi) in enumerate(tiers):
                if lo - 3 < z <= lo:
                    c = shade(OAK_L, 1.15 if z == lo else 0.8)      # a shelf
                elif lo < z <= hi:
                    b = at[k][x]
                    if b is None or b[4] or z > b[2]:
                        c = (44, 32, 24) if time == THEN else (82, 66, 52)            # the back of the case
                        if time == NOW and b is not None and b[4] and z <= lo + 4 + int(b[5] * 4):
                            c = (120, 96, 70)                      # dust and crumbs
                    else:
                        x1, x2, top, col, _, rr = b
                        c = jt(col, x1, k, seed + 4, 0.05)
                        if x == x1:
                            c = shade(c, 0.6)
                        elif x == x2 - 1:
                            c = shade(c, 0.8)
                        elif x == x1 + 1:
                            c = shade(c, 1.15)
                        if top - z in (3, 4) or z - lo in (4, 5):
                            c = mix(c, (214, 182, 98), 0.7)         # the gilt bands
                        if 11 <= top - z <= 14 and x2 - x1 >= 5 and x1 + 1 < x < x2 - 1:
                            c = (204, 192, 160)                     # a label
                        if time == NOW:
                            c = lift(mix(c, (150, 130, 104), 0.35), 0.1)
                if c is not None:
                    break
            if c is None:
                c = (44, 32, 24) if time == THEN else (82, 66, 52)
            pane = (x // 32) % (P // 32)
            if time == THEN or h32(pane, z // 44, seed + 5) > 0.45:
                if (x + z) % 41 < 3 or (x + z) % 41 == 7:
                    c = mix(c, (236, 236, 226), 0.22)               # the glass's sheen
            elif time == NOW and (x % 32 in (4, 5, 30, 31) or (z - 34) % 43 > 38) and \
                    h32(x // 2, z // 3, seed + 6) < 0.15:
                c = (200, 200, 190)                                 # a shard left in the putty
            return c
        if z <= 170:
            k = 170 - z
            c = shade(OAK_L, 1.25 if k == 0 else 0.6 if k == 9 else 1.08 if k < 3 else 0.9)
            return oak_now(c, x, z, seed + 7, P) if time == NOW else c
        if z > 246:
            k = 256 - z
            c = shade(OAK_L, 0.62 if k == 9 else 1.15 if k < 3 else 0.95)
            return oak_now(c, x, z, seed + 7, P) if time == NOW else c
        return panelling(x, z, time, seed + 5, P, 246, 162)          # (a seed that takes one panel of two)
    w.fill(w.z0, w.bot, fn)


# === the hall and its bays =====================================================================================
def stencil_band(x, z, time, z1):
    """The dark red stencilled line over the dado: two rules and a row of small lozenges (z1..z1 + 8)."""
    k = z - z1
    ink = OXB if time != NOW else mix(OXB_N, CREAM_N, 0.25)
    ground = CREAM if time != NOW else CREAM_N
    if k in (1, 8):
        return ink
    if 3 <= k <= 6:
        u = x % 8
        if abs(u - 3.5) + abs(k - 4.5) <= 2.1:
            return ink
    return ground


def dado_glazed(x, z, time, seed, per, F=0):
    """The glazed-brick dado F..F + 48: a dark plinth course, a bullnose capping course."""
    if z > F + 40:
        k = z - F - 40
        c = shade(GLAZE, 0.86)
        c = shade(c, 1.4 if k == 6 else 1.18 if k in (5, 7) else 0.72 if k in (1, 8) else 1.0)
        if time == NOW:
            c = lift(mix(c, (150, 120, 92), 0.3), 0.12)
        return c
    return glazed(x, z, per, time, seed, shade(GLAZE, 0.78) if z <= F + 8 else GLAZE)


def hall_wall(w, time, n=None, post=True, dir=1):
    """A brown glazed-brick dado to 48, a stencilled oxblood line over it, cream distemper to a plain cornice;
    a plaster pilaster at world x 100..112 mod 256 (where look 1 has its stanchion) with a brass bay number."""
    seed = 81
    P = w.period

    def X(x):
        return x if dir > 0 else (-x - 1) % P

    def fn(x, z):
        if post and n is not None and 100 <= X(x) < 112:
            k = X(x) - 100
            f = 0.66 if k in (0, 11) else 0.86 if k in (1, 10) else 1.06 if k == 2 else 1.0
            if z <= 48:
                return shade(dado_glazed(x, z, time, seed, P), f)
            if 226 < z <= 240:
                j = z - 226
                c = shade(CREAM, 1.12 if j in (13, 14, 6) else 0.72 if j in (1, 7) else 0.98)
            elif 48 < z <= 56:
                c = shade(CREAM, 1.12 if z == 56 else 0.9)
            else:
                c = jt(CREAM, x, z // 3, seed + 1, 0.012)
            c = shade(c, f)
            if time == NOW:
                c = mix(c, CREAM_N, 0.7)
                if vnp(x, z, 4, 20, seed + 2, P) > 0.74:
                    c = shade(c, 0.8)                               # a crack down it
                if z < 120 and patches(x, z, seed + 3, P, 4, 16) > 0.7:
                    c = jt(PLASTER, x, z, seed + 4, 0.05)
            return c
        if z <= 48:
            return dado_glazed(x, z, time, seed, P)
        if z <= 56:
            return stencil_band(x, z, time, 48)
        if z > 242:
            k = z - 242
            c = shade(CREAM, 1.1 if k > 11 else 0.7 if k < 2 else 0.9 if k < 6 else 1.02)
            return c if time == THEN else mix(c, CREAM_N, 0.6)
        if 236 < z <= 238:
            return OXB if time == THEN else mix(OXB_N, CREAM_N, 0.3)    # a lining-out under the cornice
        pv = None
        if time == NOW and n is not None:
            # each piece its own damage in its middle, the common one near the cuts (world x 256k + 98)
            d = abs((X(x) - 98 + 128) % 256 - 128)
            f = min(1.0, max(0.0, (d - 20) / 40))
            pv = patches(x, z, seed + 10, P)
            if f:
                pv = (1 - f) * pv + f * patches(x, z, seed + 10 + 31 * n, P)
        return distemper(x, z, time, seed + 5, P, amount=0.14, brick_courses=True, pv=pv)
    w.fill(w.z0, w.bot, fn)
    if post and n is not None:
        for c in range(w.w):
            if X((w.shift + c) % P) == 106:
                num = str(n - 2)
                cc = c if dir > 0 else c - 1
                w.disc(cc + 0.5, 170, 5.2, BRASS_D if time == THEN else shade(BRASS_N, 0.8))
                w.disc(cc + 0.5, 170, 4.4, BRASS if time == THEN else BRASS_N)
                w.at(cc - 2, 173, BRASS_HI if time == THEN else BRASS_N)
                w.text(num, cc - 1, 172, INK, 1)


def column(x, z, time, F, top, seed, per, cx=64):
    """A cast-iron column painted oxblood, at cx in each 128: a base, the shaft, a cap; or None."""
    u = x % 128 - cx
    if top - 22 < z <= top:
        k = top - z
        hw = 6 + (0 if k > 16 else 4 if k > 8 else 8 if k > 3 else 10)
        lit = None
        if k <= 3:
            lit = 1.15 if k == 0 else 0.9
    elif F < z <= F + 22:
        k = z - F
        hw = 10 if k <= 6 else 8 if k <= 10 else 7 if k <= 14 else 6
        lit = 1.15 if k in (6, 10, 14) else None
    elif F < z <= top:
        hw = 6
        lit = 1.2 if (z - F) % 96 in (40, 41) else None             # its collars
        if (z - F) % 96 in (39, 42):
            hw = 7
    else:
        return None
    if not (-hw <= u < hw):
        return None
    t = (u + hw + 0.5) / (2 * hw)
    f = 0.55 + 0.7 * math.sin(t * math.pi) ** 0.7 - 0.25 * t
    if lit:
        f *= lit
    c = shade(OXB, f)
    if 0.25 < t < 0.33:
        c = mix(c, (220, 170, 150), 0.25)                           # the gloss
    if time == NOW:
        c = lift(mix(c, (126, 92, 78), 0.4), 0.12)
        if vnp(x, z, 4, 10, seed, per) > 0.7:
            c = mix(c, (92, 66, 52), 0.7)                           # the paint off to the iron
    return c


def bay_wall(w, time, F=0, riser=False):
    """Bay C, the hoist bay, the stair top, the gallery: the glazed dado and the stencil from the place's floor F,
    cream-painted brick over them, an oxblood cast-iron column in every 128; a riser: oak with a brass nosing
    every 16 (the steps)."""
    seed = 91
    P = w.period
    if riser:
        def fr(x, z):
            k = z % 16
            if k in (0, 15):
                c = shade(BRASS, 1.2 if k == 0 else 0.8)
                if time == NOW:
                    c = BRASS_N if h32(x // 24, z // 16, seed) > 0.25 else shade(OAK_N, 0.7)
                return c
            if k == 14:
                return shade(OAK_D, 0.8) if time == THEN else shade(OAK_N, 0.6)
            c = grain(OAK, x, z, seed + 1)
            if k == 1:
                c = shade(c, 0.8)
            return oak_now(c, x, z, seed + 2, P) if time == NOW else c
        w.fill(w.z0, w.bot, fr)
        return

    def fn(x, z):
        col = column(x, z, time, F, w.z0, seed + 3, P)
        if col is not None:
            return col
        if z <= F:
            return shade(OAK_D, 0.9)
        if z <= F + 48:
            return dado_glazed(x, z, time, seed, P, F)
        if z <= F + 56:
            return stencil_band(x, z, time, F + 48)
        return distemper(x, z, time, seed + 4, P, amount=0.14, brick_courses=True)
    w.fill(w.z0, w.bot, fn)


def strong_face(w, time):
    """The strongroom's wall from the hall: dressed stone, rusticated (deep chamfered joints), a heavy plinth,
    iron studs: plainly a thicker wall."""
    seed = 101
    P = w.period

    def fn(x, z):
        if z <= 24:
            row, bl, k = -1, 64, z
            zt, zb = 24, 0
            off = 0
        else:
            row = (z - 25) // 32
            zb = 24 + row * 32
            zt = zb + 32
            off = 32 if row % 2 else 0
        bx = (x + off) % 64
        bid = ((x + off) // 64) % max(1, P // 64)
        dt, db, dl, dr = zt - z, z - zb - 1, bx, 63 - bx
        d = min(dt, db, dl, dr)
        if d == 0:
            c = (70, 64, 56)
        elif d <= 3:
            f = {dt: 1.18, dl: 1.08, db: 0.7, dr: 0.8}[d]
            c = shade(STONE, f)
        else:
            c = jt(STONE, bid, row, seed, 0.04)
            c = jt(c, x, z, seed + 1, 0.025)
            if z % 3 == 0:
                c = shade(c, 0.97)                                  # the tooling
        if z <= 24 and d > 3:
            c = shade(c, 0.92)
        if time == NOW:
            c = lift(mix(c, (176, 168, 150), 0.3), 0.06)
            v = vnp(x, 0, 16, 1, seed + 2, P)
            if v > 0.6 and z > 256 - 140 * (v - 0.6) * 2.5:
                c = shade(c, 0.84)                                  # weather from the top
            if z < 30 and h32(x // 4, z // 5, seed + 3) < 0.35 * (1 - z / 30):
                c = mix(c, (110, 96, 78), 0.4)
        return c
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        x = (w.shift + c) % P
        for zb in range(24, 256, 32):
            row = (zb - 24) // 32
            off = 32 if row % 2 else 0
            if (x + off) % 32 == 16:
                zc = zb + 16
                w.disc(c + 0.5, zc, 2.2, IRON if time == THEN else IRON_N)
                w.at(c, zc + 1, (120, 118, 116) if time == THEN else (170, 160, 150))
                if time == NOW and h32(c, zb, seed + 4) < 0.3:
                    for i in range(2, 6):
                        w.at(c, zc - i, (120, 92, 64), 0.5 * (1 - i / 6))


# === the wet bay ===============================================================================================
TIDE = -24


def wet_wall(w, time):
    """Brown salt-glazed brick, a dark base course, a brass pipe with brass-bound flanges; NOW a tide line at -24,
    dull and limed below it."""
    seed = 111
    P = w.period

    def fn(x, z):
        xx = x % 64
        pipe = None
        if 36 < z <= 48 or (xx < 6 and 36 < z <= 50 and False):
            pipe = (36, 48)
        if 32 < z <= 52 and xx < 6:
            pipe = (32, 52)                                         # a flange, brass-bound
        if pipe:
            lo, hi = pipe
            k = (z - lo) / (hi - lo)
            c = shade(BRASS, 0.6 + 0.65 * math.sin(k * math.pi) ** 0.8 - 0.1 * (1 - k))
            if xx < 6 and xx in (0, 5):
                c = shade(c, 0.7)
            if xx < 6 and (z - lo) in (3, hi - lo - 2) and xx in (2, 3):
                c = (60, 48, 30)                                    # its bolts
            if time == NOW:
                c = mix(c, (118, 96, 70), 0.5)
            return c
        if 30 < z <= 36:
            if xx in (40, 41, 42) and z > 33:
                return shade(BRASS_D, 0.9)                          # a clip
        if z <= -96:
            c = stretcher(x, z, (64, 46, 36), (98, 90, 80), seed, P)
        else:
            c = glazed(x, z, P, THEN, seed + 1, SALT)
        if time == NOW:
            if z <= TIDE:
                c = lift(mix(c, (170, 166, 150), 0.45 + 0.25 * vnp(x, z, 16, 12, seed + 2, P)), 0.08)
                if h32(x // 2, z // 4, seed + 3) < 0.08:
                    c = mix(c, (226, 224, 214), 0.5)                # lime bloom
                edge = TIDE - 2 - int(3 * vnp(x, 0, 8, 1, seed + 4, P))
                if edge < z:
                    c = (96, 74, 50)                                # the tide line
            else:
                c = lift(mix(c, (150, 126, 100), 0.25), 0.12)
        return c
    w.fill(w.z0, w.bot, fn)


# === the stores ================================================================================================
def limewash(x, z, time, seed, per, fallen=0.0):
    """Limewash on brick (the courses showing); NOW grey, streaked, off in patches to the brick."""
    row = (z - 1) // 8
    bx = (x + (16 if row % 2 else 0)) % 32
    if time == NOW and fallen and patches(x, z, seed + 1, per) > cut(fallen):
        return mix(bare_brick(x, z, per, seed + 2), (190, 184, 168), 0.25)     # the brick, lime still in it
    if (z - 1) % 8 == 0 or bx == 0:
        c = shade(LIME, 0.84)
    else:
        c = jt(LIME, ((x + (16 if row % 2 else 0)) // 32) % max(1, per // 32), row, seed, 0.025)
        c = jt(c, x, z, seed + 3, 0.015)
    if time == NOW:
        c = mix(c, (186, 182, 166), 0.5)
        if h32(x // 2, z // 40, seed + 4) < 0.15:
            c = shade(c, 0.9)
    return c


def store_wall(w, time):
    """Limewashed brick with oak shelving and ledger boxes; NOW the shelves down (a few hanging, the rest gone to
    scars and nail holes), and below z 0 the footings laid bare: brick stepping out, damp."""
    seed = 121
    P = w.period
    r = random.Random(seed)
    boxes = {}
    for zb in (48, 96, 144):
        row = []
        x = 8
        while x < P:
            wd = r.choice((12, 14, 14, 16, 18))
            ht = r.randint(26, 36)
            if r.random() < 0.15:
                x += wd // 2
                continue
            row.append((x, min(P, x + wd), zb + 4 + ht, r.choice(((168, 134, 92), (150, 112, 74), (182, 160, 118),
                                                                  OXB))))
            x += wd + 1
        boxes[zb] = row

    def fn(x, z):
        if z <= 0:
            step = (-z) // 16
            c = stretcher(x, z, (124, 70, 52), (130, 120, 102), seed + 1, P)
            k = (-z) % 16
            if k == 0:
                c = shade(c, 1.2)                                   # a footing's step out
            elif k < 3:
                c = shade(c, 0.7)
            c = mix(c, (64, 52, 42), min(0.6, 0.12 + step * 0.06))  # damp, deeper down
            v = 0.6 * vnp(x, z, 8, 6, seed + 2, P) + 0.4 * h32(x // 2, z // 2, seed + 3)
            if v > 0.66:
                c = mix(c, (214, 210, 196), min(0.4, (v - 0.66) * 3))    # salts
            return lift(c, 0.12)
        xx = x % 64
        if time == THEN:
            if xx < 5:
                c = grain(OAK, z, x, seed + 3)
                return shade(c, 1.12 if xx == 0 else 0.8 if xx == 4 else 1.0)
            for zb in (48, 96, 144):
                if zb < z <= zb + 4:
                    return shade(OAK_L, 1.2 if z == zb + 4 else 0.85)
                if zb - 2 < z <= zb:
                    return shade(LIME, 0.6)
                if zb + 4 < z <= zb + 42:
                    for x1, x2, top, col in boxes[zb]:
                        if x1 <= x < x2 and z <= top:
                            c = jt(col, x1, zb, seed + 4, 0.05)
                            if x == x1:
                                c = shade(c, 1.12)
                            elif x == x2 - 1:
                                c = shade(c, 0.72)
                            if top - z < 2:
                                c = shade(c, 1.1)
                            if 8 <= top - z <= 13 and x1 + 3 <= x < x2 - 3:
                                c = (232, 224, 200) if top - z not in (10, 11) or x % 2 else INK    # its label
                            if x1 + 5 <= x < x2 - 5 and top - z in (17, 18):
                                c = shade(c, 0.5)                   # a finger hole
                            return c
            return limewash(x, z, time, seed + 5, P)
        # NOW
        c = limewash(x, z, time, seed + 5, P, 0.14)
        if xx < 5:
            if h32(x // 64, 3, seed + 6) < 0.5 and z < 60 + 100 * h32(x // 64, 4, seed + 6):
                c = oak_now(grain(OAK, z, x, seed + 3), x, z, seed + 7, P)
            else:
                c = shade(c, 1.06)                                  # its ghost, cleaner limewash
        for zb in (48, 96, 144):
            lean = (xx - 32) * (h32(x // 64, zb, seed + 8) - 0.5) * 0.5
            hang = h32(x // 64, zb, seed + 9) < 0.35
            if hang and zb + lean < z <= zb + 4 + lean and 5 <= xx < 62:
                return oak_now(shade(OAK_L, 1.1 if z > zb + 3 + lean else 0.9), x, z, seed + 10, P)
            if not hang and zb < z <= zb + 4 and h32(x // 4, zb, seed + 11) < 0.25:
                c = shade(c, 0.86)                                  # where the shelf was
            if zb + 1 < z <= zb + 3 and xx in (20, 44):
                c = (70, 56, 44)                                    # nail holes
        return c
    w.fill(w.z0, w.bot, fn)


def shelf_face(w, time):
    """A shelf's front: oak, a moulded top edge, brass label holders with cards."""
    P = w.period

    def fn(x, z):
        if z > 36:
            return shade(OAK_L, 1.2 if z == 40 else 0.95 if z > 38 else 0.7)
        if z <= 3:
            return shade(OAK_D, 0.9)
        u = x % 32
        if 9 <= u < 23 and 20 < z <= 30:
            if u in (9, 22) or z in (21, 30):
                return BRASS_D if u in (22,) or z == 21 else BRASS_HI
            if u in (10, 21) or z in (22, 29):
                return BRASS
            if z in (25, 26) and 12 <= u < 20 and h32(x, 0, 133) < 0.7:
                return INK
            return (232, 222, 194)
        return grain(OAK, x, z, 131)
    w.fill(w.z0, w.bot, fn)


def strong_wall(w, time):
    """The strongroom inside: iron plate painted oxblood, riveted, with iron shelves of black japanned deed boxes
    (a brass handle, a label each); NOW the boxes thinned, the paint gone to rust in patches."""
    seed = 141
    P = w.period
    r = random.Random(seed)
    shelves = (36, 74, 112, 150)
    boxes = {}
    for zb in shelves:
        row = []
        x = 5
        while x < P:
            wd = r.choice((14, 16, 18, 20))
            ht = r.randint(20, 30)
            gone = (time == NOW and r.random() < 0.45) or r.random() < 0.08
            if x % 64 + wd > 62:
                x = (x // 64 + 1) * 64 + 5
                continue
            row.append((x, x + wd, zb + 3 + ht, gone, r.random()))
            x += wd + 2
        boxes[zb] = row
    plate = OXB if time == THEN else lift(mix(OXB_N, (120, 90, 72), 0.3), 0.06)

    def fn(x, z):
        xx = x % 64
        base = jt(plate, x // 64, z // 64, seed, 0.03)
        if time == NOW and patches(x, z, seed + 1, P, 16, 12) > 0.7:
            base = jt((126, 94, 70), x // 2, z // 2, seed + 2, 0.1)           # the paint off: brown rust
        if xx in (0, 63) or (z - 1) % 64 in (0, 1):
            base = shade(base, 0.7)
        if z <= 30 or z > 182:
            return base
        if xx < 4 or xx >= 62:
            return shade(IRON if time == THEN else IRON_N, 1.25 if xx in (1, 62) else 1.0)   # an upright
        for zb in shelves:
            if zb - 3 < z <= zb:
                return shade(IRON if time == THEN else IRON_N, 1.4 if z == zb else 0.9)
            if zb < z <= zb + 36:
                for x1, x2, top, gone, rr in boxes[zb]:
                    if x1 <= x < x2 and z <= top and not gone:
                        c = (34, 32, 32) if time == THEN else lift((84, 78, 72), 0.1)
                        if x == x1 or z == top:
                            c = shade(c, 1.6)
                        if x == x2 - 1:
                            c = shade(c, 0.7)
                        if (x - x1 == 2 or x2 - 1 - x == 2 or top - z == 2) and z > zb + 3:
                            c = mix(c, (170, 140, 70), 0.6 if time == THEN else 0.25)     # a gilt line
                        mid = (x1 + x2) // 2
                        if abs(x - mid) <= 3 and top - z in (6, 7):
                            c = BRASS if time == THEN else BRASS_N  # its handle
                        if abs(x - mid) <= 4 and 12 <= top - z <= 16 and (time == THEN or rr < 0.5):
                            c = (226, 214, 184) if time == THEN else (170, 156, 126)    # its label
                        return c
                return shade(base, 0.55)                            # the shelf's back, in shadow
        return base
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        x = (w.shift + c) % P
        if x % 8 == 4:
            for zz in (6, 26, 188):
                w.at(c, zz, shade(plate, 1.5))
                w.at(c + 1, zz - 1, shade(plate, 0.6))


def cellar_wall(w, time):
    """The old building's cellar: an old limewashed brick vault (a header course at its springing), damp at
    the foot, the wash thin over the brick."""
    P = w.period

    def fn(x, z):
        if 40 < z <= 48:
            c = mix(stretcher(x, z, (150, 108, 84), (190, 184, 168), 151, P, 16, 8), LIME, 0.6)
        else:
            c = limewash(x, z, THEN, 152, P)
        row = (z - 1) // 8
        b = ((x + (16 if row % 2 else 0)) // 32) % max(1, P // 32)
        if h32(b, row, 153) < 0.12 and (z - 1) % 8 and (x + (16 if row % 2 else 0)) % 32:
            c = mix(c, (156, 112, 88), 0.3)                        # the wash thin over a brick
        if z < -36:
            c = mix(c, (112, 100, 80), min(0.55, 0.5 * (-36 - z) / 28))
        return c
    w.fill(w.z0, w.bot, fn)


WALLS = {"SB": neighbours, "SO": old_building, "SP": pier, "SH": brass_pier, "SD": shoring,
         "LW": lobby_wall, "TW": test_wall, "HW": hall_wall, "BW": bay_wall, "HS": strong_face,
         "WW": wet_wall, "UW": store_wall, "QS": shelf_face, "RW": strong_wall, "CW": cellar_wall}


# === flats =====================================================================================================
def vn2(x, y, cell, seed, per=64):
    """Smooth value noise periodic in both x and y (a flat)."""
    n = max(1, per // cell)
    gx, gy = x / cell, y / cell
    i, j = math.floor(gx), math.floor(gy)
    fx, fy = sm(gx - i), sm(gy - j)
    a, b = h32(i % n, j % n, seed), h32((i + 1) % n, j % n, seed)
    c, d = h32(i % n, (j + 1) % n, seed), h32((i + 1) % n, (j + 1) % n, seed)
    return (a + (b - a) * fx) * (1 - fy) + (c + (d - c) * fx) * fy


def clay(time):
    """The yards: trodden yellow-brown clay with straw in it, dull, nothing that repeats loudly."""
    r = random.Random(201)
    straw = {}
    for _ in range(26):
        x, y = r.uniform(0, 64), r.uniform(0, 64)
        a = r.uniform(0, math.pi)
        ln = r.uniform(3, 7)
        col = r.choice(((206, 176, 96), (184, 154, 84), (220, 196, 120)))
        for i in range(int(ln * 2)):
            straw[(int(x + math.cos(a) * i / 2) % 64, int(y + math.sin(a) * i / 2) % 64)] = col

    def fn(x, y):
        if (x, y) in straw:
            return straw[(x, y)]
        v = 0.6 * vn2(x, y, 16, 202) + 0.4 * vn2(x, y, 8, 203)
        c = mix((150, 122, 80), (176, 148, 100), v)
        c = jt(c, x, y, 204, 0.04)
        if vn2(x, y, 4, 205) > 0.78:
            c = shade(c, 0.88)                                      # a footprint's hollow
        return c
    return flat(fn)


_HB = None


def herring():
    """Herringbone parquet, blocks 16 by 4, tiling 64: (block id, horizontal?, along, across) for each pixel."""
    global _HB
    if _HB is not None:
        return _HB
    L, W = 16, 4
    m = {}
    for a in range(-24, 24):
        for b in range(-8, 8):
            ox, oy = a * W + b * L, a * W - b * L
            for horiz, (x0, y0) in ((True, (ox, oy)), (False, (ox, oy + W))):
                k = (x0 % 64) * 131 + (y0 % 64) * 2 + horiz         # the same block wherever the tile repeats
                for i in range(L):
                    for j in range(W):
                        px, py = (x0 + i, y0 + j) if horiz else (x0 + j, y0 + i)
                        if 0 <= px < 64 and 0 <= py < 64:
                            assert (px, py) not in m
                            m[(px, py)] = (k, horiz, i, j)
    assert len(m) == 64 * 64
    _HB = m
    return m


def parquet(time):
    """Herringbone oak parquet (blocks 16 by 4); NOW blocks lifted and gone to the screed, the rest grey."""
    m = herring()

    def fn(x, y):
        k, horiz, i, j = m[(x, y)]
        kid = h32(k, 0, 211)
        c = jt(OAK_L, k, 1, 212, 0.08)
        c = shade(c, 0.92 + 0.14 * kid)
        c = grain(c, i, j * 3 + k, 213, 0.05)
        if j == 0 or i == 0:
            c = shade(c, 0.72)
        if time == NOW:
            c = mix(c, OAK_N, 0.6)
            if h32(k, 2, 215) < 0.08:
                return jt((150, 140, 120), x // 2, y // 2, 216, 0.05) if not (j == 0 or i == 0) \
                    else (110, 100, 86)                            # a block gone: the screed, its bitumen line
            if h32(k, 3, 217) < 0.14:
                c = shade(c, 1.12 if j == 3 else 0.86)             # lifted
            c = lift(c, 0.06)
        return c
    return flat(fn)


def plaster_ceiling(time, seed=221):
    """A cream plaster ceiling with a moulded panel (a rib round a square, 64)."""
    def fn(x, y):
        d = min(x, y, 63 - x, 63 - y)
        c = jt(CREAM, x // 2, y // 2, seed, 0.012)
        if d in (6, 7, 8):
            c = shade(c, 1.1 if d == 6 else 0.86 if d == 8 else 1.0)
        elif d == 9:
            c = shade(c, 0.8)
        elif d in (14, 15):
            c = shade(c, 0.93)
        if 28 <= x < 36 and 28 <= y < 36 and math.hypot(x - 31.5, y - 31.5) < 4:
            c = shade(c, 1.08 if math.hypot(x - 30.5, y - 30.5) < 2 else 0.9)    # the boss
        if time == NOW:
            c = mix(c, CREAM_N, 0.6)
            v = 0.6 * vn2(x, y, 16, seed + 1) + 0.4 * vn2(x, y, 8, seed + 3)
            if v > 0.7:
                c = jt((132, 114, 92), x, y, seed + 2, 0.08) if v > 0.74 else shade(c, 0.8)    # down to the lath
            elif v > 0.58:
                c = mix(c, (170, 146, 104), 0.15)                  # a water stain
        return c
    return flat(fn)


def quarry(time):
    """Red quarry tile, 16 squares, with a small black square set where four meet; NOW dulled, a few cracked."""
    def fn(x, y):
        tx, ty = x // 16, y // 16
        u, v = (x + 4) % 16, (y + 4) % 16
        if u < 8 and v < 8:                                     # the black square on the corner
            if u in (0, 7) or v in (0, 7):
                c = (120, 108, 94)
            else:
                c = jt((52, 44, 40), (x + 4) // 16 % 4, (y + 4) // 16 % 4, 243, 0.06)
                if u == 1 or v == 1:
                    c = shade(c, 1.25)
        elif x % 16 == 0 or y % 16 == 0:
            c = (128, 116, 100)
        else:
            c = jt((150, 72, 52), tx, ty, 241, 0.05)
            c = jt(c, x, y, 242, 0.03)
            if x % 16 == 1 or y % 16 == 1:
                c = shade(c, 1.1)
        if time == NOW:
            c = lift(mix(c, (150, 124, 100), 0.35), 0.1)
            if abs(y - 20 - 5 * math.sin(x * math.pi / 32)) < 0.6 and 16 < x < 48:
                c = shade(c, 0.6)
        return c
    return flat(fn)


def beams(time, seed=251):
    """Plaster between oak beams (one across every 64)."""
    def fn(x, y):
        if 26 <= y < 38:
            k = y - 26
            c = grain(OAK, x, y, seed, 0.06)
            c = shade(c, 1.15 if k == 0 else 0.7 if k == 11 else 1.0)
            return oak_now(c, x, y, seed, 64) if time == NOW else c
        if y in (24, 25, 38, 39):
            return shade(CREAM, 0.75) if time == THEN else shade(CREAM_N, 0.75)
        c = jt(CREAM, x // 2, y // 2, seed + 1, 0.015)
        if time == NOW:
            c = mix(c, CREAM_N, 0.6)
            v = 0.6 * vn2(x, y, 16, seed + 2) + 0.4 * vn2(x, y, 8, seed + 3)
            if v > 0.62:
                c = mix(c, (150, 128, 96), 0.22)
        return c
    return flat(fn)


def paviours(time):
    """Brown brick paviours (8 by 16, stretcher), a gutter along x; NOW limed and dull."""
    def fn(x, y):
        if 28 <= y < 36:
            k = y - 28
            c = shade((92, 70, 52), 0.6 + 0.1 * abs(k - 3.5))
            return lift(mix(c, (160, 156, 140), 0.3), 0.08) if time == NOW else c
        row = y // 8
        bx = (x + (8 if row % 2 else 0)) % 16
        if y % 8 == 0 or bx == 0:
            c = (106, 96, 84)
        else:
            c = jt(SALT, (x + 8 * (row % 2)) // 16, row, 261, 0.07)
            if y % 8 == 1:
                c = shade(c, 1.1)
        if time == NOW:
            c = lift(mix(c, (170, 164, 148), 0.35 * vn2(x, y, 16, 262) + 0.15), 0.08)
        return c
    return flat(fn)


def jack_arches(time):
    """The pump bay's ceiling: brick jack arches between iron joists (one along x every 64)."""
    def fn(x, y):
        if 30 <= y < 34:
            c = shade(IRON, 1.6 if y == 30 else 1.0)
            return IRON_N if time == NOW else c
        d = abs(y - 32) / 32
        c = shade(stretcher(x, 64 - y, (140, 84, 60), MORTAR, 271, 64, 16, 8), 0.8 + 0.25 * d)
        if time == NOW:
            c = lift(mix(c, (180, 176, 160), 0.3 * vn2(x, y, 16, 272)), 0.1)
        return c
    return flat(fn)


def boards(time, seed=281, base=(150, 112, 74)):
    """Bare boards along x (8 wide), nailed to joists every 32; NOW grey, worn, a board gone to the dark."""
    def fn(x, y):
        k = y // 8
        if y % 8 == 0:
            return (48, 36, 28)
        c = jt(base, k, (x + 13 * k) // 64, seed, 0.06)
        c = grain(c, x, y, seed + 1, 0.05)
        if (x + 16 * (k % 2)) % 64 == 0:
            c = shade(c, 0.7)                                       # a board's end
        if x % 32 in (3,) and y % 8 in (2, 6):
            c = (60, 50, 40)                                        # nails
        if time == NOW:
            c = lift(mix(c, (144, 132, 112), 0.5), 0.06)
            if h32(k, x // 32, seed + 2) < 0.1 and 8 <= x % 32 < 30:
                return (30, 24, 20) if x % 32 not in (8, 29) else (70, 60, 50)       # a board gone, the void
            if vn2(x, y, 16, seed + 3) > 0.68:
                c = shade(c, 0.86)
        return c
    return flat(fn)


def joists(time, seed=291):
    """The stores' ceiling: the boards' underside across oak joists every 32."""
    def fn(x, y):
        u = x % 32
        if u < 6:
            c = grain(OAK, y, x, seed)
            c = shade(c, 1.15 if u == 0 else 0.75 if u == 5 else 1.0)
            return oak_now(c, x, y, seed, 64) if time == NOW else c
        if u in (6, 7):
            return (46, 34, 26) if time == THEN else (86, 74, 62)
        k = y // 8
        c = jt((146, 112, 76), k, x // 32, seed + 1, 0.06)
        if y % 8 == 0:
            c = shade(c, 0.6)
        return lift(mix(c, (140, 128, 110), 0.5), 0.06) if time == NOW else c
    return flat(fn)


def vault(time):
    """The cellar's ceiling BEFORE: limewashed brick."""
    return flat(lambda x, y: limewash(x, y, THEN, 301, 64))


def old_paviours(time):
    """The cellar's floor BEFORE: old brick paviours, worn."""
    def fn(x, y):
        row = y // 16
        bx = (x + (16 if row % 2 else 0)) % 32
        if y % 16 == 0 or bx == 0:
            return (110, 100, 86)
        c = jt((140, 100, 80), (x + 16 * (row % 2)) // 32, row, 311, 0.08)
        return mix(c, (150, 140, 120), 0.4 * vn2(x, y, 16, 312))
    return flat(fn)


def shelf_top(time):
    def fn(x, y):
        c = grain(OAK_L, x, y, 321, 0.05)
        return shade(c, 0.78) if y % 32 in (0, 31) else c
    return flat(fn)


def iron_plate(time):
    """The strongroom's floor: dark iron plate, riveted at the seams; NOW rust."""
    def fn(x, y):
        c = jt((70, 66, 62), x // 32, y // 32, 331, 0.05)
        c = jt(c, x, y, 332, 0.03)
        if x % 32 == 0 or y % 32 == 0:
            c = shade(c, 0.6)
        elif (x % 32 in (3, 29) or y % 32 in (3, 29)) and (x + y) % 6 == 0:
            c = (130, 126, 120)                                     # a rivet
        if time == NOW:
            c = lift(mix(c, (130, 96, 70), 0.35 + 0.35 * vn2(x, y, 16, 333)), 0.08)
        return c
    return flat(fn)


FLATS = {"SG": clay, "LF": parquet, "LC": plaster_ceiling, "HF": quarry, "HC": beams,
         "WF": paviours, "WC": jack_arches,
         "UF": lambda t: old_paviours(t) if t == BEFORE else boards(t),
         "UC": lambda t: vault(t) if t == BEFORE else joists(t), "QT": shelf_top, "RF": iron_plate}


# === pictures: brass plates engraved black on dark wood backs ====================================================
BACK = (72, 42, 28)              # the plates' dark wood (mahogany)
BACK_N = (128, 104, 84)


def back_img(wd, ht, time):
    """A dark wood back board (RGBA), its edge moulded."""
    base = BACK if time != NOW else BACK_N
    im = Img(wd, ht, base + (255,))
    for y in range(ht):
        for x in range(wd):
            c = grain(base, x, y, 401, 0.06)
            if y == 0 or x == 0:
                c = shade(c, 1.35)
            elif y == ht - 1 or x == wd - 1:
                c = shade(c, 0.6)
            elif y == 1 or x == 1:
                c = shade(c, 1.15)
            im.set(x, y, c)
    return im


def brass_img(wd, ht, lines, scales, time, seed, gap=3, blackened=False):
    """A brass plate (RGBA) engraved in black: brushed, bevelled, four screws. NOW dull (blackened: nearly black,
    the engraving rubbed bright)."""
    im = Img(wd, ht, BRASS + (255,))
    for y in range(ht):
        for x in range(wd):
            c = shade(BRASS, 1.1 - 0.2 * y / ht)
            c = shade(c, 1 + (h32(y, x // 9, seed) - 0.5) * 0.06)
            if time == NOW:
                c = mix(c, (112, 94, 66), 0.45 + 0.25 * vn2(x, y, 8, seed + 1, 64))
                if blackened:
                    c = mix(c, (44, 38, 32), 0.75)
            if y == 0 or x == 0:
                c = shade(c, 1.3)
            elif y == ht - 1 or x == wd - 1:
                c = shade(c, 0.6)
            im.set(x, y, c)
    ink = INK if not blackened else (168, 146, 98)
    if time == NOW and not blackened:
        ink = (40, 32, 24)
    hh = sum(5 * s for s in scales) + gap * (len(lines) - 1)
    y = (ht - hh) // 2
    for s, sc in zip(lines, scales):
        text(im, s, (wd - text_width(s, sc)) // 2, y, ink, sc)
        y += 5 * sc + gap
    for sx, sy in ((2, 2), (wd - 3, 2), (2, ht - 3), (wd - 3, ht - 3)):
        im.set(sx, sy, BRASS_D if time != NOW else (60, 52, 40))
        im.set(sx + 1, sy, BRASS_HI if time != NOW else (110, 96, 70))
    return im


def plated(wd, ht, lines, scales, time, seed, gap=3, border=3, blackened=False):
    """A brass plate on its back board (RGBA)."""
    im = back_img(wd + 2 * border, ht + 2 * border, time)
    pl = brass_img(wd, ht, lines, scales, time, seed, gap, blackened)
    for y in range(ht):
        for x in range(wd):
            im.px[(y + border) * im.w + x + border] = pl.px[y * wd + x]
    return im


def paste(w, im, c1, ztop, ang=0.0, pivot=None):
    """An image onto the wall, its top-left at column c1, height ztop; turned by `ang` (radians, clockwise as
    seen) about `pivot` (image coordinates)."""
    if not ang:
        w.paste(im, c1, ztop)
        return
    px, py = pivot or (im.w / 2, 0)
    ca, sa = math.cos(ang), math.sin(ang)
    R = int(math.hypot(im.w, im.h)) + 2
    for dy in range(-R, R):
        for dx in range(-R, R):
            ix = ca * dx + sa * dy + px
            iy = -sa * dx + ca * dy + py
            if 0 <= ix < im.w and 0 <= iy < im.h:
                p = im.px[int(iy) * im.w + int(ix)]
                if p[3]:
                    w.at(int(c1 + px + dx), int(ztop - py - dy), p[:3])


def shadow(w, c1, ztop, c2, zbot, a=0.35):
    w.rect(c1 + 1, ztop - 1, c2 + 1, zbot - 1, (20, 16, 12), a)


def foxing(w, c1, ztop, c2, zbot, seed, n=None, col=(150, 110, 60)):
    """Brown spots on old paper."""
    r = random.Random(seed)
    for _ in range(n or max(4, (c2 - c1) * (ztop - zbot) // 90)):
        w.disc(r.uniform(c1 + 1, c2 - 1), r.uniform(zbot + 1, ztop - 1), r.uniform(0.6, 2.2), col, r.uniform(0.25, 0.5))


def crack(w, c, ztop, zbot, seed, col=(236, 236, 228)):
    r = random.Random(seed)
    for z in range(ztop, zbot, -1):
        c += r.choice((-1, 0, 0, 1))
        w.at(c, z, col, 0.8)


def p_letter(w, spec, time):
    letter, z = spec["letter"], spec.get("z", 96)
    cx = w.w // 2
    if time == BEFORE:                                         # painted white in a black square: a mason's mark
        c1, c2, zt, zb = cx - 22, cx + 22, z + 56, z + 10
        for c in range(c1, c2):
            for zz in range(zb + 1, zt + 1):
                edge = min(c - c1, c2 - 1 - c, zz - zb - 1, zt - zz)
                if edge > 1 or h32(c, zz, 501) > 0.3:
                    w.at(c, zz, jt((30, 28, 26), c // 3, zz // 5, 502, 0.08))
        lw = text_width(letter, 5)
        w.text(letter, cx - lw // 2, zt - 6, (236, 234, 224), 5)
        w.centre(FRAME_WORD, cx, zt - 36, (236, 234, 224), 1)
        return
    im = plated(40, 42, (letter, FRAME_WORD), (5, 1), time, 503 + ord(letter), gap=6, blackened=time == NOW)
    shadow(w, cx - 23, z + 58, cx + 23, z + 12)
    if time == THEN:
        paste(w, im, cx - 23, z + 58)
    else:                                                      # blackened, a corner loose (the back stays)
        back = back_img(46, 48, time)
        paste(w, back, cx - 23, z + 58)
        pl = brass_img(40, 42, (letter, FRAME_WORD), (5, 1), time, 503 + ord(letter), 6, True)
        left = ord(letter) % 2
        paste(w, pl, cx - 20, z + 55, ang=0.16 if left else -0.16, pivot=(2, 2) if left else (37, 2))


def p_notice(w, spec, time):
    """A card in a black frame with brass corners: ON TEST. / DO NOT / REMOVE., a small A in a ring; NOW foxed and
    faded, the frame askew, a corner gone."""
    z, lines = spec.get("z", 96), list(spec["lines"])
    cx = w.w // 2
    wd, ht = 58, 54
    im = Img(wd, ht, (30, 26, 24, 255))
    card = PAPER if time == THEN else PAPER_N
    im.rect(3, 3, wd - 3, ht - 3, card)
    ink = INK if time == THEN else (96, 76, 56)
    y = 17
    for s in lines:
        text(im, s, (wd - text_width(s, 1)) // 2, y, ink, 1)
        y += 10
    for x in range(10, 48):                                    # the rule under the heading
        im.set(x, 24, OXB if time == THEN else (150, 110, 90))
    im.disc(9, 9, 4.2, ink)
    im.disc(9, 9, 3.2, card)
    text(im, spec.get("letter", "A"), 7, 7, ink, 1)
    corners = ((0, 0, 1, 1), (wd - 1, 0, -1, 1), (0, ht - 1, 1, -1), (wd - 1, ht - 1, -1, -1))
    for k, (x0, y0, dx, dy) in enumerate(corners):
        if time == NOW and k == 3:
            continue
        for i in range(6):
            for j in range(2):
                im.set(x0 + dx * i, y0 + dy * j, BRASS if time == THEN else BRASS_N)
                im.set(x0 + dx * j, y0 + dy * i, BRASS if time == THEN else BRASS_N)
    if time == NOW:
        r = random.Random(511)
        for _ in range(18):
            im.disc(r.uniform(4, wd - 4), r.uniform(4, ht - 4), r.uniform(0.5, 1.8), (166, 128, 80, 255))
    if time == THEN:
        shadow(w, cx - 29, z + 62, cx + 29, z + 8)
        paste(w, im, cx - 29, z + 62)
    else:
        paste(w, im, cx - 29, z + 60, ang=0.1, pivot=(2, 2))


def ticks(w, c1, c2, z, n, ink):
    """A row of tallies, n days: strokes in fives (four up, the fifth across), 4 high."""
    x = c1
    for k in range(n):
        if k % 5 == 4:
            w.line(x - 9, z - 3, x - 1, z, ink)
            x += 3
            continue
        if x >= c2:
            break
        w.rect(x, z, x + 1, z - 4, ink)
        x += 2


def scrawl(w, c1, z, ln, ink, seed):
    """A signature: a looping line."""
    r = random.Random(seed)
    last = None
    for i in range(ln * 3):
        t = i / 3
        x = c1 + t + 1.6 * math.sin(t * 1.7 + r.random() * 0.3)
        y = z + 2.2 * math.sin(t * 1.1) * (1 if t < ln * 0.7 else 0.4)
        p = (int(round(x)), int(round(y)))
        if p != last:
            w.at(*p, ink)
            last = p


def p_record(w, spec, time):
    """The count: a ledger page under glass in an oak frame (the heading, the days on test, rows of ticks, a
    signature); NOW foxed, the ink brown, the last lines blank."""
    lines = spec["lines"]
    cx = w.w // 2
    c1, c2, zt, zb = 1, w.w - 1, 172, 82
    shadow(w, c1, zt, c2, zb, 0.45)
    oak = OAK if time == THEN else OAK_N
    w.rect(c1, zt, c2, zb, oak)
    w.frame(c1, zt, c2, zb, shade(oak, 1.3), 1)
    w.rect(c1 + 1, zb + 2, c2, zb + 1, shade(oak, 0.6))
    paper = PAPER if time == THEN else PAPER_N
    p1, p2, pt, pb = c1 + 2, c2 - 2, zt - 3, zb + 3
    w.rect(p1, pt, p2, pb, paper)
    rule = (196, 160, 150) if time == THEN else (178, 150, 120)
    for c in (p1 + 4, p1 + 6):
        w.rect(c, pt, c + 1, pb, rule)                        # the margin's double rule
    for z in range(pt - 20, pb, -7):
        w.rect(p1 + 1, z, p2 - 1, z - 1, mix(paper, (150, 170, 180), 0.3))    # faint feint
    ink = INK if time == THEN else (104, 78, 52)
    w.centre(lines[0], cx, pt - 3, ink, 1)
    w.rect(cx - 22, pt - 10, cx + 22, pt - 11, ink)
    w.centre(lines[1], cx, pt - 14, ink, 1)
    count = lines[2] if time == THEN else "12 784"
    w.centre(count, cx, pt - 23, ink, 2)
    rows = 5 if time == THEN else 2
    for k in range(5):
        z = pt - 38 - k * 7
        if k < rows:
            ticks(w, p1 + 10, p2 - 3, z, 30 if k < rows - 1 or time == THEN else 12, ink)
    if time == THEN:
        scrawl(w, p2 - 28, pb + 6, 22, ink, 521)
        for c in range(p1, p2):                                 # the glass's sheen
            z = pt - (c - p1) * 2
            for d in range(3):
                w.at(c, z - d, (255, 255, 250), 0.18)
    else:
        foxing(w, p1, pt, p2, pb, 522)
        crack(w, cx + 12, pt, pb, 523)


def p_plan(w, spec, time):
    plan, title = spec["plan"], spec["title"]
    if time == BEFORE:                                         # a signwriter's board: oxblood, cream and gilt
        c1, c2, zt, zb = 3, w.w - 3, 206, 60
        shadow(w, c1, zt, c2, zb, 0.45)
        w.rect(c1, zt, c2, zb, (40, 32, 28))
        w.rect(c1 + 2, zt - 2, c2 - 2, zb + 2, OXB)
        gilt = (222, 186, 100)
        w.frame(c1 + 4, zt - 4, c2 - 4, zb + 4, gilt, 1)
        cx = w.w // 2
        w.centre(title[0], cx, zt - 8, (236, 226, 196), 1)
        w.centre(title[1], cx, zt - 16, gilt, 1)
        w.rect(cx - 40, zt - 24, cx + 40, zt - 25, gilt)
        draw_plan(w, plan, c1 + 9, zt - 28, c2 - 9, zb + 18, (236, 226, 196), faint=(190, 150, 120), letters=OXB)
        w.centre(title[2], cx, zb + 13, gilt, 1)
        for c in (c1 + 8, c2 - 9):
            w.disc(c, zt - 8, 1.3, (60, 50, 40))
        return
    c1, c2, zt, zb = 3, w.w - 3, 214, 104                      # an ink-and-wash drawing in an oak frame
    shadow(w, c1, zt, c2, zb, 0.45)
    oak = OAK if time == THEN else OAK_N
    w.rect(c1, zt, c2, zb, oak)
    w.frame(c1, zt, c2, zb, shade(oak, 1.3), 1)
    paper = PAPER if time == THEN else PAPER_N
    w.rect(c1 + 4, zt - 4, c2 - 4, zb + 4, paper)
    ink = (58, 42, 30) if time == THEN else (112, 86, 60)
    wash = mix(paper, (196, 160, 110), 0.35)
    w.rect(c1 + 10, zt - 20, c2 - 10, zb + 9, wash)            # the wash laid under the drawing
    w.centre(title[0], w.w // 2, zt - 8, ink, 1)
    w.rect(c1 + 14, zt - 15, c2 - 14, zt - 16, ink)
    draw_plan(w, plan, c1 + 10, zt - 20, c2 - 10, zb + 9, ink, faint=mix(ink, paper, 0.45), letters=wash)
    if time == NOW:
        foxing(w, c1 + 4, zt - 4, c2 - 4, zb + 4, 531)
        for c in range(c2 - 34, c2 - 4):                       # a corner torn away to the mount's back
            for z in range(zb + 4, zb + 4 + (c - (c2 - 34)) // 2):
                w.at(c, z, (110, 92, 70))
        crack(w, c1 + 30, zt - 4, zb + 4, 532)


def p_name(w, spec, time):
    im = plated(w.w - 18, 26, spec["lines"], (1, 1), time, 541, gap=6, border=4)
    shadow(w, 5, 192, 5 + im.w, 192 - im.h, 0.4)
    paste(w, im, 5, 192, ang=0 if time == THEN else 0.04, pivot=(3, 3))


def p_sign(w, spec, time):
    s = spec["lines"][0]
    sc = 2 if text_width(s, 2) + 16 <= w.w else 1
    wd = min(w.w - 8, text_width(s, sc) + 12)
    ht = 5 * sc + 10
    z = spec.get("z", 0)
    ztop = z + (78 if z > 100 else 170)
    if z >= 150:                                               # on an upper over a way: low on it
        ztop = z + 6 + ht + 30
    im = plated(wd, ht, (s,), (sc,), time, 551 + len(s))
    c1 = (w.w - im.w) // 2
    shadow(w, c1, ztop, c1 + im.w, ztop - im.h)
    paste(w, im, c1, ztop)


def gauge(w, gx, gz, time, k):
    w.disc(gx, gz, 11, BRASS_D if time == THEN else shade(BRASS_N, 0.7))
    w.disc(gx, gz, 10, BRASS if time == THEN else BRASS_N)
    w.disc(gx, gz, 8.4, (238, 230, 206) if time == THEN else (196, 176, 136))
    ink = INK if time == THEN else (90, 72, 52)
    for a in range(0, 271, 45):
        t = math.radians(225 - a)
        w.at(int(gx + 7 * math.cos(t)), int(gz + 7 * math.sin(t)), ink)
    ang = math.radians(225 - (70 + 60 * k)) if time == THEN else math.radians(225)
    w.line(gx, gz, gx + 6 * math.cos(ang), gz + 6 * math.sin(ang), ink)
    if time == THEN:
        w.at(int(gx - 4), int(gz + 4), (255, 255, 255))


def p_pump(w, spec, time):
    """Three gauges on a mahogany back bound in brass, KEEP DRY on a brass plate."""
    F = spec.get("z", -120)
    c1, c2, zt, zb = 12, w.w - 12, F + 86, F + 10
    shadow(w, c1, zt, c2, zb, 0.4)
    back = BACK if time == THEN else BACK_N
    for c in range(c1, c2):
        for z in range(zb + 1, zt + 1):
            w.at(c, z, grain(back, c, z, 561, 0.06))
    w.frame(c1, zt, c2, zb, BRASS if time == THEN else BRASS_N, 2)
    w.rect(c1, zt, c2, zt - 1, BRASS_HI if time == THEN else shade(BRASS_N, 1.15))
    for k in range(3):
        gx, gz = c1 + 18 + k * 34, zt - 22
        w.rect(gx - 1, gz - 10, gx + 2, zb + 2, BRASS_D if time == THEN else shade(BRASS_N, 0.8))   # its pipe
        gauge(w, gx, gz, time, k)
    im = brass_img(64, 13, spec["lines"], (1,), time, 562)
    paste(w, im, w.w // 2 - 32, zb + 22)
    if time == NOW:
        crack(w, c1 + 52 - 6, zt - 13, zt - 31, 563)


def arrow(w, cx, zmid, d, col, size=4):
    for i in range(size):
        w.rect(cx + d * i, zmid + size - 1 - i, cx + d * i + 1, zmid - size + 1 + i, col)
    w.rect(min(cx, cx - d * size * 2), zmid + 1, max(cx, cx - d * size * 2) + 1, zmid - 1, col)


def p_valve(w, spec, time):
    F = spec.get("z", 128)
    zt = F + 92
    im = plated(48, 22, spec["lines"], (1, 1), time, 571, gap=4)
    shadow(w, 5, zt, 5 + im.w, zt - im.h)
    paste(w, im, 5, zt)
    strip = brass_img(40, 12, ("",), (1,), time, 572)
    paste(w, strip, 12, zt - 32)
    arrow(w, 18, zt - 38, -1, INK if time == THEN else (44, 36, 28), 4)    # to the lever, on the viewer's left


def p_hoist(w, spec, time):
    F = spec.get("z", 80)
    im = plated(w.w - 16, 34, spec["lines"], (2, 1), time, 581, gap=5, border=4)
    zt = F + 98
    shadow(w, 4, zt, 4 + im.w, zt - im.h, 0.4)
    paste(w, im, 4, zt)


def p_chart(w, spec, time):
    """The look's wall chart: n 1 a year planner (twelve months of days, the days gone crossed off), n 2 a month's
    calendar on a card, each day struck through; NOW brown, the lower half torn away."""
    n = spec.get("n", 1)
    paper = (236, 228, 204) if time == THEN else (190, 160, 112)
    ink = INK if time == THEN else (100, 74, 50)
    mark = OXB if time == THEN else (130, 86, 64)
    if n == 1:
        c1, c2, zt, zb = 10, w.w - 10, 200, 104
    else:
        c1, c2, zt, zb = 12, w.w - 12, 206, 100
    keep = zb if time == THEN else (zt + zb) // 2 + 4
    shadow(w, c1, zt, c2, keep, 0.4)
    for c in range(c1, c2):
        bottom = keep + (int(7 * h32(c // 3, 1, 591) + 3 * math.sin(c / 5.0)) if time == NOW else 0)
        for z in range(bottom + 1, zt + 1):
            w.at(c, z, paper)
    w.rect(c1, zt, c2, zt - 9, OXB if time == THEN else (150, 108, 86))
    cx = (c1 + c2) // 2
    if n == 1:
        w.centre("YEAR", cx, zt - 2, paper, 1)
        months = "JFMAMJJASOND"
        gone = 8                                                # the months crossed off
        for m in range(12):
            z = zt - 13 - m * 7
            if z - 6 <= keep:
                break
            w.text(months[m], c1 + 2, z, ink, 1)
            for d in range(31):
                x = c1 + 9 + d * 3
                if x + 2 >= c2:
                    break
                w.at(x, z - 6, mix(paper, ink, 0.4))
                if m < gone or (m == gone and d < 17):
                    w.at(x, z - 1, mark)
                    w.at(x + 1, z - 2, mark)
                    w.at(x + 1, z - 3, mark)
                    w.at(x + 2, z - 4, mark)
    else:
        w.centre("OCTOBER", cx, zt - 2, paper, 1)
        for d in range(31):
            col, row = (d + 3) % 7, (d + 3) // 7
            x = c1 + 3 + col * 14
            z = zt - 13 - row * 15
            if z - 10 <= keep:
                continue
            s = str(d + 1)
            w.text(s, x + (12 - text_width(s, 1)) // 2, z - 2, ink, 1)
            if d < 23:
                w.line(x, z - 10, x + 11, z - 1, mark)              # struck through
    w.rect(cx - 1, zt + 3, cx + 2, zt, BRASS if time == THEN else BRASS_N)    # its nail
    if time == NOW:
        foxing(w, c1, zt, c2, keep + 6, 592)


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


def book(im, x, y, w, h, cover, page=PAPER):
    """An open book seen from the front and above: two pages, a cover's edge."""
    im.rect(x - 1, y + h - 1, x + w + 1, y + h + 1, cover)
    im.rect(x, y, x + w // 2, y + h, page)
    im.rect(x + w // 2, y, x + w, y + h, shade(page, 0.92))
    im.rect(x + w // 2, y, x + w // 2 + 1, y + h, shade(page, 0.6))
    for k in range(2, h - 1, 2):
        im.rect(x + 2, y + k, x + w // 2 - 2, y + k + 1, (150, 140, 120))
        im.rect(x + w // 2 + 2, y + k, x + w - 2, y + k + 1, (150, 140, 120))


def s_watcher(time):
    """BEFORE a folding table with an open book and a stool under a small canvas shade; THEN an oak lectern with
    an open ledger and a brass lamp; NOW the lectern fallen, the book swollen."""
    if time == BEFORE:
        im = sprite_img(48, 74)
        pole = (120, 92, 60)
        for x in (3, 44):
            im.rect(x, 8, x + 2, 74, pole)
        canvas = (226, 216, 186)
        for y in range(4, 13):
            im.rect(1, y, 47, y + 1, shade(canvas, 1.05 - (y - 4) * 0.02))
        for x in range(1, 47):                                  # the valance, scalloped
            d = 2 + int(2 * abs(math.sin(x * math.pi / 6)))
            im.rect(x, 13, x + 1, 13 + d, shade(canvas, 0.82))
        im.rect(1, 4, 47, 5, shade(canvas, 0.7))
        wood = WOOD
        im.rect(8, 44, 38, 47, wood)                            # the folding table
        im.rect(8, 47, 38, 48, shade(wood, 0.6))
        line(im, 11, 48, 33, 73, shade(wood, 0.8), 2)
        line(im, 33, 48, 11, 73, shade(wood, 0.8), 2)
        book(im, 12, 39, 20, 5, OXB)
        im.rect(36, 58, 46, 60, shade(wood, 0.9))              # the stool
        line(im, 37, 60, 39, 73, shade(wood, 0.7), 1)
        line(im, 45, 60, 43, 73, shade(wood, 0.7), 1)
        return im, (24, 73)
    if time == THEN:
        im = sprite_img(44, 74)
        oak, hi = OAK, OAK_L
        im.rect(8, 68, 36, 73, oak)                             # the foot
        im.rect(8, 68, 36, 69, hi)
        im.rect(18, 30, 26, 68, oak)                            # the post
        im.rect(18, 30, 20, 68, hi)
        im.rect(23, 40, 26, 66, shade(oak, 0.75))
        for y in range(20, 31):                                 # the sloped desk
            x1, x2 = 6 + (30 - y) // 3, 38 - (30 - y) // 3
            im.rect(x1, y, x2, y + 1, shade(oak, 0.9 + 0.02 * (y - 20)))
        im.rect(5, 30, 39, 32, shade(hi, 1.1))
        book(im, 9, 21, 26, 7, OXB)                             # the ledger, open
        im.rect(34, 6, 36, 22, BRASS_D)                         # the lamp's stem
        im.rect(28, 4, 42, 8, BRASS)                            # its shade, brass
        im.rect(28, 4, 42, 5, BRASS_HI)
        im.rect(30, 8, 40, 9, (255, 236, 170))                  # its light
        return im, (22, 73)
    im = sprite_img(58, 30)                                     # NOW: fallen
    oak = OAK_N
    im.rect(4, 20, 50, 26, oak)                                 # the post, lying
    im.rect(4, 20, 50, 21, shade(oak, 1.15))
    im.rect(48, 10, 54, 29, shade(oak, 0.85))                   # the foot, on its edge
    for x in range(2, 16):                                      # the desk, tilted
        im.rect(x, 8 + (x - 2) // 2, x + 1, 20, shade(oak, 0.92))
    sw = (190, 172, 136)
    for k in range(5):                                          # the book, swollen: a fat block of waved leaves
        y = 18 + k * 2
        for x in range(18, 40):
            yy = y + int(1.5 * math.sin(x * 0.7 + k))
            im.set(x, yy, shade(sw, 0.9 + 0.04 * k))
            im.set(x, yy + 1, shade(sw, 0.75))
    im.rect(17, 27, 41, 29, (110, 80, 62))
    im.rect(44, 4, 46, 12, BRASS_N)                             # the lamp, down
    im.rect(40, 2, 50, 5, shade(BRASS_N, 0.9))
    return im, (28, 29)


def s_heap(time):
    im = sprite_img(52, 42)
    if time == BEFORE:                                          # a stack of bricks and a hod
        for row in range(6):
            y = 40 - (row + 1) * 4
            off = 2 if row % 2 else 0
            for k in range(4):
                x = 2 + off + k * 9
                c = jt(BRICK, k, row, 601, 0.12)
                im.rect(x, y, x + 8, y + 3, c)
                im.rect(x, y, x + 8, y + 1, shade(c, 1.15))
                im.rect(x, y + 3, x + 8, y + 4, (190, 180, 160))
        line(im, 44, 41, 48, 6, (120, 90, 60), 2)               # the hod's pole
        for y in range(6, 16):                                  # its trough
            x1, x2 = 40 + (y - 6) // 2, 52 - (y - 6) // 2
            im.rect(x1, y, x2, y + 1, shade(WOOD, 0.9 + 0.02 * (y - 6)))
        im.rect(41, 4, 52, 6, jt(BRICK, 1, 9, 602, 0.1))
        return im, (26, 41)
    if time == THEN:                                            # deed boxes and a crate of ledgers
        for x, y, w_, h in ((2, 24, 22, 17), (26, 22, 22, 19), (8, 8, 20, 16)):
            im.rect(x, y, x + w_, y + h, (34, 32, 32))
            im.rect(x, y, x + w_, y + 1, (90, 86, 84))
            im.rect(x + 2, y + 2, x + w_ - 2, y + 3, (170, 140, 70))
            im.rect(x + w_ // 2 - 3, y + 5, x + w_ // 2 + 3, y + 6, BRASS)
            im.rect(x + w_ // 2 - 3, y + 8, x + w_ // 2 + 3, y + 12, (226, 214, 184))
        im.rect(30, 8, 50, 22, WOOD)                            # the crate
        for k in range(5):
            im.rect(32 + k * 3, 10, 34 + k * 3, 21, (OXB, (84, 56, 36), (150, 108, 62))[k % 3])
        im.rect(30, 8, 50, 10, shade(WOOD, 1.15))
        im.rect(30, 20, 50, 22, shade(WOOD, 0.8))
        return im, (26, 41)
    r = random.Random(603)                                      # rotten boxes and brick rubble
    for _ in range(80):
        x, y = r.uniform(4, 48), r.uniform(18, 40)
        if (x - 26) ** 2 / 480 + (y - 42) ** 2 / 520 > 1:
            continue
        col = r.choice((BRICK_N, shade(BRICK_N, 0.8), (160, 96, 72), (128, 82, 62), (112, 90, 70)))
        im.disc(x, y, r.uniform(1.2, 3.2), col)
    im.rect(6, 20, 24, 34, (70, 58, 50))                        # a deed box, burst
    im.rect(6, 20, 24, 21, (104, 90, 78))
    line(im, 24, 20, 30, 14, (90, 76, 64), 1)
    for k in range(6):                                          # its papers, brown
        im.rect(28 + k * 3, 30 - k, 32 + k * 3, 33 - k, (164, 132, 90))
    return im, (26, 41)


def s_barrow(time):
    if time == BEFORE:                                          # a wooden wheelbarrow
        im = sprite_img(52, 40)
        for y in range(10, 26):
            x1, x2 = 6 + (y - 10) // 2, 40 - (y - 10) // 3
            c = shade(WOOD, 0.86 + 0.25 * ((y - 10) % 5 == 0))
            im.rect(x1, y, x2, y + 1, c)
        im.rect(6, 10, 41, 11, shade(WOOD, 1.2))
        im.disc(12, 31, 7.5, (60, 50, 40))                      # the wheel, iron-tyred
        im.disc(12, 31, 6, WOOD)
        for a in range(0, 360, 60):
            t = math.radians(a)
            line(im, 12, 31, 12 + 6 * math.cos(t), 31 + 6 * math.sin(t), shade(WOOD, 0.7))
        im.disc(12, 31, 1.5, (60, 50, 40))
        line(im, 34, 24, 51, 14, shade(WOOD, 0.85), 2)          # the handles
        line(im, 38, 26, 40, 39, shade(WOOD, 0.7), 2)           # a leg
        return im, (26, 39)
    if time == THEN:                                            # a library trolley of ledgers
        im = sprite_img(50, 50)
        oak = OAK
        im.rect(4, 4, 8, 46, oak)
        im.rect(42, 4, 46, 46, oak)
        im.rect(4, 4, 46, 6, OAK_L)
        for yb in (24, 44):
            im.rect(4, yb, 46, yb + 3, OAK_L)
            r = random.Random(yb)
            x = 9
            while x < 41:
                wd = r.choice((3, 4, 5))
                top = yb - r.randint(12, 17)
                c = r.choice((OXB, (84, 56, 36), (150, 108, 62), (44, 38, 36), (196, 178, 136)))
                im.rect(x, top, min(41, x + wd), yb, c)
                im.rect(x, top + 2, min(41, x + wd), top + 3, (214, 182, 98))
                x += wd + 1
        for x in (6, 44):
            im.disc(x, 48, 2, (30, 30, 30))
        return im, (25, 49)
    im = sprite_img(56, 36)                                     # NOW: the trolley on its side, ledgers spilled
    oak = OAK_N
    im.rect(2, 22, 54, 26, oak)
    im.rect(2, 4, 6, 26, shade(oak, 0.9))
    im.rect(30, 8, 34, 26, shade(oak, 0.8))                     # a shelf snapped
    r = random.Random(611)
    for _ in range(9):
        x, y = r.uniform(6, 50), r.uniform(26, 33)
        c = lift(r.choice((OXB_N, (130, 104, 80), (170, 140, 100), (110, 100, 92))), 0.05)
        im.rect(int(x), int(y), int(x) + 7, int(y) + 3, c)
        im.rect(int(x), int(y), int(x) + 7, int(y) + 1, (196, 180, 140))
    im.disc(4, 3, 2, (60, 56, 52))
    return im, (28, 35)


SPRITES = {"watcher": s_watcher, "heap": s_heap, "barrow": s_barrow}
