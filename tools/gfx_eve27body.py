"""MAP27's eve: its furniture as bodies (PLAN.md, "MAP27: the eve's furniture with depth, the signs smaller (built
2026-12-06, from Vadim's play notes)"). tools/eve27.py places them (furn()); src/zscript/eve27body.zs shows them.

A piece that has a depth in life is not one picture turning to the eye but a body of pictures with fixed directions,
as the store's workbench is (gfx_eve27.BODY, tools/store27.zs; that one stays as it is, in the package for the
store's idea 1 only): a top seen from above (a flat sprite), a front, a back, ends (wall sprites), and the small
things on it free sprites standing on its top. This is the same technique made general for the whole eve, in the
package always (as gfx_eve27.ART is): sprites AJEP, AJEQ, AJER, AJET, AJEW (26 frames each, in PARTS' order), editor
numbers 20320 (free, turns to the eye), 20321 (wall: upright, facing its angle), 20322 (flat: lying, laid across its
angle). A part may be stretched in its width alone (eve27body.zs args[2]): the runs along walls (eve27.pipe_run, rail),
whose pictures are the same down every column.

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

import gfx_run27
import gfx_eve27 as A
from gfx import Img, shade
from gfx_bus import blend
from gfx_eve27 import BRASS, BRASS_D, GREEN, STEEL, grain, legs, spr
from gfx_look17_4 import INK, KHAKI, KHAKI_D, KHAKI_L, LINO, PALE, PAPER, RED, WOOD, WOOD_D, khaki_box, stencil

SPRS = ("AJEP", "AJEQ", "AJER", "AJET", "AJEW")             # (not AJES: the store's bench; not AJEU, AJEV: textures)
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


# === the boiler house's feed (g3, g12; Vadim, 2026-12-08: "what the idea of that piece of pipe drawn on the wall?") ==
# A pair of pipes held off the wall on brackets, the run a body along whole wall lines (eve27.pipe_run): the copper
# return over the green-grey feed, each PIPE_DIA across, PIPE_GAP between, their middles PIPE_V out of the wall (the
# front PIPE_OUT); seen from below (the eye at 41 is under every run) their undersides as flats. A part's foot is the
# run's z (the feed's underside) unless said. Every picture of the run's length is the same down its columns, so that
# it is stretched to a wall's length (eve27body.zs: args[2], the width in hundredths) without a seam.
PIPE_DIA, PIPE_GAP = 8, 4
PAIR_H = 2 * PIPE_DIA + PIPE_GAP          # 20: the feed z 0..8, the return z 12..20
PIPE_V, PIPE_OUT = 5, 9
STRIP = 64                                # the run's pictures' width (stretched to the length)
CU, GRN = (118, 74, 44), (84, 96, 82)     # the return's copper (rust-brown paint), the feed's green-grey
IRONC = (52, 50, 46)
WHEEL = (176, 40, 32)
RUN_Z = {"walk": 76, "way": 52}           # the feed's underside over the floor: the cistern's walk (128 high: over
                                          # the gauge board and the pump's riser), the way 117 (88 high); both at 92
                                          # over the map's 0, so that through the doorway between them they are level
PUMP_RISE = 40                            # the pump's riser stands on its case's top, z 40 (furn "pump")


def cyl(f):
    """A cylinder's light across it, f 0..1 from its top (lit from above and the front)."""
    return 0.55 + 0.62 * math.sin(math.pi * f) ** 0.8 + (0.18 if 0.18 < f < 0.32 else 0)


def pipe_band(im, x1, x2, y1, d, c):
    for k in range(d):
        im.rect(x1, y1 + k, x2, y1 + k + 1, shade(c, cyl((k + 0.5) / d)))


def pipe_front():
    """The pair from the front: the return (rows 0..8), clear, the feed (rows 12..20); the same down every column."""
    im = blank(STRIP, PAIR_H)
    pipe_band(im, 0, STRIP, 0, PIPE_DIA, CU)
    pipe_band(im, 0, STRIP, PIPE_DIA + PIPE_GAP, PIPE_DIA, GRN)
    return im


def pipe_under(c):
    """A pipe from below (rows along v: row 0 at the wall), the light falling off to both sides."""
    im = blank(STRIP, PIPE_DIA)
    for k in range(PIPE_DIA):
        f = (k + 0.5) / PIPE_DIA
        im.rect(0, k, STRIP, k + 1, shade(c, 0.42 + 0.3 * math.sin(math.pi * f)))
    return im


def pipe_seg():
    """The feed from its side, 16 long: the riser's branch to the run (face t, stretched)."""
    im = blank(16, PIPE_DIA)
    pipe_band(im, 0, 16, 0, PIPE_DIA, GRN)
    return im


def branch_under():
    """The branch from below (it runs along v: its columns across it, its rows along it)."""
    im = blank(PIPE_DIA, 16)
    for k in range(PIPE_DIA):
        im.rect(k, 0, k + 1, 16, shade(GRN, 0.42 + 0.3 * math.sin(math.pi * (k + 0.5) / PIPE_DIA)))
    return im


def pipe_bracket():
    """A bracket from the side (face t; column 0 the front, v 10; the last the wall): the back plate on the wall, an
    arm out to each pipe and the clamp round it, the pipe's round section inside. 24 high, its foot 2 under the run."""
    im = blank(10, PAIR_H + 4)
    im.rect(8, 0, 10, PAIR_H + 4, shade(IRONC, 0.9))
    im.rect(8, 0, 9, PAIR_H + 4, shade(IRONC, 1.3))
    for cy in (2 + PIPE_DIA / 2, 2 + PIPE_DIA + PIPE_GAP + PIPE_DIA / 2):
        im.rect(4, int(cy) - 1, 9, int(cy) + 1, IRONC)
        im.disc(4.5, cy - 0.5, 5.2, IRONC)
        im.disc(4.5, cy - 0.5, 4.2, shade(IRONC, 1.35))
        c = CU if cy < 10 else GRN
        im.disc(4.5, cy - 0.5, 3.6, shade(c, 0.8))
        im.disc(3.8, cy - 1.2, 1.6, shade(c, 1.15))
    return im


def pipe_strap():
    """A bracket's clamps from the front (over the pipes' fronts): a band round each, a bar between. Foot 2 under."""
    im = blank(3, PAIR_H + 4)
    for y1 in (1, 1 + PIPE_DIA + PIPE_GAP):
        im.rect(0, y1, 3, y1 + PIPE_DIA + 2, IRONC)
        im.rect(0, y1, 3, y1 + 1, shade(IRONC, 1.5))
        im.rect(0, y1 + PIPE_DIA + 1, 3, y1 + PIPE_DIA + 2, shade(IRONC, 0.7))
        im.rect(1, y1 + 2, 2, y1 + PIPE_DIA, shade(IRONC, 1.25))
    im.rect(1, 1 + PIPE_DIA + 2, 2, 1 + PIPE_DIA + PIPE_GAP, shade(IRONC, 0.8))
    return im


def pipe_flange():
    """A bolted joint from the front: a collar a little larger than each pipe, in its own paint, two bolt heads."""
    im = blank(4, PAIR_H + 4)
    for y1, c in ((1, CU), (1 + PIPE_DIA + PIPE_GAP, GRN)):
        for k in range(PIPE_DIA + 2):
            im.rect(0, y1 + k, 4, y1 + k + 1, shade(c, 0.85 * cyl((k + 0.5) / (PIPE_DIA + 2))))
        im.rect(1, y1, 3, y1 + PIPE_DIA + 2, shade(c, 0.62))
        im.rect(1, y1 + 1, 2, y1 + PIPE_DIA + 1, shade(c, 1.05))
        im.set(1, y1, shade(IRONC, 1.6))
        im.set(1, y1 + PIPE_DIA + 1, shade(IRONC, 1.2))
    return im


def pipe_cap(right=True):
    """The run's last 6 from the front where it turns into the wall: each pipe darkening as it turns away."""
    im = blank(6, PAIR_H)
    for y1, c in ((0, CU), (PIPE_DIA + PIPE_GAP, GRN)):
        for x in range(6):
            f = 1 - 0.55 * ((x + 0.5) / 6) ** 1.5 if right else 1 - 0.55 * ((5.5 - x) / 6) ** 1.5
            for k in range(PIPE_DIA):
                im.set(x, y1 + k, shade(c, cyl((k + 0.5) / PIPE_DIA) * f))
    return im


def pipe_elbow():
    """The bend into the wall from the run's end (face t; column 0 the front): each pipe a band from the wall,
    rounded at the front where it comes round from along the wall."""
    im = blank(10, PAIR_H)
    for y1, c in ((0, CU), (PIPE_DIA + PIPE_GAP, GRN)):
        r = PIPE_DIA / 2
        cy = y1 + r
        for y in range(y1, y1 + PIPE_DIA):
            for x in range(10):
                dx = max(0, PIPE_V - (x + 0.5) + 0.5) if x < PIPE_V else 0
                dy = (y + 0.5) - cy
                if dx * dx + dy * dy <= r * r:
                    f = cyl((y - y1 + 0.5) / PIPE_DIA) * (0.75 + 0.25 * min(1, (x + 0.5) / 6))
                    im.set(x, y, shade(c, f))
    return im


def wall_flange():
    """Where the pair goes into the wall: a plate on the wall, four bolts, rust run from them. Foot 4 under the run."""
    im = blank(14, PAIR_H + 8)
    fill(im, 0, 0, 14, PAIR_H + 8, shade(IRONC, 1.1), 6101, 3)
    im.frame(0, 0, 14, PAIR_H + 8, shade(IRONC, 0.75), 1)
    im.rect(0, 0, 14, 1, shade(IRONC, 1.45))
    for x, y in ((2, 2), (11, 2), (2, PAIR_H + 5), (11, PAIR_H + 5)):
        im.rect(x, y, x + 1, y + 1, shade(IRONC, 1.8))
        im.rect(x, y + 1, x + 1, min(PAIR_H + 8, y + 4), (120, 64, 36))
    return im


def pipe_valvebody():
    """A stop valve on the feed from the front: its iron body round the pipe, its flanges, the gland. Foot 3 under."""
    im = blank(12, PIPE_DIA + 6)
    for x1, x2 in ((0, 2), (10, 12)):
        im.rect(x1, 1, x2, PIPE_DIA + 5, shade(IRONC, 1.15))
        im.rect(x1, 1, x2, 2, shade(IRONC, 1.6))
    im.disc(6, 3 + PIPE_DIA / 2, 5.4, IRONC)
    im.disc(5.2, 2.2 + PIPE_DIA / 2, 3.2, shade(IRONC, 1.45))
    im.disc(6, 3 + PIPE_DIA / 2, 2.2, shade(IRONC, 0.7))
    return im


def pipe_wheel():
    """The valve's hand wheel, facing out: its rim, four spokes, the hub (13 across)."""
    im = blank(13, 13)
    im.disc(6.5, 6.5, 6.5, WHEEL)
    im.disc(6.5, 6.5, 4.8, CLEAR)
    for y in range(13):
        for x in range(13):
            p = im.px[y * 13 + x]
            if p[3] and x + y < 10:
                im.px[y * 13 + x] = list(shade(WHEEL, 1.3)) + [255]
    im.rect(6, 1, 7, 12, shade(WHEEL, 0.85))
    im.rect(1, 6, 12, 7, shade(WHEEL, 0.85))
    im.disc(6.5, 6.5, 2.1, shade(WHEEL, 0.65))
    im.set(6, 6, (40, 40, 38))
    return im


def flow(right=True):
    """FLOW stencilled on the feed's front with an arrow the way the water goes (as the viewer sees it)."""
    im = blank(36, PIPE_DIA)
    tmp = blank(36, PIPE_DIA)
    stencil(tmp, "FLOW", 0 if right else 11, 1, PALE, seed=6131 if right else 6132, wear=0.08)
    ax = (26, 35) if right else (0, 9)
    for y in range(PIPE_DIA):
        for x in range(36):
            if tmp.px[y * 36 + x][3]:
                im.px[y * 36 + x] = list(tmp.px[y * 36 + x])
    im.rect(ax[0], 3, ax[1] - 2, 5, PALE)                     # the arrow's shaft and head
    tip = ax[1] - 1 if right else ax[0]
    for k in range(4):
        x = tip - k if right else tip + k
        im.rect(x, 4 - k, x + 1, 4 + k, PALE)
    return im


def pump_riser():
    """The pump's riser from its case (z 40) up to the feed, in the feed's paint, an elbow at its top turning back to
    the wall (it goes on as the branch, eve27.g3), its flange and its gauge as n_pump drew them."""
    h = RUN_Z["walk"] + PIPE_DIA - PUMP_RISE
    im = blank(24, h)
    for x in range(8, 16):
        im.rect(x, 4, x + 1, h, shade(GRN, 0.7 + 0.5 * math.sin(math.pi * (x - 8 + 0.5) / 8)))
    for y in range(PIPE_DIA):                                 # the elbow: the feed's paint, lit as a ball
        for x in range(7, 17):
            dx, dy = x + 0.5 - 12, y + 0.5 - 4.5
            if dx * dx + dy * dy <= 22 or (y >= 4 and 8 <= x < 16):
                f = 1.15 - 0.09 * math.hypot(dx + 1.5, dy + 1.5)
                im.set(x, y, shade(GRN, max(0.45, f)))
    yf = h - 24                                               # (n_pump's flange and gauge, from the foot up)
    im.rect(5, yf, 19, yf + 4, (80, 54, 36))
    im.rect(16, yf + 11, 18, yf + 13, (50, 50, 46))
    im.disc(20, yf + 12, 4, (50, 50, 46))
    im.disc(20, yf + 12, 2.6, (206, 198, 168))
    im.set(20, yf + 10, RED)
    return im


# --- the gauge board (g3): a shallow box on the wall under the run, its taps going up into the feed ---------------
GB_S = 60                                 # the board drawn for MAP11's wall (108 by 70), at 60 hundredths: 65 by 42
GB_ROWS, GB_D = 70, 5
GB_TOP = 62                               # the board's top over the walk's floor: its middle (62 - 21) at 41, the eye's


def gb_front():
    """MAP11's gauge board (gfx_eve27 "gauges"), its board alone: the pipes it stood on to the floor cut off."""
    im, _ = A.painted("gauges")
    out = blank(im.w, GB_ROWS)
    out.px = [list(p) for p in im.px[:GB_ROWS * im.w]]
    return out


def gb_colour():
    im = gb_front()
    return tuple(im.px[(GB_ROWS // 2) * im.w + 2][:3])       # (its frame, at the left edge)


def gb_top():
    """Its top (row 0 at the wall), in the frame's colour, the front edge lit; at GB_S."""
    c = gb_colour()
    w = gb_front().w
    im = blank(w, round(GB_D * 100 / GB_S))
    fill(im, 0, 0, w, im.h, shade(c, 1.05), 6141, 2)
    im.rect(0, im.h - 1, w, im.h, shade(c, 1.35))
    return im


def gb_end():
    """Its end (column 0 the front), at GB_S."""
    c = gb_colour()
    im = blank(round(GB_D * 100 / GB_S), GB_ROWS)
    fill(im, 0, 0, im.w, GB_ROWS, shade(c, 0.8), 6142, 2)
    im.rect(0, 0, 1, GB_ROWS, shade(c, 1.1))
    return im


def tap():
    """A gauge's tapping: a thin pipe up from the board into the feed, a union half way (free: thin and round)."""
    h = RUN_Z["walk"] - GB_TOP
    im = blank(4, h)
    for x in range(1, 3):
        im.rect(x, 0, x + 1, h, shade((110, 70, 44), (1.15, 0.75)[x - 1]))
    im.rect(0, h // 2 - 1, 4, h // 2 + 1, (60, 58, 52))
    im.rect(0, 0, 4, 1, (60, 58, 52))
    return im


# --- the rail of the fire point (g1) and of the canteen's pans (g2): a bar on two brackets 9 out of the wall -----
RAIL_OUT, RAIL_H, RAIL_D = 9, 3, 2


def rail_front():
    im = blank(32, RAIL_H)
    for y, f in enumerate((1.45, 1.0, 0.62)):
        im.rect(0, y, 32, y + 1, shade(STEEL, f * 0.8))
    return im


def rail_top():
    im = blank(32, RAIL_D)
    im.rect(0, 0, 32, RAIL_D, shade(STEEL, 0.95))
    im.rect(0, RAIL_D - 1, 32, RAIL_D, shade(STEEL, 1.15))
    return im


def rail_bracket():
    """A bracket from the side (column 0 the front, v 9): the arm under the bar, a stay down to the wall plate."""
    im = blank(RAIL_OUT, 9)
    c = shade(KHAKI_D, 0.85)
    im.rect(0, 0, RAIL_OUT, 2, c)
    im.rect(0, 0, RAIL_OUT, 1, shade(c, 1.4))
    im.rect(RAIL_OUT - 2, 0, RAIL_OUT, 9, c)
    for k in range(RAIL_OUT - 2):                             # the stay: from under the arm's front to the plate's foot
        im.rect(1 + k, 2 + k, 3 + k, 3 + k, c)
    return im


def bucket():
    """A fire bucket hung from the rail (free: round): its wire handle over the bar, the red body with its rolled rim,
    the round bottom of a fire bucket, lit from the left. 12 high under its handle."""
    im = blank(12, 17)
    for x in range(1, 11):                                    # the handle, an arc
        y = round(4.6 - 4.4 * math.sin(math.pi * (x - 0.5) / 10))
        im.set(x, max(0, y), (46, 44, 40))
    for y in range(4, 17):
        f = (y - 4) / 12
        half = 6 - 1.3 * f - (1.4 if y == 15 else 3.0 if y == 16 else 0)
        for x in range(12):
            u = (x + 0.5 - 6) / max(0.5, half)
            if abs(u) <= 1:
                im.set(x, y, shade(RED, 0.62 + 0.55 * (1 - (u + 0.35) ** 2 / 1.8)))
    im.rect(0, 4, 12, 6, shade(RED, 1.25))                    # the rim
    im.rect(0, 5, 12, 6, shade(RED, 0.8))
    return im


def extinguisher():
    """The extinguisher standing at the wall's foot (free: a cylinder): red, a domed top, the head and lever, the hose
    down its side, a cream label. 26 high."""
    im = blank(11, 26)
    for y in range(5, 26):
        for x in range(1, 9):
            u = (x + 0.5 - 5) / 4
            im.set(x, y, shade(RED, 0.6 + 0.62 * (1 - (u + 0.3) ** 2 / 1.7)))
    for x in range(2, 8):
        im.set(x, 4, shade(RED, 0.95))
    im.rect(4, 1, 6, 4, (40, 40, 38))                         # the head
    im.rect(2, 0, 8, 1, (60, 60, 56))                         # the lever
    im.rect(6, 2, 9, 3, (40, 40, 38))                         # the hose
    im.rect(9, 2, 10, 18, (30, 30, 28))
    im.rect(8, 18, 10, 20, (30, 30, 28))
    im.rect(2, 11, 8, 17, (222, 214, 186))                    # the label
    im.rect(3, 12, 7, 13, RED)
    im.rect(3, 14, 7, 15, (110, 104, 90))
    im.rect(1, 25, 9, 26, shade(RED, 0.45))
    return im


# --- the canteen's pans and jars (g2) ---------------------------------------------------------------------------
PAN = (124, 122, 116)


def pan(r):
    """A pan hung from the rail (a wall part facing out: flat as a pan): the hook over the bar, the handle down, the
    pan seen from inside, its rim lit at the top and its dish darker."""
    w = 2 * r
    h = 12 + 2 * r
    im = blank(w, h)
    cx = r - 0.5
    im.rect(int(cx), 0, int(cx) + 1, 3, (54, 54, 52))           # the hook
    im.rect(int(cx) - 1, 0, int(cx), 1, (54, 54, 52))
    im.rect(int(cx), 3, int(cx) + 1, 13, shade(PAN, 0.6))       # the handle
    im.rect(int(cx) + 1, 3, int(cx) + 2, 13, shade(PAN, 0.85))
    im.disc(cx + 0.5, 12 + r, r, shade(PAN, 0.95))
    im.disc(cx + 0.5, 12 + r, r - 1.6, shade(PAN, 0.7))
    im.disc(cx + 1.2, 12.8 + r, r - 3.2, shade(PAN, 0.6))
    for y in range(12, 12 + r):
        for x in range(w):
            p = im.px[y * w + x]
            if p[3] and math.hypot(x + 0.5 - cx - 0.5, y + 0.5 - 12 - r) > r - 1.6:
                im.px[y * w + x] = list(shade(PAN, 1.25)) + [255]
    return im


def ladle():
    im = blank(6, 24)
    im.rect(2, 0, 3, 3, (54, 54, 52))
    im.rect(1, 0, 2, 1, (54, 54, 52))
    im.rect(2, 3, 3, 19, shade(PAN, 0.95))
    im.rect(3, 3, 4, 19, shade(PAN, 0.65))
    im.disc(3, 20.5, 3, shade(PAN, 0.95))
    im.disc(3.4, 20.9, 1.8, shade(PAN, 0.62))
    return im


SHELF_D = 8


def shelf_top():
    im = blank(32, SHELF_D)
    fill(im, 0, 0, 32, SHELF_D, WOOD, 6161, 3)
    im.rect(0, SHELF_D - 1, 32, SHELF_D, shade(WOOD, 1.2))
    return im


def shelf_edge():
    im = blank(32, 3)
    im.rect(0, 0, 32, 3, shade(WOOD, 0.9))
    im.rect(0, 0, 32, 1, shade(WOOD, 1.2))
    im.rect(0, 2, 32, 3, WOOD_D)
    return im


def jar(w, h, c):
    """A jar on the shelf (free: round): its lid, its paper label, lit from the left."""
    im = blank(w, h)
    for x in range(w):
        f = 0.7 + 0.45 * math.sin(math.pi * (x + 0.5) / w) - 0.12 * (x / w)
        im.rect(x, 3, x + 1, h, shade(c, f))
        im.rect(x, 0, x + 1, 3, shade((40, 40, 44), 0.8 + 0.5 * math.sin(math.pi * (x + 0.5) / w)))
    im.rect(2, h // 2 - 1, w - 2, h // 2 + 3, PAPER)
    return im


# === the parts, in frame order (sprites AJEP, AJEQ, AJER, AJET, AJEW) ============================================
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
    ("pump_case_top", pump_case_top, "flat"), ("pump_case_side", pump_case_side, "wall"), ("pump_riser", pump_riser, "free"),
    ("rack_front", rack_front, "wall"), ("rack_post", rack_post, "wall"), ("rack_side", rack_side, "wall"),
    ("rack_board", rack_board, "flat"),
    ("coal_mound", coal_mound, "wall"),
    ("sb_shelf", sb_shelf, "flat"), ("sb_shelf_edge", sb_shelf_edge, "wall"),
    ("case_top", case_top, "flat"), ("case_end", case_end, "wall"),
    ("trolley_top", trolley_top, "flat"), ("trolley_end", trolley_end, "wall"),
] + [(f"{k}_top", (lambda k: lambda: box_top(k, *BOXES[k]))(k), "flat") for k in ("cardcab", "cabinet", "filing",
                                                                                  "switchboard", "lathe", "boxfiles")] \
  + [(f"{k}_end", (lambda k: lambda: box_end(k, *BOXES[k]))(k), "wall") for k in ("cardcab", "cabinet", "filing",
                                                                                 "switchboard", "lathe", "boxfiles")] \
  + [   # (2026-12-08) the feed's run (g3, g12), the gauge board (g3), the fire point (g1), the pans and jars (g2)
    ("pipe_front", pipe_front, "wall"), ("pipe_under_cu", lambda: pipe_under(CU), "flat"),
    ("pipe_under_gr", lambda: pipe_under(GRN), "flat"), ("pipe_bracket", pipe_bracket, "wall"),
    ("pipe_strap", pipe_strap, "wall"), ("pipe_flange", pipe_flange, "wall"), ("pipe_valvebody", pipe_valvebody, "wall"),
    ("pipe_wheel", pipe_wheel, "wall"), ("flow_r", flow, "wall"), ("flow_l", lambda: flow(False), "wall"),
    ("pipe_cap_r", pipe_cap, "wall"), ("pipe_cap_l", lambda: pipe_cap(False), "wall"), ("pipe_elbow", pipe_elbow, "wall"),
    ("wall_flange", wall_flange, "wall"), ("pipe_seg", pipe_seg, "wall"), ("branch_under", branch_under, "flat"),
    ("gb_front", gb_front, "wall"), ("gb_top", gb_top, "flat"), ("gb_end", gb_end, "wall"), ("tap", tap, "free"),
    ("rail_front", rail_front, "wall"), ("rail_top", rail_top, "flat"), ("rail_bracket", rail_bracket, "wall"),
    ("bucket", bucket, "free"), ("extinguisher", extinguisher, "free"),
    ("pan_big", lambda: pan(8), "wall"), ("pan_small", lambda: pan(6), "wall"), ("ladle", ladle, "wall"),
    ("shelf_top", shelf_top, "flat"), ("shelf_edge", shelf_edge, "wall"),
    ("jar_a", lambda: jar(8, 12, (176, 60, 50)), "free"), ("jar_b", lambda: jar(7, 9, (190, 170, 110)), "free"),
    ("jar_c", lambda: jar(9, 14, (120, 150, 110)), "free"),
] + gfx_run27.PARTS                 # the big run's front in the cave (eve27.run27), and what is left of it (map27.zs TornRun)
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
                 ("pump_case_side", 36.5, 26, 13, "t"), ("pump_riser", 22, 22, PUMP_RISE, None)]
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
