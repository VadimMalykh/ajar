"""The rig lab's pictures (map RIG, tools/map_rig.py; src/zscript/rig.zs). Wall sprites, their bottom at the thing's
height, one pixel a map unit (so that the letters, 10 high, are read from 256 away).

  AJKBA0        the crew board, 160 x 116: CREW BOARD, and a row for each post (puzzle34.ORDER): its name and its time;
                the lamps are things of their own over it (rig.zs, AjarCrewLamp), at the right end of each row (LAMP_X,
                lamp_y)
  AJKLA0..E0    a lamp, 12 across: A dark (before its time), B white (a figure holds it), C green (a self of yours
                holds it, or held it to its end), D red (left before its time was out), E grey (a figure held it, and
                its time is over)
  AJKPA0        the plate TEST RIG. CREW OF FOUR, 108 x 36, brass
  AJKMARK       the flat of a post's floor mark (map_rig.MARK: where a post without a plate is stood on), plain steel
                blue, the figures' colour, so that it reads at any cut of the 64 grid
"""
import puzzle34
from gfx import Img, shade

CLEAR = (0, 0, 0, 0)
BOARD_W, BOARD_H = 160, 116
LAMP_X, LAMP_D = 140, 12        # a lamp's middle across the board, its size
ROW0, ROW_H = 24, 15            # the first row's top, a row's height
FONT = {
    "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
    "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001010010010",
    "8": "111101111101111", "9": "111101111001111", ":": "000010000010000", "-": "000000111000000",
    ".": "000000000000010", " ": "000000000000000",
    "A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110",
    "E": "111100110100111", "F": "111100110100100", "G": "011100101101011", "I": "111010010010111",
    "O": "010101101101010", "P": "110101110100100", "R": "110101110101101", "S": "011100010001110",
    "T": "111010010010010", "U": "101101101101111", "W": "101101101111101",
}


def text(im, s, x, y, c, sc=2):
    """3x5 capitals and figures, `sc` pixels a dot, a dot's column between."""
    for n, ch in enumerate(s):
        g = FONT[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.rect(x + (n * 4 + i) * sc, y + j * sc, x + (n * 4 + i + 1) * sc, y + (j + 1) * sc, c)


def width(s, sc=2):
    return (len(s) * 4 - 1) * sc


def lamp_y(i):
    """Row i's lamp middle, down from the board's top."""
    return ROW0 + ROW_H * i + 5


def board():
    assert list(puzzle34.ORDER) == sorted(puzzle34.ORDER, key=lambda n: puzzle34.POSTS[n][1:3])   # crew.zs's order
    im = Img(BOARD_W, BOARD_H, (38, 52, 48))
    im.frame(0, 0, BOARD_W, BOARD_H, (150, 128, 70), 3)
    ink, dim = (236, 230, 206), (160, 170, 150)
    text(im, "CREW BOARD", (BOARD_W - width("CREW BOARD")) // 2, 7, ink)
    im.rect(8, 20, BOARD_W - 8, 21, dim)
    for i, name in enumerate(puzzle34.ORDER):
        _, a, b, _, _ = puzzle34.POSTS[name]
        y = ROW0 + ROW_H * i
        text(im, name, 9, y, ink)
        text(im, f"{a // 60}:{a % 60:02d}-{b // 60}:{b % 60:02d}", 36, y, ink)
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
    im = Img(108, 36, (196, 168, 92))
    im.frame(0, 0, 108, 36, (120, 96, 40), 2)
    ink = (40, 32, 20)
    for s, y in (("TEST RIG.", 6), ("CREW OF FOUR", 20)):
        text(im, s, (108 - width(s)) // 2, y, ink)
    return im


def make(out):
    out["sprites/AJKBA0.png"] = board().png(grab=(BOARD_W // 2, BOARD_H))
    for fr, lit in (("A", (46, 46, 44)), ("B", (252, 250, 240)), ("C", (60, 226, 90)), ("D", (232, 52, 40)),
                    ("E", (120, 122, 118))):
        out[f"sprites/AJKL{fr}0.png"] = lamp(lit).png(grab=(LAMP_D // 2, LAMP_D))
    out["sprites/AJKPA0.png"] = plate().png(grab=(54, 36))
    mk = Img(64, 64, (78, 112, 140))
    mk.noise(5, 34)
    out["flats/AJKMARK.png"] = mk.png()


if __name__ == "__main__":
    import sys
    d = {}
    make(d)
    for k, v in d.items():
        with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
            f.write(v)
