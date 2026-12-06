"""MAP27's eve: its own things, the art (tools/eve27.py places them; src/zscript/eve27.zs shows them; PLAN.md, "MAP27:
the eve's own things, the board (built 2026-12-06)").

The eve is Refueling Base in the Institute's look 3, MAP11's Post Box, whose walls, floors and ceilings are not up for
choice. What is drawn here stands in front of them and hangs on them, in Post Box's manner: khaki steel, brown wood,
brown lino, pale boards in a thin dark frame, red stencils, yellowed paper, rust run from a screw.

Most of it is the Institute's own, reused as it was drawn for maps 11 to 19 (CUT: a picture of gfx_institute.py,
gfx_institute2.py or gfx_look17_4.py drawn twice, on two plain grounds, and cut out where the two differ: the
picture's own pixels and nothing of the wall it was painted on; FRONT: a piece of furniture's side, drawn for
MAP11 or MAP18 as a texture, stood up as a thing). Only what no level has is drawn new (NEW).

Every thing is a frame of the sprites AJEA, AJEB, AJEC, AJED (26 frames each, in ART's order: eve27.zs SPRS); its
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
"""
import math
import random

import gfx_institute as GI
import gfx_institute2 as GI2
import gfx_look17_4 as L4
from gfx import Img, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot
from gfx_look17_4 import (FRAME, INK, KHAKI, KHAKI_D, KHAKI_L, LINO, PALE, PAPER, RED, SHADOW, WOOD, WOOD_D, board,
                          khaki_box, lines, paper, stencil, words)

SPRS = ("AJEA", "AJEB", "AJEC", "AJED")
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
FRAME_OF = {k: i for i, (k, _) in enumerate(ART)}
assert len(ART) <= 26 * len(SPRS), len(ART)


def sprite_name(i):
    return f"{SPRS[i // 26]}{chr(65 + i % 26)}0"


_CACHE = {}


def painted(key):
    """(Img, base) of a thing (drawn once a build)."""
    if key not in _CACHE:
        _CACHE[key] = dict(ART)[key]()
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


def make(out):
    """Every thing's sprite, the three textures and the flat (always in the package: nothing shows them unless the
    eve's things are switched on, tools/eve27.py)."""
    for i, (key, _) in enumerate(ART):
        im, base = painted(key)
        out[f"sprites/{sprite_name(i)}.png"] = im.png(grab=(im.w // 2, im.h))
    out["textures/AJEVHO.png"] = hoist().png()
    out["textures/AJEVD1.png"] = depth(True).png()
    out["textures/AJEVD2.png"] = depth(False).png()
    out["textures/AJEVSC.png"] = gallery_scale().png()
    out["flats/AJEVKR.png"] = roof_light_pane().png()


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
        key = next((a for i, (a, _) in enumerate(ART) if sprite_name(i) + ".png" == nm), None)
        with open(os.path.join(d, (f"{FRAME_OF[key]:03d}_{key}" if key else nm[:-4]) + ".png"), "wb") as f:
            f.write(data)
