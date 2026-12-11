"""The four-times lab (map ROUND): MAP=ROUND ./run.sh

The machinery MAP30 needs (PLAN.md, "MAP30: what the tools take at four times, and the untying's graph"), at four
times in one map: BEFORE (ten years before THEN), THEN, NOW (forty after THEN) and AFTER (forty after NOW), the
first map with BEFORE and AFTER together (tools/ajarthen.py, Times(before=True, old=True, after=True,
after_open=True)). Stock walls (MAP11's looks, as the leak lab's): nothing drawn new. NOW's coordinates; THEN y +
4096, BEFORE y + 8192, AFTER y - 4096.

The same ground at each time:
  The street, y 0..256, ceiling 160, in four pieces along x: R0 0..512 (the square, with the stop), R1 528..1040,
  R2 1056..1568, R3 1584..2096; a gateway 128 wide (y 64..192, ceiling 128) through the 16 of wall between each two.
  Three frames in the street's north wall, each beside the gateway out of its piece: a (101) in R0, b (102) in R1,
  c (103) in R2.
  Three rooms north of it, built as night rooms are in plan (stock walls): X1 x 96..416 over R0, X2 624..944 over R1,
  X3 1152..1472 over R2, y 400..656, floors 48, 96, 144. Each has its door's far side in the north wall (RED 201 in
  X1, BLUE 202 in X2, GREEN 203 in X3) and facing it in the south wall a frame that takes that door only (h1 104
  RED, h2 105 BLUE, h3 106 GREEN: only=5, a plain frame for one door, no way out; its brass inlaid with the
  colour).
  BEFORE, THEN and NOW the rooms are entered only through a door's line or from the next room: X3 -> X2 -> X1, one
  way (a passage at the higher room's floor that drops 48 into the lower one), and each room has a way out to the
  street, out only (a passage that drops into its piece: X1 48, X2 96, X3 144). BEFORE only, the wall between R2
  and X3 is not built: a flight of six steps from R2 up to X3 (x 1376..1456), walked both ways.
  AFTER the rooms are Doom's and sealed (no passages), two imps in each: entered only through an old door standing
  open, and left the same way.
The doors: RED (D1) hangs NOW in a, BLUE (D2) THEN in b, GREEN (D3) BEFORE in c. By the old-door law RED has an old
self AFTER (forty years), BLUE NOW (forty) and AFTER (eighty), GREEN THEN (ten), NOW (fifty) and AFTER (ninety); the
old selves AFTER stand open onto the far side AFTER (then.zs, Times(after_open=True)).
The bus's line: at the stop, R0's south wall, three fixed doorways between neighbouring times, each behind a squeeze
(no door rides it): 151 NOW / 251 AFTER (x 64..128), 152 NOW / 252 THEN (192..256), 153 THEN / 253 BEFORE
(320..384). Stock doorways, no bus drawn.
The leak AFTER (leak.zs; regions in the copy AFTER): R1, R2, R3 are regions 1, 2, 3; X1, X2, X3 the sources 4, 5,
6. Frame a's recess AFTER (161) is of R1, b's (162) of R2, c's (163) of R3: an old self open there joins that
stretch to its far side's room, a source. A stretch taken: Doom's look, its tenants (an imp or two), and Doom's wall
across the gateway into it from the piece before (the gateway's sector, the region's tag 40 + n: its ceiling down
on its floor while taken). R0 is no region: the square is never Doom's.
The goal: R3's east end AFTER, a squeeze (empty hands) into a small room whose middle line ends the level.
The player starts AFTER in R0. The checks are src/zscript/roundtest.zs (MODE=1..6 tools/smoke.sh).
"""
import ajarmap
import ajarthen
from ajarmap import RED, BLUE, GREEN
from ajarthen import Times, NOW, THEN, BEFORE, AFTER, CO, LA, FC, FA, KC, KA, heights, leak, DOOMS, THEN_ID
from udmf import Map

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are
# AFTER as light as NOW (ajarthen.LIGHT's AFTER, 96, left the square nearly black: Vadim could not read frame a, the
# gateway and Doom's wall from the start spot): the square always, a stretch once freed; a taken stretch has the leak's
# light (LIGHT_D), the sealed rooms their own
t = Times(m, at=(1000, 200), before=True, old=True, after=True, after_open=True)
t.after.light = ajarthen.LIGHT[NOW]

TIMES = (NOW, THEN, BEFORE, AFTER)
EARLIER = (NOW, THEN, BEFORE)               # the times the rooms are open
STEP = {w: THEN_ID * ajarthen.ID_STEP[w] for w in TIMES}     # a copy's ids: NOW's + this
TN = {BEFORE: "B", THEN: "T", NOW: "N", AFTER: "A"}

CEIL = 160
PIECE = [(0, 512), (528, 1040), (1056, 1568), (1584, 2096)]  # R0..R3, x; y 0..256
GATE = [(512, 528), (1040, 1056), (1568, 1584)]             # the gateways R0/R1, R1/R2, R2/R3, x
GY = (64, 192)                                               # ... y
GATE_CEIL = 128
R1, R2, R3, X1, X2, X3 = range(1, 7)                         # the regions AFTER (leak.zs)
GATE_TAG = {R1: 41, R2: 42, R3: 43}                          # the gateway into each stretch AFTER: its region's tag

FRAME_A, FRAME_B, FRAME_C, HOME1, HOME2, HOME3 = 101, 102, 103, 104, 105, 106
LINE_FRAME = {FRAME_A: (400, 464), FRAME_B: (912, 976), FRAME_C: (1488, 1552)}     # in the street's north wall, x
TAKES = {FRAME_A: R1, FRAME_B: R2, FRAME_C: R3}              # the stretch each frame's recess AFTER is of
ROOM = {X1: (96, 400, 416, 656), X2: (624, 400, 944, 656), X3: (1152, 400, 1472, 656)}
FLOOR = {X1: 48, X2: 96, X3: 144}
COLOUR = {X1: RED, X2: BLUE, X3: GREEN}
HOME = {X1: HOME1, X2: HOME2, X3: HOME3}
EXIT = {X1: 112, X2: 640, X3: 1168}                          # each room's way out to the street, 64 wide, x
CHAIN = {X2: (416, 624), X3: (944, 1152)}                    # the passage from the room into the next one west, x
CHAIN_Y = (560, 624)
STAIRS = (1376, 1456)                                        # BEFORE: the open ground from R2 up to X3, x
BUS = {1: (64, NOW, AFTER), 2: (192, NOW, THEN), 3: (320, THEN, BEFORE)}     # doorway n: x, its frame end's time, far end's
END_SQUEEZE = (104, 152)                                     # AFTER: in R3's east wall, y
END_ROOM = (2112, 32, 2304, 224)
LIMBO = (2560, 400, 3072, 912)                               # AFTER

STREET = dict(wall=CO, ftex=FC, ctex=KC, ceil=CEIL)
ROOMS = dict(wall=LA, ftex=FA, ctex=KA)
# Doom's looks (the IWAD's textures by name: nothing of id's is in the repository)
STREET_D = t.look({CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"}, when=AFTER)
ROOM_D = dict(wall="BROWN1", ftex="FLOOR5_1", ctex="CEIL5_1")
LIGHT_D = {"street": 176, "room": 144}
PRECACHE = ("STARTAN3", "FLOOR4_8", "CEIL3_5", "BROWN1", "FLOOR5_1", "CEIL5_1")     # (src/mapinfo.txt)


def region_of(first, n, when=AFTER):
    """The sectors made since `first` in the copy `when` are of region n (a frame's or a far side's recess and stub)."""
    lo, hi = t.by[when].dy - 2048, t.by[when].dy + 2048
    for s, poly in zip(m.sectors[first:], m.polys[first:]):
        if all(lo < p[1] < hi for p in poly):
            s["raw"] = dict(s["raw"], user_leak=n)


# --- the street ---------------------------------------------------------------------------------------------------
for k, (x1, x2) in enumerate(PIECE):
    after = dict(raw=leak(k, STREET_D, LIGHT_D["street"])) if k else {}
    t.room((x1, 0, x2, 256), **STREET, after=after)
for k, (x1, x2) in enumerate(GATE, 1):
    t.room((x1, GY[0], x2, GY[1]), **dict(STREET, ceil=GATE_CEIL),
           after=dict(id=GATE_TAG[k], raw=dict(leak(k, STREET_D, LIGHT_D["street"]), **heights(ceils=(GATE_CEIL, 0), hold=True))))
# the frames a, b, c: AFTER each recess is of the stretch beyond its gateway
for n, (x1, x2) in LINE_FRAME.items():
    first = len(m.sectors)
    t.frame((x1, 256), (x2, 256), (0, 1), n)
    region_of(first, TAKES[n])

# --- the rooms ----------------------------------------------------------------------------------------------------
for x, box in ROOM.items():
    f = FLOOR[x]
    t.room(box, **ROOMS, floor=f, ceil=f + 128, after=dict(ROOM_D, light=LIGHT_D["room"], raw=leak(x)))
    x1, y1, x2, y2 = box
    first = len(m.sectors)
    t.far((x1 + 128, y2), (x1 + 192, y2), (0, 1), COLOUR[x], floor=f)
    region_of(first, x)
    first = len(m.sectors)
    c = COLOUR[x]
    for cp in t.copies:                     # its home frame: that door only (a plain frame for one door: no way out)
        cp.frame((x1 + 128, y1), (x1 + 192, y1), (0, -1), HOME[x], f, home=cp.far_line(c), only=5,
                 trim=(f"AJXA{c}", f"AJXF{c}"))
    region_of(first, x)
    # BEFORE, THEN, NOW: its way out to the street (a drop into its piece), and the way from it into the next room
    e = EXIT[x]
    t.room((e, 256, e + 64, y1), **dict(STREET, floor=f, ceil=f + 96), only=EARLIER)
    if x in CHAIN:
        a, b = CHAIN[x]
        t.room((a, CHAIN_Y[0], b, CHAIN_Y[1]), **dict(STREET, floor=f, ceil=f + 96), only=EARLIER)
# BEFORE: the open ground between R2 and X3, six steps up
for i in range(6):
    y = 256 + 24 * i
    t.before.room((STAIRS[0], y, STAIRS[1], y + 24), **ROOMS, floor=24 * (i + 1), ceil=FLOOR[X3] + 128)

# --- the bus's line: three doorways between neighbouring times, each behind a squeeze ------------------------------
for n, (x0, a, b) in BUS.items():
    for w in (a, b):
        cp = t.by[w]
        cp.room((x0, -96, x0 + 64, -16), **dict(STREET, ceil=96))
        ajarmap.squeeze(m, cp.P((x0 + 8, 0)), cp.P((x0 + 56, 0)), (0, -1), 0)
    t.used(150 + n, f"the bus's doorway {n}")
    t.used(250 + n, f"the bus's doorway {n}, its far end")
    ajarmap.doorway(m, n, t.by[a].P((x0, -96)), t.by[a].P((x0 + 64, -96)), (0, -1), 0,
                    t.by[b].P((x0, -96)), t.by[b].P((x0 + 64, -96)), (0, -1), 0)

# --- AFTER: the goal, a squeeze into a small room whose middle line ends the level ---------------------------------
ajarmap.squeeze(m, t.after.P((2096, END_SQUEEZE[0])), t.after.P((2096, END_SQUEEZE[1])), (1, 0), 0)
ex1, ey1, ex2, ey2 = END_ROOM
mid = (ex1 + ex2) // 2
for box in ((ex1, ey1, mid, ey2), (mid, ey1, ex2, ey2)):
    t.after.room(box, **dict(ROOMS, ceil=128), light=144)
t.after.line((mid, ey1), (mid, ey2), special=243, args=(), playercross=True, repeatspecial=False)

# --- the doors, hung at the start ---------------------------------------------------------------------------------
ajarmap.door(m, RED, *t.now.P((432, 200)), frame=FRAME_A)                     # D1, NOW in a
ajarmap.door(m, BLUE, *t.then.P((944, 200)), frame=FRAME_B + STEP[THEN])       # D2, THEN in b
ajarmap.door(m, GREEN, *t.before.P((1520, 200)), frame=FRAME_C + STEP[BEFORE])  # D3, BEFORE in c

# --- AFTER: the tenants (Doom's commonest), the regions, limbo ----------------------------------------------------
TENANTS = {R1: ((700, 80, 3001), (880, 180, 3001), (980, 128, 3004)),
           R2: ((1200, 80, 3001), (1400, 180, 3001)),
           R3: ((1750, 80, 3001), (1950, 180, 3004)),
           X1: ((140, 450, 3001), (380, 610, 3001)),
           X2: ((670, 450, 3001), (900, 610, 3001)),
           X3: ((1200, 450, 3001), (1420, 610, 3001))}
for n, spots in TENANTS.items():
    for x, y, kind in spots:
        t.after.thing(x, y, kind, angle=270 if n >= X1 else 180, id=DOOMS, skill=1)
for n in (R1, R2, R3):
    x1, x2 = PIECE[n]
    t.region(n, (x1 + x2) / 2, 128, tag=GATE_TAG[n], when=AFTER)
for n, (x1, y1, x2, y2) in ROOM.items():
    t.region(n, (x1 + x2) / 2, (y1 + y2) / 2, source=True, when=AFTER)
t.limbo(LIMBO, when=AFTER, **dict(STREET, ceil=128))
t.after.thing(64, 128, 1)                                                     # the player: AFTER, in R0

# --- the times' ids ------------------------------------------------------------------------------------------------
problems = ajarthen.check_ids(m)
assert not problems, problems


# --- the proof (tools/solve.py with four times: afters, after_open, "free"; the session's model m30c.py) -----------
def R(name, w):
    return f"{name}@{TN[w]}"


_frames = {FRAME_A: "R0", FRAME_B: "R1", FRAME_C: "R2", HOME1: "X1", HOME2: "X2", HOME3: "X3"}
_walk = []
for w in EARLIER:
    for a, b in (("R0", "R1"), ("R1", "R2"), ("R2", "R3")):
        _walk += [(R(a, w), R(b, w)), (R(b, w), R(a, w))]
    _walk += [(R("X3", w), R("X2", w)), (R("X2", w), R("X1", w))]                  # one way: drops
    _walk += [(R("X1", w), R("R0", w)), (R("X2", w), R("R1", w)), (R("X3", w), R("R2", w))]     # out only
for (a, b), f in ((("R0", "R1"), FRAME_A), (("R1", "R2"), FRAME_B), (("R2", "R3"), FRAME_C)):
    free = {"free": f + STEP[AFTER]}                 # AFTER: Doom's wall across the gateway while a door fills that frame
    _walk += [(R(a, AFTER), R(b, AFTER), "", None, free), (R(b, AFTER), R(a, AFTER), "", None, free)]
_walk += [(R("R2", BEFORE), R("X3", BEFORE)), (R("X3", BEFORE), R("R2", BEFORE))]   # the open ground
for u, v in ((AFTER, NOW), (NOW, THEN), (THEN, BEFORE)):                           # the bus: no door rides it
    _walk += [(R("R0", u), R("R0", v), "", "squeeze"), (R("R0", v), R("R0", u), "", "squeeze")]
_walk += [(R("R3", AFTER), "end", "", "squeeze")]

PUZZLE = dict(
    start=R("R0", AFTER), goal="end", old=True, after_open=True,
    names={RED: "RED (D1)", BLUE: "BLUE (D2)", GREEN: "GREEN (D3)"},
    frames={n + STEP[w]: R(r, w) for n, r in _frames.items() for w in TIMES},
    twins={n: n + STEP[THEN] for n in _frames},
    befores={n + STEP[THEN]: n + STEP[BEFORE] for n in _frames},
    afters={n: n + STEP[AFTER] for n in _frames},
    only={HOME[x] + STEP[w]: COLOUR[x] for x in HOME for w in TIMES},
    doors={COLOUR[x]: dict(home=R(f"X{x - 3}", NOW), home_then=R(f"X{x - 3}", THEN), home_before=R(f"X{x - 3}", BEFORE),
                           home_after=R(f"X{x - 3}", AFTER), frame=f)
           for x, f in ((X1, FRAME_A), (X2, FRAME_B + STEP[THEN]), (X3, FRAME_C + STEP[BEFORE]))},
    walk=_walk,
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
