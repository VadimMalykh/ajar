"""MAP30's old hall AFTER (tools/ajarend.py, old_hall; PLAN.md, "MAP30: the old hall AFTER, a ruin of Doom's with
MAP01's hall left in it"): MAP01's hall pictures forty years on, each made from MAP01's own (tools/gfx.py hall_walls,
hall_floors), and the pieces where Doom's stone (the IWAD's STONE2, by name in TEXTURES) takes over from them.

  AJ30HW    the hall's wall (AJHW2), 512 by 336: plaster fallen in large patches down to the brick, long cracks, damp
            from the top, soot, the navy dado scuffed and chipped. 512 wide so that its patches do not repeat along a
            wall; laid by its place on the wall (ajarend's line hook: column = the wall's own coordinate mod 512, MAP01's
            coordinates), so that it runs on unbroken from one piece of wall to the next.
  AJ30HS    the gallery's wall (AJHS2), 512 by 176, the same.
  AJ30HF    the gallery's face over the hall (AJHF2), 512 by 160, the same.
  AJ30HP3, AJ30HP5   the hall's wall with MAP01's pictures of GREEN and VIOLET (south wall, x 256..320, 448..512),
            64 by 336: the piece of AJ30HW that stands there, and the picture, dulled, its gilt gone dark; VIOLET's hangs
            askew with its glass cracked.
  AJ30HT4, AJ30HT3   the gallery's wall with YELLOW and GREEN (north wall, x 192..256, 512..576), 64 by 176.
  AJ30HX    TEXTURES: the hall's south wall where the plaster ends (x 512..576): Doom's STONE2, and over it the aged
            wall (patch AJ30HXO) broken off along a ragged line with brick behind it. 64 by 336.
  AJ30HY    the same for the gallery's north wall (x 576..640), 64 by 176 (patch AJ30HYO).
  AJ30HZ    the same for the gallery's face (x 416..480), 64 by 160 (patch AJ30HZO).
  AJ30HE    TEXTURES: the pit's north wall, 128 by 544: STONE2 above the hall's floor, the pit's cellar stone (AJPW1)
            below it.
  AJ30HG    the slate flags (AJHG4) cracked, chipped, two missing down to the earth, 256 by 256.
  AJ30HR    the runner (AJHR3) faded, frayed at its two edges (rows 26..37: the runner's cells lie y 288..352, both
            edges at 32 of a flat's 64), holed, 256 by 64 (along x).
  AJ30HQ    the same turned for the runner's cells x 352..416 (columns 26..37), 64 by 256.
  AJ30HC    the hall's ceiling (AJCEIL) stained, its lamp dead, 128 by 128.
  AJ30HL    the light strip (AJLITE) dead and grimed, a pane broken, 64 by 64.
  AJ30HU    rubble of the hall: broken brick and fallen plaster on dust (a flat), 128 by 128.
  AJ30HV    the same seen from the side (the heap's and the rubble's faces, the gallery's broken edge), 128 by 64.
  AJ30HB    a fallen piece of the hall's wall seen from its side: terracotta over a strip of navy, brick at its broken
            foot, 128 by 64 (the blocks on the mound).
Every name begins AJ30H. Drawn, not noise: each patch of fallen plaster has its bare plaster round it, its lit lower rim
and the shadow under its upper one; the brick behind is coursed brick.
"""
import math
import random

from gfx import Img, unpng, shade, hang_picture, DOOR_COLOURS

W = 512                                     # the wide pictures' period, along a wall
STONE = "STONE2"                            # Doom's stone (the IWAD's), 128 by 128
# MAP01's places of the pictures and of the transitions (ajarend.py uses the same): (x1, x2) along the wall
HALL_PICS = {3: (256, 320), 5: (448, 512)}             # the south wall (y 0): the wall runs -x (its column is -x)
GALLERY_PICS = {4: (192, 256), 3: (512, 576)}          # the gallery's north wall (y 832): runs +x
HALL_END = (512, 576)                                  # AJ30HX on the south wall
GALLERY_END = (576, 640)                               # AJ30HY on the gallery's north wall
FACE_END = (416, 480)                                  # AJ30HZ on the gallery's face (y 640), the hall's side runs +x
TERRA, NAVY, CREAM = (178, 88, 58), (38, 46, 80), (226, 214, 190)
PLASTER = (206, 196, 178)                   # bare lime plaster
BRICK = (150, 72, 52)
MORTAR = (128, 118, 102)
DUST = (124, 114, 100)
DAMP = (96, 80, 52)


# --- small tools -----------------------------------------------------------------------------------------------------
def mix(a, b, f):
    return tuple(int(round(a[i] + (b[i] - a[i]) * f)) for i in range(3))


def h32(*k):
    """A fixed pseudo-random number in [0, 1) from integers."""
    v = 2166136261
    for n in k:
        v = ((v ^ (n & 0xFFFFFFFF)) * 16777619) & 0xFFFFFFFF
        v ^= v >> 13
        v = (v * 0x5BD1E995) & 0xFFFFFFFF
    v ^= v >> 15
    return v / 4294967296.0


def vnoise(x, y, seed, px, py=0):
    """Smooth value noise at (x, y) on a lattice of 1, wrapping every px across (and py down when given)."""
    x0, y0 = math.floor(x), math.floor(y)
    fx, fy = x - x0, y - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)

    def g(i, j):
        return h32(i % px if px else i, j % py if py else j, seed)
    a = g(x0, y0) + (g(x0 + 1, y0) - g(x0, y0)) * fx
    b = g(x0, y0 + 1) + (g(x0 + 1, y0 + 1) - g(x0, y0 + 1)) * fx
    return a + (b - a) * fy


def fbm(x, y, seed, period, cell, oct=3, py=0):
    """Fractal noise in [0, 1): about `cell` pixels to the lattice, wrapping every `period` pixels across (and `py`
    down when given; 0: no wrap). The lattice is fitted so that a whole number of cells makes the period."""
    t, amp, tot = 0.0, 1.0, 0.0
    for o in range(oct):
        c = cell / (2 ** o)
        nx = max(1, int(round(period / c))) if period else 0
        ny = max(1, int(round(py / c))) if py else 0
        cx = period / nx if period else c
        cy = py / ny if py else cx
        t += amp * vnoise(x / cx, y / cy, seed + 31 * o, nx, ny)
        tot += amp
        amp *= 0.5
    return t / tot


def tile_x(im, w):
    """im (64 wide) repeated across to w."""
    out = Img(w, im.h)
    for y in range(im.h):
        for x in range(w):
            out.px[y * w + x] = list(im.px[y * im.w + x % im.w])
    return out


def crop(im, x0, w):
    out = Img(w, im.h)
    for y in range(im.h):
        for x in range(w):
            out.px[y * w + x] = list(im.px[y * im.w + (x0 + x) % im.w])
    return out


def get(im, x, y):
    return tuple(im.px[y * im.w + x][:3])


def put(im, x, y, c):
    im.px[y * im.w + x] = list(c) + [255]


def brick_at(x, y, seed, course=6, length=16):
    """Coursed brick: courses `course` high (its lowest row mortar), bricks `length` long (their last column
    mortar), every other course set over by half. Each brick its own fired colour, a few dark, one now and then gone
    (a dark hole, its lower edge lit); the mortar raked back, the faces rough and dusty."""
    row = y // course
    off = (length // 2) * (row % 2)
    col = (x + off) // length
    if h32(col, row, seed, 5) < 0.018:                         # a brick gone: the mortar bed behind it in shadow
        return shade((70, 54, 44), 0.55 + 0.35 * (y % course) / course)
    if y % course == course - 1 or (x + off) % length == length - 1:
        return shade(MORTAR, 0.62 + 0.2 * h32(x, y, seed, 7))
    k = h32(col, row, seed)
    c = mix(BRICK, (108, 50, 38), k) if k < 0.7 else mix(BRICK, (170, 100, 70), (k - 0.7) / 0.3)
    if h32(col, row, seed, 3) < 0.08:
        c = shade(c, 0.62)                                      # an overburnt one
    if y % course == 0:
        c = shade(c, 1.1)                                       # its top arris catches the light
    c = mix(c, DUST, 0.22)
    return shade(c, 0.78 + 0.16 * h32(x, y, seed, 11))


def wrapd(a, b, period):
    d = (a - b) % period
    return d - period if d > period / 2 else d


def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


# --- a patch of fallen plaster -----------------------------------------------------------------------------------------
class Patch:
    """An irregular hole in the plaster, an outline of 9 to 15 corners at uneven distances from (cx, cy) (rx, ry its
    half sizes), its edge broken small by noise: inside it the brick shows; round it a narrow, uneven band of bare
    lime plaster (the paint gone a little further than the plaster), here and there nothing."""

    def __init__(self, cx, cy, rx, ry, seed, period):
        self.cx, self.cy, self.rx, self.ry, self.seed, self.period = cx, cy, rx, ry, seed, period
        rnd = random.Random(seed)
        n = rnd.randrange(9, 16)
        angs = sorted((k + rnd.uniform(-0.35, 0.35)) * 2 * math.pi / n for k in range(n))
        self.poly = []
        for a in angs:
            r = rnd.uniform(0.62, 1.12) if rnd.random() > 0.18 else rnd.uniform(0.35, 0.6)     # now and then a notch
            self.poly.append((rx * r * math.cos(a), ry * r * math.sin(a)))

    def sd(self, x, y):
        """Signed distance to the outline (< 0 inside), the point shaken by small noise first: a broken edge."""
        dx = wrapd(x, self.cx, self.period) + 3.2 * (fbm(x, y, self.seed + 1, self.period, 6, 2) - 0.5) * 2
        dy = (y - self.cy) + 3.2 * (fbm(x, y, self.seed + 2, self.period, 6, 2) - 0.5) * 2
        inside, d = False, 1e9
        n = len(self.poly)
        for i in range(n):
            (ax, ay), (bx, by) = self.poly[i], self.poly[(i + 1) % n]
            if (ay > dy) != (by > dy) and dx < ax + (dy - ay) * (bx - ax) / (by - ay):
                inside = not inside
            d = min(d, seg_dist(dx, dy, ax, ay, bx, by))
        return -d if inside else d

    def ringw(self, x, y):
        """How wide the bare plaster is here: 0 to about 5."""
        return max(0.0, 7.0 * fbm(x, y, self.seed + 4, self.period, 10, 2) - 1.6)


def fall(im, patches, seed, period):
    """Draws the patches on im: brick inside (dusty, smears of plaster left on it near the edge), the shadow under the
    upper rim, the lit lower rim (the plaster's broken face), the bare plaster round, a dark hairline outside."""
    h = im.h
    sd = [[1e9] * im.w for _ in range(h)]
    rw = [[0.0] * im.w for _ in range(h)]
    for p in patches:
        y1, y2 = max(0, int(p.cy - p.ry * 1.3) - 8), min(h, int(p.cy + p.ry * 1.3) + 9)
        for y in range(y1, y2):
            for xx in range(int(p.cx - p.rx * 1.3) - 8, int(p.cx + p.rx * 1.3) + 9):
                x = xx % im.w
                d = p.sd(xx, y)
                if d < sd[y][x]:
                    sd[y][x] = d
                    rw[y][x] = p.ringw(xx, y)

    def ins(x, y):
        return 0 <= y < h and sd[y][x % im.w] < 0
    for y in range(h):
        for x in range(im.w):
            d = sd[y][x]
            if d < 0:
                c = brick_at(x, y, seed)
                if d > -5 and fbm(x, y, seed + 6, period, 3, 2) > 0.62:
                    c = shade(mix(PLASTER, c, 0.3), 0.85)                    # plaster left on the brick
                for k in range(1, 7):                                         # the shadow under the rim above
                    if not ins(x, y - k):
                        c = shade(c, 0.42 + 0.09 * (k - 1))
                        break
                if not ins(x + 1, y):
                    c = shade(c, 0.8)
                put(im, x, y, c)
            elif d < rw[y][x]:
                c = mix(PLASTER, get(im, x, y), 0.25)
                c = shade(c, 0.8 + 0.14 * fbm(x, y, seed + 3, period, 4, 2))
                if ins(x, y - 1) or ins(x, y - 2):
                    c = shade(mix(c, (242, 236, 220), 0.55), 1.06)               # its broken face, lit from above
                elif ins(x, y + 1):
                    c = shade(c, 0.58)
                put(im, x, y, c)
            elif d < rw[y][x] + 1.2:
                c = shade(get(im, x, y), 0.68)                                   # the paint's lifted edge
                if ins(x, y - 1) or ins(x, y - 2) or ins(x, y - 3):
                    c = shade(mix(PLASTER, c, 0.4), 1.1)
                put(im, x, y, c)


def crack(im, x, y, length, seed, period, down=True, avoid=None):
    """A long crack: a wandering dark line, a lit edge under it, a branch now and then."""
    rnd = random.Random(seed)
    a = math.pi / 2 + rnd.uniform(-0.7, 0.7) if down else rnd.uniform(-0.4, 0.4) + rnd.choice((0, math.pi))
    fx, fy = float(x), float(y)
    for i in range(length):
        a += rnd.uniform(-0.35, 0.35)
        if down:
            a = min(max(a, math.pi / 2 - 1.1), math.pi / 2 + 1.1)
        fx += math.cos(a)
        fy += math.sin(a)
        ix, iy = int(round(fx)) % period, int(round(fy))
        if not 0 <= iy < im.h - 1:
            break
        if avoid and avoid(ix, iy):
            continue
        put(im, ix, iy, shade(get(im, ix, iy), 0.48))
        if i % 3:
            jx = (ix + 1) % period
            put(im, jx, iy + 1, shade(get(im, jx, iy + 1), 1.12))
        if rnd.random() < 0.02 and length - i > 20:
            crack(im, ix, iy, (length - i) // 2, seed + i, period, down, avoid)


# --- forty years on a painted wall ------------------------------------------------------------------------------------
def weather(im, seed, period, dado=None, damp=(40, 90), soot=0.35):
    """Dust and a dulled colour over all; damp run down from the top in tongues with a tide line; soot from the
    ceiling down; the dado (rows dado[0]..dado[1]) scuffed and chipped down to the plaster."""
    h = im.h
    rnd = random.Random(seed)
    streaks = [(rnd.randrange(period), rnd.uniform(4, 14), rnd.randrange(damp[0], damp[1] + 110)) for _ in range(12)]
    for x in range(im.w):
        d = damp[0] + (damp[1] - damp[0]) * fbm(x, 0, seed + 1, period, 48, 3) ** 1.5
        for tx, tw, tl in streaks:
            dx = abs(wrapd(x, tx, period))
            if dx < tw:
                d = max(d, tl * (1 - (dx / tw) ** 2) ** 0.7 * (0.9 + 0.1 * fbm(x, tx, seed, period, 3, 1)))
        for y in range(h):
            c = get(im, x, y)
            grey = sum(c) / 3
            c = mix(c, (grey, grey, grey), 0.22)                      # dulled
            c = mix(c, DUST, 0.14)
            m = fbm(x, y, seed + 2, period, 40, 3)
            c = shade(c, 0.8 + 0.3 * m)                               # mottled
            f = fbm(x, y, seed + 6, period, 18, 2)
            if f > 0.6:
                c = mix(c, (186, 170, 150), (f - 0.6) * 0.9)          # paint faded pale in places
            if y < d:                                                 # damp
                k = 0.36 * (1 - y / max(1, d)) ** 0.8 + 0.1 + 0.12 * fbm(x, y, seed + 5, period, 8, 2)
                c = mix(c, DAMP, k)
            elif y < d + 2:
                c = shade(c, 0.66)                                    # its tide line
            elif y < d + 6:
                c = shade(c, 1.04)
            c = shade(c, 1 - soot * max(0.0, 1 - y / (h * 0.55)) ** 1.5)    # soot from the ceiling
            put(im, x, y, c)
    if dado:
        y1, y2 = dado
        for _ in range(int(im.w * 0.16)):                             # chips down to the plaster, most on the rail
            cx = rnd.randrange(im.w)
            cy = rnd.choice((y1 + rnd.randrange(0, 4), rnd.randrange(y1, y2), y2 - rnd.randrange(1, 6)))
            r = rnd.uniform(0.8, 2.6)
            for yy in range(int(cy - r) - 1, int(cy + r) + 2):
                for xx in range(int(cx - r) - 1, int(cx + r) + 2):
                    if 0 <= yy < h and (xx - cx) ** 2 + ((yy - cy) * 1.3) ** 2 <= r * r * (0.7 + 0.6 * h32(xx, yy, seed)):
                        put(im, xx % im.w, yy, shade(PLASTER, 0.8 + 0.15 * h32(xx, yy, seed, 2)))
        for _ in range(int(im.w * 0.1)):                              # scuffs: pale streaks along it
            cx, cy, n = rnd.randrange(im.w), rnd.randrange(y1 + 8, y2 - 2), rnd.randrange(5, 22)
            for k in range(n):
                x = (cx + k) % im.w
                put(im, x, cy, mix(get(im, x, cy), (150, 150, 160), 0.35))


def aged_wall(base, seed, patches, cracks, dado, damp, picture_rows=None, clear=()):
    """MAP01's 64 wide picture `base` across W, forty years on. `patches`: (cx, cy, rx, ry) of the plaster fallen;
    `cracks`: (x, y, length); `clear`: column ranges (x1, x2) where a picture hangs, kept whole in `picture_rows`."""
    im = tile_x(base, W)
    weather(im, seed, W, dado=dado, damp=damp)
    ps = [Patch(cx, cy, rx, ry, seed + 100 + k, W) for k, (cx, cy, rx, ry) in enumerate(patches)]
    fall(im, ps, seed + 7, W)

    def avoid(x, y):
        if any(p.sd(x, y) < 6 for p in ps):
            return True
        return picture_rows and picture_rows[0] <= y < picture_rows[1] and any(a <= x < b for a, b in clear)
    for k, (x, y, n) in enumerate(cracks):
        crack(im, x, y, n, seed + 300 + k, W, avoid=avoid)
    return im


def pic_cols(x1, x2, runs_minus):
    """The first column of the wide picture that a 64 long piece of wall x1..x2 shows (ajarend's hook: a wall that runs
    -x shows column -x, one that runs +x column x)."""
    return (-x2) % W if runs_minus else x1 % W


def aged_picture(pic, tall, colour, seed, askew=0.0, cracked=False):
    """MAP01's framed picture of a door (gfx.hang_picture), forty years on, over the aged wall `pic`."""
    clean = Img(64, tall, (0, 0, 0, 0))
    clean.px = [[0, 0, 0, 0] for _ in range(64 * tall)]
    hang_picture(clean, tall, DOOR_COLOURS[colour])
    top = tall - 124
    rnd = random.Random(seed)
    cx, cy = 31.0, top + 40.0
    ca, sa = math.cos(askew), math.sin(askew)
    for y in range(max(0, top - 8), min(tall, top + 90)):
        for x in range(64):
            # sample the clean picture turned by `askew` about its hook
            sx = cx + (x - cx) * ca + (y - top + 2) * sa
            sy = top - 2 + (y - top + 2) * ca - (x - cx) * sa
            ix, iy = int(round(sx)), int(round(sy))
            if not (0 <= ix < 64 and 0 <= iy < tall):
                continue
            p = clean.px[iy * 64 + ix]
            if p[3] == 0:
                continue
            c = tuple(p[:3])
            is_shadow = c == (60, 56, 52)
            if is_shadow:
                put(pic, x, y, shade(get(pic, x, y), 0.6))
                continue
            gilt = c[0] > 100 and c[1] > 70 and c[2] < 100 and c[0] - c[2] > 60
            if gilt:
                c = mix(c, (88, 70, 40), 0.55)                         # the gilt gone dark
            else:
                grey = sum(c) / 3
                c = mix(c, (grey, grey, grey), 0.3)
                c = mix(c, DUST, 0.18)
            c = shade(c, 0.86 + 0.12 * h32(x, y, seed))
            put(pic, x, y, c)
    # the glass: a dull sheen, and on the cracked one its cracks from a knock
    if cracked:
        ox, oy = 26 + rnd.randrange(8), top + 22 + rnd.randrange(14)
        for k in range(6):
            a = rnd.uniform(0, 2 * math.pi)
            for t in range(4, 26):
                x, y = int(round(ox + t * math.cos(a))), int(round(oy + t * math.sin(a)))
                if 14 <= x < 49 and top + 6 <= y < top + 70:
                    put(pic, x, y, mix(get(pic, x, y), (200, 204, 210), 0.55))
    # a smear of dust along the frame's top
    for x in range(10, 54):
        y = top + int(round((x - 31) * math.tan(askew)))
        if 0 <= y < tall:
            put(pic, x, y, mix(get(pic, x, y), (150, 140, 120), 0.5))
    return pic


def broken_end(wide, x0, stone_shift, seed, side):
    """The overlay for a transition piece: 64 columns of the aged picture `wide` from column x0, the plaster broken off
    along a ragged line that runs down across the piece, brick in a band behind the line, nothing (Doom's stone)
    beyond it. `side` 1: the aged wall is on the piece's left (its first columns), -1 on its right."""
    h = wide.h
    im = Img(64, h, (0, 0, 0, 0))
    im.px = [[0, 0, 0, 0] for _ in range(64 * h)]
    rnd = random.Random(seed)
    # the plaster's edge: from about column 44 at the top to about 14 at the foot, ragged; the brick 6 to 16 past it
    for y in range(h):
        t = y / h
        e = 44 - 30 * t + 10 * (fbm(0, y, seed, 0, 22, 3) - 0.5) * 2 + 4 * math.sin(y / 9.0 + seed)
        b = e + 7 + 9 * fbm(3, y, seed + 1, 0, 14, 2) + (6 if (y // 6) % 3 == 0 else 0)
        for i in range(64):
            x = i if side == 1 else 63 - i
            if i < e:
                c = get(wide, (x0 + x) % wide.w, y)
                if i > e - 2.5:
                    c = mix(PLASTER, c, 0.3)                             # the bare plaster at its edge
                    if i > e - 1.2:
                        c = shade(c, 0.6)
                put(im, x, y, c)
            elif i < b:
                c = brick_at(x + x0, y, seed + 5)
                if i < e + 2:
                    c = shade(c, 0.55)                                   # in the plaster's shadow
                elif i > b - 2:
                    c = shade(c, 0.7)                                    # its own broken end
                put(im, x, y, c)
    return im


def flags(base, seed):
    """AJ30HG: MAP01's slate flags (64, five flags) laid 4 by 4 over 256, forty years on."""
    N = 256
    im = Img(N, N)
    rnd = random.Random(seed)
    # MAP01's flags in each 64 (AJHG4): their boxes
    boxes = ((0, 0, 64, 20), (0, 20, 28, 44), (28, 20, 64, 44), (0, 44, 40, 64), (40, 44, 64, 64))
    slate = (72, 78, 90)
    earth = (64, 52, 40)
    for ty in range(4):
        for tx in range(4):
            for k, (x1, y1, x2, y2) in enumerate(boxes):
                X1, Y1, X2, Y2 = tx * 64 + x1, ty * 64 + y1, tx * 64 + x2, ty * 64 + y2
                f = rnd.choice((0.8, 0.88, 0.95, 1.0, 1.06))
                gone = (tx, ty, k) in ((1, 2, 2), (3, 0, 3))
                cracked = rnd.random() < 0.3
                cx = rnd.randrange(X1 + 4, X2 - 4)
                for y in range(Y1, Y2):
                    for x in range(X1, X2):
                        edge = x in (X1, X2 - 1) or y in (Y1, Y2 - 1)
                        if gone:
                            c = shade(earth, 0.8 + 0.3 * fbm(x, y, seed + 5, N, 6, 2, N))
                            if y < Y1 + 3 or x < X1 + 3:
                                c = shade(c, 0.6)                        # the next flags' shadow on the earth
                            if h32(x, y, seed) < 0.05:
                                c = (96, 90, 80)                        # grit
                        elif edge:
                            c = shade((88, 84, 76), 0.8 + 0.25 * h32(x, y, seed, 1))       # dirt in the joints
                        else:
                            c = shade(slate, f * (0.9 + 0.16 * fbm(x, y, seed + 2, N, 10, 3, N)))
                            if y == Y1 + 1:
                                c = shade(c, 1.15)
                        put(im, x, y, c)
                if cracked and not gone:
                    fx, fy = float(cx), float(Y1 + 1)
                    a = math.pi / 2 + rnd.uniform(-0.6, 0.6)
                    while Y1 < fy < Y2 - 1 and X1 < fx < X2 - 1:
                        put(im, int(fx), int(fy), (36, 38, 44))
                        put(im, int(fx) + 1, int(fy), shade(get(im, int(fx) + 1, int(fy)), 1.12))
                        a += rnd.uniform(-0.3, 0.3)
                        fx += math.cos(a)
                        fy += math.sin(a)
                # a chipped corner
                if rnd.random() < 0.4 and not gone:
                    ccx, ccy = rnd.choice(((X1 + 1, Y1 + 1), (X2 - 2, Y1 + 1), (X1 + 1, Y2 - 2), (X2 - 2, Y2 - 2)))
                    for y in range(ccy - 4, ccy + 5):
                        for x in range(ccx - 4, ccx + 5):
                            if X1 <= x < X2 and Y1 <= y < Y2 and abs(x - ccx) + abs(y - ccy) < 4 + 2 * h32(x, y, seed):
                                put(im, x, y, shade((70, 62, 54), 0.9))
    # dust over all, thicker in drifts
    for y in range(N):
        for x in range(N):
            m = fbm(x, y, seed + 8, N, 48, 3, N)
            put(im, x, y, mix(get(im, x, y), (112, 106, 96), 0.1 + 0.28 * max(0, m - 0.45)))
    return im


def runner(seed, along_x=True):
    """AJ30HR (along x, 256 by 64) / AJ30HQ (along y, 64 by 256): the plain navy runner (AJHR3) faded and worn,
    frayed at its two edges, which both lie at 32 of the flat's 64 across; holed down to the flags."""
    L, A = 256, 64
    out = Img(L, A) if along_x else Img(A, L)
    rnd = random.Random(seed)
    navy = (38, 46, 80)
    faded = (72, 76, 98)
    holes = [(rnd.randrange(L), rnd.choice((rnd.randrange(4, 22), rnd.randrange(42, 60))), rnd.uniform(3, 7))
             for _ in range(3)]
    for s in range(L):                                   # s along, a across
        e1 = 32 + 2 + int(4 * fbm(s, 0, seed + 1, L, 8, 2))       # the south edge's fraying: rows 32..e1
        e2 = 32 - 2 - int(4 * fbm(s, 9, seed + 2, L, 8, 2))       # the north edge's: e2..31
        for a in range(A):
            w = fbm(s, a, seed + 3, L, 24, 3, A)
            c = mix(navy, faded, 0.45 + 0.4 * w)                    # faded, more where it was walked
            if abs(a - 32) < 22 and abs(a - 32) > 0:
                pass
            # the threads of the weave, across
            if (s + (a // 2)) % 4 == 0:
                c = shade(c, 0.92)
            # the edges: a binding gone, frayed threads, the flags showing between them
            if e2 <= a < e1:
                if (a == 31 or a == 32) or h32(s, a, seed) < 0.45:
                    c = shade((72, 78, 90), 0.85 + 0.2 * h32(s, a, seed, 4))     # the slate under it
                else:
                    c = shade(faded, 0.8)                                       # a loose thread
            elif a in (e1, e2 - 1):
                c = shade(c, 0.7)
            for hx, ha, hr in holes:
                d = math.hypot(wrapd(s, hx, L), (a - ha) * 1.2)
                if d < hr:
                    c = shade((72, 78, 90), 0.8 + 0.25 * h32(s, a, seed, 5))
                elif d < hr + 1.5:
                    c = shade(faded, 0.75)                                      # its frayed rim
            c = mix(c, DUST, 0.12)
            if along_x:
                put(out, s, a, c)
            else:
                put(out, a, s, c)
    return out


def ceiling(base, seed):
    """AJ30HC: AJCEIL (64) laid 2 by 2, stained, its lamp dead."""
    im = Img(128, 128)
    for y in range(128):
        for x in range(128):
            c = get(base, x % 64, y % 64)
            if c[0] > 220 and c[1] > 220:
                c = (70, 68, 64) if (x + y) % 7 else (56, 54, 50)           # the lamp, dead
            m = fbm(x, y, seed, 128, 32, 3, 128)
            c = mix(c, (80, 72, 58), 0.15 + 0.4 * max(0, m - 0.5))          # water stains
            c = shade(c, 0.72)
            put(im, x, y, c)
    return im


def dead_strip(base, seed):
    """AJ30HL: AJLITE with its panes dark and grimed, one broken."""
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            c = get(base, x, y)
            if c[0] > 200:
                c = mix((66, 64, 58), (90, 86, 76), fbm(x, y, seed, 64, 16, 2, 64))
                if x > 34 and 10 < y < 40 and h32(x // 3, y // 3, seed) < 0.6:
                    c = (28, 26, 24)                                       # the broken pane
            else:
                c = shade(c, 0.6)
            put(im, x, y, c)
    return im


def rubble_flat(seed):
    """AJ30HU: broken brick, lumps of plaster (some still painted terracotta, cream, navy) on dust."""
    N = 128
    im = Img(N, N)
    rnd = random.Random(seed)
    for y in range(N):
        for x in range(N):
            put(im, x, y, shade((96, 88, 76), 0.78 + 0.3 * fbm(x, y, seed, N, 12, 3, N)))
    kinds = [BRICK, BRICK, BRICK, (128, 60, 44), PLASTER, TERRA, CREAM, NAVY, (150, 140, 124), (150, 140, 124)]
    for _ in range(150):
        cx, cy = rnd.randrange(N), rnd.randrange(N)
        c = shade(mix(rnd.choice(kinds), DUST, 0.38), 0.82)
        r = rnd.uniform(2, 7)
        ang = rnd.uniform(0, math.pi)
        ex = rnd.uniform(0.5, 1)
        sides = rnd.randrange(4, 7)
        for yy in range(int(cy - r) - 1, int(cy + r) + 2):
            for xx in range(int(cx - r) - 1, int(cx + r) + 2):
                dx, dy = wrapd(xx, cx, N), wrapd(yy, cy, N)
                u = dx * math.cos(ang) + dy * math.sin(ang)
                v = (-dx * math.sin(ang) + dy * math.cos(ang)) / ex
                a = math.atan2(v, u)
                lim = r * math.cos(math.pi / sides) / math.cos((a % (2 * math.pi / sides)) - math.pi / sides)
                d = math.hypot(u, v)
                if d < lim:
                    lit = 1.15 if dy < -r * 0.3 else 0.78 if dy > r * 0.4 else 1.0
                    put(im, xx % N, yy % N, shade(c, lit * (0.85 + 0.2 * h32(xx, yy, seed))))
                elif d < lim + 1.2 and dy > 0:
                    put(im, xx % N, yy % N, shade(get(im, xx % N, yy % N), 0.6))        # its shadow
    return im


def rubble_side(seed):
    """AJ30HV: a heap's face: lumps of brick and plaster packed with dust, darker gaps between."""
    im = Img(128, 64)
    rnd = random.Random(seed)
    for y in range(64):
        for x in range(128):
            put(im, x, y, shade((70, 62, 54), 0.7 + 0.3 * fbm(x, y, seed, 128, 10, 2, 64)))
    kinds = [BRICK, BRICK, (128, 60, 44), PLASTER, TERRA, CREAM, NAVY, (140, 130, 116), (140, 130, 116)]
    for _ in range(110):
        cx, cy = rnd.randrange(128), rnd.randrange(64)
        w, h = rnd.randrange(5, 16), rnd.randrange(3, 8)
        c = shade(mix(rnd.choice(kinds), DUST, 0.35), 0.8)
        sl = rnd.uniform(-0.3, 0.3)
        for yy in range(cy, cy + h):
            for xx in range(cx, cx + w):
                x, y = xx % 128, yy % 64
                if h32(xx, yy, seed) < 0.06:
                    continue
                f = 1.15 if yy == cy else 0.7 if yy == cy + h - 1 else 0.95
                put(im, (x + int(sl * (yy - cy))) % 128, y, shade(c, f * (0.85 + 0.2 * h32(x, y, seed, 2))))
    return im


def block_side(seed):
    """AJ30HB: the side of a fallen piece of the hall's wall: its broken top (lit), terracotta, the navy dado's strip
    with its cream rail, brick at its broken foot."""
    im = Img(128, 64)
    for y in range(64):
        for x in range(128):
            top = 3 + int(4 * fbm(x, 0, seed, 128, 12, 2))
            foot = 50 + int(8 * fbm(x, 5, seed + 1, 128, 14, 2))
            if y < top:
                c = shade(PLASTER, 1.05) if y == top - 1 else brick_at(x, y, seed)
            elif y < 24:
                c = TERRA
            elif y < 27:
                c = CREAM if y != 26 else shade(CREAM, 0.6)
            elif y < foot:
                c = NAVY
            else:
                c = brick_at(x, y, seed + 2)
            m = fbm(x, y, seed + 3, 128, 20, 3)
            c = shade(mix(c, DUST, 0.2), 0.8 + 0.25 * m)
            put(im, x, y, c)
    crack(im, 30, 4, 60, seed + 9, 128)
    crack(im, 96, 2, 50, seed + 10, 128)
    return im


def composite(name, w, h, patches):
    body = "".join(f'\tPatch "{p}", {x}, {y}\n' for p, x, y in patches)
    return f'WallTexture "{name}", {w}, {h}\n{{\n{body}}}\n'


def stone_patches(w, h, shift):
    """STONE2 laid over a w by h texture, its column 0 at `shift` (a negative shift starts inside STONE2)."""
    out = []
    for y in range(0, h, 128):
        x = shift % 128 - 128 if shift % 128 else 0
        while x < w:
            out.append((STONE, x, y))
            x += 128
    return out


# --- the pictures ------------------------------------------------------------------------------------------------------
# the wall's rows (AJHW2, 336 high): the cream frieze 0..66, the terracotta 72..258, the cream rail 264..270, the navy
# dado 270..326, the skirting 326..336. Pictures hang 48..124 over the floor: rows 212..288.
HALL_PATCHES = [(124, 136, 54, 62), (330, 110, 40, 48), (420, 196, 44, 66), (300, 240, 22, 14), (470, 40, 34, 24),
                (236, 36, 42, 28), (60, 300, 16, 10)]
HALL_CRACKS = [(140, 4, 160), (360, 70, 120), (60, 260, 80), (450, 120, 140), (270, 10, 90), (20, 90, 70)]
# the gallery's wall (AJHS2, 176): the frieze 0..66, terracotta 76..98, the rail, the dado 110..166; pictures 52..128
GALLERY_PATCHES = [(126, 70, 40, 40), (330, 88, 30, 38), (430, 30, 26, 20), (260, 150, 20, 12)]
GALLERY_CRACKS = [(150, 2, 100), (300, 20, 80), (480, 60, 60)]
# the face (AJHF2, 160): its cap 0..8, terracotta 8..82, rail, dado 94..150
FACE_PATCHES = [(70, 50, 38, 30), (250, 40, 26, 34), (390, 76, 40, 26), (160, 120, 16, 10)]
FACE_CRACKS = [(40, 10, 70), (300, 20, 90), (460, 30, 60)]


def make(out):
    hw = unpng(out["textures/AJHW2.png"])
    hs = unpng(out["textures/AJHS2.png"])
    hf = unpng(out["textures/AJHF2.png"])
    clear = ((0, 64), (192, 256))                          # pic_cols of every picture (see HALL_PICS, GALLERY_PICS)
    for c, (a, b) in HALL_PICS.items():
        assert any(x1 == pic_cols(a, b, True) for x1, _ in clear)
    for c, (a, b) in GALLERY_PICS.items():
        assert any(x1 == pic_cols(a, b, False) for x1, _ in clear)
    wall = aged_wall(hw, 3001, HALL_PATCHES, HALL_CRACKS, (270, 326), (46, 110), (204, 296), clear)
    gal = aged_wall(hs, 3002, GALLERY_PATCHES, GALLERY_CRACKS, (110, 166), (40, 86), (44, 136), clear)
    face = aged_wall(hf, 3003, FACE_PATCHES, FACE_CRACKS, (94, 150), (6, 30))
    out["textures/AJ30HW.png"] = wall.png()
    out["textures/AJ30HS.png"] = gal.png()
    out["textures/AJ30HF.png"] = face.png()
    for c, (a, b) in HALL_PICS.items():
        pic = aged_picture(crop(wall, pic_cols(a, b, True), 64), 336, c, 3100 + c, askew=0.07 if c == 5 else 0.0,
                           cracked=c == 5)
        out[f"textures/AJ30HP{c}.png"] = pic.png()
    for c, (a, b) in GALLERY_PICS.items():
        pic = aged_picture(crop(gal, pic_cols(a, b, False), 64), 176, c, 3200 + c, askew=-0.03 if c == 4 else 0.0)
        out[f"textures/AJ30HT{c}.png"] = pic.png()
    # where the plaster ends and Doom's stone begins
    tex = ["\n// MAP30's old hall (tools/gfx_oldhall.py): where Doom's stone (the IWAD's STONE2) takes over from MAP01's "
           "hall forty years on\n"]
    for name, wide, (a, b), minus, side in (("AJ30HX", wall, HALL_END, True, -1), ("AJ30HY", gal, GALLERY_END, False, 1),
                                            ("AJ30HZ", face, FACE_END, False, 1)):
        x0 = pic_cols(a, b, minus)
        # the stone's column at the piece's column 0: as the hook lays STONE2 on the wall next to it
        s0 = (-b) % 128 if minus else a % 128
        over = broken_end(wide, x0, s0, 3300 + a, side)
        out[f"patches/{name}O.png"] = over.png()
        tex.append(composite(name, 64, wide.h, stone_patches(64, wide.h, -s0) + [(f"{name}O", 0, 0)]))
    pit = [(STONE, 0, y) for y in (0, 128, 256)] + [("AJPW1", x, 352) for x in (0, 64)]
    tex.append(composite("AJ30HE", 128, 544, pit))
    out["flats/AJ30HG.png"] = flags(unpng(out["flats/AJHG4.png"]), 3401).png()
    out["flats/AJ30HR.png"] = runner(3402, True).png()
    out["flats/AJ30HQ.png"] = runner(3403, False).png()
    out["flats/AJ30HC.png"] = ceiling(unpng(out["flats/AJCEIL.png"]), 3404).png()
    out["flats/AJ30HL.png"] = dead_strip(unpng(out["flats/AJLITE.png"]), 3405).png()
    out["flats/AJ30HU.png"] = rubble_flat(3406).png()
    out["textures/AJ30HV.png"] = rubble_side(3407).png()
    out["textures/AJ30HB.png"] = block_side(3408).png()
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + "".join(tex).encode()
