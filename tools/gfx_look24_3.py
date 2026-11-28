"""MAP24's look 3, "The Exposure Station" (weather: rain, frost, sun and salt on a timetable): art only, the slots
of tools/gfx_look24.py (read its docstring first; tools/gfx_look24_1.py is the model this follows).

Cream vitreous enamel, aluminium, warm cork, dark rubber, white; orange the one accent (heat lamps, stripes, marks).
Clean and rounded, a little like a ship or a cold store.
BEFORE (an exposure field in the courtyard): the neighbours white-rendered and rain-streaked with steel windows and
louvred vents; the old building grey roughcast with dressed-stone surrounds to small windows; the piers
white-painted concrete with black tarred feet and lead caps, the brass pier with a brass cap and bands; the dig
lined with precast concrete units with lifting holes; ground of dull yellow-olive mown turf.
THEN (the climate chamber): cream enamel panels with aluminium cover strips and portholes over black rubber
(lobby), quilted aluminium insulation under a spray bar and a bank of orange heat lamps (the test room), cream
panels over a rubber dado with an orange line and aluminium duct risers (the hall), ribbed aluminium sheet (the
bays), a white cold-store plate with heavy rivets and frost (the strongroom from the hall), cork banded with
aluminium (inside), galvanised sectional tank plates (the pump bay), pegboard of spares (the store); cork tile,
studded rubber, grating, duckboards. Lettering: white enamel plates, black capitals, an orange stripe.
NOW: panels fallen to the studs and the glass wool, enamel chipped to the iron with rust round the chips, cork
lifted, the aluminium gone dull and white with oxide, grey-brown mould; drawn light, to read at light 120.
"""
import math
import random

from gfx_look24 import (BEFORE, FRAME_WORD, NOW, THEN, Img, draw_plan, flat, h32, mix, rust_run, shade,
                        sprite_img, text_width, write_lines)
from gfx import text

# --- the palette ------------------------------------------------------------------------------------------------
CREAM = (234, 226, 198)          # vitreous enamel
CREAM_N = (226, 218, 192)        # the same forty years on (dulled, a little lighter than true)
ALU = (198, 202, 206)
ALU_D = (146, 152, 158)
ALU_L = (232, 236, 238)
ALU_N = (178, 178, 172)          # aluminium gone dull with oxide
CORK = (170, 122, 78)
RUBBER = (48, 48, 50)
RUBBER_N = (104, 100, 94)        # rubber gone grey and dusty
WHITE = (242, 242, 238)
ORANGE = (232, 116, 32)
ORANGE_N = (184, 124, 80)
BLACK = (28, 28, 30)
IRON = (84, 76, 68)              # enamel's iron under a chip
RUST = (146, 86, 44)
RUST_L = (178, 114, 60)
GALV = (172, 178, 176)
WOOL = (216, 190, 126)           # glass wool
STUD = (150, 140, 124)
MOULD = (118, 106, 88)           # grey-brown bloom
FROST = (232, 238, 240)
LEAD = (120, 124, 128)
BRASS = (200, 162, 72)
TAR = (32, 30, 28)
CONC = (178, 176, 168)
RENDER = (232, 230, 222)
GLASS = (88, 96, 98)
DUST = (190, 182, 164)


def jt(c, x, z, s, a):
    return shade(c, 1 + (h32(x, z, s) - 0.5) * 2 * a)


# --- noise that wraps along a wall (period P) or a flat (64) -------------------------------------------------------
def wnoise(x, z, seed, sx, sz, P):
    """Smooth value noise 0..1, cells about sx by sz, wrapping every P along x (no seam where a wall repeats)."""
    nx = max(1, int(round(P / sx)))
    gx, gz = x * nx / P, z / sz
    ix, iz = int(math.floor(gx)), int(math.floor(gz))
    fx, fz = gx - ix, gz - iz
    fx, fz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
    a = h32(ix % nx, iz, seed) * (1 - fx) + h32((ix + 1) % nx, iz, seed) * fx
    b = h32(ix % nx, iz + 1, seed) * (1 - fx) + h32((ix + 1) % nx, iz + 1, seed) * fx
    return a * (1 - fz) + b * fz


def fnoise(x, y, seed, cell):
    """Smooth noise that tiles over a 64 flat."""
    n = max(1, 64 // cell)
    gx, gy = x * n / 64, y * n / 64
    ix, iy = int(gx), int(gy)
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    g = lambda i, j: h32(i % n, j % n, seed)
    a = g(ix, iy) * (1 - fx) + g(ix + 1, iy) * fx
    b = g(ix, iy + 1) * (1 - fx) + g(ix + 1, iy + 1) * fx
    return a * (1 - fy) + b * fy


_Q = ((0.05, 0.777), (0.1, 0.726), (0.15, 0.686), (0.2, 0.653), (0.3, 0.596), (0.5, 0.497))   # the quantiles


def _cut(a):
    for (a1, t1), (a2, t2) in zip(_Q, _Q[1:]):
        if a <= a2:
            return t1 + (t2 - t1) * (max(a, a1) - a1) / (a2 - a1)
    return _Q[-1][1]


def patch(x, z, seed, P, sx=24, sz=20):
    """Two octaves of wrapping noise: the shape of a patch of damage (big, ragged), 0..1."""
    return 0.75 * wnoise(x, z, seed, sx, sz, P) + 0.25 * wnoise(x, z, seed + 1, max(4, sx / 4), max(3, sz / 4), P)


def chipped(c, x, z, seed, P, amount=0.12, sx=14, sz=12):
    """Enamel chipped to the iron in patches, rust round each chip (NOW)."""
    v = patch(x, z, seed, P, sx, sz)
    zone = wnoise(x, z, seed + 7, 56, 44, P)                   # chips gather in a few places, not everywhere
    t = _cut(amount) + (0.5 - zone) * 0.45
    if v > t + 0.02:
        return jt(IRON, x, z, seed + 2, 0.08) if h32(x // 2, z // 2, seed + 3) < 0.7 else jt(RUST, x, z, seed, 0.1)
    if v > t:
        return mix(RUST_L, RUST, h32(x, z, seed + 4))          # the rust ring round the chip
    if v > t - 0.015:
        return mix(c, RUST_L, 0.35)
    return c


def bloom(c, x, z, seed, P, low=60, a=0.45):
    """Grey-brown mould in a bloom from the floor up, ragged at its top (NOW)."""
    if z >= low:
        return c
    v = wnoise(x, z, seed, 20, 14, P)
    f = (1 - max(z, 0) / low) * (0.4 + 0.8 * v)
    if f > 0.35:
        return mix(c, MOULD, min(a, (f - 0.35) * 1.3))
    return c


def streaks(c, x, z, seed, top, col=(150, 136, 110), a=0.22, every=0.16):
    """Water streaks down from a ledge at `top`, short and pale."""
    if z > top:
        return c
    if h32(x // 2, 0, seed) < every:
        ln = 20 + 70 * h32(x // 2, 1, seed)
        d = top - z
        if d < ln:
            return mix(c, col, a * (1 - d / ln))
    return c


# --- enamel panels with aluminium cover strips -----------------------------------------------------------------------
def panel(x, z, lo, hi, base, P, seed, wd=64, strip=ALU, time=THEN, rnd=4):
    """A rounded enamel panel between lo and hi (column seams every wd), its aluminium cover strips; None outside."""
    if not (lo < z <= hi):
        return None
    u, v, h = x % wd, z - lo - 1, hi - lo
    if u <= 1 or u == wd - 1 or v <= 1 or v == h - 1:          # the cover strip (3 wide on the seam)
        k = (u + 1) % wd if (u <= 1 or u == wd - 1) else (v + 1) % h
        c = shade(strip, 1.12 if k == 1 else 0.86 if k == 2 else 1.0)
        if (u <= 1 or u == wd - 1) and z % 16 == 8:
            c = shade(strip, 0.6)                              # a screw in the strip
        return c
    uu, vv = u - 2, v - 2
    W, Hh = wd - 3, h - 3
    for cu, cv in ((rnd, rnd), (W - 1 - rnd, rnd), (rnd, Hh - 1 - rnd), (W - 1 - rnd, Hh - 1 - rnd)):
        if (uu < rnd and cu == rnd or uu > W - 1 - rnd and cu != rnd) and \
                (vv < rnd and cv == rnd or vv > Hh - 1 - rnd and cv != rnd):
            if (uu - cu) ** 2 + (vv - cv) ** 2 > rnd * rnd:
                return shade(strip, 0.62)                      # the shadow gap at a rounded corner
    c = jt(base, x // wd, (z - lo) // 8, seed, 0.012)
    f = 1.03 - 0.06 * v / h                                    # the gloss: lighter at the panel's top
    if vv == Hh - 1 or uu == 0:
        f += 0.05
    if vv == 0 or uu == W - 1:
        f -= 0.06
    return shade(c, f)


def panel_off(x, z, seed, P, lo):
    """A panel fallen: glass wool between rusty studs, the strips left (NOW)."""
    u = x % 32
    if u < 5:
        c = jt(STUD, x, z // 4, seed, 0.05)
        if u in (0, 4):
            c = shade(c, 0.75)
        if u == 2 and z % 24 < 4:
            c = (70, 62, 54)                                   # the stud's punched hole
        f = 0.25 + 0.45 * wnoise(x, z, seed + 1, 8, 16, P)
        return mix(c, RUST, f)
    n = h32(x, z, seed + 2)
    c = jt(WOOL, x // 2, z // 3, seed + 3, 0.12)
    c = shade(c, 0.86 + 0.24 * wnoise(x, z, seed + 4, 6, 5, P) + (0.06 if n < 0.2 else 0))
    if z - lo < 18:
        c = mix(c, MOULD, 0.35 * (1 - (z - lo) / 18))
    return c


def aged(c, x, z, seed, P, low=60, top=None):
    """NOW: dull and dust, a mould bloom at the foot, water streaks from a ledge."""
    c = mix(c, DUST, 0.18)
    c = bloom(c, x, z, seed, P, low)
    if top is not None:
        c = streaks(c, x, z, seed + 5, top)
    return c


def rubber_skirting(x, z, top, time, seed):
    c = jt(RUBBER if time != NOW else RUBBER_N, x, z, seed, 0.04)
    if z == top:
        c = shade(c, 1.5)                                      # its rounded top
    elif z == top - 1:
        c = shade(c, 1.2)
    return c


def enamel_rows(x, z, time, seed, P, rows, gone=0.14, chip=0.07):
    """Cream enamel panels in the courses `rows` (heights of the seams); NOW panels off, chips, mould."""
    for lo, hi in zip(rows, rows[1:]):
        if lo < z <= hi:
            if time == NOW and h32(x // 64, lo, seed + 11) < gone:
                if x % 64 <= 1 or x % 64 == 63:
                    return shade(ALU_N, 0.9)
                return panel_off(x, z, seed, P, lo)
            c = panel(x, z, lo, hi, CREAM if time != NOW else CREAM_N, P, seed,
                      strip=ALU if time != NOW else ALU_N)
            if time == NOW:
                c = chipped(c, x, z, seed + 3, P, chip)
            return c
    return None


def porthole(w, cx, cz, time, seed, r=12):
    """A dark round porthole with an aluminium ring and its bolts."""
    ring = ALU if time != NOW else ALU_N
    w.ring(cx, cz, r - 0.5, r + 4, ring)
    w.ring(cx, cz, r + 3, r + 4.2, shade(ring, 0.65))
    w.ring(cx, cz, r - 0.5, r + 0.6, shade(ring, 0.7))
    glass = (54, 60, 62) if time != NOW else (44, 42, 40)
    w.disc(cx, cz, r - 0.4, glass)
    if time != NOW:
        for k in range(r):
            w.at(cx - r // 2 + k // 2, cz + r // 2 - k // 2, (120, 126, 128))      # a gleam across the glass
        w.disc(cx + r * 0.35, cz - r * 0.35, 2.5, (72, 78, 80))
    else:
        r0 = random.Random(seed)
        for _ in range(3):                                      # cracks across what glass is left
            a = r0.uniform(0, 2 * math.pi)
            w.line(cx, cz, cx + (r - 1) * math.cos(a), cz + (r - 1) * math.sin(a), (150, 146, 136))
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        bx, bz = cx + (r + 2) * math.cos(a), cz + (r + 2) * math.sin(a)
        w.at(int(bx), int(bz), shade(ring, 0.55))
        if time == NOW:
            rust_run(w, int(bx), int(bz) - 1, 5 + 6 * h32(k, seed, 3), RUST, 0.55, 1)


def at_x(w, X):
    """The columns of w that stand at x = X (mod the period)."""
    return [c for c in range(w.w) if (w.shift + c) % w.period == X % w.period]


# === the site (BEFORE) ==========================================================================================
def neighbours(w, time):
    """The Institute's buildings round the courtyard: white render, rain-streaked under the sills and the coping,
    two bands of steel windows, a louvred vent low down."""
    P = w.period

    def fn(x, z):
        if z > 246:
            c = shade(ALU, 0.95 if z > 248 else 0.7)            # the coping's flashing and its shadow
            return c
        for lo, hi in ((44, 104), (148, 208)):
            xx = x % 64
            if 10 <= xx < 54 and lo - 4 < z <= lo:
                return jt((206, 204, 196), x, z, 22, 0.02) if z < lo else (226, 224, 216)   # the sill
            if 14 <= xx < 50 and lo < z <= hi:
                if xx in (14, 15, 48, 49) or xx == 31 or z in (lo + 1, lo + 2, hi, hi - 1) or z == lo + 36:
                    return (64, 66, 68)                          # the steel frames
                g = mix((96, 100, 100), (176, 180, 178), max(0.0, min(1.0, (z - lo) / (hi - lo) - 0.2 * (xx % 17) / 17)))
                return g if h32(xx // 17, (z - lo) // 36, 24) < 0.75 else shade(g, 0.78)
        if 26 <= x % 64 < 38 and 14 < z <= 26:                  # a louvred vent
            k = (z - 15) % 3
            return (60, 62, 62) if k == 0 else shade(ALU, 0.8 if k == 1 else 1.0)
        c = jt(RENDER, x // 2, z // 2, 21, 0.018)
        c = jt(c, x, z, 23, 0.012)
        for lo, hi in ((44, 104), (148, 208), (247, 247)):      # streaks under the sills' ends and the coping
            if z < lo - 3 and z > lo - 70:
                xx = x % 64
                if lo == 247 or xx in (10, 11, 12, 51, 52, 53) or (14 <= xx < 50 and h32(xx // 3, lo, 25) < 0.3):
                    d = (lo - 3 - z) / 67
                    c = mix(c, (168, 166, 156), 0.28 * (1 - d) * (0.4 + 0.6 * h32(x, lo, 26)))
                    break
        if z < 10:
            c = mix(c, (150, 146, 136), 0.5 * (1 - z / 10))     # splash at the foot
        return c
    w.fill(w.z0, w.bot, fn)


def old_building(w, time):
    """The old building: grey roughcast, older and darker; small windows in dressed-stone surrounds; a band
    course; damp at the foot."""
    def fn(x, z):
        xx = x % 64
        if z > 248:
            return jt((150, 148, 140), x, z, 31, 0.03)           # the coping
        if 126 < z <= 132:
            return shade(jt((168, 164, 152), x // 4, 0, 32, 0.03), 1.08 if z == 132 else 0.85 if z == 127 else 1.0)
        for lo, hi in ((52, 100), (164, 212)):
            if 18 <= xx < 46 and lo - 4 < z <= hi + 4:
                if 22 <= xx < 42 and lo < z <= hi:
                    if xx in (22, 41) or z in (lo + 1, hi) or xx == 31 or (z - lo) % 12 == 0:
                        return (196, 192, 180)                   # white glazing bars
                    return mix((44, 46, 46), (98, 100, 98), (z - lo) / (hi - lo) * 0.7)
                c = jt((170, 166, 154), x // 6, z // 8, 33, 0.03)  # the dressed stone surround
                return shade(c, 0.86) if (z - lo + 4) % 8 == 0 else c
        c = jt((136, 134, 126), x, z, 34, 0.1)                   # roughcast: a coarse grain
        if h32(x, z, 35) < 0.08:
            c = (104, 102, 96)
        c = jt(c, x // 8, z // 8, 36, 0.03)
        if z < 30:
            c = mix(c, (96, 90, 80), 0.45 * (1 - z / 30) * (0.6 + 0.4 * h32(x // 3, 0, 37)))
        return c
    w.fill(w.z0, w.bot, fn)


def white_concrete(x, z, seed):
    c = jt((236, 234, 226), x // 6, (z - 1) // 8, seed, 0.015)
    c = jt(c, x, z, seed + 1, 0.012)
    if (z - 1) % 8 == 0:
        c = shade(c, 0.95)                                       # the board marks under the paint
    return c


def pier(w, time, n=None, brass=False):
    """A frame's pier: white-painted concrete, a black tarred foot, a lead cap (brass: a brass cap and bands)."""
    def fn(x, z):
        if z > 244:
            if brass:
                k = z - 244
                return shade(BRASS, 1.25 if k in (11, 12) else 0.78 if k in (1, 2) else 1.0 + 0.04 * (x % 7 == 0))
            k = z - 244
            c = jt(LEAD, x // 3, k, 41, 0.03)
            return shade(c, 0.7 if k <= 2 else 1.18 if k == 12 else 1.0)   # the lead's drip lip and its roll
        if brass and (100 < z <= 112 or 222 < z <= 230):
            k = z % 6
            return shade(BRASS, 1.2 if k == 0 else 0.84 if k == 3 else 1.0)
        if brass and x % 64 in (0, 1, 2, 3):
            return shade(BRASS, 1.12 if x % 64 == 1 else 0.85)
        top = 19 + int(4 * wnoise(x, 0, 43, 12, 1, w.period)) + (1 if h32(x, 1, 44) < 0.3 else 0)
        if z <= top:
            c = jt(TAR, x, z, 45, 0.1)
            return shade(c, 1.7) if z == top else c              # the tar's sheen at its edge
        c = white_concrete(x, z, 42)
        c = streaks(c, x, z, 46, 243, (176, 176, 170), 0.3, 0.2)
        if brass:
            c = streaks(c, x, z, 47, 100, (150, 140, 96), 0.25, 0.25)    # the brass weeps a little
        return c
    w.fill(w.z0, w.bot, fn)
    if n:
        s = str(n)
        for c in at_x(w, 10):
            w.text(s, c, 46, (40, 40, 42), 2)
            w.rect(c - 2, 48, c + text_width(s, 2) + 2, 47, ORANGE)
            w.rect(c - 2, 34, c + text_width(s, 2) + 2, 33, ORANGE)


def brass_pier(w, time):
    pier(w, time, None, brass=True)


def lining(w, time):
    """The dig's and the pit's faces: precast concrete trench linings, 40 high, two lifting holes each, water
    stains from the joints."""
    P = w.period

    def fn(x, z):
        if z > -6:
            return shade(jt((196, 194, 186), x // 4, 0, 51, 0.02), 0.8 if z == -5 else 1.0)   # the coping
        u, k = x % 64, (z + 200) % 40
        if u in (0, 63) or k in (0, 39):
            return (96, 94, 88)                                  # the joints
        c = jt(CONC, x // 3, z // 3, 52, 0.035)
        c = jt(c, x, z, 53, 0.02)
        for hx in (16, 47):
            d = math.hypot(u - hx, k - 22)
            if d < 2.6:
                return (40, 38, 36)                              # a lifting hole
            if d < 4:
                c = shade(c, 0.86 if (k - 22) > 0 else 1.08)
            if abs(u - hx) < 2 and k < 20 and h32(x, (z + 200) // 40, 54) < 0.8:
                c = mix(c, (120, 112, 96), 0.35 * (1 - k / 20))   # a stain run from the hole
        if u in (1, 2, 61, 62):
            c = mix(c, (124, 116, 100), 0.35)                    # wet at the joints
        f = max(0.0, (-60 - z) / 100)
        c = mix(c, (118, 112, 98), 0.45 * f * (0.6 + 0.4 * wnoise(x, z, 55, 16, 12, P)))
        return c
    w.fill(w.z0, w.bot, fn)


# === the lobby and the test room ===============================================================================
LOBBY_ROWS = (12, 78, 142, 206, 242)


def lobby_wall(w, time):
    """Cream enamel panels with aluminium strips and rounded corners over a black rubber skirting, a porthole in
    one panel of each 128, an aluminium coving at the top."""
    seed = 61 if time == THEN else 62
    P = w.period

    def fn(x, z):
        if z <= 12:
            return rubber_skirting(x, z, 12, time, seed)
        if z > 242:
            k = z - 242
            c = shade(ALU if time != NOW else ALU_N, 1.15 if k == 12 else 0.8 if k in (1, 6) else 1.0 - 0.01 * k)
            return mix(c, MOULD, 0.25 * wnoise(x, z, seed, 16, 8, P)) if time == NOW else c
        c = enamel_rows(x, z, time, seed, P, LOBBY_ROWS)
        if time == NOW:
            c = aged(c, x, z, seed + 7, P, 50, 242)
        return c
    w.fill(w.z0, w.bot, fn)
    for c in at_x(w, 96):
        if time != NOW or h32(1, 142, seed + 11) >= 0.14:       # (no porthole in a panel fallen)
            porthole(w, c, 174, time, seed)


def heat_lamp(x, z, time, seed):
    """The bank of heat lamps, 200..230, one every 32: a reflector dome, the lamp glowing orange (NOW dead)."""
    u = x % 32
    if 226 < z <= 230:
        return shade(ALU_D if time != NOW else (120, 116, 108), 1.1 if z == 230 else 0.9)    # the rail
    d = math.hypot(u - 15.5, (z - 211) * 1.1)
    if d < 12:
        if d < 7:
            if time == NOW:
                return (64, 58, 52) if h32(x, z, seed) < 0.7 else (150, 146, 136)          # broken, dark
            g = max(0.0, 1 - d / 7)
            return mix(ORANGE, (255, 222, 150), g * g)
        if d < 8:
            return (60, 56, 52)
        c = shade(ALU if time != NOW else ALU_N, 0.75 + 0.45 * (1 - (d - 8) / 4) * (1 if z > 211 else 0.7))
        if time == THEN and z < 211:
            c = mix(c, ORANGE, 0.25)                                  # the glow in the reflector
        return c
    if 214 < z <= 226 and 13 <= u < 19:
        return shade(ALU_D, 0.9)                                     # the lamp's stem
    return None


def spray_bar(x, z, time, seed):
    """A spray bar near the top (236..242): a pipe with a nozzle every 16, brackets every 64."""
    if 236 < z <= 242:
        k = z - 237
        c = shade(GALV if time != NOW else (176, 170, 156), 0.7 + 0.12 * min(k, 5 - k) + (0.2 if k == 4 else 0))
        if x % 64 in (30, 31, 32, 33):
            c = shade(c, 0.8)
        if time == NOW and h32(x // 3, 0, seed) < 0.3:
            c = mix(c, RUST, 0.5)
        return c
    if 231 < z <= 236 and x % 16 in (7, 8):
        return (90, 92, 94) if z > 232 else (60, 60, 60)             # a nozzle
    if 242 < z and x % 64 in (31, 32):
        return shade(ALU_D, 0.9)                                     # a bracket up to the ceiling
    return None


def quilt(x, z, time, seed, P, lo=12):
    """Quilted aluminium insulation: padded pillows 16 by 12 in courses, a button at each corner."""
    v = z - lo - 1
    row = v // 12
    u = (x + (8 if row % 2 else 0)) % 16
    k = v % 12
    a, b = u / 15.0, k / 11.0
    pil = math.sin(math.pi * a) * math.sin(math.pi * b)
    f = 0.8 + 0.3 * pil + 0.08 * (b - 0.5) - 0.05 * (a - 0.5)        # lit from above
    c = shade(jt(ALU if time != NOW else ALU_N, x // 16, row, seed, 0.02), f)
    if (u in (0, 15) and k in (0, 11)) or (u in (0, 1, 15) and k in (0, 11)):
        c = (104, 106, 108) if time != NOW else (122, 116, 106)        # the button
    return c


def test_wall(w, time):
    """The climate chamber: quilted aluminium insulation over a rubber skirting, a spray bar near the top and a
    bank of orange heat lamps under it. NOW the quilting torn to the wool, the lamps dead, lime down from the
    nozzles."""
    seed = 71
    P = w.period

    def fn(x, z):
        if z <= 12:
            return rubber_skirting(x, z, 12, time, seed)
        s = spray_bar(x, z, time, seed)
        if s is not None:
            return s
        if z > 196:
            h = heat_lamp(x, z, time, seed)
            if h is not None:
                return h
            c = jt((216, 214, 204) if time != NOW else (186, 180, 164), x, z // 4, seed, 0.02)   # the head panel
            if z in (197, 198):
                c = shade(ALU, 0.8)
            return c
        if z in (13, 14, 195, 196) or (x % 64 in (0, 63) and z < 196):
            c = shade(ALU_D if time != NOW else (140, 136, 126), 1.15 if z in (14, 196) else 0.9)   # the frames
        else:
            c = quilt(x, z, time, seed, P)
        if time == NOW:
            v = patch(x, z, seed + 3, P, 26, 22)
            if v > _cut(0.14):
                c = panel_off(x, z, seed + 4, P, 12)               # torn open to the wool
            elif v > _cut(0.14) - 0.015:
                c = (96, 92, 84)
            c = aged(c, x, z, seed + 5, P, 60)
            if x % 16 in (7, 8, 9) and z > 150 and h32(x // 16, 0, seed + 6) < 0.6:
                c = mix(c, (236, 232, 220), 0.4 * (z - 150) / 46)  # lime down from a nozzle
        return c
    w.fill(w.z0, w.bot, fn)


# === the hall and its bays =====================================================================================
HALL_ROWS = (51, 115, 179, 243)
DUCT = (100, 127)                    # the duct riser in a hall piece: world x mod 256 (look 1's stanchion: 100..112)


def hall_dado(x, z, time, seed, P, top=48):
    """A dark rubber dado (ribbed) to `top`, a thin orange line over it."""
    if z <= top:
        c = jt(RUBBER if time != NOW else RUBBER_N, x // 2, z, seed, 0.03)
        if z % 6 == 0:
            c = shade(c, 1.35)                                   # its ribs
        elif z % 6 == 5:
            c = shade(c, 0.8)
        if z <= 3:
            c = shade(c, 0.7)
        if time == NOW:
            c = bloom(c, x, z, seed, P, 40, 0.4)
            if wnoise(x, z, seed + 1, 18, 10, P) > 0.74:
                c = shade(c, 0.78)                               # rubber perished, cracked
        return c
    if z <= top + 3:
        if z == top + 3:
            return shade(ALU if time != NOW else ALU_N, 1.05)
        return ORANGE if time != NOW else ORANGE_N
    return None


def hall_wall(w, time, n=None, post=True, dir=1):
    """Cream enamel panels over a ribbed rubber dado with an orange line; an aluminium duct riser with a louvred
    grille every 256 (world x 100..127 mod 256: where look 1 has its stanchion), its number on an orange disc."""
    seed = 81
    P = w.period

    def X(x):
        return x if dir > 0 else (-x - 1) % P

    def duct(x, z):
        k = X(x) - DUCT[0]
        wd = DUCT[1] - DUCT[0]
        al = ALU if time != NOW else ALU_N
        if k in (0, wd - 1):
            return shade(al, 0.62)
        if k in (1, wd - 2):
            return shade(al, 1.15 if k == 1 else 0.82)
        if 130 < z <= 214:                                       # the louvred grille
            if z in (131, 132, 213, 214) or k in (2, 3, wd - 4, wd - 3):
                return shade(al, 0.9)
            q = (z - 133) % 5
            if time == NOW and 4 <= k < 14 and h32(0, (z - 133) // 5, seed + 9) < 0.25:
                return (52, 48, 44)                              # a slat gone
            return (40, 40, 42) if q == 0 else shade(al, 1.2 if q == 1 else 1.0 - 0.06 * q)
        c = jt(al, k // 4, z // 64, seed, 0.02)
        if z % 64 == 0:
            c = shade(c, 0.7)                                    # the duct's joints
        if (z % 64 in (4, 60)) and k in (4, wd - 5):
            c = shade(al, 0.55)                                  # screws
        if time == NOW:
            c = mix(c, DUST, 0.15)
            c = bloom(c, x, z, seed + 3, P, 40, 0.35)
            if 0 < 130 - z < 30 and h32(k // 2, 0, seed + 4) < 0.3:
                c = mix(c, (150, 132, 104), 0.3)                 # a run under the grille
        return c

    def fn(x, z):
        if post and n is not None and DUCT[0] <= X(x) < DUCT[1]:
            return duct(x, z)
        d = hall_dado(x, z, time, seed, P)
        if d is not None:
            return d
        if z > 243:
            k = z - 243
            c = shade(ALU if time != NOW else ALU_N, 1.15 if k == 13 else 0.78 if k in (1, 7) else 1.0)
            return c
        c = enamel_rows(x, z, time, seed, P, HALL_ROWS, gone=0.12, chip=0.07)
        if time == NOW:
            c = aged(c, x, z, seed + 7, P, 80, 243)
        return c
    w.fill(w.z0, w.bot, fn)
    if post and n is not None:
        for c in range(w.w):
            if X((w.shift + c) % P) == DUCT[0] + 13:
                num = str(n - 2)
                col = ORANGE if time != NOW else ORANGE_N
                w.disc(c + 0.5, 108, 7.5, col)
                w.ring(c + 0.5, 108, 7.2, 8.2, shade(col, 0.7))
                w.centre(num, c + 1, 110, BLACK, 1)


def ribbed(x, z, time, seed, P, F):
    """Ribbed aluminium sheet: a rib every 8."""
    u = x % 8
    al = ALU if time != NOW else ALU_N
    f = 0.82 + 0.3 * (0.5 + 0.5 * math.cos((u - 2) / 8 * 2 * math.pi))
    c = shade(jt(al, x // 64, (z - F) // 64, seed, 0.015), f)
    if x % 64 in (62, 63, 0):
        c = shade(c, 0.85 if x % 64 != 0 else 1.1)               # a sheet's lap
    if (z - F) % 64 == 32 and u == 2:
        c = shade(al, 0.55)                                      # a fixing on the rib
    return c


def bay_wall(w, time, F=0, riser=False):
    """Ribbed aluminium sheet from the place's floor F to F + 128, a cream band with an orange line over it, cream
    enamel above; a riser: studded aluminium tread."""
    seed = 91
    P = w.period
    if riser:
        def fr(x, z):
            u, v = x % 8, (z + (4 if (x // 8) % 2 else 0)) % 8
            al = ALU if time != NOW else ALU_N
            c = jt(shade(al, 0.92), x // 2, z // 2, seed, 0.02)
            d = math.hypot(u - 3.5, v - 3.5)
            if d < 2.2:
                c = shade(al, 1.22 if (u + v) < 7 else 0.95)    # a stud
            elif d < 2.8:
                c = shade(al, 0.75)
            if time == NOW:
                c = mix(c, DUST, 0.25 + 0.3 * wnoise(x, z, seed + 1, 16, 12, P))
                if h32(x, z, seed + 2) < 0.04:
                    c = (226, 224, 216)                          # white oxide
            return c
        w.fill(w.z0, w.bot, fr)
        return

    def fn(x, z):
        if z <= F + 128:
            if F < z <= F + 6:
                c = rubber_skirting(x, z, F + 6, time, seed)
                return c
            if F + 124 < z:
                c = shade(ALU if time != NOW else ALU_N, 1.2 if z == F + 128 else 0.8)   # the capping
                return c
            c = ribbed(x, z, time, seed, P, F)
            if z <= F:
                c = shade(c, 0.85)
            if time == NOW:
                v = patch(x, z, seed + 2, P, 30, 26)
                if v > _cut(0.1):
                    c = panel_off(x, z, seed + 3, P, F)
                elif v > _cut(0.1) - 0.012:
                    c = (92, 88, 80)
                else:
                    if h32(x // 2, z // 3, seed + 4) < 0.05:
                        c = mix(c, (236, 234, 228), 0.6)            # white oxide
                c = aged(c, x, z - F, seed + 5, P, 50)
            return c
        if z <= F + 160:
            c = jt(CREAM if time != NOW else CREAM_N, x // 8, z // 8, seed, 0.01)
            if F + 136 < z <= F + 139:
                c = ORANGE if time != NOW else ORANGE_N
            if z == F + 160:
                c = shade(ALU, 0.9)
            if time == NOW:
                c = chipped(c, x, z, seed + 6, P, 0.1)
                c = mix(c, DUST, 0.15)
            return c
        rows = tuple(range(F + 160, 321, 64)) + ((320,) if (320 - F - 160) % 64 else ())
        c = enamel_rows(x, z, time, seed + 8, P, rows, gone=0.12)
        if c is None:
            c = jt(CREAM, x, z, seed, 0.01)
        if time == NOW:
            c = aged(c, x, z, seed + 9, P, 0, 320)
        return c
    w.fill(w.z0, w.bot, fn)
    if time == NOW:
        for c in range(w.w):
            if (w.shift + c) % 64 == 2 and h32(c, F, 7) < 0.6:
                rust_run(w, c, F + 96, 6 + 8 * h32(c, F, 3), RUST, 0.5, 1)   # a steel screw's short run


def heavy_rivets(w, zs, every, col, start=4, every_x=64):
    for c in range(w.w):
        xw = (w.shift + c) % w.period
        if (xw % every_x - start) % every == 0:
            for z in zs:
                w.at(c, z, shade(col, 1.25))
                w.at(c + 1, z, col)
                w.at(c, z - 1, col)
                w.at(c + 1, z - 1, shade(col, 0.6))


def strong_face(w, time):
    """The strongroom from the hall: a cold-store wall of thick white enamelled plate, heavy rivets on every seam,
    an orange line high up, a bloom of frost at the foot. NOW the frost long gone: water marks, chips, rust round
    the rivets."""
    seed = 101
    P = w.period

    def fn(x, z):
        xx, zz = x % 64, z % 64
        c = jt((238, 240, 236) if time != NOW else (236, 232, 220), x // 64, z // 64, seed, 0.012)
        c = shade(c, 1.02 - 0.05 * zz / 64)
        if xx in (0, 63) or zz in (0, 1):
            c = shade(c, 0.72)
        elif xx in (1, 62) or zz in (2, 63):
            c = shade(c, 0.9)
        if 48 < z <= 51:
            c = ORANGE if time != NOW else ORANGE_N              # the hall's orange line, carried across
        if time == THEN:
            fr = (60 - z) / 60 + 0.6 * (wnoise(x, z, seed + 1, 12, 10, P) - 0.5)
            if fr > 0.12:
                f2 = wnoise(x, z, seed + 2, 4, 6, P)             # feathers of rime, grey-white
                rime = mix((206, 214, 218), (250, 252, 252), f2)
                c = mix(c, rime, min(1.0, fr * 1.6))
                if fr < 0.2:
                    c = shade(c, 0.94)                           # the bloom's edge
        else:
            c = chipped(c, x, z, seed + 4, P, 0.05, 10, 10)
            if z < 40:
                c = mix(c, (150, 130, 100), 0.35 * (1 - z / 40) * (0.5 + wnoise(x, z, seed + 5, 12, 8, P)))
            if z in (30, 31) and h32(x // 4, 0, seed + 6) < 0.7:
                c = (132, 108, 80)                               # the old melt's tide line
        return c
    w.fill(w.z0, w.bot, fn)
    zs = [z for z in (6, 58, 70, 122, 134, 186, 198, 250) if w.bot < z <= w.z0]
    col = (176, 180, 182) if time != NOW else (150, 118, 90)
    heavy_rivets(w, zs, 8, col)
    if time == NOW:
        for c in range(w.w):
            xw = (w.shift + c) % P
            if (xw % 64 - 4) % 16 == 0 and h32(xw, 1, seed) < 0.6:
                for z in (58, 122, 186):
                    rust_run(w, c, z - 2, 5 + 10 * h32(xw, z, seed), RUST, 0.5, 1)


# === the wet bay ===============================================================================================
TIDE = -24


def tank_plate(x, z, time, seed, P):
    """Galvanised sectional tank plate: 64 squares, a pressed X in each, flanges with bolts on the seams."""
    u, v = x % 64, z % 64
    if u < 3 or u > 61 or v < 3 or v > 61:
        c = jt(shade(GALV, 0.86), x, z, seed, 0.03)              # the flange
        on_v = u < 3 or u > 61
        k = (v if on_v else u) % 8
        if (u in (1, 62) or v in (1, 62)) and k == 4:
            c = (70, 72, 72) if time != NOW else (96, 66, 44)    # a bolt
        elif u in (0, 63) or v in (0, 63):
            c = shade(c, 0.7)
        return c
    a, b = u - 32, v - 32
    if abs(a) > abs(b):
        f = 0.96 if a < 0 else 0.86                              # the X's left and right faces
    else:
        f = 1.08 if b > 0 else 0.8                               # its top and bottom
    if abs(abs(a) - abs(b)) < 1:
        f = 1.15                                                 # the pressed ridge
    c = jt(GALV, x // 3, z // 3, seed + 1, 0.06)                 # the spangle
    return shade(c, f)


def wet_wall(w, time):
    """Bolted galvanised tank plates. NOW zinc white, rust at every bolt, a tide line at -24, limed and brown
    below it."""
    seed = 111
    P = w.period

    def fn(x, z):
        c = tank_plate(x, z, time, seed, P)
        if time == NOW:
            u, v = x % 64, z % 64
            if (u in (1, 62) or v in (1, 62)) and (v if u in (1, 62) else u) % 8 in (3, 4, 5):
                c = mix(c, RUST, 0.6)
            if z <= TIDE:
                if z > TIDE - 2:
                    return (100, 74, 50)                         # the tide line
                f = 0.38 + 0.12 * wnoise(x, z, seed + 2, 16, 12, P) + 0.1 * (TIDE - z) / 100
                c = mix(c, (150, 118, 82), f)                    # stained brown under the water's line
                if h32(x, z, seed + 3) < 0.05 + 0.1 * (wnoise(x, z, seed + 6, 8, 6, P) > 0.7):
                    c = mix(c, (226, 220, 204), 0.45)            # specks of lime
            else:
                c = mix(c, (214, 212, 204), 0.2 + 0.25 * wnoise(x, z, seed + 4, 20, 20, P))   # zinc white
                if TIDE < z <= TIDE + 3:
                    c = mix(c, (236, 232, 220), 0.6)             # lime just over the line
        return c
    w.fill(w.z0, w.bot, fn)
    if time == NOW:
        for c in range(w.w):
            xw = (w.shift + c) % P
            if xw % 64 in (1, 62) or (xw % 8 == 4 and h32(xw, 2, seed) < 0.5):
                for zb in range(-128, 161, 64):
                    if xw % 64 in (1, 62):
                        for zz in range(zb + 4, zb + 61, 8):
                            if h32(xw, zz, seed) < 0.25:
                                rust_run(w, c, zz - 1, 4 + 5 * h32(xw, zz, 5), RUST, 0.55, 1)
                    elif h32(xw, zb, seed + 1) < 0.5:
                        rust_run(w, c, zb - 2, 5 + 7 * h32(xw, zb, 6), RUST, 0.55, 1)


# === the stores ================================================================================================
def pegboard(w, time, seed, lo=56, hi=148, c1=8, c2=120):
    """Hardboard pegboard with spares hung on it: hinges, knobs, coils, a gasket (THEN)."""
    for c in range(w.w):
        xw = (w.shift + c) % w.period
        if not (c1 <= xw < c2):
            continue
        for z in range(lo + 1, hi + 1):
            if w.bot < z <= w.z0:
                u, v = xw - c1, z - lo
                col = jt((178, 140, 96), xw // 3, z // 3, seed, 0.03)
                if u in (0, c2 - c1 - 1) or v in (1, hi - lo):
                    col = shade(ALU, 0.85)
                elif u % 6 == 3 and v % 6 == 3:
                    col = (84, 64, 44)
                w.at(c, z, col)
    for xw0, z0, kind in ((18, 136, "hinge"), (34, 136, "hinge"), (60, 132, "coil"), (94, 136, "knob"),
                          (106, 136, "knob"), (20, 100, "gasket"), (48, 104, "knob"), (78, 100, "coil"),
                          (104, 98, "hinge"), (36, 74, "hinge"), (64, 76, "gasket"), (96, 72, "knob")):
        for c in at_x(w, xw0):
            w.rect(c - 1, z0 + 6, c + 1, z0 + 2, (90, 92, 94))            # the hook
            if kind == "hinge":
                w.rect(c - 5, z0 + 2, c + 6, z0 - 14, ALU)
                w.rect(c - 1, z0 + 2, c + 2, z0 - 14, shade(ALU, 0.75))   # the knuckle
                for zz in (z0 - 3, z0 - 11):
                    w.at(c - 3, zz, (70, 70, 70))
                    w.at(c + 4, zz, (70, 70, 70))
            elif kind == "knob":
                w.rect(c, z0 + 2, c + 1, z0 - 4, (90, 92, 94))
                w.disc(c + 0.5, z0 - 7, 3.6, BRASS if (xw0 // 2) % 2 else BLACK)
                w.at(c - 1, z0 - 5, (240, 220, 160) if (xw0 // 2) % 2 else (110, 110, 110))
            elif kind == "coil":
                w.ring(c + 0.5, z0 - 8, 4.5, 8, ORANGE)
                w.ring(c + 0.5, z0 - 8, 6, 6.8, shade(ORANGE, 0.7))
            else:
                w.ring(c + 0.5, z0 - 8, 4, 7, (40, 40, 42))
                w.ring(c + 0.5, z0 - 8, 6.2, 7, (70, 70, 72))


def store_wall(w, time):
    """Cream panels over a rubber skirting, a pegboard of spares; NOW the panels off to the wool and the studs,
    the pegboard gone but for a few spares; below z 0 (the sump) the concrete footing, its black tanking peeling."""
    seed = 121
    P = w.period
    rows = (12, 72, 132, 192)

    def fn(x, z):
        if z <= 0:
            c = jt((178, 176, 168), x // 5, (z - 1) // 16, seed, 0.03)
            if (z - 1) % 32 == 0:
                c = shade(c, 0.86)                               # the shuttering's lines
            if z <= -6:
                sheet = x // 32
                peel = -6 - int(16 + 90 * h32(sheet, 0, seed + 1) ** 1.5)    # each sheet peeled down to here
                edge = peel + int(4 * wnoise(x, z, seed + 2, 8, 1, P))
                if z <= edge:                                    # the tanking, black, in sheets
                    t = jt((78, 74, 68), x // 2, z // 3, seed + 3, 0.05)
                    if x % 32 in (0, 1):
                        t = shade(t, 0.75)                       # a lap
                    if (x + z) % 11 == 0:
                        t = shade(t, 1.2)                        # its sheen
                    return t
                if z <= edge + 3:
                    return (126, 120, 108)                       # its curled edge
                c = mix(c, (128, 112, 90), 0.2 * wnoise(x, z, seed + 4, 10, 8, P))   # the bitumen's ghost
            if z > -6:
                c = shade(c, 1.1)
            return c
        if z <= 12:
            return rubber_skirting(x, z, 12, time, seed)
        c = enamel_rows(x, z, time, seed, P, rows, gone=0.42 if time == NOW else 0, chip=0.08)
        if c is None:
            c = jt(CREAM, x, z, seed, 0.01)
        if time == NOW:
            c = aged(c, x, z, seed + 4, P, 50, 192)
        return c
    w.fill(w.z0, w.bot, fn)
    if time != NOW:
        pegboard(w, time, seed)


def shelf_face(w, time):
    """An aluminium shelf edge with a lip, a label strip along it, a label every 64."""
    def fn(x, z):
        c = jt(ALU, x // 4, z, 131, 0.02)
        if z > 35:
            c = shade(ALU, 1.2 if z == 40 else 0.85 if z == 36 else 1.05)
        elif z <= 3:
            c = shade(ALU, 0.75 if z <= 1 else 0.9)
        if 12 < z <= 28:
            c = shade(ALU_D, 0.9) if z in (13, 28) else shade(ALU, 0.94)   # the label strip's channel
            if x % 64 in range(8, 40) and 14 < z <= 26:
                c = WHITE if x % 64 not in (8, 39) and z not in (15, 26) else (120, 122, 124)
        return c
    w.fill(w.z0, w.bot, fn)
    for c in range(w.w):
        if (w.shift + c) % 64 == 12:
            w.text("R" + str(1 + (w.shift + c) // 64 % 8), c, 23, BLACK, 1)
            w.rect(c + 16, 24, c + 24, 18, ORANGE)


def cork_px(x, z, seed, base=CORK):
    """Cork: a granular warm brown."""
    r = h32(x, z, seed)
    c = jt(base, x // 2, z // 2, seed + 1, 0.06)
    if r < 0.18:
        c = shade(c, 1.18)
    elif r < 0.3:
        c = shade(c, 0.8)
    return c


def strong_wall(w, time):
    """The strongroom inside: cork-lined, banded with aluminium, rime on the bands and at the foot; NOW the cork
    lifted and crumbling, the bands dull, grey-brown mould."""
    seed = 141
    P = w.period
    bands = ((0, 8), (60, 66), (124, 130), (184, 192))

    def fn(x, z):
        al = ALU if time != NOW else ALU_N
        for lo, hi in bands:
            if lo < z <= hi:
                c = shade(al, 1.15 if z == hi else 0.75 if z == lo + 1 else 1.0)
                if x % 64 == 20 and z == (lo + hi) // 2 + 1:
                    c = shade(al, 0.5)                           # a screw
                if time == THEN and z >= hi - 1 and h32(x, z, seed) < 0.7:
                    c = FROST                                    # rime on its top
                if time == NOW:
                    c = mix(c, MOULD, 0.3 * wnoise(x, z, seed + 1, 12, 6, P))
                return c
        c = cork_px(x, z, seed + 2)
        if x % 32 == 0:
            c = shade(c, 0.82)                                   # the cork's slabs
        if time == THEN:
            for lo, hi in bands:
                if 0 < z - hi <= 4 and h32(x, z, seed + 3) < 0.5 * (1 - (z - hi) / 5):
                    c = mix(c, FROST, 0.8)                       # frost along the band
            if z < 34:
                fr = (34 - z) / 34 + 0.5 * (wnoise(x, z, seed + 4, 12, 8, P) - 0.5)
                if fr > 0.25:
                    c = mix(c, FROST, min(0.9, fr))
        else:
            c = mix(c, (196, 170, 132), 0.22)                    # faded (and lighter, to read at 120)
            v = patch(x, z, seed + 5, P, 22, 18)
            if v > _cut(0.18):
                return jt((150, 144, 132), x // 2, z // 2, seed + 6, 0.06)    # cork gone: the wall
            if v > _cut(0.18) - 0.02:
                return shade(c, 0.7)                             # its lifted edge
            c = bloom(c, x, z, seed + 7, P, 70, 0.5)
            if wnoise(x, z, seed + 8, 14, 14, P) > 0.75:
                c = mix(c, MOULD, 0.35)
        return c
    w.fill(w.z0, w.bot, fn)


def cellar_wall(w, time):
    """The old building's cellar: whitewashed rubble stone, damp at the foot."""
    def fn(x, z):
        gx, gz = x / 16.0, z / 12.0
        ix, iz = int(math.floor(gx)), int(math.floor(gz))
        best, second, cell = 9.0, 9.0, None
        for i in (ix - 1, ix, ix + 1):
            for j in (iz - 1, iz, iz + 1):
                px = i + 0.15 + 0.7 * h32(i % 4, j, 151)
                pz = j + 0.15 + 0.7 * h32(i % 4, j, 152)
                d = math.hypot((gx - px) * 1.0, (gz - pz) * 1.25)
                if d < best:
                    best, second, cell = d, best, (i % 4, j)
                elif d < second:
                    second = d
        if second - best < 0.12:
            c = jt((200, 198, 188), x, z, 153, 0.05)             # the mortar, washed
        else:
            c = jt((228, 226, 216), cell[0], cell[1], 154, 0.03)
            c = shade(c, 1.0 + 0.06 * (0.5 - best))
            if h32(cell[0], cell[1], 155) < 0.25 and h32(x // 3, z // 3, 156) < 0.4:
                c = mix(c, (150, 148, 140), 0.4)                 # the wash thin over a stone
        if z < -36:
            c = mix(c, (126, 116, 98), 0.45 * (-36 - z) / 28)
        return c
    w.fill(w.z0, w.bot, fn)


WALLS = {"SB": neighbours, "SO": old_building, "SP": pier, "SH": brass_pier, "SD": lining,
         "LW": lobby_wall, "TW": test_wall, "HW": hall_wall, "BW": bay_wall, "HS": strong_face,
         "WW": wet_wall, "UW": store_wall, "QS": shelf_face, "RW": strong_wall, "CW": cellar_wall}


# === flats =====================================================================================================
def turf(time):
    """Mown turf, dull yellow-olive: blades, a few clover specks, faint wear."""
    def fn(x, y):
        c = jt((148, 140, 80), x, y, 201, 0.09)
        c = shade(c, 0.95 + 0.1 * fnoise(x, y, 202, 16))
        r = h32(x, y, 203)
        if r < 0.10:
            c = shade(c, 1.14)                                   # a blade in the light
        elif r < 0.2:
            c = shade(c, 0.86)
        if h32(x // 2, y // 2, 204) < 0.05:
            c = (118, 122, 74)                                   # clover
        if h32(x, y, 205) < 0.006:
            c = (222, 220, 200)                                  # a clover flower
        v = fnoise(x, y, 206, 32)
        if v > 0.7:
            c = mix(c, (150, 132, 96), min(0.35, (v - 0.7) * 2.5))   # worn
        return c
    return flat(fn)


def cork_tile(time, seed=211, size=32):
    """Cork tile in `size` squares, each laid a shade apart; NOW tiles lifted to the black adhesive, the rest
    faded and stained."""
    def fn(x, y):
        tx, ty = x // size, y // size
        c = cork_px(x, y, seed, jt(CORK, tx, ty, seed + 1, 0.06))
        if x % size == 0 or y % size == 0:
            c = shade(c, 0.78)
        if time == NOW:
            v = fnoise(x, y, seed + 2, 16) * 0.7 + fnoise(x, y, seed + 5, 8) * 0.3
            if v > 0.72 and (tx + ty) % 2 == 0:
                c = jt((112, 100, 84), x, y, seed + 3, 0.08)     # cork lifted: the adhesive, combed
                if (x + 2 * y) % 5 == 0:
                    c = shade(c, 1.2)
                return mix(c, DUST, 0.2)
            if v > 0.69 and (tx + ty) % 2 == 0:
                return shade(c, 0.72)                            # the lifted edge
            c = mix(c, (204, 170, 128), 0.25)
            v = fnoise(x, y, seed + 4, 16)
            if v > 0.68:
                c = mix(c, MOULD, min(0.45, (v - 0.68) * 3))
        return c
    return flat(fn)


def lobby_ceiling(time):
    """Cream ceiling panels (32) with aluminium strips, a round light every 64; NOW the light dead, a panel down."""
    def fn(x, y):
        d = math.hypot(x - 31.5, y - 31.5)
        if d < 12:
            if d < 9:
                if time == NOW:
                    return (90, 86, 80) if d > 4 else (130, 124, 114)
                return mix((255, 250, 232), (236, 232, 216), d / 9)
            return shade(ALU if time != NOW else ALU_N, 1.1 if d < 10 else 0.8)
        if x % 32 in (0, 1) or y % 32 in (0, 1):
            return shade(ALU if time != NOW else ALU_N, 0.95)
        c = jt(CREAM if time != NOW else CREAM_N, x, y, 223, 0.01)
        if time == NOW:
            c = mix(c, (170, 150, 116), 0.4 * fnoise(x, y, 224, 16))
            dr = math.hypot(x % 32 - 15.5, y % 32 - 15.5)
            if 9.5 < dr < 11 and h32(x // 32, y // 32, 225) < 0.5:
                c = mix(c, (150, 120, 84), 0.4)                  # the ring a drip left
        return c
    return flat(fn)


def studded_rubber(time):
    """Dark studded rubber; NOW grey with dust, worn."""
    def fn(x, y):
        base = (60, 60, 62) if time != NOW else (116, 112, 104)
        c = jt(base, x // 2, y // 2, 231, 0.03)
        u, v = (x + (4 if (y // 8) % 2 else 0)) % 8, y % 8
        d = math.hypot(u - 3.5, v - 3.5)
        if d < 2.3:
            c = shade(base, 1.35 if (u + v) < 7 else 1.1)
        elif d < 2.9:
            c = shade(base, 0.78)
        if x % 64 == 0 or y % 64 == 0:
            c = shade(c, 0.7)
        if time == NOW:
            v2 = fnoise(x, y, 232, 16)
            c = mix(c, (150, 142, 126), max(0.0, (v2 - 0.45)) * 0.8)
        return c
    return flat(fn)


def duct_soffit(time, seed=241):
    """An aluminium soffit: ribbed panels along x, a round diffuser every 64."""
    def fn(x, y):
        al = ALU if time != NOW else ALU_N
        d = math.hypot(x - 31.5, y - 31.5)
        if d < 11:
            k = int(d) % 3
            c = shade(al, 0.6 if k == 0 else 1.05)               # the diffuser's rings
            return mix(c, (60, 56, 50), 0.4) if time == NOW and d < 4 else c
        c = shade(jt(al, x // 32, y // 32, seed, 0.02), 0.85 + 0.2 * (0.5 + 0.5 * math.cos(y % 8 / 8 * 2 * math.pi)))
        if x % 32 == 0:
            c = shade(c, 0.7)
        if time == NOW:
            c = mix(c, (150, 136, 112), 0.35 * fnoise(x, y, seed + 1, 16))
        return c
    return flat(fn)


def grating(time):
    """Galvanised grating over a drain; NOW rusted and limed."""
    def fn(x, y):
        if y % 64 in (0, 1, 62, 63):
            c = shade(GALV, 0.8)                                 # the frame
        elif x % 4 in (0, 1):
            c = shade(GALV, 1.1 if x % 4 == 0 else 0.9)          # the bearing bars
        elif y % 16 in (7, 8):
            c = shade(GALV, 0.95)                                # the cross bars
        else:
            c = jt((66, 68, 68), x, y, 251, 0.1)                 # the drain below
            if time == NOW:
                return mix(c, (110, 90, 66), 0.4)
            return c
        if time == NOW:
            c = mix(c, RUST, 0.35 + 0.35 * fnoise(x, y, 252, 16))
            if fnoise(x, y, 253, 8) > 0.7:
                c = mix(c, (228, 224, 210), 0.6)                 # lime
        return c
    return flat(fn)


def tank_top(time):
    """The pump bay's ceiling: galvanised plate, flanged at 64."""
    def fn(x, y):
        if x % 64 < 3 or y % 64 < 3:
            c = shade(GALV, 0.82)
            if (x % 64 == 1 or y % 64 == 1) and (x + y) % 8 == 4:
                c = (70, 72, 72)
        else:
            c = jt(GALV, x // 3, y // 3, 261, 0.06)
        if time == NOW:
            c = mix(c, (130, 110, 84), 0.45 * fnoise(x, y, 262, 16))
        return c
    return flat(fn)


def plain_panel(time, seed=271):
    """Plain cream ceiling panels; BEFORE the cellar's whitewashed boards."""
    def fn(x, y):
        if time == BEFORE:
            c = jt((216, 214, 204), x // 4, y // 8, seed, 0.03)
            if y % 8 == 0:
                c = (150, 146, 136)
            return c
        if x % 32 == 0 or y % 32 == 0:
            return shade(ALU if time != NOW else ALU_N, 0.85)
        c = jt(CREAM if time != NOW else CREAM_N, x // 32, y // 32, seed, 0.015)
        if time == NOW:
            if h32(x // 32, y // 32, seed + 1) < 0.25:
                return jt((84, 80, 72), x, y, seed + 2, 0.1)
            c = mix(c, (160, 136, 100), 0.4 * fnoise(x, y, seed + 3, 16))
        return c
    return flat(fn)


def stone_flags(time):
    def fn(x, y):
        c = jt((140, 136, 124), x // 4, y // 4, 281, 0.05)
        c = jt(c, x, y, 282, 0.05)
        if y % 32 == 0 or (x + (16 if (y // 32) % 2 else 0)) % 32 == 0:
            c = shade(c, 0.72)
        return c
    return flat(fn)


def shelf_top(time):
    def fn(x, y):
        c = jt(ALU, x, y // 2, 291, 0.015)
        if y % 32 in (0, 31):
            c = shade(c, 0.8)
        return c
    return flat(fn)


def duckboard(time):
    """Wooden duckboard slats along x over the cold floor; NOW grey and rotten, a slat or two broken."""
    def fn(x, y):
        v = y % 8
        if v >= 6:
            c = (48, 46, 44) if time != NOW else (70, 66, 60)    # the gap
            if x % 32 in range(12, 18):
                c = (110, 84, 56) if time != NOW else (110, 100, 86)    # a batten under it
            return c
        wood = (170, 128, 84) if time != NOW else (150, 136, 116)
        c = jt(wood, x // 16 + y // 8 * 7, y // 8, 301, 0.06)
        c = jt(c, x // 3, y, 302, 0.04)
        if v == 0:
            c = shade(c, 1.1)
        elif v == 5:
            c = shade(c, 0.85)
        if time == THEN and h32(x, y, 303) < 0.015:
            c = FROST
        if time == NOW:
            if (y // 8) == 3 and 24 <= x < 36 and v in (2, 3, 4):
                return (82, 76, 68)                              # a slat split
            c = mix(c, MOULD, 0.3 * fnoise(x, y, 304, 16))
        return c
    return flat(fn)


FLATS = {"SG": turf, "LF": cork_tile, "LC": lobby_ceiling, "HF": studded_rubber, "HC": duct_soffit,
         "WF": grating, "WC": tank_top,
         "UF": lambda t: stone_flags(t) if t == BEFORE else cork_tile(t, 311, 32),
         "UC": plain_panel, "QT": shelf_top, "RF": duckboard}


# === pictures: white enamel plates, black capitals, an orange stripe ===========================================
def enamel_img(wd, ht, lines, scales, time, seed, gap=3, stripe=True, ink=BLACK, ground=WHITE, screws=True):
    """A vitreous enamel plate (RGBA): rounded corners, a black rim, the lines centred, an orange stripe along
    its foot; NOW yellowed, chipped to the iron with rust round the chips (the letters still there)."""
    if time == NOW:
        ground = mix(ground, (222, 212, 186), 0.6)
    im = Img(wd, ht, ground + (255,))
    im.frame(0, 0, wd, ht, BLACK, 1)
    im.frame(1, 1, wd - 1, ht - 1, shade(ground, 0.88), 1)
    sh = 0
    if stripe:
        sh = 4
        im.rect(2, ht - 5, wd - 2, ht - 2, ORANGE if time != NOW else ORANGE_N)
    hh = sum(5 * s for s in scales) + gap * (len(lines) - 1)
    y = (ht - sh - hh) // 2
    for s, sc in zip(lines, scales):
        text(im, s, (wd - text_width(s, sc)) // 2, y, ink, sc)
        y += 5 * sc + gap
    if screws:
        for sx in (3, wd - 4):
            im.set(sx, 3, (120, 122, 124))
            im.set(sx, ht - 4 - sh, (120, 122, 124))
    for (cx, cy) in ((0, 0), (wd - 1, 0), (0, ht - 1), (wd - 1, ht - 1)):
        im.set(cx, cy, (0, 0, 0, 0))                             # the rounded corners
    if time == NOW:
        r = random.Random(seed)
        n = max(3, wd * ht // 320)
        for k in range(n):
            edge = k % 2 == 0                                    # enamel chips mostly at the rim
            if edge:
                x = r.choice((r.randrange(wd), 0, wd - 1))
                y = r.randrange(ht) if x in (0, wd - 1) else r.choice((0, ht - 1))
            else:
                x, y = r.randrange(2, wd - 2), r.randrange(2, ht - 2)
                if any(im.px[yy * wd + xx][:3] == list(ink) for yy in range(max(0, y - 4), min(ht, y + 5))
                       for xx in range(max(0, x - 4), min(wd, x + 5))):
                    continue                                     # (not over a letter: they must read)
            rad = r.uniform(1.2, 2.8)
            im.disc(x, y, rad + 1, RUST_L + (255,))
            im.disc(x, y, rad, IRON + (255,))
        for (cx, cy) in ((0, 0), (wd - 1, 0), (0, ht - 1), (wd - 1, ht - 1)):
            im.set(cx, cy, (0, 0, 0, 0))
    return im


def paste(w, im, c1, ztop, ang=0.0, pivot=None):
    """An image onto the wall, its top-left at column c1, height ztop; turned by `ang` about `pivot`."""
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


def shadow(w, c1, ztop, c2, zbot, a=0.3):
    w.rect(c1 + 1, ztop - 1, c2 + 1, zbot - 1, (20, 20, 20), a)


def p_letter(w, spec, time):
    """BEFORE black on a white disc ringed black on the post; THEN an enamel disc with an orange ring; NOW the
    disc chipped to the iron, rust round the chips."""
    letter, z = spec["letter"], spec.get("z", 96)
    cx, cz = w.w // 2, z + 36
    lw = text_width(letter, 5)
    if time == BEFORE:
        w.disc(cx, cz, 23.5, BLACK)
        w.disc(cx, cz, 21.5, (246, 246, 242))
        w.text(letter, cx - lw // 2, cz + 16, BLACK, 5)
        w.centre(FRAME_WORD, cx + 1, cz - 12, BLACK, 1)
        return
    w.disc(cx + 1, cz - 1, 25, (20, 20, 20), 0.3)
    w.disc(cx, cz, 25, BLACK)
    w.disc(cx, cz, 24, ORANGE if time == THEN else ORANGE_N)
    w.disc(cx, cz, 21, WHITE if time == THEN else (226, 218, 194))
    w.text(letter, cx - lw // 2, cz + 16, BLACK, 5)
    w.centre(FRAME_WORD, cx + 1, cz - 12, BLACK, 1)
    w.at(cx, cz + 23, (90, 90, 90))                              # its screw at the top
    if time == NOW:
        r = random.Random(700 + ord(letter))
        for k in range(9):
            a = r.uniform(0, 2 * math.pi)
            d = r.choice((r.uniform(19, 24), r.uniform(19, 24), r.uniform(4, 18)))
            x, zz = cx + d * math.cos(a), cz + d * math.sin(a)
            rad = r.uniform(1.4, 3.2)
            w.disc(x, zz, rad + 1.1, RUST_L)
            w.disc(x, zz, rad, IRON)
        rust_run(w, cx - 6, cz - 24, 12, RUST, 0.5, 1)
        rust_run(w, cx + 9, cz - 22, 7, RUST, 0.5, 1)


def p_notice(w, spec, time):
    z, lines = spec.get("z", 96), list(spec["lines"])
    cx = w.w // 2
    im = enamel_img(58, 54, lines, (1, 1, 1), time, 511, gap=8)
    for x in range(8, 50):                                       # the orange rule under ON TEST.
        im.set(x, 15, ORANGE if time == THEN else ORANGE_N)
        im.set(x, 16, ORANGE if time == THEN else ORANGE_N)
    im.rect(48, 41, 55, 48, BLACK)                               # the small A in its corner
    text(im, spec.get("letter", "A"), 49, 42, WHITE, 1)
    if time == THEN:
        shadow(w, cx - 29, z + 62, cx + 29, z + 8)
        paste(w, im, cx - 29, z + 62)
    else:
        paste(w, im, cx - 29, z + 60, ang=0.1, pivot=(3, 3))


def drum(w, c1, ztop, c2, zbot, time, seed):
    """A barograph's drum, its paper and the ink trace; NOW the paper run out and brown, the pen dry."""
    r = random.Random(seed)
    wd = c2 - c1
    stop = c2 if time == THEN else c1 + int(wd * 0.62)
    for c in range(c1, c2):
        k = (c - c1) / max(1, wd - 1)
        f = 0.72 + 0.42 * math.sin(k * math.pi)                  # the drum's roundness
        for z in range(zbot + 1, ztop + 1):
            if time == NOW and c >= stop:
                col = shade((176, 172, 162), f)                  # the bare drum where the paper ran out
            else:
                paper = (244, 242, 232) if time == THEN else (198, 170, 122)
                col = paper
                if (c - c1) % 7 == 0:
                    col = mix(paper, (200, 150, 110) if time == THEN else (150, 120, 84), 0.45)   # the days
                elif (ztop - z) % 5 == 0:
                    col = mix(paper, (210, 190, 170), 0.3)
                col = shade(col, f)
            w.at(c, z, col)
    mid = (ztop + zbot) / 2
    zz = mid
    pts = []
    for c in range(c1 + 1, stop - 1):
        zz += r.uniform(-1.1, 1.1) + (mid - zz) * 0.08
        pts.append((c, zz))
    ink = (30, 30, 70) if time == THEN else (130, 104, 84)
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        w.line(a, int(za), b, int(zb), ink)
    return pts[-1] if pts else (c1, mid)


def p_record(w, spec, time):
    """A barograph in a small glazed case, and under it an enamel plate with the words and the count."""
    lines = spec["lines"]
    cx = w.w // 2
    c1, c2, zt, zb = cx - 34, cx + 34, 180, 126
    shadow(w, c1, zt, c2, zb)
    case = ALU if time == THEN else ALU_N
    w.rect(c1, zt, c2, zb, case)
    w.frame(c1, zt, c2, zb, shade(case, 0.65), 1)
    w.rect(c1 + 3, zt - 3, c2 - 3, zb + 10, (60, 62, 64))           # inside the case
    w.rect(c1 + 3, zb + 9, c2 - 3, zb + 3, (40, 38, 36))             # the base, black bakelite
    end = drum(w, c1 + 8, zt - 6, c2 - 16, zb + 14, time, 520 + ord(spec.get("letter", "A")))
    if time == THEN:
        w.line(c2 - 6, zt - 10, end[0] + 1, int(end[1]), (40, 40, 40))     # the pen's arm
        w.disc(end[0] + 1, int(end[1]), 1.2, (30, 30, 70))
    else:
        w.line(c2 - 6, zt - 10, c2 - 14, zb + 12, (90, 86, 80))         # dropped
    w.rect(c2 - 9, zt - 6, c2 - 4, zb + 12, shade(case, 0.85))          # the aneroid's stack
    for k in range(5):
        w.rect(c2 - 9, zb + 16 + 6 * k, c2 - 4, zb + 14 + 6 * k, shade(case, 0.6))
    gl = (255, 255, 255)                                         # the glass's gleam
    for k in range(12):
        w.at(c1 + 6 + k, zt - 4 - k, gl, 0.45 if time == THEN else 0.2)
    if time == NOW:
        rr = random.Random(524)
        c = c1 + 20
        for z in range(zt - 3, zb + 9, -1):                      # the glass cracked
            c += rr.choice((-1, 0, 1, 1))
            w.at(c, z, (230, 226, 214))
        w.rect(c1 + 3, zt - 3, c2 - 3, zb + 3, (190, 176, 150), 0.25)   # grime on the glass
    count = lines[2] if time == THEN else "4 383"
    im = enamel_img(78, 44, (lines[0], lines[1], count), (1, 1, 2), time, 522, gap=4)
    shadow(w, cx - 39, zb - 4, cx + 39, zb - 48)
    paste(w, im, cx - 39, zb - 4)


def wind_rose(w, cx, cz, r, ink, accent):
    """An eight-point wind rose, north (up) in the accent, N over it."""
    for k in range(8):
        a = k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.6
        tip = (cx + rr * math.sin(a), cz + rr * math.cos(a))
        for s in (-1, 1):
            b = a + s * math.pi / 2
            w.line(cx + 1.8 * math.sin(b), cz + 1.8 * math.cos(b), tip[0], tip[1], accent if k == 0 else ink)
    w.ring(cx, cz, r * 0.45, r * 0.45 + 0.9, ink)
    w.centre("N", cx + 1, cz + r + 7, ink, 1)


def p_plan(w, spec, time):
    """The site plan with a wind rose: BEFORE on a white board on the old building; THEN and NOW in an
    aluminium frame (NOW faded and stained)."""
    plan, title = spec["plan"], spec["title"]
    if time == BEFORE:
        c1, c2, zt, zb = 2, w.w - 2, 206, 56
        shadow(w, c1, zt, c2, zb, 0.4)
        w.rect(c1, zt, c2, zb, (244, 244, 238))
        w.frame(c1, zt, c2, zb, BLACK, 1)
        w.rect(c1 + 1, zt - 1, c2 - 1, zt - 22, BLACK)
        write_lines(w, title[:2], w.w // 2, zt - 4, WHITE, (1, 1), 3)
        w.rect(c1 + 1, zt - 22, c2 - 1, zt - 25, ORANGE)
        draw_plan(w, plan, c1 + 6, zt - 30, c2 - 6, zb + 34, BLACK, faint=(120, 120, 122), letters=WHITE)
        wind_rose(w, c2 - 18, zb + 20, 9, BLACK, ORANGE)
        w.centre(title[2], (c1 + c2 - 28) // 2, zb + 12, BLACK, 1)
        for c in (c1 + 6, c2 - 7):
            w.disc(c, zt - 27, 1.3, (110, 110, 110))
            w.disc(c, zb + 4, 1.3, (110, 110, 110))
        return
    c1, c2, zt, zb = 3, w.w - 3, 216, 104
    paper = (244, 242, 232) if time == THEN else (214, 200, 166)
    ink = BLACK if time == THEN else (96, 88, 76)
    acc = ORANGE if time == THEN else ORANGE_N
    shadow(w, c1, zt, c2, zb)
    fr = ALU if time == THEN else ALU_N
    w.rect(c1, zt, c2, zb, fr)
    w.frame(c1, zt, c2, zb, shade(fr, 0.65), 1)
    w.frame(c1 + 2, zt - 2, c2 - 2, zb + 2, shade(fr, 1.12), 1)
    w.rect(c1 + 3, zt - 3, c2 - 3, zb + 3, paper)
    w.centre(title[0], w.w // 2, zt - 7, ink, 1)
    w.rect(c1 + 8, zt - 14, c2 - 8, zt - 15, acc)
    draw_plan(w, plan, c1 + 7, zt - 18, c2 - 7, zb + 24, acc, faint=mix(ink, paper, 0.3), letters=WHITE)
    wind_rose(w, c2 - 16, zb + 13, 7, ink, acc)
    w.rect(c1 + 8, zb + 10, c1 + 48, zb + 8, ink)                  # a scale bar
    for k in range(5):
        w.rect(c1 + 8 + 10 * k, zb + 12, c1 + 9 + 10 * k, zb + 8, ink)
    if time == NOW:
        for c in range(c1 + 3, c2 - 3):
            for z in range(zb + 3, zt - 2):
                v = wnoise(c, z, 531, 20, 16, 128)
                if v > 0.66:
                    w.at(c, z, (170, 140, 96), min(0.6, (v - 0.66) * 3))   # water stains
        rr = random.Random(532)
        c = c1 + 34
        for z in range(zt - 3, zb + 3, -1):                      # the glass cracked
            c += rr.choice((-1, 0, 1, 1))
            w.at(c, z, (250, 250, 246))


def p_name(w, spec, time):
    im = enamel_img(w.w - 8, 32, spec["lines"], (1, 1), time, 541, gap=6)
    shadow(w, 4, 192, w.w - 4, 160)
    paste(w, im, 4, 192, ang=0 if time == THEN else 0.04, pivot=(3, 3))


def p_sign(w, spec, time):
    s = spec["lines"][0]
    sc = 2 if text_width(s, 2) + 4 <= w.w - 2 else 1
    wd = min(w.w - 2, text_width(s, sc) + 14)
    if sc == 2 and text_width(s, sc) + 14 > w.w - 2:
        wd = text_width(s, sc) + 4
    ht = 5 * sc + 14
    z = spec.get("z", 0)
    ztop = z + (78 if z > 100 else 170)
    if z >= 150:
        ztop = z + 6 + ht + 26
    im = enamel_img(wd, ht, (s,), (sc,), time, 551 + len(s))
    c1 = (w.w - wd) // 2
    shadow(w, c1, ztop, c1 + wd, ztop - ht)
    paste(w, im, c1, ztop)


def p_pump(w, spec, time):
    """A white enamel gauge panel, three dials, KEEP DRY; NOW under the tide line: limed, brown, the dials gone
    yellow, needles fallen."""
    F = spec.get("z", -120)
    c1, c2, zt, zb = 12, w.w - 12, F + 86, F + 10
    shadow(w, c1, zt, c2, zb)
    box = WHITE if time == THEN else (196, 186, 160)
    w.rect(c1, zt, c2, zb, box)
    w.frame(c1, zt, c2, zb, BLACK, 1)
    w.rect(c1 + 1, zb + 4, c2 - 1, zb + 1, ORANGE if time == THEN else ORANGE_N)
    for k in range(3):
        gx, gz = c1 + 18 + k * 34, zt - 22
        w.disc(gx, gz, 12, ALU if time == THEN else ALU_N)
        w.disc(gx, gz, 10.5, BLACK)
        w.disc(gx, gz, 9.5, WHITE if time == THEN else (200, 184, 140))
        for a in range(0, 271, 30):
            t = math.radians(225 - a)
            w.at(int(gx + 8 * math.cos(t)), int(gz + 8 * math.sin(t)), BLACK)
        t = math.radians(225 - 240)
        w.line(gx + 6 * math.cos(t), gz + 6 * math.sin(t), gx + 8 * math.cos(t), gz + 8 * math.sin(t), ORANGE)
        ang = math.radians(225 - (70 + 60 * k) if time == THEN else 260)
        w.line(gx, gz, gx + 7 * math.cos(ang), gz + 7 * math.sin(ang), ORANGE if time == THEN else (60, 44, 34))
        w.disc(gx, gz, 1.2, BLACK)
        w.rect(gx - 1, zt - 34, gx + 2, zt - 40, (90, 92, 94) if time == THEN else RUST)
    im = enamel_img(72, 16, spec["lines"], (1,), time, 561, stripe=False)
    paste(w, im, w.w // 2 - 36, zb + 26)
    if time == NOW:
        for c in range(c1, c2 + 1):
            for z in range(zb, zt + 1):
                v = wnoise(c, z, 562, 14, 10, 128)
                if z <= TIDE:
                    w.at(c, z, (150, 120, 86), 0.3 + 0.15 * v)
                    if h32(c, z, 563) < 0.05:
                        w.at(c, z, (232, 228, 214), 0.5)         # specks of lime
        rust_run(w, c1 + 4, zb, 8, RUST, 0.6, 2)
        rust_run(w, c2 - 6, zb, 6, RUST, 0.6, 2)


def arrow(w, cx, zmid, d, col, size=4):
    for i in range(size):
        w.rect(cx + d * i, zmid + size - 1 - i, cx + d * i + 1, zmid - size + 1 + i, col)
    w.rect(min(cx, cx - d * size * 2), zmid + 1, max(cx, cx - d * size * 2) + 1, zmid - 1, col)


def p_valve(w, spec, time):
    F = spec.get("z", 128)
    im = enamel_img(56, 30, spec["lines"], (1, 1), time, 571, gap=4)
    zt = F + 92
    shadow(w, 4, zt, 60, zt - 30)
    paste(w, im, 4, zt)
    w.rect(10, zt - 34, 54, zt - 46, ORANGE if time == THEN else ORANGE_N)
    w.frame(10, zt - 34, 54, zt - 46, BLACK, 1)
    arrow(w, 16, zt - 40, -1, BLACK, 5)                          # to the lever, on the viewer's left


def p_hoist(w, spec, time):
    F = spec.get("z", 80)
    zt, ht = F + 96, 42
    c1, c2 = 4, w.w - 4
    shadow(w, c1, zt, c2, zt - ht)
    oc = ORANGE if time == THEN else ORANGE_N
    for c in range(c1, c2):                                      # a hazard border, orange and black
        for z in range(zt - ht + 1, zt + 1):
            w.at(c, z, oc if (c + z) // 4 % 2 else BLACK)
    im = enamel_img(c2 - c1 - 8, ht - 8, spec["lines"], (2, 1), time, 581, gap=4, stripe=False)
    paste(w, im, c1 + 4, zt - 4)
    if time == NOW:
        rust_run(w, c1 + 2, zt - ht, 10, RUST, 0.5, 1)
        rust_run(w, c2 - 3, zt - ht, 7, RUST, 0.5, 1)


def p_chart(w, spec, time):
    """n 1: a weather chart, isobars round a low and a high; n 2: the exposure timetable (RAIN, FROST, SUN, SALT
    against the days). In an aluminium frame; NOW faded, stained, its foot torn."""
    n = spec.get("n", 1)
    c1, c2, zt, zb = 8, w.w - 8, 198, 106
    paper = (244, 242, 234) if time == THEN else (230, 218, 186)
    ink = BLACK if time == THEN else (70, 64, 56)
    acc = ORANGE if time == THEN else ORANGE_N
    fr = ALU if time == THEN else ALU_N
    shadow(w, c1 - 2, zt + 2, c2 + 2, zb - 2)
    w.rect(c1 - 2, zt + 2, c2 + 2, zb - 2, fr)
    w.frame(c1 - 2, zt + 2, c2 + 2, zb - 2, shade(fr, 0.65), 1)
    w.rect(c1, zt, c2, zb, paper)
    if n == 1:
        w.centre("WEATHER", (c1 + c2) // 2, zt - 4, ink, 1)
        w.rect(c1 + 6, zt - 11, c2 - 6, zt - 12, acc)
        L, H = (c1 + 36, zb + 46), (c2 - 26, zb + 30)
        for c in range(c1 + 1, c2 - 1):
            for z in range(zb + 2, zt - 14):
                dl = math.hypot((c - L[0]) / 1.2, z - L[1])
                dh = math.hypot((c - H[0]) / 1.3, z - H[1])
                v = 26 / (1 + dl / 16) - 20 / (1 + dh / 18) + 0.16 * (c - c1) + 0.1 * (z - zb)
                if abs(v % 5 - 2.5) < 0.24:
                    w.at(c, z, ink)
        w.text("L", L[0] - 2, L[1] + 3, acc, 1)
        w.text("H", H[0] - 2, H[1] + 3, acc, 1)
        for k in range(6):                                       # a front, its teeth
            fx, fz = c1 + 14 + 9 * k, zb + 16 + 4 * k
            w.line(fx, fz, fx + 9, fz + 4, acc)
            w.disc(fx + 4, fz + 4, 1.6, acc)
    else:
        w.centre("TIMETABLE", (c1 + c2) // 2, zt - 4, ink, 1)
        w.rect(c1 + 6, zt - 11, c2 - 6, zt - 12, acc)
        rows = ("RAIN", "FROST", "SUN", "SALT")
        x0 = c1 + 34
        for k, name in enumerate(rows):
            z = zt - 20 - k * 18
            w.text(name, c1 + 3, z, ink, 1)
            w.rect(x0, z + 2, c2 - 3, z + 1, mix(ink, paper, 0.7))
            for d in range(10):
                if h32(d, k, 590 + n) < (0.55, 0.35, 0.45, 0.3)[k] or (d + k) % 4 == 0:
                    bx = x0 + 1 + d * 7
                    w.rect(bx, z, bx + 5, z - 6, acc if k in (0, 2) else ink)
        for d in range(11):
            w.rect(x0 + d * 7, zt - 16, x0 + d * 7 + 1, zb + 10, mix(ink, paper, 0.75))
        w.text("DAYS", x0 + 20, zb + 8, ink, 1)
    for c in (c1 + 10, c2 - 11):
        w.disc(c, zt - 1, 1.3, (110, 110, 110))
    if time == NOW:
        for c in range(c1, c2):
            for z in range(zb, zt):
                v = wnoise(c, z, 593 + n, 18, 14, 128)
                if v > 0.66:
                    w.at(c, z, (176, 146, 102), min(0.45, (v - 0.66) * 2.5))
            tear = zb + 18 + int(12 * wnoise(c, n, 594, 10, 1, 128) + 2 * h32(c, n, 595))
            for z in range(zb, tear):
                w.at(c, z, (168, 156, 134))                      # the foot torn away: the backing board
        w.rect(c1 - 2, zt + 2, c2 + 2, zt + 1, shade(fr, 0.8))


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


def screen(im, x0, y0, wd, ht, white, skew=0.0):
    """A Stevenson screen's louvred box with a double roof (top-left x0, y0), sheared by `skew` px a row."""
    def put(x, y, c):
        im.set(int(round(x + skew * (y - y0))), y, c)
    for y in range(y0, y0 + 6):                                  # the roof: two boards, a gap
        k = y - y0
        for x in range(x0 - 2 + (5 - k) // 2, x0 + wd + 2 - (5 - k) // 2):
            put(x, y, shade(white, 1.05 if k in (0, 3) else 0.86 if k == 2 else 0.95))
    for y in range(y0 + 6, y0 + 6 + ht):
        k = (y - y0 - 6) % 4
        for x in range(x0, x0 + wd):
            c = shade(white, 1.0 if k == 0 else 0.92 if k == 1 else 0.82 if k == 2 else 0.62)   # the louvres
            if x in (x0, x0 + wd - 1) or x == x0 + wd // 2:
                c = shade(white, 0.9)                            # the posts and the door's stile
            put(x, y, c)
    for x in range(x0, x0 + wd):
        put(x, y0 + 6 + ht, shade(white, 0.7))                   # its floor board


def s_watcher(time):
    """A Stevenson screen on four legs: BEFORE new and white; THEN a cable down a leg and a small lamp; NOW grey,
    a leg broken, leaning."""
    im = sprite_img(44, 74)
    if time == NOW:
        white, legc = (178, 172, 158), (150, 140, 120)
        for x1, x2, y2 in ((8, 6, 73), (14, 14, 73), (30, 33, 73)):
            line(im, x1, 42, x2, y2, legc, 2)
        line(im, 34, 44, 36, 56, legc, 2)                        # the broken leg, snapped
        line(im, 38, 72, 43, 66, legc, 2)                        # its foot on the ground
        screen(im, 6, 12, 30, 26, white, skew=0.18)
        for k in range(14):
            im.set(14 + k, 24 + (k * 3) % 5, (120, 112, 96))     # louvres gone: dark
        im.rect(18, 22, 26, 30, (96, 88, 76))
        return im, (21, 73)
    white = (244, 244, 240)
    legc = (226, 226, 220)
    for x1, x2 in ((8, 6), (14, 14), (30, 30), (36, 38)):
        line(im, x1, 42, x2, 73, legc if x1 in (8, 36) else shade(legc, 0.8), 2)
    line(im, 8, 58, 36, 58, shade(legc, 0.85), 1)                # a brace
    screen(im, 6, 8, 32, 28, white)
    if time == THEN:
        line(im, 37, 30, 38, 73, (30, 30, 32), 1)                # the cable down a leg
        im.rect(37, 24, 42, 30, (80, 82, 84))
        im.disc(39.5, 27, 2.0, ORANGE)                           # the small lamp
        im.set(39, 26, (255, 220, 160))
        im.rect(18, 40, 28, 46, (90, 92, 94))                    # a junction box under it
    return im, (22, 73)


def sandbag(im, x, y, w, h, col):
    im.rect(x + 1, y, x + w - 1, y + h, col)
    im.rect(x, y + 1, x + w, y + h - 1, col)
    im.rect(x + 2, y + 1, x + w - 2, y + 2, shade(col, 1.12))
    im.rect(x + 1, y + h - 2, x + w - 1, y + h - 1, shade(col, 0.72))
    im.rect(x + w - 3, y + 1, x + w - 2, y + h - 1, shade(col, 0.85))   # the tied end


def s_heap(time):
    im = sprite_img(52, 42)
    if time == BEFORE:                                           # sandbags and a coil of hose
        hes = (178, 150, 102)
        for k, (x, y) in enumerate(((1, 31), (15, 31), (29, 31), (8, 21), (22, 21), (15, 11))):
            sandbag(im, x, y, 15, 10, jt(hes, k, 0, 1, 0.06))
        for r in (9, 7, 5):                                      # the hose, coiled on its side
            for a in range(0, 360, 4):
                t = math.radians(a)
                im.set(int(42 + r * math.cos(t)), int(33 + r * 0.55 * math.sin(t)), (40, 40, 42))
        for a in range(0, 360, 30):
            t = math.radians(a)
            im.set(int(42 + 9 * math.cos(t)), int(33 + 4.95 * math.sin(t)), ORANGE)
        return im, (26, 41)
    if time == THEN:                                             # sacks of SALT and a drum
        sackc = (226, 222, 206)
        for k, (x, y) in enumerate(((0, 30), (3, 19), (10, 8))):
            sandbag(im, x, y, 26, 11, jt(sackc, k, 0, 2, 0.03))
            text(im, "SALT", x + 2, y + 3, BLACK, 1)
        for y in range(14, 42):                                  # the drum, orange
            for x in range(31, 47):
                f = 0.75 + 0.45 * math.sin((x - 31) / 16 * math.pi)
                c = shade(ORANGE, f)
                if y in (14, 15, 24, 25, 34, 35):
                    c = shade(c, 0.7)
                im.set(x, y, c)
        im.rect(31, 12, 47, 14, (60, 60, 62))
        return im, (26, 41)
    r = random.Random(611)                                       # burst sacks, salt gone brown, rubble
    for _ in range(90):
        x, y = r.uniform(3, 49), r.uniform(18, 41)
        if (x - 26) ** 2 / 520 + (y - 42) ** 2 / 440 > 1:
            continue
        col = r.choice(((140, 128, 104), (122, 112, 96), (156, 146, 124), (104, 96, 84), RUST, (132, 120, 98)))
        im.disc(x, y, r.uniform(1.4, 3.4), col)
    for x0, y0 in ((6, 30), (28, 26)):                           # two sacks split open, slumped
        for y in range(y0, y0 + 9):
            for x in range(x0, x0 + 18):
                if (x - x0 - 9) ** 2 / 81 + (y - y0 - 6) ** 2 / 25 <= 1 and not (x - x0 > 10 and y < y0 + 4):
                    im.set(x, y, jt((170, 158, 132), x, y, 612, 0.08))
        for k in range(6):
            im.set(x0 + 11 + k, y0 + 3 + (k % 2), (96, 86, 70))   # the split
    return im, (26, 41)


def wheel(im, cx, cy, r, tyre, hub):
    im.disc(cx, cy, r, tyre)
    im.disc(cx, cy, r - 2, hub)
    im.disc(cx, cy, 1.5, shade(hub, 0.6))
    for a in range(0, 360, 60):
        t = math.radians(a)
        line(im, cx, cy, cx + (r - 2) * math.cos(t), cy + (r - 2) * math.sin(t), shade(hub, 0.7))


def tank(im, x0, y0, wd, ht, col):
    """A small tank on its side: rounded ends, bands."""
    for y in range(y0, y0 + ht):
        k = (y - y0) / max(1, ht - 1)
        f = 0.7 + 0.5 * math.sin(k * math.pi)
        for x in range(x0, x0 + wd):
            e = min(x - x0, x0 + wd - 1 - x)
            if e < 3 and (abs(y - y0 - ht / 2) > ht / 2 - 1 - e):
                continue
            c = shade(col, f)
            if (x - x0) in (wd // 4, 3 * wd // 4):
                c = shade(c, 0.75)
            im.set(x, y, c)


def s_barrow(time):
    """BEFORE a hand water-cart: a galvanised tank on two wheels, a hose; THEN a spray trolley: a cream tank, an
    orange pump, a lance; NOW the trolley rusted, a wheel off."""
    im = sprite_img(52, 48)
    if time == BEFORE:
        line(im, 34, 24, 51, 14, (150, 116, 76), 2)              # the handle
        line(im, 6, 30, 44, 30, (90, 92, 94), 2)                 # the axle frame
        tank(im, 6, 12, 32, 18, GALV)
        im.rect(18, 9, 24, 12, shade(GALV, 0.8))                 # its filler
        wheel(im, 20, 38, 9, (40, 40, 40), (150, 120, 80))
        line(im, 6, 26, 2, 36, (40, 40, 42), 2)                  # the hose, hanging
        line(im, 2, 36, 6, 44, (40, 40, 42), 2)
        im.rect(42, 30, 44, 47, (90, 92, 94))                    # its stand
        return im, (24, 47)
    if time == THEN:
        fr = ALU
        im.rect(4, 32, 46, 35, fr)
        for x in (5, 43):
            im.rect(x, 20, x + 2, 44, shade(fr, 0.85))
        tank(im, 7, 12, 30, 20, CREAM)
        im.rect(30, 22, 42, 32, ORANGE)                          # the pump
        im.disc(36, 27, 3, shade(ORANGE, 0.7))
        line(im, 42, 24, 50, 6, (60, 60, 62), 1)                 # the lance, up
        im.rect(48, 4, 51, 7, (90, 92, 94))
        line(im, 36, 32, 30, 44, (40, 40, 42), 2)                # the hose
        for x in (8, 42):
            wheel(im, x, 44, 3.5, (30, 30, 30), (120, 122, 124))
        return im, (26, 47)
    fr = mix(ALU, RUST, 0.5)                                     # NOW: tipped on a lost wheel
    im.rect(4, 34, 46, 37, fr)
    im.rect(5, 24, 7, 44, fr)
    im.rect(43, 30, 45, 40, fr)
    tank(im, 8, 18, 30, 18, mix(CREAM, RUST, 0.45))
    im.rect(31, 26, 41, 35, mix(ORANGE, RUST, 0.6))
    for k in range(10):
        im.set(14 + k * 2, 22 + (k % 3), RUST)                   # rust streaks on the tank
    wheel(im, 8, 44, 3.5, (60, 56, 50), (120, 100, 80))
    wheel(im, 46, 46, 3, (60, 56, 50), (120, 100, 80))           # the wheel off, lying by it
    return im, (26, 47)


SPRITES = {"watcher": s_watcher, "heap": s_heap, "barrow": s_barrow}
