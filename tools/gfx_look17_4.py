"""MAP17's and MAP18's look 4, "Its own things" (tools/look17.py, gfx_look17.py: the slots this fills).

A keeping look (KEEP): the Institute's look, MAP11's Post Box, is not up for choice (Vadim, 2026-12-04): its walls,
floors, ceilings, names over ways, door faces, pictogram plates and MAP11's own pictures stay as built. What is the
level's own stands and hangs in front of them, in Post Box's manner and materials: notices typed or stencilled in
red or black on a pale board in a thin dark frame, charts on yellowed paper, khaki steel cabinets, brown wood, brown
lino, red stencils, rust run from a screw. No clock shows anything but a quarter to twelve; no fact of the puzzle
is shown (no door's colour, no order, no stamp; BAY 105 is the dispatcher's board's number for the bay).

MAP17, the goods dispatch: GOODS INWARDS and MIND THE BELT in the hall, DANGER / KEEP CLEAR OF THE PRESS in the press
hall (the level's loudest notice), a FURNACE TEMP chart in the kiln, the stencil bench in labelling, the
weighbridge's dial cabinet and BAY 105 in the wing, lockers in the two closets; the wing's racks khaki steel with
cartons on pallets.
MAP18, the clock department: PASSES MUST BE SHOWN in the yard, the time clock between its card racks in the
entrance, a chart recorder in the regulator room, CAUTION / TESTS IN PROGRESS in the delay hall, SAFETY FIRST in the
north corridor, OUTPUT against a NORM in the drawing office, a goggles notice in the workshop, the SHIFT ROTA in the
canteen, BOILER HOUSE in the boiler room; furniture: the regulator room's khaki cabinet, the archives' shelving with
box files, the drawing office's plan chests, the workshop's machines, the cellar's drums, the stores' shelving with
cartons, the boilers.
"""
import math
import random

import gfx_institute as GI
import look17
from gfx import Img, shade, text
from gfx_bus import blend, mix
from gfx_cinema import blot
from gfx_clockdept import dial

NAME = "Its own things"
KEEP = True

KHAKI = GI.KHAKI                    # (112, 116, 94): the Institute's steel
KHAKI_D, KHAKI_L = shade(KHAKI, 0.62), shade(KHAKI, 1.32)
WOOD, WOOD_D = (128, 104, 74), (88, 68, 46)
LINO = GI.LINO                      # (112, 78, 54)
RED = GI.RED                        # (170, 44, 36): the Institute's stencils
INK = (30, 30, 30)
PALE = (222, 216, 190)              # a sign's ground (gfx_institute.PLATE[3])
PAPER = (214, 204, 170)             # yellowed paper
FRAME = (90, 84, 70)                # a board's thin frame (gfx_institute's plates)
SHADOW = (40, 38, 34)
CARTON = (160, 128, 88)


def _h(*k):
    """A fixed number in 0..1 from the numbers k (the same every build)."""
    return random.Random(sum(v * 7919 ** i for i, v in enumerate(k))).random()


def grain(im, x1, y1, x2, y2, a=3, seed=0):
    """Noise on a part of the picture only (the wall around it stays the wall as built, pixel for pixel)."""
    rnd = random.Random(seed)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            p = im.px[y * im.w + x]
            d = rnd.randint(-a, a)
            im.px[y * im.w + x] = [max(0, min(255, p[0] + d)), max(0, min(255, p[1] + d)), max(0, min(255, p[2] + d)), 255]


def words(im, s, cx, y, c, sc=1):
    """A line of capitals centred at cx, its top at y (gfx.text's face: no Q)."""
    text(im, s, cx - (len(s) * 6 * sc - sc) // 2, y, c, sc)


def lines(im, ls, cx, y, c, sc=1, gap=3):
    for k, s in enumerate(ls):
        words(im, s, cx, y + k * (5 * sc + gap), c, sc)
    return y + len(ls) * (5 * sc + gap) - gap


def stripes(im, x1, y1, x2, y2, a=RED, b=PALE, w=5):
    """Diagonal stripes, red and pale: the Institute's way of saying 'mind' (no yellow in Post Box)."""
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            im.set(x, y, a if (x + y) // w % 2 else b)


def board(im, x1, y1, x2, y2, ground=PALE, seed=0, screws=True):
    """A pale board on the wall in a thin dark frame: its shadow, a stain or two, screws at its corners and rust run
    from the lower ones."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, SHADOW)
    im.rect(x1, y1, x2, y2, ground)
    rnd = random.Random(seed + 11)
    for _ in range(2):
        blot(im, rnd.randrange(x1 + 4, x2 - 4), rnd.randrange(y1 + 4, max(y1 + 5, y2 - 4)), rnd.randrange(4, 9),
             (176, 160, 116), 0.22)
    grain(im, x1, y1, x2, y2, 3, seed)
    im.frame(x1, y1, x2, y2, FRAME, 1)
    if screws:
        for sx, sy in ((x1 + 2, y1 + 2), (x2 - 3, y1 + 2), (x1 + 2, y2 - 3), (x2 - 3, y2 - 3)):
            im.set(sx, sy, (96, 90, 76))
        for sx in (x1 + 2, x2 - 3):                     # rust run from the lower screws, onto the wall
            ln = 6 + int(14 * _h(seed, sx))
            for k in range(ln):
                blend(im, sx, y2 - 2 + k, (120, 72, 40), 0.45 * (1 - k / ln))


def band(im, x1, y1, x2, y2, s, sc=1, ground=RED, ink=PALE):
    """A heading band across a board: pale capitals on red."""
    im.rect(x1, y1, x2, y2, ground)
    words(im, s, (x1 + x2) // 2, (y1 + y2) // 2 - (5 * sc) // 2, ink, sc)


def paper(im, x1, y1, x2, y2, c=PAPER, seed=0):
    """A sheet pinned up: yellowed, its corners curling, a drawing pin at its top."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, SHADOW)
    im.rect(x1, y1, x2, y2, c)
    rnd = random.Random(seed + 23)
    for y in range(y1, y2):                               # yellowing towards its edges
        for x in range(x1, x2):
            d = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
            if d < 4:
                blend(im, x, y, (176, 150, 96), 0.16 * (4 - d) / 4)
    blot(im, rnd.randrange(x1 + 6, x2 - 6), rnd.randrange(y1 + 6, y2 - 6), 7, (180, 160, 110), 0.2)
    grain(im, x1, y1, x2, y2, 2, seed)
    im.set(x2 - 1, y2 - 1, shade(c, 0.7))
    im.set(x2 - 2, y2 - 1, shade(c, 0.8))
    im.disc((x1 + x2) // 2, y1 + 2, 1.5, RED)


def stencil(im, s, x, y, c=RED, sc=1, seed=0, wear=0.12):
    """Stencilled capitals: the paint a little thin here and there, the stencil's bridges left as gaps."""
    tmp = Img(len(s) * 6 * sc, 5 * sc, (0, 0, 0, 0))
    text(tmp, s, 0, 0, (255, 255, 255), sc)
    for yy in range(tmp.h):
        for xx in range(tmp.w):
            if tmp.px[yy * tmp.w + xx][0] == 255:
                if sc > 1 and yy == tmp.h // 2 and xx % (6 * sc) == sc:
                    continue                            # a bridge
                blend(im, x + xx, y + yy, c, 0.5 if _h(seed, xx, yy) < wear else 0.92)


def khaki_box(im, x1, y1, x2, y2, c=KHAKI, seed=0):
    """A khaki steel case: lit top edge, dark sides, a scuff or two."""
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 1, (26, 26, 24))
    im.rect(x1, y1, x2, y2, c)
    grain(im, x1, y1, x2, y2, 3, seed)
    im.rect(x1, y1, x2, y1 + 1, shade(c, 1.35))
    im.rect(x1, y1, x1 + 1, y2, shade(c, 1.15))
    im.rect(x2 - 1, y1, x2, y2, shade(c, 0.55))
    rnd = random.Random(seed + 5)
    for _ in range(3):                                  # scuffs
        x, y = rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 3, y2 - 2)
        for k in range(rnd.randrange(2, 7)):
            blend(im, min(x2 - 2, x + k), y, shade(c, 0.55), 0.5)


# === pictures ==========================================================================================
def picture(pid, bg):
    """pid drawn on bg: the wall as built, from its ceiling to its floor (the floor at the foot)."""
    im = bg
    h, w = im.h, im.w
    eye = max(64, h - 72)                                       # about eye height
    cx = w // 2
    s = sum(ord(ch) for ch in pid) * 7
    # --- MAP17 ---------------------------------------------------------------------------------------
    if pid == "goodsin":                                        # the hall's south wall, behind the start
        x1, y1, x2, y2 = 10, eye - 62, w - 10, eye + 12
        board(im, x1, y1, x2, y2, seed=s)
        y = lines(im, ["GOODS", "INWARDS"], cx, y1 + 6, RED, 2)
        im.rect(x1 + 8, y + 4, x2 - 8, y + 5, FRAME)
        lines(im, ["ALL DELIVERIES", "TO BE BOOKED IN"], cx, y + 9, INK, 1)
    elif pid == "mindbelt":                                     # the hall, by the belt's head
        x1, y1, x2, y2 = 2, eye - 52, w - 2, eye + 2
        board(im, x1, y1, x2, y2, seed=s)
        stripes(im, x1 + 1, y1 + 1, x2 - 1, y2 - 1, w=4)
        im.rect(x1 + 4, y1 + 4, x2 - 4, y2 - 4, PALE)
        grain(im, x1 + 4, y1 + 4, x2 - 4, y2 - 4, 2, s)
        lines(im, ["MIND", "THE", "BELT"], cx, y1 + 9, RED, 2, 4)
    elif pid == "pressdanger":                                  # the press hall's south wall: the level's loudest notice
        x1, y1, x2, y2 = 6, eye - 84, w - 6, eye + 14
        board(im, x1, y1, x2, y2, seed=s)
        band(im, x1 + 3, y1 + 3, x2 - 3, y1 + 27, "DANGER", 3)
        lines(im, ["KEEP", "CLEAR OF", "THE PRESS"], cx, y1 + 36, RED, 2, 5)
        stripes(im, x1 + 3, y2 - 11, x2 - 3, y2 - 3)
    elif pid == "furnacechart":                                 # the kiln's south wall: a chart on a board (invented)
        im.rect(9, eye - 79, w - 9, eye + 15, SHADOW)
        im.rect(8, eye - 80, w - 10, eye + 14, WOOD_D)
        grain(im, 8, eye - 80, w - 10, eye + 14, 4, s)
        paper(im, 13, eye - 75, w - 15, eye + 9, seed=s)
        words(im, "FURNACE TEMP", cx - 1, eye - 69, INK, 1)
        gx1, gy1, gx2, gy2 = 26, eye - 58, w - 22, eye - 2
        for x in range(gx1, gx2 + 1, 8):
            im.rect(x, gy1, x + 1, gy2, (206, 170, 150))
        for y in range(gy1, gy2 + 1, 8):
            im.rect(gx1, y, gx2, y + 1, (206, 170, 150))
        im.rect(gx1, gy1, gx1 + 1, gy2 + 1, INK)
        im.rect(gx1, gy2, gx2 + 1, gy2 + 1, INK)
        prev = None
        for x in range(gx1 + 1, gx2):                           # the curve: up, held, let down (red ink)
            t = (x - gx1) / (gx2 - gx1)
            v = min(1, t * 2.4) * 0.82 + 0.035 * math.sin(x * 0.9) - max(0, t - 0.84) * 3.2
            y = int(gy2 - 2 - v * (gy2 - gy1 - 6))
            im.rect(x, y, x + 1, y + 2, RED)
            if prev is not None and abs(prev - y) > 1:
                im.rect(x, min(prev, y), x + 1, max(prev, y), RED)
            prev = y
        for k, n in enumerate(("0", "4", "8")):
            text(im, n, 18, gy2 - 3 - k * 24, INK, 1)
        for k, n in enumerate(("6", "12", "18")):
            words(im, n, gx1 + (k + 1) * (gx2 - gx1) // 4, gy2 + 3, INK, 1)
    elif pid == "stencils":                                     # labelling's north wall: the stencil bench
        x1, y1, x2, y2 = 10, eye - 84, w - 10, eye - 6
        im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, SHADOW)
        im.rect(x1, y1, x2, y2, (118, 92, 66))                  # a pegboard, brown hardboard
        grain(im, x1, y1, x2, y2, 3, s)
        im.frame(x1, y1, x2, y2, WOOD_D, 2)
        for y in range(y1 + 5, y2 - 3, 6):
            for x in range(x1 + 5, x2 - 3, 6):
                im.set(x, y, (54, 42, 30))
        for k, ch in enumerate("ABC123"):                       # letter stencils, tin, on pegs
            sx, sy = 18 + (k % 3) * 32, eye - 78 + (k // 3) * 34
            im.rect(sx + 13, sy - 3, sx + 15, sy, (60, 58, 52))
            im.rect(sx + 1, sy + 1, sx + 27, sy + 28, SHADOW)
            im.rect(sx, sy, sx + 26, sy + 27, (168, 160, 126))
            im.frame(sx, sy, sx + 26, sy + 27, (110, 104, 80), 1)
            text(im, ch, sx + 8, sy + 9, (48, 38, 28), 2)
            if k % 2:
                blot(im, sx + 6, sy + 22, 3, RED, 0.5)
        im.rect(4, eye + 4, w - 4, eye + 10, WOOD)              # the bench: a deal top, khaki legs and rail
        im.rect(4, eye + 4, w - 4, eye + 5, shade(WOOD, 1.25))
        im.rect(4, eye + 10, w - 4, eye + 11, WOOD_D)
        grain(im, 4, eye + 4, w - 4, eye + 10, 4, s + 1)
        for x in (8, w - 14):
            im.rect(x, eye + 11, x + 6, h, KHAKI)
            im.rect(x, eye + 11, x + 1, h, KHAKI_L)
        im.rect(14, h - 20, w - 14, h - 16, KHAKI_D)
        im.rect(28, eye - 6, 42, eye + 4, (60, 58, 52))         # a tin of red, its brush; red on the bench
        im.rect(28, eye - 6, 42, eye - 5, (140, 136, 120))
        im.rect(29, eye - 5, 41, eye - 3, RED)
        im.rect(54, eye + 1, 82, eye + 3, (150, 116, 70))
        im.rect(82, eye, 90, eye + 4, (40, 36, 30))
        for k in range(4):
            blot(im, 50 + k * 17, eye + 6, 2, RED, 0.7)
    elif pid == "weighbridge":                                  # the wing's south wall: the weighbridge's dial cabinet
        x1, x2 = cx - 36, cx + 36
        khaki_box(im, x1, eye - 84, x2, h - 16, seed=s)
        dial_c = (cx, eye - 50)
        im.disc(dial_c[0], dial_c[1], 25, shade(KHAKI, 0.5))
        im.disc(dial_c[0], dial_c[1], 23, (206, 198, 168))
        for k in range(11):
            a = -2.4 + k * 4.8 / 10
            for d in range(16, 21):
                im.set(int(dial_c[0] + d * math.sin(a)), int(dial_c[1] - d * math.cos(a)), INK)
        for d in range(19):                                     # the needle at rest
            im.set(int(dial_c[0] + d * math.sin(-2.3)), int(dial_c[1] - d * math.cos(-2.3)), RED)
        im.disc(dial_c[0], dial_c[1], 2, INK)
        words(im, "KG", cx, eye - 40, INK, 1)
        im.rect(cx - 35, eye - 18, cx + 35, eye - 7, PALE)      # its plate
        im.frame(cx - 35, eye - 18, cx + 35, eye - 7, FRAME, 1)
        words(im, "WEIGHBRIDGE", cx, eye - 15, RED, 1)
        stencil(im, "MAX 5000 KG", cx - 32, eye + 4, seed=s)
        im.rect(cx - 6, eye + 20, cx + 6, eye + 30, KHAKI_D)    # its door's lock
        im.rect(cx - 2, eye + 23, cx + 2, eye + 27, (40, 38, 34))
        stripes(im, 0, h - 14, w, h - 4)                        # the edge of its plate, at the floor
        im.rect(0, h - 4, w, h, (40, 38, 34))
    elif pid == "bay105":                                       # beside the bay: its number, stencilled on the wall
        stencil(im, "BAY", cx - 17, eye - 104, sc=2, seed=s)
        stencil(im, "105", cx - 26, eye - 84, sc=3, seed=s + 1)
        stripes(im, 4, eye - 60, w - 4, eye - 54)
    elif pid == "lockers":                                      # a closet's lockers, khaki steel, numbered
        top = max(6, h - 108)
        for k, x0 in enumerate(range(2, w - 2, 31)):
            if x0 + 30 > w - 1:
                break
            c = shade(KHAKI, 1 + (_h(s, k) - 0.5) * 0.08)
            khaki_box(im, x0, top, x0 + 30, h - 5, c, seed=s + k)
            for y in range(top + 8, top + 26, 3):               # its louvres
                im.rect(x0 + 7, y, x0 + 23, y + 1, shade(c, 0.45))
                im.rect(x0 + 7, y + 1, x0 + 23, y + 2, shade(c, 1.2))
            im.rect(x0 + 10, top + 32, x0 + 20, top + 38, PALE)  # a card holder
            im.frame(x0 + 10, top + 32, x0 + 20, top + 38, (60, 58, 54), 1)
            stencil(im, str(k + 4), x0 + 12 - (3 if k + 4 > 9 else 0), top + 44, seed=s + k)
            im.rect(x0 + 24, top + 50, x0 + 27, top + 64, (56, 56, 52))     # its handle
            im.rect(x0 + 24, top + 50, x0 + 25, top + 64, (150, 150, 140))
        im.rect(0, h - 5, w, h, (34, 32, 30))
    # --- MAP18 ---------------------------------------------------------------------------------------
    elif pid == "passes":                                       # the yard's south wall
        x1, y1, x2, y2 = 10, eye - 66, w - 10, eye + 8
        board(im, x1, y1, x2, y2, seed=s)
        band(im, x1 + 3, y1 + 3, x2 - 3, y1 + 15, "NO ADMITTANCE", 1)
        lines(im, ["PASSES", "MUST BE", "SHOWN"], cx, y1 + 22, INK, 2, 4)
    elif pid == "timeclock":                                    # the entrance's south wall: the time clock, its racks
        for rx in (6, w - 42):
            khaki_box(im, rx, eye - 80, rx + 36, eye + 6, seed=s + rx)
            for r in range(7):
                for k in range(3):
                    x, y = rx + 3 + k * 11, eye - 76 + r * 11
                    im.rect(x, y + 6, x + 10, y + 10, KHAKI_D)
                    if _h(r, k, rx) > 0.3:                      # a card in its slot
                        im.rect(x + 1, y, x + 9, y + 7, PAPER)
                        im.rect(x + 1, y + 1, x + 9, y + 2, RED)
        x1, x2 = cx - 17, cx + 17                               # the clock, khaki, at a quarter to twelve
        khaki_box(im, x1, eye - 76, x2, eye + 2, seed=s)
        dial(im, cx - 0.5, eye - 56, 11)
        im.rect(cx - 9, eye - 36, cx + 9, eye - 32, (30, 30, 28))      # the card slot
        im.rect(cx - 9, eye - 28, cx + 9, eye - 22, PALE)               # its maker's plate
        im.frame(cx - 9, eye - 28, cx + 9, eye - 22, FRAME, 1)
        im.rect(cx - 3, eye - 16, cx + 3, eye - 4, (60, 58, 52))       # the lever
        im.rect(cx - 5, eye - 6, cx + 5, eye - 3, (40, 38, 34))
    elif pid == "recorder":                                     # the regulator room's north wall: a chart recorder
        x1, y1, x2, y2 = 14, eye - 60, w - 14, eye + 20
        khaki_box(im, x1, y1, x2, y2, seed=s)
        im.rect(x1 + 8, y1 + 8, x2 - 8, y2 - 24, (40, 40, 36))
        im.rect(x1 + 9, y1 + 9, x2 - 9, y2 - 25, (226, 220, 200))
        for x in range(x1 + 12, x2 - 9, 8):
            im.rect(x, y1 + 9, x + 1, y2 - 25, (222, 176, 160))
        for y in range(y1 + 13, y2 - 25, 8):
            im.rect(x1 + 9, y, x2 - 9, y + 1, (222, 176, 160))
        prev = None
        for x in range(x1 + 10, x2 - 10):
            y = int((y1 + y2 - 16) / 2 + 8 * math.sin(x * 0.21) * math.sin(x * 0.05) + 3 * math.sin(x * 1.3))
            im.rect(x, y, x + 1, y + 1, (40, 40, 120))
            if prev is not None and abs(prev - y) > 1:
                im.rect(x, min(prev, y), x + 1, max(prev, y), (40, 40, 120))
            prev = y
        im.rect(x1 + 14, y2 - 19, x2 - 14, y2 - 8, PALE)
        im.frame(x1 + 14, y2 - 19, x2 - 14, y2 - 8, FRAME, 1)
        words(im, "RECORDER", cx, y2 - 16, RED, 1)
    elif pid == "tests":                                        # the delay hall's south wall
        x1, y1, x2, y2 = 6, eye - 58, w - 6, eye + 8
        board(im, x1, y1, x2, y2, seed=s)
        stripes(im, x1 + 1, y1 + 1, x2 - 1, y2 - 1)
        im.rect(x1 + 6, y1 + 6, x2 - 6, y2 - 6, PALE)
        grain(im, x1 + 6, y1 + 6, x2 - 6, y2 - 6, 2, s)
        words(im, "CAUTION", cx, y1 + 11, RED, 2)
        lines(im, ["TESTS IN", "PROGRESS"], cx, y1 + 28, INK, 2, 4)
    elif pid == "safety":                                       # the north corridor
        x1, y1, x2, y2 = 8, eye - 60, w - 8, eye + 8
        board(im, x1, y1, x2, y2, seed=s)
        band(im, x1 + 3, y1 + 3, x2 - 3, y1 + 15, "SAFETY FIRST", 1)
        lines(im, ["REPORT", "ACCIDENTS", "AT ONCE"], cx, y1 + 22, INK, 2, 4)
    elif pid == "output":                                       # the drawing office's south wall (figures invented)
        im.rect(9, eye - 77, w - 7, eye + 15, SHADOW)
        im.rect(8, eye - 78, w - 8, eye + 14, WOOD_D)
        grain(im, 8, eye - 78, w - 8, eye + 14, 4, s)
        paper(im, 12, eye - 74, w - 12, eye + 9, seed=s)
        words(im, "OUTPUT", cx, eye - 68, INK, 1)
        gx1, gy2 = 22, eye + 2
        for k in range(12):
            v = 0.45 + 0.5 * _h(k, 17)
            x = gx1 + k * 7
            hgt = int(v * 40)
            im.rect(x, gy2 - hgt, x + 5, gy2, (60, 58, 54) if v >= 0.7 else (150, 140, 118))
        im.rect(gx1 - 2, gy2, gx1 + 86, gy2 + 1, INK)
        for x in range(gx1 - 2, gx1 + 86, 4):                   # the norm, dashed in red
            im.rect(x, gy2 - 28, x + 2, gy2 - 27, RED)
        words(im, "NORM", gx1 + 72, gy2 - 37, RED, 1)
    elif pid == "goggles":                                      # the workshop's south wall (64 wide)
        x1, y1, x2, y2 = 4, eye - 70, w - 4, eye + 6
        board(im, x1, y1, x2, y2, seed=s)
        band(im, x1 + 3, y1 + 3, x2 - 3, y1 + 14, "NOTICE", 1)
        gy = y1 + 25                                            # a pair of goggles, drawn
        for gx in (cx - 9, cx + 9):
            im.disc(gx, gy, 7, INK)
            im.disc(gx, gy, 5, (150, 160, 150))
        im.rect(cx - 3, gy - 1, cx + 3, gy + 1, INK)
        im.rect(x1 + 5, gy - 1, cx - 15, gy + 1, INK)
        im.rect(cx + 16, gy - 1, x2 - 5, gy + 1, INK)
        lines(im, ["GOGGLES", "MUST BE", "WORN"], cx, y1 + 40, INK, 1, 4)
    elif pid == "rota":                                         # the canteen's south wall (no fact of the level)
        im.rect(7, eye - 77, w - 5, eye + 11, SHADOW)
        im.rect(6, eye - 78, w - 6, eye + 10, WOOD_D)
        grain(im, 6, eye - 78, w - 6, eye + 10, 4, s)
        paper(im, 10, eye - 74, w - 10, eye + 6, seed=s)
        words(im, "SHIFT ROTA", cx, eye - 68, INK, 1)
        for k, d in enumerate("MTWTFSS"):
            text(im, d, 34 + k * 12, eye - 56, RED if k > 4 else INK, 1)
        for r, crew in enumerate("ABC"):
            y = eye - 44 + r * 14
            text(im, crew, 18, y, INK, 1)
            im.rect(14, y - 3, w - 14, y - 2, (196, 150, 130))
            for k in range(7):
                v = "123-"[(k // 2 + r) % 4] if k < 6 else "-"
                text(im, v, 34 + k * 12, y, INK, 1)
    elif pid == "boilerhouse":                                  # the boiler room's north wall
        x1, y1, x2, y2 = 10, eye - 66, w - 10, eye + 8
        board(im, x1, y1, x2, y2, seed=s)
        band(im, x1 + 3, y1 + 3, x2 - 3, y1 + 35, "", 1)
        lines(im, ["BOILER", "HOUSE"], cx, y1 + 7, PALE, 2, 4)
        lines(im, ["AUTHORISED", "PERSONS ONLY"], cx, y1 + 44, INK, 1, 4)
    else:
        raise SystemExit(f"look 4 ({NAME}): no picture {pid!r}")
    return im


# === furniture from the side, and its tops ================================================================
def shelving(im, y1, y2, s, what):
    """Khaki steel shelving: a shelf every 32, box files or cartons on them, the uprights at its ends."""
    rnd = random.Random(s)
    im.rect(0, y1, 64, y2, (34, 32, 28))
    for y0 in range(y1, y2 - 8, 32):
        x = 4
        while x < 60:
            if what == "files":                                 # box files: brown, buff, grey-green, a pale label
                bw = rnd.randrange(6, 10)
                c = shade(rnd.choice(((128, 96, 64), (150, 128, 90), (96, 104, 84), (112, 78, 54), (140, 120, 96))),
                          rnd.uniform(0.85, 1.05))
                top = y0 + rnd.randrange(4, 9)
                im.rect(x, top, min(60, x + bw), y0 + 29, c)
                im.rect(x, top, x + 1, y0 + 29, shade(c, 0.7))
                im.rect(x + 1, top + 5, min(59, x + bw - 1), top + 10, RED if rnd.random() < 0.1 else PALE)
                im.rect(x + bw // 2, top + 15, x + bw // 2 + 2, top + 17, (30, 30, 28))
                x += bw + (1 if rnd.random() < 0.85 else rnd.randrange(3, 8))
            else:                                               # cartons, red stencilled numbers
                bw = rnd.randrange(14, 24)
                c = shade(CARTON, rnd.uniform(0.82, 1.06))
                top = y0 + rnd.randrange(5, 12)
                im.rect(x, top, min(60, x + bw), y0 + 29, c)
                im.frame(x, top, min(60, x + bw), y0 + 29, shade(c, 0.62), 1)
                im.rect(x + bw // 2 - 1, top, x + bw // 2 + 2, y0 + 29, shade(c, 1.12))
                if bw > 17:
                    stencil(im, str(rnd.randrange(10, 99)), x + 2, top + 5, seed=s + x)
                x += bw + 2
        im.rect(0, y0 + 29, 64, y0 + 32, KHAKI)
        im.rect(0, y0 + 29, 64, y0 + 30, KHAKI_L)
    for x in (0, 61):
        im.rect(x, y1, x + 3, y2, KHAKI)
        im.rect(x, y1, x + 1, y2, KHAKI_L)
        for y in range(y1 + 4, y2, 8):
            im.set(x + 1, y, (40, 40, 36))


def wall(style, h):
    """A piece of furniture from the side, 64 wide, h high, its top at the top (the only walls of look 4)."""
    s = sum(ord(ch) for ch in style) * 3 + h
    rnd = random.Random(s)
    im = Img(64, h, KHAKI)
    if style == "racking":                                      # the wing's racks: cartons on a pallet, a khaki beam
        im = Img(64, h, (24, 24, 22))
        for x0 in range(0, 64, 21):
            c = shade(CARTON, rnd.uniform(0.86, 1.06))
            y0 = 7 + rnd.randrange(0, 6)
            im.rect(x0 + 1, y0, x0 + 20, h - 10, c)
            im.rect(x0 + 1, y0, x0 + 20, y0 + 1, shade(c, 1.2))
            im.rect(x0 + 1, (y0 + h - 10) // 2, x0 + 20, (y0 + h - 10) // 2 + 1, shade(c, 0.62))
            im.rect(x0 + 9, y0, x0 + 12, h - 10, shade(c, 1.1))    # tape
            stencil(im, str(30 + x0 // 21), x0 + 4, y0 + 8, seed=s + x0)
        im.rect(0, h - 10, 64, h - 6, (128, 100, 66))           # the pallet
        for x in range(0, 64, 16):
            im.rect(x + 2, h - 6, x + 8, h, (104, 80, 52))
        im.rect(0, 0, 64, 6, KHAKI)                             # the rack's beam
        im.rect(0, 0, 64, 1, KHAKI_L)
        im.rect(0, 5, 64, 6, KHAKI_D)
        for x in range(4, 64, 16):
            im.set(x, 3, KHAKI_D)
    elif style == "steelcab":                                   # the regulator room's cabinet: khaki steel, louvres
        im.rect(0, 0, 64, 3, KHAKI_L)
        for x0 in (0, 32):
            im.frame(x0 + 1, 4, x0 + 31, h - 5, KHAKI_D, 1)
            for y in range(8, min(h - 14, 24), 3):
                im.rect(x0 + 6, y, x0 + 26, y + 1, shade(KHAKI, 0.45))
            im.rect(x0 + 10, h - 16, x0 + 22, h - 11, PALE)
            im.frame(x0 + 10, h - 16, x0 + 22, h - 11, FRAME, 1)
            im.rect(x0 + 26, h - 22, x0 + 28, h - 10, (50, 50, 46))
        if h > 40:
            stencil(im, "R7", 4, 6, seed=s)
        im.rect(0, h - 5, 64, h, (30, 28, 26))
    elif style == "boxfiles":                                   # the archives: khaki shelving, box files
        shelving(im, 0, h, s, "files")
    elif style == "cartonshelf":                                # the stores: khaki shelving, cartons
        shelving(im, 0, h, s, "cartons")
    elif style == "planchest":                                  # the drawing office: a khaki plan chest
        im.rect(0, 0, 64, 3, KHAKI_L)
        for y in range(4, h - 4, 8):
            im.rect(1, y, 63, y + 1, KHAKI_D)
            im.rect(26, y + 3, 38, y + 5, (56, 56, 50))
            im.rect(6, y + 2, 14, y + 6, PALE)
        im.rect(0, h - 3, 64, h, (30, 28, 26))
    elif style == "machine":                                    # the workshop: a lathe in the Institute's green enamel
        im = Img(64, h, (26, 26, 24))
        c = shade(GI.IGREEN, 0.9)
        im.rect(0, 6, 22, h - 8, c)                             # its headstock
        im.rect(0, 6, 22, 7, shade(c, 1.35))
        im.rect(22, 18, 64, 30, shade(c, 0.95))                 # its bed
        im.rect(22, 18, 64, 19, shade(c, 1.35))
        im.rect(30, 30, 56, h - 8, shade(c, 0.8))
        for mx, my in ((11, 20), (44, 40)):                     # hand wheels
            im.disc(mx, my, 6, (150, 150, 140))
            im.disc(mx, my, 4, (50, 50, 46))
            im.disc(mx, my, 1.5, (170, 170, 160))
        stencil(im, "7", 8, h - 20, PALE, seed=s)
        im.rect(0, h - 8, 64, h, (40, 36, 32))                  # its plinth, oil on it
        blot(im, 40, h - 4, 6, (14, 12, 10), 0.5, wrap=True)
        GI.drips(im, rnd, 2, GI.RUST, 8, h - 16)
    elif style == "drums":                                      # the cellar: oil drums on pallets, red stencils
        im = Img(64, h, (22, 22, 20))
        for y0 in range(0, h, 48):
            for x0 in (1, 33):
                c = shade(rnd.choice(((84, 92, 72), (96, 70, 48), (70, 74, 62))), 1 + (_h(s, x0, y0) - 0.5) * 0.12)
                for x in range(x0, x0 + 30):
                    f = 0.6 + 0.55 * math.sin(math.pi * (x - x0 + 0.5) / 30)
                    im.rect(x, y0 + 2, x + 1, y0 + 42, shade(c, f))
                    for yy in (y0 + 14, y0 + 28):
                        im.rect(x, yy, x + 1, yy + 2, shade(c, f * 1.3))
                stencil(im, "OIL", x0 + 6, y0 + 19, RED, seed=s + x0 + y0)
                GI.drips(im, rnd, 1, GI.RUST, y0 + 4, 30)
            im.rect(0, y0 + 42, 64, y0 + 46, (120, 96, 64))
            im.rect(0, y0 + 46, 64, y0 + 48, (40, 34, 26))
    elif style == "boiler":                                     # the boiler room: riveted iron, a gauge, its plate
        c = (96, 92, 78)
        for y in range(h):
            for x in range(64):
                im.set(x, y, shade(c, 1 + 0.07 * math.sin(x * math.pi / 32) + rnd.uniform(-0.03, 0.03)))
        for y0 in range(0, h - 12, 48):
            im.rect(0, y0, 64, y0 + 2, shade(c, 0.6))
            im.rect(0, y0 + 2, 64, y0 + 3, shade(c, 1.25))
            for x in range(4, 64, 8):
                im.set(x, y0 + 5, shade(c, 1.5))
                im.set(x, y0 + 6, shade(c, 0.6))
        cy = h // 2 - 16
        im.disc(32, cy, 12, (50, 50, 46))                       # a pressure gauge: yellowed, its needle low
        im.disc(32, cy, 10, (206, 198, 168))
        for k in range(9):
            a = -2.3 + k * 4.6 / 8
            im.set(int(32 + 8 * math.sin(a)), int(cy - 8 * math.cos(a)), INK)
        for d in range(8):
            im.set(int(32 + d * math.sin(-1.8)), int(cy - d * math.cos(-1.8)), RED)
        im.rect(18, cy + 20, 46, cy + 30, PALE)
        im.frame(18, cy + 20, 46, cy + 30, FRAME, 1)
        words(im, "NO 2", 32, cy + 23, RED, 1)
        GI.drips(im, rnd, 5, GI.RUST, 4, h - 20)
        for x in range(64):                                     # soot over it, grime at its foot
            for k in range(30):
                blend(im, x, k, (40, 36, 30), 0.3 * (1 - k / 30))
        im.rect(0, h - 12, 64, h, (44, 40, 34))
    else:
        raise SystemExit(f"look 4 ({NAME}): no furniture {style!r}")
    if style not in ("racking", "drums", "machine"):
        grain(im, 0, 0, 64, h, 2, s)
    return im


def flat(style):
    s = sum(ord(ch) for ch in style) * 5
    rnd = random.Random(s)
    im = Img(64, 64, KHAKI)
    if style == "khakitop":                                     # a khaki steel top, worn bright where it is used
        for y in range(64):
            for x in range(64):
                im.set(x, y, shade(KHAKI, 1 + 0.03 * math.sin(x * 0.3 + y * 0.1) + rnd.uniform(-0.03, 0.03)))
        for _ in range(5):
            x, y, ln = rnd.randrange(64), rnd.randrange(64), rnd.randrange(6, 16)
            for k in range(ln):
                blend(im, (x + k) % 64, (y + k // 4) % 64, KHAKI_L, 0.35)
        im.frame(0, 0, 64, 64, KHAKI_D, 1)
    elif style == "cartontops":                                 # cartons from above, on a pallet
        im = Img(64, 64, (104, 80, 52))
        for x0, y0, x1, y1 in ((2, 2, 30, 30), (34, 2, 62, 30), (2, 34, 30, 62), (34, 34, 62, 62)):
            c = shade(CARTON, rnd.uniform(0.86, 1.06))
            im.rect(x0, y0, x1, y1, c)
            im.frame(x0, y0, x1, y1, shade(c, 0.62), 1)
            im.rect((x0 + x1) // 2 - 1, y0, (x0 + x1) // 2 + 2, y1, shade(c, 1.12))
            stencil(im, str(30 + x0 // 8 + y0 // 16), x0 + 3, y0 + 4, seed=s + x0 + y0)
        grain(im, 0, 0, 64, 64, 2, s)
    else:
        raise SystemExit(f"look 4 ({NAME}): no flat {style!r}")
    return im


# === the places: nothing but what is the level's own (KEEP: the rest is Post Box as built) =================
DEFAULT = {}
PLACES = {p: {} for gs in look17.GROUPS.values() for ps in gs.values() for p in ps}
PLACES.update({
    # MAP17 (MAP11's codes that stand there as built: tools/look17.py's places)
    "wing": dict(sides=dict(B6="racking"), tops=dict(BT="cartontops")),            # its racks
    # MAP18
    "regulator": dict(sides=dict(DS=("steelcab", 48)), tops=dict(DT="khakitop")),  # its cabinet (a desk as built)
    "hutarchive": dict(sides=dict(SK=("boxfiles", 256))),                          # the hut's archive's stacks
    "archive": dict(sides=dict(SK=("boxfiles", 192))),                             # the upper archive's
    "drawing": dict(sides=dict(B4="planchest"), tops=dict(BT="khakitop")),         # its plan chests
    "workshop": dict(sides=dict(TK="machine")),                                    # its machines (64 high)
    "cellar": dict(sides=dict(TK=("drums", 192))),
    "stores": dict(sides=dict(SK=("cartonshelf", 192))),
    "boiler": dict(sides=dict(TK=("boiler", 224))),
})
HANG = {
    "MAP17": [                                                  # looks 1 to 3's free pieces of wall, and the closets
        ((192, 0), (320, 0), "goodsin", "hall"),                # the hall's south wall, behind the start
        ((448, 0), (512, 0), "mindbelt", "hall"),
        ((1088, 0), (1216, 0), "pressdanger", "press"),         # the press hall's south wall
        ((1152, -448), (1280, -448), "furnacechart", "kiln"),   # the kiln's south wall
        ((1152, 960), (1280, 960), "stencils", "label"),        # labelling's north wall: the stencil bench
        ((1920, -448), (2048, -448), "weighbridge", "wing"),    # the wing's south wall
        ((1728, -64), (1728, 0), "bay105", "wing"),             # beside the bay (105 on the dispatcher's board)
        ((2320, -64), (2320, -192), "lockers", "closet"),       # the closet south of the shutter: its east wall
        ((2288, 320), (2288, 192), "lockers", "closet"),        # the closet north of it: its east wall
    ],
    "MAP18": [
        ((1024, 0), (1152, 0), "passes", "yard"),               # the yard's south wall
        ((3584, 256), (3712, 256), "timeclock", "entrance"),    # the entrance hall's south wall
        ((128, 2048), (256, 2048), "recorder", "regulator"),    # the regulator room's north wall
        ((1024, 1280), (1152, 1280), "tests", "delay"),         # the delay hall's south wall
        ((1152, 2288), (1280, 2288), "safety", "ncorr"),        # the north corridor
        ((1024, 2688), (1152, 2688), "output", "drawing"),      # the drawing office's south wall
        ((2432, 2688), (2496, 2688), "goggles", "workshop"),    # the workshop's south wall
        ((5824, 320), (5952, 320), "rota", "canteen"),          # the canteen's south wall
        ((7232, 2592), (7360, 2592), "boilerhouse", "boiler"),  # the boiler room's north wall
    ],
}
