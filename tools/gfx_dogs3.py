"""MAP23's look 3, "The Kennels" (kept animals; a working kennel and stable yard): art only, the slots of
tools/gfx_dogs.py (read its docstring first; tools/gfx_dogs1.py is the model).

THEN: a black tarred dado to 48 under whitewashed brick (the courses showing through the lime) in the runs, the
passages and the hall; creosoted upright boards to 96 in the pens over an iron kicking plate, whitewash above;
blue-grey brick paviours with a dished gutter in the runs, straw over paviours in the pens, trowelled concrete in
the passages; gates of planks, ledged and braced, tarred at the foot, black iron strap hinges and a bolt; hatch
surrounds of oak with an iron lip. The yard: granite setts, whitewashed walls on a tarred base with piers and a
blue brick coping, the house's front with a row of small black-framed windows and a black-painted door surround,
the shelter of black weatherboard under a row of slates. Lettering: slates in thin oak frames, white chalk
capitals, a little uneven, a smudge here and there; the runs' boards chalk the animals' names with a tick by each.
NOW: the whitewash green with algae from the floor up and grey above, fallen in patches to the brick; the boards
rotted through at the foot, some gone; the straw black and thin, the paviours heaved; the slates cracked, the chalk
half rubbed off; the tar dull. Drawn a little lighter than it would be, to read at light 120.
"""
import functools
import math
import random

from gfx_dogs import (RUNS, Img, arrow, draw_plan, flat, h32, mix, rust_run, shade, sprite_img, text_width)
from gfx import text

# --- the palette ------------------------------------------------------------------------------------------------
TAR = (27, 26, 25)
TAR_N = (68, 66, 62)              # dull, and lighter for the night
WASH = (232, 230, 220)            # whitewash (lime over brick)
WASH_N = (178, 180, 168)          # grey with forty years
ALGAE = (98, 128, 70)
BRICK = (128, 108, 94)            # the brick under the lime (a dull grey-brown: never door red, never blood)
MORTAR = (162, 156, 142)
CREO = (70, 50, 34)               # creosoted boards
CREO_N = (104, 88, 68)
PEN_N = (158, 144, 122)           # the pens' boards NOW: grey timber, lighter, to read at 120 from the run
WOOD = (122, 94, 64)              # the gates' planks
WOOD_N = (128, 118, 102)
OAK = (158, 126, 86)              # frames, hatch surrounds
IRON = (40, 42, 46)
IRON_HI = (88, 92, 98)
RUST = (128, 72, 40)
SLATE = (58, 64, 74)
SLATE_N = (86, 92, 102)
CHALK = (238, 238, 230)
CHALK_Y = (236, 214, 120)         # a stick of yellow chalk (YOU ARE HERE)
PAVE = (82, 92, 108)              # blue brick paviours
PAVE_N = (104, 110, 120)
JOINT = (46, 50, 58)
STRAW = (214, 182, 92)
SETT = (112, 118, 128)
CONC = (178, 176, 168)
BLUEDOOR = (78, 96, 116)          # the front door's paint: blue-grey
DARK = (14, 12, 12)


def jt(c, x, z, s, a):
    return shade(c, 1 + (h32(x, z, s) - 0.5) * 2 * a)


def vn(x, z, s, cell):
    """Smooth value noise in [0, 1): h32 on a grid of `cell`, eased between (for patches with soft edges)."""
    gx, gz = x / cell, z / cell
    ix, iz = math.floor(gx), math.floor(gz)
    fx, fz = gx - ix, gz - iz
    fx, fz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
    a = h32(ix, iz, s) + (h32(ix + 1, iz, s) - h32(ix, iz, s)) * fx
    b = h32(ix, iz + 1, s) + (h32(ix + 1, iz + 1, s) - h32(ix, iz + 1, s)) * fx
    return a + (b - a) * fz


def patch(x, z, s, cell=14):
    """A patch's measure: low where something has fallen away (rough at the edge)."""
    return vn(x, z, s, cell) * 0.88 + h32(x // 3, z // 3, s + 1) * 0.12


# === the surfaces, by absolute height ==========================================================================
def course(x, z, length=32, high=8):
    """Stretcher bond by absolute height: (course, x along the brick, row within the course; 0 the joint)."""
    row = (z - 1) // high
    return row, (x + (length // 2 if row % 2 else 0)) % length, (z - 1) % high


def raw_brick(x, z, s):
    row, bx, bz = course(x, z)
    if bz == 0 or bx == 0:
        return jt(MORTAR, x, z, s, 0.08)
    return jt(BRICK, (x + 16 * (row % 2)) // 32, row, s, 0.14)


def wash(x, z, then, seed, floor=48, fallen=0.22):
    """Whitewash on brick: the courses show (a joint's shadow, the brick's face a shade apart). NOW: grey with
    streaks, green with algae from `floor` up, fallen in patches to the brick."""
    row, bx, bz = course(x, z)
    if not then:
        if patch(x, z, seed + 1) < fallen:
            return raw_brick(x, z, seed + 3)
    if bz == 0 or bx == 0:
        c = shade(WASH, 0.82)
    else:
        c = jt(WASH, (x + 16 * (row % 2)) // 32 * 7 + row, row, seed, 0.03)
        c = jt(c, x, z, seed + 4, 0.018)
        if bz == 7:
            c = shade(c, 1.03)
        elif bz == 1:
            c = shade(c, 0.94)
    if then:
        return c
    c = mix(c, WASH_N, 0.55)
    if h32(x // 2, z // 48, seed + 5) < 0.22:
        c = shade(c, 0.86)                                          # streaks down from the top
    lim = floor + 34 + 50 * h32(x // 6, 0, seed + 6)
    if z < lim:
        f = 1 - (z - floor) / (lim - floor)
        c = mix(c, ALGAE, min(0.75, 0.15 + 0.6 * f * (0.7 + 0.3 * h32(x, z, seed + 7))))
    return c


def tar(x, z, then, seed, top=48):
    """The tarred dado: black, a brush's streaks; its top one straight line. NOW dull and grey-black."""
    if then:
        c = jt(TAR, x, z, seed, 0.12)
        if h32(x // 7, z, seed + 1) < 0.06:
            c = (52, 50, 48)                                        # the brush's gloss
        if z == top:
            c = (12, 12, 12)
        return c
    c = jt(TAR_N, x, z, seed, 0.12)
    c = mix(c, (118, 120, 108), 0.25 * h32(x // 4, z // 3, seed + 2))    # the bloom
    if z < 8 + 10 * h32(x // 5, 0, seed + 3):
        c = mix(c, ALGAE, 0.16)
    if z == top:
        c = shade(c, 0.6)
    return c


def boards_v(x, z, then, seed, base=CREO, width=8):
    """Upright boards, `width` wide, a dark gap between; the grain along them."""
    k = x // width
    if x % width == 0:
        return (20, 15, 11) if then else (40, 34, 28)
    c = jt(base, k, 0, seed, 0.08)
    c = jt(c, x, z // 7, seed + 1, 0.05)
    if x % width == width - 1:
        c = shade(c, 0.85)
    return c


def wood_now(c, x, z, seed, rot=40, floor=0):
    """Timber forty years on: grey, rotted through to the dark in holes at its foot."""
    c = mix(c, (132, 124, 110), 0.45)
    if z < floor + rot:
        f = 1 - (z - floor) / rot
        if vn(x, z, seed, 5) * 0.85 + h32(x // 2, z // 2, seed + 2) * 0.15 < 0.62 * f * (0.3 + 0.9 * h32(x // 8, 1, seed + 1)):
            return DARK
        c = mix(c, (50, 44, 36), 0.35 * f)
    return c


def iron(x, z, then, seed):
    c = jt(IRON, x // 2, z // 2, seed, 0.1)
    return c if then else mix(jt((96, 90, 84), x, z, seed, 0.1), RUST, 0.45 + 0.35 * h32(x // 3, z // 3, seed + 1))


# === walls =====================================================================================================
def runs_wall(w, then):
    """Tar to 48, whitewashed brick over it; an iron air brick at 136..144 every 64 (rust runs from it NOW)."""
    def fn(x, z):
        if z <= 48:
            return tar(x, z, then, 11)
        if 136 < z <= 144 and 24 <= x < 40:
            if x in (24, 39) or z in (137, 144):
                return iron(x, z, then, 12)
            return DARK if (x - 24) % 3 == 0 else iron(x, z, then, 12)
        return wash(x, z, then, 13)
    w.fill(w.z0, w.bot, fn)
    if not then:
        for c in range(w.w):
            if (w.shift + c) % 64 in (27, 34):
                rust_run(w, c, 136, 12 + 8 * h32((w.shift + c) % 64, 1, 14), (100, 82, 64), 0.4, 1)


def passage_wall(w, then):
    """Tar to 48, whitewash over it; an iron hook every 64 at 88..96."""
    def fn(x, z):
        if z <= 48:
            return tar(x, z, then, 51)
        return wash(x, z, then, 52)
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        if (w.shift + c) % 64 == 40:
            col = IRON if then else shade(RUST, 1.1)
            w.rect(c - 1, 97, c + 2, 94, col)                          # the plate
            w.rect(c, 94, c + 1, 86, col)
            w.rect(c, 87, c + 4, 86, col)
            w.rect(c + 3, 89, c + 4, 86, col)
            if not then:
                rust_run(w, c, 93, 22, RUST, 0.45, 1)


def hall_wall(w, then, panel=False):
    """The harness room's hall: tar to 48, whitewash, an oak peg rail at 116..124, its pegs every 16. `panel`
    (the house bigger: the bone room's secret, a panel beside the largest case that opens by USE): the same wall
    with a door's hairline seams in it (columns 1 and 62, up to 132), no pegs on it, a finger hole."""
    def fn(x, z):
        if z <= 48:
            return tar(x, z, then, 41)
        if 116 < z <= 124:
            c = jt(OAK, x, z // 3, 42, 0.05)
            if z in (117, 124):
                c = shade(c, 0.75)
            if not then:
                c = wood_now(c, x, 200, 43)
                if h32(x // 21, 0, 44) < 0.3:
                    return wash(x, z, then, 45)                     # the rail gone there
            return c
        return wash(x, z, then, 45)
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        xw = (w.shift + c) % 64
        if xw % 16 == 8 and (then or h32(xw, 3, 46) < 0.5) and not panel:
            col = shade(OAK, 1.15) if then else (120, 110, 94)
            w.rect(c - 1, 116, c + 2, 112, col)
            w.at(c - 1, 112, shade(col, 0.6))
    if panel:
        seam(w, 1, 62, 132)
        for c in range(w.w):
            if (w.shift + c) % 64 in (55, 56):
                w.rect(c, 68, c + 1, 62, (30, 28, 26))                  # the finger hole


def seam(w, x1, x2, top):
    """A door's outline cut in a wall: hairline dark seams at columns x1 and x2 (of 64) from the floor to `top`
    and across at `top`, each with a lit edge beside it."""
    for c in range(w.w):
        xw = (w.shift + c) % 64
        if xw in (x1, x2):
            w.rect(c, top, c + 1, w.bot, (24, 22, 20))
        elif xw in (x1 + 1, x2 - 1):
            for z in range(int(w.bot) + 1, top):
                p = w.get(c, z)
                if p:
                    w.at(c, z, shade(p, 1.12))
        if x1 <= xw <= x2:
            w.rect(c, top + 1, c + 1, top, (24, 22, 20))


def pens_wall(w, then, panel=False):
    """An iron kicking plate to 12, creosoted upright boards to 96, a capping rail to 102, whitewash above.
    NOW: the plate rusted, the boards grey and rotted through at the foot, here and there one gone to the brick.
    `panel` (the house bigger: the surgery's drug cupboard, a secret that opens by USE): the boarding with a door's
    seams in it up to 112, a small iron keyhole plate, no board gone."""
    def fn(x, z):
        if z <= 12:
            c = iron(x, z, then, 21)
            if z == 12:
                c = shade(c, 1.6)
            return c
        if z <= 96:
            c = boards_v(x, z, then, 22)
            if not then:
                if h32(x // 8, 5, 23) < 0.1 and not panel:
                    return raw_brick(x, z, 24)                       # a board gone
                c = wood_now(mix(c, PEN_N, 0.6), x, z, 25, 34, 12)
            return c
        if z <= 102:
            c = jt(CREO, x, z, 26, 0.05)
            if z == 102:
                c = shade(c, 1.25)
            elif z == 97:
                c = (18, 14, 10)
            return c if then else wood_now(mix(c, PEN_N, 0.6), x, z, 27, 0)
        return wash(x, z, then, 28, floor=102, fallen=0.2)
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        if (w.shift + c) % 16 == 8:
            w.at(c, 6, IRON_HI if then else (150, 100, 64))         # the plate's bolts
    if panel:
        seam(w, 2, 61, 112)
        for c in range(w.w):
            if (w.shift + c) % 64 in (50, 51, 52, 53):
                w.rect(c, 66, c + 1, 58, IRON if then else (112, 80, 58))     # the keyhole plate
            if (w.shift + c) % 64 == 51:
                w.rect(c, 64, c + 2, 60, (8, 8, 8))


def ledge_face(w, then):
    """NOW: the pen's wall's lowest 48 rows: the boards broken off at ragged heights, the brick behind them."""
    pens_wall(w, then)
    for c in range(w.w):
        xw = (w.shift + c) % 64
        top = 36 + int(8 * h32(xw // 8, 1, 31)) + int(2 * h32(xw, 2, 32))
        for z in range(top + 1, 49):
            w.at(c, z, raw_brick(xw, z, 33))
        w.at(c, top, (170, 150, 120))                                # the splintered end
        w.at(c, 48, shade(MORTAR, 0.7))


def plank_gate(x, z, then, seed, ledges, base=WOOD, foot=48):
    """A plank gate, ledged and braced: upright planks, ledges across, a brace rising from hinge to latch
    between each pair of ledges; tarred to `foot`. (The straps, the bolt: strap_hinges.)"""
    c = boards_v(x, z, then, seed, base)
    for k, (a, b) in enumerate(ledges):
        if a < z <= b:
            c = jt(shade(base, 1.1), x, z // 4, seed + 2, 0.04)
            if z in (a + 1, b):
                c = shade(c, 0.7 if z == a + 1 else 1.15)
            break
    else:
        for (a1, b1), (a2, b2) in zip(ledges, ledges[1:]):
            if b1 < z <= a2:
                zc = b1 + (x - 4) * (a2 - b1) / 56
                d = z - zc
                if 4 <= x <= 60 and abs(d) <= 4:
                    c = jt(shade(base, 1.06), x, z // 4, seed + 3, 0.04)
                    if abs(d) > 3.2:
                        c = shade(c, 0.7)
    if z <= foot:
        t = tar(x, z, then, seed + 4, foot)
        c = shade(t, 0.55) if x % 8 == 0 else t
    if not then and z > foot:
        c = wood_now(mix(c, WOOD_N, 0.5), x, z, seed + 5, 30, foot)
    return c


def strap_hinges(w, then, zs, reach=44):
    """Black iron strap hinges from each gate's hinge side (x 0) along its ledges; their bolts; a bolt."""
    col = IRON if then else (112, 80, 58)
    for c in range(w.w):
        xw = (w.shift + c) % 64
        for zc in zs:
            if xw <= reach:
                t = 2 if xw < reach - 10 else 1 + (reach - xw) // 6
                w.rect(c, zc + t, c + 1, zc - t - 1, col)
                if xw % 10 == 6:
                    w.at(c, zc, shade(col, 1.9))
            if xw in (0, 1):
                w.rect(c, zc + 4, c + 1, zc - 5, shade(col, 0.7))           # the knuckle
    if not then:
        for c in range(w.w):
            xw = (w.shift + c) % 64
            if xw in (12, 30):
                for zc in zs:
                    rust_run(w, c, zc - 3, 14, RUST, 0.5, 1)


def bolt(w, then, zc):
    col = IRON if then else (112, 80, 58)
    for c in range(w.w):
        xw = (w.shift + c) % 64
        if 46 <= xw <= 62:
            w.rect(c, zc + 2, c + 1, zc - 2, col)                          # the bolt's barrel
        if xw in (52, 53):
            w.rect(c, zc + 6, c + 1, zc + 1, col)                          # its knob
        if xw in (47, 61):
            w.rect(c, zc + 4, c + 1, zc - 4, shade(col, 1.6))              # its staples


GL_LEDGES = ((12, 22), (66, 76), (120, 130), (174, 184))


def gate_leaf(w, then):
    """A gate's leaf: a plank gate, ledged and braced, tarred to 48, strap hinges, a bolt at 92."""
    w.fill(w.z0, w.bot, lambda x, z: plank_gate(x, z, then, 121, GL_LEDGES))
    strap_hinges(w, then, [(a + b) // 2 for a, b in GL_LEDGES[1:]])
    bolt(w, then, 92)


def gate_reveal(w, then):
    """A gate's jamb: an oak post, tarred to 48, an iron guide down its middle; NOW grey, the iron rusted."""
    def fn(x, z):
        if z <= 48:
            c = tar(x, z, then, 131)
        else:
            c = jt(OAK, x // 2, z // 6, 132, 0.05)
            c = shade(c, 0.75) if x % 16 in (0, 15) else c
            if not then:
                c = wood_now(c, x, z, 133, 24, 48)
        if x % 16 in (6, 7, 8, 9):
            c = iron(x, z, then, 134)
            if x % 16 == 6:
                c = shade(c, 1.5)
        return c
    w.fill(w.z0, w.bot, fn)


def hatch_surround(w, then):
    """A hatch's surround: tar to 20 under it, an iron lip 20..24 (the sill's edge), oak jambs 24..56, an oak
    head 56..66 with its iron lip at 56..58, whitewash over it."""
    def fn(x, z):
        if z <= 20:
            return tar(x, z, then, 141, 20)
        if z <= 24:
            c = iron(x, z, then, 142)
            return shade(c, 1.7) if z == 24 else c
        if z <= 66:
            if z <= 58 and z > 56:
                c = iron(x, z, then, 143)
                return shade(c, 1.4) if z == 57 else c
            c = jt(OAK, x // 2, z // 5, 144, 0.06)
            if z in (66, 59):
                c = shade(c, 0.7)
            return c if then else wood_now(c, x, z, 145, 0)
        return wash(x, z, then, 146, floor=66)
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        if (w.shift + c) % 16 == 8:
            w.at(c, 62, IRON if then else RUST)
            w.at(c, 22, IRON_HI if then else (150, 100, 64))


def turnstile_jamb(w, then):
    """A turnstile's jamb: an oak post, tarred to 48, black iron bands; NOW a rotted stump of it."""
    def fn(x, z):
        if z <= 48:
            c = tar(x, z, then, 151)
        else:
            c = jt(OAK, x // 2, z // 6, 152, 0.05)
            c = shade(c, 0.8 + 0.3 * abs(math.sin(x * 0.2)))
        if z % 24 in (0, 1, 2, 3) and z > 48:
            c = iron(x, z, then, 153)
        if not then and z > 48:
            c = wood_now(c, x, z, 154, 20, 48)
            if z > 66 + 18 * h32(x // 4, 0, 155):
                c = mix(c, (60, 52, 44), 0.5)
        return c
    w.fill(w.z0, w.bot, fn)


# --- the yard ---------------------------------------------------------------------------------------------------
def coping(x, z, then, seed):
    """Blue bricks on edge."""
    if x % 6 == 0 or z == 244:
        return jt(JOINT, x, z, seed, 0.1) if then else jt((96, 98, 100), x, z, seed, 0.1)
    c = jt(PAVE, x // 6, 0, seed, 0.1)
    if z == 256:
        c = shade(c, 1.25)
    return c if then else mix(c, (140, 144, 140), 0.35)


def window(x, z, then, seed, x1=20, x2=44, z1=200, z2=232):
    """A small stable window: a black frame, four panes, a slate sill under it. None outside it."""
    xm = x % 64
    if z1 - 3 < z <= z1 and x1 - 2 <= xm < x2 + 2:
        return jt(SLATE if then else SLATE_N, x, z, seed, 0.05) if z < z1 else shade(SLATE, 1.5)
    if not (z1 < z <= z2 and x1 <= xm < x2):
        return None
    if xm in (x1, x1 + 1, x2 - 2, x2 - 1, (x1 + x2) // 2) or z in (z1 + 1, z1 + 2, z2, z2 - 1, (z1 + z2) // 2):
        return (22, 22, 22) if then else (70, 68, 64)
    if then:
        g = shade((70, 88, 104), 1 + 0.4 * ((xm - x1) + (z - z1)) / 56)
        if (xm - x1) - (z - z1) // 2 in (4, 5):
            g = shade(g, 1.4)
        return g
    if h32(xm // 12, z // 16, seed + 1) < 0.6:
        return (10, 10, 12) if h32(x, z, seed + 2) < 0.85 else (96, 104, 110)
    return (60, 70, 76)


def yard_front(w, then):
    """The house's front: tar to 48, whitewashed brick, a row of small black-framed windows (200..232), the
    blue brick coping (244..256)."""
    def fn(x, z):
        if z <= 48:
            return tar(x, z, then, 61)
        if z > 244:
            return coping(x, z, then, 62)
        if z == 244:
            return coping(x, z, then, 62)
        c = window(x, z, then, 63)
        return c if c is not None else wash(x, z, then, 64)
    w.fill(w.z0, w.bot, fn)


def pier(x, z, c):
    """A pier every 64: the wall's face steps out (its edges lit and shaded)."""
    xm = x % 64
    if xm == 0:
        return shade(c, 0.72)
    if xm == 1:
        return shade(c, 1.08)
    if xm == 15:
        return shade(c, 0.85)
    return c


def yard_wall(w, then):
    """The yard's other walls: tar to 48, whitewashed brick with piers every 64, the blue brick coping."""
    def fn(x, z):
        if z >= 244:
            return coping(x, z, then, 71)
        c = tar(x, z, then, 72) if z <= 48 else wash(x, z, then, 73)
        return pier(x, z, c)
    w.fill(w.z0, w.bot, fn)


def shelter_mass(w, then):
    """The shelter: a black fascia (112..120), black weatherboard (120..232), a row of slates (232..256)."""
    def fn(x, z):
        if z <= 120:
            c = jt((30, 30, 30) if then else (82, 80, 76), x, z, 81, 0.06)
            return shade(c, 1.6) if z <= 113 else c
        if z <= 232:
            b = (z - 121) % 14
            base = (58, 56, 54) if then else (100, 98, 92)
            c = jt(base, x // 16 + (z - 121) // 14 * 5, 0, 82, 0.08)
            c = jt(c, x, z // 3, 83, 0.03)
            if b == 0:
                c = (6, 6, 6) if then else (40, 38, 36)                  # the lap's shadow
            elif b == 1:
                c = shade(c, 0.6)
            elif b == 13:
                c = shade(c, 1.7)
            elif b == 12:
                c = shade(c, 1.3)
            if not then and h32(x // 24, (z - 121) // 14, 84) < 0.08:
                c = DARK                                                # a board gone
            return c
        row = (z - 233) // 8
        sx = (x + (6 if row % 2 else 0)) % 12
        if sx == 0 or (z - 233) % 8 == 0:
            return JOINT if then else (70, 74, 80)
        c = jt(SLATE if then else SLATE_N, (x + 6 * (row % 2)) // 12, row, 85, 0.1)
        if not then and h32((x + 6 * (row % 2)) // 12, row, 86) < 0.12:
            c = (16, 16, 18)                                            # a slate slipped
        return c
    w.fill(w.z0, w.bot, fn)


def sill(w, then):
    """A slate sill (0..8); black-painted timber to 148 (the glass's frame, the front door's reveal); whitewash
    over it."""
    def fn(x, z):
        if z <= 8:
            c = jt(SLATE if then else SLATE_N, x, z, 91, 0.05)
            return shade(c, 1.4) if z == 8 else c
        if z <= 148:
            c = jt((24, 24, 24), x, z // 4, 92, 0.1)
            if z == 148:
                c = (60, 60, 60)
            if not then:
                c = jt((76, 74, 70), x, z // 4, 92, 0.1)
                if patch(x, z, 93, 10) < 0.35:
                    c = jt((126, 116, 100), x, z, 94, 0.05)             # the paint flaked to the timber
            return c
        return wash(x, z, then, 95)
    w.fill(w.z0, w.bot, fn)


GW_LEDGES = ((12, 22), (82, 92), (154, 164))


def gateway(w, then):
    """The big run's gateway THEN, shut: a pair of plank gates (0..176), ledged and braced, tarred to 48, strap
    hinges; a black beam over it (176..186), whitewash above."""
    def fn(x, z):
        if z > 186:
            return wash(x, z, then, 101)
        if z > 176:
            c = jt((28, 28, 28), x, z, 102, 0.08)
            return shade(c, 2) if z == 177 else c
        return plank_gate(x, z, then, 103, GW_LEDGES)
    w.fill(w.z0, w.bot, fn)
    strap_hinges(w, then, [(a + b) // 2 for a, b in GW_LEDGES[1:]], 48)
    bolt(w, then, 120)


def house_door(w, then):
    """The front door THEN (64 x 128): a blue-grey stable door in two halves, matchboarded, black strap hinges,
    a thumb latch and a padlocked hasp ('Locked for the night'), in its black surround."""
    def fn(x, z):
        if x < 4 or x >= 60 or z > 123:
            return jt((24, 24, 24), x, z, 111, 0.08)
        c = jt(BLUEDOOR, x // 8, 0, 112, 0.03)
        c = jt(c, x, z // 6, 113, 0.025)
        if (x - 4) % 8 == 0:
            c = shade(c, 0.66)                                        # the matchboards' V
        if 62 <= z <= 66:
            c = shade(BLUEDOOR, 1.15 if z == 66 else 0.8)             # the halves' meeting rail
        if z <= 4:
            c = shade(BLUEDOOR, 0.7)
        return c
    w.fill(w.z0, w.bot, fn)
    for zc in (24, 104):                                              # the straps
        w.rect(4, zc + 2, 40, zc - 2, IRON)
        w.rect(40, zc + 1, 44, zc - 1, IRON)
        for c in (10, 20, 30):
            w.at(c, zc, IRON_HI)
    w.rect(48, 74, 50, 58, IRON)                                      # the latch's handle
    w.rect(46, 75, 52, 73, IRON)
    w.rect(46, 59, 52, 57, IRON)
    w.rect(50, 86, 58, 82, IRON)                                      # the hasp, its padlock
    w.rect(52, 82, 57, 75, (54, 56, 60))
    w.frame(52, 82, 57, 75, IRON, 1)


# === the house bigger's furniture (NOW only): bodies, not boxes of wall board ====================================
MAHOG = (104, 66, 40)             # the Institute's furniture: polished mahogany-brown, French-polished
MAHOG_N = (112, 90, 70)           # forty years: the polish gone dull and grey
ENAMEL = (204, 206, 198)          # the surgery's steel, white enamelled
ENAMEL_N = (168, 168, 158)


def polish(x, z, then, seed, base=MAHOG):
    """Polished wood: a fine grain along the height, a soft sheen; NOW dull, dusty, scuffed."""
    c = jt(base, x // 3, z // 9, seed, 0.06)
    c = jt(c, x, z // 2, seed + 1, 0.03)
    if then:
        return c
    c = mix(c, MAHOG_N, 0.55)
    if h32(x // 2, z, seed + 2) < 0.012:
        c = shade(c, 1.2)                                           # a scuff
    return c


def furniture_side(w, then, kind="desk"):
    """A body's side (the house bigger): `kind` desk, lectern or cabinet: polished wood framed in panels 32 wide
    (stiles and rails a shade darker, the panel's bevel lit on top and left), a black kick at the foot, a lip
    under the top; plinth: a dais' or an exhibit's plinth, dark wood with a lit edge; steel: the surgery table's
    base, white enamelled steel, a dark kick, NOW chipped to rust."""
    top, bot = w.z0, w.bot
    if kind == "steel":
        def fn(x, z):
            if z <= bot + 4:
                return (40, 40, 42) if then else (58, 54, 50)
            c = jt(ENAMEL if then else ENAMEL_N, x // 4, z // 4, 401, 0.03)
            if z > top - 3:
                c = shade(c, 1.1 if z == top else 0.8)
            elif x % 32 in (0, 31):
                c = shade(c, 0.82)
            if not then and vn(x, z, 402, 4) < 0.16:
                return mix(RUST, (70, 50, 40), h32(x, z, 403))
            return c
        w.fill(top, bot, fn)
        return
    if kind == "plinth":
        def fn(x, z):
            if z == top:
                return shade(OAK, 1.2) if then else (150, 140, 120)
            if z <= bot + 1:
                return (24, 20, 18)
            return polish(x, z, then, 411, shade(MAHOG, 0.7))
        w.fill(top, bot, fn)
        return
    seed = {"desk": 421, "lectern": 431, "cabinet": 441}.get(kind, 421)

    def fn(x, z):
        if z <= bot + 3:
            return (22, 18, 16) if then else (44, 38, 34)           # the kick
        if z > top - 3:
            c = polish(x, z, then, seed + 5, shade(MAHOG, 1.15))     # the lip under the top
            return shade(c, 0.7) if z == top - 2 else c
        u = x % 32
        inner = 4 <= u <= 27 and bot + 8 < z <= top - 7
        c = polish(x, z, then, seed, MAHOG if inner else shade(MAHOG, 0.86))
        if inner and (u == 4 or z == top - 7):
            c = shade(c, 1.2)                                       # the panel's bevel, lit
        elif inner and (u == 27 or z == bot + 9):
            c = shade(c, 0.7)
        return c
    w.fill(top, bot, fn)


WALLS = {"YF": yard_front, "YW": yard_wall, "SM": shelter_mass, "SL": sill, "GW": gateway, "HD": house_door,
         "HW": hall_wall, "RW": runs_wall, "PW": pens_wall, "LF": ledge_face, "GL": gate_leaf, "GR": gate_reveal,
         "HS": hatch_surround, "KW": passage_wall, "TS": turnstile_jamb, "FU": furniture_side}


# === flats =====================================================================================================
def setts(then):
    """Granite setts, 16 by 8, staggered, domed, dark joints; NOW moss in the joints, some gone to the earth."""
    def fn(x, y):
        row = y // 8
        off = 8 if row % 2 else 0
        sx, sy = (x + off) % 16, y % 8
        k = ((x + off) // 16, row)
        if sx == 0 or sy == 0:
            if not then and h32(x, y, 201) < 0.55:
                return jt((70, 96, 52), x, y, 202, 0.15)
            return jt((40, 42, 46), x, y, 203, 0.1)
        if not then and h32(k[0], k[1], 204) < 0.06:
            return jt((70, 60, 48), x, y, 205, 0.15)                   # a sett gone: the earth
        c = jt(SETT, k[0] * 3, k[1], 206, 0.12)
        c = mix(c, (130, 118, 104), 0.3 * h32(k[0], k[1], 207))
        f = 1 - 0.18 * (((sx - 8) / 8) ** 2 + ((sy - 4) / 4) ** 2)
        if sx + sy < 6:
            f += 0.06
        c = shade(jt(c, x, y, 208, 0.04), f)
        if not then:
            c = shade(mix(c, (128, 130, 124), 0.2), 0.8 + 0.35 * h32(k[0], k[1], 209))     # heaved
        return c
    return flat(fn)


def rafters(then, seed=211, boards=(128, 108, 82), wash_it=False):
    """A lean-to's underside: creosoted rafters every 16 (along y), boards across them."""
    def fn(x, y):
        if x % 16 < 4:
            c = jt(CREO, x, y // 4, seed, 0.06)
            c = shade(c, 1.3) if x % 16 == 0 else c
            return c if then else mix(c, (90, 80, 66), 0.4)
        base = WASH if wash_it else boards
        c = jt(base, x // 16, y // 8, seed + 1, 0.06 if not wash_it else 0.03)
        if y % 8 == 0:
            c = shade(c, 0.8)
        if not then:
            c = mix(c, (110, 106, 96), 0.4)
            if h32(x // 16, y // 8, seed + 2) < 0.12:
                return (10, 10, 12)                                     # a board gone: the dark above
            c = mix(c, (70, 66, 52), 0.3 * h32(x // 5, y // 5, seed + 3))
        return c
    return flat(fn)


def sill_top(then):
    def fn(x, y):
        c = jt(SLATE if then else SLATE_N, x, y // 3, 221, 0.05)
        return shade(c, 1.15) if y % 21 == 0 else c
    return flat(fn)


def hall_floor(then):
    """A brick floor in basket weave (blue brick, brindled); NOW (the hall is NOW only) dirt, cracks, a brick gone."""
    def fn(x, y):
        cx, cy = x // 16, y // 16
        u, v = x % 16, y % 16
        if (cx + cy) % 2:
            k, joint = (cx, cy, v // 8), (u == 0 or v % 8 == 0)
        else:
            k, joint = (cx, cy, u // 8 + 2), (v == 0 or u % 8 == 0)
        if joint:
            return jt((70, 68, 66) if then else (96, 92, 86), x, y, 231, 0.08)
        kk = k[0] * 7 + k[1] * 3 + k[2]
        c = jt((88, 88, 100), kk, 0, 232, 0.1)
        c = mix(c, (120, 94, 80), 0.45 * h32(kk, 1, 233))
        c = jt(c, x, y, 234, 0.04)
        if not then:
            c = mix(c, (118, 112, 100), 0.3)
            if h32(kk, 2, 235) < 0.05:
                return jt((60, 52, 44), x, y, 236, 0.1)
            if abs(math.sin(x * 0.17 + 2 * math.sin(y * 0.11))) < 0.04:
                c = (40, 38, 36)
            c = mix(c, (96, 86, 64), 0.25 * h32(x // 6, y // 6, 237))
        return c
    return flat(fn)


def plain_boards(then, seed, joist=32, base=WASH):
    """A ceiling of whitewashed boards on tarred joists every `joist`; NOW grey, stained, boards gone."""
    def fn(x, y):
        if x % joist < 5:
            c = jt((36, 34, 32), x, y // 4, seed, 0.08)
            if x % joist == 0:
                c = shade(c, 1.6)
            return c if then else jt((86, 82, 76), x, y // 4, seed, 0.08)
        c = jt(base, x // joist, y // 8, seed + 1, 0.025)
        if y % 8 == 0:
            c = shade(c, 0.86)
        if not then:
            c = mix(c, (150, 150, 138), 0.5)
            c = mix(c, (100, 92, 70), 0.35 * h32(x // 7, y // 7, seed + 2))
            if h32(x // joist, y // 8, seed + 3) < 0.1:
                return (10, 10, 12)
        return c
    return flat(fn)


def run_floor(then):
    """Blue brick paviours (16 by 8, chequered in four), 128; a dished gutter along x at y 56..72; NOW heaved,
    moss in the joints, muck in the gutter."""
    def fn(x, y):
        if 56 <= y < 72:
            d = abs(y - 63.5) / 8
            if x % 16 == 0:
                c = JOINT
            else:
                c = shade(jt(PAVE if then else PAVE_N, x // 16, 99, 251, 0.08), 0.62 + 0.4 * d)
                if then and y in (63, 64) and x % 7 < 4:
                    c = shade(c, 1.5)                                   # wet
            if not then and d < 0.55:
                c = mix(c, (52, 44, 34), 0.7)
            return c
        row = y // 8
        off = 8 if row % 2 else 0
        sx, sy = (x + off) % 16, y % 8
        k = ((x + off) // 16, row)
        if sx == 0 or sy == 0:
            if not then and h32(x, y, 252) < 0.5:
                return jt((76, 102, 56), x, y, 253, 0.15)
            return JOINT if then else (66, 70, 76)
        c = jt(PAVE if then else PAVE_N, k[0] * 5, k[1], 254, 0.08)
        if sx == 8 or sy == 4:
            c = shade(c, 0.84)                                         # the chequer's grooves
        c = jt(c, x, y, 255, 0.03)
        if not then:
            c = shade(c, 0.84 + 0.26 * h32(k[0], k[1], 256))
            if h32(k[0], k[1], 257) < 0.08 and abs(sx - 2 - sy * 1.5) < 0.6:
                c = (40, 40, 42)                                        # a cracked paviour
        return c
    return flat(fn, 128)


def _strands(im, n, seed, cols, size, ln=(4, 9)):
    r = random.Random(seed)
    for _ in range(n):
        x0, y0 = r.uniform(0, size), r.uniform(0, size)
        a = r.uniform(0, math.pi)
        L = r.uniform(*ln)
        col = r.choice(cols)
        for i in range(int(L * 2)):
            x = int(x0 + math.cos(a) * i / 2) % size
            y = int(y0 + math.sin(a) * i / 2) % size
            im.set(x, y, col)


def straw_floor(then, size=64, seed=271):
    """Straw over paviours: thick and yellow, the paviours showing where it is trodden thin; NOW black and thin
    over heaved paviours."""
    def base(x, y):
        row = y // 8
        off = 8 if row % 2 else 0
        if (x + off) % 16 == 0 or y % 8 == 0:
            c = JOINT if then else (64, 66, 70)
        else:
            c = jt(PAVE if then else PAVE_N, (x + off) // 16 * 5, row, seed, 0.08)
            if not then:
                c = shade(c, 0.78 + 0.18 * h32((x + off) // 16, row, seed + 1))
        thin = vn(x, y, seed + 2, 16) * 0.85 + h32(x // 2, y // 2, seed + 5) * 0.15 < (0.28 if then else 0.36)
        if not thin:
            c = jt((150, 118, 52), x, y, seed + 3, 0.15) if then else jt((70, 62, 46), x, y, seed + 3, 0.15)
        return c
    im = flat(base, size)
    if then:
        _strands(im, 15 * size, seed + 4, [(222, 190, 98), (196, 160, 74), (238, 214, 132), (176, 140, 60),
                                           (230, 200, 110)], size)
    else:
        _strands(im, 6 * size, seed + 4, [(66, 58, 44), (88, 78, 56), (54, 48, 38), (104, 94, 68)], size)
    return im


def weigh_plate(then):
    """Pen 1's floor: an oak platform 240 by 256 (columns 0..240) in an iron frame, iron straps across at every
    64, four bolts; straw blown on it."""
    def fn(x, y):
        if x >= 240:
            return (30, 30, 30)
        if x < 6 or x >= 234 or y < 6 or y >= 250:
            c = iron(x, y, then, 281)
            if x in (5, 234) or y in (5, 250):
                c = shade(c, 1.6)
            return c
        if (y - 6) % 61 < 4 and 6 < y < 248:
            return shade(iron(x, y, then, 282), 1.3 if (y - 6) % 61 == 0 else 1)
        c = jt(OAK, (x - 6) // 16, 0, 283, 0.08)
        c = jt(c, x, y // 6, 284, 0.04)
        if (x - 6) % 16 == 0:
            c = (40, 30, 22)
        if not then:
            c = wood_now(c, x, 999, 285)
            if h32((x - 6) // 16, y // 20, 286) < 0.04:
                c = DARK
        return c
    im = flat(fn, 256)
    for cx, cy in ((12, 12), (228, 12), (12, 244), (228, 244)):
        im.disc(cx, cy, 3, IRON_HI if then else (140, 96, 64))
    r = random.Random(287)
    cols = [(222, 190, 98), (196, 160, 74)] if then else [(70, 62, 46), (90, 80, 58)]
    for _ in range(180):
        x0, y0, a = r.uniform(8, 230), r.uniform(8, 246), r.uniform(0, math.pi)
        col = r.choice(cols)
        for i in range(r.randint(6, 14)):
            im.set(int(x0 + math.cos(a) * i / 2), int(y0 + math.sin(a) * i / 2), col)
    return im


def rubble(then):
    """NOW: a ledge's top: broken board ends, brick and mortar, black straw."""
    def fn(x, y):
        r = h32(x // 4, y // 4, 291)
        if r < 0.35:
            return jt(BRICK, x, y, 292, 0.15)
        if r < 0.55:
            return jt((120, 104, 84), x // 2, y // 6, 293, 0.12)         # board ends
        if r < 0.8:
            return jt(MORTAR, x, y, 294, 0.1)
        return (54, 48, 40)
    im = flat(fn)
    _strands(im, 60, 295, [(64, 58, 44), (86, 78, 56)], 64)
    return im


def gate_top(then, seed=301):
    """A gate's and a hatch's head and sill: oak boards along x, an iron lip along each edge (every 16)."""
    def fn(x, y):
        if y % 16 in (0, 15):
            c = iron(x, y, then, seed)
            return shade(c, 1.4) if y % 16 == 0 else c
        c = jt(OAK, 0, y // 5, seed + 1, 0.06)
        c = jt(c, x // 3, y, seed + 2, 0.03)
        if y % 16 in (5, 10):
            c = shade(c, 0.7)
        return c if then else wood_now(c, x, 999, seed + 3)
    return flat(fn)


def concrete(then):
    """Plain trowelled concrete: the trowel's arcs faint in it, a sawn joint every 64; NOW cracked, damp."""
    def fn(x, y):
        if x == 0 or y == 0:
            return (120, 118, 112) if then else (100, 98, 92)
        c = jt(CONC, x, y, 311, 0.03)
        best = min(math.hypot(x - cx - 10 * h32(cx, cy, 314), y - cy - 10 * h32(cy, cx, 315))
                   for cx in (0, 32, 64) for cy in (0, 32, 64))
        c = shade(c, 1 + 0.014 * math.sin(best * 0.5 + 3 * vn(x, y, 316, 24)))
        if not then:
            c = mix(c, (150, 148, 138), 0.2)
            if abs(math.sin(x * 0.09 + 2.5 * math.sin(y * 0.07))) < 0.035:
                c = (52, 50, 46)
            c = mix(c, (80, 82, 66), 0.35 * h32(x // 9, y // 9, 312))
        return c
    im = flat(fn)
    if not then:
        _strands(im, 30, 313, [(70, 62, 46), (90, 80, 58)], 64)
    return im


def leather_top(then):
    """The furniture's top (the house bigger): dark green-black leather, its grain mottled; NOW dusty grey-green,
    a ring or two where something stood."""
    def fn(x, y):
        c = jt((38, 46, 36), x // 2, y // 2, 451, 0.12)
        c = shade(c, 1 + 0.08 * (vn(x, y, 452, 9) - 0.5))
        if then:
            return c
        return mix(c, (96, 98, 88), 0.35 + 0.2 * vn(x, y, 453, 16))
    return flat(fn)


def steel_top(then):
    """The surgery table's top: brushed steel, light, its long strokes along x, a drain groove round its edge
    every 64; NOW dull, stained brown."""
    def fn(x, y):
        if y in (3, 60):
            return (110, 114, 118) if then else (96, 92, 86)
        c = jt((196, 202, 206), x // 16, y, 461, 0.035)
        if then:
            return c
        c = mix(c, (160, 158, 150), 0.4)
        if vn(x, y, 462, 12) < 0.2:
            c = mix(c, (120, 84, 60), 0.4)
        return c
    return flat(fn)


FLATS = {"YG": setts, "SC": rafters, "SF": sill_top, "HF": hall_floor,
         "HC": lambda then: plain_boards(then, 241, 32), "RF": run_floor,
         "RC": lambda then: plain_boards(then, 261, 32), "PF": straw_floor, "WP": weigh_plate,
         "PC": lambda then: rafters(then, 331, wash_it=True), "LT": rubble, "GT": gate_top,
         "KF": concrete, "KK": lambda then: plain_boards(then, 321, 64), "TF": lambda then: gate_top(then, 341),
         "FT": lambda then: leather_top(then), "ST": lambda then: steel_top(then)}


# === pictures: slates in thin oak frames, white chalk capitals ===================================================
def slate(w, c1, ztop, c2, zbot, then, seed, fw=2):
    """A slate in a thin oak frame (covering heights zbot < z <= ztop); a smudge or two of old chalk; NOW cracked."""
    fr = OAK if then else (138, 126, 106)
    w.rect(c1, ztop, c2, zbot, fr)
    w.frame(c1, ztop, c2, zbot, shade(fr, 0.62), 1)
    w.rect(c1 + 1, ztop - 1, c2 - 1, ztop - 2, shade(fr, 1.18))
    sc = SLATE if then else SLATE_N
    for c in range(c1 + fw, c2 - fw):
        for z in range(zbot + fw + 1, ztop - fw + 1):
            col = jt(sc, c // 2, z // 2, seed, 0.05)
            if (c + 2 * z) % 37 == 0:
                col = shade(col, 1.08)
            w.at(c, z, col)
    r = random.Random(seed)
    for _ in range(max(1, (c2 - c1) // 50)):
        smudge(w, r.uniform(c1 + 8, c2 - 8), r.uniform(zbot + 6, ztop - 6), r.uniform(6, 16), r.uniform(2, 4),
               (c1 + fw, ztop - fw, c2 - fw, zbot + fw), 0.16 if then else 0.2)
    for cx in (c1 + 1, c2 - 2):
        w.at(cx, ztop - 1, IRON)                                       # the nails


def smudge(w, cx, cz, rx, rz, box, a):
    """A soft smear of chalk, inside the box (c1, ztop, c2, zbot)."""
    c1, zt, c2, zb = box
    for c in range(int(cx - rx), int(cx + rx) + 1):
        for z in range(int(cz - rz), int(cz + rz) + 1):
            d = ((c - cx) / rx) ** 2 + ((z - cz) / rz) ** 2
            if d < 1 and c1 <= c < c2 and zb < z <= zt:
                w.at(c, z, CHALK, a * (1 - d))


def crack(w, c1, ztop, c2, zbot, seed, fw=2):
    """NOW: a crack across the slate, jagged, from its top edge to its bottom or a side."""
    r = random.Random(seed)
    c = r.uniform(c1 + (c2 - c1) * 0.2, c1 + (c2 - c1) * 0.8)
    drift = r.choice((-1, 1)) * r.uniform(0.2, 0.7)
    for z in range(ztop - fw, zbot + fw, -1):
        c += drift + r.uniform(-0.8, 0.8)
        if c < c1 + fw or c >= c2 - fw:
            break
        w.at(int(c), z, (22, 24, 28))
        w.at(int(c) + 1, z, shade(SLATE_N, 1.25))


def chalk_text(w, s, c0, ztop, then, seed, scale=1, col=CHALK):
    """A line of chalk capitals, its left at c0, its top at ztop: each letter a little up or down, the chalk's
    grain in it; NOW half rubbed off (but every letter still there)."""
    r = random.Random(seed * 131 + len(s))
    for n, ch in enumerate(s):
        if ch == " ":
            continue
        im = Img(5 * scale, 5 * scale, (0, 0, 0, 0))
        text(im, ch, 0, 0, (255, 255, 255), scale)
        dz = r.choice((0, 0, 0, 1, -1)) if scale == 1 else r.randint(-1, 1) * max(1, scale // 2)
        rub = r.random() < 0.35
        for y in range(im.h):
            for x in range(im.w):
                if not im.px[y * im.w + x][3]:
                    continue
                c, z = c0 + n * 6 * scale + x, ztop + dz - y
                g = h32(c, z, seed)
                if then:
                    a = 0.5 if g < 0.06 else 0.82 + 0.18 * h32(c, z, seed + 1)
                elif scale == 1:
                    a = 0.45 if g < 0.12 else 0.66 + 0.26 * h32(c, z, seed + 1)
                else:
                    a = 0.2 if g < (0.3 if rub else 0.15) else 0.6 + 0.3 * h32(c, z, seed + 1)
                w.at(c, z, col, a)


def chalk_lines(w, lines, cx, ztop, then, seed, scales, gap=3, left=None):
    z = ztop
    for k, (s, sc) in enumerate(zip(lines, scales)):
        c0 = cx - (len(s) * 6 * sc - sc) // 2 if left is None else left
        chalk_text(w, s, c0, z, then, seed + k, sc)
        z -= 5 * sc + gap
    return z


def tick(w, c, z, then, s=1):
    """A chalk tick, its foot at (c + 2s, z - 4s)."""
    pts = [(0, 2), (1, 3), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)]
    a = 0.9 if then else 0.7
    for (dx, dz) in pts:
        for i in range(s):
            for j in range(s):
                w.at(c + dx * s + i, z - dz * s - j, CHALK, a)


def slate_lines(w, spec, then, ztop, scales, pad, seed, gap=3, extra=0, fw=2):
    """A slate sized to its lines, centred on the wall, its top at ztop; the lines chalked on it. Returns its
    box (c1, c2, zbot)."""
    lines = spec["lines"]
    tw = max(text_width(s, sc) for s, sc in zip(lines, scales))
    hh = sum(5 * sc for sc in scales) + gap * (len(lines) - 1)
    cx = w.w // 2
    c1, c2 = max(0, cx - tw // 2 - pad - fw), min(w.w, cx + (tw + 1) // 2 + pad + fw)
    zbot = ztop - hh - 2 * pad - 2 * fw - extra
    slate(w, c1, ztop, c2, zbot, then, seed, fw)
    chalk_lines(w, lines, cx, ztop - fw - pad, then, seed, scales, gap)
    if not then:
        crack(w, c1, ztop, c2, zbot, seed + 7, fw)
    return c1, c2, zbot


def p_shelter(w, spec, then):
    slate_lines(w, spec, then, 214, (3, 2), 5, 401, 5)


def p_house(w, spec, then):
    """ANIMAL HOUSE on a slate over the front door; the door's black-painted surround (the door's columns
    spec["door"], its head spec["head"])."""
    c1, c2 = spec.get("door", (48, 112))
    head = spec.get("head", 128)
    col = (22, 22, 22) if then else (70, 68, 64)
    for c in range(c1 - 8, c2 + 8):
        for z in range(1, head + 9):
            if c1 <= c < c2 and z <= head:
                continue
            k = jt(col, c, z // 4, 402, 0.1)
            if c in (c1 - 8, c2 + 7) or z == head + 8:
                k = shade(k, 1.8)                                      # the surround's arris
            if not then and patch(c, z, 403, 8) < 0.3:
                k = jt((126, 116, 100), c, z, 404, 0.05)
            w.at(c, z, k)
    slate_lines(w, spec, then, 170, (2,), 5, 405)


def p_plan(w, spec, then):
    c1, c2, ztop, zbot = 4, w.w - 4, 196, 36
    slate(w, c1, ztop, c2, zbot, then, 406, 3)
    chalk_text(w, "ANIMAL HOUSE", w.w // 2 - (12 * 6 - 1) // 2, ztop - 5, then, 407, 1)
    tmp_ink = (250, 250, 246)
    draw_plan(w, spec["plan"], c1 + 5, ztop - 12, c2 - 5, zbot + 5, tmp_ink, faint=(200, 200, 196),
              here=CHALK_Y)
    # the plan in chalk: its lines' grain; NOW half rubbed
    sc = SLATE if then else SLATE_N
    for c in range(c1 + 3, c2 - 3):
        for z in range(zbot + 4, ztop - 3):
            p = w.get(c, z)
            if p is None or p[0] < 150:
                continue
            g = h32(c, z, 408)
            if then:
                a = 0.4 if g < 0.12 else 0.08
            else:
                a = 0.6 if g < 0.3 else 0.25
            w.at(c, z, sc, a)
    if not then:
        crack(w, c1, ztop, c2, zbot, 409, 3)


def p_gate(w, spec, then):
    z, n = spec.get("head", 128), len(spec["lines"])
    slate_lines(w, spec, then, z + (30 if n > 1 else 26), (2,) + (1,) * (n - 1), 3, 410, 3)


def p_hatch(w, spec, then):
    d = spec.get("arrow") or 0
    n = len(spec["lines"])
    extra = 9 if d else 0
    top = 70 + 5 * n + 3 * (n - 1) + 6 + 4 + extra
    c1, c2, zb = slate_lines(w, spec, then, top, (1,) * n, 3, 411, 3, extra)
    if d:
        cx = w.w // 2
        arrow(w, cx + d * 6, zb + 2 + 6, d, CHALK if then else (200, 200, 194), 3)


def p_lever(w, spec, then):
    d = spec.get("arrow", 0)
    c1, c2, zb = slate_lines(w, spec, then, 104, (2, 1), 4, 412, 4, 12 if d else 0)
    if d:
        arrow(w, w.w // 2 + d * 6, zb + 2 + 9, d, CHALK if then else (200, 200, 194), 4)


def p_rules(w, spec, then):
    lines = spec["lines"]
    slate_lines(w, dict(spec, lines=lines), then, 122, (2,) + (1,) * (len(lines) - 1), 6, 413, 4)


def p_weigh(w, spec, then):
    slate_lines(w, spec, then, 118, (2, 1, 1, 1), 6, 414, 5)


def p_glass(w, spec, then):
    slate_lines(w, spec, then, 186, (2, 2), 4, 415, 3)


def p_keepers(w, spec, then):
    slate_lines(w, spec, then, 118, (1,), 3, 416)


def p_section(w, spec, then):
    """The department's name and the section's, over a door 96 high in a passage 128 high."""
    slate_lines(w, spec, then, 127, (1, 2), 2, 418, 8)


HEADS = dict(kennels="KENNELS", stalls="STALLS", isolation="ISOLATION", big="BIG RUN")


def name_slate(w, run, then, ztop, sc, hsc, seed, pad=5, gap=5):
    """A run's slate: its name over a chalk line, the animals' names one to a line, a tick by each."""
    r = RUNS[run]
    head, names = HEADS[run], r["names"]
    nw = max(text_width(s, sc) for s in names) + 10 * sc
    tw = max(nw, text_width(head, hsc))
    hh = 5 * hsc + 6 + len(names) * (5 * sc + gap) - gap
    cx, fw = w.w // 2, 2
    c1, c2 = max(0, cx - tw // 2 - pad - fw), min(w.w, cx + (tw + 1) // 2 + pad + fw)
    zbot = ztop - hh - 2 * pad - 2 * fw
    slate(w, c1, ztop, c2, zbot, then, seed, fw)
    z = ztop - fw - pad
    chalk_text(w, head, cx - text_width(head, hsc) // 2, z, then, seed + 1, hsc)
    z -= 5 * hsc + 2
    rr = random.Random(seed)
    for c in range(cx - text_width(head, hsc) // 2, cx + text_width(head, hsc) // 2 + 1):
        w.at(c, z - (1 if rr.random() < 0.1 else 0), CHALK, 0.8 if then else 0.6)     # the line under it
    z -= 4
    left = cx - nw // 2
    for k, s in enumerate(names):
        chalk_text(w, s, left, z, then, seed + 2 + k, sc)
        tick(w, left + nw - 7 * sc, z, then, max(1, sc // 2) if sc > 1 else 1)
        z -= 5 * sc + gap
    if not then:
        crack(w, c1, ztop, c2, zbot, seed + 9, fw)


def p_board(w, spec, then):
    name_slate(w, spec["run"], then, 148, 2, 2, 417)


def p_card(w, spec, then):
    run = spec["run"]
    n = len(RUNS[run]["names"])
    top = 58 + 4 + 5 + 6 + n * 8 + 6
    name_slate(w, run, then, top, 1, 1, 430, pad=3, gap=3)


# === the bone room's cases (the house bigger, NOW only): the institute's collection, mounted bones on a dark
# board at the back of a niche behind its pane; a card under each. What was led away is bones now. ================
BAIZE = (34, 44, 38)              # the cases' backboard: green baize, dark
BAIZE_N = (52, 60, 54)
BONE = (228, 216, 186)
BONE_N = (204, 192, 162)          # yellowed, dusty
CARD = (222, 210, 172)
CARD_N = (190, 180, 150)


def backboard(w, then, seed):
    """The case's back: baize, the nap's grain, a dark border; NOW faded, dust at the foot."""
    base = BAIZE if then else BAIZE_N
    for c in range(w.w):
        for z in range(int(w.bot) + 1, int(w.z0) + 1):
            col = jt(base, c // 2, z // 3, seed, 0.06)
            if not then:
                col = mix(col, (120, 112, 96), 0.35 * max(0, 1 - (z - w.bot) / 18))
                col = mix(col, (90, 92, 84), 0.12 * h32(c // 9, z // 9, seed + 1))
            w.at(c, z, col)
    w.frame(0, int(w.z0), w.w, int(w.bot), (12, 14, 12), 2)


def bone(w, c1, z1, c2, z2, then, t=2, knob=1.6):
    """One bone: a shaft `t` thick with a knob at each end, its shadow down and right on the baize."""
    col = BONE if then else BONE_N
    sh = (14, 18, 16)
    w.line(c1 + 1, z1 - 1, c2 + 1, z2 - 1, sh, t)
    w.disc(c1 + 1.5, z1 - 0.5, knob, sh)
    w.disc(c2 + 1.5, z2 - 0.5, knob, sh)
    w.line(c1, z1, c2, z2, col, t)
    w.disc(c1 + 0.5, z1 + 0.5, knob, shade(col, 1.04))
    w.disc(c2 + 0.5, z2 + 0.5, knob, shade(col, 1.04))


def skull(w, cx, cz, r, then, horns=0, jaw=True, snout=0):
    """A skull facing the viewer or (snout != 0) in profile, snout that way: the cranium, the sockets, teeth;
    `horns` their length."""
    col = BONE if then else BONE_N
    w.disc(cx + 1, cz - 1, r, (14, 18, 16))
    w.disc(cx, cz, r, col)
    if snout:
        for i in range(int(r * 1.4)):
            w.disc(cx + snout * (r * 0.6 + i * 0.7), cz - r * 0.35 - i * 0.12, r * 0.55, col)
        w.disc(cx + snout * r * 0.35, cz + r * 0.1, r * 0.28, (20, 18, 16))                 # the socket
        tip = cx + snout * (r * 0.6 + r * 1.4 * 0.7)
        for k in range(int(r)):
            w.at(cx + snout * (r * 0.3 + k * 0.9), cz - r * 0.85, (30, 26, 22))            # the jaw's line
            if k % 2 == 0:
                w.at(cx + snout * (r * 0.3 + k * 0.9), cz - r * 0.75, shade(col, 1.08))     # teeth
        if jaw:
            bone(w, cx - snout * r * 0.2, cz - r * 0.9, tip, cz - r * 1.1, then, 2, 1.2)
    else:
        for dx in (-1, 1):
            w.disc(cx + dx * r * 0.4, cz + r * 0.05, r * 0.27, (20, 18, 16))
        w.rect(cx - 1, cz - r * 0.3, cx + 1, cz - r * 0.5, (36, 30, 26))                    # the nose
        w.rect(cx - r * 0.55, cz - r * 0.6, cx + r * 0.55, cz - r * 0.95, col)
        for k in range(int(-r * 0.5), int(r * 0.5) + 1, 2):
            w.at(cx + k, cz - r * 0.75, (40, 34, 28))                                       # between the teeth
    for dx in ((-1, 1) if horns and not snout else (-snout,) if horns else ()):
        hx, hz = cx + dx * r * 0.6, cz + r * 0.6
        for i in range(int(horns)):
            f = i / max(1, horns)
            w.disc(hx + dx * (i * 0.5 + 2 * f * f * horns * 0.3), hz + i * 0.8, max(0.8, r * 0.3 * (1 - f)),
                   shade(col, 0.9))


def card(w, lines, cx, ztop, then):
    """The card under a specimen: cream, black capitals, a pin each side."""
    tw = max(text_width(s) for s in lines)
    c1, c2 = int(cx - tw // 2 - 3), int(cx + (tw + 1) // 2 + 3)
    zbot = ztop - 6 * len(lines) - 4
    w.rect(c1 + 1, ztop - 1, c2 + 1, zbot - 1, (14, 18, 16))
    w.rect(c1, ztop, c2, zbot, CARD if then else CARD_N)
    z = ztop - 3
    for s in lines:
        w.centre(s, cx, z, (30, 26, 22) if then else (64, 58, 50))
        z -= 6
    for c in (c1 + 1, c2 - 2):
        w.at(c, ztop - 1, IRON_HI)


def stand(w, cx, zfoot, ztop, then):
    """An iron stand: a rod up from a foot plate."""
    col = IRON if then else (92, 70, 54)
    w.rect(cx - 6, zfoot + 2, cx + 7, zfoot, col)
    w.rect(cx, ztop, cx + 2, zfoot, col)


def quadruped(w, cx, zfoot, size, then, beast, seed):
    """A mounted four-footed skeleton in profile, head to the left: legs, the spine's arch, ribs hung from it,
    the skull; a demon's heavy and hunched, a hound's long with a tail."""
    s = size
    r = random.Random(seed)
    hip, sho = (cx + 0.55 * s, zfoot + 0.62 * s), (cx - 0.45 * s, zfoot + (0.72 if beast == "demon" else 0.62) * s)
    stand(w, cx, zfoot - 2, (hip[1] + sho[1]) / 2 - 2, then)
    for (x, z), back in ((hip, 1), (sho, -1)):                          # the legs, far and near
        for dx in (-0.06 * s, 0.06 * s):
            knee = (x + dx + back * 0.12 * s, z - 0.32 * s)
            foot = (x + dx - back * 0.02 * s, zfoot + 1)
            bone(w, x + dx, z, *knee, then, 2)
            bone(w, *knee, *foot, then, 2)
            bone(w, foot[0], foot[1], foot[0] - 0.08 * s, foot[1], then, 1, 1.0)
    n = 14
    pts = []
    for i in range(n + 1):                                              # the spine: an arch from hip to shoulder
        f = i / n
        x = hip[0] + (sho[0] - hip[0]) * f
        z = hip[1] + (sho[1] - hip[1]) * f + math.sin(f * math.pi) * (0.14 if beast == "demon" else 0.08) * s
        pts.append((x, z))
    for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
        bone(w, x1, z1, x2, z2, then, 2, 1.4)
    for i in range(3, n - 1):                                           # the ribs
        x, z = pts[i]
        depth = math.sin((i - 2) / (n - 3) * math.pi) * (0.36 if beast == "demon" else 0.26) * s
        w.line(x + 1, z - 1, x - 0.06 * s + 1, z - depth - 1, (14, 18, 16), 1)
        w.line(x, z, x - 0.06 * s, z - depth, BONE if then else BONE_N, 1)
    bone(w, hip[0] - 0.08 * s, hip[1] + 0.04 * s, hip[0] + 0.12 * s, hip[1] - 0.1 * s, then, 3, 2)   # the pelvis
    if beast == "hound":                                                # the tail
        x, z = hip
        for i in range(8):
            nx, nz = x + 0.05 * s, z - 0.03 * s + 0.01 * s * i
            bone(w, x, z, nx, nz, then, 1, 0.9)
            x, z = nx, nz
    hr = (0.2 if beast == "demon" else 0.13) * s
    neck = pts[-1]
    head = (neck[0] - 0.22 * s, neck[1] + (0.02 if beast == "demon" else 0.1) * s)
    bone(w, neck[0], neck[1], head[0] + hr * 0.4, head[1], then, 2)
    skull(w, head[0], head[1], hr, then, horns=int(0.1 * s) if beast == "demon" else 0, snout=-1)


def biped(w, cx, zfoot, size, then, beast, seed):
    """A mounted skeleton standing up: legs, pelvis, spine, ribcage, arms down at its sides, the skull; a
    knight's and a baron's horned, an imp's spined at the shoulders."""
    s = size
    col = BONE if then else BONE_N
    pel = (cx, zfoot + 0.45 * s)
    neck = (cx, zfoot + 0.86 * s)
    stand(w, cx + 0.22 * s, zfoot - 2, pel[1], then)
    for dx in (-1, 1):
        knee = (cx + dx * 0.1 * s, zfoot + 0.24 * s)
        foot = (cx + dx * 0.12 * s, zfoot + 1)
        bone(w, cx + dx * 0.07 * s, pel[1], *knee, then, 3 if beast != "imp" else 2)
        bone(w, *knee, *foot, then, 2)
        bone(w, foot[0], foot[1], foot[0] + dx * 0.08 * s, foot[1], then, 1, 1.0)
    bone(w, cx - 0.12 * s, pel[1] + 0.03 * s, cx + 0.12 * s, pel[1] + 0.03 * s, then, 3, 2)     # the pelvis
    bone(w, *pel, *neck, then, 2, 1.4)                                  # the spine
    top, ribs = neck[1] - 0.04 * s, 7 if beast != "imp" else 5
    for k in range(ribs):                                               # the ribcage
        z = top - k * 0.035 * s
        half = (0.17 - 0.012 * k) * s
        for dx in (-1, 1):
            w.line(cx + 1, z - 1, cx + dx * half + 1, z - 0.04 * s - 1, (14, 18, 16), 1)
            w.line(cx, z, cx + dx * half, z - 0.04 * s, col, 1)
    sh = 0.2 * s
    for dx in (-1, 1):                                                  # the arms
        shoulder = (cx + dx * sh, neck[1] - 0.02 * s)
        elbow = (cx + dx * (sh + 0.04 * s), neck[1] - 0.24 * s)
        hand = (cx + dx * (sh + 0.02 * s), neck[1] - 0.44 * s)
        bone(w, cx, neck[1] - 0.01 * s, *shoulder, then, 2)
        bone(w, *shoulder, *elbow, then, 2)
        bone(w, *elbow, *hand, then, 2)
        for f in (-1, 0, 1):
            w.line(hand[0], hand[1], hand[0] + f * 0.025 * s + dx * 0.01 * s, hand[1] - 0.06 * s, col, 1)
        if beast == "imp":
            for k in range(3):
                w.line(shoulder[0], shoulder[1] + k * 2, shoulder[0] + dx * 0.05 * s, shoulder[1] + 0.06 * s + k * 2,
                       col, 1)
    hr = 0.08 * s
    skull(w, cx, neck[1] + hr * 1.1, hr, then, horns=int(0.16 * s) if beast in ("knight", "baron") else 0)


def specimen_frame(w, then, seed, spec):
    backboard(w, then, seed)
    lo, hi = int(w.bot), int(w.z0)
    return lo, hi


def p_bones(w, spec, then):
    """A case with one mounted skeleton (spec["beast"]: demon, hound, knight, imp) and its card."""
    lo, hi = specimen_frame(w, then, 501 + 7 * spec.get("seed", 0), spec)
    beast = spec.get("beast", "demon")
    foot = lo + 18
    if beast in ("demon", "hound"):
        quadruped(w, w.w * 0.58, foot, min(w.w * 0.5, (hi - foot) * 0.95), then, beast, spec.get("seed", 0))
    else:
        biped(w, w.w / 2 - 14, foot, (hi - foot) * 0.84, then, beast, spec.get("seed", 0))
    card(w, spec["label"], w.w - 4 - max(text_width(s) for s in spec["label"]) // 2 - 3, lo + 6 * len(spec["label"]) + 7,
         then)


def p_skulls(w, spec, then):
    """A case of skulls on two oak shelves, a card on the lower one."""
    lo, hi = specimen_frame(w, then, 531 + 7 * spec.get("seed", 0), spec)
    r = random.Random(spec.get("seed", 0) * 17 + 3)
    shelves = (lo + 10, lo + (hi - lo) // 2 + 4)
    for z in shelves:
        w.rect(3, z, w.w - 3, z - 3, OAK if then else (138, 126, 106))
        w.rect(3, z - 3, w.w - 3, z - 5, (14, 18, 16))
    for k, z in enumerate(shelves):
        n = 4 if spec.get("small") else 3
        for i in range(n):
            if k == 0 and i == n - 1:
                continue                                                # the card's place
            cx = (i + 0.5) * (w.w - 8) / n + 4
            rad = r.uniform(6, 9) if not spec.get("small") else r.uniform(4.5, 6.5)
            kind = r.choice(("front", "front", "side", "horn"))
            skull(w, cx, z + rad + 1, rad, then, horns=int(rad) if kind == "horn" else 0,
                  snout=(r.choice((-1, 1)) if kind == "side" else 0))
    card(w, spec["label"], w.w - 4 - max(text_width(s) for s in spec["label"]) // 2 - 3, shelves[0] + 15, then)


def p_bigbones(w, spec, then):
    """The largest case, at the bone room's north end: a baron's skeleton standing, horned, its card at its
    foot."""
    lo, hi = specimen_frame(w, then, 561, spec)
    foot = lo + 16
    biped(w, w.w / 2, foot, (hi - foot) * 0.86, then, "baron", 9)
    card(w, spec["label"], w.w - 8 - max(text_width(s) for s in spec["label"]) // 2 - 3, lo + 6 * len(spec["label"]) + 7,
         then)


def p_counter(w, spec, then):
    """The visitors' counter's front (the house bigger): the wood's panels laid from its own left end, as wide as
    the face allows, and a small brass plate ENQUIRIES in the middle of the longest face (spec plate)."""
    top, bot = w.z0, w.bot
    n = max(1, round(w.w / 40))
    pw = w.w / n
    edges = [int(round(k * pw)) for k in range(n + 1)]

    def fn(x, z):                                                   # (x is the column here: a picture's own)
        if z <= bot + 3:
            return (22, 18, 16) if then else (44, 38, 34)           # the kick
        if z > top - 3:
            c = polish(x, z, then, 476, shade(MAHOG, 1.15))         # the lip under the top
            return shade(c, 0.7) if z == top - 2 else c
        k = max(i for i in range(n) if edges[i] <= x) if x >= 0 else 0
        u1, u2 = edges[k] + 4, edges[min(k + 1, n)] - 4
        inner = u1 <= x < u2 and bot + 8 < z <= top - 7
        c = polish(x, z, then, 471, MAHOG if inner else shade(MAHOG, 0.84))
        if inner and (x == u1 or z == top - 7):
            c = shade(c, 1.22)                                      # the panel's bevel, lit
        elif inner and (x == u2 - 1 or z == bot + 9):
            c = shade(c, 0.68)
        return c
    for r in range(w.H):
        z = w.z0 - r
        for c in range(w.w):
            w.at(c, z, fn(c, z))
    if spec.get("plate"):
        cx, zc = w.w // 2, bot + (top - bot) * 0.62
        tw = text_width("ENQUIRIES")
        w.rect(cx - tw // 2 - 3, zc + 4, cx + (tw + 1) // 2 + 3, zc - 5, (186, 150, 70) if then else (128, 110, 70))
        w.frame(cx - tw // 2 - 3, zc + 4, cx + (tw + 1) // 2 + 3, zc - 5, (110, 82, 36), 1)
        w.centre("ENQUIRIES", cx, zc + 2, (40, 28, 14) if then else (62, 50, 34))


def p_cabinet(w, spec, then):
    """A cabinet's front (the surgery): doors about 32 wide laid from its own left end, each a panel with a
    small brass handle near the meeting edge and a keyhole; the upper third of each door glazed, dark behind."""
    top, bot = w.z0, w.bot
    n = max(1, round(w.w / 32))
    dw = w.w / n
    for r in range(w.H):                                            # the carcase: plain polished wood, a kick
        z = w.z0 - r
        for c in range(w.w):
            w.at(c, z, (22, 18, 16) if z <= bot + 3 else polish(c, z, then, 486, shade(MAHOG, 0.92)))
    for k in range(n):
        c1, c2 = int(round(k * dw)), int(round((k + 1) * dw))
        w.rect(c1, top - 3, c1 + 1, bot + 3, (30, 22, 16))          # the gap between the doors
        g1, g2, gt, gb = c1 + 4, c2 - 4, top - 8, top - 8 - (top - bot) // 3
        w.rect(g1, gt, g2, gb, (30, 36, 38) if then else (24, 26, 26))     # the glass, dark
        w.frame(g1, gt, g2, gb, shade(MAHOG, 0.6), 1)
        if then or h32(k, 0, 481) > 0.4:
            w.rect(g1 + 2, gt - 2, g1 + 4, gb + 6, (120, 130, 134))  # a glint
        else:
            for i in range(6):                                      # NOW: a pane cracked
                w.at(g1 + 3 + i, gt - 3 - i * 2, (150, 156, 150))
        w.frame(g1, gb - 4, g2, bot + 8, shade(MAHOG, 1.2) if then else (140, 118, 96), 1)    # the lower panel
        hx = c2 - 6 if k % 2 == 0 else c1 + 4
        w.rect(hx, gb - 6, hx + 2, gb - 16, (226, 190, 96) if then else (176, 150, 92))    # the handle, brass
        w.rect(hx + 2, gb - 7, hx + 3, gb - 16, (90, 66, 30))
        w.rect(hx, gb - 19, hx + 1, gb - 22, (16, 12, 10))          # the keyhole


# === the Institute's things in the house (2026-12-20, PLAN.md "MAP23: the day counter, the intake board and the
# photograph"; STORY.md): where the animals came from, left for the player to wonder at. The day counter is the
# Institute's own instrument (MAP24's record, gfx_look24_4.cabinet_front, in the same hand: MAP21's Lamps and Reels),
# not the kennel's; the intake board is the keepers' chalk; the photograph the Institute's print (gfx_photo's). ==========


def counter_cabinet(wd, ht, lines, count, then, seed):
    """The day counter, a cabinet front wd x ht (RGBA) in Lamps and Reels: an aluminium cap, a cream band with its
    legend plate, a second plate, the count in a counter window (white figures on black drums), a third plate, two
    tape reels and a head behind glass, a row of lamps (none red: RED is the level's door), white keys with one
    orange, a louvred foot, the black plinth. NOW the same cabinet forty years on: enamel dulled and dusty, chipped
    to rust, rust run from the cap and the screws, green grime from the floor up, every lamp dark (one broken), a key
    gone, the reels' glass cracked and filmed, the drums stopped (the count still readable)."""
    import gfx_longrun as LR
    from gfx_longrun import ALU, AMBER, CREAM, GB, GREEN, INK, KEY, ORANGE, bevel, cyl_v, glass_glint, lamp, louvres, reel
    rnd = random.Random(seed)
    im = Img(wd, ht, GB + (255,))
    LR.fill(im, 0, 0, wd, ht, GB, 0.015, seed)
    LR.fill(im, 0, 2, wd, 14, CREAM, 0.01, seed + 1)
    im.rect(0, 0, wd, 2, ALU)
    im.rect(0, 14, wd, 15, shade(GB, 0.6))
    for x in (1, wd - 3):
        cyl_v(im, x, 0, x + 2, ht - 8, ALU, 1.2, 0.7)
    im.rect(0, 0, 1, ht, shade(GB, 0.4))
    im.rect(wd - 1, 0, wd, ht, shade(GB, 0.4))
    cx = wd // 2
    ground, ink = (INK, (236, 236, 228)) if then else ((58, 58, 60), (206, 204, 194))
    LR.legend(im, lines[0], cx, 3, ground, ink)                  # SPECIMENS
    LR.legend(im, lines[1], cx, 17, ground, ink)                 # CAME THROUGH RIG 2
    # the counter window: figures on drums, the middle of each drum lit
    cw = len(count) * 12 - 2
    x0 = cx - cw // 2
    im.rect(x0 - 5, 29, x0 + cw + 5, 51, shade(ALU, 0.8))
    im.rect(x0 - 4, 30, x0 + cw + 4, 50, (20, 20, 24))
    fig = (240, 240, 232) if then else (222, 216, 198)
    for k, ch in enumerate(count):
        if ch == " ":
            continue
        dx = x0 + k * 12
        for yy in range(31, 49):
            f = 0.55 + 0.45 * math.sin(math.pi * (yy - 31) / 18)
            im.rect(dx - 2, yy, dx + 12, yy + 1, shade((44, 44, 48), f))
        text(im, ch, dx, 35, fig, 2)
    glass_glint(im, x0 - 4, 30, x0 + cw + 4, 50, 0.12 if then else 0.06)
    LR.legend(im, lines[2], cx, 54, ground, ink)                 # DAYS KEPT
    # two reels and the head between them, behind glass
    R = 36 if ht >= 156 else 26
    y1, y2 = 68, 68 + R
    im.rect(6, y1, wd - 6, y2, shade(ALU, 0.8))
    im.rect(7, y1 + 1, wd - 7, y2 - 1, (40, 46, 54))
    r = min(15, (R - 6) // 2)
    ry = (y1 + y2) // 2
    sep = min(30, (wd - 20) // 2 - r - 2)
    reel(im, cx - sep, ry, r, ALU, fullness=0.7)
    reel(im, cx + sep, ry, r, ALU, fullness=0.35)
    im.rect(cx - 7, ry + r - 9, cx + 8, ry + r - 1, (150, 156, 162))      # the head block
    im.rect(cx - 7, ry + r - 9, cx + 8, ry + r - 8, (196, 200, 204))
    im.rect(cx - 2, ry + r - 7, cx + 3, ry + r - 3, (30, 30, 34))
    im.rect(cx - sep, ry + r - 1, cx + sep + 1, ry + r, (90, 70, 50))      # the tape over the head
    if then:
        glass_glint(im, 7, y1 + 1, wd - 7, y2 - 1, 0.14)
    yl = y2 + 7
    n = max(4, (wd - 16) // 10)                                  # the lamps
    for i in range(n):
        x = 10 + i * (wd - 20) / (n - 1)
        c = (GREEN, AMBER, KEY, AMBER)[i % 4]
        on = rnd.random() < 0.75 and then
        lamp(im, x, yl, 2.2, c if on else shade(c, 0.45 if then else 0.4), on, (40, 40, 44))
    yk = y2 + 13
    nk = (wd - 12) // 8                                          # the keys, one orange
    gone = nk // 3
    for i in range(nk):
        x = 6 + i * 8
        c = ORANGE if i == nk - 2 else KEY
        if not then and i == gone:                               # NOW a key gone: its slot
            im.rect(x, yk + 2, x + 6, yk + 10, (24, 22, 22))
            continue
        im.rect(x, yk, x + 6, yk + 10, shade(c, 0.7))
        im.rect(x, yk, x + 6, yk + 8, c)
    if ht - 10 > yk + 15:
        louvres(im, 8, yk + 15, wd - 8, ht - 10, GB)
    foot = (40, 42, 46)
    im.rect(0, ht - 8, wd, ht, foot)
    im.rect(0, ht - 8, wd, ht - 7, shade(foot, 0.5))
    bevel(im, 0, 15, wd, ht - 8, GB)
    im.noise(2, seed + 9)
    if not then:
        _age_cabinet(im, wd, ht, (y1, y2), (x0 - 4, x0 + cw + 4), (n, yl), seed)
    return im


def _age_cabinet(im, wd, ht, reels, win, lamps, seed):
    """Forty years on the counter (counter_cabinet's NOW)."""
    from gfx_longrun import ALU
    r = random.Random(seed + 40)
    dust = (156, 150, 136)
    for y in range(ht):                                          # dulled, dusty; green grime from the floor up
        for x in range(wd):
            p = im.px[y * wd + x]
            g = (p[0] + p[1] + p[2]) / 3
            c = mix((p[0], p[1], p[2]), (g, g, g), 0.42)
            c = mix(c, dust, 0.2)
            up = ht - y
            if up < 34:
                k = (1 - up / 34) ** 1.2 * (0.45 + 0.55 * vn(x, y, seed + 41, 6))
                c = mix(c, (90, 104, 72), 0.75 * k)
            im.px[y * wd + x] = [int(min(255, v * 1.04)) for v in c] + [255]
    y1, y2 = reels                                               # the reels' glass: a film, a crack across it
    for y in range(y1 + 1, y2 - 1):
        for x in range(7, wd - 7):
            p = im.px[y * wd + x]
            im.px[y * wd + x] = list(mix(p[:3], (126, 122, 112), 0.34)) + [255]
    cxk = r.uniform(wd * 0.3, wd * 0.6)
    for y in range(y1 + 1, y2 - 1):
        cxk += r.uniform(-1.2, 1.4)
        if 7 <= cxk < wd - 8:
            im.set(int(cxk), y, (214, 214, 206))
            im.set(int(cxk) + 1, y, (60, 62, 64))
    for k in range(3):                                           # its branches
        x, y = cxk, r.uniform(y1 + 4, y2 - 4)
        d = r.choice((-1, 1))
        for i in range(r.randint(6, 14)):
            x += d * 1.0
            y += r.uniform(-0.8, 0.8)
            if 7 <= x < wd - 8 and y1 + 1 <= y < y2 - 1:
                im.set(int(x), int(y), (200, 200, 192))
    c1, c2 = win                                                 # the counter's glass: dust only, the figures read
    for y in range(31, 50):
        for x in range(c1 + 1, c2 - 1):
            p = im.px[y * wd + x]
            im.px[y * wd + x] = list(mix(p[:3], (150, 146, 134), 0.12)) + [255]
    n, yl = lamps                                                # one lamp's glass broken: a dark socket
    bx = int(10 + (n // 2) * (wd - 20) / (n - 1))
    im.disc(bx, yl, 2.4, (18, 16, 16))
    for _ in range(wd * ht // 500):                              # chips to the rust (never on a plate or a glass)
        x, y = r.randrange(4, wd - 4), r.randrange(16, ht - 10)
        if y < 66 or y1 - 2 <= y <= y2 + 2 or abs(y - yl) < 5:
            continue
        for k in range(r.randint(2, 5)):                         # a ragged flake: a few specks run together
            xx, yy = x + r.randint(-2, 2), y + r.randint(-1, 1)
            im.set(xx, yy, (98, 66, 44))
            if r.random() < 0.5:
                im.set(xx + 1, yy, (122, 84, 54))
        im.set(x, y + 1, (70, 46, 32))
    for y in range(16, 66):                                      # dust settled on the cabinet's upper part
        for x in range(2, wd - 2):
            if h32(x, y, seed + 43) < 0.05 and not (29 <= y <= 51 and c1 - 1 <= x <= c2):
                p = im.px[y * wd + x]
                im.px[y * wd + x] = list(mix(p[:3], (186, 180, 164), 0.5)) + [255]
    for x in (4, wd - 6, wd // 3, 2 * wd // 3):                   # rust runs from the cap and its screws
        ln = r.randint(10, 30)
        for i in range(ln):
            a = 0.7 * (1 - i / ln)
            for dx in (0, 1):
                xx = x + dx
                if 0 <= xx < wd:
                    p = im.px[(2 + i) * wd + xx]
                    im.px[(2 + i) * wd + xx] = list(mix(p[:3], (118, 76, 46), a)) + [255]
    im.rect(0, 0, wd, 2, mix(ALU, (120, 110, 96), 0.5))


def p_days(w, spec, then):
    """The day counter (Institute's), standing on the floor against the wall: spec["ht"] high (160 in the yard, 136 in
    the isolation run under its 160), the wall's width less a column each side."""
    ht = spec.get("ht", 160)
    im = counter_cabinet(w.w - 2, ht, spec["lines"], spec["count"], then, 2300 + ht)
    for y in range(ht):
        z = ht - y
        for x in range(im.w):
            p = im.px[y * im.w + x]
            w.at(1 + x, z, p)
    for c in (0, w.w - 1):                                       # its contact with the wall, each side
        for z in range(1, ht + 1):
            w.at(c, z, (30, 28, 26), 0.45)
    for c in range(0, w.w):                                      # and over its cap
        w.at(c, ht + 1, (30, 28, 26), 0.3)


INTAKE = ("INTAKE",
          ("DAY 1", "ROSIE", "RIG 2"), ("DAY 9", "BRUTUS", "RIG 2"), ("DAY 40", "DUKE", "RIG 2"),
          ("DAY 212", "TINY", "RIG 2  CAME SMALL"), ("DAY 380", "PINKY", "RIG 3"),
          "SINCE: RIGS 3 TO 5.", "THERE IS ALWAYS ANOTHER.")
INTAKE_KEEP = ("RIG 2", "ALWAYS ANOTHER")          # NOW: what is still to be read


def chalk_fade(w, s, c0, ztop, then, seed, scale=1, keep=()):
    """chalk_text, NOW with the chalk mostly gone: a letter of a word in `keep` as chalk_text's NOW, any other a
    trace (a few grains, a smear)."""
    if then:
        chalk_text(w, s, c0, ztop, then, seed, scale)
        return
    held = [False] * len(s)
    for k in keep:
        i = s.find(k)
        while i >= 0:
            for j in range(i, i + len(k)):
                held[j] = True
            i = s.find(k, i + 1)
    r = random.Random(seed * 131 + len(s))
    for n, ch in enumerate(s):
        if ch == " ":
            continue
        im = Img(5 * scale, 5 * scale, (0, 0, 0, 0))
        text(im, ch, 0, 0, (255, 255, 255), scale)
        dz = r.choice((0, 0, 0, 1, -1))
        for y in range(im.h):
            for x in range(im.w):
                if not im.px[y * im.w + x][3]:
                    continue
                c, z = c0 + n * 6 * scale + x, ztop + dz - y
                g = h32(c, z, seed)
                if held[n]:
                    a = 0.5 if g < 0.14 else 0.72 + 0.24 * h32(c, z, seed + 1)
                else:
                    a = 0.16 if g < 0.4 else 0.0
                if a:
                    w.at(c, z, CHALK, a)


def p_intake(w, spec, then):
    """The intake board in the isolation run: a slate in its oak frame, INTAKE over a chalk line, the entries in three
    columns (day, name, how it came), a gap, the last two lines. NOW: the chalk mostly gone, RIG 2 and ALWAYS
    ANOTHER still to be read, the slate cracked."""
    head, rows, tail = INTAKE[0], INTAKE[1:6], INTAKE[6:]
    cols = (0, 48, 90)
    rw = max(cols[2] + text_width(r[2]) for r in rows)
    tw = max(rw, max(text_width(s) for s in tail), text_width(head, 2))
    pad, fw, gap = 6, 2, 4
    hh = 10 + 6 + len(rows) * (5 + gap) - gap + 7 + len(tail) * (5 + gap) - gap
    cx = w.w // 2
    c1, c2 = max(0, cx - tw // 2 - pad - fw), min(w.w, cx + (tw + 1) // 2 + pad + fw)
    ztop = spec.get("top", 124)
    zbot = ztop - hh - 2 * pad - 2 * fw
    seed = 440
    slate(w, c1, ztop, c2, zbot, then, seed, fw)
    left = cx - tw // 2
    z = ztop - fw - pad
    chalk_fade(w, head, cx - text_width(head, 2) // 2, z, then, seed + 1, 2)
    z -= 10 + 2
    rr = random.Random(seed)
    if then:
        for c in range(left, left + tw + 1):                     # the line under it
            w.at(c, z - (1 if rr.random() < 0.1 else 0), CHALK, 0.8)
    z -= 4
    for k, row in enumerate(rows):
        for j, s in enumerate(row):
            chalk_fade(w, s, left + cols[j], z, then, seed + 10 + 3 * k + j, 1, INTAKE_KEEP)
        z -= 5 + gap
    z -= 3
    for k, s in enumerate(tail):
        chalk_fade(w, s, left, z, then, seed + 40 + k, 1, INTAKE_KEEP)
        z -= 5 + gap
    if not then:
        crack(w, c1, ztop, c2, zbot, seed + 9, fw)


# --- the photograph: ROSIE, THE FIRST THROUGH RIG 2 (gfx_photo's print, at twice the size; the animal is Doom's own
# sprite put in by textures.txt, gfx_dogs.make: PHOTO_SPRITE) ------------------------------------------------------
PHOTO_CAPTION = ("ROSIE.", "THE FIRST THROUGH", "RIG 2.")
PHOTO_FRAME = (232, 228)                  # the frame's outside at twice the size (116 x 114 on the wall)
PHOTO_TOP = 140                           # its top over the floor
PHOTO_PRINT = (16, 16, 200, 150)          # the print in the frame: x, y, w, h (with its paper margin of 3)
PHOTO_SCENE = 3                           # the margin
PHOTO_SPRITE = ("SARGA2A8", 80, 76, False)      # the animal: patch, x and y of its top left in the scene, flipped
PHOTO_HZ = 100                            # in the scene: the back wall's foot
PHOTO_HATCH = (121, 68, 40)               # the hatch's middle and how far its glare reaches over what stands before it
DARK_P, LIGHT_P = (38, 30, 22), (232, 218, 178)  # gfx_photo's brown-black and cream
FADE_P = ((70, 58, 44), (214, 196, 154))         # NOW: the same print, faded and yellowed


def photo_tones(then):
    """The animal's tones in textures.txt (a desaturated translation from the print's darkest to its lightest)."""
    lo, hi = (DARK_P, LIGHT_P) if then else FADE_P
    return tuple(",".join(f"{v / 255:.3f}" for v in c) for c in (lo, hi))


# The people in a print: a person is a body of rounded parts (a coat lofted over ellipses, limbs, head, hands), lit from
# the left as the rest of the scene and seen from the camera's eye height, brought down to the print's pixels nine
# samples a pixel. Coordinates: 60 to a grown man's height, x right in the print, y up from the floor, z to the camera.
# front, look: where the body and the face are turned (x, z); coat: rows from the collar to the hem (y, its middle x and
# z, half its breadth, half its depth); limbs: (material, joints with their radii); hands: (middle, half sizes);
# feet: (heel, toe); pole: its butt and the end of the drawn part, past the front hand (photo_parts draws the rest).
KEEPER_POLE = dict(                       # young, lean, dark hair, parted: braced back, the pole in both hands
    front=(0.8, 0.6), look=(0.93, 0.37), head=(-3.6, 55.2, 0.6), nod=0.12, hair="dark", seed=3,
    coat=((50.2, -4.0, 0, 2.6, 2.2), (48.6, -4.1, 0, 5.6, 2.9), (46.5, -4.1, 0, 6.7, 3.5), (42, -3.7, 0.2, 6.2, 4.2),
          (36, -2.8, 0.3, 5.1, 3.9), (31, -2.0, 0.3, 5.7, 4.9), (25, -1.2, 0.3, 6.4, 6.5), (18.6, -0.7, 0.3, 7.0, 8.2)),
    limbs=(("coat", ((-8.2, 46.6, 4.8, 2.5), (-7.6, 36.4, 9.6, 2.1), (0.6, 34.9, 8.6, 1.6))),
           ("coat", ((0.0, 46.6, -4.4, 2.5), (6.6, 38.4, -1.0, 2.0), (13.2, 34.2, 3.4, 1.55))),
           ("cloth", ((-4.2, 29, 2.4, 3.6), (-6.4, 15.6, 5.2, 2.5), (-12.2, 3.0, 2.2, 1.7))),
           ("cloth", ((0.8, 29, -2.2, 3.5), (6.0, 16.0, 0.6, 2.4), (10.4, 3.0, 1.6, 1.7)))),
    hands=(((2.9, 34.5, 8.6), (1.9, 1.8, 1.6)), ((15.4, 33.3, 4.2), (1.9, 1.8, 1.6))),
    feet=(((-13.4, 1.5, 1.4), (-8.0, 1.1, 5.0)), ((9.4, 1.5, 1.2), (15.6, 1.1, 3.4))),
    pole=((-3.4, 35.3, 9.0), (18.4, 32.9, 3.6)))
KEEPER_BOARD = dict(                      # older, heavy, bald on top, glasses and a moustache: writes on his clipboard
    front=(0.5, 0.866), look=(0.86, 0.51), head=(0.6, 55.4, 0.8), nod=0.2, hair="bald", seed=11,
    coat=((50.4, 0, 0, 2.8, 2.4), (48.8, 0, 0, 5.8, 3.2), (46.5, 0, 0.1, 7.0, 4.1), (42, 0, 0.5, 6.9, 5.2),
          (36, 0.2, 0.9, 6.9, 5.9), (31, 0.2, 0.8, 7.0, 5.9), (25, 0.1, 0.4, 7.0, 5.6), (18.0, 0, 0.2, 7.3, 5.7)),
    limbs=(("coat", ((-6.0, 46.6, 3.6, 2.6), (-8.6, 36.6, 5.6, 2.3), (-0.6, 38.6, 10.2, 1.7))),
           ("coat", ((6.0, 46.6, -3.4, 2.6), (9.2, 36.6, 0.0, 2.2), (7.6, 35.4, 7.2, 1.7))),
           ("cloth", ((-3.0, 28, 1.8, 3.6), (-3.4, 15.5, 2.8, 2.6), (-3.6, 3.0, 1.8, 1.9))),
           ("cloth", ((3.2, 28, -1.6, 3.6), (4.0, 15.5, 0.0, 2.6), (4.4, 3.0, -1.4, 1.9)))),
    hands=(((1.5, 40.6, 11.2), (1.9, 1.6, 1.6)), ((7.6, 36.4, 10.2), (1.5, 1.9, 1.6))),
    feet=(((-4.0, 1.5, 0.6), (-2.6, 1.2, 6.6)), ((3.8, 1.5, -2.6), (8.0, 1.2, 2.2))),
    board=((4.2, 38.8, 10.6), 3.6, 4.6))
PERSON_LIGHT = (-0.46, 0.7, 0.55)         # to the light: the flash, left of the camera and over it
PERSON_GLARE = (0.86, 0.1, -0.1)          # and to the frame's glare at the right, which lights their far edges
PERSON_TONES = {"coat": 0.98, "cloth": 0.29, "shoe": 0.13, "skin": 0.84, "dark": 0.18, "bald": 0.3, "pole": 0.16,
                "board": 0.4, "hair": 0.2, "hose": 0.6}


# The Institute's other people (2026-12-23: the painting THE FIRST DOOR, gfx_firstdoor; the board of honour,
# gfx_institute; the wall newspaper, gfx_longrun). The same body, put together by _staff from a head (STAFF_HEADS) and a
# pose given in the person's own terms (to his left, up, to his front). A head: cut the hair's ("part" combed over from a
# parting, "back" combed back, "crop", "ring" bald on top, "bob" to the jaw, "waves" the same in waves, "long" to the
# shoulders, "bun"), hairtone its tone, wide and jaw the face's breadth, and glasses, moustache, beard, lips, old (the lines
# of the face), skin (its tone).
STAFF_HEADS = dict(
    vera=dict(cut="waves", hairtone=0.56, wide=1.04, jaw=1.1, old=1, lips=0.42),          # near sixty, grey waves
    anton=dict(cut="back", hairtone=0.62, wide=0.97, jaw=1.0, old=1, moustache=0.42, skin=0.8),
    nina=dict(cut="bun", hairtone=0.29, wide=0.93, jaw=0.86, lips=0.36, skin=0.88),       # thirty, fair, a bun
    rita=dict(cut="bob", hairtone=0.13, wide=1.0, jaw=0.95, glasses=1, lips=0.36),        # forty, a black bob, glasses
    lena=dict(cut="long", hairtone=0.2, wide=0.92, jaw=0.84, lips=0.36, skin=0.9),        # the youngest
    boris=dict(cut="ring", hairtone=0.3, wide=1.12, jaw=1.3, old=1, skin=0.82),           # heavy, bald
    pavel=dict(cut="part", hairtone=0.14, wide=0.94, jaw=0.98),                           # thirty, lean, dark
    osip=dict(cut="crop", hairtone=0.17, wide=1.03, jaw=1.05, glasses=1, beard=0.24))     # a dark beard, glasses


def _staff(head, front=(0, 1), look=(0, 1), arms=((), ()), hands=(), build=1.0, belly=0.0, woman=False, nod=0.08, wear="coat",
           stride=0.0, seed=1, **more):
    """A person for _person_body: head a name of STAFF_HEADS; front, look as there (x, z; made unit length); arms: each
    the joints from the shoulder (to his left, up, to his front, radius), hands (to his left, up, to his front); build: the breadth, belly
    how far it stands out; woman: narrower, a waist, stockings under the hem; wear: "coat" (white), or for a portrait
    "jacket", "blouse", "roll" (a roll-neck), "shirt" (open at the neck)."""
    (fx, fz), (lx, lz) = [(a / math.hypot(a, b), b / math.hypot(a, b)) for a, b in (front, look)]

    def at(s, y, f, *r):                                         # his own terms to the picture's
        return (s * fz + f * fx, y, f * fz - s * fx) + r

    b, g = build, belly
    rows = ((50.5, 0, 2.5, 2.2), (49.4, 0, 3.9 * b, 2.7), (47.9, 0, 5.3 * b, 3.3), (46, 0, 6.6 * b, 4.0),
            (42, g * 0.3, 6.4 * b, 4.5 + g * 0.5),
            (36, g, 5.9 * b, 4.5 + g), (31, g, 6.2 * b, 4.9 + g), (25, g * 0.6, 6.6 * b, 5.2 + g * 0.6),
            (18.3, 0, 7.0 * b, 5.5))
    if woman:
        rows = ((50.2, 0, 2.2, 2.0), (49.0, 0, 3.3 * b, 2.5), (47.4, 0, 5.2 * b, 3.1), (45.4, 0, 5.9 * b, 3.9),
                (42, 0.4, 5.6 * b, 4.5),
                (36, 0, 4.7 * b, 3.7), (31, 0, 5.6 * b, 4.6), (25, 0, 6.4 * b, 5.3), (18.0, 0, 6.8 * b, 5.6))
    coat = tuple((y, *at(0, y, f)[::2], w, d) for y, f, w, d in rows)
    m, th, kn, an = ("hose", 2.6, 1.75, 1.05) if woman else ("cloth", 3.4, 2.5, 1.75)
    limbs, feet = [("coat", tuple(at(*j) for j in a)) for a in arms if a], []
    for k, st in ((-1, stride), (1, -stride)):
        limbs.append((m, (at(2.9 * k, 29, 0, th), at(3.0 * k, 15.5, 0.8 + st * 0.6, kn), at(3.1 * k, 3, st - 0.6, an))))
        feet.append((at(3.1 * k, 1.5, st - 1.4), at(4.1 * k, 1.1, st + 4.0)))
    who = dict(front=(fx, fz), look=(lx, lz), nod=nod, hair="hair",
               head=(fx * 0.5 + lx * 0.3, 55.3 - 0.5 * woman + 1.2 * ("big" in more), fz * 0.5 + lz * 0.3),
               seed=seed, coat=coat, limbs=tuple(limbs), hands=tuple((at(*h), (1.6, 1.7, 1.6)) for h in hands),
               feet=tuple(feet), wear=wear, face=STAFF_HEADS[head], **more)
    if "board" in more:
        who["board"] = (at(*more["board"][0]), *more["board"][1:])
    return who


def _arm(k, *joints, b=1.0):
    """An arm from the shoulder of side k (-1 his right, 1 his left), out over the sleeve's joints."""
    return ((5.9 * k * b, 44.8, 0, 2.4),) + joints


_BUST = dict(arms=(_arm(-1, (-7.4, 36, 0.4, 2.3)), _arm(1, (7.4, 36, 0.4, 2.3))))
_DOWN_R = _arm(-1, (-8.0, 36.4, -0.6, 2.1), (-8.0, 27.2, 1.6, 1.6))
_DOWN_L = _arm(1, (8.0, 36.4, -0.6, 2.1), (8.0, 27.2, 1.6, 1.6))
_POCKET_R = _arm(-1, (-9.0, 36.6, -1.4, 2.2), (-6.2, 30.0, 3.4, 1.9))
_POCKET_L = _arm(1, (9.0, 36.6, -1.4, 2.2), (6.2, 30.0, 3.4, 1.9))
BIG = 1.4
STAFF = dict(
    # the board of honour's eight, head and shoulders, in the board's order
    honour0=_staff("vera", (0.25, 1), (0.1, 1), build=1.02, woman=True, wear="blouse", cloth=0.3, seed=2, **_BUST),
    honour1=_staff("anton", (-0.3, 1), (-0.22, 1), wear="jacket", cloth=0.24, seed=3, **_BUST),
    honour2=_staff("nina", (0.35, 1), (0.25, 1), build=0.95, woman=True, wear="coat", seed=4, **_BUST),
    honour3=_staff("rita", (-0.2, 1), (-0.05, 1), woman=True, wear="blouse", cloth=0.17, seed=5, **_BUST),
    honour4=_staff("lena", (-0.4, 1), (-0.3, 1), build=0.92, woman=True, wear="coat", seed=6, **_BUST),
    honour5=_staff("boris", (0.2, 1), (0.12, 1), build=1.18, belly=1.0, wear="shirt", cloth=0.42, seed=7,
                   arms=(_arm(-1, (-9, 36, 0.4, 2.7), b=1.18), _arm(1, (9, 36, 0.4, 2.7), b=1.18))),
    honour6=_staff("pavel", (0.35, 1), (0.28, 1), wear="jacket", cloth=0.15, seed=8, **_BUST),
    honour7=_staff("osip", (-0.25, 1), (-0.12, 1), build=1.06, wear="roll", cloth=0.33, seed=9, **_BUST),
    # the painting's four, in the yard before the door: from behind, their heads turned to it
    yard0=_staff("pavel", (0.35, -1), (0.97, -0.25), seed=3, arms=(                       # his hands behind his back
        _arm(-1, (-8.6, 37, -2.6, 2.2), (-1.6, 30.6, -6.2, 1.6)), _arm(1, (8.6, 37, -2.6, 2.2), (1.6, 31.4, -6.4, 1.6))),
        hands=((-0.4, 30.2, -7.4), (0.6, 31.8, -7.4))),
    yard1=_staff("anton", (0.9, -0.5), (0.95, -0.3), seed=5, nod=-0.1, arms=(             # he points at the leaf
        _arm(-1, (-7.6, 45.0, 6.0, 2.0), (-5.6, 46.4, 13.6, 1.5)), _DOWN_L), hands=((-5.4, 46.6, 15.4), (8.0, 25.4, 2.2))),
    yard2=_staff("nina", (-0.45, -1), (-0.97, -0.25), seed=4, build=0.97, woman=True, arms=(_POCKET_R, _POCKET_L)),
    # (his board at his side, a hand to his beard)
    yard3=_staff("osip", (-0.85, -0.45), (-0.95, -0.3), seed=7, nod=0.05, build=1.04, arms=(
        _arm(-1, (-7.4, 37.6, 5.6, 2.2), (-1.6, 45.6, 7.4, 1.6)), _arm(1, (8.4, 36.4, -0.8, 2.1), (8.8, 30.4, 1.8, 1.6))),
        hands=((-0.8, 48.4, 6.8), (8.8, 28.6, 2.6)), board=((9.6, 25.4, 3.0), 3.8, 4.8), held=((0.1, -0.995), 1.0, 0.0)),
    # the newspaper's five at the machine, from the left (big: their heads a little large, to read at 23 pixels a person)
    press0=_staff("osip", (0.3, 1), (0.2, 1), seed=3, big=BIG, arms=(_DOWN_R, _DOWN_L), hands=((-8, 25.4, 2.2), (8, 25.4, 2.2))),
    press1=_staff("rita", (0.2, 1), (0.1, 1), seed=5, big=BIG, woman=True, arms=(                 # her hands folded before her
        _arm(-1, (-7.6, 36.6, 0.6, 2.1), (-1.8, 30.8, 6.4, 1.5)), _arm(1, (7.6, 36.6, 0.6, 2.1), (1.8, 31.4, 6.6, 1.5))),
        hands=((-0.6, 30.4, 7.4), (0.6, 31.6, 7.6))),
    press2=_staff("boris", (0, 1), (0, 1), seed=7, big=BIG, build=1.14, belly=1.4, arms=(_POCKET_R, _POCKET_L)),
    press3=_staff("lena", (-0.2, 1), (-0.1, 1), seed=6, big=BIG, build=0.94, woman=True, arms=(_DOWN_R, _DOWN_L),
                  hands=((-8, 25.4, 2.2), (8, 25.4, 2.2))),
    press4=_staff("pavel", (-0.35, 1), (-0.25, 1), seed=8, big=BIG, arms=(                        # a clipboard under his arm
        _DOWN_R, _arm(1, (8.2, 36.6, 0, 2.1), (3.4, 34.6, 6.6, 1.5))), hands=((-8, 25.4, 2.2), (2.0, 34.4, 7.6)),
        board=((3.6, 37.6, 7.4), 3.0, 4.2)))


def _person_body(who):
    """`who` (KEEPER_*) as (dist, tone): dist(x, y, z) the distance to his surface and what is there, tone(x, y, z,
    what) how light it is painted."""
    fx, fz = who["front"]
    lx, lz = who["look"]
    hx, hy, hz = who["head"]
    cn, sn = math.cos(who["nod"]), math.sin(who["nod"])
    (tx, tz), up, lean = who.get("held", ((fx, fz), 0.8, 0.6))   # which way the board's back is turned; how it leans
    big = who.get("big", 1.1)                                    # the head, against the numbers below
    coat, seed = who["coat"], who["seed"]
    top, hem = coat[0][0], coat[-1][0]

    def limb(p, joints, fold):
        best = 99.0
        for (ax, ay, az, ra), (bx, by, bz, rb) in zip(joints, joints[1:]):
            dx, dy, dz = bx - ax, by - ay, bz - az
            n2 = dx * dx + dy * dy + dz * dz
            t = min(1.0, max(0.0, ((p[0] - ax) * dx + (p[1] - ay) * dy + (p[2] - az) * dz) / n2))
            r = ra + (rb - ra) * t
            if fold:                                             # the cloth's creases, across it and drawn aslant
                r += fold * math.sin(t * math.sqrt(n2) * 1.7 + (p[0] - p[2]) * 0.6 + seed)
            best = min(best, math.dist(p, (ax + dx * t, ay + dy * t, az + dz * t)) - r)
        return best

    def egg(x, y, z, a, b, c):
        k = math.sqrt((x / a) ** 2 + (y / b) ** 2 + (z / c) ** 2)
        return (k - 1) * min(a, b, c) if k < 1 else k * (k - 1) / math.sqrt((x / a ** 2) ** 2 + (y / b ** 2) ** 2
                                                                           + (z / c ** 2) ** 2)

    def trunk(y):                                                # the coat: (its middle there, breadth, depth)
        yy = min(top, max(hem, y))
        for a, b in zip(coat, coat[1:]):
            if yy >= b[0]:
                t = (a[0] - yy) / (a[0] - b[0])
                return [a[i] + (b[i] - a[i]) * t for i in range(1, 5)]

    def local(x, y, z):                                          # on the coat: to his left, to his front
        cx, cz, rs, rf = trunk(y)
        x, z = x - cx, z - cz
        return x * fz - z * fx, x * fx + z * fz, rs, rf

    def face(x, y, z):                                           # on the head: to his left, up, to his front
        x, y, z = (x - hx) / big, (y - hy) / big, (z - hz) / big
        s, f = x * lz - z * lx, x * lx + z * lz
        return s, y * cn + f * sn, f * cn - y * sn

    def staff_head(s, u, f):
        """A head of STAFF_HEADS at (s, u, f): the distance to the flesh, and to the hair."""
        h = who["face"]
        w, j, cut = h["wide"], h["jaw"], h["cut"]
        deep = 1.1 if "big" in who else 0.0                     # the hair lower on a small one's brow, to be seen at all
        g = egg(s, u - 0.6, f + 0.3, 3.0 * w, 3.7, 3.6)           # the skull, the jaw, joined; nose, brow, cheeks, ears
        e = egg(s, u + 1.9, f - 0.9, 2.2 * j, 2.4, 2.4)
        t = max(0.0, 1.4 - abs(g - e)) / 1.4
        g = min(g, e) - t * t * 0.35
        g = min(g, limb((s, u, f), ((0, 0.6, 3.1, 0.35), (0, -0.9, 3.9, 0.58)), 0))
        g = min(g, egg(s, u - 1.05, f - 2.55, 2.0 * w, 0.45, 0.9), egg(abs(s) - 1.6, u + 0.9, f - 2.0, 1.0, 0.8, 0.9))
        g = min(g, egg(abs(s) - 3.0 * w, u + 0.4, f + 0.2, 0.5, 1.1, 0.8))
        a = math.atan2(s, f + 0.6)
        if cut == "part":                                        # over from his left, short at the neck
            r = max(egg(s + 0.2, u - 1.3, f + 0.8, 3.3 * w, 3.7, 3.9),
                    1.6 - deep + 0.4 * f - 0.28 * s - u if f > 0.4 else -0.4 - deep - u if f > -0.7 else -2.4 - u)
            r += 0.16 * math.sin(3 * s + 1.5 * f)
        elif cut == "back":                                      # a high brow, thick, over the ears
            r = max(egg(s, u - 1.4, f + 1.0, 3.45 * w, 3.7, 4.1),
                    1.5 - deep + 0.42 * f + 0.1 * abs(s) - u if f > 0.2 else -0.9 - deep - u if f > -0.9 else -2.9 - u)
            r += 0.14 * math.sin(4 * s)
        elif cut == "crop":
            r = max(egg(s, u - 1.0, f + 0.6, 3.2 * w, 3.7, 3.7),
                    1.1 - deep + 0.45 * f + 0.05 * s * s - u if f > 0.4 else -0.6 - u if f > -0.7 else -2.2 - u)
        elif cut == "ring":
            r = max(egg(s, u - 0.2, f + 0.8, 3.45 * w, 3.2, 3.7), u - 1.5, -2.0 - u, f - 0.1)
        elif cut == "bun":                                       # parted in the middle, over the ears, a knot behind
            r = max(egg(s, u - 0.9, f + 0.7, 3.5 * w, 3.75, 3.9), 2.5 - 0.26 * s * s - u if f > 0.5 else -1.9 - u)
            r = min(r + 0.25 * max(0.0, 0.5 - abs(s)), egg(s, u - 0.6, f + 4.6, 2.0, 1.9, 1.7))
        else:                                                    # down past the ears: a cap with the face's opening cut out
            low = {"bob": -3.0, "waves": -2.7, "long": -6.4}[cut]
            k = 0.3 * math.sin(1.9 * u + 2.5 * a) if cut == "waves" else 0.07 * math.sin(9 * a)
            r = egg(s, u - 0.8, f + 0.7, 3.65 * w, 3.9, 4.0)
            if u < 0.8:                                          # hanging, a little fuller at the ends
                r = math.hypot(s / (3.65 * w + 0.05 * (0.8 - u)), (f + 0.7) / 3.9) * 3.7 - 3.7
            r = max(r - k, low - u)
            part = 0.35 * abs(s - 0.8)                           # the fringe: from a parting, or cut straight
            top = 2.7 - part if cut != "bob" else 1.9
            r = max(r, -max(abs(s) - (2.3 if u > -2 else 2.5) * w, u - top, 0.3 - f))
        if h.get("beard"):
            b = max(egg(s, u + 2.0, f - 1.0, 2.55 * j, 2.75, 2.7), u + 1.2 - 0.5 * max(0.0, abs(s) - 1.6), -0.9 - f)
            r = min(r, b)
        return g, r

    def dist(x, y, z):
        p = (x, y, z)
        s, f, rs, rf = local(x, y, z)
        a = math.atan2(s, f)
        low = max(0.0, (38 - y) / (38 - hem))                     # the skirt hangs in folds, deeper to the hem
        k = 1 + 0.1 * low * math.sin(5 * a + seed) + 0.04 * low * math.sin(9 * a + 2 * seed)
        k += 0.026 * math.sin(y * 1.3 + 2.2 * a + seed) * (1 - low)     # drawn across the chest and the back
        d = (math.hypot(s / (rs * k), f / (rf * k)) - 1) * min(rs, rf)
        d = max(d, y - top, hem - y)
        for m, joints in who["limbs"]:
            if m == "coat":
                e = limb(p, joints, 0.17)
                h = max(0.0, 1.1 - abs(d - e)) / 1.1             # sewn on: a soft join
                d = min(d, e) - h * h * 0.27
            elif hem - 2 < y < 33:                               # the skirt drawn over the thighs
                e = max(limb(p, joints[:2], 0) - 1.1, hem - y)
                h = max(0.0, 3 - abs(d - e)) / 3
                d = max(min(d, e) - h * h * 0.75, hem - y)
        best, what = d, "coat"
        for m, joints in who["limbs"]:
            if m != "coat" and y < 32:
                e = limb(p, joints, 0.12)
                if e < best:
                    best, what = e, m
        for (ax, ay, az), (bx, by, bz) in who["feet"]:
            e = max(limb(p, ((ax, ay, az, 1.6), (bx, by, bz, 1.35)), 0), -y)
            if e < best:
                best, what = e, "shoe"
        for (cx, cy, cz), (a, b, c) in who["hands"]:
            e = egg(x - cx, y - cy, z - cz, a, b, c)
            if e < best:
                best, what = e, "skin"
        if "pole" in who:
            (ax, ay, az), (bx, by, bz) = who["pole"]
            e = limb(p, ((ax, ay, az, 0.75), (bx, by, bz, 0.75)), 0)
            if e < best:
                best, what = e, "pole"
        if "board" in who:                                       # its back to us, its head away from him and up
            (cx, cy, cz), w, h = who["board"]
            s, f = (x - cx) * tz - (z - cz) * tx, (x - cx) * tx + (z - cz) * tz
            u, n = (y - cy) * up + f * lean, f * up - (y - cy) * lean
            e = max(abs(s) - w, abs(u) - h, abs(n) - 0.35)
            if e < best:
                best, what = e, "board"
        if y > 47:                                               # the neck, the head
            s, u, f = face(x, y, z)
            e = limb(p, ((hx - lx * 0.6, hy - 2, hz - lz * 0.6, 1.75), (coat[1][1], coat[1][0], coat[1][2], 2.1)), 0)
            g = egg(s, u - 0.6, f + 0.3, 3.0, 3.7, 3.6)           # the skull, the jaw, the nose, the brow, the ears
            h = egg(s, u + 1.9, f - 0.9, 2.2, 2.4, 2.4)
            t = max(0.0, 1.4 - abs(g - h)) / 1.4
            g = min(g, h) - t * t * 0.35
            g = min(g, limb((s, u, f), ((0, 0.6, 3.1, 0.35), (0, -0.9, 3.9, 0.62)), 0))
            g = min(g, egg(s, u - 1.0, f - 2.6, 2.1, 0.5, 0.9), egg(abs(s) - 3.0, u + 0.4, f + 0.2, 0.5, 1.1, 0.8))
            e = min(e, g)                                        # (a head a tenth larger than these numbers)
            w = "skin"
            if who["hair"] == "dark":                            # combed over from the parting, short at the neck
                h = max(egg(s + 0.2, u - 1.3, f + 0.8, 3.3, 3.7, 3.9), 1.5 + 0.45 * f - 0.25 * s - u if f > 0.4 else
                        -0.4 - u if f > -0.7 else -2.2 - u)
                h += 0.16 * math.sin(3 * s + 1.5 * f)
            elif who["hair"] == "hair":
                g, h = staff_head(s, u, f)
                e = min(limb(p, ((hx - lx * 0.6, hy - 2, hz - lz * 0.6, 1.75), (coat[1][1], coat[1][0], coat[1][2], 2.1)), 0), g)
                if who["wear"] == "roll":                        # its collar, turned over
                    g = limb(p, ((coat[0][1], 49.6, coat[0][2], 2.9), (hx * 0.5, 51.4, hz * 0.5, 2.6)), 0)
                    if g < best:
                        best, what = g, "coat"
            else:                                                # a ring from ear to ear
                h = max(egg(s, u - 0.2, f + 0.8, 3.4, 3.2, 3.7), u - 1.6, -2.0 - u, f - 0.1)
            if h < e:
                e, w = h, who["hair"]
            if e < best:
                best, what = e, w
        return best, what

    def staff_tone(x, y, z, what):
        """What is painted on one of the STAFF: the face, the hair's strands, the clothes."""
        h = who["face"]
        s, u, f = face(x, y, z)
        if what == "hair":
            v = h["hairtone"]
            if h.get("beard") and u < -1.2 and f > 0:            # the mouth in the beard
                return 0.5 if abs(u + 2.45) < 0.24 and abs(s) < 0.9 else h["beard"]
            if h["cut"] in ("bob", "long", "waves") and u < 0:
                return v * (1 + 0.16 * math.sin(7 * math.atan2(s, f + 0.6)))
            return v * (1 + 0.14 * math.sin(5 * s + 2 * f))
        if what == "skin":
            v = h.get("skin", 0.84)
            if y < 50.8 or f < 1:
                return v * (0.95 if y < 50.8 else 1.0) if not (h.get("glasses") and y > 50.8 and abs(u - 0.4) < 0.22
                                                             and f > -0.3) else 0.2
            e = math.hypot((abs(s) - 1.25) / 0.68, (u - 0.2) / 0.42)
            if "big" in who:                                     # a face of three pixels: the eyes' shade, the mouth's
                return 0.2 if e < 1 else h.get("moustache", 0.5) if abs(u + 2.1) < 0.4 and abs(s) < 1.0 else min(1.0, v * 1.2)
            if h.get("glasses"):
                g = math.hypot((abs(s) - 1.3) / 1.12, (u - 0.1) / 0.92)
                if 0.86 < g < 1.12 or abs(u - 0.35) < 0.2 and abs(s) < 0.5:
                    return 0.2
            if e < 1:
                return 0.16
            if abs(u - 1.15 + 0.12 * abs(abs(s) - 1.2)) < 0.24 and 0.5 < abs(s) < 2.05:
                return min(v * 0.62, h["hairtone"] + 0.1)        # the brows
            if h.get("moustache") and abs(u + 1.72 + 0.15 * abs(s)) < 0.42 and abs(s) < 1.6:
                return h["moustache"]
            if abs(u + 2.35) < (0.32 if h.get("lips") else 0.24) and abs(s) < 1.05:
                return h.get("lips", 0.48)
            if h.get("old") and -2.7 < u < -0.9 and abs(abs(s) - 0.75 + (u + 0.9) * 0.45) < 0.17:
                return v * 0.72                                  # from the nose to the mouth's corners
            if abs(u + 1.25) < 0.16 and abs(s) < 0.55:
                return v * 0.6                                   # under the nose
            return v
        if what != "coat":
            return PERSON_TONES[what]
        wear, v = who["wear"], who.get("cloth", 0.98)
        s, f, rs, rf = local(x, y, z)
        if any(math.dist((x, y, z), c) < 2.4 for c, _ in who["hands"]):
            return v * 0.62                                      # the cuff's edge
        if math.hypot(s / rs, f / rf) > 1.25:                    # a sleeve
            return v
        if wear == "roll":
            return v * (0.9 if int((y + 60) * 1.4) % 2 else 1.0)
        if f < -0.3 * rf:                                        # the back: the half belt, its buttons, the vent, the seam
            if wear == "coat" and abs(y - 33.4) < 1.0 and abs(s) < 3.8:
                return 0.5 if abs(y - 33.4) > 0.7 or abs(abs(s) - 3.0) < 0.35 else 0.9
            if wear == "coat" and abs(s) < (0.45 if y < 26 else 0.2):
                return 0.35 if y < 26 else 0.75
            return v
        if f <= 0.3 * rf:
            return v
        w = max(0.0, (y - 41.5) * 0.3)
        if wear == "shirt":                                      # open at the neck, its collar's points, the braces
            if y > 46.8 and abs(s) < (y - 46.8) * 0.42:
                return who["face"].get("skin", 0.84) * 0.92
            if y > 46 and abs(abs(s) - (y - 46.8) * 0.42 - 0.9) < 0.9:
                return v * (0.5 if abs(s) - (y - 46.8) * 0.42 > 1.4 else 1.25)
            return 0.14 if abs(abs(s) - 3.9) < 0.75 else v * 0.7 if abs(s) < 0.25 else v
        if wear == "blouse":                                     # a dark costume, a white collar laid over it, a brooch
            if y > 46.4 and abs(s) < (y - 46.4) * 0.32:
                return 0.7
            if y > 45.6 and abs(s) < 0.6 + (y - 45.6) * 1.0:
                return 0.93
            if math.hypot(s, y - 44.9) < 0.6:
                return 0.8
            return v * 0.55 if abs(s) < 0.2 else v
        if y > 41.5 and abs(s) < w:                              # the opening: shirt and tie; a woman's blouse
            if wear == "coat" and who["face"].get("lips"):
                return 0.6 if abs(s) > (y - 45) * 0.3 else who["face"].get("skin", 0.84)
            return 0.13 if abs(s) < (1.1 if "big" in who else 0.75 - 0.25 * (y > 47.6)) else 0.92
        if y > 41.5 and abs(s) < w + 0.45:
            return v * 0.55
        if y > 41.5 and abs(abs(s) - w - 2.0 + max(0.0, y - 46) * 0.3) < 0.28:
            return v * 0.62                                      # the lapels
        if y < 26 and abs(s + 0.5) < (26 - y) * 0.16:
            return 0.2
        if y <= 41.5 and abs(s + 0.5) < 0.32:
            return v * 0.55
        if y < 41 and min(abs(y - b) for b in (39.4, 34.4, 29.4)) < 0.5 and abs(s - 0.6) < 0.5:
            return 0.25
        if abs(y - 42.6) < 0.33 and 2.6 < s < 5.4 or abs(y - 30.2) < 0.33 and 2.6 < abs(s) < 5.6:
            return v * 0.5
        return v

    def tone(x, y, z, what):
        if "face" in who and what != "board":
            return staff_tone(x, y, z, what)
        v = PERSON_TONES[what]
        if what == "skin" and y > 50.5:
            s, u, f = face(x, y, z)
            if f > 1:
                e = math.hypot((abs(s) - 1.25) / 0.75, (u - 0.25) / 0.5)
                if e < 1:                                        # the eyes in the brow's shadow; behind glass, lit
                    v = 0.2 if who["hair"] == "dark" else 0.62
                elif who["hair"] == "bald" and e < 1.8:          # his glasses' rims
                    v = 0.34
                elif abs(u + 2.35) < 0.3 and abs(s) < 1.1:       # the mouth
                    v = 0.34
                elif who["hair"] == "bald" and abs(u + 1.75) < 0.45 and abs(s) < 1.5:
                    v = 0.4
            if who["hair"] == "bald" and abs(u - 0.4) < 0.22 and -0.3 < f <= 2.6:
                v = 0.25                                         # their arm to the ear
        elif what == "coat" and any(math.dist((x, y, z), c) < 2.5 for c, _ in who["hands"]):
            v = 0.6                                              # the cuff's edge
        elif what == "coat":
            s, f, rs, rf = local(x, y, z)
            if f > 0.35 * rf and math.hypot(s / rs, f / rf) < 1.25:
                w = max(0.0, (y - 41.5) * 0.3)                  # the neck's opening: shirt, tie; the lapels; the edge
                if y > 41.5 and abs(s) < w:
                    v = 0.16 if abs(s) < 0.6 else 0.85
                elif y > 41.5 and abs(s) < w + 0.45:
                    v = 0.5
                elif y > 41.5 and abs(abs(s) - w - 2.0 + max(0.0, y - 46) * 0.3) < 0.28:
                    v = 0.62
                elif y < 26 and abs(s + 0.5) < (26 - y) * 0.16:  # open under the last button
                    v = 0.2
                elif y <= 41.5 and abs(s + 0.5) < 0.32:
                    v = 0.55
                elif y < 41 and min(abs(y - b) for b in (39.4, 34.4, 29.4)) < 0.5 and abs(s - 0.6) < 0.5:
                    v = 0.25                                     # the buttons
                elif abs(y - 42.6) < 0.33 and 2.6 < s < 5.4 or abs(y - 30.2) < 0.33 and 2.6 < abs(s) < 5.6:
                    v = 0.5                                      # the pockets' edges
                elif 38.8 < y < 42.6 and (abs(s - 2.6) < 0.25 or abs(s - 5.4) < 0.25):
                    v = 0.75
        elif what == "board":
            (cx, cy, cz), w, h = who["board"]
            f = (x - cx) * tx + (z - cz) * tz
            if f * up - (y - cy) * lean < -0.05 or (y - cy) * up + f * lean > h - 1.5:   # the sheets, one turned over
                v = 0.95
        return v

    return dist, tone


@functools.lru_cache(None)
def _person_pixels(name, hp, camx, horizon, wall):
    """The person `name` (KEEPER_...) hp pixels high as [(x, y, luminance, cover)] from his feet's spot (y down), the
    camera camx to the right of it and `horizon` over it, the back wall's foot `wall` pixels over it; first his
    shadow on the floor, then himself."""
    return _person_draw(globals()[name], hp, camx, horizon, wall)


@functools.lru_cache(None)
def staff_pixels(name, hp, camx, horizon, wall, tints=None, light=(0.45, 0.68), SS=3):
    """One of STAFF, as _person_pixels. tints, for a picture in colour: a tuple of (material, (r, g, b)) that the
    luminance is multiplied by (materials: PERSON_TONES; "skin", "hair", "coat", ...; "shadow" the colour itself of the
    shadow on the floor): then each entry has a colour (0..1 each) in the luminance's place. light, SS: _person_draw's."""
    box = (-int(hp * 0.36), int(hp * 0.7), -int(hp * 1.1) - 1, int(hp * 0.16))
    return _person_draw(STAFF[name], hp, camx, horizon, wall, dict(tints) if tints else None, box, SS, 0.0, light)


@functools.lru_cache(None)
def staff_portrait(name, w, h, hp, top, cx):
    """One of STAFF as a portrait w x h, head and shoulders: (x, y, luminance, cover) in the print; the crown `top`
    pixels under its upper edge, his middle at cx; hp the whole person's height in pixels, were he all there."""
    foot = top + hp                                              # (the head's crown is about 60 up)
    x0 = math.floor(cx)
    px = _person_draw(STAFF[name], hp, 0, hp * 54 / 60, -10 ** 6, None, (-x0, w - x0, -foot, h - foot), 4, cx - x0,
                      (0.66, 0.52))                              # a studio's: soft
    return [(x0 + x, foot + y, v, a) for x, y, v, a in px]


def _person_draw(who, hp, camx, horizon, wall, tints=None, box=None, SS=3, shift=0.0, light=(0.45, 0.68)):
    """The work of _person_pixels, staff_pixels and staff_portrait. box: the pixels looked at (x1, x2, y1, y2, from his
    feet's spot); SS x SS samples a pixel; shift: his middle, a part of a pixel right of that spot; light: how much of
    it comes from all round, how much from PERSON_LIGHT."""
    dist, tone = _person_body(who)
    k = 60 / hp
    n = math.sqrt(sum(c * c for c in PERSON_LIGHT))
    li = [c / n for c in PERSON_LIGHT]
    ox, oy, oz = camx * k, horizon * k, 200.0
    x1, x2, y1, y2 = box or (-int(hp * 0.36), int(hp * 0.7), -int(hp * 1.04), int(hp * 0.16))

    def lit(x, y, z, reach):                                     # 0 in shadow .. 1
        t, r = 0.6, 1.0
        while t < reach:
            d = dist(x + li[0] * t, y + li[1] * t, z + li[2] * t)[0]
            if d < 0.02:
                return 0.0, t
            r = min(r, 5 * d / t)
            t += max(0.25, d * 0.8)
        return r, reach

    def ray(px, py, floor):
        """What is seen at (px, py): (luminance, True), or if `floor` a shadow on it (depth, False), or None."""
        dx, dy, dz = px - ox, py - oy, -oz
        m = math.sqrt(dx * dx + dy * dy + dz * dz)
        dx, dy, dz = dx / m, dy / m, dz / m
        t, end = (oz - 17) / -dz, (oz + 17) / -dz
        near[0] = 99.0
        while t < end:
            x, y, z = ox + dx * t, oy + dy * t, oz + dz * t
            d, what = dist(x, y, z)
            near[0] = min(near[0], d)
            if d < 0.03:
                break
            t += d * 0.75
        else:
            if not floor:
                return None
            t = oy / -dy
            x, z = ox + dx * t, oz + dz * t
            if not -45 < z < 14:
                return None
            r, far = lit(x, 0.0, z, 60)
            return (1 - r) * 0.7 * math.exp(-far / 26 if r == 0 else -1.0), False, "shadow"
        e = 0.12
        nx = dist(x + e, y, z)[0] - dist(x - e, y, z)[0]
        ny = dist(x, y + e, z)[0] - dist(x, y - e, z)[0]
        nz = dist(x, y, z + e)[0] - dist(x, y, z - e)[0]
        m = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
        nx, ny, nz = nx / m, ny / m, nz / m
        x, y, z = x + nx * 0.1, y + ny * 0.1, z + nz * 0.1
        ao = 1.0                                                 # the light that finds its way into a hollow
        for h, f in ((0.8, 0.34), (2.0, 0.2), (4.0, 0.08)):
            ao -= f * max(0.0, 1 - dist(x + nx * h, y + ny * h, z + nz * h)[0] / h)
        dif = max(0.0, nx * li[0] + ny * li[1] + nz * li[2])
        if dif > 0:
            dif *= lit(x, y, z, 14)[0]
        dif += 0.32 * max(0.0, sum(a * b for a, b in zip((nx, ny, nz), PERSON_GLARE))) * max(0.3, ao)
        rim = 0.7 + 0.3 * min(1.0, 1.6 * abs(nx * dx + ny * dy + nz * dz))
        return tone(x, y, z, what) * (light[0] * max(0.2, ao) + light[1] * dif) * rim, True, what

    near = [0.0]
    out, body = [], []
    dark = tints["shadow"] if tints else 0.05
    for y in range(y1, y2):
        for x in range(x1, x2):
            v = c = s = 0.0
            rgb = [0.0, 0.0, 0.0]
            r = ray((x + 0.5 - shift) * k, -(y + 0.5) * k, y >= -wall)
            if near[0] > 1.3 * k:                                # nothing of him in this pixel
                if r and r[0] > 0.05:
                    out.append((x, y, dark, r[0]))
                continue
            for j in range(SS):
                for i in range(SS):
                    r = ray((x + (i + 0.5) / SS - shift) * k, -(y + (j + 0.5) / SS) * k, y >= -wall and i == j)
                    if r and r[1]:
                        v, c = v + r[0], c + 1
                        if tints:
                            rgb = [a + min(1.1, r[0]) * b for a, b in zip(rgb, tints[r[2]])]
                    elif r:
                        s += r[0]
            if s > 0.05:
                out.append((x, y, dark, s / SS))
            if c:
                body.append((x, y, tuple(a / c for a in rgb) if tints else v / c, c / (SS * SS)))
    return out + body


def _person_at(name, x, y, z, hp, camx, horizon):
    """Where the point (x, y, z) of the person is in the print, from his feet's spot (y down)."""
    k = 60 / hp
    ox, oy, oz = camx * k, horizon * k, 200.0
    f = oz / (oz - z)
    return (ox + (x - ox) * f) / k, -(oy + (y - oy) * f) / k


# the two at rig 2's first run: who, his feet's spot in the scene, his height in pixels
PHOTO_KEEPERS = (("KEEPER_BOARD", 17, 124, 63), ("KEEPER_POLE", 43, 121, 61))
PHOTO_EYE = (97, 65)                      # the scene's vanishing point: the camera opposite its middle, at eye height


# Rig 2 in the print: the bench machine of MAP28 (tools/check_frame.py, rig_body's size "H"; gfx_bench's cage) as boxes, in
# units, seen by a camera at the scene's vanishing point: x right from the machine's middle, y up from the floor, z out of
# the back wall. One unit is RIG2_S pixels at the back wall, whose foot is PHOTO_HZ; the camera RIG2_D from it.
RIG2_X, RIG2_S, RIG2_D, RIG2_EYE = 38, 0.625, 300, 56


def _rig2_boxes():
    """(x0, y0, z0, x1, y1, z1, material): the plinth, the wings, the head, the alcove's back, the hatch's frame and its
    shutter, run up; the cage on the plinth, its gate swung back to the right; the board the animals come down by."""
    B = []

    def add(x0, y0, z0, x1, y1, z1, what):
        B.append((min(x0, x1), y0, min(z0, z1), max(x0, x1), y1, max(z0, z1), what))
    for s in (-1, 1):
        add(s * 32, 0, 0, s * 64, 128, 56, "wing")
        add(s * 31, 126, 0, s * 65, 129, 57, "edge")
        add(s * 28, 24, 24, s * 32, 82, 27, "edge")                      # the hatch's frame
        add(s * 31.5, 24, 80, s * 28.5, 80, 77, "bar")                   # the cage's corners, its rails, its bars
        for y in (24, 50, 77.4):
            add(s * 31.5, y, 56, s * 29, y + 2.6, 80, "bar")
        for z in (61, 69):
            add(s * 31, 24, z, s * 29.2, 80, z + 2, "bar")
        for x in (19.5, 25):
            add(s * x, 24, 77.4, s * (x + 1.9), 80, 79.4, "bar")
    add(-32, 0, 0, 32, 24, 80, "plinth")
    add(-32, 80, 0, 32, 160, 24, "head")
    add(-32, 24, 0, 32, 80, 8, "glare")
    add(-29, 74, 24, 29, 81, 29, "shutter")
    for y in (24, 78):                                                   # the cage's front, its roof
        add(-31, y, 77, 31, y + 2.6, 80, "bar")
    for x in range(-20, 21, 10):
        add(x - 1, 78, 24, x + 1, 79.8, 79, "bar")
    for k in range(6):                                                   # the gate, turned right back: its bars, its frame
        add(23 + 7 * k, 27, 80.4 + 3 * k, 25.2 + 7 * k, 76, 82.4 + 3 * k, "gate")
        for y in (26, 50, 74):
            add(23 + 7 * k, y, 80.4 + 3 * k, 30.2 + 7 * k, y + 2.8, 83.4 + 3 * k, "gate")
    for k in range(12):                                                  # the board, its treads
        add(-20, 22 - 2 * k, 80 + 3.5 * k, 20, 24 - 2 * k, 83.5 + 3.5 * k, "board" if k % 3 else "tread")
    return B


def _rig2_tone(what, x, y, z, n, seed):
    """The bare tone of the machine's material at a spot of it, `n` the axis its face looks along."""
    if what == "wing":
        v = 0.66 + 0.05 * (vn(int(x), int(y + z), seed + 3, 14) - 0.5)
        u = abs(x) - 32
        if y < 9:
            return 0.24
        if n == 2:
            if u < 1.5 or u > 30.5:
                return 0.86
            if 98 < y < 120 and 5 < u < 27:                              # louvres
                return v * (0.42 if int(y) % 4 < 2 else 1.06)
            if 74 < y < 92 and x < 0:                                    # a dial
                d = math.hypot(u - 16, y - 83)
                if d < 9:
                    return 0.24 if d > 7.4 else 0.3 if abs((u - 16) * 0.8 - (y - 83) * 0.6) < 0.9 and y > 82 else 0.95
            if 68 < y < 69.5 or 20 < y < 21.5:
                return v * 0.6
            if 26 < y < 62 and 5 < u < 27:                               # a panel, its screws
                e = min(u - 5, 27 - u, y - 26, 62 - y)
                return v * (0.62 if e < 1.2 else 1.1)
        elif n == 0 and (int(z) % 28 == 0 or 60 < y < 61.5):
            return v * 0.62
        return v
    if what == "head":
        return 0.64 if 96 < y < 158 else 0.5
    if what == "plinth":
        if n == 1:
            return 0.5 if int(z) % 6 > 1 else 0.24                        # the cage's drained floor
        return 0.34 if y < 21 else 0.72
    if what == "board" or what == "tread":
        return (0.6 if what == "board" else 0.36) + 0.08 * (vn(int(x), int(z * 3), seed + 4, 5) - 0.5)
    return {"edge": 0.86, "bar": 0.26, "gate": 0.24, "shutter": 0.55 if int(y * 2) % 4 else 0.3}[what]


_RIG2 = {}


def _rig2_scene(W, H, seed):
    """Rig 2's pixels (x, y, tone, cover), nine rays a pixel, lit by the flash from the camera's left, with the shadows it
    throws and the hatch's glare on the cage, the board and the floor before it."""
    if (W, H, seed) in _RIG2:                                             # (NOW's print is THEN's, faded)
        return _RIG2[W, H, seed]
    boxes = _rig2_boxes()
    ex, ey, ez = (PHOTO_EYE[0] - 97) / RIG2_S - RIG2_X, RIG2_EYE, RIG2_D
    m = math.sqrt(0.42 ** 2 + 0.5 ** 2 + 0.76 ** 2)
    li = (-0.42 / m, 0.5 / m, 0.76 / m)
    BIG = 1e9

    def cast(ox, oy, oz, dx, dy, dz, skip=None):
        """The nearest box along a ray: distance, box, the axis of the face."""
        best, who, ax = BIG, None, 0
        ix, iy, iz = 1 / (dx or 1e-9), 1 / (dy or 1e-9), 1 / (dz or 1e-9)
        for b in boxes:
            if b is skip:
                continue
            a0, a1 = (b[0] - ox) * ix, (b[3] - ox) * ix
            b0, b1 = (b[1] - oy) * iy, (b[4] - oy) * iy
            c0, c1 = (b[2] - oz) * iz, (b[5] - oz) * iz
            a0, a1 = (a0, a1) if a0 < a1 else (a1, a0)
            b0, b1 = (b0, b1) if b0 < b1 else (b1, b0)
            c0, c1 = (c0, c1) if c0 < c1 else (c1, c0)
            near = max(a0, b0, c0)
            if 0.01 < near < best and near < min(a1, b1, c1):
                best, who, ax = near, b, 0 if near == a0 else 1 if near == b0 else 2
        return best, who, ax

    def hatch_light(x, y, z, nx, ny, nz):
        """The glare that falls on a face."""
        hx, hy, hz = -x, 52 - y, 8 - z
        d = math.sqrt(hx * hx + hy * hy + hz * hz) + 1e-6
        f = max(0.0, (nx * hx + ny * hy + nz * hz) / d) * max(0.0, -hz / d)
        return 0.9 * f / (1 + (d / 62) ** 2)

    out = []
    SS = 3
    for py in range(H):
        for px in range(72, W):                                          # (left of it only the keepers)
            v = c = sh = lit = 0.0
            for j in range(SS):
                for i in range(SS):
                    dx, dy, dz = (px + (i + 0.5) / SS - PHOTO_EYE[0]) / RIG2_S, -(py + (j + 0.5) / SS - PHOTO_EYE[1]) / RIG2_S, -RIG2_D
                    t, b, ax = cast(ex, ey, ez, dx, dy, dz)
                    if b:
                        x, y, z = ex + dx * t, ey + dy * t, ez + dz * t
                        if b[6] == "glare":                              # the far side: a glare, mottled, smoke at its head
                            q = 1.0 - 0.3 * max(0.0, vn(int(x * 1.5), int(y * 1.5), seed + 1, 11) - 0.45) - (0.12 if y > 70 else 0)
                            v, c = v + q * (1 - 0.12 * max(0.0, abs(x) - 22) / 10), c + 1
                            continue
                        n = [0.0, 0.0, 0.0]
                        n[ax] = -1.0 if (dx, dy, dz)[ax] > 0 else 1.0
                        dif = max(0.0, sum(p * q for p, q in zip(n, li)))
                        if dif and cast(x + 0.05 * n[0], y + 0.05 * n[1], z + 0.05 * n[2], *li, skip=b)[1]:
                            dif = 0.0
                        v += min(1.0, _rig2_tone(b[6], x, y, z, ax, seed) * (0.5 + 0.66 * dif) + 0.7 * hatch_light(x, y, z, *n))
                        c += 1
                    elif i == j:                                         # the wall and the floor: its shadow, the glare
                        if dy < 0 and -ey / dy < 1:
                            t, n = -ey / dy, (0, 1, 0)
                        else:
                            t, n = 1.0, (0, 0, 1)
                        x, y, z = ex + dx * t, ey + dy * t, ez + dz * t
                        sh += 1.0 if cast(x, y + 0.05 * n[1], z + 0.05 * n[2], *li)[1] else 0.0
                        lit += hatch_light(x, y, z, *n)
            k = SS * SS
            if c < k:
                if sh:
                    out.append((px, py, 0.05, 0.42 * sh / SS))
                if lit > 0.02:
                    out.append((px, py, 1.0, min(0.7, 0.9 * lit / SS)))
            if c:
                out.append((px, py, v / c, c / k))
    s = RIG2_S * RIG2_D / (RIG2_D - 24)                                   # the plate on its head: MAP28's, what can be read of it
    x0, x1 = (round(PHOTO_EYE[0] + (RIG2_X + u) * s) for u in (-30, 30))
    y0, y1 = (round(PHOTO_EYE[1] + (RIG2_EYE - y) * s) for y in (155, 98))
    for y in range(y0, y1):
        for x in range(x0, x1):
            e = min(x - x0, y - y0, x1 - 1 - x, y1 - 1 - y)
            out.append((x, y, 0.4 if e == 0 else 0.93 - 0.05 * (x - x0) / (x1 - x0), 1.0))
    from gfx_look22 import NARROW
    mid = (x0 + x1) // 2
    tmp = Img(34, 6, (0, 0, 0, 0))
    text(tmp, "RIG 2", 0, 0, (255, 255, 255), 1)
    out += [(mid - 14 + x, y0 + 5 + y, 0.16, 1.0) for y in range(5) for x in range(30) if tmp.px[y * 34 + x][3]]
    for line, y in (("REACH", 14), ("TEN YEARS", 21), ("ON", 28)):
        for k, ch in enumerate(line):
            g = NARROW.get(ch)
            out += [(mid - 2 * len(line) + 4 * k + i, y0 + y + j, 0.24, 1.0) for j in range(5) for i in range(3)
                    if g and g[j * 3 + i] == "1"]
    _RIG2[W, H, seed] = out
    return out


def _lum_scene(W, H, seed):
    """The scene in the print as luminance (0..1), W x H, and the floor glow's mask: the rig's room seen from the
    door, rig 2 against the back wall (_rig2_scene: its hatch up, the glare of ten years on in it, its cage's gate open), two keepers
    in white coats standing back at the left, one with a catch pole held out. The animal is not here (the sprite)."""
    L = [0.6] * (W * H)
    rnd = random.Random(seed)

    def put(x, y, v, a=1.0):
        if 0 <= x < W and 0 <= y < H:
            i = y * W + x
            L[i] = L[i] + (v - L[i]) * a

    def rect(x1, y1, x2, y2, v, a=1.0):
        for y in range(max(0, int(y1)), min(H, int(y2))):
            for x in range(max(0, int(x1)), min(W, int(x2))):
                put(x, y, v, a)

    def disc(cx, cy, r, v, a=1.0):
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                if d <= r:
                    put(x, y, v, a * min(1.0, r - d + 0.5))

    def glow(cx, cy, r, v, f):
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, y - cy) / r
                if d < 1:
                    put(x, y, v, f * (1 - d) ** 1.6)

    HZ = PHOTO_HZ
    for y in range(H):                                           # the back wall: glazed tiles, a darker dado
        for x in range(W):
            if y < HZ:
                v = 0.64 - 0.06 * y / HZ
                if y >= 70:
                    v = 0.5
                if (x % 10 == 0 or y % 10 == 0) and y < 70:
                    v -= 0.05
                if y == 70:
                    v = 0.38
            else:                                                # the floor: lino squares in perspective
                t = (y - HZ) / (H - HZ)
                v = 0.4 - 0.1 * t
                u = (x - 97) / (0.35 + t)
                if int(u // 18) % 2 == int((y - HZ) ** 0.8 // 6) % 2:
                    v -= 0.03
            L[y * W + x] = v
    for x, y, v, a in _rig2_scene(W, H, seed):
        put(x, y, v, a)
    for name, bx, by, hp in PHOTO_KEEPERS:                       # the keepers, each with his shadow on the floor
        for x, y, v, a in _person_pixels(name, hp, PHOTO_EYE[0] - bx, by - PHOTO_EYE[1], by - HZ):
            put(bx + x, by + y, v, a)
    return L


def photo_parts(wall, spec, then):
    """The photograph on its wall, at twice the size: (base, over) as Img, base the wall (`wall`, a Wall painted with
    the wall's own look) at twice the size with the frame, its mount, the print and the caption on it; over (RGBA)
    what lies over the animal (the catch pole's end and its noose; THEN the glass's glint; NOW the glass cracked and
    dusty), drawn in the same textures.txt entry over the sprite (gfx_dogs.make)."""
    W2, H2 = 2 * wall.w, 2 * wall.H
    base = Img(W2, H2)
    for y in range(H2):
        for x in range(W2):
            base.px[y * W2 + x] = list(wall.im.px[(y // 2) * wall.w + x // 2])
    over = Img(W2, H2, (0, 0, 0, 0))
    fw, fh = PHOTO_FRAME
    fx, fy = (W2 - fw) // 2, 2 * (wall.z0 - PHOTO_TOP)
    rnd = random.Random(2330 + then)
    dark, light = (DARK_P, LIGHT_P) if then else FADE_P

    def bl(im, x, y, c, a):
        if 0 <= x < im.w and 0 <= y < im.h and a > 0:
            p = im.px[y * im.w + x]
            pa = p[3] / 255
            na = a + pa * (1 - a)
            for i in range(3):
                p[i] = int(round((c[i] * a + p[i] * pa * (1 - a)) / na))
            p[3] = int(round(na * 255))

    for y in range(fy + 3, fy + fh + 7):                         # its shadow on the wall
        for x in range(fx + 3, fx + fw + 7):
            bl(base, x, y, (20, 18, 16), 0.32)
    nx, ny = fx + fw // 2, fy - 34                               # the wire to its nail
    for k in range(2):
        ex = fx + 20 if k == 0 else fx + fw - 21
        n = 60
        for i in range(n + 1):
            x, y = int(ex + (nx - ex) * i / n), int(fy + 6 + (ny - fy - 6) * i / n)
            bl(base, x, y, (70, 66, 60) if then else (96, 80, 62), 0.9)
    base.disc(nx, ny, 2.5, (40, 38, 36))
    base.disc(nx - 0.6, ny - 0.6, 1, (150, 146, 140))
    frame = (24, 22, 22) if then else (70, 66, 62)               # black lacquered wood; NOW dull and chipped
    for y in range(fy, fy + fh):
        for x in range(fx, fx + fw):
            e = min(x - fx, y - fy, fx + fw - 1 - x, fy + fh - 1 - y)
            if e < 10:
                c = frame
                if e in (0, 9):
                    c = shade(frame, 0.6)
                elif e in (2, 3) and (x - fx < 10 or y - fy < 10):
                    c = shade(frame, 2.6 if then else 1.5)      # the lit bevel, top and left
                if not then and h32(x // 2, y // 2, 2331) < 0.03:
                    c = (132, 112, 86)                           # a chip to the bare wood
                base.px[y * W2 + x] = list(c) + [255]
    mount = (228, 222, 204) if then else (198, 182, 146)         # the mount; NOW yellowed, foxed
    for y in range(fy + 10, fy + fh - 10):
        for x in range(fx + 10, fx + fw - 10):
            c = mix(mount, (200, 192, 170), 0.15 * h32(x // 3, y // 3, 2332))
            if not then and vn(x, y, 2333, 12) < 0.18:
                c = mix(c, (150, 120, 80), 0.35)
            base.px[y * W2 + x] = list(c) + [255]
    px0, py0, pw, ph = PHOTO_PRINT
    px0, py0 = fx + px0, fy + py0
    m = PHOTO_SCENE
    sw, shh = pw - 2 * m, ph - 2 * m
    L = _lum_scene(sw, shh, 2334)
    paper = (236, 228, 202) if then else (212, 196, 156)
    for y in range(ph):
        for x in range(pw):
            base.px[(py0 + y) * W2 + px0 + x] = list(paper) + [255]
    for y in range(shh):
        for x in range(sw):
            v = L[y * sw + x]
            v = v * v * (3 - 2 * v) * 0.55 + v * 0.45                # an old print's contrast
            u, t = (x + 0.5) / sw - 0.5, (y + 0.5) / shh - 0.5
            v *= 1 - 0.5 * (u * u + t * t) ** 1.2                   # the corners darker
            v = 0.06 + 0.9 * v + rnd.uniform(-0.035, 0.035)
            if not then:
                v = 0.25 + 0.6 * v
            c = mix(dark, light, min(1.0, max(0.0, v)))
            if not then and vn(x, y, 2335, 9) < 0.12:
                c = mix(c, (168, 130, 84), 0.4)                      # foxing
            base.px[(py0 + m + y) * W2 + px0 + m + x] = list(c) + [255]
    for y in range(py0 + ph, py0 + ph + 2):                      # the print's shadow on the mount
        for x in range(px0 + 1, px0 + pw + 1):
            bl(base, x, y, (60, 54, 44), 0.35)
    ink = (40, 34, 28) if then else (92, 80, 64)                 # the caption, typed on the mount under the print
    z = py0 + ph + 8
    for s in PHOTO_CAPTION:
        stop = s.endswith(".")                                   # the full stop set close (the face spaces it)
        s = s.rstrip(".")
        tw = len(s) * 12 - 2 + (4 if stop else 0)
        tmp = Img(tw + 2, 10, (0, 0, 0, 0))
        text(tmp, s, 0, 0, (255, 255, 255), 2)
        if stop:
            tmp.rect(tw - 2, 8, tw, 10, (255, 255, 255))
        for yy in range(10):
            for xx in range(tw + 2):
                if tmp.px[yy * tmp.w + xx][3]:
                    base.px[(z + yy) * W2 + fx + (fw - tw) // 2 + xx] = list(ink) + [255]
        z += 14
    # over the animal: the pole from the keeper's hands to the noose round its neck
    sx, sy = px0 + m, py0 + m
    name, bx, by, hp = PHOTO_KEEPERS[1]                          # (its butt and his hands on it: _person_pixels)
    hx, hy = _person_at(name, *globals()[name]["pole"][1], hp, PHOTO_EYE[0] - bx, by - PHOTO_EYE[1])
    hx, hy = bx + hx, by + hy - 0.5
    nxk, nyk = PHOTO_SPRITE[1] + 14, PHOTO_SPRITE[2] + 16
    n = 120
    for i in range(n + 1):
        x = hx + (nxk - hx) * i / n
        y = hy + (nyk - hy) * i / n
        for dy, v in ((0, 0.2), (1, 0.04)):
            over.px[(sy + int(y) + dy) * W2 + sx + int(x)] = list(mix(dark, light, v)) + [255]
    for k in range(40):                                          # the noose
        a = 2 * math.pi * k / 40
        x, y = nxk + 5 * math.cos(a), nyk + 3 + 6 * math.sin(a)
        over.px[(sy + int(y)) * W2 + sx + int(x)] = list(shade(dark, 1.8)) + [255]
    hx, hy, hr = PHOTO_HATCH                                     # the hatch's glare, over the animal's back
    veil = mix(dark, light, 0.95)
    for y in range(hy - hr, hy + hr):
        for x in range(hx - hr, hx + hr):
            d = math.hypot(x - hx, y - hy) / hr
            if d < 1 and 0 <= x < sw and 0 <= y < shh:
                bl(over, sx + x, sy + y, veil, 0.42 * (1 - d) ** 1.3)
    if then:                                                     # the glass: a glint across the corner
        for i in range(70):
            for k in range(6):
                bl(over, px0 + 120 + i // 2 + k - i // 2 + i, py0 + i, (255, 255, 250), 0.1 if k < 4 else 0.05)
    else:                                                        # dust on the glass, and the glass cracked
        for y in range(fy + 10, fy + fh - 10):
            for x in range(fx + 10, fx + fw - 10):
                bl(over, x, y, (176, 168, 150), 0.12 + 0.08 * vn(x, y, 2336, 16))
        cxk, cyk = px0 + pw * 0.62, py0 + ph * 0.35
        for k in range(6):                                       # a star from a blow, its rays to the frame
            a = rnd.uniform(0, 2 * math.pi)
            x, y = cxk, cyk
            for i in range(rnd.randint(40, 140)):
                a += rnd.uniform(-0.12, 0.12)
                x += math.cos(a)
                y += math.sin(a)
                if not (fx + 10 <= x < fx + fw - 10 and fy + 10 <= y < fy + fh - 10):
                    break
                over.px[int(y) * W2 + int(x)] = [228, 226, 216, 255]
                bl(over, int(x) + 1, int(y) + 1, (30, 28, 26), 0.5)
    return base, over, (sx, sy)


PICTURES = {"shelter": p_shelter, "section": p_section, "house": p_house, "plan": p_plan, "gate": p_gate, "hatch": p_hatch,
            "lever": p_lever, "rules": p_rules, "weigh": p_weigh, "glass": p_glass, "keepers": p_keepers,
            "board": p_board, "card": p_card, "bones": p_bones, "skulls": p_skulls, "bigbones": p_bigbones,
            "counter": p_counter, "cabinet": p_cabinet, "days": p_days, "intake": p_intake}


# === sprites ======================================================================================================
def s_bowl(then):
    """An enamel dog bowl, white with a dark blue-black rim (THEN with biscuits in it); NOW chipped and rusted."""
    im = sprite_img(24, 12)
    rim = (30, 36, 54)
    white = (240, 240, 234) if then else (214, 208, 190)
    for y in range(4, 11):
        half = 11 - (y - 4) // 2
        for x in range(12 - half, 12 + half):
            c = shade(white, 0.86 + 0.18 * (1 - abs(x - 12) / half))
            if not then and h32(x, y, 501) < 0.22:
                c = mix((60, 40, 30), RUST, h32(x, y, 502))
            im.set(x, y, c)
    im.rect(0, 3, 24, 5, rim if then else (70, 66, 70))
    im.rect(6, 10, 18, 12, rim)
    if then:
        for x in range(3, 21):                                      # a heap of biscuit
            top = 3 - int(2.6 * math.sin((x - 3) / 18 * math.pi))
            for y in range(top, 4):
                im.set(x, y, jt((150, 104, 60), x, y, 503, 0.18))
    else:
        for x, y in ((5, 6), (15, 8), (9, 4), (19, 5)):
            im.set(x, y, (30, 26, 24))
            im.set(x + 1, y, (30, 26, 24))
    return im, (12, 12)


def s_bucket(then):
    """A wooden pail with two black iron hoops and a yard brush leant on it; NOW grey, a hoop slipped, the brush
    worn to its stock."""
    im = sprite_img(34, 36)
    wood = OAK if then else (128, 118, 102)
    for y in range(14, 36):
        half = 10 - (y - 14) // 7
        for x in range(13 - half, 13 + half):
            k = (x - 13 + half) // 3
            c = shade(wood, 0.82 + 0.2 * (k % 2) + 0.12 * (1 - abs(x - 13) / half))
            im.set(x, y, c)
    for yh in ((17, 18), (31, 32) if then else (33, 34)):
        y = yh[0]
        half = 10 - (y - 14) // 7
        im.rect(13 - half, yh[0], 13 + half, yh[1] + 1, IRON if then else RUST)
    im.rect(3, 13, 23, 15, shade(wood, 1.2))
    if not then:
        im.rect(15, 16, 18, 30, (20, 18, 16))                          # a stave gone
    for x in range(4, 23):                                            # the rope handle
        y = 13 - int(9 * math.sin((x - 4) / 18 * math.pi))
        im.set(x, y, (180, 160, 120) if then else (110, 100, 84))
    # the yard brush, leant on it: its handle, its stock, its bristles
    h = (176, 140, 96) if then else (112, 100, 86)
    for i in range(30):
        x, y = 30 - i * 0.13, 2 + i
        im.set(int(x), int(y), h)
        im.set(int(x) + 1, int(y), shade(h, 0.8))
    im.rect(22, 30, 34, 33, (110, 84, 56) if then else (92, 80, 66))
    for x in range(22, 34):
        if x % 2 == 0 or then:
            im.rect(x, 33, x + 1, 36 if then else 35, (36, 30, 24) if then else (70, 64, 54))
    return im, (14, 36)


def s_store(then):
    """THEN: a straw bale and two sacks of feed; NOW: their rotted heap, a torn sack, black straw."""
    im = sprite_img(48, 40)
    if then:
        for y in range(14, 40):                                        # the bale
            for x in range(1, 30):
                c = jt(STRAW, x // 2, y, 511, 0.12)
                if (x + y * 3) % 7 == 0:
                    c = shade(c, 0.8)
                if y == 14 or x in (1, 29):
                    c = shade(c, 0.85)
                im.set(x, y, c)
        for x in (8, 22):                                              # the twine
            im.rect(x, 14, x + 1, 40, (120, 90, 50))
        for k, (cx, top) in enumerate(((30, 12), (40, 18))):            # the sacks
            hess = (186, 158, 108) if k == 0 else (172, 146, 98)
            for y in range(top, 40):
                half = 7 + min(3, (y - top) // 3)
                if y > 36:
                    half -= (y - 36)
                for x in range(cx - half, cx + half):
                    c = jt(hess, x, y, 512 + k, 0.06)
                    if (x + y) % 3 == 0:
                        c = shade(c, 0.92)
                    im.set(x, y, c)
            im.rect(cx - 2, top - 4, cx + 2, top, shade(hess, 0.8))   # the tied neck
            im.rect(cx - 3, top, cx + 3, top + 1, (90, 70, 44))
            im.rect(cx - 5, top + 10, cx + 5, top + 12, (60, 70, 92))   # a blue band woven in
    else:
        for y in range(16, 40):                                        # the heap
            half = int(22 * math.sqrt(max(0, 1 - ((40 - y) / 24) ** 2)))
            for x in range(24 - half, 24 + half):
                c = jt((76, 66, 50), x // 2, y // 2, 521, 0.18)
                if h32(x, y, 522) < 0.2:
                    c = (40, 34, 28)
                im.set(x, y, c)
        for y in range(22, 40):                                        # a torn sack slumped on it
            for x in range(26, 44):
                if (x - 35) ** 2 / 81 + (y - 32) ** 2 / 64 < 1 and h32(x // 2, y // 2, 523) > 0.18:
                    im.set(x, y, jt((134, 120, 94), x, y, 524, 0.08))
        _r = random.Random(525)
        for _ in range(40):
            x0, y0, a = _r.uniform(4, 44), _r.uniform(20, 38), _r.uniform(0, math.pi)
            for i in range(_r.randint(4, 10)):
                x, y = int(x0 + math.cos(a) * i / 2), int(y0 + math.sin(a) * i / 2)
                if 0 <= x < 48 and 16 <= y < 40:
                    im.set(x, y, (58, 52, 40) if i % 2 else (90, 80, 58))
    return im, (24, 40)


SPRITES = {"bowl": s_bowl, "bucket": s_bucket, "store": s_store}
