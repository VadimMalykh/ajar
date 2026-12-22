"""The pictures of the side frames' trace in the hotel (tools/sidetrace.py lays them; PLAN.md, "MAP02, MAP10, MAP30: the
side frames' trace").

  AJ2VF1    frame A's hole in the lobby's floor poured full: a cement screed, trowelled by hand, forty years walked on.
            128 by 320, laid at two pixels a unit (xscalefloor 2): the whole patch (56 by 145.6) is one picture, nothing
            of it comes twice. In textures/, not flats/: GZDoom takes a square flat of 128 for a 64 one of twice the
            sharpness by itself, and this one is not square.
  AJ2VW1    the gallery's back wall over the garden's doorway, 64 by 128 (z 208..336): the hotel's wall (AJ2M1) down to
            frame B's lintel (z 240), the frame's steel round what is left of its opening, walled up with painted brick
            over the doorway's stone head.
  AJ2VNW, AJ2VNF, AJ2VNC   room 106's niche (AJWOOD THEN), forty years on: its back and sides (the top 44 rows are seen),
            its sill under the dust, its top. AJ30QVN, AJ30QVS, AJ30QVT: the same eighty years on, for MAP30.
  AJ30QVF, AJ30QVW, AJ30QA   the two eighty years on, and the doorway's stone (AJARCH), for MAP30 (ruin30.H_NAMES).
"""
import math
import random

import gfx_oldhall as O
from gfx import Img, shade, trim_img, unpng

W, H = 128, 320                         # AJ2VF1's pixels, two a unit
USED = (112, 292)                       # ... of them seen: the patch
CEMENT = (172, 168, 158)
DIRT = (78, 70, 58)
PAINT = (238, 232, 214)                 # the brick's paint: a shade paler than the wall's cream (226, 216, 190)


def sweep(field, cx, cy, r, wide, a1, a2, f):
    """One sweep of the trowel over `field` (H rows of W shades, 0: the bare mix): a band `wide` of the circle r round
    (cx, cy) between the angles a1 and a2, pressed smooth, a little lighter towards its outer edge, where a low ridge of
    slurry is left. It wipes out what lay under it, so the last sweeps lie over the earlier ones as a trowel's do; it
    runs out softly at both ends."""
    for y in range(max(0, int(cy - r - 2)), min(H, int(cy + r + 3))):
        for x in range(max(0, int(cx - r - 2)), min(W, int(cx + r + 3))):
            d = math.hypot(x - cx, y - cy)
            if not r - wide <= d <= r + 1.2:
                continue
            t = ((math.atan2(y - cy, x - cx) - a1) % (2 * math.pi)) / (a2 - a1)
            if t > 1:
                continue
            u = (d - (r - wide)) / wide
            k = -0.085 if d > r else 0.075 if d > r - 1.2 else f * (u - 0.45) + 0.010 * math.sin(d * 2.1)
            soft = min(1, 4 * t, 4 * (1 - t)) * min(1, 4 * u)
            field[y][x] += (k - field[y][x]) * soft


def crack(im, pts, seed, dark=0.5, branch=()):
    """A hairline through the points `pts` (each stretch wandering a little), its far lip lit."""
    rnd = random.Random(seed)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = int(max(abs(bx - ax), abs(by - ay)))
        off = 0.0
        for i in range(n):
            off = max(-2.5, min(2.5, off + rnd.uniform(-0.8, 0.8))) * min(1, (n - i) / 6)
            t = i / n
            if abs(by - ay) > abs(bx - ax):
                x, y = round(ax + (bx - ax) * t + off), round(ay + (by - ay) * t)
            else:
                x, y = round(ax + (bx - ax) * t), round(ay + (by - ay) * t + off)
            if 0 <= x < im.w - 1 and 0 <= y < im.h - 1:
                O.put(im, x, y, shade(O.get(im, x, y), dark + 0.18 * rnd.random()))
                O.put(im, x + 1, y + 1, shade(O.get(im, x + 1, y + 1), 1.07))
    for more in branch:
        crack(im, more, seed + 1, dark + 0.12)


def screed():
    """Frame A's hole poured full."""
    im = Img(W, H)
    for y in range(H):
        for x in range(W):
            cloud = O.fbm(x, y, 7101, 0, 46, 3)             # the mix, drier and wetter
            fine = O.fbm(x, y, 7102, 0, 5, 2)
            c = shade(CEMENT, 0.86 + 0.2 * cloud + 0.07 * fine)
            O.put(im, x, y, O.mix(c, (150, 140, 120), 0.35 * max(0, O.fbm(x, y, 7103, 0, 60, 2) - 0.45)))
    # the trowel's sweeps, worked backwards from the far end to the near one, each row of them half over the last
    rnd = random.Random(7110)
    field = [[0.0] * W for _ in range(H)]
    y, row = -14, 0
    while y < USED[1] + 30:
        xs = [-6 + 38 * k + (19 if row % 2 else 0) for k in range(4)]
        for x in (xs if row % 2 else xs[::-1]):
            a = (-2.75 if row % 2 else -2.2) + rnd.uniform(-0.35, 0.35)
            sweep(field, x + rnd.uniform(-7, 7), y + 34 + rnd.uniform(-5, 5), rnd.uniform(30, 44), rnd.uniform(17, 25),
                  a, a + rnd.uniform(1.7, 2.3), rnd.uniform(0.06, 0.13))
        y += rnd.uniform(15, 21)
        row += 1
    for yy in range(H):
        for x in range(W):
            O.put(im, x, yy, shade(O.get(im, x, yy), 1 + field[yy][x]))
    # sand's grain, and here and there a pebble come up
    rnd = random.Random(7111)
    for yy in range(H):
        for x in range(W):
            O.put(im, x, yy, shade(O.get(im, x, yy), 0.965 + 0.07 * O.h32(x, yy, 7112)))
    for _ in range(46):
        x, yy = rnd.randrange(3, USED[0] - 3), rnd.randrange(3, USED[1] - 3)
        O.put(im, x, yy, shade(O.get(im, x, yy), 0.66))
        O.put(im, x + 1, yy + 1, shade(O.get(im, x + 1, yy + 1), 1.1))
    # forty years of feet: a paler, polished way along the middle; a tin's rust ring; something spilt and scrubbed
    for yy in range(H):
        for x in range(W):
            way = max(0, 1 - abs(x - 60 - 9 * math.sin(yy / 47)) / 34) * O.fbm(x, yy, 7120, 0, 30, 2)
            c = O.mix(O.get(im, x, yy), (208, 204, 192), 0.34 * way)
            sd = math.hypot((x - 80) / 1.25, yy - 96) + 7 * (O.fbm(x, yy, 7121, 0, 14, 2) - 0.5)
            if sd < 19:
                c = O.mix(c, (106, 92, 72), 0.30 * min(1, (19 - sd) / 5) + (0.12 if sd > 16.5 else 0))
            ring = math.hypot(x - 33, yy - 214)
            if 9.2 < ring < 12 and O.fbm(x, yy, 7122, 0, 7, 2) > 0.36:
                c = O.mix(c, (128, 82, 50), 0.42)
            elif ring <= 9.2:
                c = O.mix(c, (150, 128, 100), 0.10)
            edge = min(x, yy, USED[0] - 1 - x, USED[1] - 1 - yy)    # dirt along the steel, where no foot rubs it out
            reach = 2 + 7 * O.fbm(x, yy, 7123, 0, 16, 2)
            if edge < reach:
                c = O.mix(c, DIRT, 0.46 * (1 - max(0, edge) / reach))
            O.put(im, x, yy, c)
    crack(im, [(111, 164), (88, 171), (64, 160), (41, 172), (24, 188), (0, 192)], 7130,
          branch=([(41, 172), (36, 199), (46, 226), (43, 246)],))
    # the south-east corner: a flake of the skin gone, the coarse bed under it
    for yy in range(262, USED[1]):
        for x in range(82, USED[0]):
            d = (USED[0] - x) + (USED[1] - yy) + 13 * (O.fbm(x, yy, 7140, 0, 9, 3) - 0.5)
            if d < 20:
                O.put(im, x, yy, shade((134, 124, 108), 0.7 + 0.45 * O.h32(x // 2, yy // 2, 7141)))
            elif d < 22:
                O.put(im, x, yy, shade(O.get(im, x, yy), 0.62))
    return im


def over_door(wall):
    """The wall over the doorway: `wall` AJ2M1's picture (224 high from the gallery's floor; its columns from 32, as
    x 96 is), the frame's opening from row 96 (z 240) down."""
    im = O.crop(wall, 32, 64)
    im.px, im.h = im.px[:64 * 128], 128
    steel = trim_img()
    # painted brick: courses 7 high, bedded on the doorway's stone head (its last 7 rows)
    for y in range(100, 128):
        for x in range(4, 60):
            if y >= 121:                                    # the head: one stone from jamb to jamb
                c = shade((214, 208, 196), 0.95 + 0.07 * O.h32(x, y, 7201))
                c = shade(c, 0.6) if y == 121 else shade(c, 1.08) if y == 122 else c
            else:
                row, v = (y - 100) // 7, (y - 100) % 7
                off = 7 if row % 2 else 0
                col, u = (x - 4 + off) // 14, (x - 4 + off) % 14
                if v == 6 or u == 13:
                    c = shade((196, 188, 168), 0.92 + 0.1 * O.h32(x, y, 7202))
                else:
                    c = shade(PAINT, 0.955 + 0.05 * O.h32(col, row, 7203) + 0.03 * O.h32(x, y, 7204))
                    c = shade(c, 1.04) if v == 0 else shade(c, 0.94) if v == 5 or u == 12 else c
            O.put(im, x, y, c)
    for y in range(100, 128):                               # the dark joint between the steel and the masonry
        for x in (4, 59):
            O.put(im, x, y, (58, 52, 46))
    for x in range(4, 60):
        O.put(im, x, 100, (50, 45, 40))
        O.put(im, x, 101, shade(O.get(im, x, 101), 0.82))   # (the lintel's shadow)
    for y in range(96, 128):                                # the steel: the jambs 4 wide, the lintel 4 high
        for x in range(64):
            if y < 100 or x < 4 or x >= 60:
                c = O.get(steel, x, y % 64) if x < 4 or x >= 60 else O.mix(O.get(steel, x, 8), O.get(steel, y % 64, x), 0.4)
                if y == 96 or (x == 0 and y > 96):
                    c = shade(c, 1.35)
                elif y == 99 and 4 <= x < 60 or x == 63 or (x == 3 and y >= 100):
                    c = shade(c, 0.72)
                if O.fbm(x, y, 7210, 0, 6, 2) > 0.66:       # rust begun
                    c = O.mix(c, (122, 74, 44), 0.45)
                O.put(im, x, y, c)
    for x in range(64):                                     # the paper cut round the steel: its edge in shadow
        O.put(im, x, 95, shade(O.get(im, x, 95), 0.7))
    return im


NICHE_H = 44                            # the niche's height: AJ2VNW's rows that are seen


def niche(wood, part):
    """Room 106's niche: `wood` AJWOOD's picture, its varnish gone dull and dark in the grain; `part` "wall" (dust lodged
    along the foot, a stain run down from the top), "sill" (dust all over it, the boards
    showing through), "top" (the bare wood). The noise wraps at 64: the flats are laid by the world."""
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            c = O.get(wood, x, y)
            if part != "wall" and y < 2:
                c = O.get(wood, x, y + 2)                   # (AJWOOD's dark top edge: it would cross the sill)
            g = sum(c) / 3
            c = O.mix(c, (g * 1.02, g * 0.98, g * 0.92), 0.5)
            c = shade(c, 0.70 + 0.26 * O.fbm(x, y, 7501, 64, 22, 3, 64))
            grain = O.fbm(x * 4 % 256, y, 7502, 256, 9, 2, 64)      # fine streaks along the boards
            c = shade(c, 0.93 + 0.14 * grain)
            if part == "wall":
                run = O.fbm(x, 0, 7503, 64, 7, 2)           # damp from above, longer in some places than in others
                if y < 34 * max(0, run - 0.45) / 0.55 + 3:
                    c = O.mix(c, (58, 44, 34), 0.35)
                up = (NICHE_H - 1 - y) - 5 * O.fbm(x, 0, 7504, 64, 9, 2)
                if up < 3:
                    c = O.mix(c, (164, 154, 138), 0.55 * min(1, (3 - up) / 4))
            elif part == "sill":
                c = O.mix(c, (164, 154, 138), 0.34 + 0.42 * O.fbm(x, y, 7505, 64, 18, 3, 64))
                c = shade(c, 0.97 + 0.06 * O.h32(x, y, 7506))
            O.put(im, x, y, c)
    return im


def make(out, wall):
    """gfx_hotel.make's: `wall` the gallery's wall (AJ2M1's Img)."""
    out["textures/AJ2VF1.png"] = screed().png()
    out["textures/AJ2VW1.png"] = over_door(wall).png()
    wood = unpng(out["textures/AJWOOD.png"])
    out["textures/AJ2VNW.png"] = niche(wood, "wall").png()
    out["flats/AJ2VNF.png"] = niche(wood, "sill").png()
    out["flats/AJ2VNC.png"] = niche(wood, "top").png()


# --- eighty years on (MAP30) -------------------------------------------------------------------------------------------
def aged_screed(im):
    """The screed as MAP30's floor (gfx_places30.aged_flat's way: dulled, dusty, stained, darker), its cracks open."""
    for y in range(H):
        for x in range(W):
            c = O.get(im, x, y)
            g = sum(c) / 3
            c = O.mix(O.mix(c, (g, g, g), 0.3), O.DUST, 0.14)
            c = O.mix(c, (74, 64, 50), 0.9 * max(0, O.fbm(x, y, 7301, 0, 50, 3) - 0.42))
            O.put(im, x, y, shade(c, 0.85 * (0.84 + 0.24 * O.fbm(x, y, 7302, 0, 16, 2))))
    line = [(111, 164), (88, 171), (64, 160), (41, 172), (24, 188), (0, 192)]
    crack(im, line, 7130, dark=0.3)
    crack(im, [(x, y + 1) for x, y in line], 7130, dark=0.45, branch=([(41, 172), (36, 199), (46, 226), (43, 291)],))
    crack(im, [(64, 160), (71, 122), (58, 84), (66, 40), (52, 0)], 7310, dark=0.35,
          branch=([(58, 84), (30, 70), (0, 74)], [(66, 40), (92, 28), (111, 30)]))
    # a piece between the cracks sunk and broken up to its bed
    hole = O.Patch(80, 146, 17, 12, 7320, W)
    for y in range(125, 168):
        for x in range(55, 106):
            d = hole.sd(x, y)
            if d < 0:
                O.put(im, x, y, shade((96, 88, 76), 0.55 + 0.5 * O.fbm(x, y, 7321, 0, 5, 2) + (0.0 if d < -2 else -0.2)))
            elif d < 1.4:
                O.put(im, x, y, shade(O.get(im, x, y), 1.18))
    return im


def aged_over(pic, aged_wall):
    """AJ30QVW: `pic` (AJ2VW1) with the aged wall (AJ30QM's columns from 96, as ruin30's hook lays it) above the lintel;
    the steel and the brick dull and dusty, the paint flaked off the brick in places, one brick out."""
    im = O.crop(aged_wall, 96, 64)
    im.px, im.h = im.px[:64 * 128], 128
    for y in range(95, 128):
        for x in range(64):
            c = O.get(pic, x, y)
            g = sum(c) / 3
            c = O.mix(O.mix(c, (g, g, g), 0.25), O.DUST, 0.16)
            steel = y < 100 or x < 4 or x >= 60
            if steel and O.fbm(x, y, 7401, 0, 7, 2) > 0.5:
                c = O.mix(c, (112, 66, 40), 0.55)
            if not steel and 102 <= y < 121:
                row, off = (y - 100) // 7, 7 if ((y - 100) // 7) % 2 else 0
                col, u, v = (x - 4 + off) // 14, (x - 4 + off) % 14, (y - 100) % 7
                if (row, col) == (1, 3) and u != 13 and v != 6:
                    c = shade((46, 38, 32), 0.6 + 0.5 * v / 6)
                elif O.fbm(x, y, 7402, 0, 11, 3) > 0.56 and u != 13 and v != 6:
                    c = shade(O.mix(O.BRICK, O.DUST, 0.3), 0.85 + 0.2 * O.h32(x, y, 7403))
                if x in (22, 23, 47) and y > 101:           # rust and damp run down from the lintel
                    c = O.mix(c, (96, 70, 48), 0.35)
            O.put(im, x, y, shade(c, 0.78 + 0.16 * O.fbm(x, y, 7404, 0, 12, 2)))
    return im


def aged_niche(im, part):
    """The niche's pictures (niche()) another forty years on: the wood grey and dark, damp in it, a board split, the dust
    thicker. (Not AJ30TW, the ruin's furniture: its gone boards with joists behind them make no sense in a hole 40
    wide.)"""
    for y in range(64):
        for x in range(64):
            c = O.get(im, x, y)
            g = sum(c) / 3
            c = O.mix(O.mix(c, (g, g, g), 0.35), O.DUST, 0.30 if part == "sill" else 0.12)
            c = O.mix(c, (52, 46, 38), 1.1 * max(0, O.fbm(x, y, 7601, 64, 26, 3, 64) - 0.45))
            O.put(im, x, y, shade(c, 0.80 + 0.18 * O.fbm(x, y, 7602, 64, 9, 2, 64)))
    if part == "wall":                                      # a board split
        crack(im, [(17, 3), (19, 20), (16, 43)], 7603, dark=0.32)
    elif part == "top":
        crack(im, [(40, 0), (43, 30), (41, 63)], 7605, dark=0.35)
    return im


def make_after(out, aged_wall, stone):
    """gfx_places30.make's: `aged_wall` AJ30QM's Img, `stone` the doorway's stone aged (an Img)."""
    out["textures/AJ30QVF.png"] = aged_screed(unpng(out["textures/AJ2VF1.png"])).png()
    out["textures/AJ30QVW.png"] = aged_over(unpng(out["textures/AJ2VW1.png"]), aged_wall).png()
    out["flats/AJ30QA.png"] = stone.png()
    out["textures/AJ30QVN.png"] = aged_niche(unpng(out["textures/AJ2VNW.png"]), "wall").png()
    out["flats/AJ30QVS.png"] = aged_niche(unpng(out["flats/AJ2VNF.png"]), "sill").png()
    out["flats/AJ30QVT.png"] = aged_niche(unpng(out["flats/AJ2VNC.png"]), "top").png()
