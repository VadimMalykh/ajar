"""The bench machines' pictures (tools/rig_body.py: their bodies), the clock department's rigs: small brothers of
Machine 7 (MAP21's and MAP25's: tools/gfx_longrun.py, "the machine"), drawn with its own helpers in its bands and
colours: an aluminium cap rail, a dark vent, a cream band, the grey-blue body, an aluminium rail, the black plinth; lamps
in dark panels, a scope, reels, white and orange keys, louvres. On the head over the mouth the rig's white enamel plate.
MAP23's stock rigs 3, 4 and 5 (PLAN.md, "MAP23: the keepers' story and the stock rigs"); another map's rig: its plate
into PLATES, its map calls rig_body.body.

Each name ends in the time: T new, N dead: the same drawing with every element dead and Machine 7's ruin over it
(gfx_longrun.ruin), then rust drawn through the paint; the mouth shut by a shutter. S the small size (the mouth 64 by
96, towers 32 wide and 128 high), B the big one (128 by 128, 40 and 160): rig_body.SIZES.
  AJRGP3 P4 (64x64), P5 (128x64)   the head over the mouth, up to the ceiling, and the plate (PLATES)
  AJRGLS RS (32x128), LB RB (40x160)   the towers' fronts, left and right as one looks at the mouth: left a field of
                      lamps and keys, right a scope, knobs, the reels, keys
  AJRGES (48x128), EB (48x160)     the towers' outer sides: two meters, a service door, louvres
  AJRGIS (24x128), IB (24x160)     their inner sides beside the mouth: a column of lamps
  AJRGHS (24x64), HB (24x64)       the head's sides over the towers' tops: a vent
  AJRGJS (24x128), JB (24x160)     the mouth's jambs, from the towers' tops down
  AJRGVS (64x96), VB (64x128)      new: a throat's lining; AJRGBS (64x96), BB (128x128)  its back: the leaf, shut
  AJRGSS (64x96), SB (128x128)     dead: the rusted shutter
  AJRGF<n>            under a low hatch, down from its sill (only for a rig whose PLATES entry has one: rig 2)
MAP28's two (made last: machine2(), check(); tools/check_frame.py):
  size H, ending in O   rig 2, stood down: the same machine whole and dark, no lamp lit: AJRGP2O (64x80) the head with its
                      plate (its card STOOD DOWN hangs on the cage: stood_card, gfx_bench); LHO RHO (32x128), EHO (56x128), IHO
                      (32x128), HHO (24x80), JHO (8x80), SHO (64x56) the hatch's shutter, F2O (64x24) the plinth
  size C, ending in 5 or 3   the check frame on the 15th and the 13th: AJRGPC5 PC3 (80x64) the head with its plate; LC5 RC5
                      (32x128) the posts' fronts, their dials' places (the dials are models: tools/gfx_bench.py); LC3 RC3
                      the backs of the open posts; EC IC JC HC their sides, FC3 the open posts' bases; KCF KCE (48 24x36) the trays' cabinet
Drawn at Machine 7's size, then put to twice it (the small rigs' plates to four times) for the rust and the plates' small
words, and put together at the wall's size in textures.txt.
"""
import math
import random

import gfx_longrun as GL
from gfx import Img, shade
from gfx_dogs3 import vn
from gfx_power import h32, mix
from gfx_quarter import ALU, BLUE_INK, ENAMEL, INK, RED

NAME = "AJRG"
WHITE = (244, 244, 238)
STEEL = (92, 98, 106)
SLATE = (58, 64, 72)
BRASS = (176, 140, 70)
RUSTS = ((58, 34, 24), (104, 58, 34), (150, 84, 42), (184, 116, 62))      # dark to bright

THREE = (".######.", "########", "##....##", "......##", "..#####.", "..#####.", "......##", "##....##", "########",
         ".######.")
SIX = (".######.", "########", "##....##", "##......", "#######.", "########", "##....##", "##....##", "########", ".######.")


def px(im, x, y):
    return im.px[y * im.w + x][:3]


def blend(im, x, y, c, a):
    if 0 <= x < im.w and 0 <= y < im.h:
        im.px[y * im.w + x] = list(mix(px(im, x, y), c, a)) + [255]


def bevel(im, x1, y1, x2, y2, c, up=True, t=1):
    """The edges of a part that stands out of (or, not up, lies in) its ground: lit above and left, dark below and right."""
    hi, lo = shade(c, 1.2), shade(c, 0.62)
    if not up:
        hi, lo = lo, hi
    for k in range(t):
        im.rect(x1 + k, y1 + k, x2 - k, y1 + k + 1, hi)
        im.rect(x1 + k, y1 + k, x1 + k + 1, y2 - k, hi)
        im.rect(x1 + k, y2 - k - 1, x2 - k, y2 - k, lo)
        im.rect(x2 - k - 1, y1 + k, x2 - k, y2 - k, lo)


def screw(im, x, y, r=2):
    im.disc(x + 1, y + 1, r, shade(ENAMEL, 0.55))
    im.disc(x, y, r, (170, 174, 180))
    im.rect(x - r + 1, y, x + r, y + 1, (80, 84, 90))


def enamel(w, h, seed):
    """The housing's sheet: blue-grey enamel, a shade darker toward the floor, a little uneven."""
    im = Img(w, h)
    for y in range(h):
        k = 1.05 - 0.14 * y / h
        for x in range(w):
            im.px[y * w + x] = list(shade(ENAMEL, k + 0.03 * (vn(x, y, seed, 23) - 0.5))) + [255]
    return im


def head_and_foot(im, plinth=True):
    """The aluminium cap under the ceiling, and the plinth."""
    w, h = im.w, im.h
    im.rect(0, 0, w, 7, ALU)
    im.rect(0, 0, w, 1, shade(ALU, 0.6))
    im.rect(0, 5, w, 7, shade(ALU, 0.72))
    im.rect(0, 7, w, 9, shade(ENAMEL, 0.68))                      # its shadow
    if plinth:
        im.rect(0, h - 14, w, h, shade(ENAMEL, 0.5))
        im.rect(0, h - 14, w, h - 13, shade(ENAMEL, 1.1))
        im.rect(0, h - 3, w, h, (36, 38, 42))


# --- forty years on ----------------------------------------------------------------------------------------------------
def film(im):
    """gfx_longrun.ruin's colours alone: everything toward khaki, a film of dust, soot from the top."""
    for i, p in enumerate(im.px):
        lum = p[0] * 0.3 + p[1] * 0.59 + p[2] * 0.11
        q = mix(p[:3], (lum * 1.03, lum, lum * 0.76), 0.5)
        q = mix(q, (160, 152, 124), 0.24)
        im.px[i] = list(mix(q, (26, 24, 20), 0.2 * max(0, 1 - (i // im.w) / (im.h * 0.6)))) + [255]


def rusted(im, seed, amount=0.5, spare=(), dust=0.3, s=1):
    """The drawing forty years on, painted over it: the paint dulled and dusty, flaked away in patches to rust (more at the
    foot, at the head and along the edges), a lifted lip of paint round each patch, runs of rust down from them.
    `spare`: boxes (x1, y1, x2, y2) of plates: worn, spotted at the edges, still read. `s`: dots of im to a dot of the other
    pictures (the small plates' 2)."""
    w, h = im.w, im.h
    r = random.Random(seed)

    def bare(x, y):
        """How far in a patch x, y lies: over 0 the paint is gone."""
        n = 0.55 * vn(x, y, seed, 26 * s) + 0.3 * vn(x, y, seed + 1, 11 * s) + 0.15 * vn(x, y, seed + 2, 4 * s)
        foot = max(0.0, 1 - (h - y) / 60 / s) * 0.26
        top = max(0.0, 1 - y / 26 / s) * 0.12
        edge = max(0.0, 1 - min(x, w - 1 - x) / 7 / s) * 0.12
        v = n + foot + top + edge - (0.86 - 0.42 * amount)
        for x1, y1, x2, y2 in spare:
            if x1 <= x < x2 and y1 <= y < y2:
                inside = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
                v -= 0.10 + min(0.4, inside * 0.05 / s)
        return v
    m = [[bare(x, y) for x in range(w)] for y in range(h)]
    for y in range(h):
        for x in range(w):
            c = px(im, x, y)
            g = sum(c) / 3
            held = any(x1 <= x < x2 and y1 <= y < y2 for x1, y1, x2, y2 in spare)
            c = mix(c, (g, g, g), 0.3)                            # dulled, yellowed, dusty
            c = mix(c, (150, 138, 112), dust * (0.6 if held else 1) * (0.55 + 0.6 * vn(x, y, seed + 5, 17 * s)))
            if m[y][x] > 0:
                k = min(1.0, m[y][x] * 7)
                t = 0.55 * vn(x, y, seed + 7, 7 * s) + 0.3 * vn(x, y, seed + 8, 3 * s) + 0.15 * h32(x, y, seed + 9)
                i = min(2, int(t * 3))
                c = mix(shade(mix(RUSTS[i], RUSTS[i + 1], t * 3 - i), 0.9), RUSTS[0], 0.35 * k)
                if h32(x, y, seed + 10) < 0.05:
                    c = shade(c, 0.6)                             # pits
            else:
                if y + 1 < h and m[y + 1][x] > 0 or x + 1 < w and m[y][x + 1] > 0:
                    c = shade(c, 1.16)                            # the lifted lip of the paint, over a patch
                elif y > 0 and m[y - 1][x] > 0 or x > 0 and m[y][x - 1] > 0:
                    c = shade(c, 0.6)                             # its shadow, under one
                elif m[y][x] > -0.035:
                    c = mix(c, RUSTS[2], 0.4)                     # the stain round it
            im.px[y * w + x] = [int(max(0, min(255, v))) for v in c] + [255]
    for x in range(w):                                            # the runs, from the patches' lower edges
        for y in range(h - 2):
            if m[y][x] > 0 >= m[y + 1][x] and r.random() < 0.16:
                ln = r.randint(10, 46) * s
                for i in range(ln):
                    held = any(x1 <= x < x2 and y1 <= y + 1 + i < y2 for x1, y1, x2, y2 in spare)
                    blend(im, x, y + 1 + i, RUSTS[1], (0.3 if held else 0.62) * (1 - i / ln))
                    if i < ln * 0.6:
                        blend(im, x + 1, y + 1 + i, RUSTS[2], (0.12 if held else 0.3) * (1 - i / ln))
    return im


# --- the towers, Machine 7's faces in small ------------------------------------------------------------------------------
CAP, CROWN, BAND, RAIL, PLINTH = 2, 11, 18, 12, 9               # the bands' rows from the top; from the foot


def shell(w, h, seed, ends=("alu", "alu")):
    """The bands of every face (gfx_longrun.m_shell's, half as high), w by h; `ends`: "alu" an outer corner, "seam" an
    inner one."""
    im = Img(w, h)
    GL.fill(im, 0, 0, w, h, GL.GB, 0.012, seed)
    GL.cyl_h(im, 0, 0, w, CAP, ALU, 1.25, 0.6)
    im.rect(0, CAP, w, CROWN, (40, 44, 52))
    for y in range(CAP + 1, CROWN - 1, 3):
        im.rect(0, y, w, y + 1, (74, 80, 90))
        im.rect(0, y + 1, w, y + 2, (26, 28, 34))
    im.rect(0, CROWN, w, CROWN + 1, ALU)
    GL.fill(im, 0, CROWN + 1, w, BAND - 1, GL.CREAM, 0.01, seed + 1)
    im.rect(0, BAND - 1, w, BAND, shade(GL.GB, 0.6))
    GL.cyl_h(im, 0, h - RAIL, w, h - PLINTH, ALU, 1.3, 0.6)
    im.rect(0, h - PLINTH, w, h, GL.PLINTH_C)
    im.rect(0, h - PLINTH, w, h - PLINTH + 1, shade(GL.PLINTH_C, 0.5))
    for side, kind in enumerate(ends):
        x = 0 if side == 0 else w - 2
        if kind == "alu":
            GL.cyl_v(im, x, CAP, x + 2, h, ALU, 1.25, 0.65)
        elif kind == "seam":
            for k in range(4):
                for y in range(BAND, h - RAIL):
                    GL.blend(im, k if side == 0 else w - 1 - k, y, (20, 22, 28), 0.45 * (1 - k / 4))
    return im


def finish(im, dead, seed, amount=0.4):
    """At twice the size; dead: Machine 7's ruin first (the same colours as the big one NOW), then the rust."""
    GL.m_finish(im, dead, seed)
    im = GL.double(im)
    if dead:
        rusted(im, seed + 60, amount, dust=0.06)
    return im


def tower(size, left, then):
    """A tower's front. Left (Machine 7's wing in small): a field of lamps standing taller toward the mouth, a row or two of
    keys, louvres; right: a scope, two knobs, the reels behind glass, keys, louvres. An orange edge along the mouth."""
    w, h = (32, 128) if size == "S" else (40, 160)
    dead = 0 if then else 1
    rnd = random.Random(8100 + 13 * dead + 5 * left)
    im = shell(w, h, 8100 + left)
    e = w - 5 if left else 3
    im.rect(e, BAND, e + 2, h - RAIL, GL.ORANGE)
    im.rect(e + (1 if left else 0), BAND, e + (2 if left else 1), h - RAIL, shade(GL.ORANGE, 0.6))
    x1, x2 = (4, w - 7) if left else (7, w - 4)
    if left:
        cols, rows = (3, 8) if size == "S" else (5, 12)
        y1, y2 = BAND + 3, h - 48 if size == "S" else h - 54

        def lit(col, row):
            top = rows - (3 + round((rows - 4) * col / cols))
            return None if row < top else GL.GREEN if row == top else GL.AMBER if col < cols - 1 else GL.ORANGE
        GL.m_lamps(im, x1, y1, x2, y2, cols, rows, rnd, dead, lit, 1.8)
        n = (x2 - x1) // 5
        for k in range(2):
            GL.m_keys(im, x1 + 1, y2 + 4 + k * 9, n, 5, 4, 7, rnd, dead, orange=(n - 1,))
        GL.louvres(im, x1, y2 + 24, x2, h - RAIL - 2, GL.GB, 3)
    else:
        cx, r = (x1 + x2) // 2, 10 if size == "S" else 13
        cy = BAND + 3 + r
        GL.m_scope(im, cx, cy, r, rnd, dead)
        y = cy + r + 6
        GL.m_knob(im, x1 + 5, y, 3, 0.3, bool(dead))
        GL.m_knob(im, x2 - 6, y, 3, -1 if dead else 0.7, bool(dead))
        y += 6
        b = y + (26 if size == "S" else 34)
        if size == "B":
            GL.m_reels(im, x1, y, x2, b, rnd, 2 if dead else 0)
        else:                                                     # (no room for two: one reel, the head under it)
            GL.m_bay(im, x1, y, x2, b)
            ry = y + 11
            if dead:                                              # the reel gone: its hub; the glass broken
                im.disc(cx, ry, 5, shade(GL.GLASS_C, 0.7))
                im.disc(cx, ry, 2.4, (96, 98, 104))
                im.disc(cx, ry, 1, INK)
            else:
                GL.reel(im, cx, ry, 8, ALU, fullness=0.8)
                GL.m_line(im, (cx + 6, ry + 5), (cx + 3, b - 5), (88, 66, 46))
            im.rect(cx - 4, b - 6, cx + 5, b - 3, shade(ALU, 0.9))
            im.rect(cx - 2, b - 5, cx + 3, b - 4, INK)
            if dead:
                GL.m_cracks(im, cx + 5, ry + 4, (x1, y, x2, b), rnd, 6, hole=3)
            else:
                GL.glass_glint(im, x1 + 2, y + 2, x2 - 2, b - 2, 0.2)
        n = (x2 - x1) // 5
        GL.m_keys(im, x1 + 1, b + 4, n, 5, 4, 7, rnd, dead, orange=(0,))
        GL.louvres(im, x1, b + 15, x2, h - RAIL - 2, GL.GB, 3)
    return finish(im, dead, 8110 + left + 3 * (size == "B"))


def side(size, then):
    """A tower's outer side, 48: the power side: two meters, a painted service door with its catch, louvres."""
    w, h = 48, 128 if size == "S" else 160
    dead = 0 if then else 1
    rnd = random.Random(8200 + dead)
    im = shell(w, h, 8200)
    for cx, a in ((14, 0.6), (34, 0.35)):
        GL.m_meter(im, cx, BAND + 13, 8, a, rnd, bool(dead))
    y1, y2 = BAND + 28, h - RAIL - 18
    im.rect(8, y1 + 1, 42, y2 + 1, shade(GL.GB, 0.6))
    GL.fill(im, 7, y1, 41, y2, shade(GL.GB, 1.05), 0.012, 8201)
    GL.m_panel(im, 7, y1, 41, y2)
    for y in (y1 + 8, y2 - 14):                                   # its hinges; the catch
        im.rect(5, y, 9, y + 6, shade(ALU, 0.8))
        im.rect(5, y + 5, 9, y + 6, shade(ALU, 0.5))
    im.rect(35, (y1 + y2) // 2 - 5, 38, (y1 + y2) // 2 + 5, INK)
    im.rect(35, (y1 + y2) // 2 - 5, 36, (y1 + y2) // 2 + 4, ALU)
    im.tri(23, y1 + 16, 6, GL.YELLOW_W)                           # the current's sign
    GL.m_line(im, (24, y1 + 12), (22, y1 + 16), INK)
    GL.m_line(im, (22, y1 + 16), (24, y1 + 16), INK)
    GL.m_line(im, (24, y1 + 16), (22, y1 + 20), INK)
    GL.louvres(im, 7, y2 + 4, 41, h - RAIL - 2, GL.GB, 3)
    return finish(im, dead, 8210 + (size == "B"))


def inner(size, then):
    """A tower's inner side beside the mouth, 24: a column of indicator lamps in aluminium bezels."""
    w, h = 24, 128 if size == "S" else 160
    dead = 0 if then else 1
    im = shell(w, h, 8300, ("alu", "alu"))
    y2 = h - RAIL - 6
    im.rect(6, BAND + 3, 18, y2, shade(GL.GB, 0.85))
    GL.bevel(im, 6, BAND + 3, 18, y2, GL.GB, 1, False)
    cols = (GL.AMBER, GL.GREEN, GL.AMBER, GL.LRED, GL.AMBER, GL.AMBER, GL.GREEN, GL.AMBER)
    n = (y2 - BAND - 5) // 13
    for k in range(n):
        y, on = BAND + 11 + k * 13, k % 4 != 3
        im.disc(12, y, 4, shade(ALU, 0.75))
        im.disc(12, y, 3.4, ALU)
        if dead and k in (1, 4):
            im.disc(12, y, 2.5, (14, 14, 16))
        else:
            GL.lamp(im, 12, y, 2.5, cols[k % 8] if on and not dead else shade(cols[k % 8], 0.42), on and not dead)
    return finish(im, dead, 8310 + (size == "B"))


def head_side(then):
    """The head's side over a tower's top, 24 by 64 (its upper half seen): the cap, a vent."""
    im = Img(24, 64)
    GL.fill(im, 0, 0, 24, 64, GL.GB, 0.012, 8400)
    GL.cyl_h(im, 0, 0, 24, 3, ALU, 1.25, 0.6)
    GL.m_bay(im, 4, 8, 20, 28, (40, 44, 52))
    GL.louvres(im, 6, 11, 18, 26, (60, 66, 76), 3)
    return finish(im, 0 if then else 1, 8401)


# a rig's plate: which size of machine it is on, its number, what it is, how far it reaches; and, for a machine with a
# low hatch in place of a mouth down to the floor, the hatch's sill (a fifth, 8 to 64; rig_body.body takes it from here)
PLATES = {3: ("S", "RIG 3", "STOCK MACHINE", "TEN YEARS ON"), 4: ("S", "RIG 4", "STOCK MACHINE", "TEN YEARS ON"),
          5: ("B", "RIG 5", "STOCK MACHINE", "TEN YEARS ON"),
          2: ("H", "RIG 2", "BENCH MACHINE, QUARTER SCALE", "TEN YEARS ON", 24),        # MAP28's: plate2()
          "C": ("C", "CHECK FRAME", "", "")}                                         # no rig: MAP28's check frame, check_plate()
STOCK = (3, 4, 5)


def plate(n, then):
    """The head over the mouth and its plate: white enamel, blue ink, the card's face, large enough to be read from the
    run. The big size's 256 by 128 as the other pictures; the small one's 256 by 256 (4 to a unit): the long words need the
    finer dots."""
    size, name, what, reach = PLATES[n][:4]
    big = size == "B"
    s = 1 if big else 2
    w, h = (256 if big else 128), 128
    im = enamel(w, h, 2350 + n)
    head_and_foot(im, plinth=False)
    im.rect(0, h - 7, w, h, ALU)                                  # the lintel's edge, over the mouth
    im.rect(0, h - 7, w, h - 6, shade(ALU, 1.1))
    im.rect(0, h - 2, w, h, shade(ALU, 0.5))
    x1, y1, x2, y2 = (5, 13, w - 5, h - 11) if big else (4, 12, w - 4, h - 9)
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 64, 70))
    im.rect(x1, y1, x2, y2, WHITE)
    im.frame(x1, y1, x2, y2, BLUE_INK, 2)
    if s == 2:
        im = GL.double(im)
        w, h, x1, y1, x2, y2 = (2 * v for v in (w, h, x1, y1, x2, y2))
    screws = [(x, y) for y in (y1 + 5 * s, y2 - 6 * s) for x in (x1 + 5 * s, x2 - 6 * s)]
    for x, y in screws:
        screw(im, x, y, s)

    def line(t, y, c, k):
        wd = GL.card_width(t, k)
        assert wd <= x2 - x1 - 6 * s, (t, wd, x2 - x1)
        GL.card_words(im, t, w // 2 - wd // 2, y1 + y, c, k)
    if big:
        line("THE CLOCK DEPARTMENT", 7, BLUE_INK, 2)
        line(name, 22, BLUE_INK, 5)
        line(what, 52, INK, 2)
        im.rect(w // 2 - 60, y1 + 65, w // 2 + 60, y1 + 66, BLUE_INK)
        line("REACH:", 70, INK, 2)
        line(reach, 84, RED, 3)
    else:
        line("THE CLOCK", 13, BLUE_INK, 3)
        line("DEPARTMENT", 34, BLUE_INK, 3)
        if name == "RIG 3":                                                # (the card's own 3 reads as a turned E at this size)
            wd = GL.card_width("RIG ", 8) + 32
            GL.card_words(im, "RIG ", w // 2 - wd // 2, y1 + 59, BLUE_INK, 8)
            for j, row in enumerate(THREE):
                for i, on in enumerate(row):
                    if on == "#":
                        x, y = w // 2 + wd // 2 - 32 + 4 * i, y1 + 59 + 4 * j
                        im.rect(x, y, x + 4, y + 4, BLUE_INK)
        else:
            line(name, 59, BLUE_INK, 8)
        line(what, 111, INK, 3)
        im.rect(w // 2 - 80, y1 + 137, w // 2 + 80, y1 + 139, BLUE_INK)
        line("REACH:", 150, INK, 3)
        line(reach, 178, RED, 3)
    im.noise(1, 2360 + n)
    if not then:
        film(im)
        rusted(im, 2370 + n, 0.5, spare=((x1, y1, x2, y2),), dust=0.06, s=s)
        for x, y in screws[:2]:                                   # rust down from the plate's upper screws
            for i in range(26 * s):
                for d in range(2 * s):
                    blend(im, x - s + d, y + 2 * s + i, RUSTS[1], 0.7 * (1 - i / 26 / s))
    return im


def breast(size, sill, then):
    """Under a low hatch, from its sill to the floor: a panel with louvres, the rail and the plinth of the towers."""
    w, dead = (64 if size == "S" else 128), 0 if then else 1
    im = Img(w, sill)
    GL.fill(im, 0, 0, w, sill, GL.GB, 0.012, 8500)
    GL.cyl_h(im, 0, 0, w, 3, ALU, 1.25, 0.6)                      # the sill's edge
    foot = max(4, sill - RAIL)
    if foot > 14:
        GL.louvres(im, 8, 6, w - 8, foot - 2, GL.GB, 3)
    GL.cyl_h(im, 0, foot, w, foot + 3, ALU, 1.3, 0.6)
    im.rect(0, foot + 3, w, sill, GL.PLINTH_C)
    return finish(im, dead, 8510)


def jamb(size, then):
    """Inside the mouth, 24 deep, from the tower's top (hidden down to the mouth's head) to the floor: a steel reveal, the
    leaf's track in its middle, rubbed bright low down by what comes through."""
    w, h = 48, 256 if size == "S" else 320
    im = Img(w, h, STEEL)
    for x in range(w):
        im.rect(x, 0, x + 1, h, shade(STEEL, 0.9 + 0.2 * math.sin(x / w * math.pi)))
    for x in (0, w - 5):
        im.rect(x, 0, x + 5, h, shade(ALU, 0.85))
        im.rect(x + 4, 0, x + 5, h, shade(ALU, 0.5))
    im.rect(19, 0, 29, h, (24, 26, 30))
    im.rect(19, 0, 20, h, shade(STEEL, 1.3))
    im.rect(28, 0, 29, h, shade(STEEL, 0.6))
    for y in range(12, h, 32):
        screw(im, 11, y)
        screw(im, 36, y)
    for y in range(h * 11 // 20, h - 10):
        for x in range(6, w - 6):
            if not 18 <= x < 30 and h32(x, y // 5, 2381) < 0.16:
                blend(im, x, y, (168, 174, 180), 0.45)
    im.noise(3, 2382)
    if not then:
        rusted(im, 2385, 0.8)
    return im


def lining(size):
    """The throat's lining THEN: dark sheet in ribs, 64 wide, nothing bright in it."""
    w, h = 128, 192 if size == "S" else 256
    im = Img(w, h, (46, 50, 56))
    for x in range(w):
        k = x % 32
        c = 1.35 if k == 0 else 1.15 if k < 5 else 0.5 if k == 5 else 0.62 if k == 6 else 0.86
        im.rect(x, 0, x + 1, h, shade((46, 50, 56), c))
    for x in range(2, w, 32):
        for y in range(10, h, 24):
            im.disc(x, y, 1, (84, 90, 98))
    im.noise(3, 2391)
    return im


def leaf(size):
    """The throat's back THEN: the leaf the machine works, shut again behind what came: slate in an iron frame, door
    No. 1's make, a small brass clock at its head."""
    w, h = (128, 192) if size == "S" else (256, 256)
    im = Img(w, h, SLATE)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(shade(SLATE, 0.8 + 0.3 * vn(x * 2, y, 2395, 19))) + [255]
    for x1, x2 in ((0, 8), (w - 8, w)):
        im.rect(x1, 0, x2, h, (40, 42, 46))
    im.rect(0, 0, w, 8, (40, 42, 46))
    bevel(im, 8, 8, w - 8, h, SLATE, t=2)
    for y in (h * 5 // 12, h * 3 // 4):                           # its ledges
        im.rect(12, y, w - 12, y + 10, shade(SLATE, 1.2))
        bevel(im, 12, y, w - 12, y + 10, shade(SLATE, 1.2))
        for x in range(20, w - 16, 24):
            im.disc(x, y + 5, 2, (96, 100, 106))
    cx, cy = w // 2, h // 5
    im.disc(cx, cy, 15, BRASS)
    im.disc(cx, cy, 12, (214, 206, 180))
    for k in range(12):
        t = math.radians(k * 30)
        im.disc(cx + 10 * math.sin(t), cy - 10 * math.cos(t), 0.8, INK)
    for t, ln in ((300, 6), (0, 9)):
        for i in range(ln):
            im.disc(cx + i * math.sin(math.radians(t)), cy - i * math.cos(math.radians(t)), 0.8, INK)
    im.noise(2, 2396)
    return im


def shutter(size):
    """NOW: the mouth's roller shutter, down: steel slats in side guides, a bottom bar with two grips; rusted through its
    paint, a slat sprung from its guide."""
    w, h = (128, 192) if size == "S" else (256, 256)
    im = Img(w, h)
    paint = (126, 134, 136)
    sl = 12
    prof = (1.18, 1.12, 1.04, 0.98, 0.94, 0.9, 0.84, 0.78, 0.7, 0.6, 0.34, 0.5)      # a slat's round, its joint
    sprung = (h // sl) // 3
    for y in range(h):
        for x in range(w):
            yy = y
            if y // sl in (sprung, sprung + 1) and x > w * 0.55:  # hangs down toward its right end
                yy = y - int(5 * (x - w * 0.55) / (w * 0.45))
            c = shade(paint, prof[yy % sl] * (0.97 + 0.06 * h32(yy // sl, 0, 2401)))
            im.px[y * w + x] = [int(min(255, v)) for v in c] + [255]
    im.rect(0, 0, w, 8, (40, 40, 42))                             # the dark under the lintel
    for y in range(8, 18):
        for x in range(w):
            blend(im, x, y, (30, 30, 32), 0.5 * (1 - (y - 8) / 10))
    bar = h - 20                                                  # the bottom bar, its two grips
    im.rect(0, bar, w, h, shade(paint, 0.85))
    im.rect(0, bar, w, bar + 2, shade(paint, 1.2))
    im.rect(0, h - 4, w, h, (30, 28, 28))
    for gx in (w // 4, 3 * w // 4):
        im.rect(gx - 11, bar + 5, gx + 12, bar + 14, shade(paint, 0.35))
        im.rect(gx - 9, bar + 7, gx + 10, bar + 10, shade(ALU, 0.8))
        im.rect(gx - 9, bar + 10, gx + 10, bar + 11, shade(ALU, 0.45))
    for x in (0, w - 9):                                          # the guides
        im.rect(x, 0, x + 9, h, shade(STEEL, 0.95))
        im.rect(x if x else x + 8, 0, (x if x else x + 8) + 1, h, shade(STEEL, 1.2))
        im.rect(8 if x == 0 else x, 0, 9 if x == 0 else x + 1, h, (22, 22, 24))
        for y in range(20, h, 40):
            screw(im, x + 4, y)
    im.noise(2, 2402)
    base = Img(w, h)                                              # the slats' round kept under the rust
    base.px = [list(p) for p in im.px]
    rusted(im, 2405 + (size == "B"), 1.02, dust=0.2)
    for y in range(h):
        for x in range(9, w - 9):
            f = sum(px(base, x, y)) / (3 * 131.0)
            if f < 0.9 or f > 1.05:
                im.px[y * w + x] = [int(max(0, min(255, v * (0.35 + 0.65 * f)))) for v in px(im, x, y)] + [255]
    return im


# --- rig 2, stood down (MAP28 and QUARTER, both days alike; PLAN.md, "Rig 2 and the check frame") -------------------------
def tired(im, f=0.86):
    """Two years out of use: a shade darker, a thin grey film, nothing broken."""
    for i, p in enumerate(im.px):
        q = mix(p[:3], (150, 150, 144), 0.12)
        im.px[i] = list(shade(q, f)) + [255]
    return im


def dark_scope(im, cx, cy, r):
    im.disc(cx, cy, r, GL.CREAM)
    im.disc(cx, cy, r - 1, shade(GL.CREAM, 0.78))
    im.disc(cx, cy, r - 3, (26, 36, 34))
    for k in range(5):                                            # the dead glass, a window in it
        im.rect(round(cx - r * 0.5) + k // 2, round(cy - r * 0.5) + k, round(cx - r * 0.5) + 4 + k // 2, round(cy - r * 0.5) + k + 1,
                (74, 92, 90))


def tower2(left):
    """Rig 2's wings' fronts, 32 by 128: Machine 7's wings in small as the stock rigs', every lamp out, the reel stopped."""
    w, h = 32, 128
    rnd = random.Random(8600 + left)
    im = shell(w, h, 8600 + left)
    e = w - 5 if left else 3
    im.rect(e, BAND, e + 2, h - RAIL, GL.ORANGE)
    im.rect(e + (1 if left else 0), BAND, e + (2 if left else 1), h - RAIL, shade(GL.ORANGE, 0.6))
    x1, x2 = (4, w - 7) if left else (7, w - 4)
    cx = (x1 + x2) // 2
    if left:
        GL.m_lamps(im, x1, BAND + 3, x2, h - 52, 3, 7, rnd, 0, lambda col, row: None, 1.8)
        for k in range(2):
            GL.m_keys(im, x1 + 1, h - 49 + k * 9, 4, 5, 4, 7, rnd, 0, orange=(3,))
        GL.louvres(im, x1, h - 29, x2, h - RAIL - 2, GL.GB, 3)
    else:
        dark_scope(im, cx, BAND + 13, 10)
        GL.m_knob(im, x1 + 5, BAND + 29, 3, 0)
        GL.m_knob(im, x2 - 6, BAND + 29, 3, 0)
        y = BAND + 35
        GL.m_bay(im, x1, y, x2, y + 26)
        GL.reel(im, cx, y + 11, 8, ALU, fullness=0.35)
        im.rect(cx - 4, y + 20, cx + 5, y + 23, shade(ALU, 0.9))
        im.rect(cx - 2, y + 21, cx + 3, y + 22, INK)
        GL.glass_glint(im, x1 + 2, y + 2, x2 - 2, y + 24, 0.14)
        GL.m_keys(im, x1 + 1, y + 30, 4, 5, 4, 7, rnd, 0, orange=(0,))
        GL.louvres(im, x1, y + 41, x2, h - RAIL - 2, GL.GB, 3)
    return tired(finish(im, 0, 8620 + left))


def side2():
    """Its end, 56 deep: two meters at rest, the service door shut, the current off (a red cut-out switch, down), louvres."""
    w, h = 56, 128
    rnd = random.Random(8640)
    im = shell(w, h, 8640)
    for cx in (16, 40):
        im.disc(cx, BAND + 13, 10, GL.CREAM)
        GL.needle_dial(im, cx, BAND + 13, 8, ALU, GL.FACE, 0.0)
    y1, y2 = BAND + 28, h - RAIL - 20
    im.rect(5, y1 + 1, 37, y2 + 1, shade(GL.GB, 0.6))
    GL.fill(im, 4, y1, 36, y2, shade(GL.GB, 1.05), 0.012, 8641)
    GL.m_panel(im, 4, y1, 36, y2)
    for y in (y1 + 7, y2 - 12):
        im.rect(2, y, 6, y + 5, shade(ALU, 0.8))
        im.rect(2, y + 4, 6, y + 5, shade(ALU, 0.5))
    im.rect(30, (y1 + y2) // 2 - 5, 33, (y1 + y2) // 2 + 5, INK)
    im.rect(30, (y1 + y2) // 2 - 5, 31, (y1 + y2) // 2 + 4, ALU)
    im.tri(19, y1 + 15, 6, GL.YELLOW_W)
    GL.m_line(im, (20, y1 + 11), (18, y1 + 15), INK)
    GL.m_line(im, (18, y1 + 15), (20, y1 + 15), INK)
    GL.m_line(im, (20, y1 + 15), (18, y1 + 19), INK)
    GL.m_bay(im, 41, y1 + 2, 52, y1 + 30, (52, 56, 64))           # the cut-out
    im.rect(45, y1 + 6, 48, y1 + 26, (22, 24, 28))
    im.rect(43, y1 + 19, 50, y1 + 25, (178, 40, 32))
    im.rect(43, y1 + 19, 50, y1 + 20, (226, 96, 80))
    im.rect(43, y1 + 24, 50, y1 + 25, (104, 22, 18))
    GL.louvres(im, 4, y2 + 5, 52, h - RAIL - 2, GL.GB, 3)
    return tired(finish(im, 0, 8645))


def inner2():
    """A wing's inner side over the cage, 32 deep (v 24 to 56): the enamel, a guide rail for the hatch's leaf, two unlit
    lamps, scratches low down where what came through was got into the cage."""
    w, h = 32, 128
    im = shell(w, h, 8650)
    im.rect(12, BAND + 3, 20, 44, shade(GL.GB, 0.85))
    GL.bevel(im, 12, BAND + 3, 20, 44, GL.GB, 1, False)
    for y in (27, 37):
        im.disc(16, y, 3.4, ALU)
        GL.lamp(im, 16, y, 2.5, shade(GL.AMBER, 0.42), False)
    r = random.Random(8651)
    for x, y, ln in ((6, h - 70, 13), (17, h - 62, 9), (9, h - 48, 11)):      # claws: in threes, downward
        for k in range(3):
            for i in range(ln - 2 * k):
                blend(im, x + 3 * k + i // 5, y + i + 2 * k, (224, 230, 236), 0.7)
                blend(im, x + 3 * k + i // 5 + 1, y + i + 2 * k, (92, 102, 112), 0.5)
    return tired(finish(im, 0, 8655))


def head_side2():
    """The head's side over a wing, 24 by 80."""
    im = Img(24, 80)
    GL.fill(im, 0, 0, 24, 80, GL.GB, 0.012, 8660)
    GL.cyl_h(im, 0, 0, 24, 3, ALU, 1.25, 0.6)
    GL.m_bay(im, 4, 8, 20, 28, (40, 44, 52))
    GL.louvres(im, 6, 11, 18, 26, (60, 66, 76), 3)
    return tired(finish(im, 0, 8661))


def lines_on(im, cx, top, right, rows):
    """The plates' lines: rows of (text, y from `top`, colour, dots a dot), centred on cx, no wider than `right` a side."""
    for t, y, c, k in rows:
        wd = GL.card_width(t, k)
        assert wd <= 2 * right, (t, wd, 2 * right)
        GL.card_words(im, t, cx - wd // 2, top + y, c, k)


def plate2():
    """Rig 2's head, 64 by 80 at four dots a unit: the plate, white enamel and blue ink, screwed on, louvres
    under it."""
    w, h = 128, 160
    im = enamel(w, h, 2352)
    head_and_foot(im, plinth=False)
    im.rect(0, h - 5, w, h, ALU)
    im.rect(0, h - 5, w, h - 4, shade(ALU, 1.1))
    im.rect(0, h - 1, w, h, shade(ALU, 0.5))
    x1, y1, x2, y2 = 2, 11, w - 2, 118
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 64, 70))
    im.rect(x1, y1, x2, y2, WHITE)
    im.frame(x1, y1, x2, y2, BLUE_INK, 2)
    im = GL.double(im)
    w, h, x1, y1, x2, y2 = (2 * v for v in (w, h, x1, y1, x2, y2))
    low = [(x1 + 9, y2 - 9), (x2 - 9, y2 - 9)]
    for x, y in [(x1 + 9, y1 + 9), (x2 - 9, y1 + 9)] + low:
        screw(im, x, y, 3)
    lines_on(im, w // 2, y1, 118, (
        ("THE CLOCK DEPARTMENT", 16, BLUE_INK, 2), ("RIG 2", 34, BLUE_INK, 8), ("BENCH MACHINE,", 82, INK, 3),
        ("QUARTER SCALE", 102, INK, 3), ("REACH:", 129, INK, 3), ("TEN YEARS", 149, RED, 4), ("ON", 177, RED, 5)))
    im.rect(w // 2 - 80, y1 + 122, w // 2 + 80, y1 + 124, BLUE_INK)
    tired(im, 0.94)
    for y in range(y2 + 12, h - 10, 8):                           # louvres under it (behind the cage's roof)
        im.rect(40, y, w - 40, y + 4, (52, 60, 68))
        im.rect(40, y + 4, w - 40, y + 5, (214, 226, 234))
    im.noise(1, 2362)
    return im


def stood_card():
    """The card hung on the cage's front, STOOD DOWN / STOCK: RIGS 3 TO 5, 52 by 15 at four dots a unit (a picture of
    gfx_bench's skin): buff card, two eyelets."""
    w, h = 208, 60
    im, card = Img(w, h), (236, 214, 150)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(shade(card, 1.02 - 0.12 * y / h + 0.05 * (vn(x, y, 2353, 21) - 0.5))) + [255]
    bevel(im, 0, 0, w, h, card)
    for x in (8, w - 9):                                          # the eyelets
        im.disc(x, 8, 3.5, BRASS)
        im.disc(x, 8, 2, (40, 38, 34))
    lines_on(im, w // 2, 0, 96, (("STOOD DOWN", 12, RED, 3), ("STOCK: RIGS 3 TO 5", 38, INK, 2)))
    return im


def hatch():
    """Rig 2's hatch, 64 by 56: a roller shutter down in its guides, painted, whole; its bottom bar, two grips, the bar's
    padlock; rubber along the guides."""
    w, h = 128, 112
    im = Img(w, h)
    paint, sl = (134, 146, 154), 10
    prof = (1.2, 1.12, 1.04, 0.98, 0.94, 0.88, 0.8, 0.7, 0.36, 0.5)
    for y in range(h):
        for x in range(w):
            c = shade(paint, prof[y % sl] * (0.96 + 0.05 * h32(y // sl, 0, 2411) + 0.05 * (vn(x, y, 2412, 17) - 0.5)))
            im.px[y * w + x] = list(c) + [255]
    for y in range(12):                                           # the dark under the lintel
        for x in range(w):
            blend(im, x, y, (18, 20, 24), 0.75 * (1 - y / 12))
    bar = h - 18
    im.rect(0, bar, w, h, shade(paint, 0.82))
    im.rect(0, bar, w, bar + 2, shade(paint, 1.22))
    im.rect(0, h - 3, w, h, (26, 26, 28))
    for gx in (30, w - 30):
        im.rect(gx - 11, bar + 4, gx + 12, bar + 13, shade(paint, 0.35))
        im.rect(gx - 9, bar + 6, gx + 10, bar + 9, shade(ALU, 0.85))
        im.rect(gx - 9, bar + 9, gx + 10, bar + 10, shade(ALU, 0.45))
    im.rect(w // 2 - 7, bar - 5, w // 2 + 8, bar + 4, shade(STEEL, 1.1))      # a hasp and its lock
    bevel(im, w // 2 - 7, bar - 5, w // 2 + 8, bar + 4, STEEL)
    im.rect(w // 2 - 5, bar + 3, w // 2 + 6, bar + 13, shade(BRASS, 0.95))
    bevel(im, w // 2 - 5, bar + 3, w // 2 + 6, bar + 13, BRASS)
    im.rect(w // 2, bar + 6, w // 2 + 1, bar + 10, (40, 30, 20))
    for x in (0, w - 9):
        im.rect(x, 0, x + 9, h, shade(STEEL, 0.95))
        im.rect(x if x else x + 8, 0, (x if x else x + 8) + 1, h, shade(STEEL, 1.25))
        im.rect(8 if x == 0 else x, 0, 9 if x == 0 else x + 1, h, (22, 22, 24))
        for y in range(16, h, 32):
            screw(im, x + 4, y)
    im.noise(2, 2413)
    return tired(im)


def jamb2():
    """The hatch's reveal, 8 before the shutter, 80 high from the head: steel."""
    im = Img(16, 160, STEEL)
    for x in range(16):
        im.rect(x, 0, x + 1, 160, shade(STEEL, 0.75 + 0.35 * x / 16))
    im.noise(3, 2415)
    return tired(im)


def machine2():
    """{name: (picture, dots a unit)}: rig 2's."""
    return {"P2O": (plate2(), 4.0), "LHO": (tower2(True), 2.0), "RHO": (tower2(False), 2.0), "EHO": (side2(), 2.0),
            "IHO": (inner2(), 2.0), "HHO": (head_side2(), 2.0), "JHO": (jamb2(), 2.0), "SHO": (hatch(), 2.0),
            "F2O": (tired(breast("S", 24, True)), 2.0)}


# --- the check frame (MAP28 and QUARTER; the 15th "5", the 13th "3") --------------------------------------------------------
def check_plate(day):
    """The head, 80 by 64 at four dots a unit, and the plate, the same on both days (seven lines)."""
    w, h = 160, 128
    im = enamel(w, h, 2355)
    head_and_foot(im, plinth=False)
    im.rect(0, h - 6, w, h, ALU)
    im.rect(0, h - 6, w, h - 5, shade(ALU, 1.1))
    im.rect(0, h - 1, w, h, shade(ALU, 0.5))
    x1, y1, x2, y2 = 5, 12, w - 5, h - 9
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 64, 70))
    im.rect(x1, y1, x2, y2, WHITE)
    im.frame(x1, y1, x2, y2, BLUE_INK, 2)
    im = GL.double(im)
    w, h, x1, y1, x2, y2 = (2 * v for v in (w, h, x1, y1, x2, y2))
    for x in (x1 + 12, x2 - 12):
        for y in (y1 + 12, y2 - 12):
            screw(im, x, y, 3)
    lines_on(im, w // 2, y1, 142, (
        ("THE CLOCK DEPARTMENT", 12, BLUE_INK, 2), ("CHECK FRAME", 31, BLUE_INK, 4), ("FOR DOORS BOOKED", 60, INK, 3),
        ("HOLDS ANY CLOCK TO:", 111, INK, 2), ("BACK", 170, RED, 5)))
    wd = 54 + 18 + GL.card_width("HOURS", 5)                      # 36 in the plates' larger digits, HOURS on its foot
    x0 = w // 2 - wd // 2
    for n, glyph in enumerate((THREE, SIX)):
        for j, row in enumerate(glyph):
            for i, on in enumerate(row):
                if on == "#":
                    im.rect(x0 + 30 * n + 3 * i, y1 + 130 + 3 * j, x0 + 30 * n + 3 * i + 3, y1 + 133 + 3 * j, RED)
    GL.card_words(im, "HOURS", x0 + 72, y1 + 135, RED, 5)
    x0 = w // 2 - (GL.card_width("TO MACHINE ", 3) + 15) // 2     # (the card's own 7 reads as a 1 at this size)
    GL.card_words(im, "TO MACHINE ", x0, y1 + 80, INK, 3)
    x0 += GL.card_width("TO MACHINE ", 3)
    im.rect(x0, y1 + 80, x0 + 15, y1 + 83, INK)
    for j in range(12):
        im.rect(x0 + 11 - j * 7 // 12, y1 + 83 + j, x0 + 15 - j * 7 // 12, y1 + 84 + j, INK)
    im.rect(w // 2 - 90, y1 + 102, w // 2 + 90, y1 + 104, BLUE_INK)
    im.noise(1, 2365 + day)
    return im


def sunk(im, cx, cy, r):
    """Where a dial's body stands on the sheet: its shadow, low and to the right."""
    for y in range(int(cy - r) - 4, int(cy + r) + 8):
        for x in range(int(cx - r) - 4, int(cx + r) + 8):
            d = math.hypot(x - cx - 2, y - cy - 3)
            if d < r + 4:
                blend(im, x, y, (24, 30, 38), 0.55 * min(1.0, (r + 4 - d) / 5))


def label(im, cx, y, words, k=3):
    """An engraved strip on a post (im at four dots a unit): black, its words white."""
    wd = max(GL.card_width(t, k) for t in words)
    h = len(words) * (5 * k + 4) + 8
    x1, x2 = cx - wd // 2 - 6, cx + wd // 2 + 6
    im.rect(x1 + 2, y + 2, x2 + 2, y + h + 2, shade(GL.GB, 0.5))
    im.rect(x1, y, x2, y + h, INK)
    bevel(im, x1, y, x2, y + h, (52, 52, 58))
    for i, t in enumerate(words):
        GL.card_words(im, t, cx - GL.card_width(t, k) // 2, y + 6 + i * (5 * k + 4), (240, 238, 230), k)


DIALS = dict(hours=(16, 82, 12), here=(16, 98, 9.5), there=(16, 63, 9.5))     # on a post: its u, its z, its radius (gfx_bench)


def post(left):
    """A post's front on the 15th, 32 by 128: the sheet the dials stand on and its small instruments. Left (north): the
    big dial's place, HOURS BACK under it, a row of keys, the lamp's switch; right: the two clocks' places, HERE and
    THERE; louvres low down."""
    w, h = 32, 128
    rnd = random.Random(8700 + left)
    im = shell(w, h, 8700 + left)
    if left:
        for k in range(2):
            GL.m_keys(im, 5, h - 43 + k * 9, 4, 6, 5, 7, rnd, 0, orange=(3,) if k else ())
        GL.louvres(im, 5, h - 24, w - 5, h - RAIL - 1, GL.GB, 3)
    else:
        GL.m_lamps(im, 5, h - 40, w - 5, h - 29, 3, 1, rnd, 0, lambda col, row: GL.GREEN if col < 2 else GL.AMBER, 2.4)
        GL.louvres(im, 5, h - 25, w - 5, h - RAIL - 1, GL.GB, 3)
    GL.m_finish(im, 0, 8710 + left)
    im = GL.double(GL.double(im))
    for name, words in ((("hours", ("HOURS", "BACK")),) if left else (("here", ("HERE",)), ("there", ("THERE",)))):
        u, z, r = DIALS[name]
        sunk(im, 4 * u, 4 * (h - z), 4 * r)
        label(im, 4 * u, 4 * (h - z) + round(4 * r) + 9, words)
    for x in (18, 110):                                           # the sheet's screws
        for y in (4 * BAND + 12, 4 * (h - RAIL) - 12):
            screw(im, x, y)
    return im


def cavity(left):
    """The back of a post with its front off (the 13th), 32 by 128: bare primed sheet in the dark, two terminal strips, the
    wires' ends taped and turned up, the holes where the instruments' plugs go."""
    w, h = 64, 256
    prime = (74, 78, 80)
    im = Img(w, h, prime)
    for y in range(h):
        for x in range(w):
            k = 0.62 + 0.5 * math.sin(math.pi * (x + 0.5) / w) * (0.75 + 0.25 * y / h)
            im.px[y * w + x] = list(shade(prime, k + 0.08 * (vn(x, y, 8720 + left, 19) - 0.5))) + [255]
    r = random.Random(8721 + left)
    for y0 in (96, 184):                                          # a strip of terminals: porcelain, brass screws
        im.rect(9, y0 + 2, 57, y0 + 16, (24, 26, 28))
        im.rect(8, y0, 56, y0 + 14, shade(GL.PORC, 0.86))
        bevel(im, 8, y0, 56, y0 + 14, shade(GL.PORC, 0.86))
        for k in range(6):
            x = 12 + 8 * k
            im.disc(x, y0 + 7, 2.4, BRASS)
            im.rect(x - 1, y0 + 7, x + 2, y0 + 8, (80, 60, 28))
            c = ((176, 44, 34), (46, 46, 52), (196, 110, 58))[r.randrange(3)]
            up = r.randrange(9, 26)
            for i in range(up):                                   # a wire end, up from it, bent, its tip taped
                xx = x + round(2.5 * math.sin(i / 7 + k))
                yy = y0 - 1 - i
                im.rect(xx, yy, xx + 2, yy + 1, shade(c, 1.1))
                im.set(xx + 2, yy, shade(c, 0.5))
                if i >= up - 4:
                    im.rect(xx - 1, yy, xx + 3, yy + 1, (216, 208, 180))
    for x, y in ((20, 140), (44, 140), (20, 226), (44, 226)):     # the plug sockets
        im.disc(x, y, 5, (112, 116, 118))
        im.disc(x, y, 4, (20, 22, 24))
        for a in range(3):
            im.set(round(x + 2 * math.sin(a * 2.1)), round(y + 2 * math.cos(a * 2.1)), (170, 150, 90))
    im.noise(3, 8725)
    return im


def check_side(w, seed, name="plain"):
    """A post's plain sides, w deep by 128: the shell's bands, nothing on them; "foot": the open posts' base, 20 high."""
    if name == "foot":
        im = Img(w, 20)
        GL.fill(im, 0, 0, w, 20, GL.GB, 0.012, seed)
        GL.cyl_h(im, 0, 0, w, 2, ALU, 1.25, 0.6)
        GL.cyl_h(im, 0, 8, w, 11, ALU, 1.3, 0.6)
        im.rect(0, 11, w, 20, GL.PLINTH_C)
        im.rect(0, 11, w, 12, shade(GL.PLINTH_C, 0.5))
        return finish(im, 0, seed)
    return finish(shell(w, 128, seed), 0, seed + 5)


def check_jamb():
    """The wall beside the doorway inside the check frame, 16 deep and 8 wide pieces of it: enamel, a rubber seal at the
    edge."""
    im = Img(32, 256, shade(GL.GB, 0.92))
    for y in range(0, 256, 32):
        im.rect(0, y, 32, y + 1, shade(GL.GB, 0.7))
        im.rect(0, y + 1, 32, y + 2, shade(GL.GB, 1.1))
        for x in (8, 24):
            screw(im, x, y + 16)
    im.noise(2, 8740)
    return im


def check_head_side():
    im = Img(16, 64)
    GL.fill(im, 0, 0, 16, 64, GL.GB, 0.012, 8750)
    GL.cyl_h(im, 0, 0, 16, 3, ALU, 1.25, 0.6)
    GL.louvres(im, 4, 10, 12, 26, GL.GB, 3)
    return finish(im, 0, 8751)


def cabinet(w):
    """The check trays' cabinet, 36 high: its front (48) three drawers with their grips and card holders; its end (24)."""
    im = Img(2 * w, 72)
    GL.fill(im, 0, 0, 2 * w, 72, shade(GL.GB, 0.96), 0.012, 8760 + w)
    im.rect(0, 0, 2 * w, 4, ALU)
    im.rect(0, 3, 2 * w, 4, shade(ALU, 0.6))
    im.rect(0, 62, 2 * w, 72, GL.PLINTH_C)
    im.rect(0, 62, 2 * w, 63, shade(GL.PLINTH_C, 0.5))
    if w == 48:
        for y in (7, 25, 43):
            im.rect(5, y + 1, 93, y + 17, shade(GL.GB, 0.5))
            im.rect(4, y, 92, y + 16, GL.GB)
            bevel(im, 4, y, 92, y + 16, GL.GB)
            im.rect(40, y + 9, 57, y + 13, shade(GL.GB, 0.4))     # the grip, its shadow
            im.rect(39, y + 8, 56, y + 11, ALU)
            im.rect(39, y + 10, 56, y + 11, shade(ALU, 0.6))
            im.rect(38, y + 2, 58, y + 7, shade(ALU, 0.7))        # the card
            im.rect(39, y + 3, 57, y + 6, WHITE)
            for x in range(41, 55, 2):
                im.set(x, y + 4, BLUE_INK)
    else:
        bevel(im, 0, 4, 2 * w, 62, GL.GB)
        GL.louvres(im, 10, 44, 38, 56, GL.GB, 4)
    im.noise(2, 8762 + w)
    return im


def check():
    """{name: (picture, dots a unit)}: the check frame's, both days'."""
    out = {}
    for day in (5, 3):
        out.update({f"PC{day}": (check_plate(day), 4.0), f"EC{day}": (check_side(24, 8730), 2.0),
                    f"IC{day}": (check_side(8, 8731), 2.0), f"JC{day}": (check_jamb(), 2.0),
                    f"HC{day}": (check_head_side(), 2.0)})
    out.update(LC5=(post(True), 4.0), RC5=(post(False), 4.0), LC3=(cavity(True), 2.0), RC3=(cavity(False), 2.0),
               FC3=(check_side(32, 8735, "foot"), 2.0), KCF=(cabinet(48), 2.0), KCE=(cabinet(24), 2.0))
    return out


def pictures():
    """{name: Img at twice the size (a small rig's plate: 4 times)}."""
    out = {}
    for then, T in ((True, "T"), (False, "N")):
        for n in STOCK:
            out[f"{NAME}P{n}{T}"] = plate(n, then)
        for k in "SB":
            out[f"{NAME}L{k}{T}"] = tower(k, True, then)
            out[f"{NAME}R{k}{T}"] = tower(k, False, then)
            out[f"{NAME}E{k}{T}"] = side(k, then)
            out[f"{NAME}I{k}{T}"] = inner(k, then)
            out[f"{NAME}H{k}{T}"] = head_side(then)
            out[f"{NAME}J{k}{T}"] = jamb(k, then)
    for k in "SB":
        out[f"{NAME}V{k}T"] = lining(k)
        out[f"{NAME}B{k}T"] = leaf(k)
        out[f"{NAME}S{k}N"] = shutter(k)
    return out


def make(out):
    """The patches and their textures.txt entries (after gfx.py has written that file, as gfx_quarter.make_plates)."""
    entries = []
    every = {name: (im, 4.0 if name[4] == "P" and PLATES[int(name[5])][0] == "S" else 2.0) for name, im in pictures().items()}
    every.update((NAME + part, picture) for part, picture in {**machine2(), **check()}.items())
    for name, (im, k) in every.items():
        out[f"patches/{name}H.png"] = im.png()
        entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale {k}\n\tYScale {k}\n\tWorldPanning\n'
                       f'\tPatch "{name}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// the bench machines' bodies, twice the size (tools/gfx_rig_body.py)\n" + "".join(entries)).encode()


if __name__ == "__main__":                                        # python3 gfx_rig_body.py <folder> [all]: MAP28's patches (all: every rig's), to look at
    import sys
    todo = {NAME + part: picture for part, (picture, _) in {**machine2(), **check()}.items()}
    if "all" in sys.argv:
        todo.update(pictures())
    for nm, picture in todo.items():
        with open(f"{sys.argv[1]}/{nm}.png", "wb") as f:
            f.write(picture.png())
