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
  AJH7..9, AJHH7..9, AJHB7..9  the same for MAP27's doors 1, 2, 3 on Refueling Base (hinge.zs Look 7, 8, 9): id's
                 BIGDOOR4, BIGDOOR4, BIGDOOR1 by name (its doors 44, 65, 162), no numeral (the lab's looks 1 to 4 keep
                 theirs)
Ajar's own drawing:
  AJHN1..AJHN4   patch: the brass numeral plate, 20 by 28
  AJHP A..D 0    sprite: the same plate over the mouth of the door's own room (a wall sprite)
  AJHSEAL        texture: a doorway boarded up for good (AFTER, where the eve left it empty), 128 by 128
MAP27's eve in the Institute's look (AJAR_LOOK27 unset or 1, tools/look27.py; hinge.zs Institute()): doors 1, 2, 3 and
the night room's (Look 7, 8, 9, 5) are the Institute's ordinary colour doors, the doors every level of it has (PLAN.md,
"MAP27: the eve's doors are the Institute's ordinary doors"; on Refueling Base "MAP27 on Refueling Base: stage 1 as
built"): GREEN, PINK, YELLOW and VIOLET (EVE_COLOUR; not BLUE, the blue card's; YELLOW for the exit's door since ORANGE
and TEAL, the Pairs' colours, have no surround of their own and so are no whole colour door). They are drawn as MAP26 draws its 128 wide doors: the one ordinary leaf of the colour, leaning
and in the hand as every door (gfx.py's sprite AJD<colour> at scale 1, 64 by 96; the picture AJDR<colour>: hinge.zs
ShowDoor, Hand), hung as wide and as high as the opening (leaf.zs). No numeral (the glyph and the colour are its name).
Only the face seen shut needs a texture of its own here:
  AJHIB7..9, 5   texture: seen shut from its own room, the one leaf AJDR<colour> scaled to the face, 128 wide by the
                 door's height (AJHIB5 128 high, as AJHB5)
(A double door, two leaves side by side, was built first on 2026-12-05 and taken out the same day: it was a new door.)
"""
import random

from gfx import Img, digit, shade

DOORS = {1: ("BIGDOOR7", 128, 128), 2: ("BIGDOOR1", 128, 96), 3: ("BIGDOOR7", 128, 128), 4: ("BIGDOOR7", 128, 128),
         5: ("BIGDOOR6", 128, 112),         # tools/map_hinge.py DOORS: each door's face texture and its size in the IWAD
         6: ("BIGDOOR3", 128, 128),         # (6: MAP27's The Chasm's door, hinge door 5: hinge.zs Look 6)
         7: ("BIGDOOR4", 128, 128), 8: ("BIGDOOR4", 128, 128), 9: ("BIGDOOR1", 128, 96)}    # (MAP27's doors 1 to 3)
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


EVE_COLOUR = {7: 3, 8: 6, 9: 4, 5: 5}      # look -> its colour on the eve (GREEN, PINK, YELLOW, VIOLET; hinge.zs Colour):
                                           # not The Chasm's (6), id's at both times


def make(out):
    tex = ["\n// The hinge lab (tools/gfx_hinge.py): id's door textures from the player's IWAD, Ajar's brass numerals\n"]
    for n, (face, w, h) in DOORS.items():
        body = f'\tPatch "{face}", 0, 0\n'
        if n <= 4:                                  # (5 to 9, MAP27's doors: no numeral)
            out[f"patches/AJHN{n}.png"] = plate(n).png()
            out[f"sprites/AJHP{'ABCDE'[n - 1]}0.png"] = plate(n).png(grab=(PW // 2, PH))
            px, py = w // 2 - PW // 2, 12
            body += f'\tPatch "AJHN{n}", {px}, {py}\n'
        sx, sy = w / 64, h / 96
        tex.append(f"Sprite AJH{n}A0, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n\tOffset {w // 2}, {h}\n{body}}}\n")
        tex.append(f"Graphic AJHH{n}, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")
        tall = f"\tYScale {h / 128:.6f}\n" if n == 5 else ""
        tex.append(f"WallTexture AJHB{n}, {w}, {h}\n{{\n{tall}{body}}}\n")
    tex.append("\n// MAP27's eve (tools/gfx_hinge.py): the colour door seen shut, its one leaf scaled to the face\n")
    for n, c in EVE_COLOUR.items():
        face, w, h = DOORS[n]
        tall = 128 if n == 5 else h
        tex.append(f'WallTexture AJHIB{n}, 64, 96\n{{\n\tXScale {64 / w:.6f}\n\tYScale {96 / tall:.6f}\n'
                   f'\tPatch "AJDR{c}", 0, 0\n}}\n')
    out["textures/AJHSEAL.png"] = seal().png()
    out["textures.txt"] = out["textures.txt"] + "".join(tex).encode()
