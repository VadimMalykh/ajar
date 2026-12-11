"""The end room lab's pictures (map END, tools/map_end.py; src/zscript/spec.zs AjarBlastLamp, end.zs AjarEndMark). Wall
sprites, their bottom at the thing's height.

  AJOA<f>, AJOB<f>, AJOC<f>   a latch's lamp, 26 across: a plain round lamp in a dark rim with the latch's letter on
                              it (A, B, C); the frame its state, as AjarLamp's: C green (blown), D red (holds), E amber
                              (its last seconds). No hands: in this game a clock face means a time door.
                              (AJOA..AJOC, not AJEA..AJEC: those are MAP27's eve, gfx_eve27 SPRS; until 2026-12-11
                              these took nine of its pictures, and the eve's papered room showed lamps lettered C and B.
                              The build now stops on a picture written twice with other bytes: gfx.Pictures)
  AJEKA0, AJEKB0, AJEKC0      a latch's letter painted large on a wall, 50 x 60, in brush strokes (worn yellow paint)
  AJEKD0                      an arrow painted the same way, 50 x 30, pointing to the right
                              (AJEK, not AJEM: AJEMA0 is the optics emitter's lamp, gfx_institute2; until 2026-12-10
                              these took its name and every emitter lamp was drawn as a yellow A)
"""
import math
import random

from gfx import DIGITS, Img

CLEAR = (0, 0, 0, 0)
LIT = {"C": (90, 230, 110), "D": (230, 60, 40), "E": (245, 160, 30)}
INK = (24, 22, 20)
PAINT = (226, 186, 46)


def lamp(letter, lit):
    im = Img(26, 26, CLEAR)
    im.disc(12.5, 12.5, 12.5, (52, 52, 56))                   # the rim
    im.disc(12.5, 12.5, 10.5, lit)                            # the glass, lit
    im.disc(9.5, 8.5, 3, tuple(min(255, v + 60) for v in lit))  # its shine
    for j, row in enumerate(DIGITS[letter]):                  # the letter, 5 x 5 dots of 2
        for i, on in enumerate(row):
            if on == "1":
                im.rect(8 + i * 2, 8 + j * 2, 10 + i * 2, 10 + j * 2, INK)
    return im


def worn(im, seed):
    """Paint on a wall: its edge a little darker, specks of it gone."""
    rnd = random.Random(seed)
    for y in range(im.h):
        for x in range(im.w):
            p = im.px[y * im.w + x]
            if p[3] == 0:
                continue
            if rnd.random() < 0.06:
                p[3] = 0
                continue
            d = rnd.randint(-18, 10)
            for k in range(3):
                p[k] = max(0, min(255, p[k] + d))


def strokes(letter):
    """The letter as pen strokes on a 50 x 60 board (y down): lists of points, the bowls and C's round as arcs."""
    arc = lambda cx, cy, r, a1, a2: [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
                                     for a in range(a1, a2 + 1, 5)]
    if letter == "A":
        return [[(6, 55), (25, 5), (44, 55)], [(13, 38), (37, 38)]]
    if letter == "B":
        return [[(8, 5), (8, 55)], [(8, 5), (27, 5)] + arc(27, 17.5, 12.5, -90, 90)[::-1] + [(8, 30)],
                [(8, 30), (29, 30)] + arc(29, 42.5, 12.5, -90, 90)[::-1] + [(8, 55)]]
    if letter == "C":
        return [arc(27, 30, 22, 45, 315)]
    raise KeyError(letter)


def mark(letter, seed, pen=5.0):
    """A latch's letter painted on a wall: strokes of a broad brush."""
    im = Img(50, 60, CLEAR)
    for line in strokes(letter):
        for (x1, y1), (x2, y2) in zip(line, line[1:]):
            n = max(1, int(math.hypot(x2 - x1, y2 - y1) * 2))
            for k in range(n + 1):
                im.disc(x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n, pen, PAINT)
    worn(im, seed)
    return im


def arrow(seed):
    im = Img(50, 30, CLEAR)
    im.rect(0, 10, 32, 20, PAINT)                             # the shaft
    for x in range(32, 50):                                   # the head
        half = 15 - (x - 32) * 15 / 18
        for y in range(int(15 - half), int(15 + half) + 1):
            if 0 <= y < 30:
                im.set(x, y, PAINT)
    worn(im, seed)
    return im


def make(out):
    for letter in "ABC":
        for f, lit in LIT.items():
            out[f"sprites/AJO{letter}{f}0.png"] = lamp(letter, lit).png(grab=(13, 26))
        out[f"sprites/AJEK{letter}0.png"] = mark(letter, ord(letter)).png(grab=(25, 60))
    out["sprites/AJEKD0.png"] = arrow(7).png(grab=(25, 30))
