"""MAP33's detail pass, part 2's art (tools/detail33_p2.py places it): its slots, joined to tools/gfx_detail33.py's
at the end of that module (SLOTS, FLATS, WALLS, FLAT) and painted for every look in the look's palette
(gfx_detail33.PAL). The names end in 2 so that they never clash with part 1's or part 3's. Nothing here is yellow,
green, red, blue, violet or pink (the parts' and the doors' colours): hazard stripes are white on black.
"""
import math

import gfx_detail33 as D3
from gfx_power import h32, jit, mix, shade

SLOTS = {
    "L2": dict(w=96, what="three steel lockers in a niche: louvres, handles, number plates"),
    "K2": dict(w=128, what="a tool rack in a niche: a pegboard with spanners, hammers, files, a saw"),
    "N2": dict(w=64, what="the workshop's north light: the glazed face of a roof bay (lit panes, glazing bars)"),
    "E2": dict(w=64, what="a lineshaft's belt down to a lathe: a middle texture with holes, its axis at column 0"),
    "R2": dict(w=256, what="a yard's wall drawn up over its sky to `top`: the wall as it is to 448, above it the "
                           "turbine hall's side (cladding, tall window bands)"),
    "G2": dict(w=128, what="the travelling crane's girder: a plate girder's side (256 to 312)"),
    "H2": dict(w=96, what="the crane's crab: the hoist's housing, SWL 30 T, the hook block under it (240 to 320)"),
    "J2": dict(w=64, what="a crane rail's beam along the turbine hall's wall: an I-beam's face"),
    "P2": dict(w=128, what="the middle yard's pipe bridge: two mains on a lattice (288 to 336)"),
}
FLATS = {
    "Q2": "the north light's glazing seen from below: lit panes in glazing bars",
    "C2": "steel chequer plate", "V2": "a cable trench's cover plates", "Y2": "a white walkway line",
    "D2": "a pump's concrete pad",
}

# the part's palette helpers ----------------------------------------------------------------------------------------
_lk = D3._lk


def _steel(P, look):
    return mix(P["metal"], P["plaster"], 0.3) if _lk(look) != 3 else shade(P["metal"], 1.1)


# =====================================================================================================================
# walls
# =====================================================================================================================
def w_L2(w, look, P, **_):
    body = _steel(P, look)
    top, bot = w.z0, w.bot
    H = top - bot

    def f(x, z):
        u = x % 32
        c = jit(shade(body, 0.95 + 0.06 * h32(x // 32, 0, 201)), x // 2, z // 3, 202, 0.03)
        if u in (0, 31) or z > top - 3 or z <= bot + 3:
            return shade(P["dark"], 0.9)
        if u == 1:
            return shade(c, 0.75)
        if u == 30:
            return shade(c, 1.15)
        dz = top - z
        if 10 <= dz <= 26 and 7 <= u <= 24 and dz % 4 < 2:          # the louvres at the top
            return shade(c, 0.55)
        if 0 <= z - bot - 8 <= 12 and 7 <= u <= 24 and (z - bot) % 4 < 2:   # and at the foot
            return shade(c, 0.55)
        if 24 <= u <= 26 and abs(z - (bot + H * 0.55)) <= 7:        # the handle
            return shade(P["metal2"], 0.8 if u == 26 else 1.15)
        if 9 <= u <= 21 and 34 <= dz <= 40:                          # the number plate
            return (226, 222, 206) if u not in (9, 21) and dz not in (34, 40) else shade(P["dark"], 1.2)
        return c
    w.fill(top, bot, f)
    for k in range(3):                                              # numbers on the plates
        w.text(str(k + 1 + 3 * int(h32(w.shift, 0, 203) * 5)), 13 + 32 * k, top - 35, shade(P["dark"], 0.8))


def w_K2(w, look, P, **_):
    top, bot = w.z0, w.bot
    board = shade(P["wood"], 0.8)

    def f(x, z):
        c = jit(board, x // 6, z // 6, 204, 0.05)
        if x % 8 == 4 and (z - bot) % 8 == 4:
            return shade(c, 0.55)                                   # the pegboard's holes
        if x < 2 or x > 125 or z > top - 3 or z <= bot + 2:
            return shade(P["dark"], 1.0)
        return c
    w.fill(top, bot, f)
    steel = mix(P["metal"], (200, 200, 196), 0.45)
    white = (222, 220, 210)
    zt = top - 12
    for k, x0 in enumerate(range(8, 60, 9)):                        # spanners, longest first
        ln = 62 - 6 * k
        w.rect(x0 - 1, zt + 1, x0 + 4, zt - ln - 1, white)          # (their painted shadows)
        w.rect(x0, zt, x0 + 3, zt - ln, steel)
        w.rect(x0 - 2, zt, x0 + 5, zt - 6, steel)
        w.rect(x0, zt - 1, x0 + 3, zt - 4, shade(board, 0.8))      # the open jaw
        w.disc(x0 + 1.5, zt - ln, 3.2, steel)
    for k, x0 in enumerate((70, 84)):                               # hammers
        w.rect(x0 + 3, zt - 4, x0 + 6, zt - 54, shade(P["wood"], 1.25))
        w.rect(x0 - 2, zt, x0 + 11, zt - 9, shade(P["metal"], 0.8))
    for x0 in (100, 106, 112):                                      # files
        w.rect(x0, zt, x0 + 3, zt - 50, shade(steel, 0.85))
        w.rect(x0, zt - 50, x0 + 3, zt - 64, shade(P["wood"], 1.2))
    zs = bot + 44                                                   # a saw along the foot
    for x in range(10, 96):
        hgt = 14 - (x - 10) * 6 // 86
        w.rect(x, zs, x + 1, zs - hgt, steel)
        if x % 4 == 0:
            w.at(x, zs - hgt - 1, steel)
    w.rect(96, zs + 4, 118, zs - 18, shade(P["wood"], 1.2))
    w.rect(101, zs - 4, 113, zs - 11, board)
    for x0 in range(10, 120, 22):                                   # a row of screwdrivers' handles
        w.rect(x0, bot + 20, x0 + 5, bot + 8, shade(P["wood"], 1.35))
        w.rect(x0 + 2, bot + 8, x0 + 3, bot + 4, steel)


def w_N2(w, look, P, **_):
    top, bot = w.z0, w.bot

    def f(x, z):
        if z > top - 2 or z <= bot + 2:
            return shade(P["metal"], 0.7)
        if x % 16 in (0, 1):
            return shade(P["metal"], 0.85 if x % 16 == 0 else 1.05)
        t = (z - bot) / max(1, top - bot)
        return jit(shade(P["lit"], 0.78 + 0.2 * t + 0.06 * h32(x // 16, 0, 205)), x // 3, z // 3, 206, 0.03)
    w.fill(top, bot, f)


def w_E2(w, look, P, **_):
    """The belt: transparent but for a pulley on the shaft (its middle at column 0, the axis of a symmetric
    picture, so that both sides of the line show the same), the belt's two runs, the lathe's cone pulley."""
    for i in range(len(w.im.px)):
        w.im.px[i] = [0, 0, 0, 0]
    top, bot = w.z0, w.bot
    belt = (104, 72, 46)
    zt, zb = top - 16, bot + 36
    for cx in (0, 64):
        w.disc(cx, zt, 12, shade(P["metal2"], 0.9))
        w.disc(cx, zt, 4, shade(P["dark"], 1.0))
        w.disc(cx, zb, 9, shade(P["metal"], 1.1))
        w.disc(cx, zb, 3, shade(P["dark"], 1.0))
        w.rect(cx - 10, zb - 6, cx + 10, bot + 6, shade(P["metal"], 0.75))        # the headstock's box under it
    for a, b in ((11, 8), (53, 56)):
        w.line(a, zt, b, zb, belt, t=2)


def w_R2(w, look, P, top=640, F=0, part=1, damp=0, **_):
    D3.w_YL(w, look, P, top=448, F=F, part=part, damp=damp)
    if top <= 448:
        return
    clad, Wd = P["clad"], w.period
    w.fill(top, 448, lambda x, z: jit(shade(clad, 0.9 + 0.1 * ((x // 8) % 2) - (0.1 if x % 8 == 0 else 0)),
                                      x // 4, z // 4, 207, 0.03))
    w.fill(468, 448, lambda x, z: jit(shade(P["conc"], 1.0 if z != 467 else 1.2), x // 3, z // 3, 208, 0.04))
    z1, z2 = 488, top - 36                                          # the tall window bands
    for x0 in range(0, Wd, 64):
        w.rect(x0 + 8, z2 + 3, x0 + 56, z1 - 3, shade(P["dark"], 1.1))
        for x in range(x0 + 10, x0 + 54):
            for z in range(z1, z2):
                if (x - x0 - 10) % 11 in (0, 1) or (z - z1) % 36 in (0, 1):
                    c = shade(P["metal"], 0.8)
                else:
                    lit = h32((x - x0 - 10) // 11, (z - z1) // 36 + x0, 209) > 0.45
                    c = shade(P["lit"] if lit else P["glass"], (0.85 + 0.12 * (z - z1) / max(1, z2 - z1)) if lit else 1.2)
                w.at(x, z, c)
    w.fill(top, top - 14, lambda x, z: shade(P["metal"], 1.25 if z == top - 1 else 0.7 if z == top - 13 else 1.0))


def w_G2(w, look, P, **_):
    top, bot = w.z0, w.bot
    base = mix(P["metal2"], P["metal"], 0.4)

    def f(x, z):
        if z > top - 5 or z <= bot + 5:
            c = shade(base, 0.72 if z in (top - 4, bot + 5) else 0.85)
            return shade(c, 1.25) if x % 16 == 8 and z in (top - 2, bot + 2) else c
        if x % 32 < 4:
            return shade(base, 1.12 if x % 32 == 1 else 0.95)       # a stiffener
        c = jit(base, x // 3, z // 3, 210, 0.035)
        if (x % 32 == 8 or x % 32 == 28) and (z - bot) % 8 == 4:
            c = shade(c, 1.25)                                       # rivets
        return c
    w.fill(top, bot, f)


def w_H2(w, look, P, **_):
    top, bot = w.z0, w.bot
    body = shade(P["metal"], 1.05)
    w.fill(top, bot, lambda x, z: jit(shade(P["dark"], 0.8), x // 2, z // 2, 211, 0.05))   # its underframe
    zh = bot + 36                                                   # the housing over it
    w.rect(0, top, 96, zh, body)
    w.rect(0, top, 96, top - 3, shade(body, 1.25))
    w.rect(0, zh + 3, 96, zh, shade(body, 0.65))
    w.rect(6, top - 8, 34, zh + 8, shade(body, 0.85))               # the motor's cover, its louvres
    for z in range(zh + 10, top - 10, 4):
        w.rect(8, z + 1, 32, z, shade(body, 0.6))
    w.centre("SWL 30 T", 64, top - 12, (230, 228, 220))
    w.rect(40, zh + 12, 90, zh + 10, shade(body, 0.75))
    for cx in (30, 66):                                             # the ropes down to the block
        w.rect(cx, zh, cx + 2, bot + 22, shade(P["metal2"], 0.8))
    for x in range(24, 74):                                         # the hook block, striped white on black
        for z in range(bot + 8, bot + 24):
            w.at(x, z, (226, 224, 216) if ((x + z) // 6) % 2 else (34, 34, 32))
    w.rect(46, bot + 8, 52, bot + 2, shade(P["metal"], 0.9))        # the hook's shank and its curve
    w.ring(49, bot + 1, 3, 5, shade(P["metal"], 0.9))


def w_J2(w, look, P, z=None, **_):
    top, bot = w.z0, w.bot
    base = mix(P["metal2"], P["metal"], 0.45)

    def f(x, zz):
        if zz > top - 4:
            return shade(P["dark"], 1.1 if zz == top - 3 else 0.9)  # the rail on the beam
        if zz > top - 10 or zz <= bot + 6:
            return shade(base, 0.78 if zz in (top - 9, bot + 6) else 0.9)
        if x % 64 < 4:
            return shade(base, 1.1 if x % 64 == 1 else 0.95)
        c = jit(base, x // 3, zz // 3, 212, 0.035)
        if x % 16 == 10 and zz in (top - 14, bot + 10):
            c = shade(c, 1.3)
        return c
    w.fill(top, bot, f)


def w_P2(w, look, P, **_):
    top, bot = w.z0, w.bot
    w.fill(top, bot, lambda x, z: jit(shade(P["dark"], 0.9), x // 2, z // 2, 213, 0.05))
    for z in (top, bot + 4):                                        # the chords
        w.rect(0, z, 128, z - 4, shade(P["metal"], 1.0))
    for x0 in range(0, 128, 32):                                    # the lattice
        w.line(x0, top - 4, x0 + 16, bot + 4, shade(P["metal"], 0.9), t=2)
        w.line(x0 + 16, bot + 4, x0 + 32, top - 4, shade(P["metal"], 0.9), t=2)
    pipes = ((P["metal2"], top - 8, top - 22), (mix(P["wood"], P["metal"], 0.5), top - 25, bot + 7))
    for col, z1, z2 in pipes:                                       # two mains in front
        for z in range(z2, z1):
            t = (z - z2 + 0.5) / max(1, z1 - z2)
            for x in range(128):
                c = shade(col, 0.5 + 0.75 * math.sin(math.pi * t))
                if x % 128 in (60, 61, 62, 63):
                    c = shade(c, 1.2)                                # a flange
                w.at(x, z, c)


WALLS = {"L2": w_L2, "K2": w_K2, "N2": w_N2, "E2": w_E2, "R2": w_R2, "G2": w_G2, "H2": w_H2, "J2": w_J2,
         "P2": w_P2}
assert set(WALLS) == set(SLOTS)


# =====================================================================================================================
# flats
# =====================================================================================================================
def f_Q2(P):
    def f(x, y):
        if x % 32 in (0, 1) or y % 16 == 0:
            return shade(P["metal"], 0.8)
        return jit(shade(P["lit"], 0.9 + 0.08 * h32(x // 32, y // 16, 214)), x // 4, y // 4, 215, 0.03)
    return D3.flat(f)


def f_C2(P):
    base = shade(P["metal"], 0.95)

    def f(x, y):
        a, b = x % 8, y % 8
        odd = (x // 8 + y // 8) % 2
        lozenge = abs(a - b) <= 1 if not odd else abs(a + b - 7) <= 1
        c = shade(base, 1.22 if lozenge else 0.92)
        return jit(c, x // 2, y // 2, 216, 0.04)
    return D3.flat(f)


def f_V2(P):
    base = shade(P["metal"], 0.85)

    def f(x, y):
        if x % 32 in (0, 31) or y % 64 in (0, 63):
            return shade(P["dark"], 0.8)
        if (x % 32 - 16) ** 2 + (y % 64 - 10) ** 2 <= 5 or (x % 32 - 16) ** 2 + (y % 64 - 54) ** 2 <= 5:
            return shade(P["dark"], 0.6)                             # the lifting holes
        return jit(base, x // 2, y // 2, 217, 0.05)
    return D3.flat(f)


def f_Y2(P):
    return D3.flat(lambda x, y: jit((226, 224, 214), x, y, 218, 0.05) if h32(x, y, 219) > 0.06
                   else shade(P["conc"], 0.8))


def f_D2(P):
    def f(x, y):
        c = jit(shade(P["conc"], 1.08), x // 2, y // 2, 220, 0.06)
        if x % 32 == 0 or y % 32 == 0:
            c = shade(c, 0.72)
        return c
    return D3.flat(f)


FLAT = {"Q2": f_Q2, "C2": f_C2, "V2": f_V2, "Y2": f_Y2, "D2": f_D2}
assert set(FLAT) == set(FLATS)
