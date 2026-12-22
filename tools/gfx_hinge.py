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

The Flip door (the flip lab, 2026-12-06; PLAN.md "The flip lab (built 2026-12-06)"; hinge.zs Flip*): a wide door of the
hinge lab with two far sides, ORANGE (its first) and TEAL (its second), drawn as the Institute's ordinary leaf (64 by
96: Ajar's two panels and knob) in the manner of MAP27's eve doors (leaning at scale 1, hung scaled to the opening):
  AJFA, AJFB A0  sprite: leaning, and AJFAA0 / AJFBA0 in the hand: the leaf halved down the middle, ORANGE on the
                 hinge side, TEAL on the knob side, and a brass pointer (an arrow, up) on the half that comes next (A:
                 ORANGE next, B: TEAL next); the other half's panels darker
  AJFC, AJFD A0  sprite: hung, opening onto ORANGE (C) or TEAL (D): the leaf in that colour, a small tab of the other
                 colour at its top corner on the hinge side, and the Flip's glyph (two arrows, one each way) in white
  AJFE, AJFG A0  sprite: the same ten years old (the old self AFTER in a frame of Ajar's), aged as then.zs's ten-year
                 old doors (gfx_olddoor.ten_years' manner)
  AJFP1..4       patch: the leaves of C, D, E, G (for the textures below)
  AJFS1, AJFS2   texture: seen shut on a line (a far face of its while it does not open there; ORANGE, TEAL), the hung
                 leaf at 64 by 96 (the far faces scale it to 128 by 128, as a colour door's AJDRn)
  AJFO1, AJFO2   texture: the same ten years old (AFTER: the old self shut, its far face)
  AJFQ1, AJFQ2   texture: AJFO1, AJFO2 scaled to 128 by 128: the Doom door's face of a hinge doorway AFTER that holds
                 the old self (hinge.zs AfterFrameFace, MOVED; on the face's top, unscaled)
  AJFTO, AJFTT   texture and flat: the surround of the far sides' recesses, ORANGE and TEAL (as gfx.py's AJTRn)
ORANGE and TEAL are the colours of the Pairs (MAP12, MAP20, MAP32: gfx.PAIR_COLOURS); the Flip takes the same two
paints (the brief's), and its leaf is told from a Pair's by the halves, the pointer and its glyph.
MAP27's Flip (the second version's stage (a), 2026-12-07: PLAN.md "MAP27, the second version, stage (a)"; hinge.zs
FlipSprite, FlipTex), in place of its GREEN and PINK doors: the same drawing (make_flip, FLIP27) in GREEN (its first
side, the store) and PINK (its second, the south-east hall), gfx.DOOR_COLOURS' 3 and 6, the Institute's own doors':
  AJFH, AJFI A0  leaning and in the hand, GREEN or PINK next (as AJFA, AJFB)
  AJFK, AJFV A0  hung, onto GREEN or PINK (as AJFC, AJFD); AJFW, AJFX A0 ten years old (as AJFE, AJFG)
  AJFP5..8       their patches
  AJFS3, AJFS4, AJFO3, AJFO4, AJFQ3, AJFQ4   as AJFS1 ... AJFQ2, every one drawn 128 by 128 (XScale 0.5, YScale 0.75):
                 MAP27's far faces are hinge doorways' (map_hinge.hinge_faces), unscaled, as AJHIB7's
  no surround of their own: the store's and the hall's recesses stay as built
The 64 Flip (the lab FLIP, 2026-12-11: PLAN.md "The Flip as an ordinary door: the lab FLIP"; flip.zs), an ordinary
door of Ajar's, 64 wide, with two far sides, YELLOW (its first) and PINK (its second), gfx.DOOR_COLOURS' 4 and 6: the
same drawing (make_flip, FLIP64), new only in an edge round the pointer and the glyph (the flip lab's read on ORANGE
and TEAL; on YELLOW a white glyph and a brass pointer were lost: make_flip(edge=True)), and no ten-year-old self:
  AJFF, AJFL A0  leaning and in the hand, YELLOW or PINK next (as AJFA, AJFB)
  AJFY, AJFZ A0  hung, onto YELLOW or PINK (as AJFC, AJFD)
  AJFP9, AJFP10  their patches
  AJFS5, AJFS6   texture: as AJFS1, AJFS2, 64 by 96 unscaled (a colour door's far side's AJDRn): its far sides' faces
  no surround of their own: its far sides are ajarmap.recess'es of YELLOW and PINK, in those colours' own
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
    make_flip(out)                                      # the flip lab's
    make_flip(out, **FLIP27)                            # MAP27's
    make_flip(out, **FLIP64)                            # the 64 Flip's (the lab FLIP)
    make_gate(out)


# --- the Flip door (the flip lab) ------------------------------------------------------------------------------
FLIP = {1: (230, 120, 40), 2: (40, 170, 160)}       # ORANGE (the first side), TEAL (the second): gfx.PAIR_COLOURS
# make_flip's two sets: the colours (side 1, side 2), the sprites (leaning next 1, next 2, hung 1, 2, old 1, 2), the
# first patch number, the textures' numbers (side 1, side 2), every texture 128 by 128 (MAP27's), the surrounds
FLIP_LAB = dict(colours=FLIP, sprites=("AJFA", "AJFB", "AJFC", "AJFD", "AJFE", "AJFG"), patch=1, tex=(1, 2), wide=False,
                trims=True)
FLIP27 = dict(colours={1: (60, 170, 80), 2: (240, 120, 180)},      # GREEN, PINK: gfx.DOOR_COLOURS 3, 6
              sprites=("AJFH", "AJFI", "AJFK", "AJFV", "AJFW", "AJFX"), patch=5, tex=(3, 4), wide=True, trims=False)
# the Flip as an ordinary door (the lab FLIP, 2026-12-11: src/zscript/flip.zs; PLAN.md "The Flip as an ordinary door: the
# lab FLIP"): the same drawing at 64 wide in YELLOW (its first side) and PINK (its second), gfx.DOOR_COLOURS 4 and 6;
# no old self (a map with times does not take it), no surround (its sides are YELLOW's and PINK's own far sides, with
# their own surrounds), the glyph edged dark (white alone does not stand out on YELLOW)
FLIP64 = dict(colours={1: (215, 170, 40), 2: (240, 120, 180)},      # YELLOW, PINK: gfx.DOOR_COLOURS 4, 6
              sprites=("AJFF", "AJFL", "AJFY", "AJFZ", None, None), patch=9, tex=(5, 6), wide=False, trims=False, aged=False,
              edge=True)
FLIP_BRASS, FLIP_INK = (232, 196, 92), (70, 50, 20)


def flip_glyph(im, cx, cy, c, edge=None):
    """The Flip's mark: two arrows, the upper one to the right, the lower one to the left. `edge`: a colour drawn
    first one pixel round it (the 64 Flip's: white on YELLOW)."""
    if edge:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)):
            flip_glyph(im, cx + dx, cy + dy, edge)
    for y, d in ((cy - 5, 1), (cy + 5, -1)):
        im.rect(cx - 9, y - 1, cx + 10, y + 2, c)
        tip = cx + 12 * d
        for k in range(7):                              # the head: a triangle, its point at the tip
            im.rect(tip - d * k, y - k, tip - d * k + 1, y + k + 1, c)


def flip_leaf(nxt, colours=FLIP, edge=False):
    """Leaning and in the hand: the two halves, and the brass pointer on the half that comes next (1, 2). `edge`: the
    pointer edged dark (the 64 Flip's: brass on YELLOW)."""
    from gfx import shade
    im = Img(64, 96)
    for half, (x1, x2) in ((1, (0, 32)), (2, (32, 64))):
        base = colours[half]
        dim = 1.0 if half == nxt else 0.72
        im.rect(x1, 0, x2, 96, shade(base, dim))
        for y1, y2 in ((8, 44), (52, 88)):
            im.rect(x1 + 6, y1, x2 - 6, y2, shade(base, 0.8 * dim))
            im.frame(x1 + 6, y1, x2 - 6, y2, shade(base, 0.55 * dim), 2)
    im.noise(6, 60 + nxt)
    im.frame(0, 0, 64, 96, (60, 44, 30), 3)
    im.rect(31, 3, 33, 93, FLIP_BRASS)                  # the brass seam between the halves
    im.disc(57, 49, 3, (235, 215, 140))                 # the knob
    # the pointer: a brass arrow up the middle of the next half, from the foot panel to the head panel
    cx = 16 if nxt == 1 else 48
    if edge:                                            # its dark edge, one pixel round it
        im.rect(cx - 4, 22, cx + 5, 81, FLIP_INK)
        for k in range(12):
            im.rect(cx - 12 + k, 21 - k, cx + 13 - k, 24 - k, FLIP_INK)
        im.disc(cx, 82, 6, FLIP_INK)
    im.rect(cx - 3, 22, cx + 4, 80, FLIP_BRASS)
    for k in range(12):
        im.rect(cx - 11 + k, 22 - k, cx + 12 - k, 23 - k, FLIP_BRASS)
    im.rect(cx - 2, 26, cx + 3, 78, shade(FLIP_BRASS, 0.82))
    im.disc(cx, 82, 5, FLIP_BRASS)
    im.disc(cx, 82, 2, FLIP_INK)
    return im


def flip_hung(side, colours=FLIP, edge=False):
    """Hung, opening onto `side`: the leaf in its colour, a tab of the other colour, the Flip's glyph (`edge`: edged
    dark, flip_glyph)."""
    from gfx import shade
    base, other = colours[side], colours[3 - side]
    im = Img(64, 96, base)
    im.frame(0, 0, 64, 96, shade(base, 0.45), 3)
    for y1, y2 in ((8, 44), (52, 88)):
        im.rect(9, y1, 55, y2, shade(base, 0.8))
        im.frame(9, y1, 55, y2, shade(base, 0.55), 2)
    im.noise(6, 70 + side)
    im.disc(53, 49, 3, (235, 215, 140))
    im.rect(3, 3, 15, 17, other)                        # the tab: the other side, small, at the top of the hinge edge
    im.frame(3, 3, 15, 17, shade(other, 0.5), 1)
    flip_glyph(im, 32, 26, (245, 245, 235), shade(base, 0.4) if edge else None)
    return im


def flip_aged(im, seed):
    """Ten years on it (an old self AFTER): as gfx_olddoor.ten_years ages a colour door."""
    import random as _r
    import gfx_olddoor as O
    from gfx import shade
    rnd = _r.Random(seed)
    for i, p in enumerate(im.px):
        x, y = i % im.w, i // im.w
        glyph = p[0] > 230 and p[1] > 230 and p[2] > 220
        q = O.toward(p, O.grey(p), 0.42)
        q = shade(q, 0.74 + 0.06 * rnd.random())
        if glyph:
            q = O.toward(q, (196, 182, 136), 0.6)
        if y > 80 and rnd.random() < 0.2 + (y - 80) * 0.04:
            q = shade(q, 0.7)
        if (x - 53) ** 2 + (y - 49) ** 2 < 64 and rnd.random() < 0.5:
            q = shade(q, 0.75)
        im.px[i] = list(q) + [255]
    off = O.peel(im.w, im.h, seed + 20, lambda x, y: -0.22 + 0.4 * (y / 95) ** 4 + (0.12 if min(x, 63 - x) < 3 else 0))
    O.bare(im, off, seed + 40)
    return im


def make_flip(out, colours=FLIP, sprites=FLIP_LAB["sprites"], patch=1, tex=(1, 2), wide=False, trims=True, aged=True,
              edge=False):
    """One Flip's pictures (the module's docstring): the lab's by default, MAP27's by FLIP27, the 64 Flip's by FLIP64
    (`aged` False: no old self, the last two `sprites` None; `edge`: the glyph edged dark)."""
    from gfx import shade
    out[f"sprites/{sprites[0]}A0.png"] = flip_leaf(1, colours, edge).png(grab=(32, 96))
    out[f"sprites/{sprites[1]}A0.png"] = flip_leaf(2, colours, edge).png(grab=(32, 96))
    num = dict(zip((1, 2), tex))
    scale = "\tXScale 0.500000\n\tYScale 0.750000\n"
    lines = ["\n// The Flip door (tools/gfx_hinge.py, make_flip): seen shut on a line, the hung leaf\n"]
    for k, (spr, side, old) in enumerate(((sprites[2], 1, False), (sprites[3], 2, False), (sprites[4], 1, True),
                                          (sprites[5], 2, True))[:4 if aged else 2], patch):
        im = flip_hung(side, colours, edge)
        if old:
            im = flip_aged(im, 900 + side)
        out[f"sprites/{spr}A0.png"] = im.png(grab=(32, 96))
        out[f"patches/AJFP{k}.png"] = im.png()
        name = f"AJF{'O' if old else 'S'}{num[side]}"
        lines.append(f'WallTexture {name}, 64, 96\n{{\n{scale if wide else ""}\tPatch "AJFP{k}", 0, 0\n}}\n')
        if old:
            lines.append(f'WallTexture AJFQ{num[side]}, 64, 96\n{{\n{scale}\tPatch "AJFP{k}", 0, 0\n}}\n')
    out["textures.txt"] = out["textures.txt"] + "".join(lines).encode()
    if not trims:
        return
    for side, tag in ((1, "O"), (2, "T")):
        rgb = FLIP[side]
        t = Img(64, 64, shade(rgb, 0.7))
        t.noise(5, 80 + side)
        for y in range(0, 64, 16):
            t.rect(0, y, 64, y + 1, shade(rgb, 0.4))
        out[f"textures/AJFT{tag}.png"] = t.png()
        out[f"flats/AJFT{tag}.png"] = t.png()

# --- the gate of three leaves (the gate lab, 2026-12-07; PLAN.md "The gate lab (built 2026-12-07)"; hinge.zs Gate*) ---
# Since 2026-12-21 (Vadim's pick from a look board) the leaves are brown tech, id's BIGDOOR4 made wide: tools/gfx_gate27.py,
# which also builds the rusted age under names of its own (AJGK, AJGD/AJGI/AJGW, AJGJ, AJGT, AJGE: its docstring). What
# follows is the timber gate as it was, kept behind AJAR_GATE27=0:
# Three hinge doors (8 left, 9 middle, 10 right) that are one gate: each leaf is id's BIGDOOR5 (wood and iron, by name
# from the player's IWAD) with its third of one drawing of Ajar's over the three, 384 by 128: an iron arch rising from
# the left leaf's foot over the middle leaf's crown down to the right leaf's foot, two iron straps across all three
# with spear tips at the gate's two outer edges only, and a boss with a ring on the middle leaf. Leaning apart each
# tells its place without a word (the arch rising, its crown, the arch falling; a strap's tip on the left, none, on
# the right); side by side in order they are the one gate.
#   AJGO1..3        patch: the drawing's thirds (transparent but for the iron)
#   AJGA, AJGB, AJGC A0  sprite: leaf 1, 2, 3 leaning and hung (as the hinge doors: 128 by 128 at the actor's scale 2, 1.33)
#   AJGH1..3        graphic: in the hand
#   AJGS1..3        texture: seen shut on a far side (its own, in the gatehouse; a recess made with fit=True scales it
#                   by 0.5 and 0.75, so it is 64 by 96 in the world as the Flip's AJFSn)
#   AJGF1..3        texture: the same at 128 by 128 unscaled (a Doom doorway's face: hinge.zs Face)
#   AJGP A0         sprite: the post at a seam out of order (an iron post 16 by 128)
#   AJGR A0, B0     sprite: rubble at the foot of the burst wall AFTER
#   AJGHOLE         texture: the burst wall's hole AFTER, a masked middle texture 96 by 112: broken edges round a hole
GATE_FACE = "BIGDOOR5"
IRON, IRON_HI, IRON_LO, RIVET = (126, 72, 42), (178, 116, 72), (72, 38, 22), (214, 192, 150)     # rusted: off id's black


def gate_drawing():
    import math
    im = Img(384, 128, (0, 0, 0, 0))
    cx, cy, rx, ry = 192, 134, 178, 110
    for y in range(128):
        for x in range(384):
            e = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            i = ((x - cx) / (rx - 13)) ** 2 + ((y - cy) / (ry - 13)) ** 2
            if e <= 1 and i >= 1:
                edge = e > 0.93 or i < 1.08
                im.set(x, y, IRON_HI if edge and y < cy - ry * 0.6 else IRON_LO if edge else IRON)
    for t in range(-60, 61, 12):                        # the arch's rivets
        a = math.radians(90 + t * 1.45)
        im.disc(round(cx + (rx - 6.5) * math.cos(a)), round(cy - (ry - 6.5) * math.sin(a)), 2, RIVET)
    for y0 in (10, 106):                                # the straps, tipped at the outer edges only
        im.rect(14, y0, 370, y0 + 9, IRON)
        im.rect(14, y0, 370, y0 + 2, IRON_HI)
        im.rect(14, y0 + 7, 370, y0 + 9, IRON_LO)
        for k in range(12):
            im.rect(14 - k, y0 + 4 - min(k, 4) // 2 - k // 3, 15 - k, y0 + 5 + k // 3 + min(k, 4) // 2, IRON)
            im.rect(369 + k, y0 + 4 - min(k, 4) // 2 - k // 3, 370 + k, y0 + 5 + k // 3 + min(k, 4) // 2, IRON)
        for x in range(30, 370, 32):
            im.disc(x, y0 + 4, 2, RIVET)
    im.disc(192, 66, 15, IRON_LO)                       # the boss and its ring, on the middle leaf
    im.disc(192, 66, 12, IRON)
    im.disc(192, 66, 5, IRON_HI)
    for a in range(0, 360, 3):
        r = math.radians(a)
        im.disc(round(192 + 11 * math.cos(r)), round(92 + 9 * math.sin(r)), 1, IRON_HI if a < 180 else IRON_LO)
    return im


def third(im, k):
    out = Img(128, 128, (0, 0, 0, 0))
    for y in range(128):
        out.px[y * 128:(y + 1) * 128] = [list(p) for p in im.px[y * 384 + 128 * (k - 1):y * 384 + 128 * k]]
    return out


def gate_post():
    im = Img(16, 128, IRON)
    im.noise(6, 991)
    im.rect(0, 0, 3, 128, IRON_HI)
    im.rect(13, 0, 16, 128, IRON_LO)
    for y in range(8, 128, 24):
        im.disc(8, y, 2, RIVET)
    for y0 in (0, 120):
        im.rect(0, y0, 16, y0 + 8, IRON_LO)
    return im


def rubble(seed):
    rnd = random.Random(seed)
    im = Img(72, 26, (0, 0, 0, 0))
    for _ in range(46):
        x, y = rnd.uniform(6, 66), rnd.uniform(4, 25)
        y = max(y, 26 - (36 - abs(x - 36)) * 0.62)
        r = rnd.randint(2, 5)
        c = shade(rnd.choice(((150, 140, 124), (120, 108, 92), (168, 158, 140), (96, 84, 70))), rnd.uniform(0.8, 1.1))
        im.disc(round(x), round(y), r, c)
    return im


def hole():
    """96 by 112, transparent but for broken edges along both sides and the top (the hole is open at the foot)."""
    rnd = random.Random(4242)
    im = Img(96, 112, (0, 0, 0, 0))
    left = [rnd.randint(3, 13) for _ in range(112)]
    right = [rnd.randint(3, 13) for _ in range(112)]
    top = [rnd.randint(4, 18) for _ in range(96)]
    for arr in (left, right, top):                      # broken, not noise: smooth it a little
        for _ in range(2):
            arr[:] = [round((arr[max(i - 1, 0)] + arr[i] + arr[min(i + 1, len(arr) - 1)]) / 3) for i in range(len(arr))]
    for y in range(112):
        for x in range(96):
            d = min(x - left[y], 95 - x - right[y], y - top[x])
            if d < 0:
                c = (128, 120, 108) if d > -3 else (166, 158, 146)
                im.set(x, y, shade(c, rnd.uniform(0.85, 1.05)))
            elif d < 2:
                im.set(x, y, (60, 54, 48))
    return im


# MAP27's burst wall (tools/map_vacant.py HOLE, burst_wall(): a piece of id's line 827, 128 wide, AFTER BIGBRIK3 at the
# hall's light): the hole's picture there is id's own wall up to the ragged edge, so that nothing round the hole is of
# another tone. Nothing of id's is drawn: the wall about the hole is put together in TEXTURES from id's BIGBRIK3 by name,
# in strips (AJGMnnn, each a strip of the margin: a texture clips its patches), laid as the wall lies on that piece (its
# offset along line 827's run, 144; the hall's ceiling 256 over the hole's 112: 144 down the texture); over them Ajar's
# dark broken edge (AJGRIM27). The middle is left empty: seen through.
HOLE27 = dict(w=128, h=112, wall="BIGBRIK3", tw=64, th=128, u0=144, v0=256 - 112)    # (map_vacant.burst_wall checks the
                                                                                       # piece's offset and the ceiling)
HOLE27P = dict(HOLE27, u0=0, v0=144 - 112)     # the pocket's face (AJGHOL2P, strips AJGN...): the pocket's own wall, its
                                               # lines from 0, under its ceiling 144 (map_vacant.POCKET_H)


def hole27_mask():
    """The hole's outline, 128 by 112 in rows of 2: (left, right, top) margins, broken, wider than the lab's 96 wide
    picture's (6 to 28 at the sides, 8 to 30 at the top), the foot open."""
    rnd = random.Random(2727)
    w, h = HOLE27["w"], HOLE27["h"]
    left = [rnd.randint(6, 28) for _ in range(h // 2)]
    right = [rnd.randint(6, 28) for _ in range(h // 2)]
    top = [rnd.randint(8, 30) for _ in range(w // 2)]
    for arr in (left, right, top):
        for _ in range(2):
            arr[:] = [round((arr[max(i - 1, 0)] + arr[i] + arr[min(i + 1, len(arr) - 1)]) / 3) for i in range(len(arr))]
    return [left[y // 2] for y in range(h)], [right[y // 2] for y in range(h)], [top[x // 2] for x in range(w)]


def hole27():
    """(the rim, 128 by 112: only the broken edge, dark, shaded inward; the strips of id's wall: (x, y, w, h) each)."""
    left, right, top = hole27_mask()
    w, h = HOLE27["w"], HOLE27["h"]
    rnd = random.Random(2728)
    im = Img(w, h, (0, 0, 0, 0))
    inside = lambda x, y: 0 <= x < w and 0 <= y < h and x >= left[y] and x < w - right[y] and y >= top[x]
    for y in range(h):
        for x in range(w):
            if not inside(x, y):
                # the wall's own broken lip: its last pixel dulled (no outline)
                if any(inside(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1))) and rnd.random() < 0.7:
                    im.set(x, y, shade((96, 82, 70), rnd.uniform(0.85, 1.1)))
                continue
            d = min(x - left[y], w - 1 - right[y] - x, y - top[x])
            if d < 3:                                   # the broken face of the wall's thickness, in shadow
                im.set(x, y, shade((44, 38, 34), rnd.uniform(0.8, 1.1)))
    strips = []
    for y in range(0, h, 2):                            # the sides, a strip per pair of rows (runs of one width joined)
        for side, wd in (("l", left[y]), ("r", right[y])):
            x0 = 0 if side == "l" else w - wd
            if strips and strips[-1][4] == side and strips[-1][0] == x0 and strips[-1][2] == wd and strips[-1][1] + strips[-1][3] == y:
                strips[-1][3] += 2
            else:
                strips.append([x0, y, wd, 2, side])
    for x in range(0, w, 2):                            # the top, a strip per pair of columns
        if strips and strips[-1][4] == "t" and strips[-1][3] == top[x] and strips[-1][0] + strips[-1][2] == x:
            strips[-1][2] += 2
        else:
            strips.append([x, 0, 2, top[x], "t"])
    return im, [tuple(r[:4]) for r in strips]


def hole27_textures(out):
    rim, strips = hole27()
    out["patches/AJGRIM27.png"] = rim.png()
    tex = ["\n// MAP27's burst wall (tools/gfx_hinge.py, hole27): id's BIGBRIK3 about the hole, in strips, Ajar's broken edge\n"]
    for H, name, pre in ((HOLE27, "AJGHOL27", "AJGM"), (HOLE27P, "AJGHOL2P", "AJGN")):
        tex.append(hole27_one(H, name, pre, strips))
    return "".join(tex)


def hole27_one(H, name, pre, strips):
    tex, body = [], []
    for i, (x, y, w, h) in enumerate(strips):
        nm = f"{pre}{i:03d}"
        u, v = (H["u0"] + x) % H["tw"], (H["v0"] + y) % H["th"]
        pats = "".join(f'\tPatch "{H["wall"]}", {-u + a * H["tw"]}, {-v + b * H["th"]}\n'
                       for a in range(0, (u + w) // H["tw"] + 1) for b in range(0, (v + h) // H["th"] + 1))
        tex.append(f"WallTexture {nm}, {w}, {h}\n{{\n{pats}}}\n")
        body.append(f'\tPatch "{nm}", {x}, {y}\n')
    tex.append(f'WallTexture {name}, {H["w"]}, {H["h"]}\n{{\n{"".join(body)}\tPatch "AJGRIM27", 0, 0\n}}\n')
    return "".join(tex)


# MAP27's bricked-up mouth (PLAN.md, "MAP27: the secret way's clues and its count"; tools/map_vacant.py burst_wall(),
# hinge.zs HoleFaces27): AFTER, while the burst wall is whole, the hall's face of the hole is the hall's wall (its upper:
# the shut hole leaves the whole 256 of it) with the eve's alcove mouth (the hole's 128 width, 128 high from the floor)
# bricked up in another of id's bricks, newer and paler than id's BIGBRIK3 round it: Doom's own sign of a secret, a patch
# of wall that does not match. Nothing of id's is drawn: id's BIGBRIK3 and the brick are put together in TEXTURES by
# name, laid as the wall lies on that piece of line 827 (its offset along the run, 144: the texture is 128 wide, so the
# mouth's two edges meet in its column 144 % 128 = 16; pegged to the hall's ceiling, 256: the mouth is its lower half),
# and a thin seam of Ajar's own round the mouth (AJGBRKS). Burst, the face is id's wall again (BRICK27["wall"]).
BRICK27 = dict(name="AJGBRK27", w=128, h=256, wall="BIGBRIK3", tw=64, th=128, u0=144, mouth=128, brick="BRICK12", bw=64,
               seam=(46, 36, 26))       # (map_vacant.burst_wall checks the piece's offset, the ceiling and the pegging)


def brick27_seam():
    """The seam round the mouth (128 by 256, clear but for it): a line of dark mortar along the mouth's top (row 256 -
    128) and down its two edges (columns 16 and 15: the line's first and last)."""
    B = BRICK27
    im = Img(B["w"], B["h"], (0, 0, 0, 0))
    top, c0 = B["h"] - B["mouth"], B["u0"] % B["w"]
    rnd = random.Random(2729)
    for x in range(B["w"]):
        im.set(x, top, shade(B["seam"], rnd.uniform(0.85, 1.1)))
    for y in range(top, B["h"]):
        for x in (c0, (c0 - 1) % B["w"]):
            im.set(x, y, shade(B["seam"], rnd.uniform(0.85, 1.1)))
    return im


# ... and on the eve (2026-12-22): the same patch in the hall's wall as the Institute has it, bricked up lately: a wider seam of
# pale new mortar round it, new mortar squeezed out of the bricks' courses (JOINTS: BRICK12's, by row) and smeared on them.
BRICK27E = dict(BRICK27, name="AJGBRK2E", wall="AJIEX3", tw=64, th=256, seam=(188, 182, 170))
# ... and AFTER while the house is still (map27.zs Still): the Institute's wall, the mortar old and dark as in Doom's look.
BRICK27S = dict(BRICK27E, name="AJGBRK2S", seam=BRICK27["seam"])
JOINTS = (9, 19, 29, 39, 50, 61, 72, 83, 93, 104, 115, 126)


def fresh_mortar():
    B = BRICK27E
    im = Img(B["w"], B["h"], (0, 0, 0, 0))
    top, c0 = B["h"] - B["mouth"], B["u0"] % B["w"]
    rnd = random.Random(2731)
    pale = lambda k=1.0: shade(B["seam"], k * rnd.uniform(0.86, 1.06))
    for j in JOINTS:                                    # squeezed out along the courses, uneven, a drip here and there
        for x in range(B["w"]):
            if rnd.random() < 0.9:
                im.set(x, top + j, pale(0.94))
            if rnd.random() < 0.35:
                im.set(x, top + j + 1, pale(0.86))
        for _ in range(5):
            x, n = rnd.randrange(B["w"]), rnd.randint(2, 5)
            for k in range(n):
                for q in range(2 if k < n - 1 else 1):
                    if top + j + k < B["h"]:
                        im.set((x + q) % B["w"], top + j + k, pale(0.96))
    for _ in range(9):                                  # the trowel's smears
        x, y, n = rnd.randrange(B["w"]), top + rnd.randint(8, 118), rnd.randint(7, 16)
        for k in range(n):
            for q in range(rnd.randint(1, 3)):
                im.set((x + k) % B["w"], min(B["h"] - 1, y + q + k // 5), (*pale(0.9)[:3], 150))
    for x in range(B["w"]):
        for q in range(rnd.randint(3, 4)):
            im.set(x, top - 1 + q, pale())
    for y in range(top, B["h"]):
        for q in range(-rnd.randint(2, 3), rnd.randint(2, 3)):
            im.set((c0 + q) % B["w"], y, pale())
    return im


def wall_bits(out):
    """What flies off the bricks as they are shot (hinge.zs Struck): two chips, three stages of a puff of dust."""
    for f, (w, h, c) in zip("AB", ((7, 5, (150, 104, 82)), (5, 6, (178, 168, 152)))):
        im = Img(w, h, (0, 0, 0, 0))
        for y in range(h):
            for x in range(w):
                if (x, y) not in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
                    im.set(x, y, shade(c, 1.15 - 0.5 * y / h))
        out[f"sprites/AJWC{f}0.png"] = im.png(grab=(w // 2, h - 1))
    rnd = random.Random(2732)
    for f, r, a in (("A", 5, 220), ("B", 9, 150), ("C", 13, 80)):
        im = Img(2 * r + 2, 2 * r + 2, (0, 0, 0, 0))
        for y in range(im.h):
            for x in range(im.w):
                d = ((x - r) ** 2 + (y - r) ** 2) ** 0.5 / r
                if d < 1 - 0.25 * rnd.random():
                    im.set(x, y, (*shade((186, 170, 152), rnd.uniform(0.85, 1.1))[:3], int(a * (1 - d * d))))
        out[f"sprites/AJWD{f}0.png"] = im.png(grab=(r, r))


# AFTER in the still house (map27.zs KeepThings): the finds' two firesticks burnt out: id's own sprites by name, cut off
# under the flame.
BURNT_OUT = ('\n// MAP27: the finds\' firesticks burnt out (tools/gfx_hinge.py, BURNT_OUT): id\'s sprites from under the flame\n'
             'Sprite AJSOA0, 26, 57\n{\n\tOffset 14, 53\n\tPatch "TGRNA0", 0, -39\n}\n'
             'Sprite AJSOB0, 17, 30\n{\n\tOffset 10, 29\n\tPatch "SMBTA0", 0, -43\n}\n')


def brick27_textures(out):
    wall_bits(out)
    return (brick27_one(out, BRICK27, "AJGBRKS", brick27_seam()) + brick27_one(out, BRICK27E, "AJGBRKE", fresh_mortar())
            + brick27_one(out, BRICK27S, "AJGBRKS", brick27_seam()) + BURNT_OUT)


def brick27_one(out, B, seam, pic):
    out[f"patches/{seam}.png"] = pic.png()
    top = B["h"] - B["mouth"]
    wall = "".join(f'\tPatch "{B["wall"]}", {x}, {y}\n' for y in range(0, B["h"], B["th"]) for x in range(0, B["w"], B["tw"]))
    brick = "".join(f'\tPatch "{B["brick"]}", {x}, {top}\n' for x in range(0, B["w"], B["bw"]))
    return (f"\n// MAP27's bricked-up mouth (tools/gfx_hinge.py, brick27_textures): id's {B['wall']} and {B['brick']} by name, "
            f"Ajar's seam\nWallTexture {B['name']}, {B['w']}, {B['h']}\n{{\n{wall}{brick}\tPatch \"{seam}\", 0, 0\n}}\n")


# MAP27's row on the eve (tools/map_vacant.py row(), hinge.zs RowBlank): each empty frame of the three as the eve's
# other empty frames read (an empty panel in a doorway with jambs and a lintel: doorway 3, the night room's bare
# doorway in its wooden trim), so that the three stand jamb to jamb and not as one dark wall. AJROWP is Ajar's own
# panel (gfx.py empty_frame's, larger, with the shadow of the recess's depth); the jambs and the lintel are id's WOOD8 by
# name (the eve's trim, EVE_TRIM), put together in TEXTURES. 128 by 128 at XScale 2, YScale 4/3 (64 by 96 in the world,
# as AJFRAME): the row's lines scale it to their 128 by 128 (ajarmap.recess fit=True).
ROWF = dict(jamb=12, lintel=12, wood="WOOD8")


def row_panel():
    w, h = 128 - 2 * ROWF["jamb"], 128 - ROWF["lintel"]
    fr = Img(w, h, (44, 42, 46))
    fr.noise(5, 17)
    for y in range(h):                                  # the recess's depth: shadow under the lintel and inside the jambs
        for x in range(w):
            d = min(y / 14, x / 8, (w - 1 - x) / 8, 1.0)
            r, g, b, _ = fr.px[y * w + x]
            k = 0.45 + 0.55 * d
            fr.set(x, y, (round(r * k), round(g * k), round(b * k)))
    fr.frame(0, 0, w, h, (22, 20, 24), 2)
    for y in (24, 84):                                  # the two hinge plates waiting for a door (as AJFRAME's)
        fr.rect(3, y, 11, y + 14, (190, 170, 110))
        fr.rect(5, y + 3, 8, y + 5, (60, 50, 30))
        fr.rect(5, y + 9, 8, y + 11, (60, 50, 30))
    return fr


def row_frame_textures(out):
    out["patches/AJROWP.png"] = row_panel().png()
    j, l, wd = ROWF["jamb"], ROWF["lintel"], ROWF["wood"]
    return (f"\n// MAP27's row on the eve, an empty frame (tools/gfx_hinge.py, row_frame_textures): Ajar's panel, id's {wd} jambs and lintel\n"
            f'WallTexture AJROWJ, {j}, 128\n{{\n\tPatch "{wd}", 0, 0\n}}\n'
            f'WallTexture AJROWK, {j}, 128\n{{\n\tPatch "{wd}", -40, 0\n}}\n'
            f'WallTexture AJROWL, 128, {l}\n{{\n\tPatch "{wd}", 0, 0\n\t{{\n\t\tRotate 90\n\t}}\n}}\n'
            f"WallTexture AJROWF, 128, 128\n{{\n\tXScale 2.0\n\tYScale 1.333333\n"
            f'\tPatch "AJROWP", {j}, {l}\n\tPatch "AJROWJ", 0, 0\n\tPatch "AJROWK", {128 - j}, 0\n\tPatch "AJROWL", 0, 0\n}}\n')


def make_gate(out):
    import gfx_gate27                                   # MAP27's gate: brown tech, new and old (AJAR_GATE27=0: timber)
    brown = gfx_gate27.choice()
    if brown:
        tex = ["\n// The gate lab (tools/gfx_hinge.py, make_gate): three leaves of id's BIGDOOR4, brown tech (tools/gfx_gate27.py)\n",
               gfx_gate27.leaves(out)]
        ages = (("AJGL", ("AJGA", "AJGB", "AJGC"), "AJGH", "AJGS", "AJGF"),      # new: what the leaves show today
                ("AJGK", ("AJGD", "AJGI", "AJGW"), "AJGJ", "AJGT", "AJGE"))      # old: the gate found hanging AFTER (hinge.zs OldLeaf)
    else:
        tex = ["\n// The gate lab (tools/gfx_hinge.py, make_gate): three leaves of id's BIGDOOR5 with Ajar's iron over the three\n"]
        whole = gate_drawing()
        ages = ((None, ("AJGA", "AJGB", "AJGC"), "AJGH", "AJGS", "AJGF"),)
    sx, sy = 128 / 64, 128 / 96
    for leaf, sprs, hand, far, face in ages:
        for k, spr in zip((1, 2, 3), sprs):
            if leaf is None:
                out[f"patches/AJGO{k}.png"] = third(whole, k).png()
                body = f'\tPatch "{GATE_FACE}", 0, 0\n\tPatch "AJGO{k}", 0, 0\n'
            else:
                body = f'\tPatch "{leaf}{k}", 0, 0\n'
            tex.append(f"Sprite {spr}A0, 128, 128\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n\tOffset 64, 128\n{body}}}\n")
            tex.append(f"Graphic {hand}{k}, 128, 128\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")
            tex.append(f"WallTexture {far}{k}, 128, 128\n{{\n\tXScale {sx:.6f}\n\tYScale {sy:.6f}\n{body}}}\n")
            tex.append(f"WallTexture {face}{k}, 128, 128\n{{\n{body}}}\n")
    out["sprites/AJGPA0.png"] = gate_post().png(grab=(8, 128))
    out["sprites/AJGRA0.png"] = rubble(71).png(grab=(36, 26))
    out["sprites/AJGRB0.png"] = rubble(72).png(grab=(36, 26))
    out["textures/AJGHOLE.png"] = hole().png()
    tex.append(hole27_textures(out))
    tex.append(brick27_textures(out))
    tex.append(row_frame_textures(out))
    out["textures.txt"] = out["textures.txt"] + "".join(tex).encode()
