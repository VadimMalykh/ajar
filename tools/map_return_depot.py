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
three lines by the clock, night.zs, with this level's hours: AjarNight.FACES and PLATES[7]; the FITTERS bay 105 / 125
the clocked door's alone since 2026-12-10, as the porters' bay), the fitters' shop (THEN locked, frame F 106 / 126 and
PINK in it, and behind a partition with a roller shutter and a barred window the leaf store: YELLOW in for fitting,
the shutter's chain, J 130 (THEN alone, PINK's alone), PINK's far side 226; NOW a ruin with company and a lodger in
F, the partition rubble, PINK's far side 206 in a corner choked by the fallen roof; a second company NOW at YELLOW's
first taking: the leaf store, 2026-12-10, PLAN.md "MAP28: the leaf store, as built (2026-12-10)"), the den and the
night shelter behind the halt's lines, YELLOW's far side (THEN the yard's south wall under the porch, NOW a choked recess), MAP22's yard at
night with the stand (THEN only); then the last part, MAP22's lane and square at night with the bus, the line office,
the night room and MAP05's station (THEN only: tools/map_return_square.py, its second version "The last bus" by the
clock, 2026-12-09: thing ids and tags 2964, 2967..2977).

The dressing of 2026-12-11 (tools/dress28.py): the back lane THEN at 132 under five lamps and the halt's lantern, their
pools in steps of 10 (BACK_RINGS, LANTERN_RINGS); the yard's stand a body, two trestles and a rail in its notch
(dress28.rest; its 3D floors tagged REST_TAGS 2897, 2898, their control sectors at REST_CONTROLS).
"""
import sys

import ajarmap
import dress28
import look28
import map_return_houses
import map_return_square
import pinkyard22
import square22
from ajarmap import PINK, YELLOW
from ajarthen import CLOCK_ONLY, CLOCK_TRIM, NOW, THEN, heights

# === the numbers of stage 3 (thing ids, sector tags, cause ids 2950..2999; DoomEdNums 20400..20409) ===============
# (the leaf store, 2026-12-10: 2980 the shutter's sector tag, 2981 its chain's voice, 2982 the shutter's voice; frame 130;
# far sides 206 / 226. No new DoomEdNum: the voices are Map28DepotVoice 20403, args[0] 8 the shutter, 9 the chain)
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
# (the leaf store, 2026-12-10: since then the FITTERS bay takes the clocked door only, at both times, as the porters'
# bay does; F stays plain. tools/puzzle28.py, store_report S7: with the store and a plain bay, PINK carried NOW through
# the clocked door in F reached the bay THEN, opened a second way into the store, and YELLOW in the bay opened the
# yard: PINK went on the stand and the clocked door stayed in F)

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
YELLOW_AT = (2152, 2112)                # THEN YELLOW leans against the store's east wall (in for fitting)
# --- the leaf store (2026-12-10, task map28-store; PLAN.md, "MAP28: the leaf store, as built (2026-12-10)") ---------
# THEN the shop's east end is the fitters' leaf store behind a partition (x 2032..2040): a roller shutter in it (its
# chain on the store's side, map28depot.zs), a barred window beside it; YELLOW leans in the store, PINK in the shop;
# PINK's far side (226) in the store's south wall, the store's frame J (130, THEN alone, PINK's alone) in its east wall.
# NOW the partition is a line of rubble a man steps over, and PINK's far side (206) opens into a corner of the ruin
# choked by the fallen roof.
STORE = (2040, 1856, 2176, 2192)        # THEN: the leaf store
SHOP_W = (1600, 1856, 2032, 2192)       # THEN: the shop's part west of the partition
PARTITION = (2032, 2040)                # its x
SHUTTER_Y = (2064, 2160)                # the roller shutter in the partition (96 wide), its y
WINDOW_Y = (1872, 2032)                 # the barred window beside it (a sill of 40, a head of 120)
STORE_PLATE_Y = (2032, 2064)            # the store's plate on the shop's face, between the window and the shutter
CHAIN_Y = (2160, 2192)                  # the shutter's chain on the store's face of the partition
SHUTTER_TAG, CHAIN_TID, SHUTTER_TID = 2980, 2981, 2982     # the shutter's sector; the chain's voice; the shutter's
SHUTTER_OPEN = 112                      # the shutter's head once up, over the floor
STORE_VOICE = {"shutter": 8, "chain": 9}                   # map28depot.zs Map28DepotVoice args[0] (6, 7: map28-lines)
J = 130                                 # the store's frame (THEN alone), PINK's alone (ajar.zs args[4] 5)
J_MOUTH = ((2176, 1952), (2176, 1888))  # in the store's east wall, looking west
PINK_FAR = ((2056, 1856), (2120, 1856)) # PINK's far side in the store's south wall, out south (226 THEN, 206 NOW)
PINK_AT = (1760, 2168)                  # THEN PINK leans against the shop's north wall, west of its door
POCKET = (2048, 1856, 2128, 1904)       # NOW: the choked corner PINK's far side opens into
AMBUSH_KINDS = ((3001, (1720, 1880)), (3001, (1800, 1890)), (3001, (1976, 1936)), (3001, (1980, 2100)),
                (3002, (1730, 1946)), (3002, (2000, 2160)), (69, (1880, 2096)), (66, (2096, 2140)))
# (NOW, the ruin about F: the second company, when YELLOW is first taken, ajarmap.ambush cause 10 + YELLOW)
# --- (the leaf store's end) ---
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
# the light of their faces that a lamp's pool crosses (ajarmap.parked_bus): the mean of what the pools gave them
BUS_LIT = dict(A=dict(west=146, east=147, north=158), B=dict(west=162, east=168))
BENCH = YB((-64, 928, 64, 992))         # the depot's other bench
PORCH = YB((-64, 544, 64, 608))         # over YELLOW's far side
FITTERS_BENCH = YB((320, 944, 512, 992))
FAR = (Y((-32, 544)), Y((32, 544)))     # YELLOW's far side, in the south wall, out south
GATE = (Y((128, 448))[0], Y((256, 448))[0])     # the bus gate's x (its leaf at the lane's side, y 1152..1168)
GATE_LEVER = (Y((256, 544)), Y((320, 544)))
WICKET = (Y((432, 544))[0], Y((496, 544))[0])   # the wicket's passage x (y 1152..1248)
GUARD_Y = 1216                          # the guard across the wicket's passage, past its squeeze (y 1232..1248)
POST = tuple(map(Y, square22.DEPOT_POST))   # the first-aid post's niche (shut) in the east wall
POST_HANDLE = tuple(map(Y, square22.DEPOT_POST_HANDLE))
STAND = (2376, 2488, 1696)              # the stand's rail: x from, x to (8 in from the fitters' bench), y
REST_TAGS = (2897, 2898)                 # the rest's 3D floors (dress28.rest): the rail's, the stretchers'
REST_CONTROLS = (7808, 512)             # ... their control sectors, in the map's own coordinates, east of everything
STAND_AT = (2432, 1690)                 # where a door on it leans, facing south: MAP22's (256, 966) on the rail
NOTCH = 24
LANE_PORCH = YB((416, 384, 512, 448))   # the DEPOT porch over the wicket's foot
CHOKED = (2112, 1248, 2240, 1344)       # NOW: YELLOW's far side opens into this, choked with the fallen wall

# === the looks (MAP22's names; THEN is dark, lamps lit) ===========================================================
BRICK, FENCE, PAVE, FLOOR = "AJQB", "AJQF", "AJQAS", "AJQOC"
# the yard THEN wears what MAP22 writes there THEN (its look 1, Working Day: tools/look22.py; read from MAP22's built
# map, 2026-12-09): the depot's brick over its floor (DB, F 48), its floor, the buses' roofs, the benches' wood, the
# first-aid post's plate and handle and the gate's lever drawn on that brick (FD, HD, GL). Until 2026-12-09 it wore the
# plain names (AJQB, AJQOC, ...), which MAP22 shows NOW only
YARD_BRICK, YARD_FLOOR = "AJJ1DB0", "AJJ1OC"
ROCK, ROCK_FLAT = "TANROCK2", "RROCK09"
RUBBLE = "AJ28DRU"                      # the yard's sand-lime brick fallen (tools/gfx_return_depot.py)
NIGHT_SKY = "AJ7SKY"
SLATS = {NOW: "AJNSHN", THEN: "AJNSHT"}
LIGHT = {"low": 80, "back": {THEN: 132, NOW: 184}, "shop": {THEN: 112, NOW: 152}, "stop": {THEN: 136, NOW: 120},
         "shelter": {THEN: 152, NOW: 136}, "yard": 144, "lane": 144, "choked": 128}
# (the dressing, 2026-12-11: the back lane THEN 120 -> 132, its pools in steps of 10 (BACK_RINGS), a fifth lamp)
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
LAMPS_BACK = [(1488, 2256), (1464, 2568), (1776, 2240), (1912, 2568),  # by the squeeze stair, by the drop, by the
              (2144, 2568)]                                             # shop's door, at the bench's end (the north wall);
                                                                        # the lane's NE corner (the dressing, 2026-12-11)
# the lamps' pools THEN (the dressing, 2026-12-11; dress28.glow: where two meet, the brighter): six rings, each 10
# brighter than the one round it, so that no band shows on a wall; the halt's lantern the same, smaller
BACK_RINGS = [(176, 10), (144, 20), (112, 30), (80, 40), (56, 50), (32, 60)]
LANTERN_RINGS = [(128, 10), (104, 20), (80, 30), (60, 40), (40, 50), (24, 60), (12, 70)]
LANTERN = ((HALT_X, 2416), (HALT_X, 2384))      # the halt's lantern, on the wall between FITTERS and the winder
LANTERN_TEX = {"THEN": "AJ28DLW", "NOW": "AJ28DLX"}
GRATE = {"THEN": "AJ28DGR", "NOW": "AJ28DGS"}
WEEDS, WEEDS_THICK = "AJ28DWE", "AJ28DWF"


# --- the back lane's bodies, each face one whole picture (2026-12-26, "MAP28: the walk's mends": the pictures of 64 were
# cut by faces of 48, 80 and 32 and began anew at the lane's middle line and at the pools' edges): the pictures are
# tools/gfx_return_mends.py's, each drawn to its face; back_faces() lays each on its body's edge from the edge's own end
# over every cut (udmf's exact="lower"). (a body's box, its long faces' picture, its ends')
STACK, SMALL = (1576, 2544, 1656, 2592), (1656, 2560, 1688, 2592)       # the porters' stack; the low crate beside it
PARCELS, HEAP_NOW = (1584, 2552, 1632, 2592), (1656, 2552, 1712, 2592)  # THEN on the stack; NOW fallen beside it
BARROW, ON_BARROW = (1816, 2376, 1880, 2424), (1824, 2384, 1872, 2416)  # the barrow, the crate on it
HANDLES = ((1880, 2376, 1912, 2384), (1880, 2416, 1912, 2424), (1904, 2384, 1912, 2416))     # THEN its two shafts, the bar
FALLEN = (1880, 2376, 1912, 2424)                                       # NOW the crate fallen where the handles were
PALLET = (2100, 2208, 2172, 2256)       # (4 wider at each end than the drums on it, 2026-12-26: a drum's face was in
                                        # line with the pallet's end and ran down it to the ground)
DRUMS = (ajarmap.octagon(2104, 2216, 2136, 2248, 8), ajarmap.octagon(2136, 2216, 2168, 2248, 8))
BIN = ajarmap.octagon(2120, 2256, 2152, 2288, 8)
WAIT_BENCH = (1760, 2560, 1888, 2592)
FACES = {
    THEN: [(STACK, "AJ28M1T", "AJ28M2T"), (SMALL, "AJ28M3T", "AJ28M3T"), (PARCELS, "AJ28M6T", "AJ28M7T"),
           (BARROW, "AJ28M8T", "AJ28M9T"), (ON_BARROW, "AJ28M4T", "AJ28M5T"), (PALLET, "AJ28MPT", "AJ28MQT"),
           (WAIT_BENCH, "AJQBE", "AJQBE")],
    NOW: [(STACK, "AJ28M1N", "AJ28M2N"), (HEAP_NOW, "AJ28M6N", "AJ28M7N"), (BARROW, "AJ28M8N", "AJ28M9N"),
          (ON_BARROW, "AJ28M4N", "AJ28M5N"), (FALLEN, "AJ28MAN", "AJ28MBN"), (PALLET, "AJ28MPN", "AJ28MQN"),
          ((1760, 2560, 1824, 2592), "AJQBE", "AJQBE"), ((1824, 2560, 1888, 2592), "AJQBE", "AJQBE")]}
ROUND = {THEN: [(DRUMS[0], "AJ28MDT"), (DRUMS[1], "AJ28MDT"), (BIN, "AJ28MCT")],
         NOW: [(DRUMS[0], "AJ28MDN"), (DRUMS[1], "AJ28MDN"), (BIN, "AJ28MCN")]}
HANDLE_TAG = 2983                       # THEN the barrow's handles: a 3D floor HANDLE_Z over the lane (as the door rest's
HANDLE_Z = (22, 28)                     # rail: solid, nobody passes under or over), its control sector after the rest's


def back_faces(c):
    """The pictures of the back lane's bodies, each face's whole (see FACES); a round body's runs on round it, from the
    west end of its south face: the label faces north, into the lane."""
    laid = {}
    for (x1, y1, x2, y2), face, end in FACES[c.when]:
        for a, b, tex in (((x1, y1), (x2, y1), face), ((x1, y2), (x2, y2), face),
                          ((x1, y1), (x1, y2), end), ((x2, y1), (x2, y2), end)):
            if a[1] == b[1] and a[1] in (BACK[1], BACK[3]):
                continue                                                        # (against the lane's wall)
            if (a, b) == ((SMALL[0], SMALL[1]), (SMALL[0], SMALL[3])) and c.then:
                continue                                                        # (part of the stack's end)
            if now_shared(c, a, b, end):
                continue
            laid[a, b] = tex
    for (a, b), tex in laid.items():
        c.line(a, b, lower=tex, exact="lower")
    for poly, tex in ROUND[c.when]:
        i = min(range(8), key=lambda k: (poly[k][1], poly[k][0]))               # the south face's west end
        ring = poly[i:] + poly[:i]
        if ring[1][1] != ring[0][1]:
            ring = [ring[0]] + ring[:0:-1]
        u = 0.0
        for a, b in zip(ring, ring[1:] + ring[:1]):
            c.line(a, b, lower=tex, exact="lower", lowerx=round(u, 3))
            u += ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def now_shared(c, a, b, tex):
    """NOW two edges that two bodies share: the picture is the higher one's (the stack's over the parcels' heap, the
    fallen crate's over the sunk barrow)."""
    return c.now and (tex == "AJ28M7N" and a[0] == HEAP_NOW[0] or tex == "AJ28M9N" and a[0] == b[0] == BARROW[2])


def handles_control(m, at):
    """The barrow's handles' 3D floor (HANDLE_TAG), its control sector at `at` (the map's own coordinates), as
    dress28.rest_controls."""
    x, y = at
    m.sector([(x, y), (x + 64, y), (x + 64, y + 64), (x, y + 64)], floor=BL + HANDLE_Z[0], ceil=BL + HANDLE_Z[1],
             light=LIGHT["back"][THEN], wall="AJ28MHT", ftex="AJWOOD", ctex="AJWOOD")
    m.line((x, y), (x, y + 64), special=160, args=(HANDLE_TAG, 1, 1, 255), dontdraw=True)
    for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
        m.line(p, q, dontdraw=True)


# --- the ruin's rubble (2026-12-26, "MAP28: the walk's mends"): the fallen walls and roof as heaps, made as the goods
# cellar's (map_return_hill.heap_pieces: ragged convex pieces laid over one another), not as boxes of one picture. In the
# order they are laid: (what, height over the ground, outline). What: B / C broken masonry in lumps, D mortar dust and
# splinters (their faces AJ28MRB, AJ28MRC, AJ28MRD; tops AJ28MRT, W with weeds AJ28MRW), each only where it is higher than
# what is there; "roof" the ceiling hangs down to that height (its edge the rafters', AJ28MBM); "beam" a roof
# timber lying on whatever is under it, that much higher; "shut" the core, closed from the
# floor to the rafters. The rule of the heights: what shut a way shuts it still (a rise over 24 at every heap that was no
# way up before: 12 to 38, 54 to 84 to 108 at the corner), the partition's line is stepped over as before (8, 16, 22),
# the roof slabs' heaps too, and the ground under every monster and pick-up of the ruin is level as it was.
RUIN = [
    # the partition's line, x 2032..2040, from the corner to the breach
    ("D", 8, [(2021, 1932), (2030, 1926), (2049, 1930), (2052, 1990), (2046, 2046), (2026, 2050), (2018, 1996)]),
    ("D", 8, [(2024, 2044), (2048, 2040), (2053, 2092), (2049, 2150), (2028, 2152), (2019, 2100)]),
    ("D", 8, [(2026, 2146), (2050, 2142), (2051, 2192), (2025, 2192), (2024, 2170)]),
    ("B", 16, [(2027, 1934), (2042, 1930), (2046, 1972), (2038, 2002), (2028, 1990)]),
    ("C", 16, [(2030, 2012), (2043, 2006), (2046, 2040), (2036, 2062), (2027, 2048)]),
    ("B", 16, [(2028, 2074), (2041, 2070), (2045, 2110), (2036, 2130), (2027, 2112)]),
    ("C", 16, [(2030, 2142), (2044, 2136), (2046, 2172), (2034, 2187), (2027, 2170)]),
    ("C", 22, [(2030, 1944), (2039, 1940), (2042, 1958), (2034, 1966)]),
    ("B", 22, [(2032, 2084), (2040, 2080), (2041, 2098), (2034, 2102)]),
    ("beam", 5, [(2022, 2126), (2028, 2120), (2052, 2144), (2046, 2150)]),
    # the north-west corner: a length of the roof and the wall's head, come down
    ("D", 8, [(1600, 2120), (1650, 2118), (1700, 2134), (1722, 2160), (1718, 2192), (1600, 2192)]),
    ("B", 16, [(1600, 2130), (1640, 2128), (1682, 2144), (1700, 2170), (1696, 2192), (1600, 2192)]),
    ("C", 23, [(1600, 2146), (1630, 2142), (1664, 2160), (1672, 2192), (1600, 2192)]),
    ("W", 30, [(1600, 2166), (1624, 2164), (1640, 2192), (1600, 2192)]),
    ("beam", 6, [(1642, 2128), (1650, 2120), (1690, 2160), (1682, 2168)]),
    # the north-east corner: the same over the racks (level at 24 under the ambusher of (2096, 2140))
    ("D", 12, [(2051, 2126), (2078, 2106), (2130, 2101), (2176, 2104), (2176, 2192), (2052, 2192)]),
    ("B", 24, [(2072, 2116), (2128, 2114), (2176, 2118), (2176, 2192), (2066, 2192), (2066, 2130)]),
    ("C", 34, [(2128, 2126), (2150, 2120), (2176, 2130), (2176, 2160), (2140, 2156)]),
    ("W", 44, [(2146, 2130), (2176, 2136), (2176, 2156), (2154, 2152)]),
    # on the middle bench's east end, and spilt over its end; its front stands clear
    ("D", 10, [(1892, 1978), (1930, 1974), (1960, 1982), (1972, 2010), (1966, 2044), (1940, 2057), (1904, 2054)]),
    ("C", 36, [(1944, 1986), (1959, 1991), (1964, 2014), (1958, 2039), (1944, 2046)]),
    ("B", 46, [(1890, 1986), (1938, 1984), (1954, 1997), (1955, 2030), (1938, 2048), (1896, 2047), (1878, 2020)]),
    ("C", 56, [(1902, 1994), (1932, 1991), (1945, 2008), (1940, 2036), (1910, 2040), (1892, 2018)]),
    ("W", 64, [(1908, 2003), (1928, 2000), (1934, 2022), (1916, 2032)]),
    ("beam", 5, [(1868, 1996), (1874, 1990), (1922, 2038), (1916, 2044)]),
    # the choked corner about PINK's far side: the roof hanging to it, its tiers falling north and west from the core
    # (level at 12 under the chaingunner of (2072, 1952), x 2052..2092, y 1932..1972)
    ("roof", 144, [(2008, 1856), (2176, 1856), (2176, 1990), (2130, 1984), (2050, 1956), (2014, 1922)]),
    ("roof", 128, [(2026, 1856), (2176, 1856), (2176, 1958), (2140, 1952), (2060, 1935), (2030, 1915)]),
    ("D", 6, [(2000, 1904), (2040, 1900), (2040, 1936), (2020, 1938), (2004, 1926)]),
    ("D", 12, [(2046, 1904), (2176, 1904), (2176, 1972), (2140, 1979), (2100, 1982), (2058, 1979), (2040, 1967), (2038, 1930)]),
    ("B", 38, [(2096, 1930), (2124, 1928), (2132, 1956), (2117, 1968), (2099, 1959)]),
    ("C", 42, [(2136, 1930), (2176, 1928), (2176, 1961), (2154, 1965), (2140, 1954)]),
    ("B", 48, [(2010, 1856), (2042, 1856), (2042, 1922), (2028, 1924), (2015, 1898)]),
    ("C", 48, [(2038, 1904), (2074, 1904), (2076, 1924), (2060, 1929), (2042, 1923)]),
    ("D", 58, [(2070, 1904), (2094, 1904), (2093, 1922), (2082, 1927), (2071, 1920)]),
    ("D", 54, [(2088, 1904), (2176, 1904), (2176, 1951), (2156, 1955), (2122, 1949), (2098, 1932)]),
    ("D", 82, [(2019, 1856), (2042, 1856), (2042, 1917), (2031, 1914), (2023, 1890)]),
    ("B", 76, [(2037, 1906), (2066, 1906), (2063, 1919), (2052, 1923), (2040, 1916)]),
    ("C", 90, [(2062, 1906), (2090, 1906), (2084, 1917), (2070, 1920)]),
    ("B", 72, [(2084, 1910), (2110, 1910), (2114, 1931), (2096, 1927)]),
    ("C", 84, [(2106, 1904), (2176, 1904), (2176, 1940), (2152, 1944), (2120, 1935)]),
    ("beam", 6, [(2096, 1922), (2103, 1915), (2160, 1972), (2153, 1979)]),
    ("beam", 6, [(1996, 1872), (2002, 1866), (2034, 1898), (2028, 1904)]),
    ("C", 108, [(2027, 1856), (2042, 1856), (2042, 1912), (2033, 1905)]),
    ("D", 104, [(2044, 1906), (2060, 1906), (2056, 1916), (2047, 1918)]),
    ("B", 114, [(2064, 1906), (2084, 1906), (2078, 1914), (2068, 1916)]),
    ("B", 108, [(2118, 1904), (2176, 1904), (2176, 1929), (2154, 1932), (2130, 1925)]),
    ("beam", 5, [(2126, 1940), (2146, 1920), (2151, 1925), (2131, 1945)]),
    ("C", 120, [(2134, 1904), (2176, 1904), (2176, 1921), (2150, 1924)]),
    ("shut", 0, [(2034, 1856), (2043, 1856), (2045, 1905), (2045, 1911), (2037, 1908)]),
    ("shut", 0, [(2040, 1906), (2092, 1906), (2092, 1911), (2064, 1914), (2041, 1912)]),
    ("shut", 0, [(2090, 1906), (2176, 1906), (2176, 1916), (2150, 1917), (2092, 1911)]),
    ("shut", 0, [(2136, 1856), (2176, 1856), (2176, 1908), (2136, 1908)]),
    # ... and the core's faces on the pocket, stepped back a little from the floor a man stands on
    ("D", 84, [(2042, 1856), (2048, 1856), (2048, 1904), (2044, 1904)]),
    ("B", 70, [(2044, 1904), (2128, 1904), (2128, 1906), (2088, 1908), (2046, 1908)]),
    ("C", 68, [(2128, 1856), (2136, 1856), (2138, 1880), (2137, 1906), (2128, 1907)]),
]
RUIN_FACE = dict(B=("AJ28MRB", "AJ28MRT"), C=("AJ28MRC", "AJ28MRT"), D=("AJ28MRD", "AJ28MRT"), W=("AJ28MRC", "AJ28MRW"),
                 beam=("AJ28MBM", "AJ28MBF"))


SOUTH_WALL_X = 2000                     # the ruin's south wall east of the job board, to PINK's far side: brick


class RuinCells:
    """Stands in for the copy in ajarmap.shaped(): the ruin's cells kept, to be cut into the rubble's pieces."""
    def __init__(self):
        self.cells = []

    def sector(self, poly, **props):
        self.cells.append((list(poly), props))


TIER_LIGHT = ((8, 0), (24, -14), (69, 14), (88, -10), (999, 18))     # (up to this height, so much lighter): a face takes
#                         the light of the tier before it, so that the tiers of one heap read apart


def ruin_laid(c, cells):
    """The ruin's cells cut along RUIN and laid (map_return_hill.heap_pieces), the hanging roof's edges in timber."""
    import map_return_hill

    def lay(what, h):
        side, top = RUIN_FACE.get(what, (None, None))

        def change(p):
            if what == "roof":
                return dict(ceil=BL + h, wall="AJ28MBM") if p["ctex"] != "F_SKY1" and p["ceil"] > BL + h else None
            if what == "shut":
                return dict(floor=SHOP_C, ceil=SHOP_C, ftex="AJ28MRT", ctex="AJ28MRT", side="AJ28MRB")
            if what == "beam":
                return dict(floor=p["floor"] + h, side=side, ftex=top) if p["floor"] < p["ceil"] else None
            return dict(floor=BL + h, side=side, ftex=top) if p["floor"] < BL + h else None
        return change

    def pocket(what, h):                                   # (the pocket's faces lie in the core: open again to the roof)
        side, top = RUIN_FACE[what]
        return dict(floor=BL + h, ceil=BL + 128, ctex="AJBOARD", side=side, ftex=top)
    tiers = {}                                             # a tier's sector in the map: how much lighter it was made
    n = len(RUIN) - 3
    layers = [(o, lay(w, h)) for w, h, o in RUIN[:n]] + [(o, pocket(w, h)) for w, h, o in RUIN[n:]]
    ours = {"AJ28MRT", "AJ28MRW", "AJ28MBF"}
    for poly, props in map_return_hill.heap_pieces(cells, layers=layers):
        li = 0
        if props.get("ftex") in ours and props["ceil"] > props["floor"]:       # every tier's face against the next's
            li = next(li for h, li in TIER_LIGHT if props["floor"] - BL <= h)
            props = dict(props, light=props["light"] + li, raw=dict(props.get("raw") or {}, lightceiling=-li))  # (the roof's own)
        tiers[c.sector(poly, **props)] = li
    walls_even(c, tiers)
    # (the hanging roof's edges show its own `wall`, the rafters'; the ruin's brick walls beside it are said by name)
    x1, y1, x2, y2 = SHOP
    for a, b in (((SOUTH_WALL_X, y1), (PINK_FAR[0][0], y1)), ((PINK_FAR[1][0], y1), (x2, y1)), ((x2, y1), (x2, y2))):
        c.cut(a, b)
        c.line(a, b, mid=BRICK)


ROOF_EDGE = 2032                        # NOW: north of it the ruin is under the sky, 24 lighter than under what is left of the roof
ROOF_FALL = [(ROOF_EDGE - 10 * k, 24 - 4 * k) for k in range(1, 6)]    # on the two walls that run in under it: (down to this y, so much lighter)


def walls_even(c, tiers):
    """The brick walls round the ruin's heaps, and over its roof's edge, in the room's light and not in the tiers' (`tiers`:
    a sector, how much lighter TIER_LIGHT made it; 2026-12-26: a wall stood in stripes from the ground to the sky, 14 darker or
    18 lighter wherever another tier touched it). The day falls off along the two that run in under the roof (ROOF_FALL)."""
    m, before = c.m, c.m.line_hook
    ends = {c.P((x, 0))[0] for x in (SHOP[0], SHOP[2])}
    north, south = c.P((0, ROOF_EDGE))[1], c.P((0, SHOP[1]))[1]
    fall = [(c.P((0, y))[1], up) for y, up in ROOF_FALL]               # (c is moved back before the hook runs)
    for y, _ in ROOF_FALL:
        c.cut((SHOP[0], y), (SHOP[2], y))

    def hook(ld, sides, a, b, si, other, tex):
        if before:
            before(ld, sides, a, b, si, other, tex)
        for key, own, far in (("sidefront", si, other), ("sideback", other, si)):
            if key not in ld:
                continue
            sd, li = sides[ld[key]], tiers.get(own, 0)
            if far is None:
                up = 0
                if a[0] == b[0] and a[0] in ends and south <= min(a[1], b[1]) and max(a[1], b[1]) <= north:
                    up = next((up for y, up in fall if min(a[1], b[1]) >= y), 0)
                if up - li:
                    sd["light"] = up - li
            elif li and sd.get("texturetop") == BRICK:
                sd["light_top"] = -li
    m.line_hook = hook


def body(shape, h, side, top, **k):
    return (shape, dict(floor=BL + h, side=side, ftex=top, **k))


def back_lane(c, lt):
    """The back lane's features for shaped(): THEN its lamps' pools, NOW weeds; the hoist and the trough under the
    low road's mouth; the bench, the porters' stack, the barrow, the drums and the bin (bodies, both times)."""
    now = c.now
    F = []
    if c.then:
        for p in LAMPS_BACK:
            F += dress28.glow(p, [(d, lt + up) for d, up in BACK_RINGS], BACK)
        F += dress28.glow((HALT_X - 16, 2400), [(d, lt + up) for d, up in LANTERN_RINGS], BACK)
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
        F.append(body(WAIT_BENCH, 16, "AJQBE", "AJQBE"))
    # the porters' goods by the drop's foot (the landing and the stair's foot clear): crates, parcels on them, a low
    # one; NOW the crates rotted lower, the parcels a heap beside them
    if now:
        F += [body(STACK, 56, "AJ28DCN", "AJ28DCU"), body(HEAP_NOW, 16, "AJ28DPN", "AJ28DHP")]
    else:
        F += [body(STACK, 64, "AJ28DCR", "AJ28DCT"), body(PARCELS, 88, "AJ28DPK", "AJ28DCT"),
              body(SMALL, 32, "AJ28DCR", "AJ28DCT")]
    # the porters' barrow mid-lane with a crate on it, its handles east; NOW sunk, the crate split, one more fallen
    if now:
        F += [body(BARROW, 20, "AJ28DBY", "AJ28DHG"), body(ON_BARROW, 60, "AJ28DCN", "AJ28DCU"),
              body(FALLEN, 28, "AJ28DCN", "AJ28DCU")]
    else:                                   # (its handles a 3D floor since 2026-12-26: they were solid blocks to the
        F += [body(BARROW, 32, "AJ28DBX", "AJ28DCT"), body(ON_BARROW, 72, "AJ28DCR", "AJ28DCT")]     # ground, the
        F += [(box, dict(id=HANDLE_TAG)) for box in HANDLES]                                         # wheels on them)
    # by LINE 4: two oil drums on a pallet and a dustbin (cover within 128 of the bay's mouth NOW)
    F.append(body(PALLET, 8, "AJ28DCN" if now else "AJ28DCR", "AJ28DCU" if now else "AJ28DCT"))
    F.append(body(DRUMS[0], 60, "AJ28DDN" if now else "AJ28DDR", "AJ28DDU" if now else "AJ28DDT"))
    F.append(body(DRUMS[1], 50 if now else 60, "AJ28DDN" if now else "AJ28DDR", "AJ28DDU" if now else "AJ28DDT"))
    F.append(body(BIN, 58, "AJ28DBO" if now else "AJ28DBN", "AJ28DBK" if now else "AJ28DBL"))
    if now:                                                                     # THEN's lamp by the shop's door, fallen
        F.append(body((1696, 2232, 1784, 2240), 8, "AJ28DLP", "AJTRIMF"))
    return F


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
        c.line(*tt, mid=TIMETABLE[c.when], exact=True)      # (one picture: the ceiling light's pool cuts the wall there)
    for c in (th, nw):
        lt = LIGHT["shelter"][c.when]
        hx1, hy1, hx2, hy2 = SHELTER
        feats = [((2624, hy2 - 32, hx2, hy2), dict(floor=BL + 96, ftex="AJWOOD", side=SHELVES[c.when])),   # shelves
                 ((hx2 - 32, hy1, hx2, hy2 - 32), dict(floor=BL + 96, ftex="AJWOOD", side=SHELVES[c.when])),
                 ((2624, hy1, 2720, hy1 + 40), dict(WOOD, floor=BL + 40))]                            # the bench
        for a, b in (((2624, hy2 - 32), (hx2 - 32, hy2 - 32)), ((hx2 - 32, hy1), (hx2 - 32, hy2 - 32))):
            c.line(a, b, exact="lower")                      # (the shelves' faces whole over the light's cuts)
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


def build(m, t, look=None):
    """Part 3, laid DY north of its numbers (every copy's P() moved while it is built). `look`: tools/look28.py's."""
    for c in t.copies:
        c.dy += DY
    try:
        return _build(m, t, look)
    finally:
        for c in t.copies:
            c.dy -= DY


def _build(m, t, look=None):
    th, nw = t.then, t.now
    MEASURE = []
    m.align |= {"AJQB", "AJQS"}         # the brick and the shelter's steel laid by the world, as gfx_square means them: the
    #                                     walls' courses began anew at every pool's edge (2026-12-26)

    # =========================================================================================================
    # THE BACK LANE, the works halt (both times), and THEN the low road's lower end into it
    # =========================================================================================================
    bx1, by1, bx2, by2 = BACK
    for c in (th, nw):
        lt = LIGHT["back"][c.when]
        base = dict(floor=BL, ceil=BL + SKY_H, ctex="F_SKY1", wall=BRICK, ftex=PAVE, light=lt)
        feats = back_lane(c, lt)
        lk = look.spec("lane", c.when) if look else None                          # (the lane in a look: its walls at the end)
        if lk:
            base.update(wall=lk["wall"], ftex=lk["ground"])
            feats += look.bodies(lk.get("bodies", ()), BL, lt, c.dy) + look.planes(lk.get("planes", ()), c)
        first = len(m.sectors)
        for box in ((bx1, by1, BACK_SPLIT, by2), (BACK_SPLIT, by1, bx2, by2)):
            ajarmap.shaped(c, box, within(feats, box), **base)
        dress28.lit(m, first)
        k = "THEN" if c.then else "NOW"
        c.line((1480, 2512), (1480, 2552), lower=GRATE[k], exact="lower")        # the trough's grate, its east side
        back_faces(c)
        c.cut(LANTERN[0], LANTERN[1])
        c.line(*LANTERN, mid=LANTERN_TEX[k], exact=True)                                    # the halt's lantern over the clock
    handles_control(m, (REST_CONTROLS[0], REST_CONTROLS[1] + 192))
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
    if look and look.spec("road"):
        rock.update({k: look.spec("road")["stair"][v] for k, v in (("wall", "wall"), ("side", "side"), ("ftex", "floor"),
                                                                    ("ctex", "ceil"))})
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
    # 105 NOW, 125 THEN; (the leaf store, 2026-12-10) the clocked door's alone at both times, as the porters' bay
    # (map_return_hill.bay): then.zs refuses any other door there ("This frame takes only the clocked door.")
    for c in (nw, th):
        c.frame(fit_mouth[0], fit_mouth[1], (1, 0), BAY, BL, only=CLOCK_ONLY, trim=CLOCK_TRIM)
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
    for c in (th, nw):
        if look and look.spec("lane", c.when):
            look28.lane(look, c, sys.modules[__name__], c.when, BRICK)
    MEASURE.append("MAP28 stage 3: the halt's clock, one turn of the winder to the next (" +
                   ", ".join(f"{lab} {hm(f)}-{hm(l)}" for lab, f, l, _, _ in LINES) + "):")
    for v, state in row():
        MEASURE.append(f"    {hm(v):>5}  " + "  ".join(f"{lab} {'up' if state[lab] else 'down'}" for lab, *_ in LINES))
    MEASURE.append("    NOW, going: 11.45  " + "  ".join(f"{lab} {'up' if in_service(NOON, f, l) else 'down'}"
                                                         for lab, f, l, _, _ in LINES))
    MEASURE.append(f"    the faces: {' '.join(hm(v) for v in HOURS)}")

    # =========================================================================================================
    # THE FITTERS' SHOP: THEN locked for the night, frame F, PINK leaning in it, and behind a partition at its east end
    # the leaf store, YELLOW in for fitting (the leaf store, 2026-12-10); NOW a ruin open at the back
    # =========================================================================================================
    sx1, sy1_, sx2, sy2_ = SHOP
    WEST_BENCH = (sx1, 1920, sx1 + 64, 2128)
    MID_BENCH = (1760, 1984, 1952, 2048)
    SOUTH_BENCH = (1984, sy1_, PARTITION[0], sy1_ + 48)     # (the leaf store: it ran on to x 2128, under the racks)
    WOOD = dict(ftex="AJWOOD", side="AJWOOD")
    lamps_shop = [(1648, 2016), (1856, 2016), (2008, 1880)]  # (the third was at x 2048, now the store's)
    # (the second version) the benches as fitters' workbenches: fronts with drawers and a shelf, a vice, a toolbox,
    # parts and a gearbox in work on them; a stove free-standing north of the middle bench with its flue up through
    # the roof; two lorry tyres lying in the south-west corner; on the walls the tool board (west, over the bench),
    # the job board (south, west of F) and the calendar at the 13th (north, east of the door: seen stepping out of
    # F); ceiling lights over F, over the way to YELLOW and over YELLOW. NOW the same where they stood: the benches
    # broken, the middle one's east end under fallen roof, the stove rusted with a roof beam fallen across it (the two
    # are the cover between the breach and F), the tyres perished, beams down under the open sky, weeds
    # (the leaf store, 2026-12-10: the shop's ceiling lights over F, over PINK and before the shutter; the store's over
    # YELLOW and between J and PINK's far side; the racks of parts are the store's racks of leaves now)
    STOVE = (1800, 2104, 1840, 2144)
    FLUE = (1816, 2120, 1824, 2128)
    TYRES = ajarmap.octagon(1608, 1864, 1656, 1912, 16)
    GEARBOX = (1888, 2000, 1936, 2032)
    FITTINGS = [(1888, 1904), (1760, 2136), (1984, 2112)]                 # the shop's ceiling lights THEN
    FITTINGS_STORE = [(2112, 2112), (2096, 1920)]                         # the store's
    RACK_E, RACK_N = (2136, 1968, 2176, 2072), (2088, 2160, 2176, 2192)    # the leaf racks: the east wall, the north
    ON_BENCHES = {(1640, 1952, 1656, 1968): (14, "AJ28DVC", "AJTRIMF"), (1616, 2032, 1648, 2048): (12, "AJ28DTX", "AJ28DTF"),
                  (1768, 2024, 1784, 2040): (14, "AJ28DVC", "AJTRIMF"), (1800, 1992, 1840, 2008): (6, "AJ28DPT", "AJ28DHF")}
    # THEN
    lt = LIGHT["shop"][THEN]
    bench = dict(ftex="AJWOOD", side="AJ28DWB", floor=BL + 40)
    ajarmap.shaped(th, SHOP_W, clip(pools(lamps_shop, lt, ((96, 12), (64, 28))), SHOP_W)
                   + clip(pools(FITTINGS, lt, ((96, 20), (64, 40), (32, 64))), SHOP_W) + [
        ((x - 8, y - 8, x + 8, y + 8), dict(ctex="AJLITE")) for x, y in FITTINGS] + [
        (WEST_BENCH, bench), (MID_BENCH, bench), (SOUTH_BENCH, bench),
        (GEARBOX, dict(floor=BL + 64, side="AJ28DGB", ftex="AJTRIMF")),
        # on the benches, as small bodies: vices at their front edges, toolboxes, a tray of parts
    ] + [(r, dict(floor=BL + 40 + h, side=sd, ftex=tp)) for r, (h, sd, tp) in ON_BENCHES.items()] + [
        (STOVE, dict(floor=BL + 48, side="AJ28DST", ftex="AJ28DSF")),
        (FLUE, dict(floor=SHOP_C, side="AJ28DFP", ftex="AJ28DSF")),
        (TYRES, dict(floor=BL + 32, side="AJ28DTY", ftex="AJ28DTT")),
    ], floor=BL, ceil=SHOP_C, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    # --- the leaf store THEN (2026-12-10): its racks of leaves along the east and north walls (bodies 112 high: the
    # leaves stand on edge in them), its two ceiling lights, J in the east wall, PINK's far side in the south wall
    leaves = dict(floor=BL + 112, side="AJ28DLK", ftex="AJ28DLT")
    ajarmap.shaped(th, STORE, clip(pools(FITTINGS_STORE, lt, ((80, 20), (48, 44))), STORE) + [
        ((x - 8, y - 8, x + 8, y + 8), dict(ctex="AJLITE")) for x, y in FITTINGS_STORE] + [
        (RACK_E, leaves), (RACK_N, leaves),
    ], floor=BL, ceil=SHOP_C, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    # every side of every one of them one picture over the pools' cuts (2026-12-26: the bench's drawers began anew at each):
    # what stands on a bench first, as a cut piece takes the first line found that holds it
    walls = [(p, q) for x1, y1, x2, y2 in (SHOP_W, STORE) for p, q in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)),
                                                                       ((x1, y2), (x2, y2)), ((x1, y1), (x1, y2)))]
    for box in (GEARBOX, *ON_BENCHES, STOVE, WEST_BENCH, MID_BENCH, SOUTH_BENCH, RACK_E, RACK_N, TYRES):
        shape = box if len(box) > 4 else [(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])]
        for p, q in zip(shape, shape[1:] + shape[:1]):
            if not any(ajarmap._on(frozenset(w), p, q) for w in walls):
                th.line(p, q, exact="lower")
    # the partition (x 2032..2040, solid but for these): the barred window, a sill of 40 and a head of 120; the roller
    # shutter, down, its slats in the shop's face under the store's plate (AJ28DSH: the plate stays when the shutter
    # rolls up, map28depot.zs) and in the store's (AJ28DSI); the shutter's line from the shop says where its chain is
    px1, px2 = PARTITION
    wy1, wy2 = WINDOW_Y
    th.room((px1, wy1, px2, wy2), floor=BL + 40, ceil=BL + 120, wall=BRICK, ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    for xx in PARTITION:
        th.line((xx, wy1), (xx, wy2), mid="AJ28DBA", midboth=True, blocking=True, wrapmidtex=True)
    uy1, uy2 = SHUTTER_Y
    th.room((px1, uy1, px2, uy2), floor=BL, ceil=BL, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt,
            id=SHUTTER_TAG)
    th.line((px1, uy1), (px1, uy2), upper="AJ28DSH", exact=True, special=130, args=(SHUTTER_TID,), playeruse=True,
            repeatspecial=True)
    th.line((px2, uy1), (px2, uy2), upper="AJ28DSI", exact=True)
    th.thing(px1 - 32, (uy1 + uy2) / 2, VOICE_T, id=SHUTTER_TID, args=(STORE_VOICE["shutter"], SHUTTER_TAG))
    cy1_, cy2_ = CHAIN_Y                                          # the chain, on the store's face beside the shutter
    th.line((px2, cy1_), (px2, cy2_), mid="AJ28DCH", dontpegbottom=True, special=130, args=(CHAIN_TID,),
            playeruse=True, repeatspecial=True)
    th.thing(px2 + 32, (cy1_ + cy2_) / 2 - 8, VOICE_T, id=CHAIN_TID, args=(STORE_VOICE["chain"], SHUTTER_TAG))
    # NOW: the north half under the sky, the roof fallen in; heaps of it; the benches broken; the racks down; (the leaf
    # store, 2026-12-10) the partition a line of rubble a man steps over, and in the store's south-west corner the
    # fallen roof to the rafters round a pocket: PINK's far side NOW (206) opens into it and nowhere else
    lt = LIGHT["shop"][NOW]
    wreck = dict(ftex="AJWOOD", side="AJ28DWR")
    kx1_, ky1_, kx2_, ky2_ = POCKET
    ruin = RuinCells()
    ajarmap.shaped(ruin, SHOP, [
        ((sx1, 2032, sx2, sy2_), dict(ceil=BL + SKY_H, ctex="F_SKY1", light=lt + 24)),
        ((1664, 2064, 1760, 2192), dict(ftex=WEEDS)), ((1952, 2080, 2064, 2192), dict(ftex=WEEDS)),
        ((1760, 2160, 1952, 2192), dict(ftex=WEEDS_THICK)),
        (WEST_BENCH, dict(wreck, floor=BL + 24)), (MID_BENCH, dict(wreck, floor=BL + 40)),
        (SOUTH_BENCH, dict(wreck, floor=BL + 32)),
        (RACK_E, dict(ftex="AJ28MRT", side="AJ28DLU", floor=BL + 32)),                          # the racks down
        (RACK_N, dict(ftex="AJ28MRT", side="AJ28DLU", floor=BL + 32)),
        (POCKET, dict(floor=BL + 8, ceil=BL + 128, ftex="AJ28MRT", side="AJ28MRD", light=lt - 16)),
        (STOVE, dict(floor=BL + 48, side="AJ28DSR", ftex="AJ28DSG")),
        (slab((1776, 2104), (1848, 2176), 16), dict(floor=BL + 60, side="AJ28MBM", ftex="AJ28MBF")),   # a beam on it
        (slab((1688, 2048), (1744, 2104), 16), dict(floor=BL + 12, side="AJ28MBM", ftex="AJ28MBF")),   # beams down
        (slab((2080, 2048), (2144, 2112), 16), dict(floor=BL + 12, side="AJ28MBM", ftex="AJ28MBF")),
        (TYRES, dict(floor=BL + 16, side="AJ28DTZ", ftex="AJ28DTU")),
    ], floor=BL, ceil=SHOP_C, wall=BRICK, ftex=FLOOR, ctex="AJBOARD", light=lt)
    for x1, y1, x2, y2 in (WEST_BENCH, MID_BENCH, SOUTH_BENCH, RACK_E, RACK_N):      # their fronts run on over the cuts
        for p, q in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x1, y2), (x2, y2)), ((x1, y1), (x1, y2))):
            if not (p[0] == q[0] and p[0] in (sx1, sx2) or p[1] == q[1] and p[1] in (sy1_, sy2_)):
                nw.line(p, q, exact="lower")
    ruin_laid(nw, ruin.cells)       # the roof and the walls fallen in: heaps (RUIN), the partition's line among them, and
    #                                 the corner round PINK's far side NOW (206) choked to the rafters
    # the pictures, sized to their walls, at the same spots at both times (256 high, laid from the floor: the shop is
    # 160 high THEN, NOW 256 where its roof is gone)
    for a, b, then_tex, now_tex in (((sx1, 2112), (sx1, 1984), "AJ28DTB", "AJ28DTO"),       # the tool board, west
                                    ((1696, sy1_), (1824, sy1_), "AJ28DJB", "AJ28DJN"),     # the job board, south
                                    ((2000, sy2_), (1968, sy2_), "AJ28DCL", None)):         # the calendar, north
        # (the calendar was at x 2064..2096 until the leaf store: in the store now; moved to the door's east side)
        # NOW the calendar is gone with its wall: x 1968..2000 lies in the breach (BREACH, 1728..2048), and its
        # picture there (AJ28DCS, 256 high, brick with a nail and a scrap) stood as a free strip of wall to the sky
        # in the middle of the gap (Vadim, 2026-12-16, "what is this stripe")
        for c, tx in ((th, then_tex), (nw, now_tex)):
            if tx is None:
                continue
            c.cut(a, b)
            c.line(a, b, mid=tx, dontpegbottom=True, exact=True)
    # THEN the door from the back lane, locked for the night (AjarThenLocked); NOW the breach
    dx1, dx2 = SHOP_DOOR
    th.room((dx1, sy2_, dx2, by1), floor=BL, ceil=BL, wall=ajarmap.bolt_face(dx2 - dx1), ftex="AJTRIMF", ctex="AJTRIMF",
            light=LIGHT["back"][THEN])
    for y in (sy2_, by1):
        th.line((dx1, y), (dx2, y), special=130, args=(LOCKED_TID,), playeruse=True, repeatspecial=True, exact=True)
    for xx in (dx1, dx2):
        th.line((xx, sy2_), (xx, by1), mid="AJTRIM", dontpegbottom=True)
    kx1, kx2 = BREACH
    nw.room((kx1, sy2_, kx2, by1), floor=BL + 8, ceil=BL + SKY_H, ctex="F_SKY1", wall=BRICK, ftex=ROCK_FLAT,
            light=LIGHT["back"][NOW])
    if look and look.spec("lane", NOW):                              # (the breach's ends: the lane's wall broken through)
        end = look.spec("lane", NOW).get("broken", look.spec("lane", NOW)["wall"])
        look.place(nw.dy).wall((kx1, sy2_), (kx1, by1), end)
        look.place(nw.dy).wall((kx2, by1), (kx2, sy2_), end)
    # frame F: 106 NOW (the lodger's), 126 THEN
    t.frame(F_MOUTH[0], F_MOUTH[1], (0, -1), F, floor=BL, only=(NOW, THEN))
    ajarmap.door(m, YELLOW, *th.P(YELLOW_AT), angle=180)
    # --- the leaf store (2026-12-10): PINK leaning in the shop; its far side (226 THEN in the store, 206 NOW in the
    # pocket); J, THEN alone, PINK's alone (ajar.zs AjarFrame args[4] 5: "a frame like any other, no way out"; home
    # PINK's far side THEN), its brass inlaid with PINK's colour as the night room's brass frame is with VIOLET's
    ajarmap.door(m, PINK, *th.P(PINK_AT), angle=270)
    t.far(PINK_FAR[0], PINK_FAR[1], (0, -1), PINK, floor=BL, after=False, side=False)        # 206 NOW, 226 THEN
    for c in (th, nw):
        c.line(PINK_FAR[0], PINK_FAR[1], upper=BRICK, dontpegtop=True)
    th.frame(J_MOUTH[0], J_MOUTH[1], (1, 0), J, BL, twin=False, trim=(f"AJXA{PINK}", f"AJXF{PINK}"),
             home=th.far_line(PINK), only=5)
    for x, y in ((1632, 2096), (1856, 2016)):
        th.thing(x, y, TECHLAMP)                                                 # on the benches
    th.thing(2008, 1880, TECHLAMP)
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
    # THE YARD AT NIGHT (THEN only): MAP22's, moved by (2176, 704), in MAP22's look THEN (YARD_BRICK); dark, its lamps
    # and the bench lamp lit; no tag, no
    # clocked door; the stand in the pocket behind bus B; the bus gate down; the wicket chained ajar
    # =========================================================================================================
    lt = LIGHT["yard"]
    lamps_yard = [Y((-488, 968)), Y((-440, 568)), Y((472, 968))]
    buses = dict(ftex="AJJ1RF", side="AJEUS", floor=D + ajarmap.BUS_H)
    yard_feats = [(BUS_A, buses), (BUS_B, buses), (BENCH, dict(ftex="AJJ1BW", side="AJJ1BW0", floor=D + 48)),
                  (PORCH, dict(ceil=square22.FENCE_TOP, ctex="AJBOARD")),     # (its roof a 3D floor under the open
                  # sky since task depot-fence: map_return_square.build, with the depot's wall under the fence)
                  (FITTERS_BENCH, dict(ftex="AJJ1BW", side="AJJ1BW0", floor=D + 40))]
    # the joining's two lamps (their pools drawn so that no edge cuts YELLOW's far side, the gate, its lever, the
    # wicket or the stand's rail: the grid of fitted() runs across the whole yard): by the north wall west of the
    # depot's bench, between the garage's middle door and the crew's doorway (32 further west since 2026-12-25, when
    # that doorway came: it stood before it), between bus A and the pocket; by the south wall between the gate's lever and the wicket
    LAMP_N, LAMP_S = (2048, 1664), (2552, 1280)
    lamp_pools = [((2048, 1568, 2304, 1696), dict(light=lt + 24)), ((2240, 1600, 2304, 1696), dict(light=lt + 48)),
                  ((1952, 1552, 2112, 1696), dict(light=lt + 25)), ((1984, 1600, 2112, 1696), dict(light=lt + 50)),
                  ((2016, 1632, 2080, 1696), dict(light=lt + 80)),
                  ((2496, 1248, 2608, 1408), dict(light=lt + 25)), ((2496, 1248, 2608, 1344), dict(light=lt + 50)),
                  ((2512, 1248, 2592, 1312), dict(light=lt + 80)),
                  ((2304, 1632, 2624, 1696), dict(light=lt + 56))]      # the pocket behind bus B, under the stand's lamp
    # (the second version: the pocket +40 -> +56, and first in the list the way to it from YELLOW's far side lit,
    # between the buses and at the pocket's mouth, so that the eye is led to the stand's corner)
    ajarmap.fitted(th, YARD, yard_feats + clip(pools(lamps_yard, lt, MAP10_POOLS), YARD) + lamp_pools, floor=D,
                   ceil=512, ctex="F_SKY1", wall=YARD_BRICK, ftex=YARD_FLOOR, light=lt)
    t.far(FAR[0], FAR[1], (0, -1), YELLOW, floor=D, after=False, side=False,       # 204 NOW, 224 THEN
          stub=square22.YELLOW_STUB)     # (its stub 72 since task depot-fence: square22.YELLOW_STUB)
    th.line(FAR[0], FAR[1], upper=YARD_BRICK, dontpegtop=True)
    nw.line(FAR[0], FAR[1], upper=BRICK, dontpegtop=True)
    # the stand (night.zs NightStand) in a notch of the north wall, so that the pocket stays 64 deep
    x1, x2, sy = STAND
    h1, h2 = Y((pinkyard22.HOLE[0], 0))[0], Y((pinkyard22.HOLE[2], 0))[0]
    # (the dressing, 2026-12-11: the rest a body, two trestles and a rail, dress28.rest, as the wing's; the USE line
    # where it was, its card gone)
    dress28.rest(th, (x1, sy), (x2, sy), NOTCH, D, REST_TAGS, ceil=D + 96, wall=YARD_BRICK, ftex=YARD_FLOOR,
                 ctex="AJLITE", light=lt + 80,   # lit from above
                 more=[((h1, sy, h2, sy + 2), dict(ceil=pinkyard22.HOLE_TOP, ctex="AJTRIMF", light=lt + 80))])
    # over the stand the loading hole of the crew's room (MAP22's, z 144..240), its shutter down for the night: the strip
    # before the rail is open up to the hole's head, the landing's iron its sill (map_return_square: pinkyard22.iron)
    # (the strip has the notch's light since 2026-12-26: at the hole's dark, lt - 16, its floor was a black line before the
    # rest and the rail's face over it half black. The hole's dark is in its picture now, AJ28MGS, MAP22's shutter in
    # shadow; not in the line's light_top, which the engine carries over to the rail's face on the same line)
    th.line((h1, sy + 2), (h2, sy + 2), upper="AJ28MGS", exact=True)
    for x in (h1, h2):
        th.line((x, sy), (x, sy + 2), upper="AJTRIM")
    dress28.rest_controls(m, REST_CONTROLS, REST_TAGS, lt + 80, D)
    th.line((x1, sy), (x2, sy), blocking=True, special=130, args=(STAND_TID,), playeruse=True, repeatspecial=True)
    th.thing(*STAND_AT, STAND_T, id=STAND_TID, angle=270)
    # the first-aid post, shut for the night (MAP22's niche, its roll shutter down; the handle says it is locked)
    a, b = POST
    sill, top = D + 40, D + square22.DEPOT_POST_TOP          # (its top 24 lower since task depot-fence: MAP22's)
    nook = dict(floor=sill, light=lt - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    for d1, d2, c, wall in ((0, 4, top, "AJTRIM"), (4, 12, sill, "AJ22FS"), (12, 32, top, "AJTRIM")):
        th.sector([(a[0] + d1, a[1]), (b[0] + d1, b[1]), (b[0] + d2, b[1]), (a[0] + d2, a[1])], ceil=c, wall=wall, **nook)
    for p in (a, b):
        th.line((p[0] + 4, p[1]), (p[0] + 12, p[1]), mid="AJTRIM")
    th.line(a, b, upper="AJJ1FD0", lower=YARD_BRICK, dontpegtop=True, dontpegbottom=True)
    th.cut(*POST_HANDLE)
    th.line(*POST_HANDLE, mid="AJJ1HD0", exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
            repeatspecial=True)
    # the bus gate (x 2304..2432): its leaf down at the lane's mouth, the steps behind it, its lever "locked"
    gx1, gx2 = GATE
    # (since task depot-fence the leaf a floor at the fence's top under the open sky, MAP22's: square22.gate_leaf)
    square22.gate_leaf(m, map_return_houses.Place(m, th.dx + MX, th.dy + MY), leaf="AJ22GS", light=lt, shut=True)
    for y1, y2, f in ((1168, 1184, 16), (1184, 1200, 32), (1200, 1248, D)):
        th.room((gx1, y1, gx2, y2), floor=f, ceil=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=lt)
    th.cut(*GATE_LEVER)
    th.line(*GATE_LEVER, mid="AJJ1GL0", exact=True, special=130, args=(LOCKED_TID,), playeruse=True,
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
    th.line((wx1 + 8, 1248), (wx2 - 8, 1248), upper=YARD_BRICK, dontpegtop=True)
    for p, q in (((wx1, 1248), (wx1 + 8, 1248)), ((wx2 - 8, 1248), (wx2, 1248))):
        th.cut(p, q)
    # lamps, the bench lamp, the fitters' kit (MAP22's decor, town.zs, look 1)
    for p in lamps_yard[:2] + [LAMP_N, LAMP_S]:
        th.thing(*p, LAMP)
    th.thing(*lamps_yard[2], TECHLAMP)
    for p in (Y((472, 916)), Y((-280, 962))):
        th.thing(*p, 20223, args=(1,))

    # =========================================================================================================
    # THE LAST PART, "The last bus" by the clock (THEN only): MAP22's lane and square at night, the bus, the shelter, the
    # stair, the line office, the night room, MAP05's station (tools/map_return_square.py; second version, 2026-12-09)
    # =========================================================================================================
    MEASURE += map_return_square.build(m, t, LANE_LIGHT=LIGHT["lane"], LOCKED_TID=LOCKED_TID, VOICE_T=VOICE_T)
    # the yard's buses, now that its porch and fire stair are made: each with its nose to the gate, between them (MAP10's
    # and MAP22's the same); a face that a lamp's pool crosses has one light all over (BUS_LIT)
    ajarmap.parked_bus(m, square22.at(BUS_A, th), "E", front="east", lit=BUS_LIT["A"])
    ajarmap.parked_bus(m, square22.at(BUS_B, th), "E", front="west", lit=BUS_LIT["B"])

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
                            (2072, 1952, 65, 135), (1760, 2160, 66, 270)):     # (the chaingunner 16 north of the
                                                                                # pocket's heap since 2026-12-10)
        nw.thing(x, y, kind, angle=ang)
    nw.thing(1888, 1952, 20005, angle=90, args=(320, F))
    # the den's look NOW: what the company left
    for x, y, kind in ((2624, 2296, 24), (2760, 2320, 10), (2700, 2440, 12), (2840, 2360, 15)):
        nw.thing(x, y, kind)
    # the depot THEN: one "Locked for the night." for all its locked doors
    t.locked(1904, 2240, LOCKED_TID)
    # --- the leaf store (2026-12-10): the last leak. When YELLOW is first taken (the clocked door hangs in F then: the
    # model's S2), a second company comes to the ruin NOW about F, in a flash, and finds the leaf (ajarmap.ambush,
    # cause 10 + YELLOW; thinned by skill: all eight on Night shift). Placed after the last part's fights, so that
    # theirs are thinned as before. The wicket's rule (map28depot.zs) then has work to do
    for kind, p in AMBUSH_KINDS:
        ajarmap.ambush(m, 10 + YELLOW, kind, nw.P(p), angle=270)
    MEASURE.append(f"MAP28 stage 3, the leaf store: the shutter (tag {SHUTTER_TAG}, chain {CHAIN_TID}), J {J} (THEN alone, "
                   f"PINK's), PINK's far side {th.far_line(PINK)} THEN / {nw.far_line(PINK)} NOW; "
                   f"{len(AMBUSH_KINDS)} ambushers NOW at YELLOW's first taking")

    # =========================================================================================================
    # THEN's sky: MAP07's stars (the transfer line above); every sky sector of stage 3 THEN takes the tag
    # =========================================================================================================
    return MEASURE


def sky(m, first_sector, then_y):
    """THEN's sky sectors made since `first_sector` take SKY_TAG (the transfer)."""
    n = 0
    for s, poly in zip(m.sectors[first_sector:], m.polys[first_sector:]):
        if s["ctex"] == "F_SKY1" and min(p[1] for p in poly) > then_y:
            if s["id"] == SKY_TAG or str(SKY_TAG) in str(s["raw"].get("moreids", "")).split():
                continue                # (tagged already: the last part's square, map_return_square, with its bus's
                                        # heads in moreids, which the line below would put out)
            if not s["id"]:
                s["id"] = SKY_TAG
            else:
                s["raw"] = dict(s["raw"], moreids=str(SKY_TAG))
            n += 1
    return n
