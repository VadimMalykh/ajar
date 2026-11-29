"""MAP25's theatre THEN (tools/map_opendoor_theatre.py): what it draws of its own. Notices, as the game's are: a
picture on a piece of wall, the wall as the level lays it there.
  AJ6TB   128x256  the lodge's THEN wall (MAP11's LA, look 2) with a page of the porter's loans book pinned on it
  AJ6TD    64x176  MAP03's foyer wall (AJ3F1) with YELLOW's docket: FROM THE INSTITUTE. FOR THE LIGHTING BOOTH.
  AJ6TS    64x256  the court's brick THEN (AJ5CW2), laid from the floor, with the stop's plate: STOP, 6, THEATRE
  AJ6TF0, AJ6TF1  64x256  the hall's wall NOW (MAP11's LB, look 3) with its front door, two leaves, nailed shut
"""
import random

import gfx
import gfx_institute as GI
from gfx import Img, shade, unpng
from gfx_lefthanging import words
import map_opendoor_theatre as T

gfx.DIGITS.setdefault(",", ("00000", "00000", "00000", "00100", "01000"))
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))

INK, RED, PAPER = (40, 52, 96), (170, 40, 32), (240, 236, 220)


def lines_on(im, lines, cx, y, pitch=10):
    for s, c in lines:
        if s == "-":
            im.rect(cx - 30, y + 1, cx + 30, y + 2, RED)
            y += 6
            continue
        words(im, s, cx - (len(s) * 6 - 1) // 2, y, c)
        y += pitch
    return y


def card(im, x1, y1, x2, y2, paper=PAPER, edge=None):
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (40, 38, 36))       # its shadow on the wall
    im.rect(x1, y1, x2, y2, paper)
    im.frame(x1, y1, x2, y2, edge or shade(paper, 0.7), 1)


def book():
    """The loans book's page on the lodge's wall THEN (160 high, laid from its ceiling: rows 0..160 show)."""
    im = GI.on_wall(2, "LA", 128, 0)
    x1, y1, x2, y2 = 8, 18, 120, 130
    card(im, x1, y1, x2, y2, (244, 240, 226))
    for y in range(y1 + 22, y2 - 4, 10):                       # the book's blue rules
        im.rect(x1 + 3, y + 7, x2 - 3, y + 8, (176, 190, 214))
    im.rect(x1 + 14, y1 + 2, x1 + 15, y2 - 2, (214, 150, 150))  # its red margin
    lines_on(im, [("LOANS.", RED), ("-", None)], 64, y1 + 6)
    lines_on(im, [("ONE DOOR, YELLOW:", INK), ("TO THE THEATRE,", INK), ("LIGHTING BOOTH.", INK),
                  ("DELIVERED.", INK), ("TO BE HUNG BY", INK), ("THE BEARER.", INK), ("LINE 6.", RED)], 66, y1 + 24)
    im.rect(84, y2 - 12, 112, y2 - 11, INK)                     # the porter's initials
    im.disc(64, y1 - 1.5, 1.5, (80, 80, 84))                   # the pin
    return im


def docket(out):
    """YELLOW's docket on MAP03's foyer wall (176 high, from its ceiling)."""
    im = unpng(out["textures/AJ3F1.png"])
    assert (im.w, im.h) == (64, 176), (im.w, im.h)
    x1, y1, x2, y2 = 4, 62, 60, 124
    card(im, x1, y1, x2, y2, (236, 222, 170))                   # buff
    im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 4, (190, 160, 40))
    lines_on(im, [("FROM THE", INK), ("INSTITUTE.", INK), ("FOR THE", RED), ("LIGHTING", RED), ("BOOTH.", RED)],
             32, y1 + 8)
    im.disc(32, y1 - 1.5, 1.5, (80, 80, 84))
    return im


def stop(out):
    """The stop's plate on the court's brick THEN, 256 high laid from the floor: white enamel, STOP, a big 6, THEATRE."""
    brick = unpng(out["textures/AJ5CW2.png"])
    im = Img(64, 256)
    for y in range(256):
        for x in range(64):
            im.px[y * 64 + x] = list(brick.px[(y % brick.h) * brick.w + x])
    x1, y1, x2, y2 = 6, 96, 58, 176                              # z 160 .. 80
    card(im, x1, y1, x2, y2, (246, 246, 240), (30, 60, 120))
    im.frame(x1 + 2, y1 + 2, x2 - 2, y2 - 2, (30, 60, 120), 1)
    lines_on(im, [("STOP", (30, 60, 120))], 32, y1 + 6)
    gfx.digit(im, "6", 23, y1 + 18, RED, 6)
    lines_on(im, [("THEATRE", (30, 60, 120))], 32, y1 + 52)
    for cx in (x1 + 3, x2 - 4):
        im.disc(cx, y1 + 4, 1, (120, 120, 124))
    return im


def front_door(k):
    """Half k (0 west, 1 east) of the hall's front door NOW on its wall (256 high): a leaf of 128 from the floor,
    old varnish gone dark, a pane boarded over, three boards nailed across both leaves."""
    im = GI.on_wall(3, "LB", 64, 0)
    wood = (88, 62, 42)
    top = 256 - 128
    im.rect(0, top - 6, 64, top, (70, 66, 60))                  # the lintel
    im.rect(0, top, 64, 256, wood)
    for x in range(5, 64, 9):
        im.rect(x, top, x + 1, 256, shade(wood, 0.86))
    if k == 0:
        im.rect(0, top, 3, 256, shade(wood, 0.5))
    else:
        im.rect(61, top, 64, 256, shade(wood, 0.5))
    edge = 63 if k == 0 else 0                                   # where the two leaves meet
    im.rect(edge, top, edge + 1, 256, (30, 22, 16))
    im.frame(10, top + 12, 54, top + 58, shade(wood, 0.6), 2)   # the pane, boarded
    im.rect(12, top + 14, 52, top + 56, (120, 98, 70))
    im.frame(10, top + 70, 54, top + 118, shade(wood, 0.6), 2)  # the lower panel
    im.disc(54 if k == 0 else 9, top + 66, 3, (150, 126, 70))   # the handle
    rnd = random.Random(31 + k)
    for n, y in enumerate((top + 26, top + 62, top + 100)):
        tilt = (-2, 2, -1)[n] * (1 if k == 0 else -1)
        board = shade((150, 118, 78), rnd.uniform(0.82, 1.0))
        for x in range(64):
            u = x + 64 * k                                       # (the board runs across both halves)
            yy = y + round(tilt * (u - 64) / 64)
            im.rect(x, yy, x + 1, yy + 12, board)
            im.set(x, yy, shade(board, 0.6))
            im.set(x, yy + 11, shade(board, 0.6))
            im.set(x, yy + 12, shade(tuple(im.px[(yy + 12) * 64 + x][:3]), 0.6))
        for nx in ((6, 40) if k == 0 else (24, 58)):
            ny = y + round(tilt * (nx + 64 * k - 64) / 64) + 6
            im.disc(nx, ny - 3, 1, (58, 56, 60))
            im.disc(nx, ny + 3, 1, (58, 56, 60))
    im.noise(4, 77 + k)
    return im


def make(out):
    out[f"textures/{T.TEX['book']}.png"] = book().png()
    out[f"textures/{T.TEX['docket']}.png"] = docket(out).png()
    out[f"textures/{T.TEX['stop']}.png"] = stop(out).png()
    for k, name in enumerate(T.NOW_DOOR):
        out[f"textures/{name}.png"] = front_door(k).png()
