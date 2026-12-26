"""MAP28 "Return to Depot": the dressing of the goods cellar and the exit (task map28-dress-b, 2026-12-11; PLAN.md,
"MAP28: the dressing of the goods cellar and the exit"). Pictures drawn at twice the size where they carry print
(patches AJ28B..H, scaled in textures.txt); every name begins AJ28B.

  AJ28DT2 (patch AJ28DT2H)   MAP28's shelter timetable: MAP22's sheet (gfx_dayreturn.timetable_on) at night: its
                             eight rows, names, order and form (3 the number alone, 4 a dash), each line's first
                             and last bus under its name, and N4 under a rule as a row of its own; N4's, 5's and
                             2's hours in red (timetable28(), called by gfx_return_depot.make_last)
  AJ28BP1..AJ28BP8           the 10's body beside door n (the piece on the door's right as one faces it: a panel,
                             for door 6 the bus's end) with door n's route plate in its holder at 41..63 over the
                             ground, number, place and hours (patches AJ28BP1H.., textures.txt); AJ28BTP the piece
                             over a door with no plate on it (map_return_square.build, MAP28 alone)
"""
import random

import gfx
from gfx import Img, shade, digit, unpng
import gfx_night as GN

RED = (170, 30, 26)
INK = (30, 28, 26)
DAY = (60, 60, 70)

# the lines as MAP28's timetable lists them (MAP22's eight rows, then N4): number, place ("" the number alone, "-"
# nothing runs), first and last bus (None: none)
LINES = (("1", "ГОСТИНИЦА", "5.30", "23.00"), ("2", "ТЕАТР", "6.00", "22.30"), ("3", "", "6.30", "22.00"),
         ("4", "-", None, None), ("5", "ВОКЗАЛ", "4.00", "23.10"), ("6", "ИНСТИТУТ", "6.00", "21.30"),
         ("7", "ДЕПО", "5.45", "23.15"), ("8", "ПЕРЕСАДКА", "6.15", "22.45"))
NIGHT = ("N4", None, "23.30", "4.30")
RED_LINES = ("N4", "5", "2")             # the lines that run on the stop's clock tonight


def big(im, s, x, y, c, k=2):
    """gfx_night's 3x5 face, k pixels a dot."""
    for n, ch in enumerate(s):
        g = GN.FONT[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.rect(x + (n * 4 + i) * k, y + j * k, x + (n * 4 + i + 1) * k, y + (j + 1) * k, c)


def number(im, s, x, y, c, k=2):
    """A line's number, k pixels a dot (gfx_night's figures; N4's N gfx's 5 wide capital): returns its width."""
    w = 0
    for ch in s:
        if ch == "N":
            digit(im, "N", x + w, y, c, k)
            w += 6 * k
        else:
            big(im, ch, x + w, y, c, k)
            w += 4 * k
    return w - k


def span(im, first, last, x, y, c, k=2):
    """FIRST-LAST in gfx_night's face, k pixels a dot, the dash drawn; returns the x after it."""
    big(im, first, x, y, c, k)
    x += len(first) * 4 * k
    im.rect(x, y + 2 * k, x + 3 * k, y + 3 * k, c)
    x += 4 * k
    big(im, last, x, y, c, k)
    return x + len(last) * 4 * k


def timetable28(look1):
    """The shelter's piece (look 1's steel, at twice the size) with the stop's sign and MAP28's timetable: returns
    (the Wall, its image) as gfx_return_depot.make_last's timetable() did."""
    import gfx_dayreturn as GD
    import gfx_look22
    from gfx_power import Wall
    w = Wall(64, 128, 128, 0, 64)
    look1.WALLS["SS"](w)
    tt = gfx_look22.double(w)
    im = tt.im
    im.rect(12, 4, 116, 40, (236, 232, 214))           # the stop's sign, as before
    im.frame(12, 4, 116, 40, (40, 60, 100), 3)
    im.disc(64, 22, 14, (40, 60, 100))
    im.disc(64, 22, 11, (236, 232, 214))
    gfx.text(im, "A", 60, 17, (40, 60, 100), 2)
    im.rect(2, 44, 126, 252, (244, 242, 236))          # the sheet, pinned
    im.frame(2, 44, 126, 252, (120, 118, 110), 2)
    y = 49
    for n, words, first, last in LINES:                # MAP22's rows: the number, the place; the hours under it
        c = RED if n in RED_LINES else DAY
        digit(im, n, 5, y, INK, 2)
        if words == "-":                               # line 4: nothing runs (MAP22's dash, twice the size)
            im.rect(17, y + 4, 41, y + 6, DAY)
            y += 10 + 3
        elif words:
            GD.cyr(im, words, 15, y, DAY, 2)
            span(im, first, last, 15, y + 12, c)
            y += 22 + 3
        else:                                          # line 3: the number alone, its hours beside it
            span(im, first, last, 15, y, c)
            y += 10 + 3
    im.rect(4, y, 124, y + 1, (120, 118, 110))         # the rule; the night line under it
    y += 5
    n, _, first, last = NIGHT
    number(im, n, 5, y, INK)
    span(im, first, last, 29, y, RED)
    assert y + 10 <= 248, y
    for x, yy in ((5, 47), (121, 47), (5, 247), (121, 247)):
        im.rect(x, yy, x + 2, yy + 2, (150, 40, 40))
    return tt, im


# --- the route plates beside the bus's doors (map_return_square.build: DOOR_PLATES) ---------------------------------
# door: (the piece's texture it is drawn on, number, place, first, last); the plates' words as the 10's own (gfx_dayreturn
# LIVERIES "E", MAP28's AJ28DN2, AJ28DN4, AJ28DN5), the hours the timetable's
PLATES = {1: ("AJEUS4", "1", "ГОСТИНИЦА", "5.30", "23.00"), 2: ("AJEUS", "2", "ТЕАТР", "6.00", "22.30"),
          3: ("AJEUS1", "3", "", "6.30", "22.00"), 4: ("AJEUS2", "N4", "", "23.30", "4.30"),
          5: ("AJEUS3", "5", "ВОКЗАЛ", "4.00", "23.10"), 6: ("AJEUSY", "6", "", "6.00", "21.30"),
          7: ("AJEUS", "7", "ДЕПО", "5.45", "23.15"), 8: ("AJEUS2", "8", "ПЕРЕСАДКА", "6.15", "22.45")}
PLATE_TOP, PLATE_BOT = 63, 41            # the plate's top and foot over the ground (the bus's texture is 144 high)


def doubled(src):
    im = Img(src.w * 2, src.h * 2)
    for y in range(im.h):
        row = src.px[(y // 2) * src.w:(y // 2 + 1) * src.w]
        im.px[y * im.w:(y + 1) * im.w] = [list(row[x // 2]) for x in range(im.w)]
    return im


def plate_on(im, n, line, words, first, last, x1, x2):
    """Door n's route plate in its steel holder on `im` (a piece of the bus at twice the size, 288 high), between x1
    and x2."""
    import gfx_dayreturn as GD
    y1, y2 = (144 - PLATE_TOP) * 2, (144 - PLATE_BOT) * 2
    steel, dark = (150, 152, 156), (70, 70, 74)
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 3, shade(im.px[(y2 + 6) * im.w + x1][:3], 0.55))   # its shadow on the body
    ym = (y1 + y2) // 2                                                                # its arm to the door's jamb
    im.rect(0, ym - 4, x1 - 1, ym + 4, dark)                                           # (x 0: the door's side)
    im.rect(0, ym - 3, x1 - 1, ym + 3, steel)
    im.rect(0, ym - 3, x1 - 1, ym - 2, (196, 198, 202))
    im.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, dark)                                      # the holder: a steel frame
    im.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, steel)
    im.rect(x1 - 1, y1 - 1, x2 + 1, y1, (196, 198, 202))
    for cx in (x1 + 6, x2 - 7):                                                       # its two clips over the plate
        im.rect(cx - 2, y1 - 4, cx + 3, y1 + 3, dark)
        im.rect(cx - 1, y1 - 3, cx + 2, y1 + 2, (176, 178, 182))
    im.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, (244, 242, 232))                         # the enamel, its black edge
    im.frame(x1 + 1, y1 + 1, x2 - 1, y2 - 1, INK, 2)
    im.rect(x1 + 3, y1 + 3, x2 - 3, y1 + 4, (255, 255, 250))                         # the light on its upper edge
    c = RED if line in RED_LINES else INK
    k = 6 if len(line) == 1 else 5
    x = x1 + 5 + number(im, line, x1 + 5, y1 + 7, INK, k) + 4                          # the number, 15 high
    if words:                                                                         # the place; its hours under it
        GD.cyr(im, words, x, y1 + 8, RED, 1)
        span(im, first, last, x, y1 + 20, c)
    else:                                                                             # the number alone: the hours
        big(im, first, x, y1 + 8, c)                                                  # first over last
        im.rect(x + len(first) * 8, y1 + 12, x + len(first) * 8 + 6, y1 + 14, c)
        big(im, last, x, y1 + 24, c)


def make(out):
    """AJ28BP1..8 and AJ28BTP (see the docstring)."""
    import gfx_dayreturn as GD
    entries = []
    for n, (base, line, words, first, last) in sorted(PLATES.items()):
        src = unpng(out[f"textures/{base}.png"])
        im = doubled(src)
        x2 = im.w - (14 if base == "AJEUSY" else 10)
        plate_on(im, n, line, words, first, last, 6, x2)
        out[f"patches/AJ28BP{n}H.png"] = im.png()
        assert (im.w, im.h) == (src.w * 2, src.h * 2)
        entries.append(f'WallTexture "AJ28BP{n}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                       f'\tPatch "AJ28BP{n}H", 0, 0\n}}\n')
    top = Img(64, 48, GD.FRESH)                       # over a door: the 10's roof stripe and its red, no plate
    top.rect(0, 0, 64, 9, GD.STRIPE)
    top.rect(0, 9, 64, 11, shade(GD.STRIPE, 0.6))
    top.noise(3, 2200 + 40)
    out["textures/AJ28BTP.png"] = top.png()
    make_cellar(out)
    make_office_and_foyer(out)
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP28's dressing (tools/gfx_return_dressb.py): the route plates beside the 10's "
                                 "doors, twice the size\n" + "".join(entries)).encode()


# --- the goods cellar NOW, forty years abandoned (map_return_hill.cellar(): the dressing) -----------------------------

CLEAR = (0, 0, 0, 0)
STEEL = (96, 108, 100)                   # the porters' paint (gfx_return_hill)
RUST = (122, 74, 44)
CLAY, SOIL, TURF = (112, 82, 54), (66, 50, 36), (70, 92, 46)
BRICK = (104, 100, 96)


def mixc(a, b, f):
    return tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3))


def tinted(im, x, y, c, f):
    p = im.px[y * im.w + x]
    p[:3] = mixc(p[:3], c, f)


def rock(out, w, h):
    """MAP07's rock (AJ7XR) w by h, laid from its top."""
    src = unpng(out["textures/AJ7XR.png"])
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(src.px[(y % src.h) * src.w + x % src.w])
    return im


def damp_wall(out):
    """AJ28BDW: the cellar's wall NOW, 64 by 144 (the cellar's height, laid from its ceiling): MAP07's rock, the wet
    risen up it from the floor to a tide line 22 over the floor (a pale crust of lime and silt on it, the stone under it
    dark and green-brown), patches of white salt bloom above it, rust-brown runs down from the vault's joints."""
    r = random.Random(2860)
    im = rock(out, 64, 144)
    tide = 144 - 22
    for y in range(144):                                         # the whole wall a little greyer and duller NOW
        for x in range(64):
            p = im.px[y * 64 + x]
            p[:3] = shade(mixc(p[:3], (92, 96, 90), 0.2), 0.92)
    for x in range(64):                                          # the wet below the tide line
        edge = tide + int(1.5 * ((x * 7) % 5 - 2) / 2)
        for y in range(edge, 144):
            f = 0.45 + 0.25 * (y - edge) / (144 - edge)
            tinted(im, x, y, (40, 46, 34), f)
        for y in range(edge - 3, edge):                          # the crust along the line
            tinted(im, x, y, (184, 180, 162), 0.7 if y == edge - 1 else 0.4)
        tinted(im, x, edge, (24, 24, 20), 0.75)
        tinted(im, x, edge + 1, (24, 24, 20), 0.5)
    for _ in range(5):                                           # salt bloom over the line
        cx, cy, rad = r.randrange(64), r.randrange(tide - 20, tide - 4), r.uniform(2, 4)
        for y in range(int(cy - rad), int(cy + rad) + 1):
            for x in range(int(cx - rad * 1.6), int(cx + rad * 1.6) + 1):
                d = ((x - cx) / 1.6) ** 2 + (y - cy) ** 2
                if d < rad * rad and r.random() < 0.7 and 0 <= y < 144:
                    tinted(im, x % 64, y, (200, 198, 186), 0.45 * (1 - d / (rad * rad)))
    for _ in range(5):                                           # runs from the vault's joints
        x, ln = r.randrange(64), r.randrange(40, 110)
        for y in range(0, ln):
            f = 0.5 * (1 - y / ln)
            tinted(im, x % 64, y, (88, 58, 34), f)
            if r.random() < 0.6:
                tinted(im, (x + 1) % 64, y, (88, 58, 34), f * 0.6)
            if r.random() < 0.08:
                x += r.choice((-1, 1))
    for _ in range(260):                                         # moss in the wet
        x, y = r.randrange(64), r.randrange(tide - 6, 144)
        tinted(im, x, y, (56, 84, 40), r.uniform(0.3, 0.7))
    return im


def hole_wall(out):
    """AJ28BEH: the sides of the fallen bay, 64 by 176 (from the cellar's vault up to the day: a line's upper, laid from
    its foot): at the foot the vault's broken brick (MAP07's rock) to a ragged edge, over it clay with stones, the dark
    topsoil, the turf at the top; roots all down it, from fine hairs to a thumb thick."""
    r = random.Random(2861)
    h = 176
    im = Img(64, h, CLAY)
    rk = rock(out, 64, 32)
    for x in range(64):
        top = h - 14 - r.choice((0, 1, 2, 3, 5, 8))              # the vault's ragged edge
        for y in range(top, h):
            im.px[y * 64 + x] = list(rk.px[(y - (h - 32)) * 64 + x])
        tinted(im, x, top, (40, 38, 36), 0.6)
    for y in range(h - 14):                                      # clay below, topsoil above, turf at the top
        for x in range(64):
            if y < 8:
                c = mixc(TURF, SOIL, y / 8)
            elif y < 44:
                c = mixc(SOIL, CLAY, (y - 8) / 36)
            else:
                c = shade(CLAY, 0.95 - 0.25 * (y - 44) / (h - 58))
            im.px[y * 64 + x][:3] = shade(c, r.uniform(0.86, 1.12))
    for _ in range(46):                                          # stones in the clay
        cx, cy = r.randrange(64), r.randrange(12, h - 20)
        rad = r.choice((1, 1, 2, 2, 3))
        c = shade((136, 130, 118), r.uniform(0.7, 1.1))
        for y in range(cy - rad, cy + rad + 1):
            for x in range(cx - rad - 1, cx + rad + 2):
                if (x - cx) ** 2 / 1.4 + (y - cy) ** 2 <= rad * rad:
                    im.set(x % 64, y, c)
        im.set(cx % 64, cy - rad, shade(c, 1.25))
    for k in range(9):                                           # roots, down from the turf
        x = r.randrange(64)
        y = r.randrange(0, 30)
        ln = r.randrange(60, h + 10)
        thick = 2 if k < 4 else 1
        c = (176, 150, 112) if k % 3 else (132, 104, 72)
        for _ in range(ln):
            if y >= h:
                break
            im.set(x % 64, y, c)
            if thick > 1:
                im.set((x + 1) % 64, y, shade(c, 0.7))
            if r.random() < 0.12:                                # a rootlet off it
                dx = r.choice((-1, 1))
                for j in range(r.randrange(2, 6)):
                    im.set((x + dx * (j + 1)) % 64, y + j, shade(c, 0.85))
            y += 1
            if r.random() < 0.3:
                x += r.choice((-1, 1))
    for y in range(4):                                           # grass over the edge, in the day
        for x in range(64):
            if r.random() < 0.6:
                im.set(x, y, shade((96, 140, 58), r.uniform(0.8, 1.2)))
    return im


def roots_hanging():
    """AJ28BRO: the roots and turf hanging out of the fallen bay into the cellar, 64 by 48 (a two-sided line's middle,
    hung from the vault): clods of earth at the edge, root strands down to 44 below it, weed fronds."""
    r = random.Random(2862)
    im = Img(64, 48, CLEAR)
    for x in range(64):                                          # the clods along the broken edge
        d = r.choice((1, 2, 2, 3, 4))
        for y in range(d):
            im.set(x, y, shade(SOIL, r.uniform(0.8, 1.15)))
    for k in range(13):
        x = r.randrange(64)
        ln = r.randrange(10, 46)
        c = (168, 142, 104) if k % 3 else (120, 94, 64)
        thick = 2 if k % 4 == 0 else 1
        y = 2
        while y < ln:
            im.set(x % 64, y, c)
            if thick > 1:
                im.set((x + 1) % 64, y, shade(c, 0.7))
            if r.random() < 0.15:
                dx = r.choice((-1, 1))
                for j in range(r.randrange(2, 5)):
                    if y + j < 48:
                        im.set((x + dx * (j + 1)) % 64, y + j, shade(c, 0.85))
            y += 1
            if r.random() < 0.25:
                x += r.choice((-1, 1))
        if r.random() < 0.3:                                     # a clod caught on it
            im.rect(x % 64, y - 2, x % 64 + 2, y, shade(CLAY, 0.8))
    for k in range(4):                                           # weed fronds over the edge
        x = r.randrange(4, 60)
        ln = r.randrange(8, 18)
        for y in range(1, ln):
            xx = x + int((y / 5) ** 1.5) * (1 if k % 2 else -1)
            im.set(xx % 64, y, shade((84, 128, 52), 1.1 - y / ln * 0.4))
            if y % 3 == 0:
                im.set((xx + 1) % 64, y, (110, 150, 70))
    return im


def heap_side():
    """AJ28BHS: the side of the heap under the fallen bay (64 by 64, a lower laid from its top): brick broken out of the
    vault, half bricks and fragments, clay and soil between them (nothing at its top edge: each level of the heap
    shows the same top rows, which must not band)."""
    r = random.Random(2863)
    im = Img(64, 64, shade(CLAY, 0.8))
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(mixc(CLAY, SOIL, r.uniform(0.2, 0.8)), r.uniform(0.8, 1.1))
    for _ in range(26):                                          # the brick, tumbled
        w, hh = r.choice(((10, 5), (7, 5), (5, 4), (12, 6), (6, 6)))
        x, y = r.randrange(64), r.randrange(-2, 62)
        c = shade(mixc(BRICK, CLAY, r.uniform(0.2, 0.6)), r.uniform(0.6, 0.95))
        for yy in range(y, y + hh):
            for xx in range(x, x + w):
                im.set(xx % 64, yy, c)
        for xx in range(x, x + w):
            im.set(xx % 64, y, shade(c, 1.2))
            im.set(xx % 64, y + hh - 1, shade(c, 0.6))
        im.set(x % 64, y + 1, shade(c, 0.6))
    return im


def heap_brick(out):
    """AJ28BHB: the heap's other face (64 by 64, a lower laid from its top): the vault's own masonry (MAP07's rock, as
    at the foot of AJ28BEH) fallen in lumps, a lump still two or three courses together, tilted, packed with soil and
    smaller fragments between them; the heap's rises show it and the earth (AJ28BHS) by turns."""
    r = random.Random(2865)
    src = rock(out, 64, 64)
    im = Img(64, 64, SOIL)
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(mixc(SOIL, CLAY, r.uniform(0.0, 0.5)), r.uniform(0.75, 1.05))
    for k in range(24):                                          # the lumps of masonry, tilted; most in the top rows,
        w, hh = r.randrange(10, 22), r.randrange(6, 12)          # the only ones a low rise shows
        cx, cy = r.randrange(64), r.randrange(0, 26) if k % 3 else r.randrange(20, 62)
        slope = r.uniform(-0.35, 0.35)
        ox, oy = r.randrange(64), r.randrange(64)
        dark = r.uniform(0.7, 1.0)
        for dx in range(-w // 2, w // 2):
            top = cy - hh // 2 + int(slope * dx) + r.choice((0, 0, 0, 1))
            for y in range(top, top + hh - r.choice((0, 0, 1, 2))):
                if 0 <= y < 64:
                    c = src.px[((y + oy) % 64) * 64 + (cx + dx + ox) % 64][:3]
                    im.set((cx + dx) % 64, y, shade(c, dark))
            if 0 <= top < 64:
                im.set((cx + dx) % 64, top, shade(im.px[top * 64 + (cx + dx) % 64][:3], 1.25))
            if 0 <= top + hh < 64:
                im.set((cx + dx) % 64, top + hh, shade(SOIL, 0.55))
    for _ in range(30):                                          # fragments in the soil between
        x, y = r.randrange(64), r.randrange(64)
        c = shade(mixc(BRICK, CLAY, r.uniform(0.2, 0.7)), r.uniform(0.6, 1.0))
        for yy in range(y, y + r.choice((2, 3))):
            for xx in range(x, x + r.choice((2, 3, 4))):
                if 0 <= yy < 64:
                    im.set(xx % 64, yy, c)
    return im


def heap_top(weeds):
    """AJ28BHT / AJ28BHW (flats): the heap's top: soil and clay with broken brick in it; under the hole (weeds) grass and
    weeds grown where the day falls."""
    r = random.Random(2864 + weeds)
    im = Img(64, 64, SOIL)
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(mixc(SOIL, CLAY, r.uniform(0.1, 0.7)), r.uniform(0.82, 1.12))
    for _ in range(18):
        w, hh = r.choice(((9, 5), (6, 4), (4, 4), (11, 5)))
        x, y = r.randrange(64), r.randrange(64)
        c = shade(BRICK, r.uniform(0.75, 1.15))
        for yy in range(y, y + hh):
            for xx in range(x, x + w):
                im.set(xx % 64, yy % 64, c)
        for xx in range(x, x + w):
            im.set(xx % 64, y % 64, shade(c, 1.2))
            im.set(xx % 64, (y + hh - 1) % 64, shade(c, 0.6))
    for _ in range(40 if weeds else 8):                          # weeds: small rosettes of leaves
        cx, cy = r.randrange(64), r.randrange(64)
        for a in range(r.randrange(4, 8)):
            dx, dy = r.choice(((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)))
            for j in range(1, r.randrange(2, 5)):
                im.set((cx + dx * j) % 64, (cy + dy * j) % 64, shade((86, 132, 54), r.uniform(0.75, 1.25)))
        im.set(cx, cy, (120, 160, 70))
    return im


def water():
    """AJ28BWA (flat): the standing water: still, brown-black, a skin of scum and dust in drifts, a few dead leaves and
    a floating splinter, a pale sheen where the light lies on it."""
    r = random.Random(2865)
    base = (34, 38, 34)
    im = Img(64, 64, base)
    for y in range(64):
        for x in range(64):
            v = 0.9 + 0.12 * (((x * 3 + y * 5) % 17) / 17)
            im.px[y * 64 + x][:3] = shade(base, v * r.uniform(0.96, 1.04))
    for _ in range(9):                                           # the scum in drifts
        cx, cy, rad = r.randrange(64), r.randrange(64), r.uniform(4, 10)
        for y in range(int(cy - rad), int(cy + rad) + 1):
            for x in range(int(cx - rad * 1.8), int(cx + rad * 1.8) + 1):
                d = ((x - cx) / 1.8) ** 2 + (y - cy) ** 2
                if d < rad * rad and r.random() < 0.55:
                    tinted(im, x % 64, y % 64, (76, 82, 58), 0.6 * (1 - d / (rad * rad)))
    for _ in range(6):                                           # leaves
        x, y = r.randrange(64), r.randrange(64)
        c = r.choice(((96, 70, 40), (80, 60, 36), (110, 84, 46)))
        for j in range(4):
            im.set((x + j) % 64, (y + j // 2) % 64, c)
        im.set((x + 1) % 64, (y + 1) % 64, shade(c, 0.7))
    x, y = r.randrange(64), r.randrange(64)                      # a splinter
    for j in range(12):
        im.set((x + j) % 64, y, (120, 100, 72))
        im.set((x + j) % 64, (y + 1) % 64, (70, 58, 42))
    for k in range(5):                                           # the sheen
        y = r.randrange(64)
        x = r.randrange(64)
        for j in range(r.randrange(6, 14)):
            tinted(im, (x + j) % 64, y, (150, 150, 140), 0.35)
    return im


def rack_lying_side():
    """AJ28BRL: the toppled rack's long side (64 by 16, a lower laid from its top): the rusted upright, its bolt holes,
    the ends of its shelves bent."""
    r = random.Random(2866)
    frame = shade(RUST, 0.8)
    im = Img(64, 16, (22, 20, 18))
    im.rect(0, 0, 64, 4, frame)
    im.rect(0, 12, 64, 16, shade(frame, 0.8))
    for x in range(3, 64, 8):
        im.disc(x, 2, 1, (30, 24, 20))
    for x in (0, 23, 46, 61):                                    # the shelves' ends
        im.rect(x, 4, x + 3, 12, frame)
    im.noise(6, 2867)
    return rusted_steel(im, r)


def rusted_steel(im, r):
    for _ in range(int(im.w * im.h / 6)):
        x, y = r.randrange(im.w), r.randrange(im.h)
        p = im.px[y * im.w + x]
        if sum(p[:3]) > 120:
            p[:3] = shade(RUST, r.uniform(0.6, 1.15))
    return im


def rack_lying_top():
    """AJ28BRT (flat): the toppled rack seen from above, lying on its back where it fell from the north wall: its two
    uprights (along y, at x 784..790 and 842..848: the flat's 16..22 and 10..16 laid by the world), the shelves across
    every 16, what was left on them spilled between: rotten board, a burst sack, rust; the wet floor under it."""
    r = random.Random(2868)
    frame = shade(RUST, 0.85)
    im = Img(64, 64, (30, 32, 28))
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade((30, 32, 28), r.uniform(0.8, 1.2))
    for _ in range(10):                                          # spilt rubbish between the shelves
        x, y = r.randrange(64), r.randrange(64)
        c = r.choice(((84, 70, 52), (100, 90, 70), (70, 56, 40)))
        im.rect(x, y, x + r.randrange(4, 9), y + r.randrange(2, 5), c)
    for y0 in (8, 24, 40, 56):                                   # the shelves (their fronts up)
        im.rect(0, y0, 64, y0 + 4, frame)
        im.rect(0, y0, 64, y0 + 1, shade(frame, 1.3))
        im.rect(0, y0 + 3, 64, y0 + 4, shade(frame, 0.6))
    im.rect(10, 0, 22, 64, frame)                                # the two uprights side by side across the seam
    im.rect(16, 0, 17, 64, shade(frame, 0.5))
    im.rect(10, 0, 11, 64, shade(frame, 1.25))
    im.rect(21, 0, 22, 64, shade(frame, 0.6))
    return rusted_steel(im, r)


def crate_heap_side():
    """AJ28BKH: a crate sunk to a heap (64 by 48, a lower laid from its top): its planks burst and slid, battens
    snapped and leaning, the rot black between them, mould on it, the stencil's last letters on one board."""
    r = random.Random(2869)
    wood = (92, 80, 62)
    im = Img(64, 48, (26, 22, 18))
    for k in range(9):                                           # boards, slid and tipped
        x0 = k * 7 + r.randrange(-2, 3)
        top = r.randrange(0, 10)
        lean = r.uniform(-0.25, 0.25)
        c = shade(wood, r.uniform(0.7, 1.05))
        for y in range(top, 48):
            x = int(x0 + lean * (y - top))
            im.rect(x, y, x + 6, y + 1, c)
            im.set(x, y, shade(c, 1.2))
            im.set(x + 5, y, shade(c, 0.6))
        for y in range(top, top + 2):
            im.rect(x0, y, x0 + 6, y + 1, shade(c, 1.15))
    for y0, (a, b) in ((14, (0, 40)), (30, (22, 64))):           # battens, snapped
        for x in range(a, b):
            y = y0 + (x - a) // 9
            im.rect(x, y, x + 1, y + 4, shade(wood, 0.8))
    text_ = "ERS"
    gfx.text(im, text_, 30, 20, (52, 46, 36), 1)
    for _ in range(140):
        im.set(r.randrange(64), r.randrange(48), shade((60, 74, 48), r.uniform(0.6, 1.1)))
    return im


def crate_heap_top():
    """AJ28BKT (flat): a sunk crate from above: the lid gone through, boards across each other, dark rot, mould."""
    r = random.Random(2870)
    im = Img(64, 64, (24, 20, 16))
    for k in range(14):
        c = shade((92, 80, 62), r.uniform(0.65, 1.05))
        x, y = r.randrange(64), r.randrange(64)
        if k % 2:
            for j in range(r.randrange(20, 40)):
                im.rect((x + j) % 64, (y + j // 6) % 64, (x + j) % 64 + 1, (y + j // 6) % 64 + 6, c)
        else:
            for j in range(r.randrange(20, 40)):
                im.rect((x + j // 6) % 64, (y + j) % 64, (x + j // 6) % 64 + 6, (y + j) % 64 + 1, c)
    for _ in range(220):
        im.set(r.randrange(64), r.randrange(64), shade((62, 78, 48), r.uniform(0.6, 1.1)))
    return im


def dead_lamp(out):
    """AJ28BLD (flat): the cellar's fitting NOW (AJLITE's), dead: its glass gone grey with dust, cracked, a dead fly or
    two, no light in it."""
    r = random.Random(2871)
    im = unpng(out["flats/AJLITE.png"])
    for p in im.px:
        g = sum(p[:3]) // 3
        p[:3] = shade(mixc(p[:3], (g, g, g), 0.7), 0.3)
    for _ in range(400):
        x, y = r.randrange(im.w), r.randrange(im.h)
        tinted(im, x, y, (96, 90, 80), 0.4)
    x, y = r.randrange(im.w), 0                                 # a crack across the glass
    while y < im.h:
        im.set(x % im.w, y, (20, 20, 20))
        y += 1
        x += r.choice((-1, 0, 1))
    return im


# --- the hoist (map_return_hill.build: the car's sides over its roof; the landing's window grille) ---------------------
def car_top(now=False):
    """AJ28BCU / AJ28BCV NOW: what shows over the car's roof on its three sides toward the shaft (a line's upper, laid
    from its foot: it rides on the car): the roof's rim in yellow and black hazard stripes, the car's frame up from it
    to the crosshead, the two hoist ropes going up into the dark shaft; NOW the stripes faded under rust."""
    w, h = 64, 128
    im = Img(w, h, (14, 14, 16))
    for y in range(h):                                           # the shaft's dark, a little less at the car
        for x in range(w):
            im.px[y * w + x][:3] = shade((22, 22, 24), 0.6 + 0.5 * (y / h) ** 2)
    yellow, black = (220, 176, 30), (26, 24, 22)
    for y in range(h - 8, h):                                    # the rim: 8 high, the stripes at 45 degrees
        for x in range(w):
            im.set(x, y, yellow if ((x + y) // 6) % 2 == 0 else black)
    im.rect(0, h - 9, w, h - 8, shade(STEEL, 1.35))              # its lip, catching the light
    im.rect(0, h - 1, w, h, shade(STEEL, 0.5))
    paint, dark = STEEL, shade(STEEL, 0.55)
    for x in (0, w - 5):                                         # the frame's uprights to the crosshead
        im.rect(x, h - 48, x + 5, h - 9, paint)
        im.rect(x + 4, h - 48, x + 5, h - 9, dark)
    im.rect(0, h - 52, w, h - 44, paint)                         # the crosshead
    im.rect(0, h - 52, w, h - 51, shade(STEEL, 1.3))
    im.rect(0, h - 45, w, h - 44, dark)
    for x in range(4, w, 10):
        im.set(x, h - 48, shade(STEEL, 1.4))
    im.rect(27, h - 62, 38, h - 52, dark)                       # the ropes' clevis on it, its pin
    im.rect(28, h - 61, 37, h - 53, paint)
    im.rect(28, h - 61, 37, h - 60, shade(STEEL, 1.3))
    im.rect(31, h - 58, 34, h - 55, shade(STEEL, 0.4))
    for x in (30, 34):                                           # the ropes up into the dark
        for y in range(0, h - 62):
            im.set(x, y, shade((120, 120, 116), 0.45 + 0.55 * y / h))
            if y % 4 == 0:
                im.set(x + 1, y, shade((80, 80, 78), 0.5 + 0.5 * y / h))
    if now:
        r = random.Random(2872)
        for y in range(h - 52, h):
            for x in range(w):
                p = im.px[y * w + x]
                if sum(p[:3]) > 90:
                    p[:3] = shade(mixc(p[:3], RUST, 0.45), 0.8)
                    if r.random() < 0.3:
                        p[:3] = shade(RUST, r.uniform(0.6, 1.1))
    return im


def window_grille():
    """AJ28BGW: the landing's window onto the shaft (88 by 96, a middle laid from the floor): a steel frame, a rail at
    the middle, four bars 25 apart: the car below seen between them."""
    w, h = 88, 96
    im = Img(w, h, CLEAR)
    paint, dark, hi = STEEL, shade(STEEL, 0.55), shade(STEEL, 1.3)
    for y in (0, 46, h - 5):
        im.rect(0, y, w, y + 5, paint)
        im.rect(0, y, w, y + 1, hi)
        im.rect(0, y + 4, w, y + 5, dark)
    for x in (0, 28, 56, w - 4):
        im.rect(x, 0, x + 4, h, paint)
        im.rect(x, 0, x + 1, h, hi)
        im.rect(x + 3, 0, x + 4, h, dark)
    return im


def make_cellar(out):
    out["textures/AJ28BDW.png"] = damp_wall(out).png()
    out["textures/AJ28BEH.png"] = hole_wall(out).png()
    out["textures/AJ28BRO.png"] = roots_hanging().png()
    out["textures/AJ28BHS.png"] = heap_side().png()
    out["textures/AJ28BHB.png"] = heap_brick(out).png()
    out["flats/AJ28BHT.png"] = heap_top(False).png()
    out["flats/AJ28BHW.png"] = heap_top(True).png()
    out["flats/AJ28BWA.png"] = water().png()
    out["textures/AJ28BRL.png"] = rack_lying_side().png()
    out["flats/AJ28BRT.png"] = rack_lying_top().png()
    out["textures/AJ28BKH.png"] = crate_heap_side().png()
    out["flats/AJ28BKT.png"] = crate_heap_top().png()
    out["flats/AJ28BLD.png"] = dead_lamp(out).png()
    out["textures/AJ28BCU.png"] = car_top().png()
    out["textures/AJ28BCV.png"] = car_top(True).png()
    out["textures/AJ28BGW.png"] = window_grille().png()


# --- the line office THEN: a night clerk's office of the bus line (map_return_square.office_furniture) -----------------
WOOD, WOOD_D, WOOD_H = (112, 72, 42), (62, 38, 22), (150, 100, 60)
LINO = (58, 92, 70)
CAB = (104, 112, 100)                    # the cabinet's grey-green enamel
BRASSC = (196, 160, 70)
PAPER = (236, 230, 210)


def woodgrain(im, x1, y1, x2, y2, c, seed, vertical=False):
    r = random.Random(seed)
    for y in range(y1, y2):
        for x in range(x1, x2):
            k = x if vertical else y
            v = 0.9 + 0.1 * ((k * 7 + (y if vertical else x) // 9) % 5) / 4 + r.uniform(-0.04, 0.04)
            im.set(x, y, shade(c, v))


def desk_front():
    """AJ28BDF: the desk's front (64 by 32, a lower laid from the desktop down): the pedestal (its first 26) three
    drawers with brass pulls and a card frame, then the end panel's edge; the top's edge at the head."""
    im = Img(64, 32, WOOD)
    woodgrain(im, 0, 0, 64, 32, WOOD, 2890)
    im.rect(0, 0, 64, 4, shade(WOOD, 0.75))                     # the top's edge (lino over it)
    im.rect(0, 0, 64, 1, shade(LINO, 1.2))
    for k, (y1, y2) in enumerate(((5, 13), (14, 22), (23, 31))):
        im.rect(1, y1, 25, y2, shade(WOOD, 1.05))
        im.frame(1, y1, 25, y2, WOOD_D, 1)
        im.rect(10, y1 + 3, 16, y1 + 5, BRASSC)
        im.set(10, y1 + 4, shade(BRASSC, 0.6))
        if k == 0:
            im.rect(18, y1 + 2, 23, y1 + 5, PAPER)                # the card in its frame
    im.rect(25, 4, 64, 32, (26, 20, 16))                        # (the knee hole's dark: unseen, the end panel's edge)
    im.rect(60, 4, 64, 32, shade(WOOD, 0.9))
    return im


def desk_side():
    """AJ28BDS: the desk's end (64 by 32): a framed wood panel under the top's edge."""
    im = Img(64, 32, WOOD)
    woodgrain(im, 0, 0, 64, 32, WOOD, 2891, True)
    im.rect(0, 0, 64, 4, shade(WOOD, 0.75))
    im.rect(0, 0, 64, 1, shade(LINO, 1.2))
    for x1 in (0, 32):
        im.frame(x1 + 2, 6, x1 + 30, 30, WOOD_D, 1)
    return im


def desk_top():
    """AJ28BDT (flat): the desk's top, green lino worn pale where the arms rest, a few ink spots."""
    r = random.Random(2892)
    im = Img(64, 64, LINO)
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(LINO, r.uniform(0.92, 1.06))
    for _ in range(5):
        im.set(r.randrange(64), r.randrange(64), (30, 30, 60))
    return im


def ledger_flat(u0, v0):
    """AJ28BLG (flat): the open ledger on the desk, its spread drawn where the ledger's place falls in the flat (u0, v0:
    its north-west corner; 32 by 18): two pages ruled in columns, entries in ink, a pencil across."""
    im = desk_top()
    w, h = 32, 18
    def put(x, y, c):
        im.set((u0 + x) % 64, (v0 + y) % 64, c)
    for y in range(h):
        for x in range(w):
            put(x, y, (70, 40, 30) if x in (0, w - 1) or y in (0, h - 1) else PAPER)
    for y in range(1, h - 1):
        put(w // 2, y, (150, 130, 110))
        put(w // 2 - 1, y, (200, 190, 170))
    for x0 in (2, w // 2 + 2):                                  # the ruled columns and the entries
        for y in range(3, h - 2, 2):
            for x in range(x0, x0 + 12):
                put(x, y, (180, 190, 205))
            if (y + x0) % 3:
                for x in range(x0 + 1, x0 + 2 + (y * 5 + x0) % 9):
                    put(x, y - 1, (40, 40, 70))
        for y in range(2, h - 2):
            put(x0 + 8, y, (200, 120, 110))
    for k in range(14):                                          # the pencil
        put(18 + k, 14 - k // 3, (220, 180, 40))
    return im


def ledger_side():
    """AJ28BLE: the ledger's edge (64 by 8): its pages' edges between the boards."""
    im = Img(64, 8, PAPER)
    im.rect(0, 0, 64, 1, (70, 40, 30))
    im.rect(0, 7, 64, 8, (70, 40, 30))
    for y in (2, 4, 6):
        im.rect(0, y, 64, y + 1, (200, 194, 176))
    return im


def chair_wood():
    """AJ28BCW: the chair's wood (64 by 48; its legs, seat's edge, back): dark varnished beech, the grain along."""
    im = Img(64, 48, shade(WOOD, 0.8))
    woodgrain(im, 0, 0, 64, 48, shade(WOOD, 0.8), 2893, True)
    for x in range(0, 64, 4):
        im.set(x, 0, shade(WOOD, 1.2))
    return im


def chair_back():
    """AJ28BCK: the chair's back (64 by 16, a 3D slab's sides): its top rail and three upright slats on the dark."""
    im = Img(64, 16, (30, 22, 16))
    im.rect(0, 0, 64, 5, shade(WOOD, 0.85))
    im.rect(0, 0, 64, 1, shade(WOOD, 1.2))
    for x in range(2, 64, 6):
        im.rect(x, 5, x + 3, 16, shade(WOOD, 0.8))
    return im


def seat_top():
    """AJ28BST (flat): the chair's seat, worn brown leather, its studs."""
    r = random.Random(2894)
    c = (92, 56, 36)
    im = Img(64, 64, c)
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(c, r.uniform(0.9, 1.08))
    for k in range(0, 64, 6):
        for y in (1, 23, 41):
            im.set(k, y, BRASSC)
    return im


def cabinet_front():
    """AJ28BFC: the filing cabinet's front (64 by 52, a lower laid from its top): four drawers in grey-green enamel,
    each its handle and its card holder with the years on it."""
    im = Img(64, 52, CAB)
    im.noise(3, 2895)
    im.rect(0, 0, 64, 2, shade(CAB, 1.25))
    for k in range(4):
        y1 = 2 + k * 12
        im.frame(2, y1 + 1, 22, y1 + 12, shade(CAB, 0.6), 1)
        im.rect(3, y1 + 2, 21, y1 + 3, shade(CAB, 1.2))
        im.rect(8, y1 + 7, 16, y1 + 9, (190, 190, 186))          # the handle
        im.rect(8, y1 + 9, 16, y1 + 10, (90, 90, 88))
        im.rect(9, y1 + 3, 15, y1 + 6, PAPER)                    # the card
        im.rect(10, y1 + 4, 14, y1 + 5, (60, 60, 80))
    im.rect(22, 0, 64, 52, shade(CAB, 0.85))                     # (its sides: the rest)
    return im


def cabinet_side():
    """AJ28BFS: the cabinet's side (64 by 52): plain enamel, a pressed rib."""
    im = Img(64, 52, shade(CAB, 0.9))
    im.noise(3, 2896)
    im.rect(0, 0, 64, 2, shade(CAB, 1.25))
    for x in (6, 18):
        im.rect(x, 6, x + 1, 48, shade(CAB, 1.1))
        im.rect(x + 1, 6, x + 2, 48, shade(CAB, 0.7))
    return im


def cabinet_top():
    """AJ28BFT (flat): the cabinet's top: enamel, a tray of index cards, a mug ring."""
    im = Img(64, 64, CAB)
    im.noise(3, 2897)
    return im


def radiator_front():
    """AJ28BRA: the radiator (64 by 36, a lower laid from its top): cast-iron columns in cream paint, the valve."""
    base = (196, 188, 160)
    im = Img(64, 36, shade(base, 0.45))
    for x in range(1, 64, 4):
        im.rect(x, 0, x + 3, 36, base)
        im.rect(x, 0, x + 1, 36, shade(base, 1.1))
        im.rect(x + 2, 0, x + 3, 36, shade(base, 0.75))
        im.rect(x, 2, x + 3, 3, shade(base, 0.7))
        im.rect(x, 32, x + 3, 33, shade(base, 0.7))
    im.rect(0, 34, 64, 36, (40, 38, 34))
    return im


def radiator_top():
    """AJ28BRB (flat): the radiator from above: its columns' tops across, the dark between."""
    base = (196, 188, 160)
    im = Img(64, 64, (60, 56, 48))
    for y in range(0, 64, 4):
        im.rect(0, y, 64, y + 3, shade(base, 0.95))
    return im


def keyboard_face():
    """AJ28BKY: the key board (64 by 36, a 3D slab's sides, 4 deep on the wall): a varnished board, KEYS on its rail,
    three rows of brass hooks, keys on numbered fibre tags, a hook empty here and there."""
    r = random.Random(2898)
    im = Img(64, 36, WOOD)
    woodgrain(im, 0, 0, 64, 36, WOOD, 2899)
    im.frame(0, 0, 64, 36, WOOD_D, 1)
    im.rect(1, 1, 63, 6, shade(WOOD, 0.75))
    gfx.text(im, "KEYS", 21, 1, PAPER, 1)
    for row, y in enumerate((9, 18, 27)):
        for k, x in enumerate(range(4, 60, 8)):
            im.rect(x + 1, y, x + 3, y + 2, BRASSC)
            if r.random() < 0.8:
                im.rect(x + 1, y + 2, x + 3, y + 5, (170, 170, 160))
                im.rect(x, y + 4, x + 5, y + 8, (210, 70, 50) if (row + k) % 3 else (230, 200, 90))
                im.set(x + 2, y + 6, PAPER)
    return im


# --- the pegs and the coat (2026-12-25; until then one slab with a coat painted on it) ---------------------------------
# Bodies, 3D slabs on the office's west wall (map_return_square.pegs()): (name, half its width about its middle, its depth
# from the wall, its foot and top over the floor). The coat hangs from a peg by its collar: sloping shoulders, the chest
# deeper than the sleeves at its sides, the waist drawn in by the belt, the skirt and the wider hem; on the other peg the
# clerk's cap. Each slab shows its own rows of one picture (coat_front()), 64 wide about the coat's middle, at twice the
# size; the slabs' ends (faces along the wall's normal) show it from END_U on: plain cloth, darker to the wall.
COAT_SLABS = (("C0", 3, 4, 60, 64), ("C1", 6, 6, 57, 60), ("C2", 8, 6, 54, 57), ("C3", 6, 8, 40, 54), ("C4", 6, 6, 37, 40),
              ("C5", 6, 8, 26, 37), ("C6", 8, 8, 16, 26))
COAT_SLEEVES = ("C7", 6, 10, 6, 26, 54)                       # (its two, from 6 to 10 beside the middle)
CAP_SLABS = (("H0", 4, 8, 61, 62), ("H1", 4, 6, 62, 65), ("H2", 5, 8, 65, 69))      # peak, band, crown
END_U = 48
WOOL, WOOL_L = (52, 61, 92), (74, 85, 118)


def coat_front():
    """The coat whole, 64 by 48 at twice the size (128 by 96: the middle at 64, its top at z 64): the clerk's navy
    greatcoat, double-breasted, brass buttons, a leather belt; its sleeves apart (coat_sleeve)."""
    r = random.Random(2900)
    im = Img(128, 96, WOOL)
    brass, seam = (206, 172, 76), shade(WOOL, 0.55)
    for y in range(96):
        for x in range(128):
            if x >= 2 * END_U:                                   # the ends: from the wall (either way) lighter outward
                k = 0.74 + 0.2 * min(x - 96, 16) / 16
            else:
                d = abs(x - 63.5)
                k = 1.06 - 0.016 * d                             # rounded to its sides
                if y >= 54:                                      # the skirt's pleats, deeper to the hem
                    k += (0.05 + 0.10 * (y - 54) / 42) * (1 if int(d * 0.9 + 0.5) % 6 in (0, 1, 2) else -1)
                if 8 <= y < 20:
                    k += 0.10 - 0.012 * (y - 8)                  # the light on the shoulders
            im.px[y * 128 + x][:3] = shade(WOOL, k * r.uniform(0.95, 1.05))
    im.rect(56, 0, 72, 8, WOOL_L)                                # the collar turned up, the lining dark in it, its loop
    im.rect(60, 0, 68, 5, (24, 26, 34))
    im.rect(56, 7, 72, 8, seam)
    im.rect(62, 0, 66, 2, (150, 130, 84))
    for k in range(14):                                          # the lapels, folded back to the first buttons
        w = 9 - k * 9 // 14
        for x0, x1, edge in ((62 - w, 62, 62 - w - 1), (66, 66 + w, 66 + w)):
            im.rect(x0, 8 + k * 2, x1, 10 + k * 2, shade(WOOL_L, 1.0 - 0.015 * k))
            im.rect(edge, 8 + k * 2, edge + 1, 10 + k * 2, seam)
        im.rect(62, 8 + k * 2, 66, 10 + k * 2, (206, 200, 184) if k < 7 else shade(WOOL, 0.8))   # a scarf at the neck
    im.rect(67, 36, 68, 94, seam)                                # the front's edge, buttoned over
    for y in (30, 39, 62, 71):                                   # the buttons, two rows
        for x in (56, 71):
            im.rect(x, y, x + 2, y + 2, brass)
            im.set(x, y, (246, 224, 140))
            im.set(x + 1, y + 2, seam)
    for y, c in ((48, 1.25), (49, 1.0), (50, 0.95), (51, 1.0), (52, 0.9), (53, 0.6)):    # the belt and its buckle
        im.rect(0, y, 128, y + 1, shade((86, 56, 36), c))
    im.frame(60, 48, 69, 54, brass, 1)
    im.rect(64, 49, 65, 53, (246, 224, 140))
    for x0 in (52, 69):                                          # the pockets' flaps
        im.rect(x0, 58, x0 + 7, 61, shade(WOOL, 1.16))
        im.rect(x0, 61, x0 + 7, 62, seam)
    im.rect(0, 92, 128, 93, seam)                                # the hem, stitched
    im.rect(0, 95, 128, 96, shade(WOOL, 0.45))
    return im


def coat_sleeve():
    """The sleeves (COAT_SLEEVES), 64 by 28 at twice the size: hanging empty, creased at the elbow, the cuff turned up
    with its three buttons, the dark of its mouth under it."""
    r = random.Random(2911)
    im = Img(128, 56, WOOL)
    for y in range(56):
        for x in range(128):
            d = (abs(x - 63.5) - 12) / 8                          # 0 at the body, 1 at its outside
            k = 0.8 + 0.34 * (1 - abs(2 * d - 0.9)) if 0 <= d <= 1 else 0.86
            if (y + int(4 * d)) % 23 in (9, 10) and 14 < y < 40:
                k -= 0.16                                        # creases
            im.px[y * 128 + x][:3] = shade(WOOL, max(0.5, k) * r.uniform(0.95, 1.05))
    im.rect(0, 0, 128, 1, shade(WOOL, 0.6))                      # the sleeve's seam at the shoulder
    im.rect(0, 43, 128, 44, shade(WOOL, 0.55))
    im.rect(0, 44, 128, 53, shade(WOOL_L, 0.92))
    im.rect(0, 53, 128, 56, (22, 24, 32))
    for x in (47, 79):
        for y in (45, 48, 51):
            im.set(x, y, (206, 172, 76))
    return im


def cap_side(part):
    """The cap's three slabs at twice the size (64 wide about its middle): 0 the peak, black and shiny; 1 the band, red
    cloth with the bus line's badge; 2 the crown, navy, piped."""
    h = {0: 2, 1: 6, 2: 8}[part]
    im = Img(128, h, {0: (26, 26, 30), 1: (134, 34, 32), 2: WOOL}[part])
    im.noise(3, 2912 + part)
    if part == 0:
        im.rect(0, 0, 128, 1, (120, 124, 136))
    elif part == 1:
        im.rect(0, 0, 128, 1, (92, 22, 22))
        im.rect(0, 5, 128, 6, (30, 24, 20))                      # the strap over the peak
        im.rect(61, 1, 67, 5, (206, 172, 76))
        im.rect(63, 2, 65, 4, (246, 230, 160))
    else:
        for y in range(h):
            for x in range(128):
                im.px[y * 128 + x][:3] = shade(WOOL, 1.16 - 0.06 * y - 0.02 * max(0, abs(x - 63.5) - 4))
        im.rect(0, 7, 128, 8, (150, 42, 38))
    return im


def peg_board():
    """AJ28BPB: the board the pegs stand in (64 by 6): varnished, bevelled, a screw between each two pegs."""
    im = Img(64, 6, WOOD)
    woodgrain(im, 0, 0, 64, 6, WOOD, 2915)
    im.rect(0, 0, 64, 1, shade(WOOD, 1.35))
    im.rect(0, 5, 64, 6, WOOD_D)
    for x in (4, 24, 36):
        im.set(x, 3, BRASSC)
    return im


def wool_flat():
    """AJ28BWF (flat): the coat's cloth where it lies nearly level (shoulders, hem's top)."""
    r = random.Random(2916)
    im = Img(64, 64, WOOL)
    for y in range(64):
        for x in range(64):
            im.px[y * 64 + x][:3] = shade(WOOL, (1.12 if (x + y) % 3 else 1.0) * r.uniform(0.95, 1.05))
    return im


def make_pegs(out, entries):
    """The slabs' pictures: AJ28BC0..C7 the coat's (their rows of the whole), AJ28BH0..H2 the cap's, the
    board, the pegs, the peak's flat."""
    whole = coat_front()
    top = COAT_SLABS[0][4]
    for name, _, _, z1, z2 in COAT_SLABS:
        im = Img(128, 2 * (z2 - z1))
        im.px = [list(q) for q in whole.px[128 * 2 * (top - z2):128 * 2 * (top - z1)]]
        scaled(out, "AJ28B" + name, im, entries, 64, z2 - z1, world=True)
    name, _, _, _, z1, z2 = COAT_SLEEVES
    scaled(out, "AJ28B" + name, coat_sleeve(), entries, 64, z2 - z1, world=True)
    for k, (name, _, _, z1, z2) in enumerate(CAP_SLABS):
        scaled(out, "AJ28B" + name, cap_side(k), entries, 64, z2 - z1, world=True)
    out["textures/AJ28BPB.png"] = peg_board().png()
    out["flats/AJ28BWF.png"] = wool_flat().png()
    peg = Img(64, 64, BRASSC)
    peg.noise(4, 2917)
    out["textures/AJ28BPG.png"] = out["flats/AJ28BPG.png"] = peg.png()
    peak = Img(64, 64, (30, 30, 35))
    peak.noise(3, 2918)
    out["flats/AJ28BPK.png"] = peak.png()


def desk_lamp():
    """Sprite AJ8LA0: the clerk's desk lamp, a brass stem and foot, its green glass shade lit from under (drawn at twice
    the size: the actor at scale 0.5)."""
    im = Img(32, 34, CLEAR)
    im.rect(8, 30, 24, 34, shade(BRASSC, 0.7))                  # the foot
    im.rect(9, 30, 23, 31, BRASSC)
    im.rect(15, 14, 17, 30, BRASSC)                             # the stem
    im.rect(16, 14, 17, 30, shade(BRASSC, 0.6))
    for y in range(4, 14):                                       # the shade, wider at its mouth
        half = 6 + (y - 4) // 2 + 4
        im.rect(16 - half, y, 16 + half, y + 1, shade((40, 120, 70), 0.8 + 0.04 * (y - 4)))
    im.rect(4, 13, 28, 14, (255, 240, 190))                     # its light at the mouth
    im.rect(8, 4, 24, 5, shade((40, 120, 70), 1.3))
    return im


CYR_MORE = {"Ж": ("10101", "10101", "01110", "10101", "10101"), "Х": ("10001", "01010", "00100", "01010", "10001"),
            "М": ("10001", "11011", "10101", "10001", "10001"), "Ш": ("10101", "10101", "10101", "10101", "11111"),
            "Ф": ("01110", "10101", "10101", "01110", "00100")}


def cyr(im, s, x, y, c, scale=1):
    """gfx_bus.cyr with the capitals it lacks (CYR_MORE)."""
    import gfx_bus
    for n, ch in enumerate(s):
        rows = CYR_MORE.get(ch) or gfx_bus.CYR[ch]
        for j, row in enumerate(rows):
            for i, bit in enumerate(row):
                if bit == "1":
                    im.rect(x + (n * 6 + i) * scale, y + j * scale, x + (n * 6 + i + 1) * scale, y + (j + 1) * scale, c)


def hand(im, r, x, y, words, c):
    """`words` words in a quick joined hand from x on, y its line: one stroke up and down, a capital at each word's
    start, a tall letter or a tail here and there."""
    for word in range(words):
        pts = [(x, y - 1), (x + 3, y - 8), (x + 5, y - 7), (x + 3, y), (x + 6, y - 1)]      # the capital
        for _ in range(r.randrange(5, 8)):
            px, _y = pts[-1]
            kind = r.random()
            if kind < 0.18:
                pts += [(px + 3, y - 7), (px + 2, y), (px + 5, y - 1)]
            elif kind < 0.3:
                pts += [(px + 2, y - 4), (px + 3, y), (px + 1, y + 3), (px + 5, y - 1)]
            else:
                pts += [(px + 2, y - 4), (px + 3, y), (px + 5, y - 1)]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = max(abs(bx - ax), abs(by - ay), 1)
            for i in range(n + 1):
                im.set(round(ax + (bx - ax) * i / n), round(ay + (by - ay) * i / n), c)
        x = pts[-1][0] + 7


def spot(im, cx, cy, r, c):
    """A round spot (Img.disc's has a pixel standing out on each side)."""
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if x * x + y * y <= r * r - r * 0.4 + 0.2:
                im.set(cx + x, cy + y, c)


def notice_on(base, kind, x0, ink=(40, 40, 60)):
    """A wall piece (64 by 128, the office's steel) at twice the size with a paper pinned on it: kind "routes" the
    town's lines as a diagram (the eight lines and N4, coloured, the stops on them, the depot), "roster" the night's
    duty roster for the 13th. `x0`: the base's first column (its place in the world's lay of the steel)."""
    im = Img(128, 256)
    for y in range(256):
        for x in range(128):
            im.px[y * 128 + x] = list(base.px[(y // 2) * 64 + (x // 2 + x0) % 64])
    # (2026-12-25: larger, their words at scale 2, 5 of the world high, in two lines; fewer rows)
    x1, y1, x2, y2 = (5, 12, 123, 176) if kind == "routes" else (6, 12, 122, 164)     # 40..122, 46..122 over the floor
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, shade(base.px[0][:3], 0.5))
    im.rect(x1, y1, x2, y2, PAPER)
    im.noise(2, 2903)
    im.frame(x1, y1, x2, y2, (180, 172, 150), 1)
    for px, py in ((x1 + 2, y1 + 2), (x2 - 4, y1 + 2), (x1 + 2, y2 - 4), (x2 - 4, y2 - 4)):
        im.rect(px, py, px + 2, py + 2, (170, 40, 40))
    if kind == "routes":
        cyr(im, "СХЕМА", 35, 18, ink, 2)
        cyr(im, "МАРШРУТОВ", 11, 32, ink, 2)
        cols = {"1": (40, 90, 170), "2": (190, 40, 40), "3": (60, 140, 70), "5": (200, 120, 30), "6": (120, 60, 140),
                "7": (60, 60, 60), "8": (30, 130, 140), "N4": (20, 20, 40)}
        # each line from the square's stop (A, the middle) to its end: points joined straight, across or at 45 degrees
        ways = {"1": ((61, 97), (33, 69), (18, 69)), "2": ((67, 97), (95, 69), (110, 69)), "3": ((64, 100), (110, 100)),
                "5": ((67, 103), (95, 131), (110, 131)), "6": ((61, 103), (33, 131), (18, 131)), "8": ((64, 100), (18, 100)),
                "7": ((61, 100), (61, 128), (40, 149), (40, 151)), "N4": ((67, 100), (67, 128), (88, 149), (88, 151))}
        for n, way in ways.items():
            for k, ((ax, ay), (bx, by)) in enumerate(zip(way, way[1:])):
                steps = max(abs(bx - ax), abs(by - ay))
                for i in range(steps + 1):
                    x, y = ax + (bx - ax) * i // steps, ay + (by - ay) * i // steps
                    im.rect(x - 1, y - 1, x + 2, y + 2, cols[n])
                if k == 0:                                       # a stop on its way
                    x, y = (ax + 2 * bx) // 3, (ay + 2 * by) // 3
                    spot(im, x, y, 3, cols[n])
                    spot(im, x, y, 1, PAPER)
        for n, way in ways.items():                              # its number at its end
            x, y = way[-1]
            if n == "N4":
                im.rect(x - 13, y - 8, x + 14, y + 9, cols[n])
                number(im, "N4", x - 9, y - 5, PAPER, 2)
            else:
                spot(im, x, y, 9, cols[n])
                big(im, n, x - 3, y - 5, PAPER, 2)
        spot(im, 64, 100, 10, (40, 60, 100))
        spot(im, 64, 100, 8, PAPER)
        gfx.text(im, "A", 60, 95, (40, 60, 100), 2)
        cyr(im, "ДЕПО", 18, 162, cols["7"], 2)                   # line 7's end
    else:
        cyr(im, "ГРАФИК", 13, 18, ink, 2)
        cyr(im, "ДЕЖУРСТВ", 13, 32, ink, 2)
        big(im, "13", 98, 17, (170, 30, 26), 2)
        im.frame(94, 14, 116, 30, (170, 30, 26), 1)
        im.rect(x1 + 5, 48, x2 - 5, 50, ink)
        r = random.Random(2901)
        rows = (("22.00", "2.00"), ("2.00", "6.00"), ("6.00", "14.00"), ("14.00", "22.00"))
        for k, (t1, t2) in enumerate(rows):
            y = 54 + k * 27
            if k == 0:                                           # tonight's shift marked
                im.rect(x1 + 5, y - 2, x2 - 5, y + 23, (250, 230, 120))
            span(im, t1, t2, 14, y, ink, 2)
            hand(im, r, 20, y + 20, 2, (40, 50, 120))            # who has it, in hand
            im.rect(x1 + 5, y + 23, x2 - 5, y + 24, (190, 186, 170))
    return im


# --- the theatre's foyer: LINE 2's mouth dressed as one of the foyer's doorways (map_return_theatre._build) -----------
MAHOG, MAHOG_D = (96, 50, 32), (54, 26, 16)
GILT, GILT_H, GILT_D = (204, 164, 64), (246, 214, 120), (130, 96, 34)


def wall2(base, x0, rows, w=64):
    """Twice the size: `rows` (r1, r2) of the base texture from its column x0 on (the world's lay), w wide."""
    r1, r2 = rows
    im = Img(w * 2, (r2 - r1) * 2)
    for y in range(im.h):
        for x in range(im.w):
            im.px[y * im.w + x] = list(base.px[(r1 + y // 2) * base.w + (x // 2 + x0) % base.w])
    return im


def gilt_bead(im, x1, y1, x2, y2):
    im.rect(x1, y1, x2, y2, GILT)
    if x2 - x1 > y2 - y1:
        im.rect(x1, y1, x2, y1 + 1, GILT_H)
        im.rect(x1, y2 - 1, x2, y2, GILT_D)
        for x in range(x1 + 1, x2, 4):
            im.set(x, y1 + (y2 - y1) // 2, GILT_D)
    else:
        im.rect(x1, y1, x1 + 1, y2, GILT_H)
        im.rect(x2 - 1, y1, x2, y2, GILT_D)
        for y in range(y1 + 1, y2, 4):
            im.set(x1 + (x2 - x1) // 2, y, GILT_D)


def mahogany(im, x1, y1, x2, y2, seed, vertical=True):
    woodgrain(im, x1, y1, x2, y2, MAHOG, seed, vertical)


def enamel_two(im, cx, y1):
    """The small enamel plate the bus doors carry, "2" on it: 24 by 22 at twice the size, its two screws."""
    x1, x2, y2 = cx - 12, cx + 12, y1 + 22
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, MAHOG_D)
    im.rect(x1, y1, x2, y2, (244, 242, 232))
    im.frame(x1, y1, x2, y2, INK, 2)
    big(im, "2", cx - 4, y1 + 4, INK, 3)                        # (9 by 15 in the 20 by 18 inside the rim)
    for sx in (x1 + 3, x2 - 4):
        im.set(sx, y1 + 3, (120, 120, 124))
        im.set(sx, y2 - 4, (120, 120, 124))


def foyer_head(out):
    """AJ28BAH (patch AJ28BAHH, twice the size): over LINE 2's mouth (64 by 80, a line's upper from the opening's head,
    96, to the foyer's ceiling, 176): the foyer's wall (AJ3F1, its frieze) and on it the doorway's head as the
    auditorium's has one: a mahogany lintel 96..118 between gilt beads, a cornice over it, and on it the small enamel
    plate with LINE 2's number as the bus doors carry."""
    base = unpng(out["textures/AJ3F1.png"])
    im = wall2(base, 0, (0, 80))
    y_top, y_bot = (176 - 120) * 2, 160                          # 120..96 over the floor
    im.rect(0, y_top + 4, 128, y_bot, MAHOG)
    mahogany(im, 0, y_top + 4, 128, y_bot, 2903, False)
    im.rect(0, y_top, 128, y_top + 4, shade(MAHOG, 1.25))        # the cornice's lip, catching the light
    im.rect(0, y_top + 4, 128, y_top + 6, MAHOG_D)
    gilt_bead(im, 0, y_top + 8, 128, y_top + 11)
    gilt_bead(im, 0, y_bot - 5, 128, y_bot - 2)
    im.rect(0, y_bot - 2, 128, y_bot, MAHOG_D)
    enamel_two(im, 64, y_top + 15)
    return im


def foyer_jamb(out, x0, side):
    """AJ28BAW / AJ28BAE (patches ..H, twice the size): the foyer's wall beside LINE 2's mouth (64 by 176, the piece 16
    long: its first 16 shown) with the doorway's architrave on it by the opening: a mahogany jamb 12 wide from its
    plinth up to the head's corner block (120), gilt beads along its two edges, a gilt rosette on the block. `x0` the
    wall's lay at the piece's start; `side` where the opening is: "right" (the west jamb) or "left" (the east)."""
    base = unpng(out["textures/AJ3F1.png"])
    im = wall2(base, x0, (0, 176))
    a, b = (8, 32) if side == "right" else (0, 24)               # the jamb's 12 (24 at twice) beside the opening
    top = (176 - 120) * 2
    im.rect(a, top + 4, b, 352, MAHOG)
    mahogany(im, a, top + 4, b, 352, 2904 + (side == "left"))
    im.rect(a, top, b, top + 4, shade(MAHOG, 1.25))
    gilt_bead(im, a + 2, top + 48, a + 5, 330)
    gilt_bead(im, b - 5, top + 48, b - 2, 330)
    im.rect(a, top + 6, b, top + 44, shade(MAHOG, 0.9))          # the corner block, its rosette
    im.frame(a + 2, top + 8, b - 2, top + 42, MAHOG_D, 1)
    im.disc((a + b) // 2, top + 25, 7, GILT)
    im.disc((a + b) // 2, top + 25, 4, GILT_H)
    im.disc((a + b) // 2, top + 25, 2, GILT_D)
    im.rect(a, 330, b, 352, shade(MAHOG, 0.8))                   # the plinth
    im.rect(a, 330, b, 332, shade(MAHOG, 1.2))
    im.rect(a - 1 if a else b, top, a if a else b + 1, 352, MAHOG_D)   # its shadow on the wall
    return im


def reveal():
    """AJ28BRV: the mouth's reveals (64 by 96, the recess's walls, 16 deep: the first 16 shown): mahogany, a gilt bead
    at each edge, a sunk panel between, the plinth at the foot."""
    im = Img(64, 96, MAHOG)
    mahogany(im, 0, 0, 64, 96, 2905)
    gilt_bead(im, 0, 0, 2, 96)
    gilt_bead(im, 14, 0, 16, 96)
    im.frame(4, 6, 12, 82, MAHOG_D, 1)
    im.rect(4, 6, 12, 7, shade(MAHOG, 1.25))
    im.rect(0, 86, 64, 96, shade(MAHOG, 0.75))
    im.rect(0, 86, 64, 87, shade(MAHOG, 1.2))
    return im


def soffit():
    """AJ28BWD (flat): the mouth's soffit: mahogany boards along, a gilt bead at every 16."""
    im = Img(64, 64, MAHOG)
    mahogany(im, 0, 0, 64, 64, 2906, False)
    for y in range(0, 64, 16):
        im.rect(0, y, 64, y + 1, GILT_D)
    return im


def scaled(out, name, im, entries, w, h, world=False):
    """`im` drawn at twice the size of the world's w by h: TEXTURES gives its own size, scaled by 2; `world`: a line's
    offsets along it are in the world's units."""
    assert (im.w, im.h) == (2 * w, 2 * h), (name, im.w, im.h, w, h)
    out[f"patches/{name}H.png"] = im.png()
    pan = "\tWorldPanning\n" if world else ""
    entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n{pan}'
                   f'\tPatch "{name}H", 0, 0\n}}\n')


# where the pictures fall in the world (the map's code asserts them: map_return_square.office_furniture,
# map_return_theatre._build): the ledger's north-west corner in its flat (u, v), the lay of the office's steel at the
# two papers' pieces, the lay of the foyer's wall at the two jambs' pieces
LEDGER_UV = (12, 2)
ROUTES_X0, ROSTER_X0 = 0, 0
JAMB_X0 = (0, 48)


def make_office_and_foyer(out, ledger_at=LEDGER_UV):
    entries = []
    out["textures/AJ28BDF.png"] = desk_front().png()
    out["textures/AJ28BDS.png"] = desk_side().png()
    out["flats/AJ28BDT.png"] = desk_top().png()
    out["flats/AJ28BLG.png"] = ledger_flat(*ledger_at).png()
    out["textures/AJ28BLE.png"] = ledger_side().png()
    out["textures/AJ28BCW.png"] = chair_wood().png()
    out["textures/AJ28BCK.png"] = chair_back().png()
    out["flats/AJ28BST.png"] = seat_top().png()
    out["textures/AJ28BFC.png"] = cabinet_front().png()
    out["textures/AJ28BFS.png"] = cabinet_side().png()
    out["flats/AJ28BFT.png"] = cabinet_top().png()
    out["textures/AJ28BRA.png"] = radiator_front().png()
    out["flats/AJ28BRB.png"] = radiator_top().png()
    out["textures/AJ28BKY.png"] = keyboard_face().png()
    make_pegs(out, entries)
    out["sprites/AJ8LA0.png"] = desk_lamp().png(grab=(16, 33))
    steel = unpng(out["textures/AJJ1SS0.png"])
    for name, kind, x0 in (("AJ28BNR", "routes", ROUTES_X0), ("AJ28BND", "roster", ROSTER_X0)):
        scaled(out, name, notice_on(steel, kind, x0), entries, 64, 128, world=True)   # (cut by the desk's grid)
    scaled(out, "AJ28BAH", foyer_head(out), entries, 64, 80, world=True)     # (cut by the foyer's pools)
    scaled(out, "AJ28BAW", foyer_jamb(out, JAMB_X0[0], "right"), entries, 64, 176)
    scaled(out, "AJ28BAE", foyer_jamb(out, JAMB_X0[1], "left"), entries, 64, 176)
    out["textures/AJ28BRV.png"] = reveal().png()
    out["flats/AJ28BWD.png"] = soffit().png()
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP28's dressing (tools/gfx_return_dressb.py): the line office's papers, LINE 2's "
                                 "doorway in the foyer, twice the size\n" + "".join(entries)).encode()
