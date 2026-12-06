"""MAP27's eve: its furniture as bodies (PLAN.md, "MAP27: the eve's furniture with depth, the signs smaller (built
2026-12-06, from Vadim's play notes)"). tools/eve27.py places them (furn()); src/zscript/eve27body.zs shows them.

A piece that has a depth in life is not one picture turning to the eye but a body of pictures with fixed directions,
as the store's workbench is (gfx_eve27.BODY, tools/store27.zs; that one stays as it is, in the package for the
store's idea 1 only): a top seen from above (a flat sprite), a front, a back, ends (wall sprites), and the small
things on it free sprites standing on its top. This is the same technique made general for the whole eve, in the
package always (as gfx_eve27.ART is): sprites AJEP, AJEQ, AJER (26 frames each, in PARTS' order), editor numbers
20320 (free, turns to the eye), 20321 (wall: upright, facing its angle), 20322 (flat: lying, laid across its angle).

A body (FURN) is given from its back's middle M, along the wall t (u) and out of it n (v), its height z over the
floor, as bench() gives the store's: each part (key, u, v, z, face[, scale]): face "n" stands square to n (a
front, a back), "t" square to t (an end); a flat lies at z with its picture's row 0 toward the back (v smaller)
and its columns along t (drawn so; make() turns its rows over, A.laid(), as GZDoom lays a flat sprite's row 0 at
its front); a free part stands at (u, v) with its foot at z. A key "art:<ART key>" is a picture of
gfx_eve27.ART (the piece's own front as it was drawn) standing as the body's face, at its scale. A wall part's picture
is seen from n (or t) as drawn; an end's column 0 is the body's front edge.

Sizes are true to the 56 high player: a desk's top 30 over the floor, a bench's seat 17, a table's 27; pieces drawn
for a wall at a size no room has are stood up smaller (their scale in FURN, and the parts drawn to it).
"""
import math
import random

import gfx_eve27 as A
from gfx import Img, shade
from gfx_bus import blend
from gfx_eve27 import BRASS, BRASS_D, GREEN, STEEL, grain, legs, spr
from gfx_look17_4 import INK, KHAKI, KHAKI_D, KHAKI_L, LINO, PALE, PAPER, RED, WOOD, WOOD_D, khaki_box, stencil

SPRS = ("AJEP", "AJEQ", "AJER")
EDNUMS = {"free": 20320, "wall": 20321, "flat": 20322}       # src/mapinfo.txt (eve27body.zs)
CLEAR = (0, 0, 0, 0)


def blank(w, h):
    return Img(w, h, CLEAR)


def fill(im, x1, y1, x2, y2, c, seed=0, a=0):
    im.rect(x1, y1, x2, y2, c)
    if a:
        grain(im, x1, y1, x2, y2, a, seed)


def stain(im, cx, cy, r, c, f):
    """gfx_cinema.blot on what is drawn only (the clear left clear)."""
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            if 0 <= x < im.w and 0 <= y < im.h and im.px[y * im.w + x][3]:
                d = math.hypot(x - cx, y - cy) / r
                if d < 1:
                    blend(im, x, y, c, f * (1 - d) * (1.6 if d > 0.75 else 1))


# === the slatted bench (eve27 g1, g4, g5, g8, g9, g11): khaki steel frame, wooden slats ==========================
BENCH_W = 62                     # its length; the frame's three uprights at u -28, 0, 28 (x 2-3, 30-31, 58-59)
BENCH_D, SEAT, BACK_TOP = 18, 17, 34
POSTS = (2, 30, 58)


def bench_seat():
    """The seat from above: three slats along it (row 0 at the back), their ends darker."""
    im = blank(BENCH_W, 14)
    for k, y in enumerate((0, 5, 10)):
        c = shade(WOOD, (1.12, 1.04, 1.0)[k])
        fill(im, 0, y, BENCH_W, y + 4, c)
        im.rect(0, y + 3, BENCH_W, y + 4, shade(c, 0.72))
    grain(im, 0, 0, BENCH_W, 14, 3, 5101)
    for x in (0, BENCH_W - 1):
        for y in range(14):
            if im.px[y * BENCH_W + x][3]:
                im.set(x, y, shade(WOOD, 0.7))
    return im


def bench_back():
    """The back from the front: three slats (rows 0 to 11, z 34 to 22) and the frame's three rear posts to the
    floor; clear between."""
    im = blank(BENCH_W, BACK_TOP)
    for x in POSTS:
        im.rect(x, 0, x + 2, BACK_TOP, KHAKI_D)
        im.rect(x, 0, x + 1, BACK_TOP, shade(KHAKI_D, 1.3))
    for k in range(3):
        y = k * 4
        c = shade(WOOD, 1.06 - 0.06 * k)
        im.rect(0, y, BENCH_W, y + 3, c)
        im.rect(0, y + 2, BENCH_W, y + 3, shade(WOOD, 0.6))
    grain(im, 0, 0, BENCH_W, 12, 2, 5102)
    return im


def bench_front():
    """The front (17 high): the seat's front slat end-on, the front legs, a low stretcher."""
    im = blank(BENCH_W, SEAT)
    for x in POSTS:
        im.rect(x, 3, x + 2, SEAT, KHAKI_D)
        im.rect(x, 3, x + 1, SEAT, shade(KHAKI_D, 1.3))
    im.rect(POSTS[0], 11, POSTS[-1] + 2, 13, KHAKI_D)
    im.rect(0, 0, BENCH_W, 3, shade(WOOD, 1.08))
    im.rect(0, 0, BENCH_W, 1, shade(WOOD, 1.3))
    im.rect(0, 2, BENCH_W, 3, WOOD_D)
    grain(im, 0, 0, BENCH_W, 3, 2, 5103)
    return im


def bench_end():
    """The frame seen from the side (18 by 34, column 0 the front): the rear post up to the back's top, the seat
    rail, the front leg, a low stretcher; the slats' ends on them."""
    im = blank(BENCH_D, BACK_TOP)
    im.rect(14, 0, 16, BACK_TOP, KHAKI_D)                      # the rear post (v 3)
    im.rect(14, 0, 15, BACK_TOP, shade(KHAKI_D, 1.3))
    im.rect(1, 17, 16, 19, KHAKI_D)                            # the seat rail (z 17 to 15)
    im.rect(1, 17, 16, 18, shade(KHAKI_D, 1.3))
    im.rect(1, 17, 3, BACK_TOP, KHAKI_D)                       # the front leg
    im.rect(1, 17, 2, BACK_TOP, shade(KHAKI_D, 1.3))
    im.rect(2, 27, 15, 28, KHAKI_D)                            # the stretcher (z 6)
    for x1, x2 in ((0, 4), (5, 9), (10, 14)):                  # the seat's slats end-on
        im.rect(x1, 14, x2, 17, shade(WOOD, 0.95))
        im.rect(x1, 16, x2, 17, WOOD_D)
    for y in (0, 4, 8):                                        # the back's slats end-on
        im.rect(15, y, 18, y + 3, shade(WOOD, 0.9))
    return im


# === desks (g1 the porter's, g13 the office's, g10 the bare one by the console) ===================================
DESK_W, DESK_D, DESK_H = 60, 26, 30
PED = 19                         # the pedestal of drawers: x 0..19 of the front (u -30..-11)


def desk_top(ledger=True):
    """The top from above (row 0 at the back): lino in a wooden lip; an open ledger toward the front, the lamp's
    round foot's shadow at the back right."""
    w, d = DESK_W, DESK_D
    im = blank(w, d)
    fill(im, 0, 0, w, d, shade(WOOD, 0.95), 5201, 3)
    fill(im, 2, 2, w - 2, d - 2, shade(LINO, 1.12), 5202, 2)
    im.rect(2, d - 3, w - 2, d - 2, shade(LINO, 1.4))
    im.rect(0, d - 1, w, d, shade(WOOD, 1.15))
    stain(im, 44, 9, 5, (60, 40, 30), 0.25)
    if ledger:
        x0, y0 = 8, 11
        im.rect(x0 + 1, y0 + 1, x0 + 27, y0 + 12, shade(LINO, 0.7))  # its shadow
        for px in (x0, x0 + 13):
            im.rect(px, y0, px + 13, y0 + 11, (232, 226, 204))
            for y in range(y0 + 2, y0 + 10, 2):
                im.rect(px + 2, y, px + 11, y + 1, (150, 146, 132))
            im.rect(px + 2, y0 + 3, px + 11, y0 + 4, RED)
        im.rect(x0 + 12, y0, x0 + 14, y0 + 11, (150, 120, 96))
        im.rect(x0 + 29, y0 + 3, x0 + 31, y0 + 10, INK)      # a pen
    return im


def desk_front():
    """The front (60 by 30, rows to the floor): the top's lino edge, the pedestal of three drawers, the knee hole
    under a pencil drawer (clear: the back panel and the pedestal's side are behind), the end panel."""
    w, h = DESK_W, DESK_H
    im = blank(w, h)
    fill(im, 0, 2, PED, h, shade(WOOD, 0.82), 5211, 3)
    for y in (4, 13, 21):                                      # the drawers
        im.frame(2, y, PED - 2, y + 8 if y < 21 else h - 3, WOOD_D, 1)
        im.rect(PED // 2 - 2, y + 3, PED // 2 + 2, y + 4, (60, 56, 50))
    im.rect(0, h - 2, PED, h, shade(WOOD_D, 0.8))            # its plinth
    fill(im, PED, 2, w - 4, 7, shade(WOOD, 0.9), 5212, 3)     # the apron: a pencil drawer
    im.frame(PED + 8, 3, w - 12, 7, WOOD_D, 1)
    im.rect((PED + w - 4) // 2 - 2, 4, (PED + w - 4) // 2 + 2, 5, (60, 56, 50))
    fill(im, w - 4, 2, w, h, shade(WOOD, 0.8), 5213, 3)       # the end panel's edge
    im.rect(0, 0, w, 2, shade(LINO, 1.3))                     # the top's edge
    im.rect(0, 1, w, 2, LINO)
    im.rect(0, 2, w, 3, WOOD_D)
    return im


def desk_back():
    """The back (60 by 30): the modesty panel, plain and dark, between the two end panels to the floor."""
    w, h = DESK_W, DESK_H
    im = blank(w, h)
    fill(im, 0, 2, w, h - 6, shade(WOOD, 0.62), 5221, 3)
    fill(im, 0, 2, 4, h, shade(WOOD, 0.75), 5222, 2)
    fill(im, w - 4, 2, w, h, shade(WOOD, 0.75), 5223, 2)
    fill(im, 4, h - 6, PED, h, shade(WOOD, 0.62), 5224, 2)    # (the pedestal's back)
    im.rect(0, 0, w, 2, shade(LINO, 0.9))
    return im


def desk_end():
    """An end panel (26 by 30, column 0 the front): the top's edge, a panel in a frame, the plinth."""
    w, h = DESK_D, DESK_H
    im = blank(w, h)
    fill(im, 0, 2, w, h, shade(WOOD, 0.86), 5231, 3)
    im.frame(3, 5, w - 3, h - 4, shade(WOOD, 0.66), 1)
    im.rect(0, 2, 1, h, shade(WOOD, 1.05))                    # the front corner lit
    im.rect(0, h - 2, w, h, shade(WOOD_D, 0.8))
    im.rect(0, 0, w, 2, shade(LINO, 1.2))
    im.rect(0, 2, w, 3, WOOD_D)
    return im


def desk_side():
    """The pedestal's inner side, seen in the knee hole (26 by 28): plain, in shadow."""
    im = blank(DESK_D, DESK_H - 2)
    fill(im, 0, 0, DESK_D, DESK_H - 2, shade(WOOD, 0.58), 5241, 2)
    im.rect(0, 0, 1, DESK_H - 2, shade(WOOD, 0.75))
    return im


def desk_lamp():
    """The green-shaded desk lamp (as gfx_eve27.n_desk drew it): its foot, stem and shade, its light under it."""
    im = blank(16, 17)
    im.rect(7, 4, 9, 15, (60, 60, 54))
    im.rect(1, 0, 15, 5, (52, 92, 62))
    im.rect(1, 0, 15, 1, shade((52, 92, 62), 1.3))
    im.rect(1, 4, 15, 5, (255, 236, 170))
    im.rect(4, 15, 12, 17, (60, 60, 54))
    im.rect(4, 15, 12, 16, (84, 84, 76))
    return im


# === the canteen's table set (g2): a lino table on khaki legs, a bench either side ================================
TBL_W, TBL_D, TBL_H, TB_D, TB_H, TB_GAP = 52, 24, 27, 9, 16, 3
SET_D = TBL_D + 2 * (TB_GAP + TB_D)          # 48: the set's depth (v 0..48), the table v 12..36


def table_top():
    im = blank(TBL_W, TBL_D)
    fill(im, 0, 0, TBL_W, TBL_D, shade(LINO, 1.1), 5301, 3)
    im.frame(0, 0, TBL_W, TBL_D, shade(LINO, 1.35), 1)
    for cx, cy in ((14, 8), (36, 15), (24, 17)):
        stain(im, cx, cy, 3, (70, 50, 34), 0.35)
    return im


def table_side(w=TBL_W, legx=(2, TBL_W - 5)):
    """A side of the table (or its end, w its depth): the lino edge, a khaki apron, two legs, a low stretcher."""
    im = blank(w, TBL_H)
    for x in legx:
        im.rect(x, 3, x + 3, TBL_H, KHAKI_D)
        im.rect(x, 3, x + 1, TBL_H, shade(KHAKI_D, 1.3))
    im.rect(legx[0], 3, legx[-1] + 3, 6, shade(KHAKI_D, 0.9))
    im.rect(legx[0], 20, legx[-1] + 3, 22, KHAKI_D)
    im.rect(0, 0, w, 1, shade(LINO, 1.35))
    im.rect(0, 1, w, 3, LINO)
    im.rect(0, 2, w, 3, shade(LINO, 0.6))
    return im


def table_end():
    return table_side(TBL_D, (2, TBL_D - 5))


def tbench_seat():
    im = blank(TBL_W, TB_D)
    for y in (0, 5):
        fill(im, 0, y, TBL_W, y + 4, shade(WOOD, 1.08 if y else 1.0))
        im.rect(0, y + 3, TBL_W, y + 4, shade(WOOD, 0.7))
    grain(im, 0, 0, TBL_W, TB_D, 3, 5311)
    return im


def tbench_side(w=TBL_W, legx=(3, TBL_W - 6)):
    im = blank(w, TB_H)
    legs(im, legx, 2, TB_H)
    im.rect(0, 0, w, 2, WOOD)
    im.rect(0, 0, w, 1, shade(WOOD, 1.25))
    im.rect(0, 1, w, 2, WOOD_D)
    return im


def tbench_end():
    return tbench_side(TB_D, (0, TB_D - 2))


def mug():
    im = blank(5, 5)
    im.rect(0, 0, 4, 5, (226, 226, 220))
    im.rect(0, 0, 4, 1, (196, 196, 190))
    im.set(4, 2, (200, 200, 194))
    return im


def cruet():
    im = blank(5, 7)
    im.rect(0, 2, 2, 7, (226, 226, 220))
    im.rect(3, 3, 5, 7, (120, 40, 30))
    im.rect(0, 1, 2, 2, (150, 150, 140))
    return im


# === serving counters (g2 the canteen's, g4 the cloakroom's short ones) ===========================================
CTR_D, CTR_H = 22, 34


def counter_top(w):
    im = blank(w, CTR_D)
    fill(im, 0, 0, w, CTR_D, shade(LINO, 1.1), 5401 + w, 3)
    im.rect(0, CTR_D - 2, w, CTR_D, shade(LINO, 1.38))
    im.rect(0, 0, w, 1, shade(LINO, 0.8))
    rnd = random.Random(5402 + w)
    for _ in range(w // 24):
        stain(im, rnd.randrange(6, w - 6), rnd.randrange(5, CTR_D - 5), 3, (70, 50, 34), 0.3)
    return im


def counter_front(w):
    """The counter's front: the lino edge and the khaki steel front in panels, as gfx_eve27.n_counter drew it."""
    im = blank(w, CTR_H)
    khaki_box(im, 0, 4, w, CTR_H, seed=2731 + w)
    for x in range(31, w - 4, 32):
        im.rect(x, 6, x + 1, CTR_H - 2, KHAKI_D)
    im.rect(0, CTR_H - 2, w, CTR_H, shade(KHAKI_D, 0.7))     # its kick plinth
    im.rect(0, 0, w, 4, LINO)
    im.rect(0, 0, w, 1, shade(LINO, 1.35))
    im.rect(0, 3, w, 4, shade(LINO, 0.6))
    return im


def counter_end():
    im = blank(CTR_D, CTR_H)
    fill(im, 0, 4, CTR_D, CTR_H, shade(KHAKI, 0.82), 5411, 3)
    im.rect(0, 4, 1, CTR_H, shade(KHAKI, 1.15))
    im.rect(0, CTR_H - 2, CTR_D, CTR_H, shade(KHAKI_D, 0.7))
    im.rect(0, 0, CTR_D, 4, LINO)
    im.rect(0, 0, CTR_D, 1, shade(LINO, 1.35))
    im.rect(0, 3, CTR_D, 4, shade(LINO, 0.6))
    return im


def urn():
    """The tea urn: a steel drum, its lid, the tap (as n_counter drew it)."""
    im = blank(22, 26)
    for x in range(1, 21):
        f = 0.6 + 0.6 * math.sin(math.pi * (x - 1 + 0.5) / 20)
        im.rect(x, 3, x + 1, 26, shade(STEEL, f))
    im.rect(0, 1, 22, 4, shade(STEEL, 0.8))
    im.rect(8, 0, 14, 1, shade(STEEL, 0.6))
    im.rect(9, 16, 13, 19, (40, 40, 40))
    im.rect(10, 19, 12, 22, (40, 40, 40))
    return im


def cups():
    im = blank(9, 15)
    for j in range(3):
        y = 15 - 5 * (j + 1)
        im.rect(0, y + 2, 9, y + 5, (232, 230, 220))
        im.rect(0, y + 4, 9, y + 5, (180, 178, 170))
    return im


# === the fitters' trestles and plank (g6, idea 1) ==================================================================
PLANK_W, PLANK_D, PLANK_Z = 84, 12, 26
TR_U, TR_D = 27, 24              # the trestles at u -27 and 27; their beams across the plank, v 1..23


def plank_top():
    """The plank from above (row 0 the back): its grain, a length of timber laid along it, pencil marks."""
    im = blank(PLANK_W, PLANK_D)
    fill(im, 0, 0, PLANK_W, PLANK_D, shade(WOOD, 1.12), 5501, 5)
    im.rect(0, 0, PLANK_W, 1, shade(WOOD, 0.8))
    im.rect(0, PLANK_D - 1, PLANK_W, PLANK_D, shade(WOOD, 1.3))
    for x in (0, PLANK_W - 1):
        im.rect(x, 0, x + 1, PLANK_D, shade(WOOD, 0.75))
    im.rect(16, 3, 64, 4, shade(WOOD, 0.62))                   # the timber's shadow, the timber
    im.rect(15, 4, 63, 9, shade(WOOD, 1.32))
    im.rect(15, 4, 63, 5, shade(WOOD, 1.5))
    grain(im, 15, 4, 63, 9, 4, 5502)
    for x in (24, 40, 52):
        im.rect(x, 5, x + 1, 8, (70, 66, 60))
    return im


def plank_edge(w=PLANK_W):
    im = blank(w, 3)
    im.rect(0, 0, w, 3, shade(WOOD, 1.05))
    im.rect(0, 0, w, 1, shade(WOOD, 1.3))
    im.rect(0, 2, w, 3, WOOD_D)
    return im


def trestle_a():
    """A trestle seen along its beam: the beam's end on top, its two legs splayed in an A, a spreader."""
    w, h = 20, PLANK_Z - 3
    im = blank(w, h)
    for k in range(h - 3):
        y = 3 + k
        s = k * 7 / (h - 4)
        for x0 in (8 - s, 10 + s):
            im.rect(round(x0), y, round(x0) + 2, y + 1, shade(WOOD, 0.85))
    im.rect(5, 13, 15, 15, shade(WOOD, 0.75))
    im.rect(7, 0, 13, 3, shade(WOOD, 0.95))
    im.rect(8, 1, 12, 2, shade(WOOD, 0.7))                     # its end grain
    return im


def trestle_side():
    """A trestle from its side (24 by 23, column 0 the front): the beam along it, the legs from its ends, a brace."""
    w, h = TR_D, PLANK_Z - 3
    im = blank(w, h)
    im.rect(1, 0, w - 1, 3, WOOD)
    im.rect(1, 0, w - 1, 1, shade(WOOD, 1.25))
    for k in range(h - 3):
        y = 3 + k
        s = round(k * 1.5 / (h - 4))
        im.rect(2 - s, y, 4 - s, y + 1, shade(WOOD, 0.85))
        im.rect(w - 4 + s, y, w - 2 + s, y + 1, shade(WOOD, 0.85))
    im.rect(3, 11, w - 3, 13, shade(WOOD, 0.75))
    return im


def clamp():
    c = (52, 64, 120)
    im = blank(7, 13)
    im.rect(0, 0, 7, 2, c)
    im.rect(0, 0, 2, 13, c)
    im.rect(0, 11, 7, 13, c)
    im.rect(4, 2, 6, 11, STEEL)
    return im


# === the reading table (g7) =========================================================================================
RT_W, RT_D, RT_H = 56, 28, 27


def rtable_top():
    """The reading table from above: lino in a wooden lip, an open volume, the lamp's light round its foot."""
    im = blank(RT_W, RT_D)
    fill(im, 0, 0, RT_W, RT_D, shade(WOOD, 1.0), 5601, 3)
    fill(im, 2, 2, RT_W - 2, RT_D - 2, shade(LINO, 1.12), 5602, 2)
    for y in range(2, RT_D - 2):                               # the lamp's light (the lamp at the back, u 18)
        for x in range(2, RT_W - 2):
            d = math.hypot(x - 46, (y - 6) * 1.2)
            if d < 18:
                blend(im, x, y, (255, 236, 170), 0.22 * (1 - d / 18))
    x0, y0 = 18, 12
    im.rect(x0 + 1, y0 + 1, x0 + 25, y0 + 11, shade(LINO, 0.7))
    for px in (x0, x0 + 12):
        im.rect(px, y0, px + 12, y0 + 10, (238, 234, 222))
        for y in range(y0 + 2, y0 + 9, 2):
            im.rect(px + 2, y, px + 10, y + 1, (160, 154, 140))
    im.rect(x0 + 11, y0, x0 + 13, y0 + 10, (150, 130, 110))
    return im


def rtable_side(w=RT_W, legx=(2, RT_W - 5)):
    im = blank(w, RT_H)
    for x in legx:
        im.rect(x, 3, x + 3, RT_H, WOOD_D)
        im.rect(x, 3, x + 1, RT_H, shade(WOOD_D, 1.3))
    fill(im, 0, 3, w, 8, shade(WOOD, 0.85), 5611 + w, 2)
    im.rect(0, 0, w, 3, shade(WOOD, 1.1))
    im.rect(0, 0, w, 1, shade(WOOD, 1.3))
    im.rect(0, 2, w, 3, WOOD_D)
    return im


def rtable_end():
    return rtable_side(RT_D, (2, RT_D - 5))


# === the boiler house's workbench (g12) ============================================================================
WB_W, WB_D, WB_H = 112, 28, 30


def wb_top():
    """The workbench's thick top from above (row 0 the back): four planks, oil and burns, the vice's base plate at
    the front right, a hammer and a file laid down."""
    w, d = WB_W, WB_D
    im = blank(w, d)
    for k, (y1, y2) in enumerate(((0, 7), (7, 14), (14, 21), (21, d))):
        fill(im, 0, y1, w, y2, shade(WOOD, (1.1, 1.18, 1.06, 1.14)[k]))
        im.rect(0, y2 - 1, w, y2, shade(WOOD, 0.68))
    grain(im, 0, 0, w, d, 5, 5701)
    rnd = random.Random(5702)
    for _ in range(5):
        stain(im, rnd.randrange(6, w - 6), rnd.randrange(4, d - 4), rnd.randrange(3, 7), (50, 40, 30), 0.35)
    im.rect(87, 18, 105, 27, (60, 62, 60))                     # the vice's base (u 40)
    im.rect(40, 12, 58, 14, (96, 80, 56))                      # a hammer
    im.rect(56, 10, 60, 16, (70, 70, 66))
    im.rect(66, 8, 76, 9, (120, 120, 116))                     # a file
    im.rect(62, 8, 66, 9, (96, 80, 56))
    return im


def wb_front(back=False):
    """The front (112 by 30): the top's thick edge, khaki legs, a stretcher (back: the legs, the stretcher and a
    back rail in the top's shade)."""
    w, h = WB_W, WB_H
    im = blank(w, h)
    for x in (4, w - 8):
        im.rect(x, 6, x + 4, h, KHAKI_D)
        im.rect(x, 6, x + 1, h, shade(KHAKI_D, 1.3))
    im.rect(4, 22, w - 4, 25, KHAKI_D)
    im.rect(4, 22, w - 4, 23, shade(KHAKI_D, 1.2))
    if back:
        im.rect(4, 6, w - 4, 9, shade(WOOD, 0.55))
        return im
    fill(im, 0, 0, w, 6, WOOD, 5711, 3)
    im.rect(0, 0, w, 1, shade(WOOD, 1.3))
    im.rect(0, 5, w, 6, WOOD_D)
    return im


def wb_end():
    w, h = WB_D, WB_H
    im = blank(w, h)
    for x in (2, w - 6):
        im.rect(x, 6, x + 4, h, KHAKI_D)
        im.rect(x, 6, x + 1, h, shade(KHAKI_D, 1.3))
    im.rect(2, 6, w - 2, 9, KHAKI_D)
    im.rect(2, 22, w - 2, 25, KHAKI_D)
    fill(im, 0, 0, w, 6, shade(WOOD, 0.95), 5721, 3)
    for x in range(3, w, 7):
        im.rect(x, 0, x + 1, 6, shade(WOOD, 0.62))
    im.rect(0, 0, w, 1, shade(WOOD, 1.25))
    return im


def toolbox():
    im = blank(26, 10)
    im.rect(0, 4, 26, 10, (110, 70, 44))
    im.rect(0, 4, 26, 5, (140, 92, 60))
    im.rect(6, 0, 20, 4, (150, 150, 140))
    im.rect(8, 1, 18, 2, (110, 110, 104))
    return im


def wb_parts():
    im = blank(40, 12)
    im.rect(0, 0, 40, 12, (128, 96, 64))
    im.rect(0, 0, 40, 1, (160, 124, 84))
    im.rect(0, 11, 40, 12, (90, 66, 44))
    stencil(im, "B7", 13, 3, RED, seed=2851)
    return im


# === oil drums on a pallet (g12) ===================================================================================
DRUM_S = 75                      # MAP18's drums are a metre across: 75 hundredths (a drum 30 high)
PAL_W, PAL_D, PAL_H = 48, 26, 5


def drums_art():
    im, _ = A.painted("drums")
    return im


def drum():
    """One drum of MAP18's pair (the left one), its pallet cut off, at DRUM_S."""
    im = drums_art()
    rows = [y for y in range(im.h) if all(im.px[y * im.w + x][3] for x in range(im.w))]
    foot = pallet_row(im)
    out = blank(im.w // 2, foot)
    for y in range(foot):
        for x in range(im.w // 2):
            out.px[y * out.w + x] = list(im.px[y * im.w + x])
    return scaled(out, DRUM_S)


def pallet_row(im):
    """The first row of the pallet under MAP18's drums: from the foot up, the last row the pallet's colour fills."""
    base = im.px[(im.h - 2) * im.w + im.w // 2][:3]
    y = im.h - 1
    while y > 0 and all(im.px[(y - 1) * im.w + x][3] for x in range(im.w)) and \
            sum(abs(im.px[(y - 1) * im.w + im.w // 2][k] - base[k]) for k in range(3)) < 60:
        y -= 1
    return y


def pallet_top():
    im = blank(PAL_W, PAL_D)
    for y in range(0, PAL_D, 6):
        fill(im, 0, y, PAL_W, min(PAL_D, y + 5), shade(WOOD, 1.0 + 0.05 * (y % 12 == 0)))
    grain(im, 0, 0, PAL_W, PAL_D, 4, 5801)
    return im


def pallet_side(w=PAL_W):
    im = blank(w, PAL_H)
    im.rect(0, 0, w, 2, shade(WOOD, 0.95))
    for x in (0, w // 2 - 3, w - 6):
        im.rect(x, 2, x + 6, PAL_H, shade(WOOD, 0.8))
    im.rect(0, PAL_H - 1, w, PAL_H, shade(WOOD, 0.7))
    return im


def pallet_end():
    return pallet_side(PAL_D)


# === the pump set (g3) =============================================================================================
PUMP_D = 36                      # its bed v 0..36; the motor a drum r 16 along it (u -40..0), the pump's case at u 22


def pump_front():
    """gfx_eve27.n_pump without its pipe and gauge over the case (they are a part of their own, standing up out of
    the case)."""
    im, _ = A.painted("pump")
    out = blank(im.w, im.h)
    for y in range(im.h):
        for x in range(im.w):
            if x >= 56 and y < 37:
                continue
            out.px[y * im.w + x] = list(im.px[y * im.w + x])
    return out


def pump_bed_top():
    c = (54, 50, 44)
    im = blank(88, PUMP_D)
    fill(im, 0, 0, 88, PUMP_D, shade(c, 1.15), 5901, 3)
    im.frame(0, 0, 88, PUMP_D, shade(c, 0.8), 1)
    for x, y in ((3, 3), (84, 3), (3, 32), (84, 32), (46, 3), (46, 32)):
        im.rect(x, y, x + 2, y + 2, shade(c, 1.6))
    return im


def pump_bed_end():
    c = (54, 50, 44)
    im = blank(PUMP_D, 12)
    fill(im, 0, 0, PUMP_D, 12, shade(c, 0.9), 5902, 2)
    im.rect(0, 0, PUMP_D, 2, shade(c, 1.3))
    return im


def pump_motor_top():
    """The motor from above: the drum's light along its top, its cooling fins across it (as the front's)."""
    im = blank(40, 32)
    for y in range(32):
        f = 0.55 + 0.65 * math.sin(math.pi * (y + 0.5) / 32)
        im.rect(0, y, 40, y + 1, shade(GREEN, f))
    for x in range(4, 40, 5):
        for y in range(32):
            p = im.px[y * 40 + x]
            im.px[y * 40 + x] = list(shade(p[:3], 0.62)) + [255]
    return im


def pump_motor_end():
    im = blank(32, 32)
    im.disc(15.5, 15.5, 15.6, shade(GREEN, 0.72))
    im.disc(15.5, 15.5, 13, shade(GREEN, 0.9))
    im.disc(15.5, 15.5, 4, shade(GREEN, 0.5))
    im.disc(15.5, 15.5, 1.5, (40, 40, 38))
    return im


def pump_case_top():
    """The pump's case from above: a short drum (its front the front picture's disc), 16 deep."""
    im = blank(30, 16)
    for x in range(30):
        f = 0.55 + 0.6 * math.sin(math.pi * (x + 0.5) / 30)
        im.rect(x, 0, x + 1, 16, shade(GREEN, f))
    im.rect(0, 0, 30, 1, shade(GREEN, 0.5))
    return im


def pump_case_side():
    im = blank(16, 30)
    for y in range(30):
        f = 0.55 + 0.6 * math.sin(math.pi * (y + 0.5) / 30)
        im.rect(0, y, 16, y + 1, shade(GREEN, f * 0.9))
    im.rect(15, 0, 16, 30, shade(GREEN, 0.45))
    return im


def pump_pipe():
    """The pipe standing up out of the pump's case, its flange and its gauge (n_pump's)."""
    im = blank(24, 40)
    for x in range(8, 16):
        im.rect(x, 0, x + 1, 40, shade((110, 70, 44), 0.75 + 0.45 * math.sin(math.pi * (x - 8 + 0.5) / 8)))
    im.rect(5, 16, 19, 20, (80, 54, 36))
    im.rect(16, 27, 18, 29, (50, 50, 46))
    im.disc(20, 28, 4, (50, 50, 46))
    im.disc(20, 28, 2.6, (206, 198, 168))
    im.set(20, 26, RED)
    return im


# === the timber rack (g6, idea 1): uprights at the wall, arms out of them, timber lying on the arms ==============
RACK_W, RACK_H, RACK_D = 124, 116, 22
RACK_ARMS = (22, 46, 70)         # the arms' rows in the picture (z 94, 70, 46 to their tops)
RACK_POSTS = (10, 108)


def rack_draw(posts=True):
    """gfx_eve27.n_timber_rack, the same drawing (its seeds), its uprights and arms left out when not posts; and
    how many lengths lie on each arm."""
    im = spr(RACK_W, RACK_H)
    rnd = random.Random(3311)
    if posts:
        for x in RACK_POSTS:
            im.rect(x, 0, x + 5, RACK_H, KHAKI)
            im.rect(x, 0, x + 1, RACK_H, KHAKI_L)
    counts = []
    for y in RACK_ARMS:
        if posts:
            for x in (8, 106):
                im.rect(x, y, x + 10, y + 3, KHAKI_D)
        n = rnd.randrange(2, 5)
        counts.append(n)
        for k in range(n):
            x1 = rnd.randrange(0, 8)
            x2 = 124 - rnd.randrange(0, 20)
            c = shade(WOOD, rnd.uniform(0.9, 1.25))
            yy = y - 4 * (k + 1)
            im.rect(x1, yy, x2, yy + 4, c)
            im.rect(x1, yy, x2, yy + 1, shade(c, 1.2))
            im.rect(x2 - 2, yy, x2, yy + 4, shade(c, 0.75))
    for k in range(7):
        x = 24 + k * 11 + rnd.randrange(0, 4)
        h = rnd.randrange(18, 34)
        c = shade(WOOD, rnd.uniform(0.85, 1.2))
        im.rect(x, RACK_H - h, x + 6, RACK_H, c)
        im.rect(x, RACK_H - h, x + 6, RACK_H - h + 1, shade(c, 1.3))
    stencil(im, "TIMBER", 30, 82, RED, seed=3312)
    grain(im, 0, 0, RACK_W, RACK_H, 3, 3313)
    return im, counts


def rack_front():
    """The timber's long sides and the offcuts at the rack's foot, seen from the front (the uprights are parts of
    their own, at the wall)."""
    return rack_draw(False)[0]


def rack_post():
    """An upright from the front, at the wall: khaki, its arms' roots."""
    im = blank(5, RACK_H)
    im.rect(0, 0, 5, RACK_H, KHAKI)
    im.rect(0, 0, 1, RACK_H, KHAKI_L)
    for y in RACK_ARMS:
        im.rect(0, y, 5, y + 3, KHAKI_D)
    return im


def rack_side():
    """An upright from the side (22 by 116, column 0 the front): the upright at the wall, its three arms out, the
    lengths stacked on each arm end-on."""
    im = blank(RACK_D, RACK_H)
    _, counts = rack_draw(True)
    im.rect(RACK_D - 5, 0, RACK_D, RACK_H, shade(KHAKI, 0.85))
    im.rect(RACK_D - 5, 0, RACK_D - 4, RACK_H, KHAKI_L)
    rnd = random.Random(5951)
    for y, n in zip(RACK_ARMS, counts):
        im.rect(0, y, RACK_D, y + 3, KHAKI_D)
        im.rect(0, y + 2, 2, y + 6, KHAKI_D)                   # its upturned tip
        for k in range(n):
            yy = y - 4 * (k + 1)
            c = shade(WOOD, rnd.uniform(0.9, 1.2))
            im.rect(2, yy, RACK_D - 5, yy + 4, shade(c, 0.85))
            im.rect(2, yy, RACK_D - 5, yy + 1, shade(c, 1.1))
            for x in range(4, RACK_D - 6, 3):                  # the end grain
                im.set(x, yy + 2, shade(c, 0.6))
    return im


def rack_board():
    """The top length on an arm, from above (120 by 15)."""
    im = blank(116, 15)
    fill(im, 0, 0, 116, 15, shade(WOOD, 1.18), 5961, 5)
    im.rect(0, 14, 116, 15, shade(WOOD, 0.8))
    im.rect(115, 0, 116, 15, shade(WOOD, 0.75))
    return im


def rack_levels():
    """(z of each arm's top length's face, its count): the arms at rows 22, 46, 70 of 116."""
    _, counts = rack_draw(True)
    return [(RACK_H - y + 4 * n, n) for y, n in zip(RACK_ARMS, counts)]


# === the coal heap (g12): in three layers, the heap as drawn at the back and two lower mounds before it ===========
def coal_mound():
    """gfx_eve27.n_coal's heap without its shovel (the shovel stands in the back layer only)."""
    w, h = 112, 44
    im = blank(w, h)
    rnd = random.Random(2841)
    for x in range(w):
        top = int(40 * math.sin(math.pi * (x + 0.5) / 112) ** 0.8)
        for y in range(h - top, h):
            im.set(x, y, shade((34, 32, 32), rnd.uniform(0.7, 1.4)))
    for _ in range(60):
        x, y = rnd.randrange(8, 104), rnd.randrange(10, 42)
        if im.px[y * im.w + x][3]:
            im.set(x, y, (90, 90, 96))
    return im


# === box bodies from a front picture (gfx_eve27.ART): a top and ends in the piece's own colours ===================
def scaled(im, s):
    """im at s hundredths, nearest pixel (as GZDoom draws a sprite scaled by Scale, near enough)."""
    if s == 100:
        return im
    w, h = max(1, round(im.w * s / 100)), max(1, round(im.h * s / 100))
    out = blank(w, h)
    for y in range(h):
        sy = min(im.h - 1, int((y + 0.5) * im.h / h))
        for x in range(w):
            sx = min(im.w - 1, int((x + 0.5) * im.w / w))
            out.px[y * w + x] = list(im.px[sy * im.w + sx])
    return out


def box_front(key, s):
    return scaled(A.painted(key)[0], s)


def box_rows(im):
    """The rows of the box in a front picture: from the first row that is drawn across nine tenths of its width."""
    for y in range(im.h):
        if sum(1 for x in range(im.w) if im.px[y * im.w + x][3]) >= 0.9 * im.w:
            return y
    return 0


def box_end(key, s, d, legw=None):
    """An end of the box of front picture key at s (d deep; column 0 the front): each row of the box takes the
    colour of the front's left edge, a little in shadow; where the front's edge is a leg (a short run, the row
    clear past it) the end shows the leg at its front and back only."""
    f = box_front(key, s)
    y0 = box_rows(f)
    im = blank(d, f.h - y0)
    for y in range(y0, f.h):
        row = [f.px[y * f.w + x] for x in range(f.w)]
        xs = [x for x in range(f.w) if row[x][3]]
        if not xs:
            continue
        x0 = xs[0]
        run = 0
        while x0 + run < f.w and row[x0 + run][3]:
            run += 1
        c = shade(row[min(x0 + 1, f.w - 1)][:3] if run > 1 else row[x0][:3], 0.84)
        yy = y - y0
        if run <= (legw or max(3, f.w // 10)) and len(xs) < 0.7 * f.w:
            im.rect(0, yy, run, yy + 1, c)
            im.rect(d - run, yy, d, yy + 1, c)
        else:
            im.rect(0, yy, d, yy + 1, c)
    for y in range(im.h):                                      # the front corner lit, the back in shadow
        for x, k in ((0, 1.18), (d - 1, 0.7)):
            p = im.px[y * d + x]
            if p[3]:
                im.px[y * d + x] = list(shade(p[:3], k)) + [255]
    grain(im, 0, 0, d, im.h, 2, 6001 + d)
    return im


def box_top(key, s, d):
    """The top of the box of front picture key at s (d deep, row 0 the back): the colour of its top edge, lit, a
    thin edge round it."""
    f = box_front(key, s)
    y0 = box_rows(f)
    row = [f.px[y0 * f.w + x] for x in range(f.w) if f.px[y0 * f.w + x][3]]
    c = tuple(sum(p[k] for p in row) // len(row) for k in range(3))
    im = blank(f.w, d)
    fill(im, 0, 0, f.w, d, shade(c, 1.12), 6101 + d, 3)
    im.frame(0, 0, f.w, d, shade(c, 0.8), 1)
    im.rect(0, d - 1, f.w, d, shade(c, 1.3))
    return im


def box_height(key, s):
    """(the box's top over the front's foot, the front's height) at s."""
    f = box_front(key, s)
    return f.h - box_rows(f), f.h


# the boxes: ART key -> (scale, depth). Their sizes: a card cabinet 34 by 45, a steel cabinet 38 by 67, filing 71 by
# 74, the switchboard 56 by 60 (its shelf at a desk's height), the lathe 48 by 48, the shelving of box files 35 by 70
BOXES = {"cardcab": (70, 24), "cabinet": (60, 22), "filing": (60, 22), "switchboard": (50, 20), "lathe": (75, 26),
         "boxfiles": (55, 14), "partstrolley": (65, 24), "case": (55, 22)}


def sb_shelf():
    """The switchboard's shelf, standing out of its face (56 by 8 from above): lino, the plugs in their row."""
    im = blank(56, 8)
    fill(im, 0, 0, 56, 8, shade(LINO, 1.1), 6201, 2)
    im.rect(0, 7, 56, 8, shade(LINO, 1.35))
    for k in range(7):
        x = 5 + k * 7
        im.rect(x, 1, x + 2, 4, (150, 40, 30))
        im.rect(x, 4, x + 1, 7, (20, 20, 20))
    return im


def sb_shelf_edge():
    im = blank(56, 4)
    im.rect(0, 0, 56, 4, LINO)
    im.rect(0, 0, 56, 1, shade(LINO, 1.35))
    im.rect(0, 3, 56, 4, shade(LINO, 0.6))
    return im


def case_top():
    """The display case from above (40 by 22 at its scale): its frame, the glass over the baize and the things on
    it (the sextant's ring, the lens, the minerals, their labels), the glass's sheen."""
    w, d = 40, 22
    im = blank(w, d)
    im.rect(0, 0, w, d, (60, 58, 50))
    im.rect(2, 2, w - 2, d - 2, (100, 80, 62))
    im.disc(10, 10, 4.5, BRASS)
    im.disc(10, 10, 3, (100, 80, 62))
    im.rect(9, 6, 11, 15, BRASS_D)
    im.disc(20, 9, 2.5, (210, 236, 240))
    im.rect(19, 11, 21, 14, BRASS_D)
    for k, c in enumerate(((150, 120, 110), (90, 100, 110), (180, 170, 140))):
        im.disc(27 + 4 * k, 11, 1.6, c)
    for x in (7, 17, 27):
        im.rect(x, 16, x + 7, 18, PALE)
    for y in range(2, d - 2):                                  # the glass: a tint, a streak of light
        for x in range(2, w - 2):
            blend(im, x, y, (176, 204, 196), 0.28)
            if abs((x - 6) - (d - y) * 1.4) < 2.2:
                blend(im, x, y, (255, 255, 255), 0.4)
    return im


def case_end():
    """An end of the case (22 by 40 at its scale, column 0 the front): its frame, the glass, the baize floor, the
    khaki rail, two legs."""
    w, h = 22, 40
    im = blank(w, h)
    for x in (1, w - 3):
        im.rect(x, 25, x + 2, h, KHAKI_D)
    im.rect(0, 24, w, 26, KHAKI)
    im.rect(0, 24, w, 25, KHAKI_L)
    im.rect(0, 2, w, 25, (60, 58, 50))
    im.rect(1, 3, w - 1, 20, (176, 204, 196))
    im.rect(1, 20, w - 1, 24, (96, 70, 50))
    for k in range(10):
        blend(im, 4 + k, 18 - k, (255, 255, 255), 0.35)
    return im


def trolley_top():
    """The parts trolley from above (42 by 24 at its scale): its khaki rail round the top shelf's bins, hinges and
    locks in them."""
    w, d = 42, 24
    im = blank(w, d)
    im.rect(0, 0, w, d, KHAKI)
    im.frame(0, 0, w, d, KHAKI_L, 1)
    rnd = random.Random(6301)
    for x in range(3, w - 9, 9):
        im.rect(x, 3, x + 8, d - 3, shade(KHAKI, 0.5))
        im.frame(x, 3, x + 8, d - 3, shade(KHAKI, 1.15), 1)
        for _ in range(5):
            px, py = x + 1 + rnd.randrange(0, 6), 4 + rnd.randrange(0, d - 9)
            if rnd.random() < 0.5:
                im.rect(px, py, px + 2, py + 3, STEEL)
            else:
                im.rect(px, py, px + 3, py + 2, BRASS)
    return im


def trolley_end():
    """An end of the parts trolley (24 by 34 at its scale, column 0 the front): its uprights, the top rail, two
    shelves, the bins' sides, a castor under each upright."""
    w, h = 24, 34
    im = blank(w, h)
    for y1, y2 in ((4, 13), (17, 26)):
        im.rect(2, y1, w - 2, y2, shade(KHAKI, 0.82))
        im.rect(2, y1, w - 2, y1 + 1, KHAKI_L)
    for x in (0, w - 2):
        im.rect(x, 0, x + 2, h - 2, KHAKI_D)
        im.disc(x + 1, h - 1.5, 1.6, (36, 36, 34))
    im.rect(0, 0, w, 2, KHAKI)
    for y in (13, 26):
        im.rect(0, y, w, y + 2, KHAKI)
        im.rect(0, y, w, y + 1, KHAKI_L)
    return im


# === the parts, in frame order (sprites AJEP, AJEQ, AJER) ========================================================
PARTS = [
    ("bench_seat", bench_seat, "flat"), ("bench_back", bench_back, "wall"), ("bench_front", bench_front, "wall"),
    ("bench_end", bench_end, "wall"),
    ("desk_top", desk_top, "flat"), ("desk_topbare", lambda: desk_top(False), "flat"),
    ("desk_front", desk_front, "wall"), ("desk_back", desk_back, "wall"), ("desk_end", desk_end, "wall"),
    ("desk_side", desk_side, "wall"), ("desk_lamp", desk_lamp, "free"),
    ("table_top", table_top, "flat"), ("table_side", table_side, "wall"), ("table_end", table_end, "wall"),
    ("tbench_seat", tbench_seat, "flat"), ("tbench_side", tbench_side, "wall"), ("tbench_end", tbench_end, "wall"),
    ("mug", mug, "free"), ("cruet", cruet, "free"),
    ("ctr_top128", lambda: counter_top(128), "flat"), ("ctr_front128", lambda: counter_front(128), "wall"),
    ("ctr_top56", lambda: counter_top(56), "flat"), ("ctr_front56", lambda: counter_front(56), "wall"),
    ("ctr_end", counter_end, "wall"), ("urn", urn, "free"), ("cups", cups, "free"),
    ("plank_top", plank_top, "flat"), ("plank_edge", plank_edge, "wall"),
    ("plank_end", lambda: plank_edge(PLANK_D), "wall"), ("trestle_a", trestle_a, "wall"),
    ("trestle_side", trestle_side, "wall"), ("clamp", clamp, "free"),
    ("rtable_top", rtable_top, "flat"), ("rtable_side", rtable_side, "wall"), ("rtable_end", rtable_end, "wall"),
    ("wb_top", wb_top, "flat"), ("wb_front", wb_front, "wall"), ("wb_back", lambda: wb_front(True), "wall"),
    ("wb_end", wb_end, "wall"), ("wb_vice", A.n_vice, "free"), ("toolbox", toolbox, "free"),
    ("wb_parts", wb_parts, "free"),
    ("drum", drum, "free"), ("pallet_top", pallet_top, "flat"), ("pallet_side", pallet_side, "wall"),
    ("pallet_end", pallet_end, "wall"),
    ("pump_front", pump_front, "wall"), ("pump_bed_top", pump_bed_top, "flat"), ("pump_bed_end", pump_bed_end, "wall"),
    ("pump_motor_top", pump_motor_top, "flat"), ("pump_motor_end", pump_motor_end, "wall"),
    ("pump_case_top", pump_case_top, "flat"), ("pump_case_side", pump_case_side, "wall"), ("pump_pipe", pump_pipe, "free"),
    ("rack_front", rack_front, "wall"), ("rack_post", rack_post, "wall"), ("rack_side", rack_side, "wall"),
    ("rack_board", rack_board, "flat"),
    ("coal_mound", coal_mound, "wall"),
    ("sb_shelf", sb_shelf, "flat"), ("sb_shelf_edge", sb_shelf_edge, "wall"),
    ("case_top", case_top, "flat"), ("case_end", case_end, "wall"),
    ("trolley_top", trolley_top, "flat"), ("trolley_end", trolley_end, "wall"),
] + [(f"{k}_top", (lambda k: lambda: box_top(k, *BOXES[k]))(k), "flat") for k in ("cardcab", "cabinet", "filing",
                                                                                  "switchboard", "lathe", "boxfiles")] \
  + [(f"{k}_end", (lambda k: lambda: box_end(k, *BOXES[k]))(k), "wall") for k in ("cardcab", "cabinet", "filing",
                                                                                 "switchboard", "lathe", "boxfiles")]
PART_OF = {k: i for i, (k, _, _) in enumerate(PARTS)}
KIND_OF = {k: kind for k, _, kind in PARTS}
assert len(PARTS) == len(PART_OF), "a part's key twice"
assert 26 * (len(SPRS) - 1) < len(PARTS) <= 26 * len(SPRS), (len(PARTS), "every sprite of SPRS must have a frame A")
_CACHE = {}


def part(key):
    """A part's picture (drawn once a build)."""
    if key not in _CACHE:
        _CACHE[key] = dict((k, f) for k, f, _ in PARTS)[key]()
    return _CACHE[key]


def sprite_name(i):
    return f"{SPRS[i // 26]}{chr(65 + i % 26)}0"


# === the bodies: their parts from the back's middle (u along the wall, v out of it, z over the floor) ===========
def furn(name):
    """name's body: dict(W, D: its footprint u -W/2..W/2, v 0..D; parts: (key, u, v, z, face[, scale]))."""
    if name == "bench":
        W, D = BENCH_W, BENCH_D
        parts = [("bench_seat", 0, 11, SEAT, "n"), ("bench_back", 0, 3, 0, "n"), ("bench_front", 0, 17.5, 0, "n")]
        parts += [("bench_end", u, D / 2, 0, "t") for u in (-28, 0, 28)]
    elif name in ("desk", "deskbare"):
        W, D = DESK_W, DESK_D
        parts = [("desk_top" if name == "desk" else "desk_topbare", 0, D / 2, DESK_H, "n"),
                 ("desk_front", 0, D - 0.5, 0, "n"), ("desk_back", 0, 1, 0, "n"),
                 ("desk_end", -W / 2 + 0.5, D / 2, 0, "t"), ("desk_end", W / 2 - 0.5, D / 2, 0, "t"),
                 ("desk_side", -W / 2 + PED, D / 2, 0, "t")]
        if name == "desk":
            parts.append(("desk_lamp", 16, 7, DESK_H, None))
    elif name == "tableset":
        W, D = TBL_W, SET_D
        c = SET_D / 2
        parts = [("table_top", 0, c, TBL_H, "n"), ("table_side", 0, c - TBL_D / 2 + 0.5, 0, "n"),
                 ("table_side", 0, c + TBL_D / 2 - 0.5, 0, "n"),
                 ("table_end", -TBL_W / 2 + 0.5, c, 0, "t"), ("table_end", TBL_W / 2 - 0.5, c, 0, "t")]
        for bv in (TB_D / 2, SET_D - TB_D / 2):
            parts += [("tbench_seat", 0, bv, TB_H, "n"), ("tbench_side", 0, bv - TB_D / 2 + 0.5, 0, "n"),
                      ("tbench_side", 0, bv + TB_D / 2 - 0.5, 0, "n"),
                      ("tbench_end", -TBL_W / 2 + 1, bv, 0, "t"), ("tbench_end", TBL_W / 2 - 1, bv, 0, "t")]
        parts += [("mug", -9, c - 5, TBL_H, None), ("mug", 11, c + 5, TBL_H, None), ("cruet", 1, c, TBL_H, None)]
    elif name in ("counter", "countershort"):
        W = 128 if name == "counter" else 56
        D = CTR_D
        parts = [(f"ctr_top{W}", 0, D / 2, CTR_H, "n"), (f"ctr_front{W}", 0, D - 0.5, 0, "n"),
                 ("ctr_end", -W / 2 + 0.5, D / 2, 0, "t"), ("ctr_end", W / 2 - 0.5, D / 2, 0, "t"),
                 ("urn", W / 2 - 18, D / 2, CTR_H, None)]
        parts += [("cups", u, D / 2 + 2, CTR_H, None) for u in ((-52, -38, -24) if W == 128 else (-14,))]
    elif name == "trestles":
        W, D = PLANK_W, TR_D
        c = D / 2
        parts = [("plank_top", 0, c, PLANK_Z, "n"), ("plank_edge", 0, c + PLANK_D / 2, PLANK_Z - 3, "n"),
                 ("plank_edge", 0, c - PLANK_D / 2, PLANK_Z - 3, "n"),
                 ("plank_end", -PLANK_W / 2, c, PLANK_Z - 3, "t"), ("plank_end", PLANK_W / 2, c, PLANK_Z - 3, "t"),
                 ("clamp", 6, c + 1, PLANK_Z, None)]
        for u in (-TR_U, TR_U):
            parts += [("trestle_a", u, 2, 0, "n"), ("trestle_a", u, D - 2, 0, "n"), ("trestle_side", u, c, 0, "t")]
    elif name == "readtable":
        W, D = RT_W, RT_D
        parts = [("rtable_top", 0, D / 2, RT_H, "n"), ("rtable_side", 0, 0.5, 0, "n"), ("rtable_side", 0, D - 0.5, 0, "n"),
                 ("rtable_end", -W / 2 + 0.5, D / 2, 0, "t"), ("rtable_end", W / 2 - 0.5, D / 2, 0, "t"),
                 ("desk_lamp", 18, 6, RT_H, None)]
    elif name == "workbench":
        W, D = WB_W, WB_D
        parts = [("wb_top", 0, D / 2, WB_H, "n"), ("wb_front", 0, D - 0.5, 0, "n"), ("wb_back", 0, 1.5, 0, "n"),
                 ("wb_end", -W / 2 + 0.5, D / 2, 0, "t"), ("wb_end", W / 2 - 0.5, D / 2, 0, "t"),
                 ("wb_vice", 40, D - 4, WB_H, None), ("toolbox", -32, 10, WB_H, None), ("wb_parts", -4, D / 2, 0, None)]
    elif name == "drums":
        W, D = PAL_W, PAL_D
        parts = [("pallet_top", 0, D / 2, PAL_H, "n"), ("pallet_side", 0, D - 0.5, 0, "n"),
                 ("pallet_side", 0, 0.5, 0, "n"), ("pallet_end", -W / 2 + 0.5, D / 2, 0, "t"),
                 ("pallet_end", W / 2 - 0.5, D / 2, 0, "t"),
                 ("drum", -11.5, D / 2, PAL_H, None), ("drum", 11.5, D / 2, PAL_H, None)]
    elif name == "pump":
        W, D = 88, PUMP_D
        parts = [("pump_front", 0, 34, 0, "n"), ("pump_bed_top", 0, D / 2, 12, "n"),
                 ("pump_bed_end", -43.5, D / 2, 0, "t"), ("pump_bed_end", 43.5, D / 2, 0, "t"),
                 ("pump_motor_top", -20, 18, 44, "n"), ("pump_motor_end", -40, 18, 12, "t"),
                 ("pump_motor_end", 0, 18, 12, "t"), ("pump_case_top", 22, 26, 43, "n"),
                 ("pump_case_side", 36.5, 26, 13, "t"), ("pump_pipe", 22, 22, 40, None)]
    elif name == "timberrack":
        W, D = RACK_W, RACK_D
        parts = [("rack_front", 0, D - 4, 0, "n")]
        for x in RACK_POSTS:
            u = x + 2.5 - RACK_W / 2
            parts += [("rack_post", u, 2.5, 0, "n"), ("rack_side", u, D / 2, 0, "t")]
        parts += [("rack_board", 0, D / 2 - 0.5, z, "n") for z, _ in rack_levels()]
    elif name == "coal":
        W, D = 112, 48
        parts = [("art:coal", 0, 10, 0, "n"), ("coal_mound", 0, 24, 0, "n", 75), ("coal_mound", 0, 37, 0, "n", 50)]
    elif name in BOXES:
        s, D = BOXES[name]
        top, h = box_height(name, s)
        W = box_front(name, s).w
        parts = [(f"art:{name}", 0, D - 0.5, 0, "n", s)]
        if name == "case":
            parts += [("case_top", 0, D / 2, top, "n")]
            parts += [("case_end", u, D / 2, 0, "t") for u in (-W / 2 + 0.5, W / 2 - 0.5)]
        elif name == "partstrolley":
            parts += [("trolley_top", 0, D / 2, h, "n")]
            parts += [("trolley_end", u, D / 2, 0, "t") for u in (-W / 2 + 0.5, W / 2 - 0.5)]
        else:
            parts += [(f"{name}_top", 0, D / 2, top, "n")]
            parts += [(f"{name}_end", u, D / 2, 0, "t") for u in (-W / 2 + 0.5, W / 2 - 0.5)]
            if name == "switchboard":
                parts += [("sb_shelf", 0, D + 4, 29, "n"), ("sb_shelf_edge", 0, D + 7.5, 25, "n")]
                D += 8
    else:
        raise KeyError(name)
    return dict(W=W, D=D, parts=parts)


def make(out):
    """Every part's sprite (in the package always, as gfx_eve27.ART: nothing shows them unless the eve's things are
    switched on, tools/eve27.py)."""
    for i, (key, _, kind) in enumerate(PARTS):
        im = A.laid(part(key)) if kind == "flat" else part(key)       # tops drawn row 0 at the back: A.laid()
        out[f"sprites/{sprite_name(i)}.png"] = im.png(grab=(im.w // 2, im.h // 2 if kind == "flat" else im.h))
