"""MAP34 "Borrowed Time", the fourth secret level (first version): MAP=MAP34 ./run.sh

PLAN.md, "MAP34 "Borrowed Time", the fourth secret level: the first version, as
decided (2026-12-01)" and "MAP34 "Borrowed Time": the first playable version".
Five puzzle rooms in a row, no monsters, on the paradox lab's rules
(src/zscript/pdox.zs; the lab is tools/map_pdox.py, whose two rooms are rooms 2
and 4 here, built by its own functions). The level's own ZScript and its tests:
src/zscript/map34.zs (MAP=MAP34 MODE=1, 3..6 tools/smoke.sh). The lab's plain
colours; THEN is the warmer one. THEN is NOW + (0, 8192) (twice the lab's: the
rooms lie in a row from y -1024 to 5184).

Each room is left by a drop of 64 (not climbed back); a room of goes' zone begins
16 past its drop, where the body is wholly over it, so that nobody stands on the
ledge inside the room and walks back out of it (which would end the room).

1. Shoot the past (no goes; floor 64). The player starts in a short corridor
   south of the hall H1 (x 0..512, y -704..-192). NOW the way on, a passage in
   the north wall (x 192..320), is walled up: a sector of cause 30 (sector tag
   10), shut in setting 0, open 128 in setting 1. In the east wall a fixed
   clocked doorway (frame 101, 121 THEN, y -320..-256), barred NOW (an
   impassable grille that shots pass); through it H1 THEN, whole, and the target
   of cause 30 on its west wall (y -288), not in sight from the corridor. Hit,
   the cause is 1 and the wall was never built (map34.zs says so).
2. The bridge and the gate (fight 2; floor 0): the lab's room 1 (map_pdox.
   bridge_room) at (0, 0); cause 31 (tag 11), the fixed doorway 102 (122 THEN).
3. The timetable (fight 3; floor -64; y 1296..3664): from the near side north,
   trench 1 with bridge 1, island 1, trench 2 with bridge 2, island 2, trench 3
   with bridge 3, the far side and a passage to the drop. Trenches 320 wide and
   96 deep. One cause (AjarPdoxCause 32, sector tag 12) of two settings: 0,
   bridges 1 and 3 up and 2 down; 1, bridge 2 up and 1 and 3 down. Its lever
   THEN on the east wall by the fixed doorway (frame 103 on island 1's east wall,
   123 THEN), thrown by USE (a second throw puts it back). Time doors on the
   west wall of every place NOW (the near side, each trench at its floor, both
   islands, the far side) and THEN; the box west of the near side.
4. On credit (fight 4; floor -128): the lab's room 2 (map_pdox.credit_room)
   moved north by 2368; gate 601, way on 602. Behind the way on a passage east
   to the drop into room 5.
5. Deeper in debt (fight 5; floor -192): the near side, credit gate C1 (tag
   611, not before 0:10), the middle room, credit gate C2 (tag 612, no wait of
   its own), and the far side, a long hall north and south (x 2464..2784, y
   2544..4976) with the time door in its east wall straight across from C2 (the
   box east of it), C1's plate at its south end and C2's at its north end (each
   1120 along the wall from the door: two seconds of running at 16 a tic, the
   plates four seconds apart), and the way on (tag 613) in its north wall; the
   exit behind it. Each plate stands on a square of its gate's colour, and the
   gate is lit in the same.
"""
import ajarmap
import ajartime
import map_pdox as lab
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM
from map_pdox import (HALL_NOW, HALL_THEN, BRIDGE, TRENCH, BOX, NEAR2, FAR2, OUT, PDOX_CAUSE_T, PDOX_ROOM_T,
                      CREDIT_GATE_T, CREDIT_WAY_T, dist, pdox_shutter)
from udmf import Map, rect

m = Map()
OFF = 8192
AT = (64, 2048)                     # the AjarThen thing: THEN is past y 2048 + OFF / 2 = 6144
t = Times(m, off=(0, OFF), at=AT)
RUN = 16                            # running, a tic (PLAN.md: "Running (16 a tic)")
SEC = 35


def B(x1, y1, x2, y2):
    return (x1, y1, x2, y2)


# === room 1: shoot the past ==================================================================================
Z1 = 64
H1 = (0, -704, 512, -192)
DOOR1 = (-320, -256)                # the barred doorway's y, in H1's east wall
TARGET1 = (12, -288)                # THEN, on H1's west wall, straight across from the doorway
CAUSE1, TAG1, FRAME1 = 30, 10, 101
START = (128, -960)
FIRST_R1 = len(m.polys)
m.sector(rect(64, -1024, 192, -704), floor=Z1, ceil=Z1 + 128, light=190, color=HALL_NOW)            # the corridor in
t.now.room(H1, floor=Z1, ceil=Z1 + 192, light=190, color=HALL_NOW)
t.then.room(H1, floor=Z1, ceil=Z1 + 192, light=225, color=HALL_THEN)
# the way on, walled up NOW (setting 0): the wall was built unless the cause is 1
m.sector(rect(192, -192, 320, -176), floor=Z1, ceil=Z1, light=190, color=HALL_NOW, id=TAG1,
         raw={"user_ceils": 1, "user_c0": Z1, "user_c1": Z1 + 128, "user_hold": 1})
m.sector(rect(192, -176, 320, 0), floor=Z1, ceil=Z1 + 128, light=190, color=HALL_NOW)             # the passage, to the drop
t.cause(256, -600, CAUSE1, 2, tag=TAG1)
t.target(*TARGET1, CAUSE1, setting=1)
for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):
    c.frame((512, DOOR1[0]), (512, DOOR1[1]), (1, 0), FRAME1, Z1, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
t.clocked(480, -288, 0, frame=FRAME1, n=1)
m.thing(64, -640, PDOX_ROOM_T, args=(0, 0, 0, FRAME1))           # (no room of goes: it only nails the doorway)
# the bars, NOW: nobody walks into the doorway, a shot goes through
t.now.line((512, DOOR1[0]), (512, DOOR1[1]), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)
m.thing(*START, 1, angle=90)
m.thing(128, -800, 2007)                                       # a clip, by the way in


def image(p):
    """Where a THEN point p is seen through the doorway, in NOW's plane (the portal line at x 528, its twin
    THEN the same + OFF, turned half round)."""
    c = (528, (DOOR1[0] + DOOR1[1]) / 2)
    return (2 * c[0] - p[0], 2 * c[1] + OFF - p[1])


def through(e, q):
    """Does the line from e to q pass the doorway's mouth (x 512) and its portal line (x 528) between its
    jambs?"""
    for x in (512, 528):
        if (q[0] - e[0]) == 0:
            return False
        s = (x - e[0]) / (q[0] - e[0])
        if not 0 < s < 1:
            return False
        y = e[1] + (q[1] - e[1]) * s
        if not DOOR1[0] < y < DOOR1[1]:
            return False
    return True


TARGET1_SEEN = image((TARGET1[0], TARGET1[1] + OFF))
# the target is not in sight from the way in (the corridor and its mouth), only from before the doorway
for x in range(64 + 16, 192 - 16 + 1, 8):
    for y in range(-1024 + 16, -704 + 48, 8):
        assert not through((x, y), TARGET1_SEEN), f"the target is seen from the way in at {x, y}"
assert through((400, -288), TARGET1_SEEN), "the target is not seen from before the doorway"

# === room 2: the bridge and the gate (the lab's room 1) ======================================================
R2 = lab.bridge_room(m, t, 2, at=(0, 0), z=0, cause=31, tag=11, frame=102, n=0, name="MAP34 room 2",
                     zone_y=(16, 1296 + 16), entry=(256, 32))

# === room 3: the timetable ===================================================================================
Y3, Z3 = 1296, -64
CAUSE3, TAG3, FRAME3 = 32, 12, 103
# along y from the near side: (name, y1, y2, kind); kind "place" or a bridge's floors (setting 0, setting 1)
UP, DOWN = Z3, Z3 - 96
BANDS = [("near", 0, 320, None), ("t1", 320, 640, (UP, DOWN)), ("isl1", 640, 960, None),
         ("t2", 960, 1280, (DOWN, UP)), ("isl2", 1280, 1600, None), ("t3", 1600, 1920, (UP, DOWN)),
         ("far", 1920, 2240, None)]
END3 = 2240                          # the far side's north wall; the passage to 2368, the drop into room 4
DOOR3 = (768, 832)                   # the fixed doorway, island 1's east wall
LEVER3 = ((512, 904), (512, 840))    # THEN, on that wall just north of it
FIRST3 = len(m.polys)
for name, y1, y2, br in BANDS:
    if br is None:
        m.sector(rect(0, Y3 + y1, 512, Y3 + y2), floor=Z3, ceil=Z3 + 192, light=190, color=HALL_NOW)
        continue
    m.sector(rect(0, Y3 + y1, 192, Y3 + y2), floor=Z3 - 96, ceil=Z3 + 192, light=170, color=TRENCH)
    m.sector(rect(192, Y3 + y1, 320, Y3 + y2), floor=br[0], ceil=Z3 + 192, light=190, color=BRIDGE, id=TAG3,
             raw={"user_floors": 1, "user_f0": br[0], "user_f1": br[1]})
    m.sector(rect(320, Y3 + y1, 512, Y3 + y2), floor=Z3 - 96, ceil=Z3 + 192, light=170, color=TRENCH)
m.sector(rect(192, Y3 + END3, 320, Y3 + END3 + 128), floor=Z3, ceil=Z3 + 160, light=190, color=HALL_NOW)    # the passage
t.then.room((0, Y3, 512, Y3 + END3), floor=Z3, ceil=Z3 + 192, light=225, color=HALL_THEN)          # THEN: whole
t.lever((512, Y3 + LEVER3[0][1]), (512, Y3 + LEVER3[1][1]), CAUSE3)
t.then.thing(470, Y3 + 872, PDOX_CAUSE_T, id=CAUSE3, args=(2, TAG3, 0, 0, 0))
for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):
    c.frame((512, Y3 + DOOR3[0]), (512, Y3 + DOOR3[1]), (1, 0), FRAME3, Z3, only=CLOCK_ONLY, trim=CLOCK_TRIM,
            color=colour)
t.clocked(480, Y3 + 800, 0, frame=FRAME3, n=2)
m.thing(64, Y3 + 64, PDOX_ROOM_T, args=(3, 0, 0, FRAME3))
# time doors on the west wall: 1 the near side (the box's opens onto it), each trench at its floor, the
# islands, the far side, and THEN across from the doorway
DOORS3 = {}
j = 1
for name, y1, y2, br in BANDS:
    mid = {"near": 128, "isl1": DOOR3[0]}.get(name, (y1 + y2) // 2 - 32)     # (the near side's: by the box)
    a, b = (0, Y3 + mid), (0, Y3 + mid + 64)
    ajartime.hall_door(m, 3, j, a, b, (-1, 0), Z3 - 96 if br else Z3, color=TRENCH if br else HALL_NOW)
    DOORS3[name] = (0, Y3 + mid + 32)
    j += 1
ajartime.hall_door(m, 3, j, (0, Y3 + OFF + DOOR3[0]), (0, Y3 + OFF + DOOR3[1]), (-1, 0), Z3, color=HALL_THEN)
DOORS3["then"] = (0, Y3 + OFF + 800)
m.sector(rect(-400, Y3 + 64, -208, Y3 + 256), floor=Z3, ceil=Z3 + 160, light=210, color=BOX)
ajartime.box_door(m, 3, 1, (-208, Y3 + 128), (-208, Y3 + 192), (1, 0), Z3, color=BOX)
ajartime.zone(m, 3, 1, -400, Y3 + 64, -208, Y3 + 256, grow=64)
ajartime.anew(m, -398, Y3 + 160, 0)
ZONE3_NOW = (-80, Y3 + 16, 592, Y3 + END3 + 128 + 16)
ZONE3_THEN = (-80, Y3 + OFF - 16, 592, Y3 + OFF + END3 + 16)
for z in (ZONE3_NOW, ZONE3_THEN):
    ajartime.zone(m, 3, 0, *z, goes=True)
assert ZONE3_NOW[1] == R2["zone"][3], "rooms 2 and 3 meet 16 past the drop"

REG3 = {name: (0, Y3 + y1, 512, Y3 + y2) for name, y1, y2, br in BANDS if br is None}
for name, y1, y2, br in BANDS:
    if br:
        REG3["bridge" + name[1]] = (192, Y3 + y1, 320, Y3 + y2)
        REG3["trench" + name[1]] = (0, Y3 + y1, 512, Y3 + y2)
REG3["then"] = (0, Y3 + OFF, 512, Y3 + OFF + END3)
REG3["passage"] = (192, Y3 + END3, 320, Y3 + END3 + 128)
LINKS3 = [("near", "bridge1", True), ("bridge1", "isl1", True), ("isl1", "bridge2", True), ("bridge2", "isl2", True),
          ("isl2", "bridge3", True), ("bridge3", "far", True), ("far", "passage", True), ("isl1", "then", True),
          ("near", "trench1"), ("bridge1", "trench1"), ("isl1", "trench1"), ("isl1", "trench2"), ("bridge2", "trench2"),
          ("isl2", "trench2"), ("isl2", "trench3"), ("bridge3", "trench3"), ("far", "trench3")]
DOORS_ON_FOOT = {"near": [DOORS3["near"]], "trench1": [DOORS3["t1"]], "isl1": [DOORS3["isl1"]],
                 "trench2": [DOORS3["t2"]], "isl2": [DOORS3["isl2"]], "trench3": [DOORS3["t3"]],
                 "far": [DOORS3["far"]], "then": [DOORS3["then"]], "passage": [(256, Y3 + END3 + 128)]}
ajartime.on_foot("MAP34 room 3", REG3, LINKS3, DOORS_ON_FOOT)
ajartime.covers(m, "MAP34 room 3", FIRST3, REG3, zone=ZONE3_NOW)
ajartime.covers(m, "MAP34 room 3 THEN", FIRST3, REG3, zone=ZONE3_THEN)
assert 640 - 320 >= 256 and 96 >= 48 and Z3 - 0 <= -48            # trenches not run across; the drop in not climbed


# The timetable, as a search: one body alone (no earlier self throws the lever) never stands on the far side.
# A state is (place, setting); the bridges stand by the setting (BANDS), the doorway joins island 1 and THEN,
# the lever THEN steps the setting on. Falling into a trench ends the go (its time door: the box, a new go,
# everything as at the start), so it leads nowhere new.
def up(bridge, s):
    return dict((n, br) for n, _, _, br in BANDS if br)[bridge][s] == UP


def moves(place, s):
    out = []
    for a, b, bridge in (("near", "isl1", "t1"), ("isl1", "isl2", "t2"), ("isl2", "far", "t3")):
        if up(bridge, s) and place in (a, b):
            out.append((b if place == a else a, s))
    if place == "isl1":
        out.append(("then", s))
    if place == "then":
        out += [("isl1", s), ("then", 1 - s)]
    return out


seen, todo = {("near", 0)}, [("near", 0)]
while todo:
    for q in moves(*todo.pop()):
        if q not in seen:
            seen.add(q)
            todo.append(q)
ALONE = sorted(seen)
assert not any(p == "far" for p, _ in seen), f"one body alone reaches the far side: {ALONE}"
assert ("isl2", 1) in seen, "one body alone should reach island 2"
# two goes: go 2 walks while the setting is 0, 1, 0 (go 1's self throws twice), and every leg is a walk
TWO = [("near", 0), ("isl1", 0), ("isl1", 1), ("isl2", 1), ("isl2", 0), ("far", 0)]
for (p, s), (q, s2) in zip(TWO, TWO[1:]):
    assert (q, s) in moves(p, s) if s == s2 else p == q, f"go 2 cannot go from {p} to {q} in setting {s}"
WALK = {("near", "isl1"): ("near", "bridge1"), ("isl1", "isl2"): ("isl1", "bridge2"), ("isl2", "far"): ("isl2", "bridge3")}
for (p, s), (q, s2) in zip(TWO, TWO[1:]):
    if p != q:
        a, b = WALK[(p, q)]
        assert (a, b, True) in LINKS3, f"{a} to {b} is not on foot"
# and the timings, on foot (8 a tic): a bridge takes MOVE_TICS (then.zs, 64) to rise, so go 2 is over bridge 2
# only if go 1's two throws are at least that and a walk over it (320 and a body) apart; go 1 reaches the lever
# from where it lands in GO1_TO_LEVER, and go 2 is on island 1 from the box's door in GO2_TO_ISL1 (the test,
# MODE 3, throws at 0:08 and 0:13)
MOVE_TICS = 64
GO1_TO_LEVER = ajartime.walk((256, Y3 + 32), (256, Y3 + 700), (440, Y3 + 800), (600, Y3 + 800)) + \
    ajartime.walk((440, Y3 + 800), (480, Y3 + 872))
GO2_TO_ISL1 = ajartime.walk((0, Y3 + 160), (256, Y3 + 300), (256, Y3 + 700))
THROWS_APART = MOVE_TICS + (320 + 32) / 8
assert ajartime.walk(DOORS3["isl1"], (480, Y3 + 800)) / 8 < 2 * SEC, "the doorway is far from island 1's time door"

# === room 4: on credit (the lab's room 2) ====================================================================
DY4, Z4 = 3664 - 1296, -128
R4 = lab.credit_room(m, 4, at=(0, DY4), z=Z4, gate=601, way=602, name="MAP34 room 4", ledge=16)
assert R4["zones"][0][1] == ZONE3_NOW[3], "rooms 3 and 4 meet 16 past the drop"
# behind the way on: a passage east to the drop into room 5 (out of the room's zones)
m.sector(rect(1376, DY4 + 1328, 1600, DY4 + 1456), floor=Z4, ceil=Z4 + 160, light=200, color=OUT)

# === room 5: deeper in debt ==================================================================================
Z5 = -192
YM = 3760                            # the middle of the gates, the time door and the way across
NS5, M5, F5 = (1600, 3632, 1920, 3888), (1936, 3632, 2448, 3888), (2464, 2544, 2784, 4976)
C1, C2, WAY5 = 611, 612, 613
COL1, COL2 = 0x90B0FF, 0xFFB070      # C1's colour (its plate's square and its gate's light), C2's
TDOOR5 = (2784, YM)                  # the time door's mouth, in F5's east wall
P1, P2 = (2744, YM - 1120), (2744, YM + 1120)
FIRST5 = len(m.polys)
m.sector(rect(*NS5), floor=Z5, ceil=Z5 + 192, light=200, color=NEAR2)
pdox_shutter(m, (1920, YM - 32), (1920, YM + 32), (1, 0), Z5, C1, CREDIT_GATE_T, color=COL1)
m.sector(rect(*M5), floor=Z5, ceil=Z5 + 192, light=200, color=HALL_NOW)
pdox_shutter(m, (2448, YM - 32), (2448, YM + 32), (1, 0), Z5, C2, CREDIT_GATE_T, color=COL2)
# F5, with a band across it under each plate in its gate's colour
cuts = [F5[1], P1[1] - 40, P1[1] + 40, P2[1] - 40, P2[1] + 40, F5[3]]
for y1, y2 in zip(cuts, cuts[1:]):
    band = COL1 if y1 == P1[1] - 40 else COL2 if y1 == P2[1] - 40 else None
    m.sector(rect(F5[0], y1, F5[2], y2), floor=Z5, ceil=Z5 + 192, light=220 if band else 200, color=band or FAR2)
ajartime.shutter_plate(m, *P1, C1)
ajartime.shutter_plate(m, *P2, C2)
pdox_shutter(m, (2592, 4992), (2656, 4992), (0, -1), Z5, WAY5, CREDIT_WAY_T)       # W5, worked from the exit side
m.thing(1660, 3660, PDOX_ROOM_T, args=(5, C1, WAY5, 0, 10))                       # C1: not before 0:10
m.thing(1660, 3860, PDOX_ROOM_T, args=(5, C2, 0, 0, 0))                           # C2: no wait of its own
ajartime.hall_door(m, 5, 1, (2784, YM - 32), (2784, YM + 32), (1, 0), Z5, color=FAR2)
m.sector(rect(2944, YM - 96, 3136, YM + 96), floor=Z5, ceil=Z5 + 160, light=210, color=BOX)
ajartime.box_door(m, 5, 1, (2944, YM - 32), (2944, YM + 32), (-1, 0), Z5, color=BOX)
ajartime.zone(m, 5, 1, 2944, YM - 96, 3136, YM + 96, grow=64)
ajartime.anew(m, 3134, YM, 180)
ZONES5 = [(NS5[0] + 16, NS5[1] - 8, 1928, NS5[3] + 8),          # the near side (16 past the drop) with C1's first half
          (1928, M5[1] - 8, 2456, M5[3] + 8),                    # the middle with C1's second half and C2's first
          (2456, F5[1] - 8, 2848, 4984)]                         # the far side with C2's second half, the stub, to W5
for z in ZONES5:
    ajartime.zone(m, 5, 0, *z, goes=True)
assert ZONES5[2][2] < 2944 - 64, "room 5's box zone and hall zone overlap"
R5 = {"near5": NS5, "mid5": M5, "far5": F5}
ajartime.on_foot("MAP34 room 5", R5, [("near5", "mid5"), ("mid5", "far5")], {"far5": [TDOOR5]})   # the gates always open towards it
ajartime.covers(m, "MAP34 room 5", FIRST5, R5, zone=(NS5[0], F5[1], 2848, F5[3]))
# the plates: four seconds of running apart, each within two of the time door (to where one stands on it, 28
# from its middle); 256 or more from their gates; off go 1's way from C2 to the time door
assert dist(P1, P2) >= 4 * SEC * RUN, f"the plates are {dist(P1, P2):.0f} apart"
for p, g in ((P1, (1928, YM)), (P2, (2456, YM))):
    assert dist(p, TDOOR5) - 28 <= 2 * SEC * RUN, f"a plate is {dist(p, TDOOR5):.0f} from the time door"
    assert dist(p, g) >= 256, "a plate is too near its gate"
    assert abs(p[1] - YM) >= 64, "a plate stands on the way from C2 to the time door"
    assert F5[0] + 40 <= p[0] - 28 and p[0] + 28 <= F5[2] and F5[1] + 40 <= p[1] - 28 and p[1] + 28 <= F5[3] - 40
# the exit, behind W5
m.sector(rect(2560, 4992, 2688, 5120), floor=Z5, ceil=Z5 + 160, light=200, color=OUT)
m.sector(rect(2560, 5120, 2688, 5184), floor=Z5, ceil=Z5 + 160, light=230, color=OUT, ftex="AJTRIMF")
m.line((2560, 5120), (2688, 5120), special=243, playercross=True)
m.line((2560, 5184), (2688, 5184), mid="AJEXIT", exact=True)
assert Z4 - Z5 >= 48 and 1600 - 1376 >= 64

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
# NOW lies within half the shift of the AjarThen thing, THEN beyond it; no THEN copy on anything
HALF = AT[1] + OFF / 2
then_polys = [p for p in m.polys if min(q[1] for q in p) > HALF]
now_polys = [p for p in m.polys if max(q[1] for q in p) < HALF]
assert len(then_polys) + len(now_polys) == len(m.polys), "a sector lies across the line between NOW and THEN"
assert all(min(q[1] for q in p) > AT[1] - OFF / 2 for p in now_polys), "a NOW room lies past half the shift"
assert all(max(q[1] for q in p) < AT[1] + 3 * OFF / 2 for p in then_polys)

MEASURE = [f"MAP34: one body alone in room 3 reaches {', '.join(f'{p}/{s}' for p, s in ALONE)}; never the far side",
           f"    room 3: go 1 at the lever in {GO1_TO_LEVER / 8:.0f} tics on foot, go 2 on island 1 in "
           f"{GO2_TO_ISL1 / 8:.0f}; the throws at least {THROWS_APART:.0f} tics apart for go 2 to cross bridge 2",
           f"    room 5's plates {dist(P1, P2):.0f} apart ({dist(P1, P2) / RUN / SEC:.2f} s running), "
           f"{dist(P1, TDOOR5):.0f} and {dist(P2, TDOOR5):.0f} from the time door"]

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
