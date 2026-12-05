"""The hinge lab's pictures (map HINGE, tools/map_hinge.py; src/zscript/hinge.zs).

Nothing of id's is drawn here: a hinge door wears id's own door texture, which the player's IWAD gives when the game
loads. TEXTURES (appended to textures.txt) puts it together from the IWAD's texture by name (BIGDOOR7, BIGDOOR1: a
texture may be a patch of another in TEXTURES) and a brass numeral of Ajar's:
  AJH1..AJH4 A0  sprite: hinge door n, leaning and hung (as Ajar's door sprites, 64 by 96 at scale 1: leaf.zs scales
                 a hung leaf to its opening)
  AJHH1..AJHH4   graphic: door n in the hand (the status bar)
  AJHB1..AJHB4   texture: door n seen shut from its own room (its far face, while it hangs nowhere)
  AJH5, AJHH5, AJHB5  the same for MAP27's night room's door (hinge.zs Look 5): id's BIGDOOR6 by name, no numeral; AJHB5
                 is drawn 128 high (YScale), so that it fills a 128 by 128 doorway as the others do
  AJH6, AJHH6, AJHB6  the same for MAP27's The Chasm's door (hinge door 5, Look 6): id's BIGDOOR3 by name, no numeral
Ajar's own drawing:
  AJHN1..AJHN4   patch: the brass numeral plate, 20 by 28
  AJHP A..D 0    sprite: the same plate over the mouth of the door's own room (a wall sprite)
  AJHSEAL        texture: a doorway boarded up for good (AFTER, where the eve left it empty), 128 by 128
MAP27's eve in the Institute's look (AJAR_LOOK27 unset or 1, tools/look27.py; hinge.zs Institute()): doors 1, 2, 3 and
the night room's (Look 1, 2, 3, 5) are the Institute's ordinary colour doors, the doors every level of it has (PLAN.md,
"MAP27: the eve's doors are the Institute's ordinary doors"): BLUE, GREEN, YELLOW and VIOLET (EVE_COLOUR; RED is the
level's found door). Nothing is drawn here: each is 128 wide, so it is a double door, two of the game's leaves of its
colour side by side (gfx.door's AJDR<colour>, 64 by 96, twice: a 128 by 96 picture), with no numeral (the glyph and
the colour are its name), scaled in TEXTURES to the size of id's door it stands for:
  AJV1..3, 5 A0  sprite: leaning and hung (shown 64 by 96 at scale 1, as AJHn: hinge.zs and leaf.zs scale it to the
                 door's size, 128 wide)
  AJHIH1..3, 5   graphic: in the hand, 96 high as every door in the hand, as wide as the door's shape makes it
  AJHIB1..3, 5   texture: seen shut from its own room, the door's size (AJHIB5 128 high, as AJHB5)
"""
import random

from gfx import Img, digit, shade

DOORS = {1: ("BIGDOOR7", 128, 128), 2: ("BIGDOOR1", 128, 96), 3: ("BIGDOOR7", 128, 128), 4: ("BIGDOOR7", 128, 128),
         5: ("BIGDOOR6", 128, 112),         # tools/map_hinge.py DOORS: each door's face texture and its size in the IWAD
         6: ("BIGDOOR3", 128, 128)}         # (6: MAP27's The Chasm's door, hinge door 5: hinge.zs Look 6)
BRASS, RIM, INK = (206, 164, 72), (120, 88, 36), (52, 36, 18)
PW, PH = 20, 28


def plate(n):
    im = Img(PW, PH, BRASS)
    im.noise(10, 40 + n)
    im.frame(0, 0, PW, PH, RIM, 2)
    for x, y in ((3, 3), (PW - 4, 3), (3, PH - 4), (PW - 4, PH - 4)):
        im.set(x, y, INK)
    digit(im, str(n), 4, 4, INK, 4)
    return im


def seal():
    im = Img(128, 128, (26, 23, 21))
    im.noise(5, 77)
    rnd = random.Random(78)
    for k, y in enumerate((14, 44, 76, 104)):
        wood = shade((150, 118, 78), rnd.uniform(0.8, 1.05))
        tilt = rnd.choice((-5, -3, 3, 5))
        for x in range(128):
            top = y + round(tilt * (x - 64) / 64)
            for yy in range(top, top + 16):
                edge = yy in (top, top + 15)
                grain = 0.88 if (yy - top) in (5, 10) and (x + k * 11) % 29 > 4 else 1
                im.set(x, yy, shade(wood, 0.6 if edge else grain))
        for nx in (6, 121):
            ny = y + round(tilt * (nx - 64) / 64) + 8
            im.disc(nx, ny - 3, 1, (58, 56, 60))
            im.disc(nx, ny + 3, 1, (58, 56, 60))
    return im


EVE_COLOUR = {1: 2, 2: 3, 3: 4, 5: 5}      # look -> its colour on the eve (BLUE, GREEN, YELLOW, VIOLET; hinge.zs Colour):
                                           # not The Chasm's (6), id's at both times


def make(out):
    tex = ["\n// The hinge lab (tools/gfx_hinge.py): id's door textures from the player's IWAD, Ajar's brass numerals\n"]
    for n, (face, w, h) in DOORS.items():
        body = f'\tPatch "{face}", 0, 0\n'
        if n <= 4:                                  # (5, MAP27's night room's door, and 6, The Chasm's: no numeral)
            out[f"patches/AJHN{n}.png"] = plate(n).png()
            out[f"sprites/AJHP{'ABCDE'[n - 1]}0.png"] = plate(n).png(grab=(PW // 2, PH))
            px, py = w // 2 - PW // 2, 12
            body += f'\tPatch "AJHN{n}", {px}, {py}\n'
        sx, sy = w / 64, h / 96
        tex.append(f"Sprite AJH{n}A0, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n\tOffset {w // 2}, {h}\n{body}}}\n")
        tex.append(f"Graphic AJHH{n}, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")
        tall = f"\tYScale {h / 128:.6f}\n" if n == 5 else ""
        tex.append(f"WallTexture AJHB{n}, {w}, {h}\n{{\n{tall}{body}}}\n")
    tex.append("\n// MAP27's eve (tools/gfx_hinge.py): the Institute's colour doors, two of the game's leaves side by side\n")
    for n, c in EVE_COLOUR.items():
        face, w, h = DOORS[n]
        body = f'\tPatch "AJDR{c}", 0, 0\n\tPatch "AJDR{c}", 64, 0\n'          # gfx.door(c), twice: 128 by 96
        tex.append(f"Sprite AJV{n}A0, 128, 96\n{{\n\tXScale 2.0\n\tYScale 1.0\n\tOffset 64, 96\n{body}}}\n")
        tex.append(f"Graphic AJHIH{n}, 128, 96\n{{\n\tXScale {128 * h / (96 * w):.6f}\n\tYScale 1.0\n{body}}}\n")
        tall = 128 if n == 5 else h
        tex.append(f"WallTexture AJHIB{n}, 128, 96\n{{\n\tXScale {128 / w:.6f}\n\tYScale {96 / tall:.6f}\n{body}}}\n")
    out["textures/AJHSEAL.png"] = seal().png()
    out["textures.txt"] = out["textures.txt"] + "".join(tex).encode()
