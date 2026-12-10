"""The rig lab's pictures (map RIG, tools/map_rig.py; src/zscript/rig.zs). Wall sprites, their bottom at the thing's
height, one pixel a map unit (so that the letters, 10 high, are read from 256 away).

  AJKBA0        the crew board, BOARD_W x BOARD_H: CREW BOARD, and a row for each post (puzzle34.ORDER): the name it
                is shown by (puzzle34.NAMES), its time in one column; the lamps are things of their own over it
                (rig.zs, AjarCrewLamp), at the right end of each row (LAMP_X, lamp_y)
  AJKLA0..E0    a lamp, 12 across: A dark (before its time), B white (a figure holds it), C green (a self of yours
                holds it, or held it to its end), D red (left before its time was out), E grey (a figure held it, and
                its time is over)
  AJKPA0        the plate TEST RIG. CREW OF FOUR, 108 x 36, brass
  AJKPB0..G0    a post's name plate, the same brass, one line: the post's shown name (puzzle34.NAMES), frame B for
                the first post of puzzle34.ORDER and so on (AjarRigPlate args[0] 1..6); 22 high, as wide as the name.
                Beside it (P2: over it) the post's own lamp, AJKL at POST_LAMP_SCALE: what its row on the board shows
  AJKPH0        the plate START over each START lever (AjarRigPlate args[0] 7), as a name plate, no lamp
  AJKMARK       the flat of a post's floor mark (map_rig.MARK: where a post without a plate is stood on), plain steel
                blue, the figures' colour, so that it reads at any cut of the 64 grid
  AJKV<h>       a lever on the hall's own wall (AJWALL), <h> high (map_rig: 320 in N, 224 in the galleries and on THEN's
                balcony), and AJKV<h>N pulled: switches (gfx.levers). As high as its wall, so that the wall's picture is
                not begun again over the switch (Vadim, 2026-12-09: "on the top there's another switch")
  AJKS320       the START lever (crew.zs AjarCrewStart; PLAN.md, "MAP34: the rig's minute waits for START"), START_W
                wide, on AJWALL from its column START_SHIFT (map_rig lays it from a wall coordinate that is 8 past the 64
                grid, so that the wall runs on through it), as high as N's and F's walls; AJKS320N thrown. Not a
                post's lever at sight: a wider brass rim, a gold lamp (green when thrown) and a green round knob on a
                short arm instead of the red grip. Not in ANIMDEFS: crew.zs sets the picture (thrown while the minute
                runs, up while it waits), so the engine's switch does not flip it back; gfx.PICTURE_SWITCHES names it
                for the build's check of switch walls

The letters: 5 dots high, 2 pixels a dot, a dot's column between; most 3 dots wide, N 4 and W 5 (Vadim, 2026-12-09:
the board read "CREH BOARD"), the colon and the full stop 1.
"""
import os
import re

import puzzle34
from gfx import Img, PICTURE_SWITCHES, levers, unpng

CLEAR = (0, 0, 0, 0)
BOARD_W, BOARD_H = 184, 116
SCALE = 1.25                    # rig.zs: AjarCrewBoard's Scale (the board is BOARD_W x SCALE across on the wall)
POST_LAMP_SCALE = SCALE * 1.5     # rig.zs: AjarRigPlate.LAMP_SCALE, a post's own lamp on its name plate: 1.5 times the board's
NAME_X = 9                      # a row's name, from the board's left
TIME_X = 95                     # its time
LAMP_X, LAMP_D = 170, 12        # a lamp's middle across the board, its size
ROW0, ROW_H = 24, 15            # the first row's top, a row's height
PLATE_W, PLATE_H = 108, 36      # the plate TEST RIG. CREW OF FOUR
NAME_H, NAME_PAD = 22, 4        # a name plate's height; its rim and brass either side of the name
LEVER_HEIGHTS = (320, 224)      # the rig's lever walls (map_rig: N's hall, the galleries)
START_H, START_W, START_SHIFT = 320, 48, 8      # the START lever's picture: its height (N's and F's walls), its width
                                                # (the line's length), the wall's column it begins at
START_NAME = "START"            # its plate (AJKPH0)
BRASS, BRASS_RIM, BRASS_INK = (196, 168, 92), (120, 96, 40), (40, 32, 20)
# a glyph: its 5 rows, left to right, top to bottom; its width the length / 5
FONT = {
    "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
    "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001010010010",
    "8": "111101111101111", "9": "111101111001111", ":": "01010", "-": "000000111000000",
    ".": "00001", " ": "000000000000000",
    "A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110",
    "E": "111100110100111", "F": "111100110100100", "G": "011100101101011", "H": "101101111101101",
    "I": "111010010010111", "N": "10011101101110011001", "O": "010101101101010", "P": "110101110100100",
    "R": "110101110101101", "S": "011100010001110", "T": "111010010010010", "U": "101101101101111",
    "W": "1000110001101011010101010",
}


def text(im, s, x, y, c, sc=2):
    """The letters of FONT, `sc` pixels a dot, a dot's column between."""
    for ch in s:
        g = FONT[ch]
        w = len(g) // 5
        for j in range(5):
            for i in range(w):
                if g[j * w + i] == "1":
                    im.rect(x + i * sc, y + j * sc, x + (i + 1) * sc, y + (j + 1) * sc, c)
        x += (w + 1) * sc


def width(s, sc=2):
    return (sum(len(FONT[ch]) // 5 + 1 for ch in s) - 1) * sc


def lamp_y(i):
    """Row i's lamp middle, down from the board's top."""
    return ROW0 + ROW_H * i + 5


def times(name):
    _, a, b, _, _ = puzzle34.POSTS[name]
    return f"{a // 60}:{a % 60:02d}-{b // 60}:{b % 60:02d}"


def board():
    assert list(puzzle34.ORDER) == sorted(puzzle34.ORDER, key=lambda n: puzzle34.POSTS[n][1:3])   # crew.zs's order
    # the columns: the names, then the times, then the lamps' sockets (radius LAMP_D / 2 + 1), 6 or more apart
    assert max(NAME_X + width(puzzle34.NAMES[n]) for n in puzzle34.ORDER) + 6 <= TIME_X, "a name runs into the times"
    assert max(TIME_X + width(times(n)) for n in puzzle34.ORDER) + 6 <= LAMP_X - LAMP_D // 2 - 1, "a time runs into a lamp"
    assert LAMP_X + LAMP_D // 2 + 1 + 6 <= BOARD_W and BOARD_W % 2 == 0
    assert lamp_y(len(puzzle34.ORDER) - 1) + LAMP_D // 2 + 1 + 3 <= BOARD_H
    im = Img(BOARD_W, BOARD_H, (38, 52, 48))
    im.frame(0, 0, BOARD_W, BOARD_H, (150, 128, 70), 3)
    ink, dim = (236, 230, 206), (160, 170, 150)
    text(im, "CREW BOARD", (BOARD_W - width("CREW BOARD")) // 2, 7, ink)
    im.rect(8, 20, BOARD_W - 8, 21, dim)
    for i, name in enumerate(puzzle34.ORDER):
        y = ROW0 + ROW_H * i
        text(im, puzzle34.NAMES[name], NAME_X, y, ink)
        text(im, times(name), TIME_X, y, ink)
        im.disc(LAMP_X, lamp_y(i), LAMP_D // 2 + 1, (20, 22, 20))          # the lamp's socket
    return im


def lamp(lit):
    im = Img(LAMP_D, LAMP_D, CLEAR)
    c = (LAMP_D - 1) / 2
    im.disc(c, c, LAMP_D / 2, (110, 96, 60))
    im.disc(c, c, LAMP_D / 2 - 1.5, lit)
    im.disc(c - 1.5, c - 1.5, 1.2, tuple(min(255, v + 60) for v in lit))     # a glint
    return im


def plate():
    im = Img(PLATE_W, PLATE_H, BRASS)
    im.frame(0, 0, PLATE_W, PLATE_H, BRASS_RIM, 2)
    for s, y in (("TEST RIG.", 6), ("CREW OF FOUR", 20)):
        assert width(s) <= PLATE_W - 8, s
        text(im, s, (PLATE_W - width(s)) // 2, y, BRASS_INK)
    return im


def name_size(post):
    """A post's name plate (or the START plate, post "START"): (width, height) in map units (one pixel each)."""
    w = width(puzzle34.NAMES.get(post, post)) + 2 * NAME_PAD
    return w + w % 2, NAME_H


def name_plate(post):
    w, h = name_size(post)
    im = Img(w, h, BRASS)
    im.frame(0, 0, w, h, BRASS_RIM, 2)
    s = puzzle34.NAMES.get(post, post)
    text(im, s, (w - width(s)) // 2, 6, BRASS_INK)
    return im


def start_name(h=START_H):
    return f"AJKS{h}"


def start_lever(wall, on, h=START_H, w=START_W, shift=START_SHIFT, up=52):
    """The START lever on a copy of `wall` from its column `shift`, `w` wide and `h` high: a brass rim wider than a
    post's lever's, an iron plate, a lamp (gold: the minute waits; green: thrown) and an arm with a green knob, up,
    or down once thrown (`on`)."""
    im = Img(w, h)
    im.px = [list(wall.px[(y % wall.h) * wall.w + (x + shift) % wall.w]) for y in range(h) for x in range(w)]
    c, cy = w // 2, h - up
    iron, rim, dark = (52, 54, 58), (176, 140, 66), (22, 22, 24)
    im.rect(c - 19, cy - 27, c + 19, cy + 27, (30, 26, 20))                   # its shadow on the wall
    im.rect(c - 18, cy - 28, c + 18, cy + 26, rim)
    im.rect(c - 15, cy - 25, c + 15, cy + 23, iron)
    im.rect(c - 18, cy - 28, c + 18, cy - 27, (229, 182, 86))
    lamp = (60, 220, 90) if on else (236, 186, 40)
    im.disc(c, cy - 18, 4, (20, 20, 20))
    im.disc(c, cy - 18, 3, lamp)                                             # the lamp
    im.disc(c - 1, cy - 19, 1, tuple(min(255, v + 70) for v in lamp))
    im.rect(c - 2, cy - 10, c + 2, cy + 16, dark)                             # the slot
    im.disc(c, cy + 3, 3, (120, 122, 128))                                    # the pivot
    y1, y2 = (cy + 3, cy + 13) if on else (cy - 7, cy + 3)
    im.rect(c - 1, y1, c + 1, y2, (190, 190, 196))                            # the arm
    ky = cy + 14 if on else cy - 8
    im.disc(c, ky, 6, (20, 90, 40))                                           # the knob: green, round
    im.disc(c, ky, 5, (50, 180, 80))
    im.disc(c - 2, ky - 2, 2, (170, 250, 190))
    return im


def lever_name(h):
    assert h in LEVER_HEIGHTS, f"no rig lever {h} high"
    return f"AJKV{h}"


def zs_constants():
    """rig.zs's AjarCrewBoard constants and Scale, which must be this file's."""
    with open(os.path.join(os.path.dirname(__file__), "..", "src", "zscript", "rig.zs")) as f:
        zs = f.read()
    body = zs[zs.index("class AjarCrewBoard"):zs.index("class AjarCrewLamp")]
    got = {k: int(v) for k, v in re.findall(r"const (\w+) = (\d+);", body)}
    got["Scale"] = float(re.search(r"Scale ([\d.]+);", body).group(1))
    got["LAMP_SCALE"] = float(re.search(r"const LAMP_SCALE = ([\d.]+);", zs[zs.index("class AjarRigPlate"):]).group(1))
    return got


def make(out):
    sprites(out)
    wall = unpng(out["textures/AJWALL.png"])        # the hall's own wall (udmf.Map's default)
    for h in LEVER_HEIGHTS:
        levers(out, lever_name(h), wall, h)
    starts(out, wall)


def starts(out, wall):
    """The START lever's two pictures (not in ANIMDEFS: crew.zs sets them), named for the build's check."""
    out[f"textures/{start_name()}.png"] = start_lever(wall, False).png()
    out[f"textures/{start_name()}N.png"] = start_lever(wall, True).png()
    for n in (start_name(), start_name() + "N"):
        if n not in PICTURE_SWITCHES:
            PICTURE_SWITCHES.append(n)


def sprites(out):
    want = dict(W=BOARD_W, H=BOARD_H, LAMP_X=LAMP_X, LAMP_D=LAMP_D, ROW0=ROW0, ROW_H=ROW_H,
                ROWS=len(puzzle34.ORDER), Scale=SCALE, LAMP_SCALE=POST_LAMP_SCALE)
    assert zs_constants() == want, f"rig.zs's AjarCrewBoard is not the picture's: {zs_constants()} != {want}"
    out["sprites/AJKBA0.png"] = board().png(grab=(BOARD_W // 2, BOARD_H))
    for fr, lit in (("A", (46, 46, 44)), ("B", (252, 250, 240)), ("C", (60, 226, 90)), ("D", (232, 52, 40)),
                    ("E", (120, 122, 118))):
        out[f"sprites/AJKL{fr}0.png"] = lamp(lit).png(grab=(LAMP_D // 2, LAMP_D))
    out["sprites/AJKPA0.png"] = plate().png(grab=(PLATE_W // 2, PLATE_H))
    for i, post in enumerate(puzzle34.ORDER):
        w, h = name_size(post)
        out[f"sprites/AJKP{'BCDEFG'[i]}0.png"] = name_plate(post).png(grab=(w // 2, h))
    w, h = name_size(START_NAME)
    out["sprites/AJKPH0.png"] = name_plate(START_NAME).png(grab=(w // 2, h))
    mk = Img(64, 64, (78, 112, 140))
    mk.noise(5, 34)
    out["flats/AJKMARK.png"] = mk.png()


if __name__ == "__main__":                          # the sprites alone, into the folder named: python3 tools/gfx_rig.py <dir>
    import sys
    d = {}
    sprites(d)
    for k, v in d.items():
        with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
            f.write(v)
