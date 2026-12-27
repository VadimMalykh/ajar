"""The same place in two maps (task same-town, 2026-12-28; PLAN.md, "The same places that differ between maps"): what
MAP29's and MAP30's High Street and square needed drawn so that one place looks one way at one time.

  textures/AJ30GK   128 by 192  the store's dock's gate shut, from the street: two leaves of upright boards in the manner
                    of the arcade's (gfx_otherone, AJ30GB), 192 high as the doorway: five ledges, braces, strap hinges,
                    an iron plate along the foot where the carts knock it, a bar across the meeting stiles
  textures/AJ30GKL, AJ30GKR   60 by 192  the same leaves folded back into the passage (MAP29): the south one from its
                    hinge on, the north one to its hinge (the last 4 at the meeting edge hidden by the wall's end)
  textures/AJ30GKE  8 by 192  a leaf's edge
  textures/AJ30GKN  128 by 192  the gate forty years on (MAP30 NOW; AFTER ages it further: after30 KIND_TOWN)
  sprites/AJ29N0    the dock's hours beside it (map29.zs Map29Hours args[0] 3), at twice its size as the other boards
  textures/AJ30GP   48 by 136  the hoarding's gap boarded up from behind (MAP30 THEN)
  textures/AJ30SB   128 by 16  the scaffold board nailed across it: MAP29's (AJ29SB) lying, two nails at either end
  textures/AJ30XA   64 by 128  the game's brass (AJXA) under a name of the town's, for AFTER to age
  AJ22SKYM (textures.txt)  MAP22's day sky the other way round, for a level's own sky: a sky transfer (MAP22's, MAP30's)
                    shows AJ22SKY mirrored, so MAP29's, which is its level's sky, had the sun in the north
"""
import random

from gfx import Img, shade, unpng

W, H = 128, 192
PAINT = (62, 78, 64)                    # the store's cart paint, a dull green (gfx_hinges8's shop front's)
IRON = (34, 33, 32)
LEDGES = (12, 52, 92, 132)              # the ledges' tops, 10 high; the foot's iron plate from PLATE
PLATE = 172


def leaf(im, x1, x2, hinge_left, seed):
    rnd = random.Random(seed)
    for x in range(x1, x2, 8):                                         # the boards
        c = shade(PAINT, rnd.uniform(0.9, 1.1))
        im.rect(x, 0, min(x + 8, x2), H, c)
        im.rect(x, 0, x + 1, H, shade(PAINT, 0.52))
        im.rect(min(x + 7, x2 - 1), 0, min(x + 8, x2), H, shade(PAINT, 0.8))
    for y in LEDGES:                                                   # lit on top, their shadow under them
        im.rect(x1 + 2, y, x2 - 2, y + 10, shade(PAINT, 1.16))
        im.rect(x1 + 2, y, x2 - 2, y + 1, shade(PAINT, 1.4))
        im.rect(x1 + 2, y + 10, x2 - 2, y + 12, shade(PAINT, 0.48))
        for x in range(x1 + 6, x2 - 3, 8):                             # a nail in each board
            im.set(x, y + 5, shade(PAINT, 0.6))
    for ya, yb in ((LEDGES[0] + 12, LEDGES[1]), (LEDGES[1] + 12, LEDGES[2]), (LEDGES[2] + 12, LEDGES[3])):
        for y in range(ya, yb):                                        # the braces, rising from the hinge side's foot
            f = (y - ya) / (yb - ya)
            xc = int(x2 - 12 - f * (x2 - x1 - 18)) if hinge_left else int(x1 + 4 + f * (x2 - x1 - 18))
            im.rect(xc, y, xc + 9, y + 1, shade(PAINT, 1.1))
            im.rect(xc, y, xc + 1, y + 1, shade(PAINT, 1.3))
            im.rect(xc + 9, y, xc + 10, y + 1, shade(PAINT, 0.52))
    for y in (LEDGES[0] + 2, LEDGES[2] + 2, LEDGES[3] + 2):            # the strap hinges
        xs, xe = (x1, x1 + 40) if hinge_left else (x2 - 40, x2)
        im.rect(xs, y, xe, y + 6, IRON)
        im.rect(xs, y, xe, y + 1, shade(IRON, 1.9))
        tip = xe - 3 if hinge_left else xs
        im.rect(tip, y - 1, tip + 3, y + 7, IRON)
        for xb in range(xs + 5, xe - 3, 9):
            im.rect(xb, y + 2, xb + 2, y + 4, (92, 90, 84))
        knuckle = x1 if hinge_left else x2 - 4
        im.rect(knuckle, y - 3, knuckle + 4, y + 9, shade(IRON, 1.4))
        im.rect(knuckle, y - 3, knuckle + 1, y + 9, shade(IRON, 2.0))
    im.rect(x1 + 1, PLATE, x2 - 1, H - 3, (70, 70, 72))                # the iron plate along the foot, scraped
    im.rect(x1 + 1, PLATE, x2 - 1, PLATE + 1, (112, 112, 112))
    im.rect(x1 + 1, H - 4, x2 - 1, H - 3, (40, 40, 42))
    for x in range(x1 + 5, x2 - 3, 12):
        im.rect(x, PLATE + 3, x + 2, PLATE + 5, (118, 116, 110))
    for _ in range(9):
        x, y = rnd.randrange(x1 + 3, x2 - 16), rnd.randrange(PLATE + 6, H - 5)
        im.rect(x, y, x + rnd.randint(4, 13), y + 1, rnd.choice(((98, 96, 94), (52, 50, 50), (96, 66, 46))))


def worn(im, seed, n=150):
    """The paint worn to the wood here and there, down the boards' grain."""
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(0, im.w), rnd.randrange(0, PLATE - 4)
        im.rect(x, y, x + 1, y + rnd.randint(1, 5), shade((128, 118, 98), rnd.uniform(0.75, 1.0)))


def gate():
    im = Img(W, H, PAINT)
    leaf(im, 0, 64, True, 3111)
    leaf(im, 64, 128, False, 3112)
    worn(im, 3113)
    im.rect(63, 0, 65, H, (16, 16, 14))                                # where the leaves meet
    im.rect(0, 0, W, 2, shade(PAINT, 0.4))                             # the head's shadow
    im.noise(4, 3114)
    return im


def shut():
    im = gate()
    im.rect(44, 112, 84, 119, IRON)                                    # the bar across the stiles in its two staples,
    im.rect(44, 112, 84, 113, shade(IRON, 2.0))
    for x in (48, 76):
        im.rect(x, 109, x + 4, 122, (64, 62, 60))
        im.rect(x, 109, x + 1, 122, (104, 102, 96))
    im.rect(61, 119, 67, 122, (70, 68, 64))                            # its padlock
    im.rect(59, 122, 69, 132, (120, 98, 52))
    im.rect(59, 122, 69, 123, (168, 142, 84))
    im.rect(63, 126, 65, 129, (24, 20, 14))
    return im


def cut(im, x1, x2):
    out = Img(x2 - x1, im.h)
    for y in range(im.h):
        for x in range(x1, x2):
            out.set(x - x1, y, im.px[y * im.w + x][:3])
    return out


def edge():
    im = Img(8, H, shade(PAINT, 0.72))
    im.rect(0, 0, 1, H, shade(PAINT, 0.5))
    im.rect(3, 0, 4, H, shade(PAINT, 0.5))                             # boards 4 thick on ledges 4 thick
    for y in LEDGES:
        im.rect(4, y, 8, y + 10, shade(PAINT, 0.95))
        im.rect(4, y, 8, y + 1, shade(PAINT, 1.2))
    im.rect(0, PLATE, 2, H - 3, (76, 76, 78))
    im.noise(4, 3115)
    return im


DOCK_BOARD = ["GOODS IN", "SHUT 1 P.M.", "TO 6 P.M."]


def dock_board():
    """160 by 104 (80 by 52 on the front beside the gate): an enamelled plate, the store's green on cream, a green rim,
    four screws, a chip or two at the edge."""
    import gfx_secondfix as SF
    w, h = 160, 104
    ink = (36, 66, 46)
    im = Img(w, h, SF.CREAM)
    im.noise(3, 3116)
    im.frame(0, 0, w, h, shade(ink, 0.8), 2)
    im.frame(4, 4, w - 4, h - 4, ink, 2)
    y = SF.lines_on(im, DOCK_BOARD[:1], 16, ink, (2,))
    im.rect(24, y + 2, w - 24, y + 4, ink)
    SF.lines_on(im, DOCK_BOARD[1:], y + 16, (150, 34, 28), (2, 2), gap=9)
    for x, y in ((10, 10), (w - 11, 10), (10, h - 11), (w - 11, h - 11)):
        im.disc(x, y, 2, (120, 118, 110))
        im.set(x, y, (60, 58, 54))
    for x, y, a, b in ((0, 70, 2, 4), (w - 2, 30, 2, 3), (60, h - 2, 5, 2), (w - 3, h - 3, 3, 3)):    # chipped to the iron
        im.rect(x, y, x + a, y + b, (74, 54, 44))
    return im


def gap_boards():
    """The gap in the hoarding boarded up from behind, 48 by 136: rough boards on end, each its own length of grey deal,
    dark joints, two rails behind showing between them, the nails in rows; the hoarding's broken edges throw their shade
    on it at the sides and the head of it is under the panels' tops."""
    import gfx_secondfix as SF
    rnd = random.Random(3121)
    im = Img(48, 136, (22, 20, 18))
    x, k = 0, 0
    while x < 48:
        w = min(rnd.choice((9, 10, 11)), 48 - x)
        if 48 - x - w < 5:
            w = 48 - x
        top = rnd.randrange(0, 7)
        tone = rnd.uniform(0.72, 1.0)
        grain = [rnd.uniform(0.88, 1.08) for _ in range(w)]
        for y in range(top, 136):
            for i in range(w - 1):
                c = shade(SF.BOARD_WOOD, tone * grain[i] * rnd.uniform(0.96, 1.04))
                im.set(x + i, y, c)
        im.rect(x, top, x + w - 1, top + 1, shade(SF.BOARD_WOOD, 1.2 * tone))
        for y in (24, 104):                                            # the rows of nails, a rust run under each
            im.rect(x + w // 2 - 1, y, x + w // 2 + 1, y + 2, (46, 42, 40))
            for d in range(2, rnd.randrange(5, 12)):
                p = im.px[(y + d) * 48 + x + w // 2][:3]
                im.set(x + w // 2, y + d, [int(a * 0.75 + b * 0.25) for a, b in zip(p, (110, 60, 34))])
        if rnd.random() < 0.7:                                         # a knot
            kx, ky = x + w // 2, rnd.randrange(34, 96)
            im.disc(kx, ky, 2, shade(SF.BOARD_WOOD, 0.55 * tone))
            im.set(kx, ky, shade(SF.BOARD_WOOD, 0.4))
        x += w
        k += 1
    for y in range(136):                                               # the panels' shade at either side, the wet foot
        for i in range(48):
            f = min(1.0, 0.6 + 0.1 * min(i, 47 - i)) * (1.0 if y < 118 else 1.0 - 0.018 * (y - 118))
            im.set(i, y, shade(im.px[y * 48 + i][:3], f))
    return im


def board_across(src):
    """MAP29's scaffold board (AJ29SB, 16 by 128) laid on its side, 128 by 16, and nailed: two heads at either end past
    the hoops, into the panels beside the gap."""
    im = Img(128, 16)
    for y in range(16):
        for x in range(128):
            im.set(x, y, src.px[x * 16 + (15 - y)][:3])
    for x in (14, 20, 105, 111):
        for y in (4, 10):
            im.rect(x, y, x + 2, y + 2, (52, 50, 50))
            im.set(x, y, (134, 132, 128))
            im.set(x + 1, y + 2, (112, 84, 58))
    return im


def make(out):
    import gfx_after30
    out["textures/AJ30GK.png"] = shut().png()
    g = gate()
    out["textures/AJ30GKL.png"] = cut(g, 0, 60).png()
    out["textures/AJ30GKR.png"] = cut(g, 68, 128).png()
    out["textures/AJ30GKE.png"] = edge().png()
    im = shut()                                                        # forty years on, as door_now's (gfx_asyouwere)
    gfx_after30.weather_out(im, 3118, floor_row=im.h - 1, soot=0.14, dull=0.2)
    out["textures/AJ30GKN.png"] = im.png()
    out["sprites/AJ29N0.png"] = dock_board().png(grab=(80, 104))
    out["textures/AJ30GP.png"] = gap_boards().png()
    out["textures/AJ30SB.png"] = board_across(unpng(out["textures/AJ29SB.png"])).png()
    out["textures/AJ30XA.png"] = out["textures/AJXA.png"]
    sky = unpng(out["textures/AJ22SKY.png"])
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + (f'\n// MAP22\'s day sky the other way round (tools/gfx_sametown.py): MAP29\'s own sky by day\n'
                                 f'WallTexture "AJ22SKYM", {sky.w}, {sky.h}\n{{\n\tPatch "textures/AJ22SKY.png", 0, 0 {{ FlipX }}\n}}\n'
                                 ).encode()
