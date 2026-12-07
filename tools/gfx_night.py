"""The night lab's pictures (map NIGHT, tools/map_night.py; src/zscript/night.zs). Sprites on walls (wall sprites,
their bottom at the thing's height), but for the shutters and the stand.

  AJNG<f>, AJNS<f>, AJNO<f>   a stop's clock, 40 across, one frame f (A, B, ...) for each hour of map_night.HOURS:
                              THEN going (the dial lit from inside, warm), THEN stopped (the dial unlit), NOW (forty
                              years on: yellowed, dusty, the glass cracked)
  AJNHA0..AJNHL0              the seconds hand of a going clock, at 0, 5, .. 55 seconds (drawn over AJNG)
  AJNP<f>, AJNQ<f>            a line's hour plate (map_night.LINES, frame = its plate number): THEN enamel, NOW faded
  AJNWA0, AJNWB0              a clock's winder: THEN a brass crank box; NOW rusted, the crank gone
  AJNXA0, AJNXB0, AJNXC0      a clock's stop switch: THEN going (lever up, green lamp), THEN stopped (lever down, red
                              lamp), NOW dead (rusted, lamp dark)
  AJNSHT, AJNSHN              a line's roller shutter, 64 x 96 (a line's upper, from its bottom rail up): THEN, NOW
  AJNSTR                      the stand from the front, 128 x 72: two trestles and a padded rail (a mid texture)
  AJNSTS                      a trestle from the side, 24 x 72
  AJNBA0..AJNBD0              splinters of the deck, falling; AJNUA0..AJNUC0 the dust where it lands
"""
import math
import random

import gfx_clock
from gfx import Img, shade

CLEAR = (0, 0, 0, 0)
INK = (30, 28, 26)
FONT = {
    "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
    "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001010010010",
    "8": "111101111101111", "9": "111101111001111", ".": "000000000000010", " ": "000000000000000",
    "A": "010101111101101", "D": "110101101101110", "E": "111100110100111", "F": "111100110100100",
    "H": "101101111101101", "I": "111010010010111", "L": "100100100100111", "N": "101111111111101",
    "O": "010101101101010", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010",
}


def text(im, s, x, y, c):
    """3x5 capitals and figures, one pixel each, a column between."""
    for n, ch in enumerate(s):
        g = FONT[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.set(x + n * 4 + i, y + j, c)


def width(s):
    return len(s) * 4 - 1


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


# --- the clocks -----------------------------------------------------------------------------------------------------
def clock(v, how):
    """A stop's clock at minute v: how "going", "stopped" (THEN) or "now"."""
    im = Img(40, 40, CLEAR)
    hmv = (v // 60, v % 60)
    if how == "going":
        im.disc(19.5, 19.5, 19.5, (255, 210, 120, 90))           # its light on the wall round it
        gfx_clock.face(im, 19.5, 19.5, 16, (40, 44, 48), (255, 246, 214), INK, hm=hmv, rim_w=2, marks="bars",
                       boss=(200, 40, 30))
    elif how == "stopped":
        gfx_clock.face(im, 19.5, 19.5, 16, (40, 44, 48), (178, 176, 166), (40, 38, 36), hm=hmv, rim_w=2,
                       marks="bars", boss=(110, 40, 30))
        im.rect(17, 30, 23, 33, (160, 30, 24))                    # the stopped clock's red flag at six
    else:
        gfx_clock.face(im, 19.5, 19.5, 16, (40, 44, 48), (240, 236, 222), INK, hm=hmv, rim_w=2, marks="bars",
                       aged=1.0, crack=True, seed=v + 7)
    return im


def seconds(k):
    """The seconds hand alone, at k x 5 seconds."""
    im = Img(40, 40, CLEAR)
    a = k / 12 * 2 * math.pi
    for i in range(30):
        r = -3 + 17 * i / 29
        im.set(int(round(19.5 + r * math.sin(a))), int(round(19.5 - r * math.cos(a))), (210, 30, 24))
    return im


# --- the plates -----------------------------------------------------------------------------------------------------
def plate(label, first, last, now):
    """A line's hour plate, 60 x 24: the line's name, FIRST and LAST."""
    im = Img(60, 24, CLEAR)
    blue, white = (28, 52, 120), (240, 240, 232)
    if now:
        blue, white = mix(blue, (110, 116, 120), 0.55), (200, 196, 180)
    im.rect(0, 0, 60, 24, shade(blue, 0.7))
    im.rect(1, 1, 59, 23, blue)
    for s, y in ((label, 2), (f"FIRST {first}", 9), (f"LAST {last}", 16)):
        text(im, s, 30 - width(s) // 2, y, white)
    if now:
        r = random.Random(len(label) * 31 + 5)
        for _ in range(70):
            x, y = r.randrange(60), r.randrange(24)
            im.set(x, y, shade((120, 70, 40), r.uniform(0.7, 1.1)))
    return im


# --- the winder and the switch --------------------------------------------------------------------------------------
def winder(now):
    im = Img(24, 28, CLEAR)
    box = (150, 120, 60) if not now else (104, 70, 44)
    im.rect(0, 0, 24, 28, shade(box, 0.6))
    im.rect(1, 1, 23, 27, box)
    im.disc(12, 12, 7, shade(box, 0.75))
    if not now:
        im.disc(12, 12, 2, (40, 34, 30))                         # the arbor
        im.rect(12, 11, 21, 13, (210, 200, 180))                 # the crank's arm
        im.disc(20, 12, 2, (60, 40, 30))                         # its knob
    else:
        r = random.Random(41)
        for _ in range(90):
            im.set(r.randrange(1, 23), r.randrange(1, 27), shade((120, 64, 36), r.uniform(0.7, 1.2)))
        im.disc(12, 12, 2, (20, 16, 14))                         # the arbor's hole, the crank gone
    return im


def switch(state):
    """state 0 going THEN, 1 stopped THEN, 2 NOW dead."""
    im = Img(24, 28, CLEAR)
    box = (70, 76, 84) if state < 2 else (96, 70, 50)
    im.rect(0, 0, 24, 28, shade(box, 0.6))
    im.rect(1, 1, 23, 27, box)
    lamp = [(60, 210, 90), (220, 50, 40), (40, 30, 26)][state]
    im.disc(12, 5, 3, lamp)
    im.rect(10, 10, 14, 25, (30, 30, 32))                        # the slot
    if state == 0:
        im.rect(9, 9, 15, 14, (220, 220, 210))                   # the lever up
    elif state == 1:
        im.rect(9, 21, 15, 26, (220, 220, 210))                  # the lever down
    else:
        r = random.Random(43)
        for _ in range(90):
            im.set(r.randrange(1, 23), r.randrange(1, 27), shade((120, 64, 36), r.uniform(0.7, 1.2)))
    return im


# --- the shutter ----------------------------------------------------------------------------------------------------
def shutter(now):
    """64 x 96, from its bottom rail (the last rows) up: slats 6 high."""
    im = Img(64, 96, (0, 0, 0))
    body = (150, 164, 176) if not now else (120, 112, 100)
    r = random.Random(57 if now else 56)
    for y in range(96):
        k = (95 - y) % 6
        f = (0.62, 1.1, 1.0, 0.95, 0.9, 0.82)[k]
        for x in range(64):
            c = shade(body, f)
            if now and r.random() < 0.08:
                c = shade((132, 70, 40), r.uniform(0.7, 1.15))
            im.set(x, y, c)
    im.rect(0, 92, 64, 96, (70, 72, 76) if not now else (80, 60, 44))       # the bottom rail
    im.rect(28, 88, 36, 92, (40, 40, 44))                        # its handle
    return im


# --- the stand ------------------------------------------------------------------------------------------------------
WOOD, PAD = (140, 96, 56), (60, 70, 52)


def trestle_front(im, x0):
    """A trestle seen from the front: two legs splayed, a cross bar, its head under the rail."""
    for y in range(12, 72):
        s = (y - 12) / 60
        for leg in (-1, 1):
            cx = x0 + leg * (2 + 6 * s)
            for dx in range(3):
                im.set(int(cx) + dx - 1, y, shade(WOOD, 0.9 if leg < 0 else 0.75))
    im.rect(x0 - 6, 44, x0 + 7, 47, shade(WOOD, 0.8))            # the cross bar
    im.rect(x0 - 5, 10, x0 + 6, 16, shade(WOOD, 1.05))           # its head


def stand_front():
    im = Img(128, 72, CLEAR)
    for x0 in (14, 113):
        trestle_front(im, x0)
    im.rect(0, 6, 128, 12, shade(WOOD, 1.1))                     # the rail
    im.rect(0, 4, 128, 7, PAD)                                   # its felt pad, on which a leaf leans
    im.rect(0, 12, 128, 13, shade(WOOD, 0.6))
    return im


def stand_side():
    """A trestle from the side: an A of two legs, the rail's end at its top."""
    im = Img(24, 72, CLEAR)
    for y in range(12, 72):
        s = (y - 12) / 60
        for leg in (-1, 1):
            cx = 12 + leg * (1 + 9 * s)
            for dx in range(3):
                im.set(int(cx) + dx - 1, y, shade(WOOD, 0.85))
    im.rect(4, 44, 20, 47, shade(WOOD, 0.75))
    im.rect(8, 4, 16, 13, shade(WOOD, 1.1))                      # the rail's end
    im.rect(8, 3, 16, 5, PAD)
    return im


# --- the fall ---------------------------------------------------------------------------------------------------------
def splinter(k):
    im = Img(16, 10, CLEAR)
    r = random.Random(70 + k)
    a = r.uniform(-0.6, 0.6)
    for i in range(14):
        x, y = 1 + i, 5 + int((i - 7) * a)
        for dy in range(3):
            im.set(x, y + dy, shade(WOOD, r.uniform(0.6, 1.1)))
    return im


def dust(k):
    im = Img(48, 32, CLEAR)
    r = random.Random(90 + k)
    for _ in range(9):
        cx, cy, rad = r.uniform(10, 38), r.uniform(12, 26), r.uniform(5, 10) + 2 * k
        for y in range(32):
            for x in range(48):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if d < rad:
                    old = im.px[y * 48 + x]
                    a = int(min(200, old[3] + 70 * (1 - d / rad)))
                    im.px[y * 48 + x] = [150, 140, 120, a]
    return im


def make(out):
    import map_night
    for f, v in enumerate(map_night.HOURS):
        L = chr(65 + f)
        out[f"sprites/AJNG{L}0.png"] = clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = clock(v, "now").png(grab=(20, 40))
    for k in range(12):
        out[f"sprites/AJNH{chr(65 + k)}0.png"] = seconds(k).png(grab=(20, 40))
    for p, label, first, last, _ in map_night.LINES:
        L = chr(65 + p)
        out[f"sprites/AJNP{L}0.png"] = plate(label, map_night.hm(first), map_night.hm(last), False).png(grab=(30, 24))
        out[f"sprites/AJNQ{L}0.png"] = plate(label, map_night.hm(first), map_night.hm(last), True).png(grab=(30, 24))
    out["sprites/AJNWA0.png"] = winder(False).png(grab=(12, 28))
    out["sprites/AJNWB0.png"] = winder(True).png(grab=(12, 28))
    for s in range(3):
        out[f"sprites/AJNX{'ABC'[s]}0.png"] = switch(s).png(grab=(12, 28))
    out["textures/AJNSHT.png"] = shutter(False).png()
    out["textures/AJNSHN.png"] = shutter(True).png()
    out["textures/AJNSTR.png"] = stand_front().png()
    out["textures/AJNSTS.png"] = stand_side().png()
    for k in range(4):
        out[f"sprites/AJNB{'ABCD'[k]}0.png"] = splinter(k).png(grab=(8, 5))
    for k in range(3):
        out[f"sprites/AJNU{'ABC'[k]}0.png"] = dust(k).png(grab=(24, 32))
