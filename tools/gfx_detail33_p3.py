"""MAP33's detail pass, part 3's art (tools/detail33_p3.py places it): its slots, joined to tools/gfx_detail33.py's
at the end of that module (SLOTS, FLATS, WALLS, FLAT, and the sprites W to Z) and painted for every look in the
look's palette (gfx_detail33.PAL). The names end in 3 so that they never clash with part 1's or part 2's. Nothing
here is yellow, green, red, blue, violet or pink: hazard stripes are white on black, indicator lamps white.

Sprites (AJ3D): W a dead lamp hanging on its cord, X a gauge post in the pond, Y dry reeds, Z an insulator stack.
"""
import math

import gfx_detail33 as D3
import gfx_power as G
from gfx import Img
from gfx_power import h32, jit, mix, shade

SLOTS = {
    "X3": dict(w=768, what="the switchyard's catenary: three conductors sagging between the portals (supports at "
                           "column 384, the low point at 0), insulator strings; a middle texture with holes (300 to 448)"),
    "Z3": dict(w=128, what="the switchyard's wires straight from a portal to a wall (a middle texture, 300 to 448)"),
    "G3": dict(w=64, what="a steel portal's beam: a lattice girder's side (408 to 440)"),
    "L3": dict(w=32, what="a portal's lattice leg on the yard's wall (the wall as it is, YD or YL: F, part, top, kind, "
                          "at its column)"),
    "P3": dict(w=2048, what="two lattice pylons beyond the switchyard's south wall and their lines going off (the side "
                            "of a strip raised to 990, on the sky's colour, 424 to 990; column c at world x 2048 - c, or "
                            "4096 - c past 1024)"),
    "K3": dict(w=48, what="a relay rack in a niche: panels of relays, white lamps, terminal strips"),
    "C3": dict(w=256, what="conduits dropping from the relay room's duct into the cabinets, a marshalling panel"),
    "Q3": dict(w=40, what="a desk lamp's niche: a lamp over papers, its light on the board"),
    "S3": dict(w=256, what="the pond's east wall drawn up over its sky to `top`: the cooling tower's concrete shell "
                           "with its ribs and lifts, its rim at 1100 (F, part, damp, top)"),
    "H3": dict(w=256, what="the pump house over the pond's west wall (to `top`): block walls, windows, louvres"),
    "M3": dict(w=96, what="a discharge pipe's mouth (kind mouth: its back, a dark round mouth in a collar; inside)"),
    "N3": dict(w=96, what="the pond's wall under a pipe's mouth, a stain running down it (F, part, damp, at)"),
    "W3": dict(w=64, fit=True, what="the cooling tower's shell to its rim at 1100: the look's shell (TW) with joints "
                                    "and streaks, the rim band (F)"),
    "U3": dict(w=512, what="the cooling tower's shell with an iron ladder up it at column 0 (F)"),
    "R3": dict(w=64, what="the cooling tower's ring beam over the pillars (352 to 448)"),
    "J3": dict(w=48, what="a cable joint box in a niche (z: its top)"),
    "B3": dict(w=128, what="a busbar run high along the switchgear hall's wall: channel, insulators, bars (320 to 384)"),
    "V3": dict(w=64, what="a tall dirty window high in the switchgear hall's walls"),
    "Y3": dict(w=32, what="the cooling tower's spray main: a pipe with its nozzles (304 to 320)"),
    "D3": dict(w=64, what="the relay room's cable duct: a tray's side, cables in it (z: its top)"),
    # the control room behind the exit door
    "T3": dict(w=96, what="the master switch's panel over the console (32 to 128): a knife switch standing open, its "
                          "T handle; MASTER; a white and black striped surround (the switch line is its middle 64)"),
    "O3": dict(w=96, what="the console desk's front (0 to 32): meters, toggles, white lamps"),
    "I3": dict(w=256, what="the control room's mimic board (16 to 112): the station's single line in white"),
}
FLATS = {
    "T3": "a steel band across a tunnel's ceiling", "A3": "a drain channel's grating, the channel along y",
    "E3": "a drain channel's grating, the channel along x", "O3": "oily gravel", "I3": "cable trench covers",
    "F3": "raised-floor tiles", "U3": "a lifted floor tile: the void under it, cables", "P3": "planks along x",
    "G3": "a lattice girder seen from under or over", "D3": "a cable tray from under: perforated steel",
    "R3": "a concrete beam's underside", "Y3": "a pipe from under", "M3": "wet dark concrete",
    "B3": "a busbar run from under: its channel",
}

_lk = D3._lk
CLEAR = [0, 0, 0, 0]


def _steel(P, look):
    return mix(P["metal"], P["plaster"], 0.3) if _lk(look) != 3 else shade(P["metal"], 1.1)


def _clear(w):
    for i in range(len(w.im.px)):
        w.im.px[i] = list(CLEAR)


def _tile(w, sub, at=0):
    """Copy the sub-wall `sub` (the same rows) into w, its column c from sub's (c + at) mod its width."""
    W = sub.w
    for r in range(w.H):
        for c in range(w.w):
            w.im.px[r * w.w + c] = list(sub.im.px[r * W + (c + at) % W])


def _yard_wall(w, look, P, F=0, part=3, damp=0, top=448, kind="block", at=0):
    """The yard's wall as its strips draw it (YD to 448, YL's bulk over it to `top`), tiled from a 256-wide wall
    so that it lies in line with the wall beside it; `at` the YD column at this texture's column 0."""
    sub = G.Wall(256, w.H, w.z0, 0, 256)
    D3.w_YL(sub, look, P, top=top, kind=kind, F=F, part=part, damp=damp)
    _tile(w, sub, at)


# =====================================================================================================================
# walls: the switchyard
# =====================================================================================================================
SW_PHASES = ((382, 50), (368, 50), (354, 48))      # (height at the support, sag) of the three conductors


def _wire(w, c, z, col, t=2):
    for k in range(t):
        w.at(c, z - k, col)


def w_X3(w, look, P, **_):
    _clear(w)
    dark = (44, 44, 42)
    for c in range(w.w):
        u = min(c, w.w - c)                       # 0 at the low point, 384 at a support
        for k, (zs, sag) in enumerate(SW_PHASES):
            z = zs - sag + sag * (u / 384) ** 2
            _wire(w, c + 0, round(z), shade(dark, 1.0 + 0.15 * k))
    for c0 in (384,):                              # the insulator strings at the support (under the beam at 408)
        for k, (zs, _) in enumerate(SW_PHASES):
            cx = c0 - 6 + 6 * k
            for z in range(zs, 408):
                w.at(cx, z, shade(P["metal"], 0.7))
            for z in range(zs + 2, 404, 4):         # the discs
                w.rect(cx - 2, z + 1, cx + 3, z - 1, (176, 168, 150))


def w_Z3(w, look, P, **_):
    _clear(w)
    dark = (44, 44, 42)
    for c in range(w.w):
        for k, (zs, _) in enumerate(SW_PHASES):
            _wire(w, c, zs, shade(dark, 1.0 + 0.15 * k))


def w_G3(w, look, P, **_):
    col = _steel(P, look)
    top, bot = w.z0, w.bot
    H = max(1, top - bot)

    def f(x, z):
        u = x % 32
        if z > top - 4 or z <= bot + 4:          # the chords
            return shade(col, 1.2 if z in (top, bot + 4) else 0.85)
        t = (z - bot - 4) / max(1, H - 8)
        if u < 3 or abs(u - (3 + 26 * t)) < 2 or abs(u - (29 - 26 * t)) < 2:
            return shade(col, 1.0)
        return shade(P["dark"], 0.55)            # (the far side's dark through the lattice)
    w.fill(top, bot, f)
    for c in range(0, w.w, 32):                  # gusset bolts
        w.at(c + 1, top - 2, shade(col, 1.4))
        w.at(c + 1, bot + 3, shade(col, 1.4))


def w_L3(w, look, P, F=0, part=3, top=448, kind="block", at=0, **_):
    _yard_wall(w, look, P, F=F, part=part, top=top, kind=kind, at=at)
    col = _steel(P, look)
    zt = 440
    for z in range(max(w.bot, F), min(w.z0, zt) + 1):
        for c in (2, 3, 28, 29):                 # the leg's angles
            w.at(c, z, shade(col, 1.1 if c in (2, 28) else 0.7))
        m = (z - F) % 48                          # the bracing: a zigzag
        cz = 4 + round(23 * (m / 24 if m < 24 else (48 - m) / 24))
        w.at(cz, z, shade(col, 0.9))
        w.at(cz + 1, z, shade(col, 0.75))
        if (z - F) % 48 == 0:
            w.rect(2, z + 1, 30, z - 1, shade(col, 0.95))
    w.rect(0, zt + 2, 32, zt - 6, shade(col, 1.05))   # the cap the beam sits on
    w.rect(0, zt - 5, 32, zt - 7, shade(col, 0.6))
    w.rect(4, F + 8, 28, F, shade(P["conc"], 0.9))    # its foot: a concrete pad
    w.rect(4, F + 8, 28, F + 7, shade(P["conc"], 1.2))


PYLONS = (1000, 1700, 2400, 3100)               # world x (the two in sight, and the ones beyond, off the frame)
PYLON_ARMS = ((812, 30), (870, 26), (928, 22))   # (height of a cross arm, its half length)


PYLON_SKY = (225, 225, 220)    # (the overcast sky as the game draws it: lower textures are drawn whole, holes black)


def w_P3(w, look, P, **_):
    w.fill(w.z0, w.bot, lambda x, z: shade(PYLON_SKY, 0.99 + 0.01 * (z < 700)))
    steel = shade(P["metal"], 0.45)
    dark = (30, 30, 30)
    z0, z1 = 424, 950

    def put(x, z, col):
        c = (2048 - x) if x <= 2048 else (4096 - x)
        if 0 <= c < w.w:
            w.at(c, z, col)
    for xp in PYLONS[1:3]:
        for z in range(z0, z1):
            hw = 34 - (z - z0) * 26 / (z1 - z0)
            for s in (-1, 1):                     # the legs
                for d in range(3):
                    put(round(xp + s * (hw - d)), z, steel)
            m = (z - z0) % 40                      # the bracing
            t = m / 40
            for s in (-1, 1):
                put(round(xp + s * hw * (1 - 2 * t)), z, steel)
                put(round(xp + s * hw * (1 - 2 * t)) + 1, z, steel)
            if (z - z0) % 40 == 0:
                for x in range(round(xp - hw), round(xp + hw) + 1):
                    put(x, z, steel)
        for za, ln in PYLON_ARMS:                  # the cross arms (seen end on: short), insulators under them
            for x in range(xp - ln, xp + ln + 1):
                put(x, za, steel)
                put(x, za + 1, steel)
            for s in (-1, 1):
                for z in range(za - 14, za):
                    put(xp + s * ln, z, (150, 146, 136))
        for z in range(z1, z1 + 12):              # the peak, the earth wire's cap
            put(xp, z, steel)
    # the lines: each sagging between pylons, from the arms' insulators (and the earth wire from the peaks)
    lines = [(za - 14, 70) for za, _ in PYLON_ARMS] + [(z1 + 10, 40)]
    for x in range(1376, 2721):
        for zs, sag in lines:
            for xa, xb in zip(PYLONS, PYLONS[1:]):
                if xa <= x <= xb:
                    t = (x - xa) / (xb - xa)
                    zw = round(zs - 4 * sag * t * (1 - t))
                    put(x, zw, dark)
                    put(x, zw - 1, dark)


def _niche_board(w, P):
    w.fill(w.z0, w.bot, lambda x, z: jit(shade(P["dark"], 1.1), x // 2, z // 2, 301, 0.05))


def w_K3(w, look, P, **_):
    col = _steel(P, look)
    w.fill(w.z0, w.bot, lambda x, z: jit(shade(col, 0.92), x // 3, z // 3, 302, 0.03))
    for c in (0, 47):
        w.rect(c, w.z0, c + 1, w.bot, shade(P["dark"], 0.8))
    z = w.z0 - 8
    k = 0
    while z - 22 > w.bot + 8:                   # panels of relays: rows of small cans, a lamp, a label
        w.rect(3, z, 45, z - 22, shade(col, 0.75))
        w.frame(3, z, 45, z - 22, shade(col, 1.2))
        for j in range(4):
            cx = 6 + 10 * j
            w.rect(cx, z - 4, cx + 7, z - 15, shade(P["dark"], 0.9 + 0.2 * h32(j, k, 303)))
            w.rect(cx + 1, z - 5, cx + 6, z - 6, shade(P["dark"], 1.6))
            if h32(j, k, 304) < 0.3:
                w.rect(cx + 2, z - 17, cx + 5, z - 19, (236, 234, 222))      # a white lamp lit
            else:
                w.rect(cx + 2, z - 17, cx + 5, z - 19, shade(P["dark"], 1.3))
        z -= 28
        k += 1
    w.rect(3, w.bot + 10, 45, w.bot + 4, shade(P["dark"], 0.7))       # the terminal strip at its foot
    for c in range(5, 44, 3):
        w.at(c, w.bot + 7, shade(P["metal2"], 1.2))


def w_C3(w, look, P, **_):
    col = _steel(P, look)
    w.fill(w.z0, w.bot, lambda x, z: jit(shade(col, 0.8), x // 4, z // 4, 305, 0.04))
    w.frame(0, w.z0, w.w, w.bot, shade(col, 0.6), 2)
    for c0 in range(24, w.w - 16, 28):           # the conduits down from the duct
        for z in range(w.bot, w.z0 + 1):
            for d, g in enumerate((0.6, 0.95, 1.2, 1.1, 0.9, 0.6)):
                w.at(c0 + d, z, shade(P["metal2"] if _lk(look) != 3 else P["metal"], g))
        for z in range(w.z0 - 20, w.bot, -32):   # their saddles
            w.rect(c0 - 2, z, c0 + 8, z - 3, shade(col, 0.55))
    w.rect(96, w.z0 - 30, 160, w.z0 - 46, (214, 210, 198))   # a label
    w.text("RELAYS", 110, w.z0 - 35, P["dark"])


def w_Q3(w, look, P, **_):
    D3.w_NW(w, look, P)
    bot = w.bot
    w.rect(3, bot + 6, 24, bot, (222, 216, 196))              # papers
    w.rect(6, bot + 8, 27, bot + 3, (200, 194, 176))
    w.rect(30, bot + 4, 36, bot, shade(P["metal"], 0.7))      # the lamp's foot, its arm, its shade
    w.line(33, bot + 4, 25, bot + 40, shade(P["metal"], 0.8), 2)
    w.line(25, bot + 40, 17, bot + 34, shade(P["metal"], 0.8), 2)
    for z in range(bot + 26, bot + 36):
        h = (bot + 36 - z) // 2
        w.rect(14 - h, z, 18 + h, z - 1, shade(P["metal"], 0.95))
    for z in range(bot + 6, bot + 26):                        # its light on the board
        for c in range(0, w.w):
            d = abs(c - 16) / (2 + (bot + 26 - z) * 0.9)
            if d < 1:
                p = w.get(c, z)
                if p:
                    w.at(c, z, mix(p, P["lit"], 0.45 * (1 - d)))


# =====================================================================================================================
# walls: the pond and the tower
# =====================================================================================================================
def _shell(w, look, P, zfrom, top, seed=310):
    """The cooling tower's shell seen from outside, from zfrom up to `top`: concrete in lifts of 48, ribs every
    32, streaks, its rim band at the top if it is the tower's top (1100)."""
    conc = P["conc"]

    def f(x, z):
        c = shade(conc, 0.96 + 0.06 * h32(0, z // 48, seed))
        if z % 48 == 0:
            c = shade(c, 0.8)
        u = x % 32
        if u in (0, 1):
            c = shade(c, 0.72)
        elif u == 2:
            c = shade(c, 1.12)
        return jit(c, x // 3, z // 3, seed + 1, 0.03)
    w.fill(top, zfrom, f)
    G_streaks(w, top - 30, zfrom, (88, 80, 70), 0.25, 0.4, seed + 2)
    if top >= 1100:
        w.fill(top, top - 14, lambda x, z: shade(conc, 1.25 if z == top else 0.7 if z == top - 13 else 1.08))
    else:
        w.fill(top, top - 3, lambda x, z: shade(conc, 1.15))


def G_streaks(w, ztop, zbot, c, density, strength, seed, width=3):
    def f(x, z, col):
        k = h32(x // width, 0, seed)
        if k < density:
            ln = 40 + h32(x // width, 1, seed) * (ztop - zbot)
            if ztop - z < ln:
                return mix(col, c, strength * (1 - (ztop - z) / ln))
        return col
    w.tint(ztop, zbot, f)


def w_S3(w, look, P, F=0, part=3, damp=0, top=1100, **_):
    _yard_wall(w, look, P, F=F, part=part, damp=damp, top=448)
    _shell(w, look, P, 448, top)


PUMP_AT = 976 % 256                              # the pump house's west end (y 976) at this column


def w_H3(w, look, P, F=0, part=3, damp=0, top=640, **_):
    _yard_wall(w, look, P, F=F, part=part, damp=damp, top=448)
    blk = P["wall"] if _lk(look) == 2 else P["conc"]

    def f(x, z):
        u = (x - PUMP_AT) % 256
        c = shade(blk, 0.9 + 0.08 * h32(u // 32 + (z // 16) % 2, z // 16, 320))
        if z % 16 == 0 or (u + 16 * ((z // 16) % 2)) % 32 == 0:
            c = shade(c, 0.8)
        if u < 4 or u > 251:
            c = shade(c, 0.75)
        return c
    w.fill(top, 448, f)

    def col(u):
        return (u + PUMP_AT) % 256
    for u0 in (24, 88, 152, 200):               # a row of windows
        if u0 == 152:
            continue
        for u in range(u0, u0 + 40):
            for z in range(536, 576):
                g = P["glass"] if (u - u0) % 20 > 1 and (z - 536) % 14 > 1 else shade(P["metal"], 0.8)
                w.at(col(u), z, g)
    for u in range(140, 184):                   # the louvres, a vent stack
        for z in range(474, 512):
            w.at(col(u), z, shade(P["metal"], (0.55, 0.8, 1.0, 1.1, 0.9, 0.65)[(z - 474) % 6]))
    for u in range(214, 230):
        for z in range(top - 14, top + 1):
            w.at(col(u), z, shade(P["metal"], 0.8 + 0.3 * math.sin((u - 214) / 15 * math.pi)))
    for u in range(256):                         # the coping, the letters
        for z in range(top - 8, top + 1):
            w.at(col(u), z, shade(P["conc"], 1.2 if z == top else 0.75 if z == top - 8 else 1.02))
    w.text("PUMP HOUSE", col(56), 600, (230, 226, 214))


def w_M3(w, look, P, kind="mouth", **_):
    conc = shade(P["conc"], 0.7)
    w.fill(w.z0, w.bot, lambda x, z: jit(conc, x // 2, z // 2, 330, 0.08))
    if kind != "mouth":
        return
    cz = (w.z0 + w.bot) / 2
    w.disc(48, cz, 44, shade(P["conc"], 0.95))                # the collar
    w.ring(48, cz, 38, 44, shade(P["metal"], 0.7))
    w.disc(48, cz, 36, (18, 18, 16))                          # the mouth
    w.disc(48, cz - 10, 22, (10, 10, 9))
    for c in range(14, 82):                                   # its lip wet and stained
        for z in range(int(cz - 40), int(cz - 30)):
            p = w.get(c, z)
            if p:
                w.at(c, z, mix(p, (70, 62, 44), 0.5))


def w_N3(w, look, P, F=0, part=3, damp=0, at=0, **_):
    _yard_wall(w, look, P, F=F, part=part, damp=damp, top=448, at=at)

    def stain(x, z, col):
        c = x % 96
        d = abs(c - 48)
        down = w.z0 - z
        width = 30 + down * 0.15 + 6 * math.sin(down / 11 + c)
        if d > width:
            return col
        t = (1 - d / width) * max(0.0, 1 - down / 260)
        if h32(c // 3, down // 9, 331) < 0.25:
            t *= 0.6
        return mix(col, (64, 58, 40), 0.7 * t)
    w.tint(w.z0, w.bot, stain)


def _tw(w, look, F):
    look.WALLS["TW"](w, F=F, part=3)


def w_W3(w, look, P, F=-64, **_):
    _tw(w, look, F)
    conc = (170, 166, 158)
    G_streaks(w, 1070, 448, (96, 84, 72), 0.22, 0.45, 340)
    G_streaks(w, 1070, 600, (226, 224, 216), 0.12, 0.3, 341)
    w.tint(w.z0, 448, lambda x, z, c: shade(c, 0.7) if x % 64 in (0, 1) else shade(c, 1.1) if x % 64 == 2 else c)
    if w.z0 >= 1100:
        w.fill(1100, 1084, lambda x, z: shade(conc, 1.2 if z == 1100 else 0.62 if z == 1085 else 1.04))
        w.fill(1084, 1080, lambda x, z: shade(conc, 0.55))


def w_U3(w, look, P, F=-64, **_):
    w_W3(w, look, P, F=F)
    iron = shade(P["metal"], 0.7)
    for z in range(F + 96 + 24, min(w.z0, 1100) - 2):          # the ladder from the ledge to the rim, its hoops
        for c in (w.w - 10, 10):
            w.at(c % w.w, z, iron)
            w.at((c + 1) % w.w, z, shade(iron, 0.7))
        if z % 12 == 0:
            for c in list(range(w.w - 10, w.w)) + list(range(0, 11)):
                w.at(c, z, shade(iron, 1.1))
        if z % 48 == 0 and z > F + 96 + 200:
            for c in list(range(w.w - 16, w.w)) + list(range(0, 17)):
                w.at(c, z, shade(iron, 0.85))
    G_streaks(w, 1080, F + 120, (92, 64, 44), 0.6, 0.35, 342, width=6)


def w_R3(w, look, P, **_):
    conc = shade(P["conc"], 1.02)

    def f(x, z):
        c = shade(conc, 0.96 + 0.05 * ((x // 16) % 2))
        if z <= w.bot + 3:
            c = shade(c, 0.7)
        if x % 64 == 0:
            c = shade(c, 0.8)
        return jit(c, x // 3, z // 3, 350, 0.04)
    w.fill(w.z0, w.bot, f)
    G_streaks(w, w.z0, w.bot, (100, 76, 54), 0.3, 0.4, 351)


def w_J3(w, look, P, z=None, **_):
    top = w.z0 if z is None else z
    bot = top - 36                                           # (the niche: 36 high)
    w.fill(w.z0, w.bot, lambda x, zz: jit(shade(P["dark"], 1.05), x // 2, zz // 2, 360, 0.05))
    col = _steel(P, look)
    w.rect(8, top - 7, 40, bot + 7, shade(col, 0.95))
    w.frame(8, top - 7, 40, bot + 7, shade(col, 0.65))
    for c, zz in ((11, top - 10), (36, top - 10), (11, bot + 10), (36, bot + 10)):
        w.at(c, zz, shade(col, 1.4))
    w.rect(17, top - 13, 31, top - 18, (214, 210, 198))        # its label
    for c0 in (14, 22, 30):                                  # cables in at the top and the foot
        w.rect(c0, top, c0 + 4, top - 7, (30, 30, 28))
        w.rect(c0, bot + 7, c0 + 4, bot, (30, 30, 28))


def w_B3(w, look, P, **_):
    col = shade(P["metal"], 0.9)
    w.fill(w.z0, w.bot, lambda x, z: shade(P["dark"], 0.8))     # (the dark between)
    w.fill(w.z0, w.z0 - 10, lambda x, z: shade(col, 1.15 if z == w.z0 else 0.7 if z == w.z0 - 9 else 1.0))
    for c0 in range(16, w.w, 64):                            # the insulators hanging from the channel
        for z in range(w.z0 - 26, w.z0 - 10):
            for c in range(c0 - 3, c0 + 4):
                w.at(c, z, shade((176, 168, 152), 1.1 if (z % 4) < 2 else 0.8))
    bars = ((w.z0 - 30, (150, 110, 74)), (w.z0 - 40, (140, 104, 70)), (w.z0 - 50, (130, 98, 66)))
    for z, c in bars:                                        # three bars, dull copper under dust
        w.fill(z, z - 5, lambda x, zz, c=c: jit(shade(mix(c, P["dark"], 0.35), 1.15 if zz == z else 0.8 if zz == z - 4
                                                      else 1.0), x // 6, zz, 361, 0.05))
    for c0 in range(48, w.w, 64):                            # a clamp
        w.rect(c0, w.z0 - 26, c0 + 3, w.bot + 6, shade(col, 0.7))


def w_V3(w, look, P, **_):
    def f(x, z):
        if x < 4 or x > 59 or z > w.z0 - 4 or z < w.bot + 4:
            return jit(P["conc"], x // 2, z // 2, 370, 0.05)
        if x < 6 or x > 57 or z > w.z0 - 6 or z < w.bot + 6 or x % 18 in (5, 6) or (z - w.bot) % 22 < 2:
            return shade(P["metal"], 0.65)
        pane = (x // 18, (z - w.bot) // 22)
        if h32(*pane, 371) < 0.12:
            return shade(P["dark"], 0.6)                     # a pane broken
        g = 0.55 + 0.25 * h32(*pane, 372) - 0.2 * ((w.z0 - z) / max(1, w.H))
        return jit(mix(P["lit"], (120, 112, 92), 0.55), x // 3, z // 3, 373, 0.08) if g > 0 else P["glass"]
    w.fill(w.z0, w.bot, f)
    w.tint(w.bot + 40, w.bot, lambda x, z, c: mix(c, (70, 62, 50), 0.4 * (w.bot + 40 - z) / 40))   # grime


def w_Y3(w, look, P, **_):
    H = max(1, w.H)

    def f(x, z):
        t = (z - w.bot) / H
        c = shade(P["metal"], 0.55 + 0.6 * math.sin(math.pi * min(1, max(0, t))))
        if x % 32 in (14, 15, 16, 17) and z < w.bot + 5:
            c = shade(P["dark"], 1.0)                        # a nozzle
        return c
    w.fill(w.z0, w.bot, f)


def w_D3(w, look, P, z=None, **_):
    top = w.z0 if z is None else z
    col = shade(P["metal2"] if _lk(look) != 3 else P["metal"], 0.9)

    def f(x, zz):
        if zz >= top - 1 or zz <= w.bot + 2:
            return shade(col, 1.2 if zz >= top - 1 else 0.65)
        if x % 32 < 3:
            return shade(col, 0.75)
        return shade(P["dark"], 0.7 + 0.25 * h32(x // 5, zz // 3, 380))     # cables seen through its side
    w.fill(w.z0, w.bot, f)


# =====================================================================================================================
# walls: the control room behind the exit door (PLAN.md, "MAP33: the control room, the level's end")
# =====================================================================================================================
ENAMEL = (232, 230, 220)
LAMP = (246, 244, 232)


def _slate(P):
    return shade(P["dark"], 0.62)


def _hazard(w, c1, ztop, c2, zbot, t=4):
    """A frame `t` wide of white and black stripes round c1..c2, ztop..zbot (the parts' colours are taken)."""
    for z in range(int(zbot), int(ztop) + 1):
        for c in range(int(c1), int(c2)):
            if c1 + t <= c < c2 - t and zbot + t <= z <= ztop - t:
                continue
            w.at(c, z, (236, 234, 226) if (c + z) // 4 % 2 else (24, 24, 22))


def w_T3(w, look, P, **_):
    """The master switch's panel over the console's desk (96 wide; the switch line its middle 64): black slate in a
    metal frame; MASTER on an enamel plate; in a white and black striped surround a big knife switch standing open,
    its blades swung out towards the viewer and its T handle up, an arrow and ON beside it; a white lamp lit."""
    top, bot = w.z0, w.bot
    slate = _slate(P)
    w.fill(top, bot, lambda x, z: jit(slate, x // 3, z // 3, 431, 0.05))
    w.frame(0, top, w.w, bot, shade(P["metal"], 1.2), 2)
    w.frame(2, top - 2, w.w - 2, bot + 2, shade(P["metal"], 0.6), 1)
    # the plate
    w.rect(26, top - 5, 70, top - 15, ENAMEL)
    w.frame(26, top - 5, 70, top - 15, shade(P["metal"], 0.7))
    w.centre("MASTER", 48, top - 8, (24, 24, 22))
    # the surround, and the switch inside it
    _hazard(w, 18, top - 19, 78, bot + 6)
    w.rect(22, top - 23, 74, bot + 10, shade(slate, 0.8))
    base = mix(P["plaster"], (255, 255, 255), 0.3)              # the porcelain base
    w.rect(32, top - 27, 64, bot + 14, base)
    w.frame(32, top - 27, 64, bot + 14, shade(base, 0.7))
    brass = P["brass"]
    for cx in (38, 47, 56):                                     # three poles: the top jaws (empty), the hinges
        w.rect(cx, top - 30, cx + 4, top - 40, shade(brass, 1.1))
        w.rect(cx + 1, top - 33, cx + 3, top - 40, shade(slate, 0.5))
        w.rect(cx - 1, bot + 24, cx + 5, bot + 16, shade(brass, 0.9))
        w.disc(cx + 2, bot + 20, 1.6, shade(brass, 0.5))
        for z in range(bot + 22, bot + 50):                     # the blade, foreshortened: it stands out of its jaw
            k = (z - bot - 22) / 28
            w.rect(cx, z + 1, cx + 4, z, shade(brass, 0.85 + 0.45 * k))
    # the cross bar and the handle, nearest the eye: big
    w.rect(34, bot + 54, 62, bot + 48, shade(P["metal"], 0.5))
    w.rect(34, bot + 54, 62, bot + 53, shade(P["metal"], 0.9))
    w.rect(45, bot + 70, 51, bot + 54, (30, 30, 28))
    w.rect(36, bot + 76, 60, bot + 68, (22, 22, 20))
    w.rect(37, bot + 75, 59, bot + 74, (90, 90, 86))
    # beside it: an arrow up and ON (white), a lamp lit (white)
    for k in range(6):
        w.rect(67 - k, bot + 60 - k, 68 + k + 1, bot + 59 - k, LAMP)
    w.rect(66, bot + 59, 70, bot + 36, LAMP)
    w.centre("ON", 68, bot + 32, LAMP)
    w.disc(27, bot + 62, 4, LAMP)
    w.ring(27, bot + 62, 4, 5.5, shade(P["metal"], 1.2))
    w.disc(26, bot + 63, 1.5, (255, 255, 255))


def w_O3(w, look, P, **_):
    """The console desk's front (32 high, 96 wide): painted steel under a black top rail; three round meters with
    white faces, a row of small toggles, white lamps, a nameplate."""
    top, bot = w.z0, w.bot
    paint = shade(P["paint"], 0.9)
    w.fill(top, bot, lambda x, z: jit(paint, x // 3, z // 3, 432, 0.04))
    w.rect(0, top, w.w, top - 3, (26, 26, 24))
    w.rect(0, bot + 2, w.w, bot, shade(P["dark"], 0.7))
    for cx in (16, 48, 80):
        cz = top - 12
        w.disc(cx, cz, 7, ENAMEL)
        w.ring(cx, cz, 7, 8.5, P["brass"])
        a = h32(cx, 1, 433) * 2.4 - 1.2
        w.line(cx, cz - 3, cx + 6 * math.sin(a), cz - 3 + 6 * math.cos(a), (20, 20, 20))
    for k, cx in enumerate(range(6, 92, 8)):
        if cx in (14, 46, 78):
            continue
        w.rect(cx, top - 24, cx + 3, top - 28, (30, 30, 28))
        w.rect(cx + 1, top - 22, cx + 2, top - 25, shade(P["metal"], 1.4))
        w.at(cx + 1, top - 20, LAMP if h32(k, 2, 434) < 0.5 else shade(P["dark"], 1.4))
    w.rect(30, top - 4, 34, top - 7, LAMP)
    w.rect(62, top - 4, 66, top - 7, LAMP)


def w_I3(w, look, P, **_):
    """The mimic board (256 wide, 16 to 112 over the room's floor): a dark board, the station drawn on it in white
    as one line: the generators G1 and G2, their breakers (lamps), the busbar, the transformers, the feeders down
    to TOWN, WORKS and INSTITUTE; the lamps white (lit) or dark."""
    top, bot = min(w.z0, 112), max(w.bot, 16)
    w.fill(w.z0, w.bot, lambda x, z: jit(P["plaster"] if _lk(look) != 3 else P["wall"], x // 3, z // 3, 435, 0.04))
    board = shade(P["dark"], 1.15)
    w.rect(0, top, w.w, bot, board)
    w.frame(0, top, w.w, bot, shade(P["metal"], 1.1), 3)
    line = (226, 224, 214)
    w.rect(8, top - 5, 248, top - 13, ENAMEL)
    w.centre("STATION MIMIC", 128, top - 7, (24, 24, 22))
    bus = top - 46
    w.rect(16, bus + 1, 240, bus - 2, line)                     # the busbar
    for k, cx in enumerate((48, 96)):                           # the generators over it
        w.ring(cx, top - 24, 6, 7.5, line)
        w.centre(f"G{k + 1}", cx, top - 22, line)
        w.rect(cx - 1, top - 31, cx + 1, bus, line)
        w.rect(cx - 4, top - 36, cx + 4, top - 42, board)       # its breaker: a square, a lamp
        w.frame(cx - 4, top - 36, cx + 4, top - 42, line)
        w.disc(cx + 10, top - 39, 2, LAMP)
    for k, (cx, name) in enumerate(((144, "TOWN"), (184, "WORKS"), (224, "INSTITUTE"))):
        w.rect(cx - 1, bus - 2, cx + 1, bot + 22, line)         # a feeder down, its breaker, its transformer
        w.rect(cx - 4, bus - 8, cx + 4, bus - 14, board)
        w.frame(cx - 4, bus - 8, cx + 4, bus - 14, line)
        w.disc(cx + 9, bus - 11, 2, LAMP if k != 1 else shade(board, 1.5))
        w.ring(cx, bus - 26, 4, 5, line)
        w.ring(cx, bus - 32, 4, 5, line)
        tw = len(name) * 6 - 1
        w.text(name, min(cx - tw // 2, 252 - tw), bot + 18, line)
    w.rect(124, bus - 2, 126, bus - 30, line)                    # the station's own transformer, to the left
    w.ring(125, bus - 34, 4, 5, line)
    w.centre("AUX", 125, bus - 42, line)


WALLS = {"X3": w_X3, "Z3": w_Z3, "G3": w_G3, "L3": w_L3, "P3": w_P3, "K3": w_K3, "C3": w_C3, "Q3": w_Q3,
         "S3": w_S3, "H3": w_H3, "M3": w_M3, "N3": w_N3, "W3": w_W3, "U3": w_U3, "R3": w_R3, "J3": w_J3,
         "B3": w_B3, "V3": w_V3, "Y3": w_Y3, "D3": w_D3, "T3": w_T3, "O3": w_O3, "I3": w_I3}
assert set(WALLS) == set(SLOTS)


# =====================================================================================================================
# flats
# =====================================================================================================================
def f_T3(P):
    def f(x, y):
        c = shade(P["metal"], 0.85)
        if y % 16 in (0, 15):
            c = shade(c, 0.7)
        if y % 16 == 8 and x % 16 == 4:
            c = shade(c, 1.4)
        return jit(c, x // 2, y // 2, 400, 0.04)
    return D3.flat(f)


def _grating(P, u, v):
    if v % 8 < 3:
        return (22, 22, 20)
    return shade(P["metal"], 0.8 + 0.12 * (v % 8 == 3) - 0.1 * (u % 32 < 2))


def f_A3(P):
    return D3.flat(lambda x, y: _grating(P, x, y))


def f_E3(P):
    return D3.flat(lambda x, y: _grating(P, y, x))


def f_O3(P):
    def f(x, y):
        k = h32(x // 3, y // 3, 401)
        c = shade((116, 110, 100), 0.7 + 0.5 * k)
        if h32(x // 12, y // 12, 402) < 0.18:
            c = mix(c, (30, 28, 24), 0.55)                  # oil
        return jit(c, x, y, 403, 0.08)
    return D3.flat(f)


def f_I3(P):
    def f(x, y):
        if x % 32 == 0 or y % 64 == 0:
            return shade(P["conc"], 0.6)
        if (x % 32, y % 64) in ((16, 8), (16, 56)):
            return shade(P["dark"], 0.9)                    # lifting holes
        return jit(shade(P["conc"], 0.95), x // 2, y // 2, 404, 0.06)
    return D3.flat(f)


def f_F3(P):
    def f(x, y):
        if x % 32 in (0, 31) or y % 32 in (0, 31):
            return shade(P["dark"], 1.0)
        return jit(shade(P["plaster"], 0.82 - 0.06 * h32(x // 32, y // 32, 405)), x // 4, y // 4, 406, 0.03)
    return D3.flat(f)


def f_U3(P):
    def f(x, y):
        if x < 3 or x > 60 or y < 3 or y > 60:
            return shade(P["metal"], 0.8)
        for k, v in enumerate((14, 26, 40, 50)):
            if abs(y - v - 3 * math.sin(x / 9 + k)) < 2:
                return shade((40, 40, 38), 1.0 + 0.3 * k)  # cables in the void
        return (14, 14, 13)
    return D3.flat(f)


def f_P3(P):
    def f(x, y):
        c = shade(P["wood"], 0.8 + 0.12 * h32(0, y // 8, 407))
        if y % 8 == 0:
            c = shade(P["dark"], 0.8)
        if x % 32 in (4, 5) and y % 8 == 4:
            c = shade(P["metal"], 1.1)
        return jit(c, x // 6, y, 408, 0.06)
    return D3.flat(f)


def f_G3(P):
    def f(x, y):
        if y < 4 or y > 59 or x % 32 < 3:
            return shade(P["metal"], 0.85)
        u = (x % 32) / 32
        if abs(y / 64 - u) < 0.05 or abs(y / 64 - (1 - u)) < 0.05:
            return shade(P["metal"], 0.75)
        return shade(P["dark"], 0.5)
    return D3.flat(f)


def f_D3(P):
    def f(x, y):
        c = shade(P["metal"], 0.9)
        if x % 8 in (3, 4) and y % 8 in (3, 4):
            return (24, 24, 22)
        if y % 32 == 0:
            c = shade(c, 0.7)
        return c
    return D3.flat(f)


def f_R3(P):
    def f(x, y):
        c = shade(P["conc"], 0.92 + 0.06 * ((x // 8) % 2))
        return jit(c, x // 2, y // 4, 409, 0.04)
    return D3.flat(f)


def f_Y3(P):
    return D3.flat(lambda x, y: shade(P["metal"], 0.55 + 0.6 * math.sin(math.pi * ((y % 16) + 0.5) / 16)))


def f_M3(P):
    return D3.flat(lambda x, y: jit(shade(P["conc"], 0.45), x // 2, y // 2, 410, 0.1))


def f_B3(P):
    def f(x, y):
        if y % 32 < 6:
            return shade(P["metal"], 0.9)
        return shade(P["dark"], 0.8)
    return D3.flat(f)


FLAT = {"T3": f_T3, "A3": f_A3, "E3": f_E3, "O3": f_O3, "I3": f_I3, "F3": f_F3, "U3": f_U3, "P3": f_P3,
        "G3": f_G3, "D3": f_D3, "R3": f_R3, "Y3": f_Y3, "M3": f_M3, "B3": f_B3}
assert set(FLAT) == set(FLATS)


# =====================================================================================================================
# sprites (AJ3D W to Z)
# =====================================================================================================================
def sprites(out):
    P = D3.PAL[3]
    w = Img(14, 40, (0, 0, 0, 0))                 # W: a dead lamp on its cord, its glass dark and dusty
    w.rect(6, 0, 8, 26, (40, 40, 38, 255))
    for y in range(24, 34):
        h = (y - 24) * 6 // 10 + 1
        w.rect(7 - h, y, 7 + h, y + 1, shade(P["metal"], 0.9) + (255,))
    w.rect(3, 34, 11, 37, (70, 68, 60, 255))
    out["sprites/AJ3DW0.png"] = w.png(grab=(7, 40))
    x = Img(10, 72, (0, 0, 0, 0))                 # X: a gauge post: white, black bands and figures every 8
    for yy in range(72):
        for xx in range(1, 9):
            band = ((71 - yy) // 8) % 2
            x.set(xx, yy, (34, 34, 32) if band else (222, 220, 210))
    x.rect(0, 0, 10, 3, (60, 60, 58, 255))
    out["sprites/AJ3DX0.png"] = x.png(grab=(5, 72))
    y = Img(36, 30, (0, 0, 0, 0))                 # Y: dry reeds, brown and straw
    for k in range(22):
        bx = 2 + int(h32(k, 0, 420) * 32)
        ht = 14 + int(h32(k, 1, 420) * 16)
        lean = (h32(k, 2, 420) - 0.5) * 0.5
        col = mix((132, 112, 78), (176, 156, 112), h32(k, 3, 420))
        for t in range(ht):
            y.set(int(bx + lean * t), 29 - t, col)
    out["sprites/AJ3DY0.png"] = y.png(grab=(18, 30))
    z = Img(12, 34, (0, 0, 0, 0))                 # Z: an insulator stack (a bushing): brown porcelain sheds
    z.rect(5, 0, 7, 4, (150, 150, 146, 255))
    for k in range(8):
        y0 = 4 + 3 * k
        z.rect(1, y0, 11, y0 + 2, (120, 86, 60, 255))
        z.rect(3, y0 + 2, 9, y0 + 3, (92, 66, 46, 255))
    z.rect(2, 28, 10, 34, (96, 96, 92, 255))
    out["sprites/AJ3DZ0.png"] = z.png(grab=(6, 34))
