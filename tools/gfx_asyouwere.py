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
                     numbers 1, 2, 3 on small tags at the square's pier, the picture house and the market, and a key: 1
                     THE STOP, 2 THE PALACE, 3 THE MARKET. D by day (THEN, BEFORE: on AJJ1SS0, new), N by night (NOW,
                     AFTER: on AJQS, forty years old: faded, rust from its screws and chips).
  AJR<R|S|T><c>      the lamp of frame a, b, c beside its number on the plan by day, AJR<V|W|Y><c> by night (task
                     map30-route-board, 2026-12-28; until then three lamps of the route board): the plan with that
                     lamp on it, a steel rim and a lens, of which the map shows a strip 11 wide round the lamp
                     (PLAN_STRIPS), <c> as the route board's lamps' (gfx_bus: 0 dark, a door's colour, 7, 8, 9, C). The name is AJR, a character and the
                     colour, so AjarHandler.BoardTick lights them as any board's. Lit: brightmaps/ajrpl<1|2|3>.png.
THEN as MAP29 leaves it (task map30-then29, 2026-12-16; tools/map_asyouwere.py):
  AJ30BPN            frame b's brass plate NOW (MAP29's AJ29B4P, gfx_fitter.bay_on for YELLOW, forty years on: the brass
                     tarnished and dull, verdigris at its edges and screws, the little door's paint faded, a stain run
                     down from its foot) on cinema look 3's auditorium wall (AJYG3), the strip of it the plate stands on
                     (its columns 48..79, as MAP29's on AJYG1); AJ30BPA the same eighty years on, its paint flaking, on
                     AFTER's wall (AJ30AYG, gfx_after30), made by plate_after() from gfx_after30.make.
  AJ30DRN            the exchange's door NOW (MAP09's shut door AJHDOR, which MAP29's call office has) forty years on.
  sprite AJJSL0      the stop's post THEN (look 1's, gfx_look22_1.s_stand) at THEN_HOUR, half past three.
  sprite AJ3ZA0      the market hall's clock THEN (MAP29's face, gfx_secondfix.market_face) at half past three; AJ3ZB0 BEFORE's, 11.40.
The secrets (task map30-secrets, 2026-12-19; tools/map_asyouwere.py, the cold store):
  sprite AJ3VA0      the cold store's plate over its door on the market hall's side, COLD STORE / KEEP THIS DOOR SHUT,
                     drawn as the market's hours boards (gfx_secondfix.market_board: its stone, its moulded edge, its
                     brown letters) at twice its size (map30.zs Map30ColdPlate, scale 0.5: 186 by 52 on the wall);
                     AJ3VB0 the same forty years on (NOW): dulled, grimed, its letters faded.
  AJ30CIN, AJ30CEN   the cold store inside NOW (MAP29's white tiles AJ29CI, the steel door's inside AJ29CE) forty years
                     on, shut up and dark: grimed, damp run down the tiles, the steel rusted.
Every name begins AJ30P, AJ30M, AJ30N, AJ30B, AJ30C or AJ30D but the sprites and the plan's lamps.
"""
import math
import random

from gfx import Img, unpng, DIGITS, shade, digit, DOOR_COLOURS, PAIR_COLOURS
from gfx_bus import blend, mix, RUST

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


def write_big(im, s, x, y, c, sx, sy):
    """s in the module's letters (GLYPHS), each pixel of a glyph sx by sy: whole multiples, no blur."""
    for n, ch in enumerate(s):
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(x + n * 6 * sx + i * sx, y + j * sy, x + n * 6 * sx + (i + 1) * sx, y + (j + 1) * sy, c)


def centred_big(im, s, y, c, sx, sy, x1=0, x2=None):
    x2 = im.w if x2 is None else x2
    write_big(im, s, x1 + (x2 - x1 - (len(s) * 6 - 1) * sx) // 2, y, c, sx, sy)


# The plates (task map30-street, 2026-12-19: "the plates over the bus's doors read across the square"): until then 64
# by 48 on the piece over the door, the letters 2.5 high. Now an enamel plate 108 by 42 centred over its door, across
# the bay: over the door's piece (AJ30P<livery><k>, 64 by 48) and 22 over each panel beside it (the panel's picture
# with the plate's end on it: AJ30K<livery><piece><time>, 64 by 144), so that two doors' plates keep 20 of the panel
# between them. Drawn at twice the size: THE SAME STOP at 5 high (the glyphs' pixels 2 by 2), the rule, and the words
# on two lines (WORDS2) at 10 high (pixels 3 wide and 4 high: the letters 7.5 wide, 9 apart, so that FORTY YEARS takes
# 97 of the plate's 108).
WORDS2 = {1: ("FORTY YEARS", "ON"), 2: ("FORTY YEARS", "BACK"), 3: ("TEN YEARS", "BACK"), 4: ("TEN YEARS", "ON")}
SIDE = 48                                   # the plate's strip beyond the door's piece on either side (twice size)
# the doors' panels: door n is the bus's face's piece 2 + 2n (ajarmap.bus: slot n + 1), its panels the pieces either
# side, their pictures AJ?US<v> (v by ajarmap.bus's rule, first=1, face south); map_asyouwere.PLATE and BUS name the
# plates each time's bus carries (checked there against PLATES_AT)
PANEL_V = {p: (p * 3 + 1) % 5 for p in (3, 5, 7, 9)}
PLATES_AT = {"N": ("B", ((1, 1), (2, 2))), "A": ("B", ((1, 2),)), "T": ("E", ((2, 1), (3, 3))), "B": ("E", ((3, 4),))}
# the panels that carry a word plate's end and stand at the right of a door place out of use, whose route plate is there
# (task map30-bus-places, 2026-12-23; map_asyouwere.shut_place): THEN door 3's, BEFORE door 4's. The panel is then drawn
# from MAP28's piece with that door's route plate (gfx_return_dressb, patch AJ28BP<n>H: the same panel at the same size)
ROUTE_AT = {("T", 5): 3, ("B", 7): 4}


def panel_name(L, p):
    v = PANEL_V[p]
    return f"textures/AJ{L}US{v or ''}.png"


def plate_strip(out, L, n, k, old):
    """The plate over door n of livery L saying WORDS2[k], on its bay: 224 by 96 (twice the size): the left panel's
    last 24 columns, the door's piece (AJ?N0), the right panel's first 24, their top 48 rows."""
    p = 2 + 2 * n
    left, mid, right = (unpng(out[panel_name(L, p - 1)]), unpng(out[f"textures/AJ{L}N0.png"]),
                        unpng(out[panel_name(L, p + 1)]))
    base = Img(112, 48)
    for y in range(48):
        for x in range(112):
            src, sx = (left, 40 + x) if x < 24 else (mid, x - 24) if x < 88 else (right, x - 88)
            base.px[y * 112 + x] = list(src.px[y * src.w + sx])
    im = doubled(base)
    x1, y1, x2, y2 = 4, 4, 220, 88
    for x in range(x1 + 3, x2 + 3):                                                       # its shadow on the body
        for y in range(y1 + 3, y2 + 3):
            if not (x < x2 and y < y2):
                q = im.px[y * im.w + x] if y < im.h and x < im.w else None
                if q:
                    im.px[y * im.w + x] = list(shade(q[:3], 0.6)) + [255]
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, INK, 3)
    im.rect(x1 + 4, y1 + 4, x2 - 4, y1 + 5, (255, 255, 250))                              # the light on its edge
    for cx in (x1 + 8, x2 - 9):                                                           # its two screws
        im.rect(cx - 2, y1 + 7, cx + 2, y1 + 11, (120, 118, 112))
        im.rect(cx - 2, y1 + 8, cx + 2, y1 + 9, (80, 78, 74))
    centred_big(im, "THE SAME STOP", y1 + 7, INK, 2, 2)
    im.rect(x1 + 20, y1 + 21, x2 - 20, y1 + 24, RULE)
    ink = RULE if k in (2, 3) else INK
    a, b = WORDS2[k]
    centred_big(im, a, y1 + 31, ink, 3, 4)
    centred_big(im, b, y1 + 59, ink, 3, 4)
    if old:                                              # the old bus's: forty years on it, the rust from its screws
        rnd = random.Random(3000 + k)
        for cx in (x1 + 8, x2 - 9):
            for j in range(1, 22):
                for dx in (-1, 0, 1):
                    blend(im, cx + dx, y1 + 11 + j, RUST, 0.5 - j * 0.02 - abs(dx) * 0.15)
        for _ in range(240):
            blend(im, rnd.randrange(x1 + 3, x2 - 3), rnd.randrange(y1 + 3, y2 - 3), (150, 130, 96), 0.35)
    return im


def crop(im, x1, x2):
    out = Img(x2 - x1, im.h)
    for y in range(im.h):
        out.px[y * out.w:(y + 1) * out.w] = [list(c) for c in im.px[y * im.w + x1:y * im.w + x2]]
    return out


def plates(out, entries):
    """The plates' pieces: AJ30P<L><k> over the doors, AJ30K<L><piece><time> the panels beside them."""
    def tex(name, im, patch=None):                      # (a patch's name is 8 at most: AJ30K<L><piece><time>'s
        patch = patch or f"{name}H"                      # is AJ0K<L><piece><time>)
        out[f"patches/{patch}.png"] = im.png()
        entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                       f'\tPatch "{patch}", 0, 0\n}}\n')
    done = set()
    for T, (L, doors) in PLATES_AT.items():
        panels = {}
        for n, k in doors:
            strip = plate_strip(out, L, n, k, L == "B")
            if (L, k) not in done:
                done.add((L, k))
                tex(f"AJ30P{L}{k}", crop(strip, SIDE, SIDE + 128))
            p = 2 + 2 * n
            for q, cols, at in ((p - 1, (0, SIDE), 128 - SIDE), (p + 1, (SIDE + 128, 2 * SIDE + 128), 0)):
                if q not in panels:
                    route = ROUTE_AT.get((T, q))
                    panels[q] = unpng(out[f"patches/AJ28BP{route}H.png"]) if route else \
                        doubled(unpng(out[panel_name(L, q)]))
                piece = crop(strip, *cols)
                for y in range(piece.h):
                    panels[q].px[y * 128 + at:y * 128 + at + SIDE] = piece.px[y * SIDE:(y + 1) * SIDE]
        for q, im in sorted(panels.items()):
            tex(f"AJ30K{L}{q}{T}", im, f"AJ0K{L}{q}{T}")
    assert done == {(L, k) for L, ks in PLATES.items() for k in ks}, done


# --- the town plan (map_asyouwere.PLAN_AT) ---------------------------------------------------------------------------
PLAN_W, PLAN_H = 160, 128                   # map units (the wall piece), drawn at twice the size
PAPER, HATCH_BG, HATCH = (230, 224, 204), (194, 168, 132), (168, 140, 106)
OPEN_GROUND, LANE_GROUND, GLAZED = (234, 230, 214), (214, 208, 192), (196, 214, 222)
PALACE, MARKET, RAIL = (150, 58, 58), (70, 116, 84), (66, 68, 84)
BAND, CREAM = (34, 50, 96), (236, 228, 204)
# the places, in the level's coordinates (x east, y north: map_asyouwere / map_secondfix_town)
STREETS = [(2048, -4096, 2400, 44), (2400, -2944, 2480, -2048)]
SQUARE = [(1664, 64, 2400, 656), (1664, 656, 2688, 920)]
LANES = [(1432, -2976, 1560, -800), (976, -3104, 1560, -2976), (976, -3600, 1104, -3104)]
ARCADE = (1560, -1776, 2048, -1648)
PALACE_AT, MARKET_AT = (1104, -3584, 2048, -3104), (2400, -3760, 3232, -3088)
SHELTER, BUS = (2400, 496, 2688, 656), (1776, 704, 2576, 848)
RAILWAY = (960, -4096, 3280, -3840)
STOP = (2384, 472)
# The lamps of frames a, b and c (1952, 80), (1216, -3572), (3216, -3424): each on a strip of the plan of its own (a
# strip is a piece of the wall, its picture swapped as the lamp is lit), 11 wide from the plan's left end (its east):
# PLAN_STRIPS. By the coordinates lamps 2 and 3 stood 8 pixels apart, one over the other: 2 stands 6 to the right and 3 as much to
# the left, 115 to 130 in the town. PLAN_LAMPS: the lens's middle in the picture; PLAN_TAGS: its number's tag beside it
PLAN_LAMPS = {1: (67, 135), 2: (267, 171), 3: (245, 74)}
PLAN_TAGS = {1: (44, 128), 2: (243, 164), 3: (258, 67)}
LAMP_HALF = 11                              # half a strip's width in the picture
PLAN_STRIPS = {n: ((u - LAMP_HALF) // 2, (u + LAMP_HALF) // 2) for n, (u, v) in PLAN_LAMPS.items()}
PLAN_KEY = ("1 THE STOP", "2 THE PALACE", "3 THE MARKET")
KEY_AT = (24, 165, 178, 210)
PLAN_LAMP_NAMES = {"D": "RST", "N": "VWY"}  # the lamps' names AJR<name><c>, by the plan's look (D, H, K, L, P, X are the
                                            # dispatcher's board's: gfx_dispatch; AJRUG is a rug)


def tag(im, x1, y1, x2, y2):
    """A small enamel plate on the plan, its shadow under it."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, shade(HATCH_BG, 0.55))
    im.rect(x1, y1, x2, y2, INK)
    im.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, ENAMEL)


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
    au = P(0, -1712)[0]
    write(im, "ARCADE", au - 47, P(1800, 0)[1] - 2, INK)
    im.rect(au - 10, P(1800, 0)[1] + 1, au - 2, P(1800, 0)[1] + 2, INK)
    su, sv = P(*STOP)
    write(im, "YOU ARE HERE", su + 4, sv - 15, (160, 34, 28))
    for k in range(4, 9):
        im.set(su + k - 3, sv - k, (160, 34, 28))
    im.disc(su, sv, 4, CREAM)
    im.disc(su, sv, 3, (196, 30, 26))
    for n, (u, v) in PLAN_TAGS.items():                 # the numbers beside the lamps (plan_lamp), and the key
        tag(im, u, v, u + 10, v + 14)
        digit(im, str(n), u + 2, v + 2, INK, 2)
    tag(im, *KEY_AT)
    for k, w in enumerate(PLAN_KEY):
        write_big(im, w, KEY_AT[0] + 6, KEY_AT[1] + 5 + 13 * k, INK, 2, 2)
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


# a lamp on the plan: a lens in a steel rim standing on the plate, lit from the top left as the plan is
LENS_R, RIM_R, HALO_R = 6.2, 8.4, 11.0
LAMP_COLOURS = {**DOOR_COLOURS, **PAIR_COLOURS, 7: (232, 224, 200), "C": (236, 228, 204)}     # gfx_bus's


def plan_lamp(im, n, c, old):
    """The square of the plan `im` round lamp n, 22 by 22, with the lamp on it: c 0 dark, else its colour."""
    u, v = PLAN_LAMPS[n]
    N, SS = 2 * LAMP_HALF, 4
    out = Img(N, N)
    steel = (116, 104, 88) if old else (150, 150, 152)
    col = LAMP_COLOURS.get(c)
    for y in range(N):
        for x in range(N):
            under = im.px[(v - LAMP_HALF + y) * im.w + u - LAMP_HALF + x][:3]
            total = [0, 0, 0]
            for k in range(SS * SS):
                dx, dy = x + (k % SS + 0.5) / SS - LAMP_HALF, y + (k // SS + 0.5) / SS - LAMP_HALF
                r = math.hypot(dx, dy)
                slope = -(dx + dy) / (1.4143 * r) if r else 0       # 1 towards the light, -1 away from it
                if r >= RIM_R:                                      # the plate: the lamp's shadow, or its glow
                    p = shade(under, 0.5) if math.hypot(dx - 1.6, dy - 1.6) < RIM_R else under
                    if col and r < HALO_R:
                        p = mix(p, col, 0.6 * (HALO_R - r) / (HALO_R - RIM_R))
                elif r >= RIM_R - 0.7 or LENS_R <= r < LENS_R + 0.5:
                    p = shade(steel, 0.36)                          # the rim's outer edge, and its seat round the lens
                elif r >= LENS_R:
                    p = shade(steel, 1.05 + 0.5 * slope)
                    if col:
                        p = mix(p, col, 0.3)
                elif col:                                           # lit: hot in the middle, its colour at the edge
                    p = mix(mix(col, (255, 255, 250), 0.62), col, min(1, r / 4.2))
                    p = shade(p, 1 - 0.22 * max(0, r - 4.2) / (LENS_R - 4.2))
                else:                                               # dark: glass, a little light through at its foot
                    p = mix((34, 35, 42), (74, 76, 86), max(0, -slope) * (r / LENS_R) ** 2)
                if r < LENS_R:                                      # the sky on the dome
                    g = math.hypot((dx + 2.3) / 1.5, dy + 2.7)
                    if g < 1.1:
                        p = mix(p, (255, 255, 250) if col else (150, 154, 164), 0.75 * (1.1 - g) / 1.1)
                for i in range(3):
                    total[i] += p[i]
            out.set(x, y, tuple(min(255, int(t / (SS * SS))) for t in total))
    if c == "C":                                                    # the clocked door: a dial's two hands
        out.rect(10, 6, 12, 12, (30, 30, 46))
        out.rect(10, 10, 15, 12, (30, 30, 46))
    return out


def lamp_glow(n):
    """Lit lamp n's brightmap, the plan's size: the lens white, its light on the rim and on the plate falling off."""
    im = Img(PLAN_W * 2, PLAN_H * 2, (0, 0, 0))
    u, v = PLAN_LAMPS[n]
    for y in range(-LAMP_HALF, LAMP_HALF):
        for x in range(-LAMP_HALF, LAMP_HALF):
            r = math.hypot(x + 0.5, y + 0.5)
            g = 255 if r < LENS_R else round(150 * max(0, HALO_R - r) / (HALO_R - LENS_R))
            im.set(u + x, v + y, (g, g, g))
    return im


def plan_lamps(out, entries, L, im, old):
    """The plan with one lamp on it, AJR<name><c> for each lamp and colour: the plan's picture under the lamp's own. (Of
    the whole plan, not of the strip shown alone: a picture as narrow as its wall is blurred round into its other edge
    by the renderer's filter, a seam at each side.)"""
    glow = []
    for n, name in zip(PLAN_LAMPS, PLAN_LAMP_NAMES[L]):
        u, v = PLAN_LAMPS[n]
        for c in (0, *LAMP_COLOURS):
            tex, patch = f"AJR{name}{c}", f"AJ30L{name}{c}"
            assert f"textures/{tex}.png" not in out, f"{tex} is another board's lamp"
            out[f"patches/{patch}.png"] = plan_lamp(im, n, c, old).png()
            entries.append(f'WallTexture "{tex}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tWorldPanning\n'
                           f'\tPatch "AJ30M{L}H", 0, 0\n\tPatch "{patch}", {u - LAMP_HALF}, {v - LAMP_HALF}\n}}\n')
            if c:
                glow.append(f'brightmap texture "{tex}"\n{{\n\tmap "brightmaps/ajrpl{n}.png"\n}}\n')
        out[f"brightmaps/ajrpl{n}.png"] = lamp_glow(n).png()
    out["gldefs.txt"] = out.get("gldefs.txt", b"") + "".join(glow).encode()


# --- THEN as MAP29 leaves it (task map30-then29) ---------------------------------------------------------------------
THEN_HOUR = (15, 30)                    # map_asyouwere.THEN_HOUR
PLATE_ROWS = (288 - 64, 288 - 8)        # the plate's rows on the auditorium's wall (288, laid from the floor: 8..64 over it)
PLATE_COL = 48                          # the wall's column at the plate's west end (x 1136: world-aligned, 64 wide)
PLATE_COL_AFTER = 112                   # ... on AFTER's wall (AJ30AYG, 256 wide: after30's laying by place)
YELLOW_PAINT = (215, 170, 40)           # gfx.DOOR_COLOURS[4]


def strip_of(wall, col):
    """A strip 32 wide of a wall picture from its column `col` on (wrapping round)."""
    im = Img(32, wall.h)
    im.px = [list(wall.px[y * wall.w + (col + x) % wall.w]) for y in range(wall.h) for x in range(32)]
    return im


def aged_plate(im, years, seed):
    """MAP29's bay plate fitted for YELLOW (gfx_fitter.bay_on: brass, four screws, a little yellow door with two panels
    and a knob) drawn on the strip `im` between PLATE_ROWS, `years` on: the brass tarnished brown and dull in soft
    blotches, its raised rim rubbed brighter, verdigris gathered at the screws and the lower corners where wet stood,
    the screws' heads dark; the little door's paint faded towards the wood (eighty years: worn through in patches at the
    panels' edges and the knob, where hands went), grime in the panels' corners; a stain run down the wall from the two
    lower screws. Still the yellow door's plate at a glance."""
    import gfx_fitter as GF
    from gfx_after30 import Field
    top, bot = PLATE_ROWS
    k = min(1.0, years / 80)
    r = random.Random(seed)
    tarn = Field(32, im.h, seed, 10, 2, 2)                          # soft blotches over the brass and the paint
    brass = mix(GF.BRASS, (118, 96, 56), 0.36 + 0.3 * k)
    verd = (92, 134, 108)
    run = int(6 + 10 * k)
    for x0 in (5, 25):                                              # the stains from the lower screws, on the wall
        for y in range(bot - 2, bot + run):
            f = (0.3 + 0.2 * k) * (1 - max(0, y - bot) / (run + 1))
            blend(im, x0, y, (86, 62, 38), f)
            blend(im, x0 + 1, y, (86, 62, 38), f * 0.45)
    im.rect(3, top + 1, 30, bot + 1, shade(brass, 0.45))           # its shadow on the wall
    im.rect(2, top, 29, bot, brass)
    im.frame(2, top, 29, bot, shade(brass, 0.72), 2)
    im.rect(2, top, 29, top + 1, mix(shade(brass, 1.2), (212, 186, 124), 0.35))     # the rim's top and west edge rubbed
    im.rect(2, top, 3, bot, mix(shade(brass, 1.12), (212, 186, 124), 0.25))         # brighter by cloths
    leaf = mix(YELLOW_PAINT, (170, 150, 104), 0.25 + 0.25 * k)
    im.rect(9, top + 9, 22, bot - 8, shade(leaf, 0.66))             # the little door: its frame, its leaf, its panels
    im.rect(10, top + 10, 21, bot - 9, leaf)
    for y1, y2 in ((top + 13, top + 26), (top + 30, bot - 12)):
        im.rect(11, y1, 20, y2, shade(leaf, 0.88))
        im.rect(11, y1, 20, y1 + 1, shade(leaf, 0.74))              # the panel's shadowed top and west side
        im.rect(11, y1, 12, y2, shade(leaf, 0.8))
        blend(im, 11, y2 - 1, (56, 46, 34), 0.45)                   # grime in its lower corners
        blend(im, 19, y2 - 1, (56, 46, 34), 0.45)
    for y in range(top + 2, bot - 1):                               # tarnish over all of it: darker low down
        for x in range(3, 29):
            t = tarn(x, y)
            low = (y - top) / (bot - top)
            f = max(0.0, t - 0.42) * (0.9 + 0.6 * k) + 0.08 * low
            blend(im, x, y, (78, 62, 38) if not 9 <= x < 22 else (120, 104, 72), min(0.5, f))
    if k > 0.75:                                                    # eighty years: the paint worn through to the wood
        wood = (124, 98, 66)
        for y in range(top + 10, bot - 9):
            for x in range(10, 21):
                edge = x in (10, 20) or y in (top + 10, bot - 10)
                near = abs(x - 18) <= 2 and abs(y - (top + 29)) <= 3
                if (edge and tarn(x * 3, y) > 0.52) or (near and tarn(x, y * 2) > 0.45):
                    im.set(x, y, shade(wood, 0.92 + 0.12 * tarn(x + 7, y)))
    im.disc(18, top + 29, 1, shade(brass, 0.9))                     # the knob, dull, its top rubbed
    im.set(18, top + 28, shade(brass, 1.25))
    for (cx, cy), n in (((5, top + 3), 3), ((25, top + 3), 3), ((5, bot - 4), 6), ((25, bot - 4), 6),
                        ((3, bot - 2), 5), ((28, bot - 2), 5)):     # verdigris at the screws and the lower corners
        for _ in range(int(n * (0.6 + 0.8 * k))):
            x, y = cx + r.randint(-2, 2), cy + r.randint(-2, 2)
            if 2 <= x < 29 and top <= y < bot and not (9 <= x < 22 and top + 9 <= y < bot - 8):
                blend(im, x, y, verd, 0.35 + 0.3 * r.random())
    for x, y in ((5, top + 3), (25, top + 3), (5, bot - 4), (25, bot - 4)):     # the screws' heads, dark
        im.disc(x, y, 1, shade(brass, 0.45))
        im.set(x, y, shade(brass, 0.32))
    return im


def plate_now(out):
    """AJ30BPN: frame b's plate forty years on, on cinema look 3's auditorium wall."""
    wall = unpng(out["textures/AJYG3.png"])
    assert (wall.w, wall.h) == (64, 288), (wall.w, wall.h)
    out["textures/AJ30BPN.png"] = aged_plate(strip_of(wall, PLATE_COL), 40, 3041).png()


def plate_after(out):
    """AJ30BPA: frame b's plate eighty years on, on AFTER's auditorium wall (AJ30AYG, made by gfx_after30 before)."""
    wall = unpng(out["textures/AJ30AYG.png"])
    assert wall.h == 288, (wall.w, wall.h)
    out["textures/AJ30BPA.png"] = aged_plate(strip_of(wall, PLATE_COL_AFTER), 80, 3081).png()


def door_now(out):
    """AJ30DRN: MAP09's shut door (AJHDOR: the wall over it, its leaf from row 144) forty years on: dulled, dusted,
    grimed, the soot of the porch's roof at its top, splash along its foot (gfx_after30.weather_out, lighter than
    AFTER's eighty)."""
    import gfx_after30
    im = unpng(out["textures/AJHDOR.png"])
    gfx_after30.weather_out(im, 3071, floor_row=im.h - 1, soot=0.12, dull=0.16)
    out["textures/AJ30DRN.png"] = im.png()


def clocks_then(out):
    """The stop's post (AJJSL0) and the market hall's clock (AJ3ZA0) at THEN_HOUR."""
    import gfx_look22_1
    import gfx_secondfix
    im, grab = gfx_look22_1.s_stand(hm=(THEN_HOUR[0] % 12, THEN_HOUR[1]))
    out["sprites/AJJSL0.png"] = im.png(grab=grab)
    grab = (20 * gfx_secondfix.MARKET_PX, 40 * gfx_secondfix.MARKET_PX)
    out["sprites/AJ3ZA0.png"] = gfx_secondfix.market_face(THEN_HOUR[0] * 60 + THEN_HOUR[1]).png(grab=grab)
    out["sprites/AJ3ZB0.png"] = gfx_secondfix.market_face(11 * 60 + 40).png(grab=grab)     # BEFORE's, as the posts


def porch_then_now(out):
    """The safe deposit's porch (task map30-street): its clock, MAP29's street face (gfx_night.clock, AJ2A/AJ2B), THEN
    going at THEN_HOUR (AJ3ZC0) and NOW forty years on, stopped at 11.45 (AJ3ZD0: the night lab's "now" face, aged and
    cracked); its board VAULT OPENS 11.45 A.M. NOW forty years on (AJ3UA0: gfx_secondfix.porch_board weathered as the
    cold store's plate NOW)."""
    import gfx_after30
    import gfx_night
    import gfx_secondfix
    out["sprites/AJ3ZC0.png"] = gfx_night.clock(THEN_HOUR[0] * 60 + THEN_HOUR[1], "going").png(grab=(20, 40))
    out["sprites/AJ3ZD0.png"] = gfx_night.clock(11 * 60 + 45, "now").png(grab=(20, 40))
    im = gfx_secondfix.porch_board()
    gfx_after30.weather_out(im, 3420, floor_row=None, soot=0.16, dull=0.25)
    gfx_after30.fade(im, 3421, 0.25)
    out["sprites/AJ3UA0.png"] = im.png(grab=(gfx_secondfix.BOARD_W // 2, gfx_secondfix.BOARD_H))


COLD_PLATE = ["COLD STORE", "KEEP THIS DOOR SHUT"]


def cold_plate():
    """372 by 104 (186 by 52 over the cold store's door): the market's stone plate with its moulded edge, COLD STORE
    and the order under a rule, in the brown of MARKET HALL on the frieze (gfx_secondfix.market_board)."""
    import gfx_secondfix as SF
    import gfx_secondfix_town as T
    W, H = 372, 104
    ink = (70, 40, 30)
    im = Img(W, H, T.M_STONE)
    im.noise(4, 3401)
    im.frame(0, 0, W, H, shade(T.M_STONE, 0.55), 3)
    im.frame(3, 3, W - 3, H - 3, shade(T.M_STONE, 1.1), 2)
    im.frame(9, 9, W - 9, H - 9, shade(T.M_STONE, 0.8), 1)
    y = SF.lines_on(im, COLD_PLATE[:1], 16, ink, (5,))
    im.rect(44, y - 1, W - 44, y + 2, ink)
    SF.lines_on(im, COLD_PLATE[1:], y + 11, ink, (3,))
    for x, y in ((15, 15), (W - 16, 15), (15, H - 16), (W - 16, H - 16)):
        im.disc(x, y, 3, shade(T.M_STONE, 0.5))
    return im


def cold_now(out):
    """The cold store NOW: its plate (AJ3VB0) and its inside (AJ30CIN, AJ30CEN) forty years on."""
    import gfx_after30
    im = cold_plate()
    out["sprites/AJ3VA0.png"] = im.png(grab=(im.w // 2, im.h))
    gfx_after30.weather_out(im, 3402, floor_row=None, soot=0.16, dull=0.2)
    gfx_after30.fade(im, 3403, 0.22)
    out["sprites/AJ3VB0.png"] = im.png(grab=(im.w // 2, im.h))
    im = unpng(out["textures/AJ29CI.png"])
    gfx_after30.weather_out(im, 3404, floor_row=im.h - 1, soot=0.1, dull=0.3)
    r = random.Random(3405)
    for k in range(max(2, im.w // 24)):                 # damp run down the tiles from the ceiling
        gfx_after30.streak(im, r.uniform(4, im.w - 4), 0, r.randrange(im.h // 4, im.h // 2), r.uniform(2, 5), 3406 + k)
    out["textures/AJ30CIN.png"] = im.png()
    im = unpng(out["textures/AJ29CE.png"])
    gfx_after30.rusted(im, 3407, 0.55)
    gfx_after30.weather_out(im, 3408, floor_row=im.h - 1, soot=0.08, dull=0.2)
    out["textures/AJ30CEN.png"] = im.png()


def make(out):
    plate_now(out)
    door_now(out)
    clocks_then(out)
    porch_then_now(out)
    cold_now(out)
    entries = []
    plates(out, entries)
    for L, (wall, aged) in {"D": ("AJJ1SS0", False), "N": ("AJQS", True)}.items():
        im = plan(unpng(out[f"textures/{wall}.png"]), aged)
        out[f"patches/AJ30M{L}H.png"] = im.png()
        # (WorldPanning: the wall is cut at the lamps' strips, and its pieces' offsets are in map units)
        entries.append(f'WallTexture "AJ30M{L}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tWorldPanning\n'
                       f'\tPatch "AJ30M{L}H", 0, 0\n}}\n')
        plan_lamps(out, entries, L, im, aged)
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP30's plates over the bus's doors (tools/gfx_asyouwere.py), twice the size\n"
                                 + "".join(entries)).encode()
