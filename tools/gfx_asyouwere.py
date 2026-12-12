"""MAP30 "As You Were" (tools/map_asyouwere.py): the plates over the bus's doors at the stop, each saying where its
door goes (PLAN.md, "MAP30 "As You Were": the level as designed for its first version", the bus's line: "THE SAME
STOP / FORTY YEARS ON", "... FORTY YEARS BACK", "... TEN YEARS BACK", "... TEN YEARS ON").

  AJ30P<livery><k>   the piece over a door of the bus (its upper, 64 by 48 on the wall) with a plate screwed over the
                     place the route's plate had, drawn at twice the size (patch AJ30P<livery><k>H, textures.txt);
                     <livery> the bus's (B the old bus NOW and AFTER, E bus 10 THEN and BEFORE: their own piece over a
                     door with no number, AJ?N0, under it), <k> 1 FORTY YEARS ON, 2 FORTY YEARS BACK, 3 TEN YEARS
                     BACK, 4 TEN YEARS ON.
  AJ30M<D|N>         the town plan on the shelter's south wall beside the brass door (its piece x 2528..2688, 160 by
                     128, drawn at twice the size: patch AJ30M<D|N>H): an enamel plate screwed to the shelter's wall
                     (the wall's own picture round it, laid as that piece lays it: from its east end), north to the left:
                     the square with the stop (YOU ARE HERE), the High Street to the railway's viaduct, the arcade and
                     the back lane, THE PALACE and the MARKET HALL tinted, the houses hatched, lit from the top left; the
                     three lines' roundels 1, 2, 3 (BLUE, YELLOW, PINK, the route board's lamp colours) at the square's
                     pier, the picture house and the market. D by day (THEN, BEFORE: on AJJ1SS0, new), N by night (NOW,
                     AFTER: on AJQS, forty years old: faded, rust from its screws and chips).
  AJ30N              the route board's names, by its lamps on the shelter's east wall (y 608..656, 48 by 128, drawn at
                     twice the size: AJ30NH): the board's dark panel and on it a small plate, 1 THE STOP, 2 THE PALACE,
                     3 THE MARKET.
Every name begins AJ30P, AJ30M or AJ30N.
"""
import random

from gfx import Img, unpng, DIGITS, shade
from gfx_bus import blend, RUST

WORDS = {1: "FORTY YEARS ON", 2: "FORTY YEARS BACK", 3: "TEN YEARS BACK", 4: "TEN YEARS ON"}
PLATES = {"B": (1, 2), "E": (1, 3, 4)}      # which each bus carries (map_asyouwere.PLATE)
GLYPHS = dict(DIGITS, K=("10001", "10010", "11100", "10010", "10001"),
              W=("10001", "10001", "10101", "11011", "10001"))
ENAMEL, INK, RULE = (236, 232, 218), (26, 24, 26), (160, 34, 28)


def write(im, s, x, y, c):
    for n, ch in enumerate(s):
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.set(x + n * 6 + i, y + j, c)


def centred(im, s, y, c):
    write(im, s, (im.w - (len(s) * 6 - 1)) // 2, y, c)


def doubled(src):
    im = Img(src.w * 2, src.h * 2)
    for y in range(im.h):
        row = src.px[(y // 2) * src.w:(y // 2 + 1) * src.w]
        im.px[y * im.w:(y + 1) * im.w] = [list(row[x // 2]) for x in range(im.w)]
    return im


def plate(base, k, old):
    im = doubled(base)                                   # 128 by 96: the stripe at the top is 22 high at this size
    x1, y1, x2, y2 = 8, 30, 120, 88
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, shade(im.px[(y2 + 4) * im.w + 64][:3], 0.6))   # its shadow on the body
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, INK, 2)
    im.rect(x1 + 3, y1 + 3, x2 - 3, y1 + 4, (255, 255, 250))                              # the light on its edge
    for cx in (x1 + 5, x2 - 6):                                                           # its two screws
        im.rect(cx - 1, y1 + 5, cx + 1, y1 + 7, (120, 118, 112))
    centred(im, "THE SAME STOP", y1 + 11, INK)
    im.rect(x1 + 12, y1 + 25, x2 - 12, y1 + 27, RULE)
    centred(im, WORDS[k], y1 + 35, RULE if k in (2, 3) else INK)
    if old:                                              # the old bus's: forty years on it, the rust from its screws
        rnd = random.Random(3000 + k)
        for cx in (x1 + 5, x2 - 6):
            for j in range(1, 14):
                blend(im, cx, y1 + 7 + j, RUST, 0.5 - j * 0.03)
        for _ in range(60):
            blend(im, rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 2, y2 - 2), (150, 130, 96), 0.35)
    return im


# --- the town plan (map_asyouwere.PLAN_AT) ---------------------------------------------------------------------------
PLAN_W, PLAN_H = 160, 128                   # map units (the wall piece), drawn at twice the size
PAPER, HATCH_BG, HATCH = (230, 224, 204), (194, 168, 132), (168, 140, 106)
OPEN_GROUND, LANE_GROUND, GLAZED = (234, 230, 214), (214, 208, 192), (196, 214, 222)
PALACE, MARKET, RAIL = (150, 58, 58), (70, 116, 84), (66, 68, 84)
BAND, CREAM = (34, 50, 96), (236, 228, 204)
LINES = {1: (60, 110, 220), 2: (215, 170, 40), 3: (240, 120, 180)}     # BLUE, YELLOW, PINK: the route board's lamps
# the places, in the level's coordinates (x east, y north: map_asyouwere / map_secondfix_town)
STREETS = [(2048, -4096, 2400, 44), (2400, -2944, 2480, -2048)]
SQUARE = [(1664, 64, 2400, 656), (1664, 656, 2688, 920)]
LANES = [(1432, -2976, 1560, -800), (976, -3104, 1560, -2976), (976, -3600, 1104, -3104)]
ARCADE = (1560, -1600, 2048, -1472)
PALACE_AT, MARKET_AT = (1104, -3584, 2048, -3104), (2400, -3760, 3232, -3088)
SHELTER, BUS = (2400, 496, 2688, 656), (1776, 704, 2576, 848)
RAILWAY = (960, -4096, 3280, -3840)
STOP = (2384, 472)
ROUNDELS = {1: (1952, 80), 2: (1216, -3572), 3: (3216, -3424)}     # the frames a, b, c


def plan(base, old):
    """The plan on the wall piece's picture `base` (the shelter's wall, 64 by 128, tiled from its left: the piece's
    east end); `old`: forty years on."""
    W, H = PLAN_W * 2, PLAN_H * 2
    im = Img(W, H)
    for y in range(H):
        for x in range(W):
            im.px[y * W + x] = list(base.px[(y // 2) * base.w + (x // 2) % base.w])
    x1, y1, x2, y2 = 14, 38, 306, 218                   # the plate
    im.rect(x1 + 3, y1 + 3, x2 + 3, y2 + 3, shade(im.px[(y2 + 6) * W + 160][:3], 0.55))    # its shadow on the wall
    im.rect(x1, y1, x2, y2, PAPER)
    im.frame(x1, y1, x2, y2, INK, 2)
    im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 3, (255, 252, 240))                               # its lit top edge
    im.rect(x1 + 6, y1 + 6, x2 - 6, y1 + 20, BAND)                                         # the header
    write(im, "TOWN PLAN", x1 + 12, y1 + 11, CREAM)
    # north: an arrow to the left, N over it
    ax, ay = x2 - 44, y1 + 13
    im.rect(ax, ay, ax + 20, ay + 1, CREAM)
    for k in range(4):
        im.rect(ax + k, ay - k, ax + k + 1, ay + k + 1, CREAM)
    write(im, "N", ax + 23, y1 + 11, CREAM)
    # the map: north to the left, east up; 19 units to a pixel
    mx1, my1, mx2, my2 = x1 + 6, y1 + 24, x2 - 6, y2 - 6
    K = 19.0

    def P(x, y):
        return (int(mx1 + 4 + (920 - y) / K), int(my1 + 4 + (3280 - x) / K))

    def box(b, c):
        (u1, v1), (u2, v2) = P(b[0], b[3]), P(b[2], b[1])
        im.rect(max(mx1, min(u1, u2)), max(my1, min(v1, v2)), min(mx2, max(u1, u2)), min(my2, max(v1, v2)), c)

    kind = {}                                           # what each pixel of the map is: 0 houses, 1 open, 2 a building
    for v in range(my1, my2):
        for u in range(mx1, mx2):
            im.set(u, v, HATCH if (u + v) % 4 == 0 else HATCH_BG)
            kind[u, v] = 0

    def area(b, c, k):
        (u1, v1), (u2, v2) = P(b[0], b[3]), P(b[2], b[1])
        for v in range(max(my1, min(v1, v2)), min(my2, max(v1, v2))):
            for u in range(max(mx1, min(u1, u2)), min(mx2, max(u1, u2))):
                im.set(u, v, c)
                kind[u, v] = k

    for b in STREETS + SQUARE:
        area(b, OPEN_GROUND, 1)
    for b in LANES:
        area(b, LANE_GROUND, 1)
    area(ARCADE, GLAZED, 1)
    area(RAILWAY, RAIL, 2)
    u1, _ = P(0, RAILWAY[3])
    u2, _ = P(0, RAILWAY[1])
    _, rv1 = P(RAILWAY[2], 0)
    _, rv2 = P(RAILWAY[0], 0)
    for v in range(max(my1, rv1) + 1, min(my2, rv2), 3):                                  # the line's sleepers
        im.rect(u1 + 2, v, u2 - 2, v + 1, (150, 150, 160))
    area(PALACE_AT, PALACE, 2)
    area(MARKET_AT, MARKET, 2)
    area(SHELTER, (120, 110, 96), 2)
    area(BUS, (176, 60, 44), 2)
    # lit from the top left: what stands up (houses, buildings) is light on its top and left edges, and throws a
    # shadow onto the open ground on its bottom and right
    lit = []
    for (u, v), k in kind.items():
        if k != 1 and (kind.get((u, v - 1), k) == 1 or kind.get((u - 1, v), k) == 1):
            lit.append((u, v, k))
    for (u, v), k in list(kind.items()):
        if k != 1:
            continue
        for d in (1, 2):
            if kind.get((u, v - d), 1) != 1 or kind.get((u - d, v), 1) != 1 or kind.get((u - d, v - d), 1) != 1:
                p = im.px[v * W + u]
                im.set(u, v, shade(p[:3], 0.7 if d == 1 else 0.86))
                break
    for u, v, k in lit:
        p = im.px[v * W + u]
        im.set(u, v, (226, 204, 168) if k == 0 else tuple(min(255, int(c * 1.3) + 16) for c in p[:3]))
    im.frame(mx1 - 1, my1 - 1, mx2 + 1, my2 + 1, INK, 1)
    # the names
    write(im, "HIGH STREET", P(0, -1000)[0], P(2240, 0)[1] - 2, INK)
    pu = (P(0, PALACE_AT[3])[0] + P(0, PALACE_AT[1])[0]) // 2
    write(im, "THE PALACE", pu - 40, P(PALACE_AT[0], 0)[1] + 3, INK)
    mu = P(0, MARKET_AT[3])[0]
    write(im, "MARKET HALL", mu - 69, P(3000, 0)[1] - 2, INK)
    im.rect(mu - 4, P(3000, 0)[1] + 1, mu, P(3000, 0)[1] + 2, INK)
    au = P(0, -1536)[0]
    write(im, "ARCADE", au - 47, P(1800, 0)[1] - 2, INK)
    im.rect(au - 10, P(1800, 0)[1] + 1, au - 2, P(1800, 0)[1] + 2, INK)
    su, sv = P(*STOP)
    write(im, "YOU ARE HERE", su + 4, sv - 15, (160, 34, 28))
    for k in range(4, 9):
        im.set(su + k - 3, sv - k, (160, 34, 28))
    im.disc(su, sv, 4, CREAM)
    im.disc(su, sv, 3, (196, 30, 26))
    for n, (x, y) in ROUNDELS.items():
        u, v = P(x, y)
        im.disc(u + 1, v + 1, 6, shade(PAPER, 0.5))
        im.disc(u, v, 6, CREAM)
        im.disc(u, v, 5, LINES[n])
        write(im, str(n), u - 1, v - 2, INK if n == 2 else (255, 255, 250))
    for cx, cy in ((x1 + 5, y1 + 5), (x2 - 6, y1 + 5), (x1 + 5, y2 - 6), (x2 - 6, y2 - 6)):   # its screws
        im.rect(cx - 1, cy - 1, cx + 2, cy + 2, (120, 118, 112))
        im.set(cx, cy, (70, 68, 64))
    if old:                                             # forty years on: faded, chipped, rust from the screws
        rnd = random.Random(3030)
        for y in range(y1, y2):
            for x in range(x1, x2):
                p = im.px[y * W + x]
                g = sum(p[:3]) // 3
                im.px[y * W + x] = [int(c * 0.7 + g * 0.3 * 0.92) for c in p[:3]] + [255]
        for cx, cy in ((x1 + 5, y1 + 5), (x2 - 6, y1 + 5), (x1 + 5, y2 - 6), (x2 - 6, y2 - 6)):
            for j in range(1, 16):
                if cy + j < y2:
                    blend(im, cx, cy + 2 + j, RUST, 0.55 - j * 0.03)
        for _ in range(16):                             # chips: the iron under the enamel, a rust stain under each
            cx, cy = rnd.randrange(x1 + 3, x2 - 4), rnd.randrange(y1 + 3, y2 - 4)
            w, h = rnd.choice(((2, 2), (3, 2), (2, 3)))
            im.rect(cx, cy, cx + w, cy + h, (54, 46, 40))
            for j in range(1, 5):
                blend(im, cx + 1, cy + h + j, RUST, 0.45 - j * 0.08)
        for _ in range(500):
            blend(im, rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 2, y2 - 2), (150, 130, 96), 0.3)
    return im


def names():
    """The route board's names: its dark panel (as the lamps', gfx_bus), a small plate on it."""
    im = Img(96, 256, (30, 30, 36))
    im.frame(0, 0, 96, 256, (70, 66, 60), 2)
    x1, y1, x2, y2 = 6, 44, 90, 102
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (16, 16, 20))
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, INK, 1)
    for k, w in enumerate(("1 THE STOP", "2 THE PALACE", "3 THE MARKET")):
        write(im, w, x1 + 6, y1 + 7 + 17 * k, INK)
    return im


def make(out):
    entries = []
    for L, ks in PLATES.items():
        base = unpng(out[f"textures/AJ{L}N0.png"])
        for k in ks:
            im = plate(base, k, L == "B")
            out[f"patches/AJ30P{L}{k}H.png"] = im.png()
            entries.append(f'WallTexture "AJ30P{L}{k}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                           f'\tPatch "AJ30P{L}{k}H", 0, 0\n}}\n')
    for L, (wall, aged) in {"D": ("AJJ1SS0", False), "N": ("AJQS", True)}.items():
        im = plan(unpng(out[f"textures/{wall}.png"]), aged)
        out[f"patches/AJ30M{L}H.png"] = im.png()
        entries.append(f'WallTexture "AJ30M{L}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                       f'\tPatch "AJ30M{L}H", 0, 0\n}}\n')
    im = names()
    out["patches/AJ30NH.png"] = im.png()
    entries.append(f'WallTexture "AJ30N", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tPatch "AJ30NH", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP30's plates over the bus's doors (tools/gfx_asyouwere.py), twice the size\n"
                                 + "".join(entries)).encode()
