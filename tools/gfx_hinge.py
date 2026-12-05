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
MAP27's eve in the Institute's look with its leaves (AJAR_LOOK27=2, tools/look27.py; hinge.zs Institute()): doors 1, 2,
3 and the night room's (Look 1, 2, 3, 5) are the Institute's panelled double doors in its oil paint (MAP11's Post Box:
the lobby's green), drawn here at the size of id's door each stands for, with the same brass numeral (none on 5):
  AJHIL1..3, 5   patch: the door
  AJV1..3, 5 A0  sprite: leaning and hung (as AJHn)
  AJHIH1..3, 5   graphic: in the hand
  AJHIB1..3, 5   texture: seen shut from its own room (AJHIB5 drawn 128 high, as AJHB5)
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


INSTITUTE = (1, 2, 3, 5)             # the looks that have the Institute's door (hinge.zs Institute): not The Chasm's (6)


def institute_door(n):
    """The Institute's panelled double door for look n, as big as id's door it stands for: two leaves in the lobby's
    green oil paint (gfx_institute's Post Box), two raised panels each, the paint flaking, a steel kick plate, the
    handles at the meeting stiles."""
    import gfx_institute as I
    w, h = DOORS[n][1], DOORS[n][2]
    rnd = random.Random(2700 + n)
    c = shade(I.IGREEN, 0.92)
    im = Img(w, h, c)
    for y in range(h):
        for x in range(w):
            im.set(x, y, shade(c, 1 + rnd.uniform(-0.03, 0.03)))
    rail, stile, low = max(8, h // 12), 10, max(12, h // 8)
    mid = round(h * 0.56)
    for x0 in (0, w // 2):
        x1 = x0 + w // 2
        for (py0, py1) in ((rail, mid - 4), (mid + 5, h - low - 4)):
            px0, px1 = x0 + stile, x1 - stile
            im.rect(px0, py0, px1, py1, shade(c, 0.9))
            im.rect(px0, py0, px1, py0 + 1, shade(c, 0.6))              # the panel sunk into its frame
            im.rect(px0, py0, px0 + 1, py1, shade(c, 0.66))
            im.rect(px0, py1 - 1, px1, py1, shade(c, 1.22))
            im.rect(px1 - 1, py0, px1, py1, shade(c, 1.16))
            im.rect(px0 + 4, py0 + 4, px1 - 4, py1 - 4, shade(c, 1.04))  # its raised field
            im.rect(px0 + 4, py0 + 4, px1 - 4, py0 + 5, shade(c, 1.18))
            im.rect(px0 + 4, py1 - 5, px1 - 4, py1 - 4, shade(c, 0.74))
        im.rect(x0 + 2, h - low + 2, x1 - 2, h - 2, shade(I.KHAKI, 0.9))     # the kick plate, steel
        im.frame(x0 + 2, h - low + 2, x1 - 2, h - 2, shade(I.KHAKI, 0.6), 1)
        for xx in (x0 + 5, x1 - 6):
            im.set(xx, h - low + 5, shade(I.KHAKI, 1.4))
            im.set(xx, h - 5, shade(I.KHAKI, 1.4))
    im.rect(w // 2 - 1, 0, w // 2 + 1, h, shade(c, 0.42))                  # where the leaves meet
    for hx in (w // 2 - 7, w // 2 + 5):                                   # the handles
        im.rect(hx, mid - 14, hx + 2, mid + 6, (52, 48, 40))
        im.rect(hx, mid - 14, hx + 1, mid + 6, (110, 100, 80))
    im.frame(0, 0, w, h, shade(c, 0.45), 2)
    I.peel(im, rnd, 4, h - low, 4, (150, 140, 112))                      # the paint come away in flakes
    I.drips(im, rnd, 3, (96, 78, 48), 0, h // 2)
    I.scuffs(im, rnd, h - low - 20, h - 2, 30, (40, 36, 32))
    I.grime(im, rnd, 14)
    im.noise(3, 2705 + n)
    return im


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
    tex.append("\n// MAP27's eve, AJAR_LOOK27=2 (tools/gfx_hinge.py): the Institute's panelled doors, Ajar's brass numerals\n")
    for n in INSTITUTE:
        face, w, h = DOORS[n]
        out[f"patches/AJHIL{n}.png"] = institute_door(n).png()
        body = f'\tPatch "AJHIL{n}", 0, 0\n'
        if n <= 4:
            body += f'\tPatch "AJHN{n}", {w // 2 - PW // 2}, 12\n'
        sx, sy = w / 64, h / 96
        tex.append(f"Sprite AJV{n}A0, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n\tOffset {w // 2}, {h}\n{body}}}\n")
        tex.append(f"Graphic AJHIH{n}, {w}, {h}\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")
        tall = f"\tYScale {h / 128:.6f}\n" if n == 5 else ""
        tex.append(f"WallTexture AJHIB{n}, {w}, {h}\n{{\n{tall}{body}}}\n")
    out["textures/AJHSEAL.png"] = seal().png()
    out["textures.txt"] = out["textures.txt"] + "".join(tex).encode()
