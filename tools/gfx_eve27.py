"""MAP27's eve: its own things, the art (tools/eve27.py places them; src/zscript/eve27.zs shows them; PLAN.md, "MAP27:
the eve's own things, the board (built 2026-12-06)").

The eve is Refueling Base in the Institute's look 3, MAP11's Post Box, whose walls, floors and ceilings are not up for
choice. What is drawn here stands in front of them and hangs on them, in Post Box's manner: khaki steel, brown wood,
brown lino, pale boards in a thin dark frame, red stencils, yellowed paper, rust run from a screw.

Most of it is the Institute's own, reused as it was drawn for maps 11 to 19 (CUT: a picture of gfx_institute.py,
gfx_institute2.py or gfx_look17_4.py drawn twice, on two plain grounds, and cut out where the two differ: the
picture's own pixels and nothing of the wall it was painted on; FRONT: a piece of furniture's side, drawn for
MAP11 or MAP18 as a texture, stood up as a thing). Only what no level has is drawn new (NEW).

Every thing is a frame of the sprites AJEA, AJEB, AJEC, AJED, AJEE (26 frames each, in ART's order: eve27.zs SPRS); its
origin is the middle of its foot. `base` is how high its foot stands over the floor where it was first drawn for a
wall (a picture keeps its height on the wall): eve27.py hangs it there unless it says otherwise.

Textures and a flat (the paint of the memorable rows and of the round hall's roof-light):
  AJEVHO   192 by 256: the canteen's wall with HOIST stencilled on it and yellow and black edging at its foot (M1,
           block 25's four faces, 192 each)
  AJEVD1   64 by 256: the pump room's wall with a depth scale, its figures and the red line (M2, the faces of the
           pool's piers toward the walk); AJEVD2 the same wall with the red line only (their other faces)
  AJEVSC   2048 by 256: the hall's wall (the gallery's) with a painted scale, a tick every 64 and a figure every 128,
           0 at the gallery's north end (M3)
  AJEVKR   64 by 64 flat: the round hall's roof-light as one large pane in a heavy iron frame (G4)

The door's tests (AJAR_DOORTEST27, eve27.py doortests; PLAN.md, "MAP27: the door's tests, the board (built
2026-12-06)"): the frames dt_table, dt_reel, dt_line and dt_coil (flat sprites: their origin the middle), dt_log, dt_ruler
of the same sprites; the patch AJEVGA (the gauges, 128 by 60) and TEXTURES' sprite AJHG A0 and picture AJHHG6: The
Chasm's door (id's BIGDOOR3 by name, as gfx_hinge's AJH6, AJHH6) with the gauges laid over it. D, the study: the
frames dt_lamp, dt_cable (flat), dt_trestle, the five finds dt_rock, dt_jar, dt_panel, dt_torch, dt_skull, the sketches
dt_sketch1 to 4, dt_rack; dt_panel, dt_torch and dt_skull are TEXTURES' sprites (id_textures: id's BRNPOIS, TREDA0 and
SKULA1 by name, cut and darkened, with what is drawn round them, the patches AJEVP1, AJEVP2, AJEVT1, AJEVS1, AJEVS2).
"""
import math
import random

import gfx_clockdoor as CD
import gfx_institute as GI
import gfx_institute2 as GI2
import gfx_look17_4 as L4
from gfx import Img, digit, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot
from gfx_look17_4 import (FRAME, INK, KHAKI, KHAKI_D, KHAKI_L, LINO, PALE, PAPER, RED, SHADOW, WOOD, WOOD_D, board,
                          khaki_box, lines, paper, stencil, words)

SPRS = ("AJEA", "AJEB", "AJEC", "AJED", "AJEE")
BRASS, BRASS_D, BRASS_L = (176, 140, 70), (110, 84, 40), (222, 192, 116)
IRON = (58, 56, 50)
GREEN = GI.IGREEN                       # the Institute's green enamel (84, 118, 98)
STEEL = (150, 152, 146)
YELLOW, BLACK = (214, 174, 40), (28, 26, 24)
MAG, GRN = (255, 0, 255), (0, 255, 0)


# === cutting a picture out of its wall ===================================================================
def cutout(draw, w, h):
    """draw(bg) paints a picture on bg (an Img w by h); it is drawn on two plain grounds, and what differs is the
    ground: a pixel the picture covers at least half keeps its colour, the rest is clear. Cropped to what is left.
    -> (Img, base): base, the height of its foot over the floor when the picture's foot is the texture's (row h - 1
    the floor)."""
    a, b = draw(Img(w, h, MAG)), draw(Img(w, h, GRN))
    out = Img(w, h, (0, 0, 0, 0))
    for i, (p, q) in enumerate(zip(a.px, b.px)):
        d = [p[k] - q[k] for k in range(3)]
        g = [MAG[k] - GRN[k] for k in range(3)]
        f = 1 - sum(abs(x) for x in d) / sum(abs(x) for x in g)          # how much of the picture is in it
        if f >= 0.5:
            c = [max(0, min(255, round((q[k] - GRN[k] * (1 - f)) / f))) for k in range(3)]
            out.px[i] = c + [255]
    return crop(out)


def crop(im):
    xs = [i % im.w for i, p in enumerate(im.px) if p[3]]
    ys = [i // im.w for i, p in enumerate(im.px) if p[3]]
    x0, x1, y0, y1 = min(xs), max(xs) + 1, min(ys), max(ys) + 1
    out = Img(x1 - x0, y1 - y0, (0, 0, 0, 0))
    for y in range(y0, y1):
        out.px[(y - y0) * out.w:(y - y0 + 1) * out.w] = [list(p) for p in im.px[y * im.w + x0:y * im.w + x1]]
    return out, im.h - y1


def institute(fn, *args):
    """A picture of MAP11 (gfx_institute) or MAP13/14 (gfx_institute2), look 3, cut out of the wall it was painted on."""
    def draw(bg):
        saved = GI.on_wall, GI2.on_wall
        GI.on_wall = GI2.on_wall = lambda n, part, w, shift=0: Img(w, GI.HEIGHT.get(part, 256), bg.px[0][:3])
        try:
            return fn(3, *args)
        finally:
            GI.on_wall, GI2.on_wall = saved
    probe = draw(Img(1, 1, MAG))
    return cutout(draw, probe.w, probe.h)


def look4(pid, w=128):
    """A picture of MAP17's and MAP18's own things (gfx_look17_4, look 4), cut out of its wall."""
    return cutout(lambda bg: L4.picture(pid, bg), w, 256)


def front(im):
    """A piece of furniture's side (a texture), stood up as a thing: as it is, its foot on the floor."""
    return im, 0


def grain(im, x1, y1, x2, y2, a=3, seed=0):
    """gfx_look17_4.grain for a sprite: noise on what is drawn, the clear left clear."""
    rnd = random.Random(seed)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            p = im.px[y * im.w + x]
            d = rnd.randint(-a, a)
            if p[3]:
                im.px[y * im.w + x] = [max(0, min(255, p[0] + d)), max(0, min(255, p[1] + d)), max(0, min(255, p[2] + d)), p[3]]


# === new things ===========================================================================================
def spr(w, h):
    return Img(w, h, (0, 0, 0, 0))


def legs(im, xs, y1, y2, c=KHAKI_D, w=2):
    for x in xs:
        im.rect(x, y1, x + w, y2, c)
        im.rect(x, y1, x + 1, y2, shade(c, 1.3))


def slats(im, x1, x2, y, n, c=WOOD, h=3):
    for k in range(n):
        im.rect(x1, y + k * (h + 1), x2, y + k * (h + 1) + h, shade(c, 1.06 - 0.06 * k))
        im.rect(x1, y + k * (h + 1) + h - 1, x2, y + k * (h + 1) + h, shade(c, 0.6))


def n_bench(w=64):
    """A bench: three slats on a khaki steel frame, its back to the wall."""
    im = spr(w, 34)
    slats(im, 1, w - 1, 2, 3)                                   # the back
    im.rect(1, 16, w - 1, 20, shade(WOOD, 0.95))                # the seat
    im.rect(1, 19, w - 1, 20, WOOD_D)
    legs(im, (3, w // 2 - 1, w - 5), 2, 34)
    im.rect(3, 28, w - 3, 30, KHAKI_D)
    grain(im, 0, 0, w, 34, 2, 2701 + w)
    return im, 0


def n_desk(lamp=True, book=True):
    """A desk: brown wood, a bank of drawers, a lino top; a green-shaded lamp, an open ledger."""
    im = spr(72, 64)
    top = 26
    im.rect(2, top, 70, top + 4, LINO)
    im.rect(2, top, 70, top + 1, shade(LINO, 1.35))
    im.rect(4, top + 4, 68, 64, shade(WOOD, 0.8))
    im.rect(4, top + 4, 26, 62, WOOD)
    for y in range(top + 6, 60, 9):                             # the drawers
        im.frame(6, y, 24, y + 8, WOOD_D, 1)
        im.rect(13, y + 3, 17, y + 4, (60, 56, 50))
    im.rect(28, top + 6, 66, top + 10, shade(WOOD, 0.9))
    im.rect(28, top + 10, 66, 64, (28, 24, 20))                 # the knee hole
    legs(im, (64,), top + 10, 64, WOOD_D, 3)
    if lamp:
        im.rect(56, top - 12, 58, top, (60, 60, 54))
        im.rect(50, top - 16, 64, top - 11, (52, 92, 62))       # the green shade
        im.rect(50, top - 12, 64, top - 11, (255, 236, 170))
        im.rect(53, top - 2, 61, top, (60, 60, 54))
    if book:
        im.rect(12, top - 3, 40, top, (232, 226, 204))
        im.rect(25, top - 3, 27, top, (150, 130, 110))
        for x in range(14, 24, 3):
            im.set(x, top - 2, INK)
    grain(im, 0, 0, 72, 64, 2, 2711)
    return im, 0


def n_table_set():
    """A canteen table and its two benches, end on: a lino top on khaki legs, a cruet and two mugs."""
    im = spr(88, 44)
    for x0 in (0, 70):                                          # the benches either side
        im.rect(x0 + 1, 24, x0 + 17, 28, WOOD)
        im.rect(x0 + 1, 27, x0 + 17, 28, WOOD_D)
        legs(im, (x0 + 3, x0 + 14), 28, 44)
    im.rect(14, 14, 74, 19, LINO)                               # the table
    im.rect(14, 14, 74, 15, shade(LINO, 1.35))
    im.rect(14, 18, 74, 19, shade(LINO, 0.6))
    legs(im, (20, 66), 19, 44, KHAKI_D, 3)
    im.rect(22, 38, 68, 40, KHAKI_D)
    im.rect(36, 8, 40, 14, (226, 226, 220))                     # mugs, a cruet
    im.rect(48, 9, 52, 14, (226, 226, 220))
    im.rect(43, 10, 45, 14, (120, 40, 30))
    grain(im, 0, 0, 88, 44, 2, 2721)
    return im, 0


def n_counter(w=128):
    """A serving counter: khaki steel front, a lino top, a steel urn with its tap at one end, cups stacked."""
    im = spr(w, 74)
    top = 30
    khaki_box(im, 1, top, w - 3, 72, seed=2731)
    for x in range(1, w - 3, 32):
        im.rect(x, top + 4, x + 1, 72, KHAKI_D)
    im.rect(0, top - 4, w - 1, top, LINO)
    im.rect(0, top - 4, w - 1, top - 3, shade(LINO, 1.35))
    ux = w - 30                                                 # the urn
    for x in range(ux, ux + 20):
        f = 0.6 + 0.6 * math.sin(math.pi * (x - ux + 0.5) / 20)
        im.rect(x, 2, x + 1, top - 4, shade(STEEL, f))
    im.rect(ux - 1, 0, ux + 21, 3, shade(STEEL, 0.8))
    im.rect(ux + 8, top - 12, ux + 12, top - 9, (40, 40, 40))   # the tap
    im.rect(ux + 9, top - 9, ux + 11, top - 6, (40, 40, 40))
    for k in range(3):                                          # cups stacked, saucers
        x = 10 + k * 16
        for j in range(3):
            im.rect(x, top - 7 - j * 5, x + 9, top - 4 - j * 5, (232, 230, 220))
            im.rect(x, top - 5 - j * 5, x + 9, top - 4 - j * 5, (180, 178, 170))
    grain(im, 0, 0, w, 74, 2, 2732)
    return im, 0


def n_keyboard():
    """The porter's key board: a wooden board, rows of brass hooks, keys on numbered tags, one hook empty in four."""
    im = spr(80, 64)
    im.rect(1, 1, 79, 63, SHADOW)
    im.rect(0, 0, 78, 62, WOOD)
    im.frame(0, 0, 78, 62, WOOD_D, 2)
    grain(im, 2, 2, 76, 60, 3, 2741)
    rnd = random.Random(2742)
    n = 1
    for y in (8, 26, 44):
        for x in range(6, 74, 11):
            im.rect(x + 2, y, x + 4, y + 3, BRASS)
            if rnd.random() > 0.22:
                im.rect(x + 2, y + 3, x + 4, y + 9, (150, 150, 140))     # the key
                im.rect(x, y + 8, x + 6, y + 15, PALE)                  # its tag
                im.set(x + 3, y + 11, RED)
            n += 1
    im.rect(20, 56, 58, 61, PALE)
    words(im, "KEYS", 39, 56, RED, 1)
    return im, 72


def n_noticeboard():
    """A notice board: a pale board in its frame, typed sheets and a card or two pinned on it (no words to read)."""
    im = spr(112, 72)
    board(im, 1, 1, 109, 69, ground=(196, 176, 132), seed=2751)
    rnd = random.Random(2752)
    for x1, y1, x2, y2 in ((8, 8, 38, 46), (42, 6, 70, 40), (74, 10, 102, 50), (44, 44, 72, 64), (12, 50, 34, 64)):
        paper(im, x1, y1, x2, y2, seed=x1 * 7 + y1)
        for y in range(y1 + 6, y2 - 3, 3):
            im.rect(x1 + 3, y, x1 + 3 + rnd.randrange(8, x2 - x1 - 5), y + 1, (120, 112, 96))
    im.rect(44, 46, 72, 51, RED)
    return im, 88


def n_firepoint():
    """A fire point: a red board FIRE POINT, two red buckets on hooks under it and an extinguisher."""
    im = spr(72, 104)
    im.rect(2, 2, 70, 24, RED)
    im.frame(2, 2, 70, 24, shade(RED, 0.6), 1)
    words(im, "FIRE", 36, 5, PALE, 2)
    words(im, "POINT", 36, 16, PALE, 1)
    im.rect(4, 28, 68, 31, KHAKI_D)                             # the rail
    for x0 in (8, 30):                                          # buckets
        im.rect(x0 + 6, 31, x0 + 8, 36, (60, 60, 56))
        for y in range(36, 56):
            k = (y - 36) // 6
            im.rect(x0 + 1 + k, y, x0 + 15 - k, y + 1, shade(RED, 1.05 - 0.02 * (y - 36)))
        im.rect(x0, 36, x0 + 16, 38, shade(RED, 0.7))
    for y in range(40, 102):                                    # the extinguisher, standing
        im.rect(54, y, 66, y + 1, shade(RED, 0.75 + 0.35 * math.sin(math.pi * (y - 40) / 62)))
    im.rect(56, 34, 62, 40, (50, 50, 46))
    im.rect(62, 36, 68, 38, (50, 50, 46))
    im.rect(55, 60, 65, 72, PALE)
    return im, 0


def n_pump():
    """A pump set on its bed: the Institute's green enamel motor, the pump's round case, flanged pipes up, a gauge."""
    im = spr(88, 80)
    c = GREEN
    im.rect(0, 68, 88, 80, (54, 50, 44))                        # the bed
    im.rect(0, 68, 88, 70, shade((54, 50, 44), 1.4))
    for x in range(4, 44):                                      # the motor
        f = 0.65 + 0.5 * math.sin(math.pi * (x - 4 + 0.5) / 40)
        im.rect(x, 36, x + 1, 68, shade(c, f))
    for x in range(8, 44, 5):
        im.rect(x, 36, x + 1, 68, shade(c, 0.6))
    im.rect(20, 52, 34, 60, PALE)
    stencil(im, "M1", 21, 54, RED, seed=2761)
    im.rect(44, 48, 52, 56, (40, 40, 38))                       # the coupling
    im.disc(66, 52, 15, shade(c, 0.85))                         # the pump's case
    im.disc(66, 52, 12, c)
    im.disc(66, 52, 4, shade(c, 0.55))
    for y in range(0, 40):                                      # the pipe up, a flange on it
        im.rect(62, y, 70, y + 1, shade((110, 70, 44), 0.8 + 0.4 * math.sin(math.pi * (y % 40) / 40)))
    im.rect(59, 16, 73, 20, (80, 54, 36))
    im.disc(76, 28, 6, (50, 50, 46))
    im.disc(76, 28, 4.5, (206, 198, 168))
    im.set(76, 25, RED)
    im.set(76, 26, RED)
    GI.drips(im, random.Random(2762), 3, GI.RUST, 40, 24)
    grain(im, 0, 0, 88, 80, 2, 2763)
    return im, 0


def n_pipes():
    """Pipes along a wall: two runs, flanged, a valve on each, a red band and a stencilled arrow, rust at the joints."""
    im = spr(128, 56)
    for y0, c in ((6, (110, 70, 44)), (30, (84, 92, 80))):
        for y in range(y0, y0 + 14):
            im.rect(0, y, 128, y + 1, shade(c, 0.7 + 0.5 * math.sin(math.pi * (y - y0 + 0.5) / 14)))
        for x in (0, 62, 124):
            im.rect(x, y0 - 2, x + 4, y0 + 16, shade(c, 0.7))
        im.rect(40, y0, 46, y0 + 14, RED)
        im.disc(92, y0 + 7, 9, (170, 40, 34) if y0 == 6 else (60, 60, 56))
        im.disc(92, y0 + 7, 6, shade(c, 0.5))
        im.rect(90, y0 + 7, 94, y0 + 22 if y0 == 6 else y0 + 14, (40, 40, 38))
    for k in range(5):                                          # brackets to the wall
        im.rect(14 + 26 * k, 20, 17 + 26 * k, 30, (40, 40, 38))
    stencil(im, "FLOW", 14, 10, PALE, seed=2771)
    GI.drips(im, random.Random(2772), 4, GI.RUST, 20, 30)
    return im, 120


def n_trolley():
    """A trolley of box files: khaki steel, two shelves, castors."""
    im = spr(56, 48)
    rnd = random.Random(2781)
    for y in (6, 24):
        x = 4
        while x < 50:
            bw = rnd.randrange(5, 9)
            col = shade(rnd.choice(((128, 96, 64), (150, 128, 90), (96, 104, 84), (112, 78, 54))), rnd.uniform(0.85, 1.05))
            im.rect(x, y, x + bw, y + 15, col)
            im.rect(x + 1, y + 3, x + bw - 1, y + 6, PALE)
            x += bw + 1
    for y in (21, 39):
        im.rect(1, y, 55, y + 3, KHAKI)
        im.rect(1, y, 55, y + 1, KHAKI_L)
    legs(im, (2, 52), 0, 44)
    im.rect(0, 0, 56, 2, KHAKI)
    for x in (3, 49):
        im.disc(x + 2, 45, 2.5, (36, 36, 34))
    return im, 0


def n_ladder():
    """A library ladder on castors: two khaki rails, wooden rungs, a handrail; it stands against the stacks."""
    im = spr(44, 160)
    for x in (4, 34):
        im.rect(x, 4, x + 4, 156, KHAKI)
        im.rect(x, 4, x + 1, 156, KHAKI_L)
    for y in range(20, 156, 22):
        im.rect(8, y, 34, y + 4, WOOD)
        im.rect(8, y + 3, 34, y + 4, WOOD_D)
    im.rect(2, 0, 42, 4, KHAKI_D)                               # the top
    for x in (6, 36):
        im.disc(x, 157, 3, (36, 36, 34))
    stencil(im, "3", 16, 128, RED, seed=2791)
    return im, 0


def n_cardcab():
    """A card index cabinet: khaki steel, four rows of small drawers with pale labels and brass pulls, on legs."""
    im = spr(48, 64)
    khaki_box(im, 1, 2, 46, 50, seed=2801)
    for y in range(6, 48, 10):
        for x in (4, 25):
            im.frame(x, y, x + 19, y + 9, KHAKI_D, 1)
            im.rect(x + 5, y + 2, x + 14, y + 5, PALE)
            im.rect(x + 8, y + 6, x + 11, y + 7, BRASS)
    legs(im, (3, 43), 50, 64)
    return im, 0


def n_readtable():
    """A reading table: brown wood, a lino top, a green-shaded lamp lit, an open volume, a chair at its side."""
    im = spr(72, 56)
    top = 26
    im.rect(2, top, 70, top + 4, LINO)
    im.rect(2, top, 70, top + 1, shade(LINO, 1.35))
    im.rect(4, top + 4, 68, top + 8, WOOD)
    legs(im, (5, 64), top + 8, 56, WOOD_D, 3)
    im.rect(48, top - 14, 50, top, (60, 60, 54))                # the lamp
    im.rect(42, top - 19, 56, top - 13, (52, 92, 62))
    im.rect(42, top - 14, 56, top - 13, (255, 236, 170))
    for y in range(top, top + 18):                              # its light on the top
        for x in range(40, 58):
            if im.px[y * im.w + x][3]:
                blend(im, x, y, (255, 236, 170), 0.18)
    im.rect(10, top - 3, 36, top, (238, 234, 222))
    im.rect(22, top - 3, 24, top, (150, 130, 110))
    return im, 0


def n_instrument():
    """The trials' instrument on its stand: a brass-cornered black box with a dial and two terminals, on a khaki
    tripod. The two booths have one each, alike as twins (M5); the hall's stands have the same."""
    im = spr(40, 96)
    for x0, x1 in ((20, 4), (20, 36), (20, 20)):                # the tripod's legs
        for k in range(48):
            x = round(x0 + (x1 - x0) * k / 47)
            im.rect(x, 48 + k, x + 2, 49 + k, KHAKI_D if x1 != 20 else KHAKI)
    im.rect(18, 40, 22, 52, KHAKI)                              # its head
    im.rect(4, 8, 36, 40, (34, 32, 30))                         # the box
    im.frame(4, 8, 36, 40, (60, 56, 50), 1)
    for cx, cy in ((4, 8), (34, 8), (4, 38), (34, 38)):
        im.rect(cx, cy, cx + 2, cy + 2, BRASS)
    im.rect(8, 12, 32, 30, (230, 224, 200))                     # the meter: a window, an arc scale, its needle
    im.frame(8, 12, 32, 30, BRASS_D, 1)
    for k in range(9):
        a = math.pi * (1.15 + 0.7 * k / 8)
        im.set(int(20 + 12 * math.cos(a)), int(30 + 12 * math.sin(a)), INK)
        im.set(int(20 + 11 * math.cos(a)), int(30 + 11 * math.sin(a)), INK)
    for d in range(12):
        im.set(int(20 + d * math.cos(math.pi * 1.62)), int(29 + d * math.sin(math.pi * 1.62)), RED)
    for x in (10, 30):                                          # the terminals
        im.rect(x - 2, 2, x + 2, 8, (150, 40, 30) if x == 10 else (30, 30, 30))
        im.rect(x - 1, 0, x + 1, 2, BRASS_L)
    im.rect(10, 34, 30, 38, PALE)
    return im, 0


def n_blackboard():
    """A blackboard on the wall: chalk sums and a curve against a scale, half rubbed out (no frames, no doors)."""
    im = spr(128, 84)
    im.rect(1, 1, 127, 83, SHADOW)
    im.rect(0, 0, 126, 82, WOOD)
    im.rect(4, 4, 122, 74, (38, 60, 50))
    im.rect(0, 74, 126, 80, WOOD_D)                             # its ledge, chalk on it
    im.rect(20, 72, 28, 74, (230, 230, 220))
    chalk = (226, 226, 214)
    for x in range(14, 64):                                     # a curve on axes
        y = int(58 - 34 * (1 - math.exp(-(x - 14) / 14)))
        im.set(x, y, chalk)
    im.rect(12, 20, 13, 62, chalk)
    im.rect(12, 61, 66, 62, chalk)
    for x in range(16, 64, 8):
        im.set(x, 63, chalk)
    rnd = random.Random(2811)
    for y in (16, 28, 40, 52):                                  # the working, a sum to each line
        x = 74
        while x < 116:
            k = rnd.randrange(3, 7)
            im.rect(x, y, x + k, y + 1, shade(chalk, rnd.uniform(0.6, 1)))
            x += k + rnd.randrange(2, 4)
    text(im, "LOAD", 76, 8, chalk, 1)
    blot(im, 96, 46, 14, (120, 130, 122), 0.35)
    return im, 72


def n_case():
    """A glass display case on khaki legs: a brass sextant, a lens on a stand, minerals on a card, labels."""
    im = spr(72, 72)
    legs(im, (4, 64), 46, 72)
    im.rect(2, 44, 70, 48, KHAKI)
    im.rect(2, 44, 70, 45, KHAKI_L)
    im.rect(4, 6, 68, 44, (176, 204, 196))                      # the glass, the case's inside
    im.rect(4, 36, 68, 44, (96, 70, 50))                        # its baize floor
    im.frame(2, 4, 70, 46, (60, 58, 50), 2)
    im.disc(20, 28, 8, BRASS)                                   # a sextant
    im.disc(20, 28, 6, (176, 204, 196))
    im.rect(20, 20, 21, 36, BRASS_D)
    im.rect(34, 24, 36, 36, BRASS_D)                            # a lens on a stand
    im.disc(35, 22, 5, (210, 236, 240))
    for k, c in enumerate(((150, 120, 110), (90, 100, 110), (180, 170, 140))):     # minerals
        im.disc(48 + 7 * k, 33, 3, c)
    for x in (14, 32, 52):
        im.rect(x, 38, x + 10, 41, PALE)
    for k in range(30):                                         # the glass's sheen
        blend(im, 8 + k, 40 - k, (255, 255, 255), 0.35)
    return im, 0


def n_switchboard():
    """A telephone switchboard: a wooden cabinet, rows of jacks with their lamps, cords looped down to the plugs on
    its shelf (no switch, no lever)."""
    im = spr(112, 120)
    im.rect(2, 2, 112, 120, SHADOW)
    im.rect(0, 0, 110, 118, WOOD)
    im.frame(0, 0, 110, 118, WOOD_D, 2)
    im.rect(6, 8, 104, 62, (30, 28, 26))
    for r in range(4):
        for k in range(10):
            x, y = 11 + k * 9, 12 + r * 13
            im.disc(x, y + 6, 2, (10, 10, 10))
            im.rect(x - 1, y, x + 2, y + 2, (200, 190, 150) if (r * 10 + k) % 7 else (230, 160, 60))
    im.rect(0, 62, 110, 70, LINO)                               # its shelf
    im.rect(0, 62, 110, 63, shade(LINO, 1.35))
    rnd = random.Random(2821)
    for k in range(7):                                          # cords from the shelf up to the jacks
        x0 = 10 + k * 14
        x1, y1 = 11 + rnd.randrange(10) * 9, 18 + rnd.randrange(4) * 13
        for t in range(30):
            u = t / 29
            x = int(x0 + (x1 - x0) * u)
            y = int(66 + (y1 - 66) * u + 18 * math.sin(math.pi * u))
            im.set(x, y, (20, 20, 20))
        im.rect(x0 - 1, 64, x0 + 2, 68, (150, 40, 30))
    im.rect(8, 76, 102, 112, shade(WOOD, 0.85))
    im.frame(8, 76, 102, 112, WOOD_D, 1)
    im.rect(40, 88, 70, 96, PALE)
    stencil(im, "EXCH", 43, 90, RED, seed=2822)
    return im, 64


def n_palm():
    """A palm in a tub: a khaki-hooped wooden tub, its fronds up into the light."""
    im = spr(64, 112)
    for y in range(80, 112):                                    # the tub
        k = (y - 80) // 8
        im.rect(18 + k, y, 46 - k, y + 1, shade(WOOD, 0.8 + 0.3 * math.sin(math.pi * (y - 80) / 32)))
    for y in (84, 100):
        im.rect(17, y, 47, y + 2, KHAKI_D)
    im.rect(16, 78, 48, 82, WOOD_D)
    im.rect(30, 40, 34, 80, (96, 80, 56))                       # the stem
    for y in range(44, 80, 5):
        im.rect(29, y, 35, y + 1, (70, 58, 40))
    rnd = random.Random(2831)
    for k in range(9):                                          # the fronds
        a = -math.pi / 2 + (k - 4) * 0.36 + rnd.uniform(-0.08, 0.08)
        ln = rnd.randrange(26, 34)
        for t in range(ln):
            u = t / ln
            x = 32 + math.cos(a) * t
            y = 40 + math.sin(a) * t + 14 * u * u
            g = shade((70, 120, 60), 0.75 + 0.4 * (1 - u))
            im.set(int(x), int(y), g)
            if 3 < t < ln - 2:
                for s in (-1, 1):
                    for j in range(1, int(6 * (1 - u)) + 2):
                        im.set(int(x + s * math.sin(a) * j * 0.8), int(y - s * math.cos(a) * j * 0.8 + j * 0.6),
                               shade(g, 0.9 + 0.1 * s))
    return im, 0


def n_coal():
    """A coal heap in a corner, a shovel in it."""
    im = spr(112, 44)
    rnd = random.Random(2841)
    for x in range(112):
        h = int(40 * math.sin(math.pi * (x + 0.5) / 112) ** 0.8)
        for y in range(44 - h, 44):
            im.set(x, y, shade((34, 32, 32), rnd.uniform(0.7, 1.4)))
    for _ in range(60):
        x, y = rnd.randrange(8, 104), rnd.randrange(10, 42)
        if im.px[y * im.w + x][3]:
            im.set(x, y, (90, 90, 96))
    for t in range(30):                                         # the shovel
        im.set(70 + t, 8 + t, (96, 80, 56))
        im.set(71 + t, 8 + t, (70, 58, 40))
    im.rect(96, 34, 106, 42, (80, 80, 84))
    return im, 0


def n_workbench():
    """A workbench: a thick wooden top on khaki legs, a vice at one end, tools on it, a box of parts under it."""
    im = spr(112, 64)
    im.rect(0, 24, 112, 32, WOOD)
    im.rect(0, 24, 112, 25, shade(WOOD, 1.3))
    im.rect(0, 31, 112, 32, WOOD_D)
    legs(im, (4, 104), 32, 64, KHAKI_D, 4)
    im.rect(4, 52, 108, 55, KHAKI_D)
    im.rect(84, 12, 104, 24, (60, 62, 60))                      # the vice
    im.rect(80, 14, 108, 17, (90, 92, 88))
    im.rect(104, 15, 110, 16, (40, 40, 38))
    im.rect(14, 18, 40, 24, (110, 70, 44))                      # a box of tools
    im.rect(20, 14, 34, 18, (150, 150, 140))
    for x, w in ((48, 18), (70, 8)):                            # a hammer, a file
        im.rect(x, 21, x + w, 23, (96, 80, 56))
    im.rect(48, 18, 52, 24, (70, 70, 66))
    im.rect(30, 40, 70, 52, (128, 96, 64))                      # parts under it
    stencil(im, "B7", 42, 43, RED, seed=2851)
    return im, 0


def n_coatstand():
    """A coat stand: a khaki steel pole, its hooks, a grey coat and a hat on them, a round foot."""
    im = spr(32, 104)
    im.rect(15, 8, 18, 98, KHAKI)
    im.rect(15, 8, 16, 98, KHAKI_L)
    for x in (6, 24):
        im.rect(x, 10, x + 3, 14, KHAKI_D)
    im.rect(4, 96, 29, 100, KHAKI_D)
    im.rect(8, 100, 25, 104, (40, 40, 36))
    im.rect(18, 14, 28, 60, (88, 90, 92))                       # a coat
    im.rect(18, 14, 28, 17, (66, 68, 70))
    im.rect(4, 4, 13, 12, (96, 76, 52))                         # a hat
    im.rect(2, 11, 15, 13, (80, 62, 42))
    return im, 0


def n_bay_number(n):
    """A bay's number over it, stencilled in red on the wall."""
    s = str(n)
    im = spr(len(s) * 24 + 4, 26)
    stencil(im, s, 2, 2, RED, 4, seed=2860 + n, wear=0.1)
    return im, 0


def n_letter(ch):
    """M5: a large stencilled letter over a booth (A, B)."""
    im = spr(70, 70)
    stencil(im, ch, 5, 5, RED, 12, seed=2870 + ord(ch), wear=0.08)
    return im, 0


def n_booth_plate(ch):
    """M5: the booth's own plate inside, BOOTH A or BOOTH B, on a pale board."""
    im = spr(98, 26)
    board(im, 1, 1, 97, 25, seed=2880 + ord(ch))
    words(im, f"BOOTH {ch}", 49, 8, RED, 2)
    return im, 0


def n_sealed():
    """M4: boards nailed across a bay's mouth (its 72 high opening), and a notice on them SEALED BY ORDER."""
    w, h = 128, 76
    im = spr(w, h)
    rnd = random.Random(2891)
    for k, (y, tilt) in enumerate(((4, 3), (22, -2), (40, 4), (58, -3))):
        c = shade(WOOD, rnd.uniform(0.85, 1.1))
        for x in range(w):
            yy = y + round(tilt * (x - w / 2) / (w / 2))
            im.rect(x, yy, x + 1, yy + 12, shade(c, 1 + 0.06 * math.sin(x * 0.3 + k)))
            im.set(x, yy, shade(c, 1.3))
            im.set(x, yy + 11, shade(c, 0.55))
        for x in (6, w - 8):
            im.set(x, y + 5, (50, 50, 46))
    board(im, 30, 18, 98, 58, seed=2892)
    words(im, "SEALED", 64, 24, RED, 2)
    words(im, "BY ORDER", 64, 41, INK, 1)
    words(im, "NO ENTRY", 64, 49, INK, 1)
    return im, 0


def n_brass_plate():
    """M6: a museum's brass plate beside the columns: FOUR COLUMNS. / FOUND ON THE SITE. engraved in black."""
    im = spr(124, 34)
    im.rect(1, 1, 124, 34, SHADOW)
    im.rect(0, 0, 122, 32, BRASS)
    for y in range(0, 32):
        for x in range(0, 122):
            im.set(x, y, shade(BRASS, 0.92 + 0.12 * math.sin(x * 0.07 + y * 0.5) * 0.5 + (0.1 if y < 3 else 0)))
    im.frame(0, 0, 122, 32, BRASS_D, 1)
    im.frame(2, 2, 120, 30, BRASS_L, 1)
    for x, y in ((5, 5), (116, 5), (5, 26), (116, 26)):
        im.set(x, y, BRASS_D)
    words(im, "FOUR COLUMNS.", 61, 8, (36, 26, 14), 1)
    words(im, "FOUND ON THE SITE.", 61, 19, (36, 26, 14), 1)
    return im, 0


def n_plate(s, w=None, sc=1):
    """A small stencilled plate: s on a pale board (what a room is: RECORDS, BOILER 1 ...)."""
    w = w or len(s) * 6 * sc + 14
    im = spr(w, 5 * sc + 12)
    board(im, 1, 1, w - 1, 5 * sc + 11, seed=sum(map(ord, s)), screws=False)
    words(im, s, w // 2, 6, RED, sc)
    return im, 0


# === MAP27, The Chasm's door: the Institute's tests of it (AJAR_DOORTEST27, eve27.py doortests; PLAN.md, "MAP27: the
# door's tests, the board (built 2026-12-06)") ==================================================================
# The same dial as the ten-year door's own (gfx_clockdoor.leaf3: a brass bezel, a cream face, dark hour ticks), at
# every size: the clocks on the test table, the clocks drawn on the log page, the left gauge on The Chasm's door, the
# clock symbols over it and on the time ruler. One time on every clock of the tests: TEST_TIME.
TEST_TIME = (3, 40)                     # twenty to four: both clocks on the table, both on the page
WALNUT = (104, 64, 38)
STRAP = (92, 58, 34)
TAG = (204, 180, 128)                   # a luggage label's buff card
CORD = (236, 232, 214)                  # the surveyor's line: white cord
LINE_LEN = 100                          # the line on the floor, from the reel's foot to the coil at the door (eve27.py)


def figures(im, s, cx, y, c, sc=1):
    """Figures (gfx.digit's 3 by 5) centred at cx, set close (a gap of one dot), its top at y."""
    w = len(s) * 4 * sc - sc
    for k, ch in enumerate(s):
        digit(im, ch, round(cx - w / 2) + k * 4 * sc, y, c, sc)


def dial(im, cx, cy, r, hm=TEST_TIME, rim=True, ink=INK):
    """A clock dial of the ten-year door's family: brass bezel, cream face, hour ticks (heavy at the quarters), two
    hands at hm (hours, minutes), a brass boss."""
    if rim:
        CD.ring(im, cx, cy, r * 0.86, r, CD.BRASS3, 0.3)
    rf = r * 0.86 if rim else r
    CD.face(im, cx, cy, rf, CD.DIAL3, 0.84, int(cx * 7 + cy))
    if r >= 9:
        CD.ticks(im, cx, cy, rf - 0.6, (max(2, round(r / 6)), 1), (max(3, round(r / 4)), 2 if r >= 14 else 1), ink)
    else:
        for k in range(0, 12, 3):
            x, y = CD.polar(cx, cy, rf - 1.2, k * 30)
            im.set(int(round(x)), int(round(y)), ink)
    h, m = hm
    for deg, ln, w in (((h % 12 + m / 60) * 30, rf * 0.5, 2 if r >= 7 else 1), (m * 6, rf * 0.82, 1)):
        x1, y1 = CD.polar(cx, cy, ln, deg)
        CD.line(im, cx, cy, x1, y1, ink, w)
    im.disc(cx, cy, max(0.6, r / 9), shade(CD.BRASS3, 0.9))


def bracket_clock(im, x0, y1, w=22, h=26, strap=False):
    """A bracket clock standing on a surface at row y1 (its foot), x0 its left: a walnut case with an arched top, a
    brass carrying handle over it, the dial in front. strap: a leather carrying strap through the handle and a luggage
    label tied to it (a buff card, its reinforced hole, its string; nothing written on it)."""
    top = y1 - h
    cx = x0 + w / 2 - 0.5
    for y in range(top, y1):
        for x in range(x0, x0 + w):
            if y < top + 6 and math.hypot(x - cx, (y - (top + 6)) * 1.6) > w / 2:
                continue                                        # the arched top
            f = 1.08 - 0.25 * (y - top) / h - (0.18 if x in (x0, x0 + w - 1) else 0)
            im.set(x, y, shade(WALNUT, f))
    im.rect(x0 - 1, y1 - 3, x0 + w + 1, y1, shade(WALNUT, 0.6))   # its plinth
    im.rect(x0 + 2, y1 - 1, x0 + 5, y1, BRASS_D)                   # brass feet
    im.rect(x0 + w - 5, y1 - 1, x0 + w - 2, y1, BRASS_D)
    hx0, hx1 = round(cx - 6), round(cx + 6)                         # the handle
    im.rect(hx0, top - 4, hx1 + 1, top - 2, BRASS)
    im.rect(hx0, top - 4, hx1 + 1, top - 3, BRASS_L)
    im.rect(hx0, top - 2, hx0 + 2, top + 1, BRASS_D)
    im.rect(hx1 - 1, top - 2, hx1 + 1, top + 1, BRASS_D)
    dial(im, cx, top + 11, w / 2 - 1.5)
    if strap:
        for k, x in enumerate(range(hx0 + 2, hx1 - 1)):             # the strap's loop through the handle, its ends
            im.set(x, top - 5, STRAP)                               # hanging down the case's sides
        for y in range(top - 5, y1 - 6):
            im.set(x0 - 2, y, shade(STRAP, 1.1))
            im.set(x0 - 1, y, STRAP)
            im.set(x0 + w, y, STRAP)
            im.set(x0 + w + 1, y, shade(STRAP, 0.8))
        im.rect(x0 - 2, y1 - 7, x0, y1 - 5, BRASS)                  # its buckles
        im.rect(x0 + w, y1 - 7, x0 + w + 2, y1 - 5, BRASS)
        sx, sy = hx1 + 1, top - 3                                   # the label's string from the handle's end
        lx, ly = x0 + w + 4, top + 6
        CD.line(im, sx, sy, lx + 3, ly, (200, 196, 180), 1)
        for y in range(ly, ly + 14):                                # the label, hanging a little askew
            off = (y - ly) // 5
            for x in range(lx + off, lx + off + 8):
                if y == ly and x in (lx + off, lx + off + 7):
                    continue                                        # its clipped corners
                im.set(x, y, shade(TAG, 1.05 - 0.02 * (y - ly)))
            im.set(lx + off + 8, y, shade(TAG, 0.62))
        im.disc(lx + 3.5, ly + 2.5, 1.6, shade(TAG, 0.78))           # the reinforced hole
        im.set(lx + 3, ly + 2, (200, 196, 180))


# --- the door's tests' two tables as bodies (as the store's workbench: a flat top, an upright front, back and two
# ends, what stands on it free; their solid part unseen blocks; eve27.py dt_table) -----------------------------------
ST_W, ST_D, ST_H = 48, 28, 30           # A's table (the station's, in the cave or the study): along the wall, deep, high
FT_W, FT_D, FT_H = 132, 32, 30          # D's finds' trestle table
FT_STEP = 26                            # its finds (and their cards) 26 apart along it, 1 to 5 from its left end


def as_laid(im):
    """A top drawn as seen from the front (its last row the front edge), turned as a flat sprite lays it: in the
    game a flat sprite's picture lies with its first row toward the front (the views of 2026-12-06: the cards showed at
    the back, their figures upside down), so the rows go in the other order."""
    w, h = im.w, im.h
    im.px = [im.px[(h - 1 - y) * w + x] for y in range(h) for x in range(w)]
    return im


def n_st_top():
    """A's table's top, lying flat (ST_W by ST_D; drawn as seen from the front: as_laid): green lino in a khaki
    edging, a pencil."""
    w, d = ST_W, ST_D
    im = spr(w, d)
    im.rect(0, 0, w, d, KHAKI_D)
    im.rect(1, 1, w - 1, d - 1, LINO)
    grain(im, 1, 1, w - 1, d - 1, 2, 3012)
    im.rect(30, 22, 42, 23, (60, 110, 60))                     # a pencil, toward the front
    im.set(42, 22, (220, 190, 150))
    return as_laid(im), 0


def n_st_front():
    """A's table's front, upright at the top's front edge (ST_W by ST_H): the lino's edge, an apron, khaki legs to the
    floor at its corners, a stretcher low between them; clear between the legs."""
    w, h = ST_W, ST_H
    im = spr(w, h)
    im.rect(0, 0, w, 3, shade(LINO, 0.9))
    im.rect(0, 0, w, 1, shade(LINO, 1.3))
    im.rect(0, 2, w, 3, shade(LINO, 0.55))
    im.rect(2, 3, w - 2, 7, shade(WOOD, 0.9))                   # its apron
    im.rect(2, 6, w - 2, 7, shade(WOOD, 0.6))
    legs(im, (2, w - 5), 3, h, KHAKI_D, 3)
    im.rect(4, h - 7, w - 4, h - 5, KHAKI_D)                    # the stretcher
    return im, 0


def n_st_back():
    """A's table's back legs and stretcher (ST_W by ST_H), at the wall."""
    w, h = ST_W, ST_H
    im = spr(w, h)
    im.rect(2, 3, w - 2, 6, shade(WOOD, 0.62))
    legs(im, (2, w - 5), 3, h, shade(KHAKI_D, 0.8), 3)
    im.rect(4, h - 7, w - 4, h - 5, shade(KHAKI_D, 0.8))
    return im, 0


def n_st_end():
    """A's table's end (ST_D by ST_H): the lino's edge, the end apron, a leg at each corner, the stretcher."""
    w, h = ST_D, ST_H
    im = spr(w, h)
    im.rect(0, 0, w, 3, shade(LINO, 0.85))
    im.rect(0, 0, w, 1, shade(LINO, 1.25))
    im.rect(2, 3, w - 2, 7, shade(WOOD, 0.8))
    legs(im, (2, w - 5), 3, h, KHAKI_D, 3)
    im.rect(4, h - 7, w - 4, h - 5, KHAKI_D)
    return im, 0


def n_clock(strap=False):
    """A: one of the two identical bracket clocks at TEST_TIME, standing on the table (a free thing); strap: the one
    with the carrying strap and the luggage label. Drawn larger than life (about twice: 22 wide), to be read."""
    w, h = 36, 31
    im = spr(w, h)
    bracket_clock(im, 4, h, 22, 26, strap=strap)
    return im, 0


def n_ft_top():
    """D's trestle table's top, lying flat (FT_W by FT_D; drawn as seen from the front: as_laid): three boards along
    it, and before each find's place, by the front edge, its white card lying flat with its figure 1 to 5 (read from the front)."""
    w, d = FT_W, FT_D
    im = spr(w, d)
    rnd = random.Random(3130)
    pl = [0, 11, 22, d]
    for k in range(3):
        im.rect(0, pl[k], w, pl[k + 1], shade(WOOD, (1.16, 1.06, 1.2)[k]))
        im.rect(0, pl[k + 1] - 1, w, pl[k + 1], shade(WOOD, 0.68))
    grain(im, 0, 0, w, d, 5, 3131)
    for _ in range(3):
        blot(im, rnd.randrange(8, w - 8), rnd.randrange(4, d - 4), rnd.randrange(3, 6), (70, 52, 34), 0.25)
    for i in range(5):
        cx = w / 2 + (i - 2) * FT_STEP
        x0, y0 = round(cx - 8), d - 16                     # (16 by 14, the figure twice as large: the eye sees the
        im.rect(x0 + 1, y0 + 1, x0 + 17, y0 + 15, shade(WOOD, 0.62))   # top at a low slant) its shadow
        im.rect(x0, y0, x0 + 16, y0 + 14, CARD)
        im.rect(x0, y0 + 13, x0 + 16, y0 + 14, shade(CARD, 0.8))
        figures(im, str(i + 1), x0 + 8, y0 + 2, INK, 2)
    return as_laid(im), 0


def _trestle_board_edge(im, w):
    im.rect(0, 0, w, 4, shade(WOOD, 1.12))
    im.rect(0, 0, w, 1, shade(WOOD, 1.35))
    im.rect(0, 3, w, 4, WOOD_D)


def n_ft_front():
    """D's trestle table's front (FT_W by FT_H): the board's thick edge, and under it near each end a trestle: its
    beam under the board, its near leg to the floor and the far one splayed out behind it; clear between them."""
    w, h = FT_W, FT_H
    im = spr(w, h)
    _trestle_board_edge(im, w)
    for x0 in (10, w - 26):                                     # the trestles, 16 wide each
        im.rect(x0 - 2, 4, x0 + 18, 7, shade(WOOD, 0.75))       # its beam
        for k in range(h - 7):                                  # two legs splayed outward, seen from the front
            y = 7 + k
            xl = x0 + 4 - k * 5 // (h - 7)
            xr = x0 + 11 + k * 5 // (h - 7)
            im.rect(xl, y, xl + 3, y + 1, shade(WOOD, 0.88))
            im.set(xl, y, shade(WOOD, 1.05))
            im.rect(xr, y, xr + 3, y + 1, shade(WOOD, 0.72))
        im.rect(x0 + 2, h - 10, x0 + 15, h - 8, shade(WOOD, 0.7))   # its brace
    grain(im, 0, 0, w, h, 3, 3132)
    return im, 0


def n_ft_back():
    """D's trestle table's back (FT_W by FT_H), at the wall: the trestles' far legs in the board's shade."""
    w, h = FT_W, FT_H
    im = spr(w, h)
    im.rect(0, 0, w, 4, shade(WOOD, 0.7))
    for x0 in (10, w - 26):
        for k in range(h - 4):
            y = 4 + k
            im.rect(x0 + 3 - k * 4 // (h - 4), y, x0 + 6 - k * 4 // (h - 4), y + 1, shade(WOOD, 0.6))
            im.rect(x0 + 11 + k * 4 // (h - 4), y, x0 + 14 + k * 4 // (h - 4), y + 1, shade(WOOD, 0.6))
    return im, 0


def n_ft_end():
    """D's trestle table's end (FT_D by FT_H): the board's end grain on top, and the trestle's A: two legs from under
    the board's middle splayed to the floor, a crossbar between them."""
    w, h = FT_D, FT_H
    im = spr(w, h)
    im.rect(0, 0, w, 4, shade(WOOD, 0.98))
    im.rect(0, 0, w, 1, shade(WOOD, 1.25))
    for x in range(1, w, 6):
        im.rect(x, 1, x + 1, 4, shade(WOOD, 0.62))
    im.rect(4, 4, w - 4, 7, shade(WOOD, 0.75))                  # the beam's end
    for k in range(h - 7):
        y = 7 + k
        xl = 10 - k * 9 // (h - 7)
        xr = w - 13 + k * 9 // (h - 7)
        im.rect(xl, y, xl + 3, y + 1, shade(WOOD, 0.9))
        im.set(xl, y, shade(WOOD, 1.1))
        im.rect(xr, y, xr + 3, y + 1, shade(WOOD, 0.74))
    im.rect(6, h - 11, w - 6, h - 9, shade(WOOD, 0.7))          # the crossbar
    grain(im, 0, 0, w, h, 3, 3133)
    return im, 0


def n_reel():
    """A: a surveyor's line reel on its stand (a khaki tripod), most of its line paid out: the drum nearly bare, a
    thin wrap of white cord left on it, the crank; the line runs off the drum's foot down to the floor at the stand's
    middle (where the line on the floor begins)."""
    w, h = 40, 56
    im = spr(w, h)
    for x0, x1 in ((20, 3), (20, 37), (20, 20)):                # the tripod
        for k in range(30):
            x = round(x0 + (x1 - x0) * k / 29)
            im.rect(x, 26 + k, x + 2, 27 + k, KHAKI_D if x1 != 20 else KHAKI)
    im.rect(17, 22, 24, 28, KHAKI)                              # its head, the fork
    im.rect(10, 6, 12, 26, KHAKI_D)
    im.rect(28, 6, 30, 26, KHAKI_D)
    im.disc(20, 14, 10, shade(STEEL, 0.75))                     # the drum's flange, seen face on
    im.disc(20, 14, 9, shade(STEEL, 0.95))
    for r in (7.5, 6.5):                                        # what is left of the line on it: a thin wrap
        for k in range(48):
            a = 2 * math.pi * k / 48
            im.set(round(20 + r * math.cos(a)), round(14 + r * math.sin(a)), CORD)
    im.disc(20, 14, 5.6, shade(STEEL, 0.6))                     # the bare hub
    im.disc(20, 14, 2, BRASS)
    CD.line(im, 20, 14, 31, 8, BRASS_D, 2)                      # the crank and its knob
    im.disc(32, 7, 2, (60, 40, 30))
    for y in range(21, h):                                      # the line off the drum's foot, down to the floor
        x = 20 + round(3 * math.sin((y - 21) / 9))
        im.set(x, y, CORD)
        im.set(x + 1, y, shade(CORD, 0.8))
    return im, 0


def _cord(im, x1, y1, x2, y2, w=3, seed=0):
    """A white cord on the floor from (x1, y1) to (x2, y2), w wide, gently wandering, a red tag every 12."""
    rnd = random.Random(seed)
    n = max(1, int(math.hypot(x2 - x1, y2 - y1)))
    ph = rnd.uniform(0, 6)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    for k in range(n + 1):
        off = 1.2 * math.sin(k / 9 + ph)
        x, y = x1 + ux * k - uy * off, y1 + uy * k + ux * off
        for d in range(w):
            c = shade(CORD, 1.0 if d < w - 1 else 0.72)
            if k % 12 in (5, 6, 7):
                c = RED if d < w - 1 else shade(RED, 0.7)       # the line's marks
            im.set(round(x - uy * (d - w / 2)), round(y + ux * (d - w / 2)), c)


def n_line():
    """A: the paid-out line lying on the floor (a flat sprite, laid along its angle: eve27.zs AjarEve27Flat), LINE_LEN
    long, from the reel's foot to the coil at the door."""
    im = spr(LINE_LEN, 8)
    _cord(im, 0, 4, LINE_LEN - 1, 4, 3, 3021)
    return im, 0


def n_coil():
    """A: the line's end at the door's foot, lying coiled (a flat sprite): loose loops of the white cord, its end
    with a brass ring."""
    im = spr(30, 26)
    rnd = random.Random(3031)
    for k in range(4):
        cx, cy = 15 + rnd.uniform(-2, 2), 13 + rnd.uniform(-1.5, 1.5)
        rx, ry = 10 - k * 1.2 + rnd.uniform(-1, 1), 8 - k * 0.8
        for t in range(140):
            a = 2 * math.pi * t / 140
            x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
            im.set(round(x), round(y), CORD)
            im.set(round(x), round(y + 1), shade(CORD, 0.7))
    for t in range(10):                                         # the end, out of the coil, a brass ring on it
        im.set(24 + t // 2, 13 + t, CORD)
    im.disc(29, 23, 2, BRASS)
    _cord(im, 0, 13, 6, 13, 3, 3032)                            # where the line comes in
    return im, 0


def n_log_page():
    """A: the log page pinned up over the table (a wall thing, 40 by 52): a ruled sheet, a heading bar, lines of
    handwriting too small to read, and two small clock faces drawn on it showing the same time (TEST_TIME), side by
    side with a stroke between. No word can be read on it (the words are USE's: eve27.zs AjarEve27Log)."""
    w, h = 40, 52
    im = spr(w + 1, h + 1)
    paper(im, 0, 0, w, h, c=(222, 214, 186), seed=3041)
    im.rect(4, 5, w - 4, 9, shade(RED, 0.85))                   # the heading bar
    rnd = random.Random(3042)
    for x in range(6, w - 8, 3):                                # a scrawl on it, too small to read
        im.set(x, 7, shade(PALE, 1.0 + 0.05 * rnd.random()))
    for y in range(12, h - 3, 4):                               # the ruled lines, faint blue
        im.rect(3, y, w - 3, y + 1, (168, 176, 196))
    im.rect(8, 11, 9, h - 3, (196, 120, 120))                   # the margin
    hand = (52, 56, 80)
    for y in range(11, h - 4, 4):
        if 22 <= y <= 34:
            continue                                            # (the drawing's rows)
        x = 10
        end = rnd.randrange(w - 12, w - 4)
        while x < end:
            k = rnd.randrange(2, 6)
            for i in range(k):
                im.set(x + i, y - (1 if (x + i) % 3 == 0 else 0), hand)
            x += k + rnd.randrange(1, 3)
    dial(im, 15, 28, 5.6, ink=INK)                              # the two clocks drawn, alike
    dial(im, 30, 28, 5.6, ink=INK)
    im.rect(21, 27, 24, 28, hand)                               # an equals stroke between them
    im.rect(21, 29, 24, 30, hand)
    return im, 0


def n_ruler():
    """C: the time ruler (a wall thing, 140 by 74): a pale board in its frame (140 by 52), a ruler of years across it,
    0 at its left and 10 at its right (figures only), the same small outline of this house standing on each mark, the
    ten-year door's clock (its dial in little) on the way between them with an arrow from 0 to 10. Above the ruler,
    off it, pinned to the wall over the board's top edge, a small black card in Doom's automap's hand (red lines on
    black, a jagged cave) with one red thread down to each house: the same card reached from both."""
    W, H = 140, 74
    im = spr(W + 1, H + 1)
    by = 22                                                     # the board's top
    board(im, 0, by, W, H, seed=3051)
    ly = 58                                                     # the ruler's line
    x0, x10 = 18, W - 18
    im.rect(x0 - 4, ly, x10 + 5, ly + 2, INK)
    for k in range(11):
        x = round(x0 + (x10 - x0) * k / 10)
        ln = 5 if k in (0, 5, 10) else 3
        im.rect(x, ly + 2, x + 1, ly + 2 + ln, INK)
    figures(im, "0", x0 + 0.5, ly + 4, INK, 2)
    figures(im, "10", x10 + 0.5, ly + 4, INK, 2)
    for hx in (x0, x10):                                        # the house, the same twice
        house(im, hx, ly)
    cx = (x0 + x10) // 2                                        # the ten-year clock on the way between them
    ay = ly - 10
    CD.line(im, x0 + 14, ay, cx - 10, ay, INK, 1)
    CD.line(im, cx + 10, ay, x10 - 15, ay, INK, 1)
    for k in range(4):                                          # the arrow's head, at 10
        im.rect(x10 - 15 - k, ay - k, x10 - 14 - k, ay + k + 1, INK)
    dial(im, cx, ay, 8, hm=(10, 10))
    # the card: black, Doom's automap's red lines, a jagged cave; pinned over the board's top edge
    kx0, ky0, kx1, ky1 = cx - 19, 0, cx + 19, by + 5
    im.rect(kx0 + 1, ky0 + 1, kx1 + 1, ky1 + 1, SHADOW)
    im.rect(kx0, ky0, kx1, ky1, (8, 8, 8))
    cave = [(4, 18), (7, 9), (12, 11), (15, 4), (21, 7), (25, 3), (31, 8), (34, 14), (30, 20), (33, 24), (24, 24),
            (20, 21), (14, 24), (9, 22)]
    pts = [(kx0 + x, ky0 + y) for x, y in cave]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        CD.line(im, a[0], a[1], b[0], b[1], (252, 0, 0), 1)
    inner = [(13, 16), (17, 13), (22, 15), (21, 19), (16, 19)]   # a ledge in it (the automap's brown: a step)
    pts = [(kx0 + x, ky0 + y) for x, y in inner]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        CD.line(im, a[0], a[1], b[0], b[1], (188, 120, 72), 1)
    im.disc(cx, ky0 + 2, 1.5, (230, 230, 220))                  # its pin
    # the two threads, red, from the card's foot down to each house's roof, a pin at each end
    for hx, kx in ((x0, kx0 + 3), (x10, kx1 - 3)):
        CD.line(im, kx, ky1 - 1, hx, ly - 19, (200, 30, 26), 1)
        im.disc(hx, ly - 19, 1.3, (200, 30, 26))
        im.disc(kx, ky1 - 1, 1.3, (200, 30, 26))
    return im, 0


def house(im, cx, foot):
    """This house in little, standing on a ruler's mark: a long block of two storeys with a pitched roof, its windows
    and a door, in ink (the same drawing at 0 and at 10)."""
    w, hgt = 22, 12
    x1, x2 = cx - w // 2, cx + w // 2
    im.rect(x1, foot - hgt, x2 + 1, foot, (232, 226, 206))
    im.frame(x1, foot - hgt, x2 + 1, foot, INK, 1)
    for k in range(7):                                          # the roof
        im.rect(x1 + 1 + k, foot - hgt - k - 1, x2 - k, foot - hgt - k, INK if k in (0, 6) else (150, 64, 48))
        im.set(x1 + k, foot - hgt - k, INK)
        im.set(x2 - k, foot - hgt - k, INK)
    for wx in (x1 + 3, x1 + 8, x2 - 9, x2 - 4):                 # windows, two rows
        im.rect(wx, foot - hgt + 2, wx + 2, foot - hgt + 4, INK)
    for wx in (x1 + 3, x2 - 4):
        im.rect(wx, foot - 6, wx + 2, foot - 4, INK)
    im.rect(cx - 1, foot - 6, cx + 2, foot, INK)                # the door


# B: two gauges clamped on The Chasm's door (BIGDOOR3, 128 by 128), drawn as a patch (AJEVGA, 128 by 56) laid over id's
# texture in TEXTURES (the sprite AJHG A0 and the picture in the hand AJHHG6: hinge.zs ShowDoor, Hand). A brass clamp
# across the leaf, iron jaws over its two edges; on it two round dials of the Institute's make (the ten-year door's
# family: a brass bezel, a cream face, dark ticks), a small symbol plate over each. Left: a clock over it, a scale of
# years 0, 5, 10 (figures), its needle resting on 0. Right: a ruler with an arrow over it, a scale of distance (ticks,
# a red band at its end), its needle hard over past the end of the scale, bent against the stop pin. No word.
GAUGE_W, GAUGE_H, GAUGE_Y = 128, 60, 42        # the patch's size and its row in the 128 by 128 face (its foot 26 up)
IRON_D = (40, 40, 38)
NEEDLE = (180, 30, 24)


def gauge_dial(im, cx, cy, r):
    im.disc(cx + 1, cy + 2, r + 1, SHADOW)
    CD.ring(im, cx, cy, r - 3, r, CD.BRASS3, 0.35)
    CD.face(im, cx, cy, r - 3, CD.DIAL3, 0.84, int(cx))
    return r - 3


def scale_ticks(im, cx, cy, rf, a0, a1, n, every):
    for k in range(n + 1):
        deg = a0 + (a1 - a0) * k / n
        ln = 5 if k % every == 0 else 3
        xa, ya = CD.polar(cx, cy, rf - 0.5, deg)
        xb, yb = CD.polar(cx, cy, rf - ln, deg)
        CD.line(im, xa, ya, xb, yb, INK, 2 if k % every == 0 else 1)


def gauges():
    im = Img(GAUGE_W, GAUGE_H, (0, 0, 0, 0))
    cy, r = 36, 22
    by = cy + 6                                                 # the clamp's bar, behind the dials
    im.rect(0, by + 1, GAUGE_W, by + 9, SHADOW)
    im.rect(0, by, GAUGE_W, by + 7, CD.BRASS3)
    im.rect(0, by, GAUGE_W, by + 1, shade(CD.BRASS3, 1.25))
    im.rect(0, by + 6, GAUGE_W, by + 7, shade(CD.BRASS3, 0.55))
    for x in (10, 64, 118):                                     # its screws
        im.disc(x, by + 3.5, 1.2, shade(CD.BRASS3, 0.5))
    for x0 in (0, GAUGE_W - 8):                                 # the iron jaws over the leaf's edges, their screws
        im.rect(x0, by - 6, x0 + 8, by + 13, IRON_D)
        im.rect(x0 + 1, by - 5, x0 + 7, by - 4, shade(IRON_D, 1.6))
        im.rect(x0 + 2, by + 13, x0 + 6, by + 17, (70, 70, 66))
        im.rect(x0 - 1, by + 16, x0 + 9, by + 18, (70, 70, 66))
    a0, a1 = -90, 90                                            # each scale's sweep (0 at the top, degrees clockwise)
    # the left dial: years, 0 to 10, the needle resting on 0
    cx = 36
    rf = gauge_dial(im, cx, cy, r)
    scale_ticks(im, cx, cy, rf, a0, a1, 10, 5)
    for v, deg, rr in (("0", -116, rf - 8), ("5", 0, rf - 9), ("10", 116, rf - 8)):
        x, y = CD.polar(cx, cy, rr, deg)
        figures(im, v, x, round(y - 2), INK, 1)
    xn, yn = CD.polar(cx, cy, rf - 2, a0)
    CD.line(im, cx, cy, xn, yn, NEEDLE, 2)
    im.disc(cx, cy, 2.6, shade(CD.BRASS3, 0.8))
    # the right dial: distance, ticks only, a red band at the end; the needle hard over past it, bent at the stop
    cx = 92
    rf = gauge_dial(im, cx, cy, r)
    scale_ticks(im, cx, cy, rf, a0, a1, 12, 4)
    for k in range(50):
        deg = 66 + 24 * k / 49
        for rr in (rf - 1.0, rf - 2.0, rf - 3.0):
            x, y = CD.polar(cx, cy, rr, deg)
            im.set(round(x), round(y), (196, 36, 28))
    xs, ys = CD.polar(cx, cy, rf - 3, 124)                      # the stop pin
    im.disc(xs, ys, 1.8, IRON_D)
    xm, ym = CD.polar(cx, cy, rf - 6, 119)                      # the needle, hard over and bent against the pin
    CD.line(im, cx, cy, xm, ym, NEEDLE, 2)
    xt, yt = CD.polar(cx, cy, rf - 1.5, 108)
    CD.line(im, xm, ym, xt, yt, NEEDLE, 1)
    im.disc(cx, cy, 2.6, shade(CD.BRASS3, 0.8))
    # the symbol plates over the dials: a clock (the ten-year door's dial in little), a ruler with an arrow
    for cx in (36, 92):
        im.rect(cx - 10, 1, cx + 12, 14, SHADOW)
        im.rect(cx - 11, 0, cx + 11, 13, PALE)
        im.frame(cx - 11, 0, cx + 11, 13, BRASS_D, 1)
    dial(im, 35.5, 6.5, 5.2, hm=(10, 10))
    im.rect(83, 7, 101, 8, INK)
    for x in range(84, 98, 3):
        im.rect(x, 4, x + 1, 7, INK)
    for k in range(4):
        im.rect(100 - k, 7 - k, 101 - k, 8 + k, INK)
    return im


def gauge_textures():
    """TEXTURES for B: The Chasm's door with the gauges on it, as AJH6 and AJHH6 are made (gfx_hinge.make: BIGDOOR3
    from the IWAD by name, 128 by 128, scaled to the 64 by 96 of Ajar's door pictures)."""
    face, w, h = "BIGDOOR3", 128, 128
    body = f'\tPatch "{face}", 0, 0\n\tPatch "AJEVGA", 0, {GAUGE_Y}\n'
    sx, sy = w / 64, h / 96
    return ("\n// MAP27, The Chasm's door with the Institute's gauges clamped on it (tools/gfx_eve27.py, AJAR_DOORTEST27 B)\n"
            f"Sprite AJHGA0, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n\tOffset {w // 2}, {h}\n{body}}}\n"
            f"Graphic AJHHG6, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")


FLAT = ("dt_line", "dt_coil", "dt_cable", "dt_st_top", "dt_ft_top")   # flat sprites (AjarEve27Flat): their origin the picture's middle


# === D: the study (AJAR_DOORTEST27 D: eve27.py dd; PLAN.md, "MAP27: the door's tests, the board (built 2026-12-06)")
# The console room as the Institute's study of The Chasm's door: two work lamps turned on the door, a cable from the
# chart recorder to its foot, A's station beside it, the finds' trestle table with five things brought back from The
# Chasm (each on a white card with its figure), four field sketches over it, the expedition's rack by the way in.
# Three of the finds are id's own pictures by name (TEXTURES, as B's door): the panel sawn from the POISON pillar
# (BRNPOIS), the red torch put out (TREDA0, its flame cut off, darkened, lying), the lost soul's horned skull burnt out
# (SKULA1, its fire cut off, darkened) under a glass bell; their ART frames are only what is drawn round them.
NUKAGE, NUKAGE_L = (84, 196, 56), (176, 244, 120)
GLASS = (200, 216, 210)
ROCK = (118, 88, 58)                    # The Chasm's brown rock
CARD = (240, 238, 230)
SKETCH = (228, 224, 208)
PENCIL = (86, 86, 96)
CABLE = (30, 30, 32)
RUBBER = (52, 66, 52)                   # the waders
TEX_FINDS = {                           # the finds that are id's pictures by name (TEXTURES Sprite of their frame)
    "dt_panel": "AJEVP",                # the back drawn (easel, card) AJEVP1, the front (the sawn edge, the ledge) AJEVP2
    "dt_torch": "AJEVT",
    "dt_skull": "AJEVS",
}


def n_lamp():
    """D: a work lamp on its stand (free), turned on the door: a khaki tripod, the pole, the lamp's housing seen from
    behind and to its right, its lens lit on the left (the door is to the left of it from the way in and the hall);
    its cable down the pole. The light itself is eve27.zs AjarEve27Lamp's (a spot along the thing's angle)."""
    w, h = 26, 72
    im = spr(w, h)
    for x1 in (3, 21, 12):                                      # the tripod
        for k in range(24):
            x = round(12 + (x1 - 12) * k / 23)
            im.rect(x, h - 24 + k, x + 2, h - 23 + k, KHAKI_D if x1 != 12 else KHAKI)
    im.rect(12, 16, 14, h - 22, KHAKI_D)                        # the pole
    im.rect(12, 16, 13, h - 22, shade(KHAKI_D, 1.35))
    im.rect(10, h - 26, 16, h - 22, KHAKI)                      # its collar
    for y in range(20, h - 24):                                 # the cable down it
        im.set(15, y, CABLE)
    im.rect(10, 13, 17, 17, shade(KHAKI_D, 0.8))                # the yoke
    for k in range(14):                                         # the housing: a drum, tilted down to the left
        y0 = 4 + k // 4
        im.rect(8 + k, y0, 9 + k, y0 + 10, shade(KHAKI_D, 0.75 + 0.03 * k))
        im.set(8 + k, y0, shade(KHAKI_D, 1.3))
    for y in range(3, 15):                                      # its lens, lit, an ellipse on the left end
        dx = 3 * math.sqrt(max(0, 1 - ((y - 9) / 6) ** 2))
        im.rect(round(6 - dx), y, round(8 + dx * 0.4) + 1, y + 1, (255, 248, 214))
    im.rect(3, 7, 5, 11, (255, 255, 240))
    return im, 0


def n_cable():
    """D: the cable from the chart recorder to the door's foot (a flat sprite, 64 long): black rubber, loosely
    snaking, a brass clamp at its end (at the door)."""
    w = 64
    im = spr(w, 8)
    for k in range(w - 6):
        y = 4 + 1.6 * math.sin(k / 7)
        for d in (-1, 0, 1):
            im.set(k, round(y + d), shade(CABLE, 1.5 if d < 0 else 1.0))
    im.rect(w - 7, 1, w - 1, 7, BRASS)                          # the clamp
    im.rect(w - 7, 1, w - 1, 2, BRASS_L)
    im.rect(w - 3, 0, w - 1, 8, BRASS_D)
    return im, 0


def n_rock():
    """D, find 1: a slab of The Chasm's brown rock, broken off, lying on its card's left (card 1)."""
    w, h = 42, 22
    im = spr(w, h)
    rnd = random.Random(3121)
    x0, x1 = 1, 40
    tops = {}
    for x in range(x0, x1):
        t = 6 + round(1.6 * math.sin(x / 4.3) + rnd.uniform(-0.7, 0.7))
        t += max(0, x0 + 4 - x) * 2 + max(0, x - (x1 - 5)) * 2
        tops[x] = t
        for y in range(t, h):
            f = 1.3 if y < t + 3 else 1.0 - 0.32 * (y - t) / (h - t)
            im.set(x, y, shade(ROCK, f))
    for k, yy in enumerate((12, 16, 19)):                      # its strata
        for x in range(x0 + 3, x1 - 3):
            y = yy + round(0.8 * math.sin(x / 6 + k))
            if y > tops[x] + 3 and rnd.random() < 0.85:
                im.set(x, y, shade(ROCK, 0.66))
    for _ in range(5):                                          # chips, a crack
        x, y = rnd.randrange(x0 + 4, x1 - 4), rnd.randrange(10, h - 2)
        im.set(x, y, shade(ROCK, 1.4))
    for k in range(8):
        im.set(24 + k // 2, 9 + k, shade(ROCK, 0.5))
    grain(im, x0, 0, x1, h, 9, 3122)
    return im, 0


def n_jar():
    """D, find 2: a tall glass jar of The Chasm's green slime (nukage), its cork stopper sealed with wax, a faint glow
    (eve27.zs AjarEve27Glow); card 2 on its left."""
    w, h = 18, 38
    im = spr(w, h)
    jx0, jx1, top = 1, 17, 9
    im.rect(4, 1, 14, 6, (150, 110, 70))                        # the stopper, its wax
    im.rect(4, 1, 14, 2, (176, 134, 90))
    im.rect(3, 5, 15, 8, (150, 40, 34))
    im.rect(5, 8, 13, 11, GLASS)                                # the neck
    for y in range(11, h - 1):
        for x in range(jx0, jx1):
            if y < 15:
                c = shade(GLASS, 0.95)
            else:
                c = shade(NUKAGE, 1.15 - 0.45 * abs(x - (jx0 + jx1 - 1) / 2) / 8 - 0.12 * (y - 15) / (h - 15))
            if x in (jx0, jx1 - 1):
                c = shade(GLASS, 0.75)
            im.set(x, y, c)
    im.rect(jx0 + 1, 15, jx1 - 1, 16, NUKAGE_L)                 # the surface
    rnd = random.Random(3131)
    for _ in range(6):                                          # bubbles
        im.set(rnd.randrange(jx0 + 3, jx1 - 3), rnd.randrange(18, h - 4), NUKAGE_L)
    im.rect(jx0 + 2, 12, jx0 + 3, h - 4, (238, 252, 240))       # the glass's gleam
    im.rect(jx0, h - 1, jx1, h, shade(GLASS, 0.6))
    return im, 0


PANEL = (64, 44, 0, 56)                 # find 3: the panel cut from BRNPOIS (w, h; where in the texture: x, y)
PANEL_AT = (2, 4)                       # ... where it stands in the frame


def n_panel():
    """D, find 3 (drawn round id's BRNPOIS, TEXTURES): the easel behind (its legs, its back leg). 68 by 66."""
    w, h = 68, 66
    im = spr(w, h)
    px, py = PANEL_AT
    for x0, x1, c in ((34, 6, WOOD), (34, 60, shade(WOOD, 0.85)), (34, 38, shade(WOOD, 0.6))):
        for k in range(h - 2):
            x = round(x0 + (x1 - x0) * k / (h - 3))
            im.rect(x, 1 + k, x + 3, 2 + k, c)
    return im, 0


def n_panel_front():
    """... its front: the sawn edges round the panel (raw grey steel, the saw's teeth marks), the easel's ledge."""
    w, h = 68, 66
    im = spr(w, h)
    px, py = PANEL_AT
    pw, ph = PANEL[:2]
    rnd = random.Random(3141)
    raw = (150, 150, 140)
    for x in range(px, px + pw):
        for y in (py, py + ph - 1):
            im.set(x, y, shade(raw, rnd.uniform(0.8, 1.15)))
        if x % 3 == 0:
            im.set(x, py + 1, shade(raw, 0.7))
    for y in range(py, py + ph):
        for x in (px, px + pw - 1):
            im.set(x, y, shade(raw, rnd.uniform(0.8, 1.15)))
    im.rect(px - 2, py + ph, px + pw + 2, py + ph + 4, WOOD)    # the ledge it stands on
    im.rect(px - 2, py + ph, px + pw + 2, py + ph + 1, shade(WOOD, 1.3))
    return im


TORCH = (26, 62, 34)                    # find 4: id's TREDA0 from row 34 (its flame cut off): 26 by 62
TORCH_AT = (2, 2)


def n_torch():
    """D, find 4 (drawn round id's TREDA0, TEXTURES): the torch lies on its side, put out (flame cut off,
    darkened); here its shadow on the table. 66 by 30."""
    w, h = 66, 30
    im = spr(w, h)
    im.rect(TORCH_AT[0] + 2, h - 3, TORCH_AT[0] + TORCH[1], h - 1, (40, 30, 24))
    return im, 0


SKULL = (44, 34, 13)                    # find 5: id's SKULA1 from row 13 (the fire over it cut off): 44 by 34
SKULL_AT = (7, 12)


def n_skull():
    """D, find 5 (drawn round id's SKULA1, TEXTURES): the horned skull under a glass bell: the bell's wooden base,
    its far rim. 58 by 58."""
    w, h = 58, 58
    im = spr(w, h)
    im.rect(2, h - 8, 56, h, WOOD_D)                            # the base
    im.rect(2, h - 8, 56, h - 7, shade(WOOD_D, 1.4))
    im.rect(5, h - 10, 53, h - 8, shade(GLASS, 0.55))           # the bell's far rim
    return im, 0


def n_skull_front():
    """... its front: the glass bell (its outline, the gleams), its near rim."""
    w, h = 58, 58
    im = spr(w, h)
    cx, r, base = 29, 25, h - 9
    for y in range(4, base):
        if y < 4 + r:
            dy = (4 + r) - y
            dx = math.sqrt(max(0, r * r - dy * dy))
        else:
            dx = r
        for x in (round(cx - dx), round(cx + dx)):
            im.set(x, y, shade(GLASS, 1.05))
    for k in range(40):                                         # the gleams: a long one on the left, a short one right
        a = math.radians(200 + k * 1.3)
        im.set(round(cx + (r - 4) * math.cos(a)), round(4 + r + (r - 4) * math.sin(a)), (246, 252, 252))
    for y in range(28, 44):
        im.set(cx - r + 4, y, (236, 244, 244))
    for y in range(10, 18):
        im.set(cx + 14 + (y - 10) // 3, y, (236, 244, 244))
    im.rect(cx - r, base, cx + r + 1, base + 2, shade(GLASS, 0.8))   # the near rim
    im.rect(cx - 3, 1, cx + 4, 4, shade(GLASS, 0.9))            # the knob
    return im


def id_textures():
    """TEXTURES for D's finds that are id's pictures: each a Sprite of its ART frame (the IWAD's names)."""
    out = ["\n// MAP27, the study (AJAR_DOORTEST27 D): finds brought back from The Chasm, id's own pictures (tools/gfx_eve27.py)"]
    pw, ph, sx, sy = PANEL
    out.append(f'Graphic AJEVPC, {pw}, {ph}\n{{\n\tPatch "BRNPOIS", {-sx}, {-sy}\n}}')
    tw, th, ty = TORCH
    out.append(f'Graphic AJEVTC, {tw}, {th}\n{{\n\tPatch "TREDA0", 0, {-ty}\n\t{{\n\t\tBlend 20, 16, 14, 0.62\n\t}}\n}}')
    out.append(f'Graphic AJEVTL, {th}, {tw}\n{{\n\tPatch "AJEVTC", 0, 0\n\t{{\n\t\tRotate 90\n\t}}\n}}')
    kw, kh, ky = SKULL
    out.append(f'Graphic AJEVSK, {kw}, {kh}\n{{\n\tPatch "SKULA1", 0, {-ky}\n\t{{\n\t\tBlend 36, 30, 26, 0.66\n\t}}\n}}')
    for key, inner, at, front in (("dt_panel", "AJEVPC", PANEL_AT, True), ("dt_torch", "AJEVTL", TORCH_AT, False),
                                  ("dt_skull", "AJEVSK", SKULL_AT, True)):
        im, _ = painted(key)
        p = TEX_FINDS[key]
        body = f'\tPatch "{p}1", 0, 0\n\tPatch "{inner}", {at[0]}, {at[1]}\n' + (f'\tPatch "{p}2", 0, 0\n' if front else "")
        out.append(f"Sprite {sprite_name(frame_of(key))}, {im.w}, {im.h}\n{{\n\tOffset {im.w // 2}, {im.h}\n{body}}}")
    return "\n".join(out) + "\n"


def sheet(seed):
    """A field sketch: a pale sheet pinned up (drawn twice over: 64 by 80, shown 32 by 40)."""
    im = spr(65, 81)
    paper(im, 0, 0, 64, 80, c=SKETCH, seed=seed)
    im.disc(32, 4, 2.6, RED)
    im.set(31, 3, (240, 150, 140))
    return im


def pen(im, pts, c=PENCIL, w=1):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        CD.line(im, x0, y0, x1, y1, c, w)


def hatch(im, x0, y0, x1, y1, step=3, c=PENCIL):
    for k in range(-(y1 - y0), x1 - x0, step):
        for t in range(y1 - y0):
            x, y = x0 + k + t, y0 + t
            if x0 <= x < x1 and (x + y) % 2 == 0:
                im.set(x, y, c)


def n_sketch1():
    """D, sketch 1: the ledges over the pit, seen from the door (the doorway's jambs at the sides, the ledges going
    away, the pit hatched dark below)."""
    im = sheet(3151)
    im.rect(6, 10, 10, 76, PENCIL)                              # the jambs
    im.rect(54, 10, 58, 76, PENCIL)
    im.rect(6, 10, 58, 13, PENCIL)
    hatch(im, 11, 52, 54, 75, 2)                                # the pit
    for x0, x1, y in ((12, 30, 50), (28, 44, 40), (38, 50, 32), (22, 32, 27)):     # the ledges, going away
        pen(im, [(x0, y), (x1, y), (x1 - 1, y + 3), (x0 + 1, y + 3), (x0, y)])
        hatch(im, x0 + 1, y + 4, x1 - 1, y + 7, 2)
    pen(im, [(11, 20), (20, 17), (30, 21), (42, 16), (53, 19)], shade(PENCIL, 1.4))  # the far wall
    return im, 0


def n_sketch2():
    """D, sketch 2: the pillar with its sign (a tall pillar, the triangle sign with its skull)."""
    im = sheet(3152)
    pen(im, [(22, 12), (22, 74)], PENCIL, 2)
    pen(im, [(42, 12), (42, 74)], PENCIL, 2)
    pen(im, [(18, 74), (46, 74)])
    for y in range(16, 72, 6):                                  # its slimy streaks
        pen(im, [(26 + (y % 5), y), (26 + (y % 5), y + 3)], shade(PENCIL, 1.5))
    pen(im, [(24, 40), (40, 40), (32, 54), (24, 40)], PENCIL, 1)    # the sign
    im.disc(32, 45, 2.6, PENCIL)
    pen(im, [(29, 49), (35, 51)])
    pen(im, [(35, 49), (29, 51)])
    return im, 0


def n_sketch3():
    """D, sketch 3: a plan of the ledges, the dotted line where the line was paid out from the door (a bar at the
    sheet's foot) to its end (a ring)."""
    im = sheet(3153)
    rnd = random.Random(3154)
    pts = [(32, 70), (26, 58), (36, 48), (24, 38), (38, 28), (30, 18)]
    for k, (x, y) in enumerate(pts[1:]):                        # the ledges: outlined, shaded in
        r = 8 + k % 2
        ring = [(x + r * math.cos(a) * rnd.uniform(0.85, 1.15), y + r * 0.55 * math.sin(a)) for a in
                [2 * math.pi * i / 11 for i in range(11)]]
        for yy in range(y - 4, y + 5):
            for xx in range(x - r + 2, x + r - 1):
                if (xx + yy) % 2 == 0 and ((xx - x) / r) ** 2 + ((yy - y) / (r * 0.55)) ** 2 < 0.8:
                    im.set(xx, yy, shade(PENCIL, 1.75))
        pen(im, ring + ring[:1])
    pen(im, [(26, 72), (38, 72)], PENCIL, 2)                    # the door
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):                # the line, dotted in red (the line's own marks)
        n = int(math.hypot(x1 - x0, y1 - y0))
        for t in range(0, n, 3):
            im.rect(round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n),
                    round(x0 + (x1 - x0) * t / n) + 2, round(y0 + (y1 - y0) * t / n) + 2, RED)
    im.disc(30, 18, 2.2, RED)
    hatch(im, 6, 8, 18, 76, 4, shade(PENCIL, 1.5))              # the pit round about, lightly
    hatch(im, 46, 8, 58, 76, 4, shade(PENCIL, 1.5))
    return im, 0


def n_sketch4():
    """D, sketch 4: the horned flying thing (a skull, its horns, flames scribbled round it) and a large question
    mark beside it."""
    im = sheet(3155)
    cx, cy = 22, 40
    for k in range(60):                                         # the skull's round
        a = 2 * math.pi * k / 60
        im.set(round(cx + 10 * math.cos(a)), round(cy + 11 * math.sin(a)), PENCIL)
    im.disc(cx - 4, cy - 1, 2.2, PENCIL)                        # the eyes, the teeth
    im.disc(cx + 4, cy - 1, 2.2, PENCIL)
    pen(im, [(cx - 5, cy + 6), (cx + 5, cy + 6)])
    for x in range(cx - 4, cx + 5, 2):
        pen(im, [(x, cy + 6), (x, cy + 8)])
    pen(im, [(cx - 9, cy - 6), (cx - 15, cy - 9), (cx - 16, cy - 15)], PENCIL, 2)     # the horns
    pen(im, [(cx + 9, cy - 6), (cx + 15, cy - 9), (cx + 16, cy - 15)], PENCIL, 2)
    for k in range(7):                                          # the flames, scribbled
        x = cx - 9 + k * 3
        pen(im, [(x, cy - 11), (x - 1, cy - 16 - (k % 3) * 2), (x + 1, cy - 20 - (k % 2) * 3)], shade(PENCIL, 1.3))
    q = [(44, 30), (46, 24), (51, 22), (56, 25), (57, 30), (53, 35), (50, 39), (50, 46)]      # the question mark
    pen(im, q, INK, 3)
    im.disc(50.5, 53, 2.2, INK)
    return im, 0


def n_rack():
    """D: the expedition's rack by the way in (a wall thing, 64 by 100): a board with pegs, on them two helmets with
    their lamps, two hand lamps, a coil of rope, a pair of waders hanging to the floor."""
    w, h = 64, 100
    im = spr(w, h)
    im.rect(2, 10, 62, 16, WOOD)                                # the peg rail
    im.rect(2, 10, 62, 11, shade(WOOD, 1.3))
    im.rect(2, 15, 62, 16, shade(WOOD, 0.55))
    for x in (9, 23, 39, 54):
        im.rect(x - 1, 14, x + 2, 18, WOOD_D)
    for x in (9, 23):                                           # the helmets, their lamps
        for y in range(18, 29):
            half = round(math.sqrt(max(0, 49 - (y - 28) ** 2 * 0.55)))
            im.rect(x - half, y, x + half + 1, y + 1, shade((214, 206, 180), 1.08 - 0.03 * (y - 18)))
        im.rect(x - 8, 28, x + 9, 30, shade((214, 206, 180), 0.7))
        im.disc(x, 22, 2.4, BRASS)
        im.disc(x, 22, 1.4, (250, 246, 220))
    for x in (9, 23):                                           # the hand lamps under them
        im.rect(x - 4, 34, x + 5, 46, shade(KHAKI_D, 0.9))
        im.rect(x - 3, 36, x + 4, 43, (226, 214, 170))
        im.rect(x - 1, 31, x + 2, 34, IRON)
    for k in range(5):                                          # the coil of rope
        cx, cy, r = 39, 30 + k * 0.6, 9 - k * 0.6
        for t in range(80):
            a = 2 * math.pi * t / 80
            im.set(round(cx + r * math.cos(a)), round(cy + r * 1.3 * math.sin(a)), shade((196, 170, 120), 1 - 0.05 * k))
    im.rect(47, 20, 63, 40, RUBBER)                             # the waders: the bib, the braces to the peg
    im.rect(47, 20, 48, 40, shade(RUBBER, 1.4))
    CD.line(im, 49, 20, 54, 15, IRON)
    CD.line(im, 61, 20, 55, 15, IRON)
    for x0 in (47, 56):                                         # the two legs, to the floor, the boots
        im.rect(x0, 40, x0 + 7, h - 7, RUBBER)
        im.rect(x0, 40, x0 + 1, h - 7, shade(RUBBER, 1.4))
        im.rect(x0 + 6, 40, x0 + 7, h - 7, shade(RUBBER, 0.7))
        im.rect(x0 - 1, h - 7, x0 + 8, h - 1, shade(RUBBER, 0.75))
    return im, 0


# === the table: every thing, in frame order ================================================================
def _boiler():
    im = L4.wall("boiler", 176)
    out = spr(72, 184)
    for y in range(176):
        for x in range(64):
            out.px[(y + 4) * 72 + x + 4] = list(im.px[y * 64 + x])
    for y in range(4, 180):                                     # its round sides
        for x in list(range(4, 10)) + list(range(62, 68)):
            p = out.px[y * 72 + x]
            f = 0.55 if x in (4, 5, 66, 67) else 0.75
            out.px[y * 72 + x] = list(shade(p[:3], f)) + [255]
    out.rect(0, 0, 72, 5, IRON)                                 # the crown and a flue out of it
    out.rect(28, 0, 44, 4, (40, 38, 34))
    out.rect(0, 178, 72, 184, (40, 38, 34))
    return out, 0


def _cabinet(h=112):
    return front(L4.wall("steelcab", h))


def _boxfiles():
    return front(L4.wall("boxfiles", 128))[0], 32


def _drums():
    return front(L4.wall("drums", 48))


def _planchest():
    return front(L4.wall("planchest", 40))


def _lathe():
    return front(L4.wall("machine", 64))


def _counter_short():
    return n_counter(56)


ART = [
    # key            painter                                     what (where it goes: eve27.py)
    ("passes",      lambda: look4("passes")),                    # MAP18: NO ADMITTANCE / PASSES MUST BE SHOWN (G1)
    ("safety",      lambda: look4("safety")),                    # MAP18: SAFETY FIRST (G1, the corridor)
    ("warning",     lambda: institute(GI.warning)),              # MAP11's WS: DO NOT OPEN ANYTHING (G1)
    ("menu",        lambda: institute(GI.menu)),                 # MAP11's MN: the menu (G2)
    ("rota",        lambda: look4("rota")),                      # MAP18: the shift rota (G2)
    ("pans",        lambda: institute(GI2.pans)),                # MAP14's PN: pans on a rail (G2, behind the counter)
    ("gauges",      lambda: institute(GI.gauges)),               # MAP11's GA: the pump room's gauge board (G3)
    ("coats",       lambda: institute(GI.coats)),                # MAP11's CT: a rail of numbered pegs, coats (G4)
    ("cardindex",   lambda: institute(GI.card_index)),           # MAP11's CI: a wall of small drawers (G6)
    ("bookcase",    lambda: institute(GI2.bookcase)),            # MAP14's BC (G7)
    ("filing",      lambda: institute(GI2.filing)),              # MAP14's FG: filing cabinets (G7, G13)
    ("tests",       lambda: look4("tests")),                     # MAP18: CAUTION / TESTS IN PROGRESS (G8)
    ("recorder",    lambda: look4("recorder")),                  # MAP18: the chart recorder (G10)
    ("boilerhouse", lambda: look4("boilerhouse")),               # MAP18: BOILER HOUSE (G12)
    ("goggles",     lambda: look4("goggles", 64)),               # MAP18: GOGGLES MUST BE WORN (G12)
    ("furnace",     lambda: look4("furnacechart")),              # MAP17: FURNACE TEMP (G12)
    ("output",      lambda: look4("output")),                    # MAP18: OUTPUT against a NORM (G13)
    ("lockers",     lambda: look4("lockers")),                   # MAP17: khaki lockers (G13)
    ("cabinet",     _cabinet),                                   # MAP18's steel cabinet R7, stood up (G7, G10, G13)
    ("boxfiles",    _boxfiles),                                  # MAP18's shelving with box files (G7)
    ("boiler",      _boiler),                                    # MAP18's boiler NO 2, stood up (G12)
    ("drums",       _drums),                                     # MAP18's oil drums on a pallet (G12)
    ("planchest",   _planchest),                                 # MAP18's plan chest (G13)
    ("lathe",       _lathe),                                     # MAP18's lathe (G12)
    ("bench",       n_bench),
    ("desk",        n_desk),
    ("tableset",    n_table_set),
    ("counter",     n_counter),
    ("keyboard",    n_keyboard),
    ("noticeboard", n_noticeboard),
    ("firepoint",   n_firepoint),
    ("pump",        n_pump),
    ("pipes",       n_pipes),
    ("trolley",     n_trolley),
    ("ladder",      n_ladder),
    ("cardcab",     n_cardcab),
    ("readtable",   n_readtable),
    ("instrument",  n_instrument),
    ("blackboard",  n_blackboard),
    ("case",        n_case),
    ("switchboard", n_switchboard),
    ("palm",        n_palm),
    ("coal",        n_coal),
    ("workbench",   n_workbench),
    ("coatstand",   n_coatstand),
    ("countershort", _counter_short),
    ("sealed",      n_sealed),
    ("letterA",     lambda: n_letter("A")),
    ("letterB",     lambda: n_letter("B")),
    ("boothA",      lambda: n_booth_plate("A")),
    ("boothB",      lambda: n_booth_plate("B")),
    ("brassplate",  n_brass_plate),
    ("deskbare",    lambda: n_desk(lamp=False, book=False)),
    ("plate_records", lambda: n_plate("RECORDS", sc=2)),
    ("plate_control", lambda: n_plate("CONTROL ROOM", sc=2)),
    ("plate_lodge", lambda: n_plate("PORTER", sc=2)),
    ("plate_cloaks", lambda: n_plate("CLOAKS", sc=2)),
    ("plate_canteen", lambda: n_plate("CANTEEN", sc=2)),
    ("plate_reading", lambda: n_plate("READING ROOM", sc=1)),
    ("plate_trials", lambda: n_plate("TRIALS HALL", sc=2)),
    ("plate_offices", lambda: n_plate("OFFICES", sc=2)),
] + [(f"bay{n}", (lambda n: lambda: n_bay_number(n))(n)) for n in range(1, 33)]
# MAP27, The Chasm's door: the Institute's tests of it (AJAR_DOORTEST27: eve27.py doortests); in every package, after
# the store's (art()), so that no frame of ART's or the store's moves
DOORTEST_ART = [
    ("dt_st_top",   n_st_top),                                   # A: the table, a body (eve27.py dt_table): its top
    ("dt_st_front", n_st_front),                                 # ... its front, back and ends (upright)
    ("dt_st_back",  n_st_back),
    ("dt_st_end",   n_st_end),
    ("dt_clock",    n_clock),                                    # A: the two clocks standing on it
    ("dt_clock2",   lambda: n_clock(True)),
    ("dt_reel",     n_reel),                                     # A: the line reel on its stand
    ("dt_line",     n_line),                                     # A: the line on the floor (flat)
    ("dt_coil",     n_coil),                                     # A: its end, coiled at the door's foot (flat)
    ("dt_log",      n_log_page),                                 # A: the log page (USE: eve27.zs AjarEve27Log)
    ("dt_ruler",    n_ruler),                                    # C: the time ruler and the black card
    ("dt_lamp",     n_lamp),                                     # D: a work lamp on its stand (eve27.zs AjarEve27Lamp)
    ("dt_cable",    n_cable),                                    # D: the recorder's cable to the door's foot (flat)
    ("dt_ft_top",   n_ft_top),                                   # D: the finds' trestle table, a body: its top with
    ("dt_ft_front", n_ft_front),                                 # the five cards, its front, back and ends
    ("dt_ft_back",  n_ft_back),
    ("dt_ft_end",   n_ft_end),
    ("dt_rock",     n_rock),                                     # D: find 1, the rock
    ("dt_jar",      n_jar),                                      # D: find 2, the jar of slime (AjarEve27Glow)
    ("dt_panel",    n_panel),                                    # D: find 3, the POISON panel (TEXTURES: id's BRNPOIS)
    ("dt_torch",    n_torch),                                    # D: find 4, the torch put out (TEXTURES: id's TREDA0)
    ("dt_skull",    n_skull),                                    # D: find 5, the skull under glass (TEXTURES: id's SKULA1)
    ("dt_sketch1",  n_sketch1),                                  # D: the field sketches (drawn twice over: scale 50)
    ("dt_sketch2",  n_sketch2),
    ("dt_sketch3",  n_sketch3),
    ("dt_sketch4",  n_sketch4),
    ("dt_rack",     n_rack),                                     # D: the expedition's rack
]
FRONTS = {"dt_panel": n_panel_front, "dt_skull": n_skull_front}


def art():
    """ART and, after it, the store's things of the idea chosen (eve27.store(): AJAR_STORE27, eve27.STORE; none for
    idea 0, so that its package is main's file for file); last the door's tests' (DOORTEST_ART)."""
    import eve27
    out = ART + STORE_ART.get(eve27.store(), []) + DOORTEST_ART
    assert len(out) <= 26 * len(SPRS), len(out)
    return out


def frame_of(key):
    return next(i for i, (k, _) in enumerate(art()) if k == key)


def sprite_name(i):
    return f"{SPRS[i // 26]}{chr(65 + i % 26)}0"


_CACHE = {}


def painted(key):
    """(Img, base) of a thing (drawn once a build)."""
    if key not in _CACHE:
        _CACHE[key] = dict(art())[key]()
    return _CACHE[key]


# === the paint of the memorable rows and the roof-light =====================================================
def hoist():
    """AJEVHO (M1): the canteen's wall CA (look 3), 192 wide, HOIST stencilled large in the middle at eye height, a
    pale plate under it KITCHEN HOIST, and yellow and black edging at its foot (the block's faces from the floor up)."""
    base = GI.wall(3, "CA")
    im = Img(192, 256)
    for y in range(256):
        for x in range(192):
            im.px[y * 192 + x] = list(base.px[y * 64 + x % 64])
    for y in range(240, 256):                                   # the edging: yellow and black, 16 high
        for x in range(192):
            im.set(x, y, YELLOW if (x + y) // 12 % 2 else BLACK)
    im.rect(0, 238, 192, 240, shade(BLACK, 1.2))
    stencil(im, "HOIST", 96 - 5 * 18 // 2 - 4, 150, RED, 3, seed=2901, wear=0.1)
    im.rect(56, 176, 136, 192, PALE)
    im.frame(56, 176, 136, 192, FRAME, 1)
    words(im, "KITCHEN HOIST", 96, 181, INK, 1)
    return im


DEPTH_LINE = 112                # M2: the red line, this high over the pool's floor (the water at -8: 104 over the walk)


def depth(scale):
    """AJEVD1 / AJEVD2 (M2): the pump room's wall PU (192 high, look 3) made 256 high as it shows on the pool's
    walls (its foot at the floor, the rows over 192 its own foot again), the red line DEPTH_LINE over the floor all
    round; with `scale` a gauge up its middle: a white strip, a tick every 8, a long one every 32, its figures."""
    pu = GI.wall(3, "PU")
    im = Img(64, 256)
    for r in range(256):
        src = (128 + r) % 192                                   # as look27 lays PU on the pool's walls (offset 128)
        for x in range(64):
            im.px[r * 64 + x] = list(pu.px[src * 64 + x])
    ry = 256 - DEPTH_LINE                                       # (row r stands 256 - r over the floor: eve27.py
    im.rect(0, ry - 2, 64, ry + 2, RED)                         # lays it from the ceiling, 256 over the pool's floor)
    im.rect(0, ry - 2, 64, ry - 1, shade(RED, 1.3))
    if scale:
        im.rect(26, 255 - 200, 38, 256, (226, 222, 208))
        im.rect(26, 255 - 200, 27, 256, (40, 40, 40))
        for hgt in range(0, 200, 8):
            y = 256 - hgt
            ln = 10 if hgt % 32 == 0 else 5
            im.rect(27, y, 27 + ln, y + 1, INK)
            if hgt % 32 == 0 and hgt:
                text(im, str(hgt // 32), 30 if hgt < 320 else 28, y - 6, INK, 1)
        im.rect(26, ry - 2, 38, ry + 2, RED)
    grain(im, 0, 0, 64, 256, 2, 2911 + scale)
    return im


SCALE_W = 2048


def gallery_scale():
    """AJEVSC (M3): the hall's wall EX (look 3), 2048 wide, a black line along it at 72 over the floor, a tick down
    from it every 64 and a figure over it every 128 (0, 1, 2 ...: the 128s from the gallery's north end), and a red
    pointer at each 512. Laid by world position (eve27.py): its column 0 is the gallery's north end."""
    ex = GI.wall(3, "EX")
    W = SCALE_W
    im = Img(W, 256)
    for y in range(256):
        row = ex.px[y * 64:(y + 1) * 64]
        for x in range(W):
            im.px[y * W + x] = list(row[x % 64])
    ly = 255 - 72
    im.rect(0, ly, W, ly + 2, INK)
    for x in range(0, W, 64):
        ln = 12 if x % 128 == 0 else 7
        im.rect(x, ly + 2, x + 2, ly + 2 + ln, INK)
        if x % 128 == 0:
            s = str(x // 128)
            text(im, s, x - (len(s) * 12 - 2) // 2 + 1, ly - 16, INK, 2)
        if x % 512 == 0:
            im.rect(x - 3, ly + 16, x + 5, ly + 19, RED)
    return im


def roof_light_pane():
    """AJEVKR (G4): the round hall's roof-light as glass over a hall: one large pane to the flat, its glazing bars
    gone, in a heavy riveted iron frame; the day pale behind it, soot along the frame."""
    iron = (46, 42, 36)
    glass = (236, 234, 216)
    im = Img(64, 64, iron)
    rnd = random.Random(2921)
    for y in range(8, 56):
        for x in range(8, 56):
            d = min(x - 8, 55 - x, y - 8, 55 - y)
            im.set(x, y, shade(glass, 0.9 + 0.08 * min(1, d / 10) + 0.02 * rnd.random()))
    for k in range(14):                                         # a streak of the day across it
        for t in range(30):
            blend(im, 14 + t + k // 2, 48 - t + k // 3, (255, 255, 250), 0.25)
    im.frame(0, 0, 64, 64, shade(iron, 0.7), 3)
    im.frame(6, 6, 58, 58, shade(iron, 1.4), 1)
    for x in range(4, 64, 10):                                  # rivets
        for y in (3, 60):
            im.set(x, y, shade(iron, 1.8))
            im.set(y, x, shade(iron, 1.8))
    for x in range(8, 56):                                      # soot along the lower edge of the glass
        for k in range(4):
            blend(im, x, 55 - k, (90, 86, 76), 0.4 * (1 - k / 4))
    return im


# === the store's other ideas (eve27.STORE, AJAR_STORE27; PLAN.md, "MAP27: the store, two other ideas, the board") =====
# The store (id's sector 0) has 32 bays, each 128 wide, 64 deep, 72 high (floor 8, ceiling 80). Idea 0 is the archive's
# stacks on their three walls (look27's BOOKS rule). Ideas 1 and 2 put one picture on each bay's back wall, 128 by 72,
# drawn here on the room's own wall (look 3's AR, its lowest 72 rows: what the bay's side walls show), its foot on the
# bay's floor and its top at the bay's lintel; three of each, dealt over the bays (eve27.store_walls):
#   1 the fitters' shop     AJEVF1..AJEVF3: a workbench across the bay with a vice, and over it a tool board, every
#                           tool hung in its painted outline (an outline or two empty)
#   2 the reading carrels   AJEVC1..AJEVC3: a writing desk across the bay, a green-shaded lamp lit, a blotter, and over
#                           it a short shelf of a few books
# and the things of the hall that each idea brings (STORE_ART, after ART's frames; placed by eve27.g6).
BACK_W, BACK_H = 128, 72
STEEL_D = (96, 98, 96)
HANDLE = (150, 104, 58)


def back_ground():
    """The room's own wall as the bays' side walls show it: AR (look 3), rows 184..255, tiled to 128."""
    ar = GI.wall(3, "AR")
    im = Img(BACK_W, BACK_H)
    for y in range(BACK_H):
        for x in range(BACK_W):
            im.px[y * BACK_W + x] = list(ar.px[(256 - BACK_H + y) * 64 + x % 64])
    return im


def shadow_under(im, x1, x2, y1, y2, f=0.45):
    for y in range(y1, y2):
        for x in range(x1, x2):
            p = im.px[y * im.w + x]
            im.px[y * im.w + x] = list(shade(p[:3], f)) + [255]


# the tools of the board: each a list of rects (x1, y1, x2, y2, colour) from its own top left
def t_saw(flip=False):
    r = []
    for k in range(26):                                         # the blade, tapering from the handle
        h = 8 - k * 4 // 26
        r.append((8 + k, 1, 9 + k, 1 + h, shade(STEEL, 1.08 if k % 6 else 0.95)))
    r.append((8, 8, 34, 9, STEEL_D))                            # (the teeth's edge: drawn over below)
    r += [(0, 0, 9, 10, HANDLE), (3, 3, 6, 7, (60, 44, 30))]      # the handle and its grip hole
    if flip:
        r = [(35 - x2, y1, 35 - x1, y2, c) for x1, y1, x2, y2, c in r]
    return r


def t_plane():
    return [(0, 3, 18, 8, (54, 60, 72)), (0, 7, 18, 8, (36, 40, 48)), (13, 0, 17, 4, HANDLE), (2, 1, 5, 4, HANDLE),
            (8, 2, 10, 4, (40, 40, 40))]


def t_chisel(w=2):
    return [(0, 0, 4, 8, HANDLE), (0, 8, 4, 9, BRASS), (2 - w // 2, 9, 2 - w // 2 + w, 18, STEEL),
            (2 - w // 2, 17, 2 - w // 2 + w, 18, (220, 222, 216))]


def t_hammer():
    return [(0, 0, 10, 3, STEEL_D), (0, 0, 10, 1, STEEL), (8, 3, 10, 4, STEEL_D), (4, 3, 6, 18, HANDLE)]


def t_clamp():
    c = (52, 64, 120)                                           # a blue-painted G-clamp, its screw bright
    return [(0, 0, 9, 2, c), (0, 0, 2, 13, c), (0, 11, 9, 13, c), (6, 2, 8, 11, STEEL), (3, 5, 10, 6, STEEL_D)]


def t_brace():
    s = (70, 72, 74)
    return [(4, 0, 9, 3, HANDLE), (6, 3, 7, 6, s), (6, 5, 11, 6, s), (10, 6, 11, 12, s), (9, 8, 12, 12, HANDLE),
            (6, 12, 11, 13, s), (6, 13, 7, 17, s), (5, 17, 8, 21, (60, 60, 56))]


def t_square():
    return [(0, 0, 3, 14, (120, 86, 52)), (3, 11, 14, 13, STEEL), (0, 0, 3, 1, BRASS)]


def hang(im, x, y, tool, there=True, line_c=RED, ground=None):
    """A tool on the board at (x, y): its outline painted 1 round it, the tool in it (there) or the outline empty."""
    for x1, y1, x2, y2, _ in tool:
        im.rect(x + x1 - 1, y + y1 - 1, x + x2 + 1, y + y2 + 1, line_c)
    for x1, y1, x2, y2, c in tool:
        im.rect(x + x1, y + y1, x + x2, y + y2, c if there else ground)
    if there:                                                   # its hook
        im.set(x + (tool[0][0] + tool[0][2]) // 2, y - 2, (40, 40, 38))


BOARDS = (      # the tool boards: (tool, x, y, there) on a board from (8, 2) to (122, 30); every outline apart
    ((t_saw(), 13, 5, True), (t_plane(), 13, 19, True), (t_clamp(), 37, 16, True), (t_brace(), 53, 5, True),
     (t_chisel(4), 70, 6, True), (t_chisel(3), 77, 6, True), (t_chisel(2), 84, 6, False), (t_chisel(2), 91, 6, True),
     (t_hammer(), 99, 6, True)),
    ((t_brace(), 13, 5, True), (t_hammer(), 29, 6, True), (t_hammer(), 43, 6, True), (t_saw(True), 57, 4, False),
     (t_saw(True), 57, 17, True), (t_chisel(4), 97, 6, True), (t_chisel(3), 104, 6, True), (t_clamp(), 111, 6, True)),
    ((t_saw(), 12, 4, True), (t_saw(), 12, 17, True), (t_clamp(), 52, 4, True), (t_clamp(), 65, 4, False),
     (t_clamp(), 78, 4, True), (t_plane(), 52, 20, True), (t_plane(), 73, 20, True), (t_hammer(), 96, 6, True),
     (t_chisel(3), 109, 6, True), (t_chisel(2), 115, 6, False)),
)


def fitters_back(v):
    """AJEVF<v+1>: a fitter's work bay's back wall (128 by 72): the room's own wall and on it the tool board, each
    tool in its painted outline (v: which board). The bench stands in front of it as a body (BODY, eve27.bench)."""
    im = back_ground()
    gx1, gy1, gx2, gy2 = 8, 2, 122, 30
    ground = (204, 200, 176)
    board(im, gx1, gy1, gx2, gy2, ground=ground, seed=3110 + v)
    for tool, x, y, there in BOARDS[v]:
        hang(im, x, y, tool, there, ground=shade(ground, 0.92))
    im.noise(2, 3140 + v)
    return im


# --- idea 1's workbench as a body (eve27.bench places it; tools/store27.zs: AjarStore27, ...Wall, ...Flat) ---------
BENCH_W, BENCH_D, BENCH_H = 112, 26, 28      # its length along the back wall, its depth, the top's height over the floor
LEG = 6


def wood_rect(im, x1, y1, x2, y2, c=WOOD, seed=0, a=4):
    im.rect(x1, y1, x2, y2, c)
    grain(im, x1, y1, x2, y2, a, seed)


def n_bench_top(v):
    """The top, lying flat (BENCH_W by BENCH_D; its row 0 the edge at the back wall): four planks along its length,
    worn and stained, and what lies flat on it: shavings and a rule (0), a saw laid down (1), a square and pencil
    shavings (2)."""
    w, d = BENCH_W, BENCH_D
    im = spr(w, d)
    rnd = random.Random(3400 + v)
    pl = [0, 6, 13, 20, d]
    for k in range(4):
        c = shade(WOOD, (1.18, 1.1, 1.22, 1.08)[k])
        im.rect(0, pl[k], w, pl[k + 1], c)
        im.rect(0, pl[k + 1] - 1, w, pl[k + 1], shade(WOOD, 0.7))       # the joint
    grain(im, 0, 0, w, d, 5, 3401 + v)
    for _ in range(4):                                                  # stains, a burn
        blot(im, rnd.randrange(8, w - 8), rnd.randrange(4, d - 4), rnd.randrange(3, 7), (70, 52, 34), 0.3)
    for x in (2, w - 3):                                                # the ends' grain
        im.rect(x, 0, x + 1, d, shade(WOOD, 0.8))
    if v == 0:
        for k in range(9):
            x, y = rnd.randrange(30, 70), rnd.randrange(8, 22)
            im.rect(x, y, x + 3, y + 1, (232, 204, 150))
            im.set(x + 3, y + 1, (232, 204, 150))
        im.rect(76, 15, 104, 17, (220, 196, 110))                        # a folding rule
        for x in range(78, 104, 3):
            im.set(x, 15, INK)
    elif v == 1:
        for k in range(24):                                             # a saw laid down
            im.rect(40 + k, 12, 41 + k, 18 - k // 6, STEEL)
        im.rect(64, 12, 72, 19, HANDLE)
        im.rect(66, 14, 69, 17, (60, 44, 30))
    else:
        im.rect(20, 8, 23, 22, (120, 86, 52))                           # a square
        im.rect(23, 19, 38, 21, STEEL)
        for k in range(6):
            im.set(rnd.randrange(50, 80), rnd.randrange(6, 20), (226, 196, 140))
        im.rect(84, 10, 96, 11, (60, 110, 60))                          # a pencil
    return im


def legs_rail(im, xs, rail_y, h):
    for x in xs:                                                        # square legs, lit on one side
        im.rect(x, 0, x + LEG, h, shade(WOOD, 0.85))
        im.rect(x, 0, x + 2, h, shade(WOOD, 1.0))
        im.rect(x + LEG - 1, 0, x + LEG, h, shade(WOOD, 0.6))
    im.rect(xs[0], rail_y, xs[-1] + LEG, rail_y + 3, shade(WOOD, 0.78))   # the stretcher
    im.rect(xs[0], rail_y, xs[-1] + LEG, rail_y + 1, shade(WOOD, 0.95))


def n_bench_front():
    """The front, upright at the top's front edge (BENCH_W by BENCH_H): the top's thick edge, an apron under it, the
    two front legs to the floor, a low stretcher; clear between the legs."""
    w, h = BENCH_W, BENCH_H
    im = spr(w, h)
    legs_rail(im, (0, w - LEG), h - 7, h)
    im.rect(0, 0, w, 4, shade(WOOD, 1.12))                              # the top's edge (4 thick)
    im.rect(0, 0, w, 1, shade(WOOD, 1.35))
    im.rect(0, 3, w, 4, WOOD_D)
    im.rect(LEG, 4, w - LEG, 9, shade(WOOD, 0.8))                       # the apron
    im.rect(LEG, 8, w - LEG, 9, shade(WOOD, 0.5))
    grain(im, 0, 0, w, h, 3, 3411)
    return im


def n_bench_back():
    """The back legs and their stretcher (BENCH_W by BENCH_H), upright against the back wall."""
    w, h = BENCH_W, BENCH_H
    im = spr(w, h)
    legs_rail(im, (0, w - LEG), h - 7, h)
    im.rect(LEG, 4, w - LEG, 8, shade(WOOD, 0.62))                      # the back apron, in the top's shade
    grain(im, 0, 0, w, h, 3, 3412)
    return im


def n_bench_end():
    """An end (BENCH_D by BENCH_H): the top's end grain, a leg at each corner, the end rail, a lower rail."""
    w, h = BENCH_D, BENCH_H
    im = spr(w, h)
    legs_rail(im, (0, w - LEG), h - 7, h)
    im.rect(0, 0, w, 4, shade(WOOD, 0.98))
    im.rect(0, 0, w, 1, shade(WOOD, 1.25))
    for x in range(1, w, 5):                                            # the planks' ends
        im.rect(x, 1, x + 1, 4, shade(WOOD, 0.62))
    im.rect(LEG, 4, w - LEG, 10, shade(WOOD, 0.74))
    grain(im, 0, 0, w, h, 3, 3413)
    return im


def n_bench_shelf():
    """The low shelf between the legs, lying flat (BENCH_W - 2 LEG by BENCH_D - 6): boards with gaps."""
    w, d = BENCH_W - 2 * LEG, BENCH_D - 6
    im = spr(w, d)
    for y0 in (0, 7, 14):
        im.rect(0, y0, w, y0 + 6, shade(WOOD, 0.9))
        im.rect(0, y0 + 5, w, y0 + 6, shade(WOOD, 0.6))
    grain(im, 0, 0, w, d, 4, 3414)
    return im


def n_vice():
    """A fitter's vice in its blue-grey paint, seen from the front: the two jaws with their steel faces, the slide
    and the body under them, the screw coming out to the eye with its tommy bar across."""
    im = spr(18, 13)
    body_c = (70, 84, 104)
    im.rect(1, 0, 8, 6, body_c)                                         # the fixed jaw and the moving jaw
    im.rect(10, 0, 17, 6, body_c)
    im.rect(1, 0, 8, 1, (190, 192, 188))                                # their steel faces' tops
    im.rect(10, 0, 17, 1, (190, 192, 188))
    im.rect(7, 1, 8, 6, (150, 152, 150))
    im.rect(10, 1, 11, 6, (150, 152, 150))
    im.rect(3, 6, 15, 11, shade(body_c, 0.8))                           # the body and its foot
    im.rect(2, 11, 16, 13, shade(body_c, 0.6))
    im.rect(8, 6, 10, 9, (40, 40, 40))                                  # the screw's boss
    im.rect(0, 7, 18, 8, STEEL)                                         # the tommy bar across
    im.set(0, 6, STEEL); im.set(17, 8, STEEL)
    return im


def n_mallet():
    """A mallet standing on its head."""
    im = spr(12, 18)
    im.rect(1, 11, 11, 18, (120, 90, 58))
    im.rect(1, 11, 11, 12, (150, 116, 78))
    im.rect(5, 0, 7, 11, HANDLE)
    return im


def n_plane():
    """A smoothing plane, on its side to the eye: its iron body, the wooden tote and knob."""
    im = spr(20, 10)
    im.rect(0, 5, 20, 10, (54, 60, 72))
    im.rect(0, 9, 20, 10, (36, 40, 48))
    im.rect(14, 1, 18, 6, HANDLE)
    im.rect(2, 2, 5, 6, HANDLE)
    im.rect(8, 2, 11, 6, (40, 40, 40))
    return im


def n_gluepot():
    """A glue pot: black iron, its brush standing in it."""
    im = spr(10, 14)
    im.rect(1, 5, 9, 14, (40, 38, 34))
    im.rect(0, 5, 10, 7, (60, 56, 50))
    im.rect(6, 0, 8, 6, HANDLE)
    im.rect(2, 7, 8, 9, (150, 110, 50))
    return im


def n_timber_stack():
    """A short stack of timber, sawn ends to the eye."""
    im = spr(30, 12)
    rnd = random.Random(3421)
    for k, y in enumerate((8, 4, 0)):
        c = shade(WOOD, rnd.uniform(1.0, 1.25))
        x0 = rnd.randrange(0, 4)
        im.rect(x0, y, 30 - rnd.randrange(0, 4), y + 4, c)
        im.rect(x0, y, x0 + 30 - 8, y + 1, shade(c, 1.2))
    return im


def n_parts_box():
    """A wooden box of parts under the bench, its stencil."""
    im = spr(30, 13)
    im.rect(0, 1, 30, 13, (128, 96, 64))
    im.rect(0, 1, 30, 2, (160, 124, 84))
    im.rect(0, 12, 30, 13, (90, 66, 44))
    for x in (3, 9, 15, 21):
        im.rect(x, 0, x + 3, 2, STEEL)
    stencil(im, "B4", 9, 4, RED, seed=3130)
    return im


def n_offcuts():
    """Offcuts standing in a crate under the bench."""
    im = spr(32, 16)
    rnd = random.Random(3431)
    for k in range(6):
        x = 2 + k * 5
        top = rnd.randrange(0, 5)
        im.rect(x, top, x + 4, 16, shade(WOOD, rnd.uniform(0.95, 1.25)))
        im.rect(x, top, x + 4, top + 1, shade(WOOD, 1.35))
    im.rect(0, 9, 32, 16, (110, 82, 54))
    im.rect(0, 9, 32, 10, (140, 108, 72))
    return im


def n_drawer_bank():
    """A khaki steel drawer bank under the bench: three drawers, brass pulls, pale labels."""
    im = spr(40, 22)
    khaki_box(im, 0, 0, 40, 22, seed=3131)
    for y in (2, 9, 16):
        im.frame(2, y, 38, y + 6, KHAKI_D, 1)
        im.rect(17, y + 2, 23, y + 3, BRASS)
        im.rect(5, y + 2, 12, y + 4, PALE)
    return im


BODY = [        # sprite AJES, frame by this order (tools/store27.zs); kind: flat (its middle at its point), wall, free
    ("top1", lambda: n_bench_top(0), "flat"), ("top2", lambda: n_bench_top(1), "flat"),
    ("top3", lambda: n_bench_top(2), "flat"), ("front", n_bench_front, "wall"), ("back", n_bench_back, "wall"),
    ("end", n_bench_end, "wall"), ("shelf", n_bench_shelf, "flat"), ("vice", n_vice, "free"),
    ("mallet", n_mallet, "free"), ("plane", n_plane, "free"), ("gluepot", n_gluepot, "free"),
    ("timber", n_timber_stack, "free"), ("partsbox", n_parts_box, "free"), ("offcuts", n_offcuts, "free"),
    ("drawers", n_drawer_bank, "free"),
]
BODY_OF = {k: i for i, (k, _, _) in enumerate(BODY)}
_BODY = {}


def body(key):
    if key not in _BODY:
        _BODY[key] = dict((k, f) for k, f, _ in BODY)[key]()
    return _BODY[key]


STORE_ZS = {1: "store27.zs"}            # (tools/): the store's own zscript, in the package only for its idea
STORE_EDNUMS = {"free": 20310, "wall": 20311, "flat": 20312}


def carrel_back(v):
    """AJEVC<v+1>: a reading carrel's back wall (128 by 72): a writing desk across it, a blotter and a book open on
    it, a green-shaded lamp lit, and over it a short shelf of a few books (v: which end the lamp, the shelf, what lies
    on the desk)."""
    im = back_ground()
    rnd = random.Random(3200 + v)
    top = 42                                                    # the desk's front edge: 29 over the floor
    lx = (96, 18, 100)[v]                                       # the lamp's middle
    # the lamp's light on the wall over the desk
    for y in range(4, top):
        for x in range(0, BACK_W):
            d = math.hypot((x - lx) / 1.6, y - top + 4)
            if d < 40:
                blend(im, x, y, (255, 236, 170), 0.22 * (1 - d / 40))
    # the shelf: a plank on two iron brackets, a few books, one leaning, a bookend
    sx1, sx2 = ((14, 66), (54, 108), (20, 62))[v]
    sy = 20
    books = []
    x = sx1 + 2
    for k in range((7, 6, 5)[v]):
        w, h = rnd.choice((3, 4, 4, 5)), rnd.randrange(11, 15)
        c = shade(rnd.choice(((110, 40, 36), (52, 78, 62), (120, 84, 50), (40, 52, 84), (150, 120, 80))),
                  rnd.uniform(0.85, 1.1))
        books.append((x, w, h, c))
        x += w + (1 if rnd.random() < 0.8 else 2)
    for bx, w, h, c in books:
        im.rect(bx, sy - h, bx + w, sy, c)
        im.rect(bx, sy - h, bx + 1, sy, shade(c, 0.7))
        im.rect(bx + 1, sy - h + 2, bx + w - 1, sy - h + 3, GI.GILT)
        im.rect(bx + 1, sy - 4, bx + w - 1, sy - 3, GI.GILT)
    lean = x + 1                                                # one leaning on the last
    for k in range(12):
        im.rect(lean + k // 3, sy - k - 1, lean + k // 3 + 4, sy - k, (96, 70, 44))
    im.rect(sx2 - 6, sy - 9, sx2 - 4, sy, (60, 60, 56))         # a bookend
    im.rect(sx1, sy, sx2, sy + 3, WOOD)
    im.rect(sx1, sy, sx2, sy + 1, shade(WOOD, 1.3))
    for bx in (sx1 + 4, sx2 - 7):
        im.rect(bx, sy + 3, bx + 2, sy + 9, (54, 54, 50))
        im.rect(bx, sy + 3, bx + 5, sy + 4, (54, 54, 50))
    # the desk: its top seen a little from above, the blotter and a book on it, the apron's two drawers, its legs
    shadow_under(im, 0, BACK_W, top + 4, BACK_H, 0.45)
    im.rect(2, top - 5, 126, top, shade(WOOD, 1.2))
    im.rect(2, top - 5, 126, top - 4, shade(WOOD, 1.05))
    bx1 = (30, 44, 34)[v]
    im.rect(bx1, top - 4, bx1 + 50, top - 1, (46, 84, 60))      # the blotter, its leather corners
    im.rect(bx1 + 3, top - 4, bx1 + 47, top - 1, (226, 222, 206))
    for cx in (bx1, bx1 + 47):
        im.rect(cx, top - 4, cx + 3, top - 1, (90, 54, 40))
    if v != 1:                                                  # an open book on it
        im.rect(bx1 + 10, top - 4, bx1 + 34, top - 2, (238, 234, 220))
        im.rect(bx1 + 21, top - 4, bx1 + 23, top - 2, (150, 130, 110))
    else:                                                       # a pile of papers, a pen
        im.rect(bx1 + 8, top - 5, bx1 + 30, top - 2, PAPER)
        im.rect(bx1 + 34, top - 3, bx1 + 44, top - 2, INK)
    if v == 2:                                                  # an inkstand
        im.rect(14, top - 6, 26, top - 2, (58, 46, 36))
        im.rect(16, top - 9, 19, top - 6, (40, 40, 60))
        im.rect(21, top - 9, 24, top - 6, (40, 40, 60))
    im.rect(0, top, 128, top + 4, WOOD)                         # the front edge, the apron
    im.rect(0, top, 128, top + 1, shade(WOOD, 1.3))
    im.rect(6, top + 4, 122, top + 10, shade(WOOD, 0.85))
    for dx in (14, 82):
        im.frame(dx, top + 5, dx + 32, top + 10, WOOD_D, 1)
        im.rect(dx + 15, top + 7, dx + 17, top + 8, BRASS)
    for x in (6, 116):                                          # turned legs
        for y in range(top + 10, BACK_H):
            f = 0.75 + 0.2 * math.sin((y - top) * 0.7)
            im.rect(x, y, x + 6, y + 1, shade(WOOD, f))
            im.rect(x, y, x + 1, y + 1, shade(WOOD, f * 1.2))
    grain(im, 0, top - 5, 128, top + 10, 3, 3210 + v)
    # the lamp: a brass foot, its stem, the green shade, its light on the desk
    im.rect(lx - 5, top - 7, lx + 5, top - 4, BRASS_D)
    im.rect(lx - 4, top - 8, lx + 4, top - 7, BRASS)
    im.rect(lx - 1, top - 20, lx + 1, top - 8, BRASS)
    for k, y in enumerate(range(top - 26, top - 19)):           # the shade, widening down
        w = 6 + k
        im.rect(lx - w, y, lx + w, y + 1, shade((52, 112, 70), 0.8 + 0.06 * k))
    im.rect(lx - 13, top - 20, lx + 13, top - 19, (255, 240, 180))
    for y in range(top - 19, top - 4):
        for x in range(lx - 12 - (y - top + 19) // 2, lx + 13 + (y - top + 19) // 2):
            blend(im, x, y, (255, 236, 170), 0.10)
    im.noise(2, 3240 + v)
    return im


def n_trestles():
    """The fitters' trestles: two trestles of wood, splayed legs, a plank across them, a length of timber clamped
    on it and a saw lying by it."""
    im = spr(104, 40)
    for x0 in (8, 72):
        im.rect(x0, 8, x0 + 24, 12, WOOD)                       # the trestle's beam
        im.rect(x0, 8, x0 + 24, 9, shade(WOOD, 1.25))
        for k in range(28):                                     # its splayed legs, an A at each end
            y = 12 + k
            im.rect(x0 + 1 - k // 4, y, x0 + 4 - k // 4, y + 1, shade(WOOD, 0.85))
            im.rect(x0 + 20 + k // 4, y, x0 + 23 + k // 4, y + 1, shade(WOOD, 0.85))
        im.rect(x0 - 4, 28, x0 + 28, 30, WOOD_D)
    im.rect(0, 2, 104, 8, shade(WOOD, 1.12))                    # the plank
    im.rect(0, 2, 104, 3, shade(WOOD, 1.35))
    im.rect(0, 7, 104, 8, WOOD_D)
    im.rect(30, 0, 84, 2, shade(WOOD, 1.25))                    # timber on it
    im.rect(60, -0, 66, 12, (52, 64, 120))                      # a clamp on it
    im.rect(62, 12, 64, 15, STEEL)
    grain(im, 0, 0, 104, 40, 3, 3301)
    return im, 0


def n_timber_rack():
    """A timber rack against a wall: two khaki steel uprights, arms out from them, lengths of timber lying on the
    arms, offcuts standing at its foot."""
    im = spr(124, 116)
    rnd = random.Random(3311)
    for x in (10, 108):
        im.rect(x, 0, x + 5, 116, KHAKI)
        im.rect(x, 0, x + 1, 116, KHAKI_L)
    for y in (22, 46, 70):
        for x in (8, 106):
            im.rect(x, y, x + 10, y + 3, KHAKI_D)
        n = rnd.randrange(2, 5)
        for k in range(n):
            x1 = rnd.randrange(0, 8)
            x2 = 124 - rnd.randrange(0, 20)
            c = shade(WOOD, rnd.uniform(0.9, 1.25))
            yy = y - 4 * (k + 1)
            im.rect(x1, yy, x2, yy + 4, c)
            im.rect(x1, yy, x2, yy + 1, shade(c, 1.2))
            im.rect(x2 - 2, yy, x2, yy + 4, shade(c, 0.75))     # the sawn end
    for k in range(7):                                          # offcuts standing at its foot
        x = 24 + k * 11 + rnd.randrange(0, 4)
        h = rnd.randrange(18, 34)
        c = shade(WOOD, rnd.uniform(0.85, 1.2))
        im.rect(x, 116 - h, x + 6, 116, c)
        im.rect(x, 116 - h, x + 6, 116 - h + 1, shade(c, 1.3))
    stencil(im, "TIMBER", 30, 82, RED, seed=3312)
    grain(im, 0, 0, 124, 116, 3, 3313)
    return im, 0


def n_parts_trolley():
    """A parts trolley: khaki steel, two shelves of small open bins, hinges and locks in them (brass and steel), a
    pale label on each bin."""
    im = spr(64, 52)
    rnd = random.Random(3321)
    for y in (6, 26):
        for x in range(4, 50, 14):
            for k in range(12):                                 # the bin, its lipped front higher at the back
                im.rect(x, y + 4 + k, x + 12, y + 5 + k, shade(KHAKI, 0.9 + 0.01 * k))
            im.rect(x, y + 4, x + 12, y + 5, KHAKI_L)
            im.rect(x + 3, y + 9, x + 10, y + 12, PALE)
            im.set(x + 4, y + 10, INK)
            im.set(x + 6, y + 10, INK)
            for j in range(4):                                  # what sticks up out of it
                px, py = x + 1 + rnd.randrange(0, 10), y + rnd.randrange(0, 3)
                if rnd.random() < 0.5:                          # a hinge's leaf, its knuckle
                    im.rect(px, py, px + 3, py + 5, STEEL)
                    im.rect(px + 1, py, px + 2, py + 5, STEEL_D)
                else:                                           # a lock's brass case
                    im.rect(px, py + 1, px + 4, py + 4, BRASS)
                    im.set(px + 2, py + 2, BRASS_D)
    for y in (21, 41):
        im.rect(1, y, 63, y + 3, KHAKI)
        im.rect(1, y, 63, y + 1, KHAKI_L)
    legs(im, (2, 60), 0, 48)
    im.rect(0, 0, 64, 2, KHAKI)
    for x in (3, 57):
        im.disc(x + 2, 49, 2.5, (36, 36, 34))
    return im, 0


def n_notice_tools():
    """The fitters' notice: NOTICE in a red band, RETURN TOOLS / TO THE BOARD."""
    im = spr(92, 40)
    board(im, 1, 1, 89, 37, seed=3331)
    im.rect(4, 4, 86, 14, RED)
    words(im, "NOTICE", 45, 7, PALE, 1)
    lines(im, ["RETURN TOOLS", "TO THE BOARD"], 45, 19, INK, 1)
    return im, 56


def n_notice_silence():
    """The reading side's notice: SILENCE, large in red on a pale board."""
    im = spr(100, 30)
    board(im, 1, 1, 97, 27, seed=3341)
    words(im, "SILENCE", 49, 9, RED, 2)
    return im, 64


def n_stool():
    """A carrel's stool: a round wooden seat on three splayed legs, a ring between them."""
    im = spr(24, 24)
    im.rect(2, 0, 22, 4, shade(WOOD, 1.1))
    im.rect(2, 0, 22, 1, shade(WOOD, 1.35))
    im.rect(2, 3, 22, 4, WOOD_D)
    for k in range(20):
        y = 4 + k
        im.rect(4 - k // 8, y, 6 - k // 8, y + 1, shade(WOOD, 0.85))
        im.rect(18 + k // 8, y, 20 + k // 8, y + 1, shade(WOOD, 0.85))
        im.rect(11, y, 13, y + 1, shade(WOOD, 0.75))
    im.rect(4, 15, 20, 16, WOOD_D)
    return im, 0


STORE_ART = {
    1: [("trestles", n_trestles), ("timberrack", n_timber_rack), ("partstrolley", n_parts_trolley),
        ("plate_fitters", lambda: n_plate("FITTERS", sc=2)), ("notice_tools", n_notice_tools)],
    2: [("stool", n_stool), ("notice_silence", n_notice_silence)],
}
STORE_BACKS = {1: ("AJEVF1", "AJEVF2", "AJEVF3"), 2: ("AJEVC1", "AJEVC2", "AJEVC3")}
STORE_DRAW = {1: fitters_back, 2: carrel_back}


def make(out):
    """Every thing's sprite, the three textures and the flat (always in the package: nothing shows them unless the
    eve's things are switched on, tools/eve27.py); and the store's idea's art when it is not 0 (eve27.store())."""
    import eve27
    for i, (key, _) in enumerate(art()):
        im, base = painted(key)
        if key in TEX_FINDS:                                    # D: drawn round id's pictures (TEXTURES: id_textures)
            out[f"patches/{TEX_FINDS[key]}1.png"] = im.png()
            if key in FRONTS:
                out[f"patches/{TEX_FINDS[key]}2.png"] = FRONTS[key]().png()
            continue
        out[f"sprites/{sprite_name(i)}.png"] = im.png(grab=(im.w // 2, im.h // 2) if key in FLAT else (im.w // 2, im.h))
    out["textures/AJEVHO.png"] = hoist().png()
    out["textures/AJEVD1.png"] = depth(True).png()
    out["textures/AJEVD2.png"] = depth(False).png()
    out["textures/AJEVSC.png"] = gallery_scale().png()
    out["flats/AJEVKR.png"] = roof_light_pane().png()
    idea = eve27.store()
    for v, nm in enumerate(STORE_BACKS.get(idea, ())):
        out[f"textures/{nm}.png"] = STORE_DRAW[idea](v).png()
    if idea in STORE_ZS:                # idea 1's bench: its sprites, zscript and editor numbers (build.py adds the "+")
        import os
        for i, (key, _, kind) in enumerate(BODY):
            im = body(key)
            out[f"sprites/AJES{chr(65 + i)}0.png"] = im.png(grab=(im.w // 2, im.h // 2 if kind == "flat" else im.h))
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), STORE_ZS[idea])) as f:
            out["zscript/store27.zs"] = f.read()
        out["zscript.zs+"] = '#include "zscript/store27.zs"\n'
        out["mapinfo.txt+"] = ("\n// MAP27's store, idea 1: the bench's sprites (tools/store27.zs, tools/gfx_eve27.py)\n"
                               "DoomEdNums\n{\n" + "".join(f"\t{n} = AjarStore27{dict(free='', wall='Wall', flat='Flat')[k]}\n"
                                                         for k, n in STORE_EDNUMS.items()) + "}\n")
    out["patches/AJEVGA.png"] = gauges().png()                  # B: The Chasm's door's gauges (AJHG, AJHHG6)
    if "textures.txt" in out:
        out["textures.txt"] = out["textures.txt"] + gauge_textures().encode() + id_textures().encode()


if __name__ == "__main__":
    # swatches: python3 tools/gfx_eve27.py <dir>
    import os
    import sys
    d = sys.argv[1]
    os.makedirs(d, exist_ok=True)
    o = {}
    make(o)
    for k, data in o.items():
        nm = os.path.basename(k)
        key = next((a for i, (a, _) in enumerate(art()) if sprite_name(i) + ".png" == nm), None)
        with open(os.path.join(d, (f"{frame_of(key):03d}_{key}" if key else nm[:-4]) + ".png"), "wb") as f:
            f.write(data if isinstance(data, bytes) else data.encode())
