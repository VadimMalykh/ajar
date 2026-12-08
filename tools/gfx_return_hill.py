"""MAP28, stage 2 (the hill; tools/map_return_hill.py names them): the pictures part 2 needs that MAP07's look
(tools/gfx_observatory.py) and the night lab (tools/gfx_night.py) do not already have. Called from gfx_return.make.
  AJNG<f>, AJNS<f>, AJNO<f>  the stop's clock at the hours the night lab has no face for, frames after its fourteen
                             (FACES_MORE; night.zs AjarNight.FACES lists the same hours in the same order): O 23.45, P 22.00
  AJNPG0, AJNQG0             the porters' hour plate (night.zs PLATES[6]): PORTERS, FIRST 22.00, LAST 5.00; THEN, NOW
  AJ28HLV, AJ28HLVN          the bridge's lever, 32 wide, on the stump's porch wall (MAP07's AJ7A3, 128 high): the
                             plain lever of gfx.lever cut to its plate (a switch: ANIMDEFS, added here)
  AJ28HGA                    the bridge's gate THEN, 112 by 96, a mid texture: steel bars, a cross rail, the lock box
  AJ28HWK                    (flat) the deck's wreck NOW, forty years in the ravine: rotten grey planks, gaps, moss
                             (the deck's sectors' user_wreck: night.zs NightDeck lays it when NOW's deck lands)
  AJ28HTR, AJ28HTN           the deck's sides while it stands (its parapets' `side`), THEN new timber, NOW grey: 64 by
                             168, rows 0..40 the parapet's boarding (z 40..0), 40..50 the deck's edge beam, 50..168 the
                             trestle under it (posts on every 64 of the deck's length, cross-braces over dark)
  AJ28HP1, AJ28HPL, AJ28HP2  the low road's portal THEN in the ravine's east end wall (x 800): the south wall piece
                             (y 2400..2448, 48 wide), the lintel over the mouth (y 2448..2544, 96, an upper laid from
                             the ravine's sky at 512), the north piece (2544..2592, 48); 640 high, row r at z 512 - r:
                             MAP07's rock (AJ7XR) down to z 0, under it dressed stone jambs round the mouth (z 0..-128)
                             and the lintel (z 0..-32) with the plate DEPOT and an arrow (64 by 24, MAP07's midnight
                             blue and gilt). One drawing of 192 columns, column m at y 2592 - m, cut in three
  AJWSA0, AJWSB0             MAP22's fitters' stand under the tag THEN (town.zs Map22Stand: wall sprites): the night
                             lab's stand (gfx_night.stand_front, stand_side), the rail from the front, a trestle's side
"""
import random

import gfx
import gfx_night as GN
import map_night
from gfx import Img, unpng, shade, text

FACES_MORE = [23 * 60 + 45, 22 * 60]            # 23.45 (every clock THEN starts there), 22.00 (PORTERS' first)
PORTERS = ("PORTERS", "22.00", "5.00")           # night.zs PLATES[6]
PLATE = 6


def lever(out, on):
    wall = unpng(out["textures/AJ7A3.png"])
    big = gfx.lever(wall, on, 128)
    im = Img(32, 128)
    for y in range(128):
        for x in range(32):
            im.px[y * 32 + x] = list(big.px[y * 64 + x + 16])
    return im


def gate():
    """The steel gate across the deck's knoll end, as a mid texture (see-through between its bars)."""
    w, h = 112, 96
    im = Img(w, h, (0, 0, 0, 0))
    steel, dark, rust = (96, 102, 110), (50, 54, 60), (120, 80, 50)
    for x in range(2, w - 2, 10):                                 # the bars
        im.rect(x, 4, x + 3, h, steel)
        im.rect(x + 2, 4, x + 3, h, dark)
        im.disc(x + 1, 3, 2, steel)                               # their spear heads
    for y in (14, 58):                                            # two rails across
        im.rect(0, y, w, y + 6, steel)
        im.rect(0, y + 5, w, y + 6, dark)
    im.rect(0, 4, 3, h, dark)                                     # the posts at either end
    im.rect(w - 3, 4, w, h, dark)
    im.rect(w // 2 - 7, 44, w // 2 + 7, 64, (70, 72, 78))         # the lock box, its keyhole
    im.frame(w // 2 - 7, 44, w // 2 + 7, 64, dark, 1)
    im.rect(w // 2 - 1, 50, w // 2 + 1, 57, (20, 20, 22))
    im.rect(w // 2 - 12, 66, w // 2 + 12, 70, rust)               # the chain under it
    return im


def wreck():
    """The deck NOW, forty years in the ravine (a flat, 64 by 64): its planks as THEN's deck lays them (FLAT5_2: along y,
    the way across), five long boards to the 64, gone grey; butt joints, a board rotted through here and there (the
    ravine's rock under it, the ends ragged), open gaps between them with moss in them, rust where the nails were on the
    two joists (rows 14 and 46). It wraps both ways."""
    r = random.Random(2841)
    im = Img(64, 64, (34, 36, 32))                                 # the ravine's floor under the deck
    for _ in range(64 * 8):
        im.set(r.randrange(64), r.randrange(64), shade((60, 62, 56), r.uniform(0.6, 1.2)))
    MOSS = (70, 96, 50)

    def moss(x, y, n):
        for _ in range(n):
            im.set((x + r.randrange(-2, 3)) % 64, (y + r.randrange(-3, 4)) % 64, shade(MOSS, r.uniform(0.7, 1.2)))

    x0 = 0
    for k, w in enumerate((13, 13, 12, 13, 13)):
        base = shade((118, 114, 104), r.uniform(0.74, 1.04))
        gone = set()                                               # rows rotted through
        if k in (1, 4):
            g0, n = r.randrange(64), r.randrange(9, 16)
            gone = {(g0 + i) % 64 for i in range(n)}
        joint = r.randrange(64)
        streak = [r.uniform(0.88, 1.06) for _ in range(w)]         # the grain: a shade a column, opened by the weather
        for y in range(64):
            if y in gone:
                continue
            for i in range(1, w):                                  # (column 0 the gap to the next board)
                c = shade(base, streak[i] * r.uniform(0.94, 1.05))
                if i in (1, w - 1):
                    c = shade(c, 0.78)                             # its edges, worn round
                if r.random() < 0.04:
                    c = shade((86, 76, 60), r.uniform(0.8, 1.1))   # rot
                im.set(x0 + i, y, c)
            if y == joint:
                im.rect(x0 + 1, y, x0 + w, y + 1, shade(base, 0.45))   # a butt joint
        for y in sorted(gone):                                     # the ragged ends where it rotted through
            for e in ((y - 1) % 64, (y + 1) % 64):
                if e not in gone:
                    for i in range(1, w):
                        if r.random() < 0.5:
                            im.set(x0 + i, e, (34, 36, 32))
            if r.random() < 0.3:
                moss(x0 + r.randrange(1, w), y, 6)
        for jy in (14, 46):                                        # rust where the nails were, on the joists
            if jy not in gone:
                for nx in (x0 + 3, x0 + w - 3):
                    im.set(nx, jy, (112, 66, 40))
                    im.set(nx, jy + 1, (84, 52, 34))
        for _ in range(3):                                         # moss in the gap beside it
            moss(x0, r.randrange(64), 8)
        x0 += w
    return im


def trestle(now):
    """The deck's side while it stands, 64 by 168 (its parapet's `side`: laid from the parapet's top, z 40): the boarded
    parapet, the deck's edge beam, the trestle under it; a post on each edge (two halves: one post on every 64 of the
    deck's length), cross-braces between over the dark under the deck. THEN new timber, NOW forty years grey."""
    r = random.Random(2842 + now)
    wood = (124, 120, 110) if now else (152, 106, 62)
    dark = (22, 22, 20) if now else (20, 16, 12)
    im = Img(64, 168, dark)
    for y in range(50, 168):                                       # the rock under the deck, dim between the members
        for x in range(64):
            if r.random() < 0.25:
                im.set(x, y, shade((48, 48, 46), r.uniform(0.7, 1.1)))

    def timber(x1, y1, x2, y2, f=1.0):
        for y in range(y1, y2):
            for x in range(x1, x2):
                c = shade(wood, f * r.uniform(0.9, 1.06))
                if now and r.random() < 0.06:
                    c = shade((70, 74, 66), r.uniform(0.8, 1.1))   # weather streaks
                im.set(x, y, c)

    for k, y in enumerate(range(4, 40, 9)):                        # the parapet's boards
        timber(0, y, 64, y + 8, 0.96 if k % 2 else 1.0)
        im.rect(0, y + 8, 64, y + 9, shade(wood, 0.45))
    timber(0, 0, 64, 4, 1.12)                                      # its cap rail
    im.rect(0, 3, 64, 4, shade(wood, 0.5))
    timber(0, 40, 64, 50, 0.7)                                     # the deck's edge beam, its bolts
    for x in range(8, 64, 16):
        im.disc(x, 45, 1, (110, 70, 44) if now else (70, 70, 74))
    for t in range(-2, 3):                                         # the cross-braces, one each way
        for y in range(54, 160):
            f = (y - 54) / 106
            for x in (int(6 + 52 * f) + t, int(58 - 52 * f) + t):
                im.set(x, y, shade(wood, 0.78 if t < 2 else 0.5))
    timber(0, 102, 64, 108, 0.84)                                  # the waling across
    im.rect(0, 108, 64, 109, shade(wood, 0.45))
    for x0, x1 in ((0, 6), (58, 64)):                              # the posts (half a post each side of the seam)
        timber(x0, 40, x1, 168, 0.92)
    im.rect(5, 50, 6, 168, shade(wood, 0.5))
    im.rect(58, 50, 59, 168, shade(wood, 0.5))
    timber(0, 160, 64, 168, 0.66)                                  # the sill on the ravine's floor
    if now:                                                        # moss at the foot and on the beam
        for _ in range(90):
            im.set(r.randrange(64), r.randrange(146, 168), shade((66, 92, 48), r.uniform(0.7, 1.2)))
        for _ in range(30):
            im.set(r.randrange(64), r.randrange(44, 50), shade((66, 92, 48), r.uniform(0.7, 1.2)))
    for y in range(110, 168):                                      # darker towards the foot
        for x in range(64):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], 1 - 0.3 * (y - 110) / 58)
    for y in range(168):                                           # the same from either side
        for x in range(1, 32):
            im.px[y * 64 + 64 - x] = list(im.px[y * 64 + x])
    return im


GILT, MIDN, STONE = (204, 168, 84), (28, 36, 76), (206, 190, 160)      # MAP07's (gfx_observatory: GILT, MIDN, TRAV)


def portal(out):
    """The low road's portal (see the docstring): 192 by 640, column m at y 2592 - m (the ravine's side of x 800 is laid
    from north to south), row r at z 512 - r. Returns the three pieces: P2 (m 0..48), PL (48..144), P1 (144..192)."""
    rock = unpng(out["textures/AJ7XR.png"])
    w, h = 192, 640
    im = Img(w, h)
    for y in range(h):
        for m in range(w):                                         # AJ7XR as the map lays it there (Map.align)
            im.px[y * w + m] = list(rock.px[(y % rock.h) * rock.w + (m + 32) % 64])
    r = random.Random(2843)

    def block(x1, y1, x2, y2):
        c = shade(STONE, r.uniform(0.88, 1.02))
        for y in range(y1, y2):
            for x in range(x1, x2):
                im.set(x, y, shade(c, r.uniform(0.96, 1.03)))
        im.rect(x1, y1, x2, y1 + 1, shade(STONE, 1.12))            # its arris, catching the light
        im.rect(x1, y2 - 1, x2, y2, shade(STONE, 0.5))             # the joints
        im.rect(x2 - 1, y1, x2, y2, shade(STONE, 0.6))
        im.rect(x1, y1, x1 + 1, y2, shade(STONE, 0.7))

    z0 = 512                                                       # the row of z 0, the ravine's rim
    for k, y in enumerate(range(z0 + 32, h - 14, 16)):             # the jambs: quoins, long and short by turns
        n = 34 if k % 2 else 22
        block(48 - n, y, 48, y + 16)                               # north of the mouth
        block(144, y, 144 + n, y + 16)                             # south of it
    block(8, h - 14, 48, h)                                        # the plinths
    block(144, h - 14, 184, h)
    for x1, x2 in ((12, 64), (64, 128), (128, 180)):               # the lintel: three stones
        block(x1, z0, x2, z0 + 32)
    im.rect(48, z0 + 31, 144, z0 + 32, shade(STONE, 0.35))         # its soffit's shadow line
    im.rect(4, z0 - 6, 188, z0, shade(STONE, 1.04))                # the cornice over it
    im.rect(4, z0 - 6, 188, z0 - 5, shade(STONE, 1.18))
    im.rect(4, z0 - 1, 188, z0, shade(STONE, 0.45))
    # the plate, 64 by 24: DEPOT, and an arrow pointing on into the low road; midnight blue enamel, gilt letters and rim
    px, py = 64, z0 + 4
    im.rect(px, py, px + 64, py + 24, MIDN)
    im.frame(px, py, px + 64, py + 24, GILT, 1)
    im.frame(px + 1, py + 1, px + 63, py + 23, shade(MIDN, 0.6), 1)
    text(im, "DEPOT", px + 3, py + 3, GILT, 2)
    cx = px + 32
    im.rect(cx - 1, py + 17, cx + 2, py + 22, GILT)                # the arrow: straight on
    for k in range(4):
        im.rect(cx - k, py + 14 + k, cx + k + 1, py + 15 + k, GILT)
    pieces = []
    for m1, m2 in ((0, 48), (48, 144), (144, 192)):
        p = Img(m2 - m1, h)
        for y in range(h):
            p.px[y * p.w:(y + 1) * p.w] = [list(q) for q in im.px[y * w + m1:y * w + m2]]
        pieces.append(p)
    return pieces


def make(out):
    assert map_night.HOURS == [20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430], \
        "night.zs AjarNight.FACES: the night lab's fourteen hours, then FACES_MORE"
    for k, v in enumerate(FACES_MORE):
        L = chr(65 + len(map_night.HOURS) + k)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    GN.FONT.setdefault("P", "110101110100100")                    # (the night lab's letters had no P)
    L = chr(65 + PLATE)
    out[f"sprites/AJNP{L}0.png"] = GN.plate(*PORTERS, False).png(grab=(30, 24))
    out[f"sprites/AJNQ{L}0.png"] = GN.plate(*PORTERS, True).png(grab=(30, 24))
    out["textures/AJ28HLV.png"] = lever(out, False).png()
    out["textures/AJ28HLVN.png"] = lever(out, True).png()
    out["animdefs.txt"] = out["animdefs.txt"] + b"switch AJ28HLV on pic AJ28HLVN tics 0\n"
    out["textures/AJ28HGA.png"] = gate().png()
    out["flats/AJ28HWK.png"] = wreck().png()
    out["textures/AJ28HTR.png"] = trestle(False).png()
    out["textures/AJ28HTN.png"] = trestle(True).png()
    for name, im in zip(("AJ28HP2", "AJ28HPL", "AJ28HP1"), portal(out)):
        out[f"textures/{name}.png"] = im.png()
    out["sprites/AJWSA0.png"] = GN.stand_front().png(grab=(64, 72))      # MAP22's stand (town.zs Map22Stand)
    out["sprites/AJWSB0.png"] = GN.stand_side().png(grab=(12, 72))
