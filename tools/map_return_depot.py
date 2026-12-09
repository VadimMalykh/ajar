"""MAP28 "Return to Depot", STAGE 3: part 3, the depot (PLAN.md, "MAP28 "Return to Depot": the labs accepted; the
outline of the first version", its "Part 3"; "MAP28: the outline as mended by its model", mend C; "MAP28, stage 3:
the depot, as built"). tools/map_return.py calls build(m, t) once stage 1 is laid; its docstring has part 3's
coordinates in a block of their own (STAGE 3).

The numbers here are part 3's own frame, NOW's as first built (THEN y + 4096). Since 2026-12-09 the whole part lies DY
(1024) further north in the map than they say (PLAN.md, "MAP28: the last part, "The last bus", as built": then.zs tells
the times apart by y, and MAP22's square south of the lane had to come into THEN's band): build() puts every copy's
points DY north while it lays the part, so that one offset moves all of it, the things, the frames and the causes with
it. The map's own NOW coordinates are these plus (0, DY); the tests (map28depottest.zs) and map28depot.zs use the map's.

The low road's lower end (THEN only), the works halt (THEN and NOW: the night lab's clock, winder, stop switch and
three lines by the clock, night.zs, with this level's hours: AjarNight.FACES and PLATES[7]), the fitters' shop (THEN locked, frame F
106 / 126 and YELLOW in it; NOW a ruin with company and a lodger in F), the den and the night shelter behind the
halt's lines, YELLOW's far side (THEN the yard's south wall under the porch, NOW a choked recess), MAP22's yard at
night with the stand (THEN only) and a piece of the lane with the way out at either end (THEN only).
"""
import ajarmap
from ajarmap import YELLOW
from ajarthen import NOW, THEN, heights

# === the numbers of stage 3 (thing ids, sector tags, cause ids 2950..2999; DoomEdNums 20400..20409) ===============
CLOCK_TID = 2950                        # the halt's clock (night.zs NightClock)
SWITCH_TID, WINDER_TID = 2951, 2952     # its stop switch and its winder (night.zs NightFixture)
SHUT = {"FITTERS": (2953, 2954), "LINE 4": (2955, 2956), "LINE N4": (2957, 2958)}     # shutters' causes THEN, NOW (= tags)
STAND_TID = 2959                        # the yard's stand (night.zs NightStand)
LOCKED_TID = 2960                       # "Locked for the night." (then.zs AjarThenLocked): every door that says it
WICKET_TID = 2961                       # the wicket's words (map28depot.zs Map28DepotVoice)
SKY_TAG = 2962                          # THEN's sky sectors here: MAP07's stars (a sky transfer, Static_Init 255)
GUARD_ID = 2963                         # line id: the wicket's guard (map28depot.zs Map28Depot holds it shut)
VOICE_T = 20403                         # map28depot.zs (20400..20402 are free: the halt is night.zs's own)
CLOCK_T, FIXTURE_T, STAND_T, LINE_T, LOCKED_T = 20380, 20381, 20384, 20385, 20186     # night.zs, then.zs
DOORWAY = {"LINE 4": (45, 46), "LINE N4": (47, 48)}      # fixed doorways (ajarmap.doorway): NOW's n, THEN's n
BAY, F = 105, 106                       # the FITTERS bay's frame (125 THEN) and the shop's frame F (126 THEN)

# === the hours (night.zs: minutes after midnight) =================================================================
NOON = 11 * 60 + 45                     # NOW a clock that goes THEN stands at 11.45
START = 23 * 60 + 45                    # THEN the halt's clock starts at 23.45, going


def mins(s):
    h, mi = s.split(".")
    return int(h) * 60 + int(mi)


def hm(v):
    return f"{v // 60}.{v % 60:02d}"


def in_service(v, first, last):
    return first <= v < last if first < last else (v >= first or v < last)


# label, first, last, the plate (night.zs PLATES: LINE 4 and LINE N4 are the lab's 0 and 1, the same hours; FITTERS is
# 7, after stage 2's PORTERS), the line's y on the halt's wall (its mouth y .. y + 64)
LINES = [("LINE 4", mins("5.30"), mins("23.10"), 0, 2224),
         ("FITTERS", mins("5.00"), mins("18.00"), 7, 2320),
         ("LINE N4", mins("23.30"), mins("4.30"), 1, 2512)]
HOURS = sorted({START, NOON} | {v for _, f, l, _, _ in LINES for v in (f, l)})   # the faces (night.zs FACES has each)


def row():
    """The halt's clock's round, one turn of the winder to the next, from the start."""
    changes = sorted({v for _, f, l, _, _ in LINES for v in (f, l)})
    out, v = [], START
    for _ in range(len(changes) + 1):
        out.append((v, {lab: in_service(v, f, l) for lab, f, l, _, _ in LINES}))
        v = next((c for c in changes if c > v), changes[0])
    return out


# === the places (NOW's coordinates) ===============================================================================
TUNNEL = (1056, 2448, 1440, 2544)       # THEN: the low road on from stage 2's stretch (x 1056) to its mouth in the back lane
LOW_F, LOW_C = -128, -32                # ... its floor and ceiling (stage 2's)
BL = -224                               # the back lane's ground (and the shop's, the stop's, the shelter's): a drop of 96
SKY_H = 256                             # the back lane's sky over its ground
BACK = (1440, 2208, 2240, 2592)         # the back lane (the works halt), both times
BACK_SPLIT = 1840                       # (THEN: the sky transfer's line, between its two halves)
STAIR_Y = (2384, 2432)                  # THEN: the squeeze stair beside the drop, its two squeezes
STAIR_X = (1184, 1440)                  # ... from its landing (x 1184..1232) to the back lane
HALT_X = 2240                           # the halt's wall: the back lane's east wall, its lines' mouths in it
CLOCK_Y = 2448                          # the clock over its winder (y 2416..2448) and switch (2448..2480)
SHOP = (1600, 1856, 2176, 2192)         # the fitters' shop (THEN), its ruin (NOW)
SHOP_DOOR = (1856, 1952)                # THEN its door in its north wall (y 2192..2208), locked
BREACH = (1728, 2048)                   # NOW the ruin is open at the back: the wall gone there
SHOP_C = BL + 160
F_MOUTH = ((1920, 1856), (1856, 1856))  # frame F in the shop's south wall, looking north
YELLOW_AT = (2152, 2112)                # THEN YELLOW leans against the shop's east wall (in for fitting)
STOP = (2560, 2240, 2880, 2496)         # LINE 4's far end: THEN a small stop shut for the night, NOW the den
STOP_MOUTH = ((2560, 2336), (2560, 2400))
STOP_WAY = ((2880, 2400), (2880, 2336))  # ... its way on (east wall): THEN locked, NOW Doom's stone
SHELTER = (2560, 1888, 2816, 2112)      # LINE N4's far end: the night shelter (a secret THEN)
SHELTER_MOUTH = ((2560, 1968), (2560, 2032))
# MAP22's yard (tools/map_dayreturn.py, THE DEPOT) moved by (MX, MY): its x + 2176, its y + 704 (THEN only)
MX, MY = 2176, 704
D = 48                                  # its ground (MAP10's D)


def Y(p):
    """A point of MAP22's map in this one."""
    return (p[0] + MX, p[1] + MY)


def YB(b):
    return (b[0] + MX, b[1] + MY, b[2] + MX, b[3] + MY)


YARD = YB((-512, 544, 512, 992))        # (1664, 1248)..(2688, 1696)
BUS_A, BUS_B = YB((-448, 736, -128, 864)), YB((128, 800, 448, 928))
BENCH = YB((-64, 928, 64, 992))         # the depot's other bench
PORCH = YB((-64, 544, 64, 608))         # over YELLOW's far side
FITTERS_BENCH = YB((320, 944, 512, 992))
FAR = (Y((-32, 544)), Y((32, 544)))     # YELLOW's far side, in the south wall, out south
GATE = (Y((128, 448))[0], Y((256, 448))[0])     # the bus gate's x (its leaf at the lane's side, y 1152..1168)
GATE_LEVER = (Y((256, 544)), Y((320, 544)))
WICKET = (Y((432, 544))[0], Y((496, 544))[0])   # the wicket's passage x (y 1152..1248)
GUARD_Y = 1216                          # the guard across the wicket's passage, past its squeeze (y 1232..1248)
POST = (Y((128, 992)), Y((192, 992)))   # the first-aid post's niche (shut) in the north wall
POST_HANDLE = (Y((64, 992)), Y((128, 992)))
STAND = (2376, 2488, 1696)              # the stand's rail: x from, x to (8 in from the post and the fitters' bench), y
STAND_AT = (2432, 1690)                 # where a door on it leans, facing south: MAP22's (256, 966) on the rail
NOTCH = 24
LANE = (1664, 896, 3264, 1152)          # the lane (MAP22's y 192..448), the stretch either way of the wicket
EXITS = (2112, 3136)                    # the walk-over exit lines across it
LANE_PORCH = YB((416, 384, 512, 448))   # the DEPOT porch over the wicket's foot
CHOKED = (2112, 1248, 2240, 1344)       # NOW: YELLOW's far side opens into this, choked with the fallen wall

# === the looks (MAP22's names; THEN is dark, lamps lit) ===========================================================
BRICK, FENCE, PAVE, FLOOR = "AJQB", "AJQF", "AJQAS", "AJQOC"
ROCK, ROCK_FLAT = "TANROCK2", "RROCK09"
RUBBLE = "AJ28DRU"                      # the yard's sand-lime brick fallen (tools/gfx_return_depot.py)
NIGHT_SKY = "AJ7SKY"
SLATS = {NOW: "AJNSHN", THEN: "AJNSHT"}
LIGHT = {"low": 80, "back": {THEN: 120, NOW: 184}, "shop": {THEN: 112, NOW: 152}, "stop": {THEN: 136, NOW: 120},
         "shelter": {THEN: 152, NOW: 136}, "yard": 144, "lane": 144, "choked": 128}
# (the second version: the back lane THEN 96 -> 120 with four lamps and the halt's lantern; the shop THEN 120 -> 112
# between its lamps, the way from F to YELLOW lit; the stop THEN 112 -> 136 with its ceiling light; the shelter NOW 104
# -> 136 with a hole in its roof)
# (the joining, 2026-12-07: the yard and the lane at night were too dark to read at 112, the shop THEN away from its
# lamps at 104; MAP22's yard at night is 150 with MAP10's pools. Lamps added: two in the yard, the stand's notch lit
# from above, three along the lane's south wall)
MAP10_POOLS = ((112, 25), (80, 50), (48, 80))   # MAP10's pools (map_hinges10.pools), as MAP22's yard has them
LAMP, TECHLAMP = 2028, 86
# the art (tools/gfx_return_depot.py)
SHELVES = {THEN: "AJ28DSV", NOW: "AJ28DSW"}     # shelves with the night crew's supplies; NOW bare and dusty
RACK = "AJ28DRK"                                # the shop's rack of parts and leaves' fittings
TIMETABLE = {THEN: "AJ22TT", NOW: "AJQSA"}      # MAP22's: the stop's sign and timetable (THEN), its stub (NOW)


def pools(spots, base, ds=((112, 16), (80, 36), (48, 64))):
    """The light round each lamp, in three steps (MAP10's pools, map_hinges10.pools)."""
    return [((x - d, y - d, x + d, y + d), dict(light=min(255, base + up))) for d, up in ds for x, y in spots]


def clip(features, box):
    """fitted()'s features cut to the room's box (a pool may reach past a wall)."""
    out = []
    for (a, b, c, d), ch in features:
        a, b, c, d = max(a, box[0]), max(b, box[1]), min(c, box[2]), min(d, box[3])
        if a < c and b < d:
            out.append(((a, b, c, d), ch))
    return out


def within(features, box):
    """Features for shaped() in one part of a room: rectangles are cut to it there; a polygon only if it lies
    wholly inside (shaped() lays its grid along every polygon's corners)."""
    out = []
    for shape, ch in features:
        if len(shape) == 4 and not isinstance(shape[0], (tuple, list)):
            out.append((shape, ch))
        elif all(box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3] for p in shape):
            out.append((shape, ch))
    return out


def slab(a, b, w):
    """A long thing lying aslant (a fallen beam, a post): the quadrilateral w wide along a-b. Lay them at 45 degrees:
    its sides then cross the room's grid (shaped()) at whole numbers."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = (dx * dx + dy * dy) ** 0.5
    ox, oy = -dy / n * w / 2, dx / n * w / 2
    r = lambda v: round(v)
    return [(r(a[0] + ox), r(a[1] + oy)), (r(b[0] + ox), r(b[1] + oy)), (r(b[0] - ox), r(b[1] - oy)),
            (r(a[0] - ox), r(a[1] - oy))]


# === the second version: the depot dressed (PLAN.md, "MAP28, the second version: the depot dressed") ==============
# The rule: what stands in a place stands in the same spot THEN (new, in use, lit by lamps at night) and NOW
# (wrecked, rotted, overgrown, by day), and NOW it is the player's cover where he fights. Things with volume are
# bodies: raised sectors, their sides and tops drawn for them (tools/gfx_return_depot.py, AJ28D...). Nothing here
# moves a way, a line, a frame or a thing the puzzle uses; every body keeps off the tests' walks (map28depottest.zs).
LAMPS_BACK = [(1488, 2256), (1464, 2568), (1776, 2240), (1912, 2568)]   # by the squeeze stair, by the drop, by the
                                                                        # shop's door, at the bench's end (the north wall)
BACK_POOLS = ((176, 10),) + MAP10_POOLS         # (a faint ring round MAP10's pools: the dark between them less sheer)
LANTERN = ((HALT_X, 2416), (HALT_X, 2384))      # the halt's lantern, on the wall between FITTERS and the winder
LANTERN_TEX = {"THEN": "AJ28DLW", "NOW": "AJ28DLX"}
GRATE = {"THEN": "AJ28DGR", "NOW": "AJ28DGS"}
WEEDS, WEEDS_THICK = "AJ28DWE", "AJ28DWF"


def body(shape, h, side, top, **k):
    return (shape, dict(floor=BL + h, side=side, ftex=top, **k))


def back_lane(c, lt):
    """The back lane's features for shaped(): THEN its lamps' pools, NOW weeds; the hoist and the trough under the
    low road's mouth; the bench, the porters' stack, the barrow, the drums and the bin (bodies, both times)."""
    now = c.now
    F = []
    if c.then:
        F += pools(LAMPS_BACK, lt, BACK_POOLS) + pools([(HALT_X - 16, 2400)], lt, ((112, 20), (72, 45), (40, 70)))
    else:
        for r in ((1440, 2208, 2240, 2224), (1440, 2576, 2240, 2592), (1440, 2208, 1456, 2592), (2224, 2208, 2240, 2592)):
            F.append((r, dict(ftex=WEEDS_THICK)))                               # along the walls' feet
        for r in ((1600, 2400, 1664, 2448), (1952, 2480, 2016, 2520), (1728, 2296, 1776, 2328), (2048, 2368, 2096, 2400),
                  (1512, 2304, 1560, 2336), (1664, 2496, 1712, 2528)):
            F.append((r, dict(ftex=WEEDS)))                                     # in the paving
    # the goods hoist, down for the night, flush with the lane (he lands on it: the drop's checks want the lane's
    # ground): its platform's checker plate in a hazard-striped border; the guide rails are the mouth's face over it
    F.append(((1440, 2448, 1504, 2512), dict(ftex="AJ28DHT" if now else "AJ28DHS")))
    F.append(((1448, 2456, 1496, 2504), dict(ftex="AJ28DHG" if now else "AJ28DHF")))
    # the trough the stream falls into (THEN water, NOW dry, weeds), a kerb of 8 round it, its grate on the east
    F.append(((1440, 2512, 1472, 2544), dict(floor=BL - 8, ftex="AJ28DWG" if now else "AJWATER", side="AJ28DKB")))
    for r in ((1472, 2512, 1480, 2552), (1440, 2544, 1472, 2552)):
        F.append(body(r, 8, "AJ28DKB", "AJQPV"))
    # the waiting bench along the north wall (MAP22's seat) under the south lamp's light; NOW its east end down
    if now:
        F += [body((1760, 2560, 1824, 2592), 16, "AJQBE", "AJQBE"), body((1824, 2560, 1888, 2592), 6, "AJQBE", "AJQBE")]
    else:
        F.append(body((1760, 2560, 1888, 2592), 16, "AJQBE", "AJQBE"))
    # the porters' goods by the drop's foot (the landing and the stair's foot clear): crates, parcels on them, a low
    # one; NOW the crates rotted lower, the parcels a heap beside them
    if now:
        F += [body((1576, 2544, 1656, 2592), 56, "AJ28DCN", "AJ28DCU"), body((1656, 2552, 1712, 2592), 16, "AJ28DPN", "AJ28DHP")]
    else:
        F += [body((1576, 2544, 1656, 2592), 64, "AJ28DCR", "AJ28DCT"), body((1584, 2552, 1632, 2592), 88, "AJ28DPK", "AJ28DCT"),
              body((1656, 2560, 1688, 2592), 32, "AJ28DCR", "AJ28DCT")]
    # the porters' barrow mid-lane with a crate on it, its handles east; NOW sunk, the crate split, one more fallen
    if now:
        F += [body((1816, 2376, 1880, 2424), 20, "AJ28DBY", "AJ28DHG"), body((1824, 2384, 1872, 2416), 60, "AJ28DCN", "AJ28DCU"),
              body((1880, 2376, 1912, 2424), 28, "AJ28DCN", "AJ28DCU")]
    else:
        F += [body((1816, 2376, 1880, 2424), 32, "AJ28DBX", "AJ28DCT"), body((1824, 2384, 1872, 2416), 72, "AJ28DCR", "AJ28DCT"),
              body((1880, 2376, 1912, 2384), 30, "AJ28DBX", "AJTRIMF"), body((1880, 2416, 1912, 2424), 30, "AJ28DBX", "AJTRIMF"),
              body((1904, 2384, 1912, 2416), 30, "AJ28DBX", "AJTRIMF")]
    # by LINE 4: two oil drums on a pallet and a dustbin (cover within 128 of the bay's mouth NOW)
    F.append(body((2104, 2208, 2168, 2256), 8, "AJ28DCN" if now else "AJ28DCR", "AJ28DCU" if now else "AJ28DCT"))
    F.append(body(ajarmap.octagon(2104, 2216, 2136, 2248, 8), 60, "AJ28DDN" if now else "AJ28DDR", "AJ28DDU" if now else "AJ28DDT"))
    F.append(body(ajarmap.octagon(2136, 2216, 2168, 2248, 8), 50 if now else 60, "AJ28DDN" if now else "AJ28DDR",
                  "AJ28DDU" if now else "AJ28DDT"))
    F.append(body(ajarmap.octagon(2120, 2256, 2152, 2288, 8), 58, "AJ28DBO" if now else "AJ28DBN", "AJ28DBK" if now else "AJ28DBL"))
    if now:                                                                     # THEN's lamp by the shop's door, fallen
        F.append(body((1696, 2232, 1784, 2240), 8, "AJ28DLP", "AJTRIMF"))
    return F


WEST_STREET = (1536, 864, 1664, 1248)  # THEN, past the lane's west exit: a street across its end, the fronts at x 1536
EAST_STREET = (3264, 864, 3392, 1248)  # ... past the east exit, the fronts at x 3392 (nothing of the level is past 3264)
TOWN_H = 320                           # the houses' fronts up to the sky (the lane's fences are ajarmap.BUS_H)
# the houses along a front: (y from, y to, wall, its two bays' y, the bay with the door); each bay a recess 8 deep
# from the ground to 224 behind one face (AJ28DF<n>, tools/gfx_return_depot.py: the front's own brick or stone with
# the panes clear and MAP22's glazing bars, or the door's opening), the rooms behind it lit (AJ28DI<n>) or dark
HOUSES = ((864, 1072, BRICK, (896, 976), 1), (1072, 1248, "AJQM", (1096, 1168), None))
FRONT = {(BRICK, False): "AJ28DF1", (BRICK, True): "AJ28DF2", ("AJQM", False): "AJ28DF3"}
INSIDE = {(1, 1): "AJ28DI1", (1, 0): "AJ28DI2", (0, 1): "AJ28DI3", ("door", 1): "AJ28DI4"}   # (ground, upstairs)
LIT = {0: (1, 1), 1: ("door", 1), 2: (0, 1), 3: (1, 0)}                                       # each bay's rooms


def town(c, street, fx, out):
    """A street of the town at night across the lane's end (THEN): asphalt, a pavement before the fronts, two street
    lamps; on the front at x fx (the street's side away from the lane; `out` the way from the street into it) two
    houses, MAP22's brick and the museum's stone, their windows lit warm (the rooms behind them light 240), a door."""
    x1, y1, x2, y2 = street
    lt = 112
    pave = (x1, y1, x1 + 32, y2) if out < 0 else (x2 - 32, y1, x2, y2)
    lx = (x1 + x2) // 2 + (-16 if out < 0 else 16)
    lamps = [(lx, y1 + 40), (lx, y2 - 40)]
    feats = clip(pools(lamps, lt, MAP10_POOLS), street) + [(pave, dict(floor=8, ftex="AJQPV", side="AJ28DKB"))]
    bays = []
    for k, (ya, yb, wall, ys, door) in enumerate(HOUSES):
        for j, yy in enumerate(ys):
            n = 2 * k + j
            bays.append((n, yy, wall, door == j))
            glow = (x1, yy - 8, x1 + 72, yy + 72) if out < 0 else (x2 - 72, yy - 8, x2, yy + 72)
            feats.append((glow, dict(light=lt + 40)))
    ajarmap.shaped(c, street, feats, floor=0, ceil=TOWN_H, ctex="F_SKY1", wall=BRICK, ftex=PAVE, light=lt)
    for p in lamps:
        c.thing(*p, LAMP)
    for ya, yb, wall, _, _ in HOUSES:
        c.cut((fx, ya), (fx, yb))
        c.line((fx, ya), (fx, yb), mid=wall)
    for n, yy, wall, is_door in bays:
        a, b = (fx, yy), (fx, yy + 64)
        ra, rb = (fx + 8 * out, yy), (fx + 8 * out, yy + 64)
        c.sector([a, b, rb, ra], floor=8, ceil=224, wall=INSIDE[LIT[n]], ftex="AJTRIMF", ctex="AJTRIMF", light=240)
        for p, q in ((a, ra), (b, rb)):
            c.line(p, q, mid="AJTRIM")
        c.line(ra, rb, mid=INSIDE[LIT[n]])                              # (both laid from 224: row r at z 224 - r)
        c.line(a, b, upper=wall, mid=FRONT[wall, is_door], blocking=True)


def stops_and_shelter(th, nw):
    """Behind the lines: LINE 4's stop (THEN shut for the night, NOW the den), LINE N4's night shelter (a secret THEN)."""
    WOOD = dict(ftex="AJWOOD", side="AJWOOD")
    for c in (th, nw):
        lt = LIGHT["stop"][c.when]
        feats = [((2592, 2464, 2752, 2496), dict(ftex="AJQBE", side="AJQBE", floor=BL + 16))]     # the stop's bench
        if c.now:
            feats += [((2784, 2240, 2880, 2304), dict(floor=BL + 16, ftex=ROCK_FLAT, side="AJQS"))]  # a heap
        else:           # (the second version) a ceiling light over the middle, its pool on the bench and the way on
            feats = clip(pools([(2720, 2368)], lt, ((160, 16), (112, 36), (64, 60))), STOP) + feats + [
                ((2704, 2352, 2736, 2384), dict(ctex="AJLITE"))]
        ajarmap.fitted(c, STOP, feats, floor=BL, ceil=BL + 128, wall="AJQS", ftex="AJQPV", ctex="AJQSC", light=lt)
        a, b = STOP_WAY
        if c.then:                                   # its way on, a door to the street, locked for the night
            c.room((a[0], b[1], a[0] + 16, a[1]), floor=BL, ceil=BL, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
                   light=lt)
            c.line(a, b, special=130, args=(LOCKED_TID,), playeruse=True, repeatspecial=True, exact=True)
            for p in (a, b):
                c.line(p, (p[0] + 16, p[1]), mid="AJTRIM", dontpegbottom=True)
        else:                                        # the way gone: Doom's stone in it
            c.room((a[0], b[1], a[0] + 16, a[1]), floor=BL, ceil=BL + 96, wall="AJTRIM", ftex="AJTRIMF",
                   ctex="AJTRIMF", light=lt)
            c.line((a[0] + 16, a[1]), (a[0] + 16, b[1]), mid=ROCK, dontpegbottom=True)
            c.line(a, b, upper="AJQS")
        tt = ((2688, 2240), (2752, 2240))            # the stop's sign and timetable on its south wall
        c.cut(*tt)
        c.line(*tt, mid=TIMETABLE[c.when])
    for c in (th, nw):
        lt = LIGHT["shelter"][c.when]
        hx1, hy1, hx2, hy2 = SHELTER
        feats = [((2624, hy2 - 32, hx2, hy2), dict(floor=BL + 96, ftex="AJWOOD", side=SHELVES[c.when])),   # shelves
                 ((hx2 - 32, hy1, hx2, hy2 - 32), dict(floor=BL + 96, ftex="AJWOOD", side=SHELVES[c.when])),
                 ((2624, hy1, 2720, hy1 + 40), dict(WOOD, floor=BL + 40))]                            # the bench
        if c.then:      # the secret: one sector at the doorway's end, counted as he steps out of it (THEN only)
            feats.append(((hx1, SHELTER_MOUTH[0][1] - 16, hx1 + 48, SHELTER_MOUTH[1][1] + 16),
                          dict(special=1024, light=lt + 16)))
        else:           # (the second version) NOW a hole in its roof, daylight under it; its boards fallen, weeds
            feats += [((2640, 1960, 2752, 2048), dict(ceil=BL + SKY_H, ctex="F_SKY1", light=lt + 56)),
                      ((2656, 1976, 2736, 2032), dict(ftex=WEEDS, light=lt + 72)),
                      ((2624, 1928, 2720, 1960), dict(ftex=WEEDS)),
                      (slab((2656, 1984), (2720, 2048), 16), dict(floor=BL + 8, side="AJ28DBM", ftex="AJWOOD")),
                      (slab((2680, 2040), (2712, 2072), 16), dict(floor=BL + 6, side="AJ28DBM", ftex="AJWOOD"))]
        ajarmap.shaped(c, SHELTER, feats, floor=BL, ceil=BL + 128, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    th.thing(2688, 1912, TECHLAMP)



DY = 1024                               # part 3 in the map: this much north of the numbers here (see above)


def build(m, t):
    """Part 3, laid DY north of its numbers (every copy's P() moved while it is built)."""
    for c in t.copies:
        c.dy += DY
    try:
        return _build(m, t)
    finally:
        for c in t.copies:
            c.dy -= DY


def _build(m, t):
    th, nw = t.then, t.now
    MEASURE = []

    # =========================================================================================================
    # THE BACK LANE, the works halt (both times), and THEN the low road's lower end into it
    # =========================================================================================================
    bx1, by1, bx2, by2 = BACK
    for c in (th, nw):
        lt = LIGHT["back"][c.when]
        base = dict(floor=BL, ceil=BL + SKY_H, ctex="F_SKY1", wall=BRICK, ftex=PAVE, light=lt)
        feats = back_lane(c, lt)
        for box in ((bx1, by1, BACK_SPLIT, by2), (BACK_SPLIT, by1, bx2, by2)):
            ajarmap.shaped(c, box, within(feats, box), **base)
        k = "THEN" if c.then else "NOW"
        c.line((1480, 2512), (1480, 2552), lower=GRATE[k])                       # the trough's grate, its east side
        c.cut(LANTERN[0], LANTERN[1])
        c.line(*LANTERN, mid=LANTERN_TEX[k])                                    # the halt's lantern over the clock
    for p in LAMPS_BACK:
        th.thing(*p, LAMP)                                                       # THEN its lamps lit
    # the sky transfer THEN (its upper is never drawn: the two halves stand the same)
    th.line((BACK_SPLIT, by1), (BACK_SPLIT, by2), special=190, args=(SKY_TAG, 255), upper=NIGHT_SKY)

    # --- THEN: the low road comes in high in the west wall, a free drop of 96 (wide enough for a door in hand); beside
    # it the way back up, a squeeze stair (empty hands only, no monster), a squeeze at each end
    # (the low road itself, x 800..1440, is stage 2's: map_return_hill.low_road, one tunnel; its end is here)
    th.line((bx1, TUNNEL[1]), (bx1, TUNNEL[3]), upper=BRICK, lower=BRICK)
    sy1, sy2 = STAIR_Y
    ajarmap.squeeze(m, th.P((bx1, sy2)), th.P((bx1, sy1)), (-1, 0), BL)          # the bottom squeeze, x 1424..1440
    # (a squeeze is 64 high: the floor beside each end is the squeeze's own, so that he is never on a step with his
    # head still under it) a flat 48 behind the bottom squeeze, three steps of 24, the landing at the low road's floor
    import map_return_hill as HILL                                             # the low road's rock and light
    rock = dict(ceil=LOW_C, light=HILL.LOW_LIGHT["base"], **HILL.LOW_LOOK)
    x = bx1 - 16
    th.room((x - 48, sy1, x, sy2), floor=BL, **rock)
    x -= 48
    for k in range(3):
        th.room((x - 48, sy1, x, sy2), floor=BL + 24 * (k + 1), **rock)
        x -= 48
    th.room((x - 48, sy1, x, sy2), floor=LOW_F, **rock)                       # the landing, under the top squeeze
    x -= 48
    assert x == STAIR_X[0] and BL + 96 == LOW_F
    ajarmap.squeeze(m, th.P((STAIR_X[0], TUNNEL[1])), th.P((STAIR_X[0] + 48, TUNNEL[1])), (0, -1), LOW_F)  # the top one

    # (the second version) the hoist's guide rails up the mouth's face over its platform: THEN the face's lower
    # texture, one picture (after the low road's own line above, which gives the face its brick); NOW the same rails
    # rusted on the plain wall (one picture, the wall's 256 from the sky down; no mark of the mouth: a bricked-up
    # mouth reads as a way in this game, MAP27's secret)
    th.line((bx1, TUNNEL[1]), (bx1, TUNNEL[3]), lower="AJ28DRL", exact="lower")
    nw.cut((bx1, TUNNEL[1]), (bx1, TUNNEL[3]))
    nw.line((bx1, TUNNEL[1]), (bx1, TUNNEL[3]), mid="AJ28DRM", exact=True)

    # --- the halt's wall: three lines, each a mouth (8 deep, lintel 96), a shutter (8 deep, a long cause, `hold`),
    # then what is behind it; the clock over its winder and switch between FITTERS and LINE N4
    def mouth(c, y, tag, start_open):
        x0, x1, x2 = HALT_X, HALT_X + 8, HALT_X + 16
        lt = LIGHT["back"][c.when] + 16
        c.room((x0, y, x1, y + 64), floor=BL, ceil=BL + 96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
        c.room((x1, y, x2, y + 64), floor=BL, ceil=BL + 96 if start_open else BL, wall="AJTRIM", ftex="AJTRIMF",
               ctex="AJTRIMF", light=lt, id=tag, raw=heights(ceils=(BL, BL + 96), hold=True))
        c.line((x0, y), (x0, y + 64), upper=BRICK)
        for xx in (x1, x2):
            c.line((xx, y), (xx, y + 64), upper=SLATS[c.when])
        return (x2, y + 64), (x2, y)

    stops_and_shelter(th, nw)            # (the rooms the doorways lead to first: their sides face the rooms)
    for c in (th, nw):
        mouths = {}
        for lab, first, last, plate, y in LINES:
            tag = SHUT[lab][0 if c.then else 1]
            mouths[lab] = mouth(c, y, tag, in_service(START if c.then else NOON, first, last))
        for lab, far in (("LINE 4", STOP_MOUTH), ("LINE N4", SHELTER_MOUTH)):
            n = DOORWAY[lab][0 if c.now else 1]
            a, b = mouths[lab]
            ajarmap.doorway(m, n, c.P(a), c.P(b), (1, 0), BL, c.P(far[0]), c.P(far[1]), (-1, 0), BL)
        if c.then:
            fit_mouth = mouths["FITTERS"]
    for lab in DOORWAY:
        for n in DOORWAY[lab]:
            t.used(150 + n, f"{lab}'s doorway {n}")
            t.used(250 + n, f"{lab}'s doorway {n}, its far end")
    t.frame(fit_mouth[0], fit_mouth[1], (1, 0), BAY, floor=BL, only=(NOW, THEN))       # 105 NOW, 125 THEN
    # the lines' things over their mouths (THEN; night.zs draws the plates THEN and their NOW selves) and causes
    for lab, first, last, plate, y in LINES:
        ct, cn = SHUT[lab]
        th.thing(HALT_X - 1, y + 32, LINE_T, angle=180, height=102, args=(CLOCK_TID, ct, cn, first, last),
                 user_plate=plate)
        t.cause(HALT_X - 64, y + 32, ct, 2, tag=ct, start=1 if in_service(START, first, last) else 0)
        t.cause(HALT_X - 72, y + 32, cn, 2, tag=cn, start=1 if in_service(NOON, first, last) else 0)
    # the clock (z 96..136 over the ground) and under it its winder and its stop switch: live THEN, dead NOW
    th.thing(HALT_X - 1, CLOCK_Y, CLOCK_T, id=CLOCK_TID, angle=180, height=96, args=(START, 0, 100, 0, 0))
    for kind, (ya, yb), tid, ednum in ((0, (CLOCK_Y - 32, CLOCK_Y), WINDER_TID, FIXTURE_T),
                                       (1, (CLOCK_Y, CLOCK_Y + 32), SWITCH_TID, FIXTURE_T)):
        a, b = (HALT_X, yb), (HALT_X, ya)
        t.cut(a, b, only=(NOW, THEN))
        th.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=True)
        th.thing(HALT_X - 1, (ya + yb) / 2, ednum, id=tid, angle=180, height=40, args=(CLOCK_TID, kind))
    MEASURE.append("MAP28 stage 3: the halt's clock, one turn of the winder to the next (" +
                   ", ".join(f"{lab} {hm(f)}-{hm(l)}" for lab, f, l, _, _ in LINES) + "):")
    for v, state in row():
        MEASURE.append(f"    {hm(v):>5}  " + "  ".join(f"{lab} {'up' if state[lab] else 'down'}" for lab, *_ in LINES))
    MEASURE.append("    NOW, going: 11.45  " + "  ".join(f"{lab} {'up' if in_service(NOON, f, l) else 'down'}"
                                                         for lab, f, l, _, _ in LINES))
    MEASURE.append(f"    the faces: {' '.join(hm(v) for v in HOURS)}")

    # =========================================================================================================
    # THE FITTERS' SHOP: THEN locked for the night, frame F, YELLOW in for fitting; NOW a ruin open at the back
    # =========================================================================================================
    sx1, sy1_, sx2, sy2_ = SHOP
    WEST_BENCH = (sx1, 1920, sx1 + 64, 2128)
    MID_BENCH = (1760, 1984, 1952, 2048)
    SOUTH_BENCH = (1984, sy1_, sx2 - 48, sy1_ + 48)
    RACKS = (sx2 - 48, sy1_, sx2, 2048)
    WOOD = dict(ftex="AJWOOD", side="AJWOOD")
    lamps_shop = [(1648, 2016), (1856, 2016), (2048, 1880)]
    # (the second version) the benches as fitters' workbenches: fronts with drawers and a shelf, a vice, a toolbox,
    # parts and a gearbox in work on them; a stove free-standing north of the middle bench with its flue up through
    # the roof; two lorry tyres lying in the south-west corner; on the walls the tool board (west, over the bench),
    # the job board (south, west of F) and the calendar at the 13th (north, east of the door: seen stepping out of
    # F); ceiling lights over F, over the way to YELLOW and over YELLOW. NOW the same where they stood: the benches
    # broken, the middle one's east end under fallen roof, the stove rusted with a roof beam fallen across it (the two
    # are the cover between the breach and F), the tyres perished, beams down under the open sky, weeds
    STOVE = (1800, 2104, 1840, 2144)
    FLUE = (1816, 2120, 1824, 2128)
    TYRES = ajarmap.octagon(1608, 1864, 1656, 1912, 16)
    GEARBOX = (1888, 2000, 1936, 2032)
    FITTINGS = [(1888, 1904), (2040, 1992), (2112, 2112)]                 # the ceiling lights THEN
    # THEN
    lt = LIGHT["shop"][THEN]
    bench = dict(ftex="AJWOOD", side="AJ28DWB", floor=BL + 40)
    ajarmap.shaped(th, SHOP, clip(pools(lamps_shop, lt, ((96, 12), (64, 28))), SHOP)
                   + clip(pools(FITTINGS, lt, ((96, 20), (64, 40), (32, 64))), SHOP) + [
        ((x - 8, y - 8, x + 8, y + 8), dict(ctex="AJLITE")) for x, y in FITTINGS] + [
        (WEST_BENCH, bench), (MID_BENCH, bench), (SOUTH_BENCH, bench),
        (RACKS, dict(ftex="AJWOOD", side=RACK, floor=BL + 112)),
        (GEARBOX, dict(floor=BL + 64, side="AJ28DGB", ftex="AJTRIMF")),
        # on the benches, as small bodies: vices at their front edges, toolboxes, a tray of parts
    ] + [(r, dict(floor=BL + 40 + h, side=sd, ftex=tp)) for r, h, sd, tp in (
        ((1640, 1952, 1656, 1968), 14, "AJ28DVC", "AJTRIMF"), ((1616, 2032, 1648, 2048), 12, "AJ28DTX", "AJ28DTF"),
        ((1768, 2024, 1784, 2040), 14, "AJ28DVC", "AJTRIMF"), ((1800, 1992, 1840, 2008), 6, "AJ28DPT", "AJ28DHF"),
        ((2000, 1880, 2016, 1896), 14, "AJ28DVC", "AJTRIMF"), ((2080, 1864, 2112, 1880), 12, "AJ28DTX", "AJ28DTF"))] + [
        (STOVE, dict(floor=BL + 48, side="AJ28DST", ftex="AJ28DSF")),
        (FLUE, dict(floor=SHOP_C, side="AJ28DFP", ftex="AJ28DSF")),
        (TYRES, dict(floor=BL + 32, side="AJ28DTY", ftex="AJ28DTT")),
    ], floor=BL, ceil=SHOP_C, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    # NOW: the north half under the sky, the roof fallen in; heaps of it; the benches broken; the racks down
    lt = LIGHT["shop"][NOW]
    wreck = dict(ftex="AJWOOD", side="AJ28DWR")
    ajarmap.shaped(nw, SHOP, [
        ((sx1, 2032, sx2, sy2_), dict(ceil=BL + SKY_H, ctex="F_SKY1", light=lt + 24)),
        ((1664, 2064, 1760, 2192), dict(ftex=WEEDS)), ((1952, 2080, 2064, 2192), dict(ftex=WEEDS)),
        ((1760, 2160, 1952, 2192), dict(ftex=WEEDS_THICK)),
        (WEST_BENCH, dict(wreck, floor=BL + 24)), (MID_BENCH, dict(wreck, floor=BL + 40)),
        (SOUTH_BENCH, dict(wreck, floor=BL + 32)),
        ((1880, 1984, 1952, 2048), dict(floor=BL + 44, ftex=RUBBLE, side=RUBBLE)),               # roof fallen on it
        ((1896, 1992, 1944, 2040), dict(floor=BL + 64, ftex=RUBBLE, side=RUBBLE)),
        ((sx1, 2128, sx1 + 112, sy2_), dict(floor=BL + 16, ftex=ROCK_FLAT, side=BRICK)),          # the fallen roof
        ((sx2 - 112, 2112, sx2, sy2_), dict(floor=BL + 24, ftex=ROCK_FLAT, side=BRICK)),
        (RACKS, dict(ftex=ROCK_FLAT, side=RACK, floor=BL + 24)),
        (STOVE, dict(floor=BL + 48, side="AJ28DSR", ftex="AJ28DSG")),
        (slab((1776, 2104), (1848, 2176), 16), dict(floor=BL + 60, side="AJ28DBM", ftex="AJWOOD")),   # a beam on it
        (slab((1688, 2048), (1744, 2104), 16), dict(floor=BL + 12, side="AJ28DBM", ftex="AJWOOD")),   # beams down
        (slab((2080, 2048), (2144, 2112), 16), dict(floor=BL + 12, side="AJ28DBM", ftex="AJWOOD")),
        (TYRES, dict(floor=BL + 16, side="AJ28DTZ", ftex="AJ28DTU")),
    ], floor=BL, ceil=SHOP_C, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    # the pictures, sized to their walls, at the same spots at both times (256 high, laid from the floor: the shop is
    # 160 high THEN, NOW 256 where its roof is gone)
    for a, b, then_tex, now_tex in (((sx1, 2112), (sx1, 1984), "AJ28DTB", "AJ28DTO"),       # the tool board, west
                                    ((1696, sy1_), (1824, sy1_), "AJ28DJB", "AJ28DJN"),     # the job board, south
                                    ((2096, sy2_), (2064, sy2_), "AJ28DCL", "AJ28DCS")):    # the calendar, north
        for c, tx in ((th, then_tex), (nw, now_tex)):
            c.cut(a, b)
            c.line(a, b, mid=tx, dontpegbottom=True)
    # THEN the door from the back lane, locked for the night (AjarThenLocked); NOW the breach
    dx1, dx2 = SHOP_DOOR
    th.room((dx1, sy2_, dx2, by1), floor=BL, ceil=BL, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
            light=LIGHT["back"][THEN])
    for y in (sy2_, by1):
        th.line((dx1, y), (dx2, y), special=130, args=(LOCKED_TID,), playeruse=True, repeatspecial=True, exact=True)
    for xx in (dx1, dx2):
        th.line((xx, sy2_), (xx, by1), mid="AJTRIM", dontpegbottom=True)
    kx1, kx2 = BREACH
    nw.room((kx1, sy2_, kx2, by1), floor=BL + 8, ceil=BL + SKY_H, ctex="F_SKY1", wall=BRICK, ftex=ROCK_FLAT,
            light=LIGHT["back"][NOW])
    # frame F: 106 NOW (the lodger's), 126 THEN
    t.frame(F_MOUTH[0], F_MOUTH[1], (0, -1), F, floor=BL, only=(NOW, THEN))
    ajarmap.door(m, YELLOW, *th.P(YELLOW_AT), angle=180)
    for x, y in ((1632, 2096), (1856, 2016)):
        th.thing(x, y, TECHLAMP)                                                 # on the benches
    th.thing(2048, 1880, TECHLAMP)

    # =========================================================================================================
    # YELLOW's far side: THEN in the yard's south wall under the porch (MAP22's), NOW a recess choked with the fallen
    # wall, a few steps deep, closed
    # =========================================================================================================
    cx1, cy1, cx2, cy2 = CHOKED
    # (the second version: the yard's own brick broken down, AJ28DRU, not Doom's stone; daylight through a gap over
    # the heap at the back)
    ajarmap.fitted(nw, CHOKED, [
        ((cx1 + 24, cy2 - 48, cx2 - 24, cy2 - 32), dict(ceil=D + 240, ctex="F_SKY1", light=LIGHT["choked"] + 64)),
        ((cx1, cy2 - 32, cx2, cy2), dict(floor=D + 64, ftex=RUBBLE, side=RUBBLE)),          # the fallen wall
        ((cx1, cy1, cx1 + 24, cy2 - 32), dict(floor=D + 40, ftex=RUBBLE, side=RUBBLE)),
        ((cx2 - 24, cy1, cx2, cy2 - 32), dict(floor=D + 32, ftex=RUBBLE, side=RUBBLE)),
    ], floor=D, ceil=D + 112, wall=BRICK, ftex=RUBBLE, ctex=ROCK_FLAT, light=LIGHT["choked"])

    # =========================================================================================================
    # THE YARD AT NIGHT (THEN only): MAP22's, moved by (2176, 704); dark, its lamps and the bench lamp lit; no tag, no
    # clocked door; the stand in the pocket behind bus B; the bus gate down; the wicket chained ajar
    # =========================================================================================================
    lt = LIGHT["yard"]
    lamps_yard = [Y((-488, 968)), Y((-440, 568)), Y((472, 968))]
    buses = dict(ftex="AJQRF", side="AJEUS", floor=D + ajarmap.BUS_H)
    yard_feats = [(BUS_A, buses), (BUS_B, buses), (BENCH, dict(WOOD, floor=D + 48)),
                  (PORCH, dict(ceil=D + 128, ctex="AJBOARD", lift=D + 128 - 512)),
                  (FITTERS_BENCH, dict(ftex="AJWOOD", side="AJWOOD", floor=D + 40))]
    # the joining's two lamps (their pools drawn so that no edge cuts YELLOW's far side, the gate, its lever, the
    # wicket or the stand's rail: the grid of fitted() runs across the whole yard): by the north wall west of the
    # depot's bench, between bus A and the pocket; by the south wall between the gate's lever and the wicket
    LAMP_N, LAMP_S = (2080, 1664), (2552, 1280)
    lamp_pools = [((2048, 1568, 2304, 1696), dict(light=lt + 24)), ((2240, 1600, 2304, 1696), dict(light=lt + 48)),
                  ((1984, 1552, 2144, 1696), dict(light=lt + 25)), ((2016, 1600, 2144, 1696), dict(light=lt + 50)),
                  ((2048, 1632, 2112, 1696), dict(light=lt + 80)),
                  ((2496, 1248, 2608, 1408), dict(light=lt + 25)), ((2496, 1248, 2608, 1344), dict(light=lt + 50)),
                  ((2512, 1248, 2592, 1312), dict(light=lt + 80)),
                  ((2304, 1632, 2624, 1696), dict(light=lt + 56))]      # the pocket behind bus B, under the stand's lamp
    # (the second version: the pocket +40 -> +56, and first in the list the way to it from YELLOW's far side lit,
    # between the buses and at the pocket's mouth, so that the eye is led to the stand's corner)
    ajarmap.fitted(th, YARD, yard_feats + clip(pools(lamps_yard, lt, MAP10_POOLS), YARD) + lamp_pools, floor=D,
                   ceil=512, ctex="F_SKY1", wall=BRICK, ftex=FLOOR, light=lt)
    t.far(FAR[0], FAR[1], (0, -1), YELLOW, floor=D, after=False, side=False)       # 204 NOW, 224 THEN
    th.line(FAR[0], FAR[1], upper=BRICK, dontpegtop=True)
    nw.line(FAR[0], FAR[1], upper=BRICK, dontpegtop=True)
    # the stand (night.zs NightStand) in a notch of the north wall, so that the pocket stays 64 deep
    x1, x2, sy = STAND
    th.room((x1, sy, x2, sy + NOTCH), floor=D, ceil=D + 96, wall=BRICK, ftex=FLOOR, ctex="AJLITE", light=lt + 80)   # lit from above
    th.line((x1, sy), (x2, sy), mid="AJNSTR", blocking=True, dontpegbottom=True, midboth=True,
            midscale=(128 / (x2 - x1), 1), special=130, args=(STAND_TID,), playeruse=True, repeatspecial=True)
    for xx in (x1, x2):
        th.line((xx, sy), (xx, sy + NOTCH), mid="AJNSTS", dontpegbottom=True)
    th.thing(*STAND_AT, STAND_T, id=STAND_TID, angle=270)
    # the first-aid post, shut for the night (MAP22's niche, its roll shutter down; the handle says it is locked)
    a, b = POST
    sill, top = D + 40, D + 120
    nook = dict(floor=sill, light=lt - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    th.sector([a, b, (b[0], b[1] + 4), (a[0], a[1] + 4)], ceil=top, wall="AJTRIM", **nook)
    th.sector([(a[0], a[1] + 4), (b[0], b[1] + 4), (b[0], b[1] + 12), (a[0], a[1] + 12)], ceil=sill, wall="AJ22FS",
              **nook)
    th.sector([(a[0], a[1] + 12), (b[0], b[1] + 12), (b[0], b[1] + 32), (a[0], a[1] + 32)], ceil=top, wall="AJTRIM",
              **nook)
    for p in (a, b):
        th.line((p[0], p[1] + 4), (p[0], p[1] + 12), mid="AJTRIM")
    th.line(a, b, upper="AJ22FD", lower=BRICK, dontpegtop=True, dontpegbottom=True)
    th.cut(*POST_HANDLE)
    th.line(*POST_HANDLE, mid="AJ22HD", exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
            repeatspecial=True)
    # the bus gate (x 2304..2432): its leaf down at the lane's mouth, the steps behind it, its lever "locked"
    gx1, gx2 = GATE
    th.room((gx1, 1152, gx2, 1168), floor=0, ceil=0, wall="AJ22GS", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    for y1, y2, f in ((1168, 1184, 16), (1184, 1200, 32), (1200, 1248, D)):
        th.room((gx1, y1, gx2, y2), floor=f, ceil=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    for xx in GATE:
        th.line((xx, 1152), (xx, 1168), mid="AJTRIM")
    th.line((gx1, 1248), (gx2, 1248), upper=BRICK, dontpegtop=True)
    th.cut(*GATE_LEVER)
    th.line(*GATE_LEVER, mid="AJ22GL", exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
            repeatspecial=True)
    # the wicket: chained ajar, a squeeze at the yard's side (empty hands only), then MAP22's passage with the guard
    # across it (while anything of another time lives in the shop or the yard: map28depot.zs), out to the lane's porch
    # 48 down (out only)
    wx1, wx2 = WICKET
    ajarmap.squeeze(m, th.P((wx2 - 8, 1248)), th.P((wx1 + 8, 1248)), (0, -1), D)
    th.room((wx1, GUARD_Y, wx2, 1232), floor=D, ceil=D + 96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    th.room((wx1, 1152, wx2, GUARD_Y), floor=D, ceil=D + 96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    th.line((wx1, GUARD_Y), (wx2, GUARD_Y), id=GUARD_ID, special=130, args=(WICKET_TID,), playeruse=True,
            repeatspecial=True)
    th.thing((wx1 + wx2) / 2, GUARD_Y + 8, VOICE_T, id=WICKET_TID, args=(1,))
    th.line((wx1 + 8, 1248), (wx2 - 8, 1248), upper=BRICK, dontpegtop=True)
    for p, q in (((wx1, 1248), (wx1 + 8, 1248)), ((wx2 - 8, 1248), (wx2, 1248))):
        th.cut(p, q)
    # lamps, the bench lamp, the fitters' kit (MAP22's decor, town.zs, look 1)
    for p in lamps_yard[:2] + [LAMP_N, LAMP_S]:
        th.thing(*p, LAMP)
    th.thing(*lamps_yard[2], TECHLAMP)
    for p in (Y((472, 916)), Y((-280, 962))):
        th.thing(*p, 20223, args=(1,))

    # =========================================================================================================
    # THE LANE AT NIGHT (THEN only): the step down under the DEPOT porch; either way along it, the end
    # =========================================================================================================
    lt = LIGHT["lane"]
    lx1, ly1, lx2, ly2 = LANE
    lamps_lane = [Y((616, 424)), (1696, 1120), (3232, 1120)]
    # the joining's three along the south wall (the middle one's pool small: none of its edges cuts the gate's leaf
    # or the porch)
    lamps_south = [(1888, 912), (2960, 912)]
    LAMP_MID = (2520, 912)
    seats = [(YB((-192, 304, -64, 336)), dict(ftex="AJQBE", side="AJQBE", floor=16)),
             (YB((64, 304, 192, 336)), dict(ftex="AJQBE", side="AJQBE", floor=16)),
             (LANE_PORCH, dict(ceil=128, ctex="AJBOARD", wall=BRICK))]
    edges = [lx1, EXITS[0], EXITS[1], lx2]
    for xa, xb in zip(edges, edges[1:]):
        box = (xa, ly1, xb, ly2)
        lit = pools(lamps_lane + lamps_south, lt, MAP10_POOLS) + pools([LAMP_MID], lt, ((64, 25), (32, 60)))
        ajarmap.fitted(th, box, clip(seats + lit, box), floor=0, ceil=ajarmap.BUS_H, ctex="F_SKY1",
                       wall=FENCE, ftex=PAVE, light=lt)
    for xx in EXITS:
        th.line((xx, ly1), (xx, ly2), special=243, playercross=True)
    # (the second version) the depot's wall on the lane's north side along the yard (the porch, the gate's leaf and
    # the wicket keep their own lines); at either end the lane runs out between its fences into a street of the town
    # at night: house fronts with lit windows across it, street lamps (a view: past the exit lines)
    for a, b in (((lx1, ly2), (GATE[0], ly2)), ((GATE[1], ly2), (wx1, ly2)), ((wx2, ly2), (LANE_PORCH[2], ly2))):
        th.line(a, b, mid=BRICK)
    for street, front, out in ((WEST_STREET, WEST_STREET[0], -1), (EAST_STREET, EAST_STREET[2], 1)):
        town(th, street, front, out)
    px1, py1, px2, py2 = LANE_PORCH
    for p, q in (((px1, py1), (px2, py1)), ((px2, py1), (px2, py2)), ((px1, py2), (px1, py1))):
        th.line(p, q, upper="AJQDF", exact=True)
    th.line((wx1, 1152), (wx2, 1152), lower=BRICK, upper="AJTRIM")
    for p in lamps_lane + lamps_south + [LAMP_MID]:
        th.thing(*p, LAMP)

    # =========================================================================================================
    # THE THINGS: the night's supplies THEN, NOW's company and supplies, the lodger in F
    # =========================================================================================================
    for x, y, kind in ((1520, 2568, 2049), (1552, 2568, 2048), (1712, 2568, 2046), (1744, 2568, 2012),
                       (2192, 2240, 2018)):     # (the second version: off the porters' stack, beside it)
        th.thing(x, y, kind)                                         # THEN, in the back lane: before he goes NOW
    for x, y, kind in ((2624, 2072, 8), (2656, 1952, 2012), (2704, 1952, 2011), (2760, 2072, 2049)):
        th.thing(x, y, kind)                                         # the night shelter (the secret)
    for x, y, kind in ((1704, 1904, 2012), (1736, 1904, 2011), (2000, 2112, 2049), (2064, 2112, 2046),
                       (1680, 2080, 2008)):
        nw.thing(x, y, kind)                                         # the ruin
    nw.thing(2832, 2400, 2018)                                       # the den: armour
    # NOW: the den's company, out in the back lane (LINE 4 stands open NOW at a quarter to noon), and in the den
    for x, y, kind, ang in ((1600, 2336, 3001, 0), (1704, 2464, 3001, 0), (1960, 2560, 3001, 270),
                            (1792, 2288, 9, 0), (2096, 2512, 9, 180), (1880, 2336, 3002, 0), (2064, 2336, 3002, 180),
                            (2000, 2432, 65, 180), (1680, 2392, 69, 0)):
        nw.thing(x, y, kind, angle=ang)
    for x, y, kind, ang in ((2720, 2368, 3001, 180), (2800, 2448, 3001, 180), (2656, 2288, 3004, 90),
                            (2840, 2272, 58, 180)):
        nw.thing(x, y, kind, angle=ang)
    # the ruin's company, and the lodger in F (enemies.zs: asleep till he is within 320; frame 106 alone)
    for x, y, kind, ang in ((1712, 1968, 3001, 90), (2056, 2016, 3001, 90), (1944, 2128, 3002, 90),
                            (2072, 1936, 65, 135), (1760, 2160, 66, 270)):
        nw.thing(x, y, kind, angle=ang)
    nw.thing(1888, 1952, 20005, angle=90, args=(320, F))
    # the den's look NOW: what the company left
    for x, y, kind in ((2624, 2296, 24), (2760, 2320, 10), (2700, 2440, 12), (2840, 2360, 15)):
        nw.thing(x, y, kind)
    # the depot THEN: one "Locked for the night." for all its locked doors
    t.locked(1904, 2240, LOCKED_TID)

    # =========================================================================================================
    # THEN's sky: MAP07's stars (the transfer line above); every sky sector of stage 3 THEN takes the tag
    # =========================================================================================================
    return MEASURE


def sky(m, first_sector, then_y):
    """THEN's sky sectors made since `first_sector` take SKY_TAG (the transfer)."""
    n = 0
    for s, poly in zip(m.sectors[first_sector:], m.polys[first_sector:]):
        if s["ctex"] == "F_SKY1" and min(p[1] for p in poly) > then_y:
            if not s["id"]:
                s["id"] = SKY_TAG
            else:
                s["raw"] = dict(s["raw"], moreids=str(SKY_TAG))
            n += 1
    return n
