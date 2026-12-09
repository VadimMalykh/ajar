"""MAP28 "Return to Depot", STAGE 2: part 2, the hill (PLAN.md, "MAP28 "Return to Depot": the labs accepted; the outline of
the first version", "MAP28: the outline as mended by its model" and "MAP28, stage 2: the hill, as built"). Built by
tools/map_return.py (build(m, t)) at two times only, NOW (a quarter to noon forty years on, the map's day sky) and THEN
(the night of the 13th at 23.45: MAP07's night sky AJ7SKY by a sky transfer, low light, lamps lit). MAP07's own pieces
(tools/map_hinges7.py: its fit, low, rail, bars, horizon, windows, faces) are laid into a scratch map at MAP07's own
coordinates and moved into this one at each time (transplant), so that the hill is MAP07's, look for look.

NOW's coordinates (THEN y + 4096):
  the hillside  x -992..800, y 2000..2400, floor 0, under the sky: the stump of the bridge tower (no sector) x -96..32,
                y 2272..2400, its porch x 32..96 (128 high); frame 104 (124 THEN) in the stump's east face, x 32,
                y 2304..2368, plain; THEN the blasting box beside it on the porch (x 32..56, y 2372..2396, 20 high, its
                plunger: Map28Blast 2910, once), the cable along the porch to the deck's south-west corner. The
                observatory's back along y 2000: x -400..800 its front with windows (lit THEN, dark by day NOW) and
                a door under a porch at x 352..416 (THEN "Locked for the night.", NOW nailed up); x -992..-400 the
                garden wall (MAP07's way to the roof steps and the stile: shut), 152 high, the wood over it
                (backdrop()).
  the ravine    x -992..800, y 2400..2592, floor -128: the west steps (x -992..-736, y 2400..2464, eight of 16 up to the
                hillside), the shelf along the far bank's foot, the cave's porch and door (x -816..-752, y 2592; a door
                sector of both times tagged 2905, raised by Map28Bolt 2905 THEN: the cave's lever, MAP07's, on the
                transit house's west wall x -448, y 3088..3152; NOW rusted solid), the pool (x 288..416, y 2464..2528).
                NOW only: rock steps out of the east half (x 544..800, from y 2400 to 2464..2504, unevenly, up eastward
                to the hillside). THEN the stream (x 416..800, y 2512..2544, 8 under the floor) out of the pool's east
                side along the north part into the low road, and the low road's portal round its mouth in the east end
                wall (x 800: dressed stone jambs and lintel, the plate DEPOT). THEN both banks are railed (blocking
                lines, MAP07's rail) along their whole length but the west steps and the deck: the south bank x
                -736..-96 and 32..96 and 224..800, the north bank x -480..104 and 216..416 (the parapets' ends too).
  the deck      x 96..224 (parapets 8 wide, 40 high), y 2400..2592, floor 0, at both times (NOW old planks, THEN new):
                NightDeck, tags 2911 NOW / 2912 THEN, felled by NightFelled 2910 down to 8 over the ravine's floor
                (NOW its wreck's flat AJ28HWK). While it stands its sides are a trestle (its parapets' side).
                THEN a steel gate across its knoll end (y 2592, x 104..216, a blocking mid texture AJ28HGA, "Locked for
                the night."), a striped barrier with the notice FOOTBRIDGE CONDEMNED across its south end (y 2400,
                AJ28HBA, blocking, line id 2914, Map28Voice 2908; the blast takes it), the charges on the trestle;
                NOW the notice on its board fallen from one post on the knoll by the deck's mouth. While it stands
                it parts the ravine into a west half (x -992..96) and an east half (x 224..800).
  the knoll     x -480..416, y 2592..2944, MAP07's (the AjarThen thing stands on it NOW at (-256, 2896)).
  the house     MAP07's transit house x -448..-64, y 2960..3280, 160 high: the door to the knoll x -288..-224, y 2944
                (NOW an ordinary door, both ways, no lock plates; THEN shut, "Locked for the night."),
                windows x -416..-352 and -160..-96 in its south wall (both times), THEN the north door x -288..-224,
                y 3280..3296 to the covered way (an ordinary door; NOW a wall). THEN the Institute's stop: the clock
                (NightClock 2900, 23.45, going) on the east wall at y 3056 (96 up), its stop switch (2904, y
                3040..3072) under it (no winder since 2026-12-08); the PORTERS bay (FIRST 22.00, LAST 5.00) in the east wall
                y 3120..3184: the mouth x -64..-56 (96 high), the shutter x -56..-48 (causes 2901 THEN / 2902 NOW,
                tag = tid, `hold`), frame 103 (123 THEN) behind it at x -48, the clocked door's kind only (both times).
                The plate (NightLine, user_plate 6) over the mouth.
  the cave      x -896..-672, y 2608..2800 (MAP07's), 112 high; THEN the porters' store: shelves along its north wall
                (x -896..-672, y 2768..2800, 32 high) with supplies, its inner room (y 2672..2768) a secret; NOW the same
                cave forty years on, a stimpack and two candles, no secret.
  the low road  THEN only: one tunnel from x 800 to the drop into the back lane at x 1440 (tools/map_return_depot.py
                builds only its end: the drop, the squeeze stair), ceiling -32, with a bend since 2026-12-09 (part 3
                moved 1024 north): east along y 2448..2544 to x 1152, the north leg x 1056..1152 up to y 3568, east
                along y 3472..3568 to x 1440. The walkway 64 wide (floor -128), the stream's channel 32 wide on its
                left going down (floor -136, AJWATER: along the north wall y 2512..2544, the north leg's west wall x
                1056..1088, the upper stretch's north wall y 3536..3568; Scroll_Floor on STREAM_TAG east, BEND_TAG
                north); MAP07's rock all along, a lit fitting (AJLITE) every 112 over the walkway with its pool of
                light (LOW_LIGHT).
Thing ids, tags, causes (2900..2949): 2900 the clock, 2901 / 2902 PORTERS' shutter THEN / NOW, (2903 the winder's,
gone), 2904 the switch, 2905 the cave's bolt (Map28Bolt, map28hill.zs, DoomEdNum 20387), 2906 AjarThenLocked (every
"Locked for the night." of part 2), 2907 the cave's lever NOW (Map28Voice 4: "rusted solid"), 2908 the barrier's words
(Map28Voice 5), 2909 the plunger, 2910 the bridge's cause (Map28Blast, a NightFelled), 2911 / 2912 the deck NOW / THEN,
2913 the stream's sectors THEN (the ravine's and the low road's channel), 2914 the barrier's line THEN, 2915 the
low road's north leg's channel (running north), 2949 THEN's sky
(Static_Init 190). Frames 103 / 123 and 104 / 124.
Lamps (the 13th's, stage 1's places): lit_room() lays a room with ceiling fittings (AJLITE) and their pools of light.
"""
import ajarmap
import map_hinges7 as H7
from ajarthen import NOW, THEN, heights, CLOCK_ONLY, CLOCK_TRIM
from udmf import Map, rect

# --- numbers -----------------------------------------------------------------------------------------------------------
CLOCK_TID = 2900
SHUT = {THEN: 2901, NOW: 2902}          # PORTERS' shutter: its cause at each time (tid = its sector's tag)
SWITCH_TID = 2904                       # (2903 was the winder's, gone 2026-12-08)
CAVE = 2905                             # the cave door's bolt: Map28Bolt THEN, tag of the door's sector at both times
LOCKED = 2906                           # AjarThenLocked: "Locked for the night."
RUSTED = 2907                           # NOW: the cave's lever, rusted solid (map28.zs Map28Voice 4)
VOICE_T = 20386                         # Map28Voice
BRIDGE = 2910                           # the bridge's cause (map28hill.zs Map28Blast, a NightFelled): the blasting box
CONDEMNED = 2908                        # THEN: the barrier's words (map28.zs Map28Voice 5)
PLUNGER = 2909                          # THEN: the box's plunger (Map28Plunger), pushed down by the cause
BARRIER_ID = 2914                       # THEN: the barrier's line (the blast takes it away)
BLAST_T, PLUNGER_T, BOARD_T = 20388, 20389, 20390      # map28hill.zs
DECK = {NOW: 2911, THEN: 2912}          # NightDeck's sectors
SKY_TAG = 2949                          # THEN's sky sectors (AJ7SKY, by a sky transfer)
BAY_FRAME, STUMP_FRAME = 103, 104       # 123, 124 THEN
CLOCK_T, FIXTURE_T, FELLED_T, DECK_T, LINE_T = 20380, 20381, 20382, 20383, 20385     # night.zs
BOLT_T = 20387                          # Map28Bolt (map28hill.zs)
PORTERS_PLATE = 6                       # night.zs PLATES[6]; tools/gfx_return_hill.py draws it
FIRST, LAST = 22 * 60, 5 * 60           # PORTERS, 22.00 to 5.00
START, NOON = 23 * 60 + 45, 11 * 60 + 45
NIGHT_SKY = "AJ7SKY"

PIT = H7.PIT                            # the ravine's floor, -128
HILL_BOX = (-992, 2000, 800, 2400)
STUMP = (-96, 2272, 32, 2400)
PORCH = (32, 2272, 96, 2400)
STUMP_FACE = ((32, 2368), (32, 2304))   # frame 104 (its mouth; it goes west into the stump)
STUMP_PORCH = ((32, 2368), (32, 2400))  # the stump's east face beside frame 104: plain (the lever there went 2026-12-08)
# the bridge is blown, not levered (Vadim, 2026-12-08: "It's very non-realistic"; he chose the blasting box): THEN a
# blasting box on the porch against the stump, south of frame 124's mouth (y 2304..2368), the firing cable along the
# porch's floor by the rail to the deck's south-west corner, the charges on the trestle (gfx_return_hill.trestle), a
# striped barrier with the notice across the deck's south end; NOW the notice's board, fallen, at the deck's knoll end
BOX = (32, 2372, 56, 2396)              # THEN: the box, 20 high (blocking sides: not stepped on), its plunger on top
BOX_H = 20
WIRE = (56, 2390, 100, 2396)            # THEN: the cable on the ground, from the box to the deck's corner (x 96..104)
BARRIER = ((104, 2400), (216, 2400))    # THEN: across the deck's south end, 40 high (AJ28HBA at half scale)
BOARD_AT = (272, 2604)                  # NOW: the fallen notice on the knoll beside the deck's mouth (x 104..216)
RAVINE = (-992, 2400, 800, 2592)
DECK_BOX = (96, 2400, 224, 2592)        # parapets x 96..104 and 216..224
GATE = ((104, 2592), (216, 2592))       # THEN
KNOLL = (-480, 2592, 416, 2944)
HOUSE = (-448, 2960, -64, 3280)
DOOR_KNOLL = ((-288, 2944), (-224, 2944))
DOOR_NORTH = ((-288, 3280), (-224, 3280))
WINDOWS = (-416, -160)                  # the house's two windows onto the knoll (x .. x + 64, y 2944..2960)
BAY = (3120, 3184)                      # PORTERS' bay in the east wall (x -64): its y
SWITCH = ((-64, 3040), (-64, 3072))     # the stop switch, under the clock (no winder: Vadim's note of 2026-12-08)
CLOCK_AT = (-65, 3056)
CAVE_LEVER = ((-448, 3088), (-448, 3152))
CAVE_DOOR = ((-816, 2592), (-752, 2592))
CAVE1, CAVE2 = (-896, 2608, -672, 2672), (-896, 2672, -672, 2800)
SHELF_BOX = (-896, 2768, -672, 2800)    # THEN: the store's shelves (32 high)
POOL = (288, 2464, 416, 2528)
OBS_PORCH = (320, 2000, 448, 2064)
OBS_END = (-400, 1920, -384, 2000)       # the observatory's west end over the garden wall: its face x -400, y 1920..2000
OBS_END_BY = (-496, 1920, -400, 2000)    # before it, the wall's top open to the sky (a face is drawn only under one)
KNOLL_END = (-624, 2592, -480, 2608)     # the bank's top between the ravine and the knoll's west horizon
OBS_DOOR = ((352, 2000), (416, 2000))
TUNNEL = (800, 2448, 1440, 2544)        # THEN: the low road, one tunnel to the drop into the back lane (stage 3's, x 1440)
WALKWAY, CHANNEL = (2448, 2512), (2512, 2544)       # ... its walkway and the stream's channel along its north wall
# (2026-12-09: part 3 moved 1024 north in the map; the low road bends to it, low_road(): the north leg x 1056..1152 from
# y 2448, its channel the west 32; the upper stretch y 3472..3568 east to the drop at x 1440, its channel the north 32)
BEND_X, BEND_Y = (1056, 1152), (3472, 3568)
BEND_FITTINGS = [2592 + 112 * k for k in range(8)]  # the north leg's lit fittings (along y)
BEND_TAG = 2915                         # the north leg's channel: its water runs north (Scroll_Floor)
STREAM = (416, 2512, 800, 2544)         # THEN: the stream out of the pool along the ravine's north part into the low road
STREAM_TAG = 2913                       # ... its sectors and the channel's: the water runs east (Scroll_Floor)
STREAM_F = PIT - 8
LOW_FITTINGS = [856 + 112 * k for k in range(6)]    # the low road's lit fittings (32 by 32 over the walkway's middle)
LOW_LIGHT = dict(base=144, pool=192, lamp=216)      # between them, round them (80 long), under them
LOW_LOOK = dict(wall="AJ7XR", ftex=H7.ROCKF, ctex="AJ7XR")      # MAP07's rock, end to end (and the squeeze stair's)
PORTAL = {(2400, 2448): "AJ28HP1", (2544, 2592): "AJ28HP2"}       # THEN: the end wall's pieces beside the mouth (x 800)
LINTEL = "AJ28HPL"                      # ... and over it (tools/gfx_return_hill.py portal())
WEST_STEPS = [((-768 - 32 * i, 2400, -736 - 32 * i, 2464), PIT + 16 * (i + 1)) for i in range(8)]
EAST_STEPS = [((544 + 32 * i, 2400, 576 + 32 * i, y2), PIT + 16 * (i + 1))          # NOW only: rock, uneven
              for i, y2 in enumerate((2464, 2472, 2472, 2480, 2488, 2496, 2504, 2504))]
RAILS_THEN = [((-736, 2400), (-96, 2400)), ((32, 2400), (96, 2400)), ((224, 2400), (800, 2400)),
              ((-480, 2592), (104, 2592)), ((216, 2592), (416, 2592))]       # (the parapets' ends too)

LIGHT = {NOW: dict(hill=200, knoll=200, ravine=168, house=176, cave=120),
         THEN: dict(hill=120, knoll=120, ravine=124, house=168, cave=144)}
LAMP, TECHLAMP, CANDLE = 2028, 86, 34
LAMPS_THEN = [(60, 2250), (-600, 2060), (200, 2060), (640, 2060),          # the hillside
              (-340, 2912), (-170, 2912), (110, 2912), (274, 2912),       # the knoll (MAP07's)
              (-680, 2496), (300, 2420), (760, 2420),                     # the ravine: the west steps' foot, the pool,
              (48, 2424), (560, 2424)]                                    # the portal; the wreck's west end, the stream
HOUSE_LAMPS = [(-424, 2984), (-96, 2984)]                                 # MAP07's first; the second moved from the bay

DECK_FLAT = {NOW: "FLAT5_1", THEN: "FLAT5_2"}       # (the night lab's)
RAIL_WALL = {NOW: "WOOD3", THEN: "WOOD1"}
WRECK_FLAT = "AJ28HWK"                  # (tools/gfx_return_hill.py wreck())
TRESTLE = {NOW: "AJ28HTN", THEN: "AJ28HTR"}         # the deck's sides while it stands (its parapets' side)
SLATS = {NOW: "AJNSHN", THEN: "AJNSHT"}


def in_service(v):
    return v >= FIRST or v < LAST


# --- MAP07's pieces, laid into a scratch map and moved into this one ---------------------------------------------------
def transplant(src, m, dy):
    """Everything of the scratch map `src` into `m`, y + dy (its sectors, lines, cuts; a line's back= sector renumbered)."""
    base = len(m.sectors)
    for poly, s in zip(src.polys, src.sectors):
        m.polys.append([(x, y + dy) for x, y in poly])
        m.sectors.append(dict(s, raw=dict(s["raw"])))
    for key, val in src.lineprops.items():
        v = dict(val)
        if "back" in v:
            v["back"] += base
        assert "fit" not in v and "whole" not in v, v
        m.line(*[(x, y + dy) for x, y in key], **v)
    m.cut(*[(x, y + dy) for x, y in src.cuts])
    for th in src.things:
        m.things.append(dict(th, y=th["y"] + dy))
    m.align |= src.align
    assert not src.chunks and not src.joins and src.line_hook is None


class Scratch:
    """MAP07's module drawing into a map of our own for a while (its functions use their module's `m` and LAMPS)."""
    def __init__(self, lamps):
        self.tmp, self.lamps = Map(), lamps

    def __enter__(self):
        self.saved = H7.m, H7.LAMPS, H7.DIM
        H7.m, H7.LAMPS, H7.DIM = self.tmp, self.lamps, bool(self.lamps)     # by day (no lamps) no pools, no glow
        return self.tmp

    def __exit__(self, *a):
        H7.m, H7.LAMPS, H7.DIM = self.saved


def T(tag, pic=""):
    return H7.T(tag, pic)


def piece(when):
    """The hill at one time, at NOW's coordinates, in a map of its own."""
    then = when == THEN
    L = LIGHT[when]
    lamps = {LAMP: LAMPS_THEN, TECHLAMP: HOUSE_LAMPS} if then else {}
    with Scratch(lamps) as tmp:
        # the hillside
        hill = dict(floor=0, light=L["hill"], ftex="AJGRASS", **H7.WILD)
        rock = dict(floor=48, side=H7.STONE)
        H7.fit((-992, 2000, -96, 2400), [((-672, 2128, -608, 2192), rock), ((-352, 2256, -288, 2320), rock)], **hill)
        H7.fit((-96, 2000, 32, 2272), [], **hill)
        blast = [(BOX, dict(floor=BOX_H, ftex="AJ28HBT", side="AJ28HBX")), (WIRE, dict(ftex="AJ28HWR"))] if then else []
        H7.fit((32, 2000, 800, 2400), [(PORCH, H7.low()), (OBS_PORCH, H7.low()), ((416, 2128, 480, 2192), rock)] + blast,
               above=H7.FRONT, **hill)
        H7.over((32, 2400), (96, 2400), H7.FRONT)                     # the stump's porch, from the ravine
        # the observatory's back: windows (lit THEN), a door under a porch, the garden wall west of it
        for s in (-256, 128, 256, 576):
            tmp.cut((s, 2000), (s + 64, 2000))
            tmp.line((s, 2000), (s + 64, 2000), mid=T("YA" if then else "YB"))
        face = H7._face("D", "A", OBS_DOOR[0], (0, -1))
        tmp.cut(*OBS_DOOR)
        if then:
            tmp.line(*OBS_DOOR, mid=face, special=130, args=(LOCKED,), playeruse=True, repeatspecial=True, exact=True)
        else:
            tmp.line(*OBS_DOOR, mid=ajarmap.boarded(face), exact=True)
        tmp.cut((-400, 2000))
        H7.front(((-400, 2000), (800, 2000)))
        H7.front(((-96, 2272), (-96, 2400)), ((-96, 2272), (32, 2272)), ((-96, 2400), (32, 2400)))   # the stump
        tmp.cut(*STUMP_PORCH)
        if then:                                                       # the blasting box: its sides, pushed from any
            x1, y1, x2, y2 = BOX
            for a, b in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x2, y2), (x1, y2))):
                tmp.line(a, b, blocking=True, special=130, args=(BRIDGE,), playeruse=True, playeruseback=True,
                         repeatspecial=True)   # (its sides face the box: pushed from the porch, their back)
        # the ravine: the west steps, the shelf along the far bank's foot, the cave's porch; the pool; NOW the east steps
        rav = dict(floor=PIT, light=L["ravine"], ftex=H7.ROCKF, **H7.WILD)
        steps = [(r, dict(floor=f, ftex=H7.PAVE, side=H7.STONE)) for r, f in WEST_STEPS]
        H7.fit((-992, 2400, 96, 2592), [((-992, 2576, -480, 2592), H7.SHELF), ((-864, 2512, -704, 2592), H7.SHELF)]
               + steps + [((-848, 2528, -720, 2592), H7.low(PIT))], above="AJ7XR", **rav)
        east = [(POOL, dict(ftex="AJWATER"))]
        if then:
            east += [(STREAM, dict(floor=STREAM_F, ftex="AJWATER", id=STREAM_TAG))]
        else:
            east += [(r, dict(floor=f, ftex=H7.ROCKF, side="AJ7XR")) for r, f in EAST_STEPS]
        H7.fit((224, 2400, 800, 2592), east, above="AJ7XR", **rav)
        for a, b in (((-992, 2576), (-864, 2576)), ((-864, 2576), (-864, 2512)), ((-864, 2512), (-704, 2512)),
                     ((-704, 2512), (-704, 2576)), ((-704, 2576), (-480, 2576))):
            tmp.line(a, b, mid="AJ7XT", midboth=True, upper="-", midraise=128)
        for (y1, y2), tex in PORTAL.items() if then else ():       # the portal's jambs (and MAP07's rock over them)
            tmp.line((800, y1), (800, y2), mid=tex, exact=True)
        # the deck (the night lab's, turned): planks, parapets; NightDeck moves them
        tag = DECK[when]
        d = dict(ctex="F_SKY1", ceil=512, id=tag, raw=dict(user_wreck=WRECK_FLAT) if not then else {},
                 light=L["ravine"] + (32 if then else 16))
        tmp.sector(rect(104, 2400, 216, 2592), floor=0, ftex=DECK_FLAT[when], wall=RAIL_WALL[when], **d)
        for x1, x2 in ((96, 104), (216, 224)):
            tmp.sector(rect(x1, 2400, x2, 2592), floor=40, ftex=DECK_FLAT[when], wall=RAIL_WALL[when],
                       side=TRESTLE[when], **d)
        # the cave: its door (a bolt of both times, Map28Bolt), the two rooms; THEN the porters' store
        a, b = CAVE_DOOR
        c, e = (a[0], a[1] + 16), (b[0], b[1] + 16)
        tmp.sector([a, b, e, c], floor=PIT, ceil=PIT, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
                   id=CAVE, raw=heights(ceils=(PIT, PIT + 96)))
        tmp.line(a, b, exact=True)
        tmp.line(c, e, exact=True)
        for p, q in ((a, c), (b, e)):
            tmp.line(p, q, mid="AJTRIM", dontpegbottom=True)
        H7._doors("Z", a, b, (0, 1), "A", "XG", 16)
        cave = dict(floor=PIT, ceil=PIT + 112, light=L["cave"], wall=H7.CAVEW, ftex=H7.ROCKF)
        tmp.sector(rect(*CAVE1), **cave)
        if then:
            tmp.sector(rect(CAVE2[0], CAVE2[1], CAVE2[2], SHELF_BOX[1]), special=1024, **cave)    # the store: a secret
            tmp.sector(rect(*SHELF_BOX), **dict(cave, floor=PIT + 32, ftex=T("WD"), side=T("WD")))
        else:
            tmp.sector(rect(*CAVE2), **cave)
        # the knoll
        kn = dict(floor=0, light=L["knoll"], ftex="AJGRASS", **H7.WILD)
        H7.fit(KNOLL, [((128, 2880, 256, 2944), H7.low()), ((-320, 2880, -192, 2944), H7.low()),
                       ((-416, 2720, -352, 2784), dict(floor=48, side=H7.STONE))], above=H7.FRONT, **kn)
        for s in (0, 320):                                             # the house's painted windows east of it
            tmp.cut((s, 2944), (s + 64, 2944))
            tmp.line((s, 2944), (s + 64, 2944), mid=T("YA" if then else "YB"))
        # the transit house: two real windows onto the knoll, its door, the transit instrument, the seat
        for x in WINDOWS:
            H7.bars((x, 2944), (x + 64, 2944), (0, 1), 0, H7.FRONT, T("T"))
        H7.fit(HOUSE, [((-288, 3088, -224, 3152), H7.CASE), ((-128, 3216, -64, 3280), H7.SEAT)],
               floor=0, ceil=160, light=L["house"], **H7.TRANSIT)
        H7.pictures("T", 3280, (-384, -192) if then else (-384, -256))
        a, b = DOOR_KNOLL
        if then:                                                       # shut for the night
            c, e = (a[0], a[1] + 16), (b[0], b[1] + 16)
            tmp.sector([a, b, e, c], floor=0, ceil=0, light=160, wall="AJHDOR", ftex="AJTRIMF", ctex="AJTRIMF")
            for p, q in ((a, b), (c, e)):
                tmp.line(p, q, special=130, args=(LOCKED,), playeruse=True, repeatspecial=True, exact=True)
            for p, q in ((a, c), (b, e)):
                tmp.line(p, q, mid="AJTRIM", dontpegbottom=True)
            ajarmap.roomdoor(tmp, *DOOR_NORTH, (0, 1), 0)              # to the covered way (stage 1's)
        else:                                                          # an ordinary door, both ways (Vadim, 2026-12-08:
            ajarmap.roomdoor(tmp, a, b, (0, 1), 0)                     # MAP07's locks 3 and 4 shut him out on the knoll)
        H7._doors("D", a, b, (0, 1), "A", "T", 16)                     # (no lock plates on either face)
        tmp.cut(*CAVE_LEVER)                                           # MAP07's lever of the cave (THEN it works)
        live = dict(special=130, args=(CAVE if then else RUSTED,), playeruse=True, repeatspecial=True)   # NOW: its words
        tmp.line(*CAVE_LEVER, mid=("AJ7LV" + H7.LOOK) if H7.LOOK else "AJLEVR", exact=True, **live)
        # the horizon round the hill (MAP07's); THEN the ravine's east end is the low road's
        back = H7.FRONT or "AJBRICK"
        if then:
            H7.horizon([(800, 2000), (800, 2400)], back, "AJ7XR")
            H7.horizon([(800, 2592), (416, 2592), (416, 2944)], "AJ7XR", back)
        else:
            H7.horizon([(800, 2000), (800, 2592), (416, 2592), (416, 2944)], back, back)
        H7.horizon([(-992, 2592), (-992, 2016)], None, "")                # (its south end: the garden wall's corner)
        H7.horizon([(-480, 2944), (-480, 2608)], back, "")                # (its south end: on the bank, KNOLL_END)
        backdrop(tmp, L, back)
        if then:
            H7.rail(*RAILS_THEN)
            # the bridge's gate across the deck's knoll end
            tmp.line(*GATE, mid="AJ28HGA", midboth=True, blocking=True, dontpegbottom=True, exact=True,
                     special=130, args=(LOCKED,), playeruse=True, repeatspecial=True)
            # the barrier across its south end: condemned, wired to be blown (the blast takes it: Map28Blast; its
            # face to the hillside, its back AJ28HBB set by Map28Blast on the deck's side)
            tmp.line(*BARRIER, mid="AJ28HBA", midboth=True, midscale=(2, 2), blocking=True, dontpegbottom=True,
                     exact=True, id=BARRIER_ID, special=130, args=(CONDEMNED,), playeruse=True, playeruseback=True,
                     repeatspecial=True)
            low_road(tmp)
            # the sky transfer: MAP07's night (on a line between two of the hillside's sky sectors, never drawn)
            tmp.cut((32, 2000), (32, 2064))
            tmp.line((32, 2000), (32, 2064), special=190, args=(SKY_TAG, 255), upper=NIGHT_SKY)
    for sec in tmp.sectors:                     # the horizon's strips (MAP07's NIGHT) as light as the hill at this time
        if sec["light"] == H7.NIGHT:
            sec["light"] = L["hill"]
    return tmp


GARDEN_WALL = 152      # MAP07's garden wall, its coping (AJ7G3 rows 360..512 under MAP07's sky at 512)


def backdrop(tmp, L, back):
    """The west end's backdrops by day (Vadim's image1, 2026-12-08). MAP07 lays the garden wall west of the observatory
    (y 2000, x -992..-400) as one picture to the sky's 512, AJ7G3: the wall 152 high, over it firs and its night sky
    painted; the horizon west of the hill ends on the building's front to 512 (a pilaster alone in MAP28); and the
    horizon west of the knoll ends open on the ravine's north bank, where its last 32 close it with walls of rock and
    of the country, seen from the knoll as the end of a block of firs with a blue strip under it, everything behind
    cut off (a wall under the sky draws the sky above itself, and so does a closed sector under it: they hide all
    behind them). By day those read as a flat sheet, a lone pillar and a floating block. Mended in MAP28's piece
    alone, at both times:
    - the garden wall is a wall: GARDEN_WALL high (AJ28HGW: AJ7G3's coping and wall), the wood's treetops behind it
      (AJ7XT, 128 high in the opening over the wall's strip), the sky over them; it turns the corner at x -992 and
      closes the hill's west horizon at y 2016 (no pilaster); the observatory's front ends in a west face 80 deep
      over it (OBS_END, seen from the hill across OBS_END_BY, open to the sky to 512: under a lower sky the face would
      be cut off at that sky); round them strips closed under the sky, where nothing is drawn;
    - the horizon west of the knoll keeps its full height to its end, square at y 2608, on a strip of the bank's top
      (KNOLL_END, closed under the sky: the ravine's north wall and the knoll's rim as they were); its last 32 is
      AJ28HTE, the wood thinning out to two small firs: it ends with its last trees, not with a cut."""
    h = GARDEN_WALL
    shut = dict(floor=h, ceil=h, ctex="F_SKY1", ftex="AJ7XK", light=L["hill"], wall="AJ7XR", side="AJ7XR")
    wall = dict(shut, ceil=h + 128, side="AJ28HGW")                    # the treetops' 128 is the opening over it
    for r in ((-1136, 1984, -496, 2000), (-1136, 2000, -992, 2016)):
        tmp.sector(rect(*r), **wall)
    tmp.sector(rect(*OBS_END_BY), **dict(wall, ceil=512))              # by the building: the sky to its top
    tmp.sector(rect(*OBS_END), floor=512, ceil=512, ctex="F_SKY1", ftex="AJ7XK", light=L["hill"], wall=back, side=back)
    for r in ((-1152, 1968, -496, 1984), (-1152, 1984, -1136, 2016), (-512, 1904, -496, 1968), (-496, 1904, -384, 1920)):
        tmp.sector(rect(*r), **shut)                                   # what closes them, under the sky (nothing drawn)
    tmp.cut((-400, 2000), (-384, 2000))
    tmp.line((-400, 2000), (-384, 2000), mid="-")                      # (the front's piece over the face's end)
    # the treetops: hung from the opening's top (h + 128), the wall under them laid from its own top (both pegged as
    # Doom pegs them: lower-unpegged would lay the wall from the hill's sky); by the building, under its sky, lowered
    for a, b in (((-992, 2000), (-496, 2000)), ((-992, 2000), (-992, 2016)), ((-1104, 2016), (-992, 2016))):
        tmp.line(a, b, mid="AJ7XT", blocking=True)
    tmp.line((-496, 2000), (-400, 2000), mid="AJ7XT", midraise=h + 128 - 512, blocking=True)
    tmp.sector(rect(*KNOLL_END), floor=48, ceil=48, ctex="F_SKY1", ftex="AJ7XR", light=L["ravine"], wall="AJ7XR",
               side="AJ7XR")
    x, y = KNOLL_END[2] - 16, KNOLL_END[3]                             # the wood's last 32 there thins out
    tmp.cut((x, y + 32))
    tmp.line((x, y), (x, y + 32), mid="AJ28HTE", midboth=True, dontpegbottom=True)



def stretch(tmp, axis, a1, a2, walk, chan, fittings, chan_span=None, tag=STREAM_TAG):
    """One straight stretch of the low road, along x (axis 0) or y (1): the walkway from a1 to a2 across `walk` (its two
    edges), the channel across `chan` from `chan_span`'s first to its second (along the stretch), a lit fitting at each
    of `fittings` (along it) over the walkway's middle, its pool of light round it (80 long)."""
    w1, w2 = walk
    c1, c2 = chan
    s1, s2 = chan_span or (a1, a2)
    lo, hi = min(a1, s1), max(a2, s2)
    vs = sorted({a1, a2, s1, s2} | {v for f in fittings for v in (f - 40, f - 16, f + 16, f + 40) if lo < v < hi})
    r = (lambda a, b, u, v: rect(a, u, b, v)) if axis == 0 else (lambda a, b, u, v: rect(u, a, v, b))
    for a, b in zip(vs, vs[1:]):
        near = any(f - 40 <= a and b <= f + 40 for f in fittings)
        under = any(f - 16 <= a and b <= f + 16 for f in fittings)
        lit = dict(floor=PIT, ceil=PIT + 96, light=LOW_LIGHT["pool" if near else "base"], **LOW_LOOK)
        if a1 <= a and b <= a2:
            if under:
                tmp.sector(r(a, b, w1, w1 + 16), **lit)
                tmp.sector(r(a, b, w1 + 16, w2 - 16), **dict(lit, ceil=PIT + 104, ctex="AJLITE", light=LOW_LIGHT["lamp"]))
                tmp.sector(r(a, b, w2 - 16, w2), **lit)
            else:
                tmp.sector(r(a, b, w1, w2), **lit)
        if s1 <= a and b <= s2:
            tmp.sector(r(a, b, c1, c2), **dict(lit, floor=STREAM_F, ftex="AJWATER", id=tag))


def low_road(tmp):
    """THEN: the low road, one tunnel from x 800 (TUNNEL's west end) to the drop into the back lane at x 1440 (stage 3
    builds its end in the back lane's west wall, the drop and the squeeze stair). Since 2026-12-09 with a bend (part 3
    lies 1024 further north than it was first built: PLAN.md, "MAP28: the last part, "The last bus", as built"): east to
    x 1152, north up the north leg (x 1056..1152) to y 3568, east again (y 3472..3568) to the drop. The walkway 64 wide,
    the stream's channel 32 wide and 8 under it on the walkway's left going down (the north wall, the west wall, the
    north wall: STREAM_TAG running east, the north leg's BEND_TAG running north), MAP07's rock all along, a lit fitting
    every 112 over the walkway with its pool of light; the portal's lintel over its mouth."""
    x1, y1, x2, y2 = TUNNEL
    nx1, nx2 = BEND_X
    ny1, ny2 = BEND_Y
    stretch(tmp, 0, x1, nx1 + 32, WALKWAY, CHANNEL, LOW_FITTINGS[:2], chan_span=(x1, nx1))
    stretch(tmp, 1, y1, ny1 + 64, (nx1 + 32, nx2), (nx1, nx1 + 32), BEND_FITTINGS, chan_span=(CHANNEL[0], ny2),
            tag=BEND_TAG)
    stretch(tmp, 0, nx2, x2, (ny1, ny1 + 64), (ny1 + 64, ny2), LOW_FITTINGS[3:], chan_span=(nx1 + 32, x2))
    tmp.line((x1, y1), (x1, y2), upper=LINTEL, dontpegtop=True, exact=True)     # laid from the ravine's sky (512)
    # the stream runs east: Scroll_Floor(tag, no control sector, the texture only, x, y), 128 + 32 a unit a tic; up the
    # north leg it runs north
    for tag, flow, speed in ((STREAM_TAG, ((1024, y2), (1032, y2)), (128 + 16, 128)),
                             (BEND_TAG, ((nx1, 2608), (nx1, 2600)), (128, 128 + 16))):
        tmp.cut(*flow)
        tmp.line(*flow, special=223, args=(tag, 0, 0) + speed, exact=True)


def bay(c):
    """PORTERS' bay in the house's east wall (the night lab's mouth(), turned to face west): the mouth, the shutter,
    the frame behind it (both times), the plate and the shutter's causes (THEN)."""
    y1, y2 = BAY
    start_open = in_service(START if c.then else NOON)
    c.room((-64, y1, -56, y2), floor=0, ceil=96, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", light=c.light + 16)
    c.room((-56, y1, -48, y2), floor=0, ceil=96 if start_open else 0, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
           light=c.light + 16, id=SHUT[c.when], raw=heights(ceils=(0, 96), hold=True))
    c.line((-64, y1), (-64, y2), upper=T("T"))
    for x in (-56, -48):
        c.line((x, y1), (x, y2), upper=SLATS[c.when])
    c.frame((-48, y2), (-48, y1), (1, 0), BAY_FRAME, only=CLOCK_ONLY, trim=CLOCK_TRIM)


def build(m, t):
    m.align |= H7.m.align                                              # MAP07's walls are laid by where they are
    for c in (t.now, t.then):
        transplant(piece(c.when), m, c.dy)
        bay(c)
    # the frames: 103 / 123 (the bay's, built in bay()), 104 / 124 in the stump, plain
    t.frame(*STUMP_FACE, (-1, 0), STUMP_FRAME, only=(NOW, THEN))
    th, now = t.then, t.now
    # the stop THEN: the clock, its winder and switch, PORTERS' line (night.zs; map_night.py's mouth() and clock())
    th.thing(*CLOCK_AT, CLOCK_T, id=CLOCK_TID, angle=180, height=96, args=(START, 0, 100, 0, 0))
    # (no winder here since 2026-12-08: NOW's shutter follows only a stopped clock, so winding it does nothing that
    # matters; the works halt keeps both. The stop switch alone, under the clock)
    for kind, piece_, ftid in ((1, SWITCH, SWITCH_TID),):
        t.cut(*piece_, only=(NOW, THEN))
        th.line(*piece_, special=130, args=(ftid,), playeruse=True, repeatspecial=True)
        mx, my = (piece_[0][0] + piece_[1][0]) / 2, (piece_[0][1] + piece_[1][1]) / 2
        th.thing(mx - 2, my, FIXTURE_T, id=ftid, angle=180, height=40, args=(CLOCK_TID, kind))   # (2 off: not on the clock's spot)
    yc = sum(BAY) / 2
    th.thing(-65, yc, LINE_T, angle=180, height=102, args=(CLOCK_TID, SHUT[THEN], SHUT[NOW], FIRST, LAST),
             user_plate=PORTERS_PLATE)
    t.cause(-120, yc, SHUT[THEN], 2, tag=SHUT[THEN], start=1 if in_service(START) else 0)
    t.cause(-120, yc + 8, SHUT[NOW], 2, tag=SHUT[NOW], start=1 if in_service(NOON) else 0)
    # the bridge: its cause (down only), the deck at each time; the cave's bolt; the words for what is locked THEN
    # (the blast: args[1] the barrier's line, args[2] the deck's length; the plunger on the box's top)
    th.thing(40, 2140, BLAST_T, id=BRIDGE, args=(2, BARRIER_ID, DECK_BOX[3] - DECK_BOX[1], PLUNGER, 0))
    th.thing((BOX[0] + BOX[2]) / 2, (BOX[1] + BOX[3]) / 2, PLUNGER_T, id=PLUNGER, angle=0)
    th.thing(150, 2300, VOICE_T, id=CONDEMNED, args=(5, 0))
    x, y = BOARD_AT                                                    # NOW: the notice's board, its face to the knoll
    now.thing(x, y, BOARD_T, angle=90, args=(0,))
    now.thing(x, y - 1, BOARD_T, angle=270, args=(1,))
    for c in (now, th):
        c.thing(160, 2496, DECK_T, args=(BRIDGE, DECK[c.when], 128, 8, 1 if c.now else 0))
    th.thing(-400, 3120, BOLT_T, id=CAVE, args=(2, CAVE, 0, 0, 0))
    now.thing(-400, 3120, VOICE_T, id=RUSTED, args=(4, 0))
    t.locked(-400, 3200, LOCKED)
    things(t)
    # THEN's sky: every THEN sector under the sky takes MAP07's night (Static_Init on the line in piece())
    lo, hi = 2896 + 2048, 2896 + 2048 + 4096          # THEN: more than half the offset past the AjarThen thing
    for s, poly in zip(m.sectors, m.polys):
        ys = [p[1] for p in poly]
        if s["ctex"] == "F_SKY1" and min(ys) >= lo and max(ys) <= hi:
            if not s["id"]:
                s["id"] = SKY_TAG
            elif s["id"] != SKY_TAG:
                s["raw"] = dict(s["raw"], moreids=str(SKY_TAG))


def things(t):
    now, th = t.now, t.then
    # lamps: THEN lit (their pools in piece()); NOW MAP07's knoll lamps and the house's stand, by day
    for x, y in LAMPS_THEN:
        th.thing(x, y, LAMP)
    for x, y in ((-340, 2912), (-170, 2912), (110, 2912), (274, 2912), (60, 2250)):
        now.thing(x, y, LAMP)
    for c in (now, th):
        for x, y in HOUSE_LAMPS:
            c.thing(x, y, TECHLAMP)
    # NOW's company (MAP07's ambush in the house; the knoll's garden; a few on the deck; two cacodemons over the
    # ravine), thinned by skill as every Doom monster is (udmf._skills)
    now.thing(-160, 3120, 3003, angle=270, ambush=True)                 # a baron
    now.thing(-380, 3040, 69, angle=270, ambush=True)                   # a hell knight
    for x, y in ((-100, 2700), (300, 2760)):
        now.thing(x, y, 66, angle=270)                                  # revenants
    for x, y in ((-300, 2660), (60, 2860), (360, 2640)):
        now.thing(x, y, 3001, angle=270)                                # imps
    now.thing(380, 2800, 65, angle=270)                                 # a chaingunner
    for x, y, kind in ((130, 2440, 3001), (190, 2440, 3001), (160, 2530, 3002)):
        now.thing(x, y, kind, angle=90)                                 # on the deck: two imps, a demon
    for x in (-250, 480):
        now.thing(x, 2496, 3005, angle=90, height=128)                  # cacodemons over the ravine
    # health and ammunition where MAP07 has them (fewer), and THEN's store
    for x, y, kind in ((-440, 2900, 2012), (-440, 2860, 2049), (380, 2900, 2046), (-200, 3250, 2012),
                       (700, 2360, 2011), (-960, 2560, 2049), (760, 2560, 2012)):
        now.thing(x, y, kind)
    now.thing(-780, 2730, 2011)                                         # the cave, forty years on: a stimpack
    for x, y in ((-872, 2632), (-696, 2632)):
        now.thing(x, y, CANDLE)
    for x, kind in ((-860, 2012), (-800, 2049), (-740, 2046), (-700, 17)):
        th.thing(x, 2780, kind)                                         # the porters' store: on its shelves
    for x, y in ((-872, 2632), (-696, 2632)):
        th.thing(x, y, CANDLE)
    th.thing(-200, 2100, 2012)                                          # THEN on the hillside: a medikit


def lit_room(c, box, fittings, *, light, **base):
    """The room `box` (copy c's room()), with a ceiling fitting (32 by 32, AJLITE, 8 up) at each of `fittings` and a
    pool of light round it (96 across, +40): the 13th's lamps (stage 2's mend of stage 1)."""
    feats = []
    for x, y in fittings:
        feats.append(((x - 48, y - 48, x + 48, y + 48), dict(light=light + 40)))
    for x, y in fittings:
        feats.append(((x - 16, y - 16, x + 16, y + 16), dict(light=min(255, light + 96), ctex="AJLITE",
                                                             ceil=base["ceil"] + 8)))
    xs = sorted({box[0], box[2]} | {max(box[0], min(box[2], v)) for r, _ in feats for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {max(box[1], min(box[3], v)) for r, _ in feats for v in (r[1], r[3])})
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props = dict(base, light=light)
            for (a, b, cc, d), change in feats:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    props.update(change)
            c.room((x1, y1, x2, y2), **props)
