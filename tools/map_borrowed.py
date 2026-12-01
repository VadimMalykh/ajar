"""MAP34 "Borrowed Time", the fourth secret level (second version): MAP=MAP34 ./run.sh

PLAN.md, "MAP34 "Borrowed Time", the fourth secret level: the first version, as
decided (2026-12-01)", "MAP34 "Borrowed Time": the first playable version" and
"MAP34 "Borrowed Time": the second version". Puzzle rooms in a row, no monsters,
on the paradox lab's rules (src/zscript/pdox.zs; the lab is tools/map_pdox.py,
whose two rooms are rooms 2 and 4 here, built by its own functions). The level's
tests: src/zscript/map34.zs (MAP=MAP34 MODE=1, 3..8 tools/smoke.sh). THEN is NOW +
(0, 8192) (twice the lab's: the rooms lie in a row from y 0 to 5184).

There is no room 1 any more (the second version cut "Shoot the past": a shot that
opens a doorway had nothing of time in it). Rooms and fights keep their numbers,
2 to 6. The player starts in room 2 where the lab's start is; no weapon lies in
the level.

Rooms 2 and 3 are one hall at two ages (map_pdox.dress, aged_bridge_room): THEN
the same trenches, bridges and doorway as NOW, new (MAP11's look 2, full light);
NOW the same hall forty years on (look 3: dimmer, some lamps dead, the floor
stained, the bridges rusted); a bay number painted by each bridge, fresh THEN and
faded NOW. The lever moves THEN's bridges over then.zs's 64 tics, as a machine in
front of whoever throws it; NOW's are at once in the new state, with a shimmer
(the cause's user_snapnow). The lever NOW is there, seized with rust, drawn as the
past left it (ajarthen.Times.seized). Every place and trench, at either time, has
a time door on foot (a trench's east half too).

Each room is left by a drop of 64 (not climbed back); a room of goes' zone begins
16 past its drop, where the body is wholly over it, so that nobody stands on the
ledge inside the room and walks back out of it (which would end the room).

2. The bridge and the gate (fight 2; floor 0): the lab's room 1 (map_pdox.
   bridge_room, aged) at (0, 0); cause 31 (tag 11), the fixed doorway 102 (122
   THEN); the player starts on its near side.
3. The timetable (fight 3; floor -64; y 1296..3664): from the near side north,
   trench 1 with bridge 1, island 1, trench 2 with bridge 2, island 2, trench 3
   with bridge 3, the far side and a passage to the drop (THEN: to a wall).
   Trenches 320 wide and 96 deep. One cause (AjarPdoxCause 32, sector tag 12) of
   two settings: 0, bridges 1 and 3 up and 2 down; 1, bridge 2 up and 1 and 3
   down, at both times. Its lever on the east wall by the fixed doorway (frame 103
   on island 1's east wall, 123 THEN), live THEN (a second throw puts it back),
   seized NOW. Time doors on the west wall of every place and every trench's west
   half, at both times, and on the east wall of every trench's east half; the box
   west of the near side.
4. On credit (fight 4; floor -128): the lab's room 2 (map_pdox.credit_room)
   moved north by 2368; gate 601, way on 602; the gate and a band under its plate
   blue (as room 5's C1), and a window beside the gate. Behind the way on a
   passage east to the drop into room 5.
5. Deeper in debt (fight 5; floor -192): the near side, credit gate C1 (tag
   611, not before 0:10), the middle room, credit gate C2 (tag 612, no wait of
   its own), and the far side, a long hall north and south (x 2464..2784, y
   2544..4976) with the time door in its east wall straight across from C2 (the
   box east of it), C1's plate at its south end and C2's at its north end (each
   1120 along the wall from the door: two seconds of running at 16 a tic, the
   plates four seconds apart), and the way on (tag 613) in its north wall; the
   exit behind it. Each plate stands on a band of its gate's colour, and the
   gate is lit in the same. Beside each gate, north of it, a window (seen through,
   never walked): from the far hall one sees into the middle room, and along y
   3840 through both into the near side. Behind W5 a passage (128 wide, floor
   -192) round the far hall's north-east corner, east under room 6's box and back
   north to the drop into room 6 (NOW lies under y 6144 and room 6 is come into
   from the south, so it turns back: about 1700 long).
6. The found door (fight 6; floor -256): the found door lab's room
   (map_found.found_room) at (3520, 4928); the fixed clocked doorway 104 (124
   THEN, the clocked door number 3), F 105 (125 THEN; the found door is GREEN),
   the shutter S tag 631, the way on W tag 632. Old doors are on (Times(old=True))
   for it; no colour door hangs anywhere else. Behind W the passage on.
The gates' colours (user_colour on their things) are their marks on the go bar.
"""
import ajarmap
import ajartime
import gfx_institute
import map_pdox as lab
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM
from map_pdox import (BOX, NEAR2, FAR2, OUT, PDOX_CAUSE_T, PDOX_ROOM_T, CREDIT_GATE_T, CREDIT_WAY_T, HALL_NOW,
                      dist, pdox_shutter, gate_window)
from udmf import Map, rect

m = Map()
m.align |= gfx_institute.ALIGNED            # MAP11's walls (rooms 2 and 3) are laid by where they are
OFF = 8192
AT = (64, 2048)                     # the AjarThen thing: THEN is past y 2048 + OFF / 2 = 6144
t = Times(m, off=(0, OFF), at=AT, old=True)     # old doors on (then.zs): room 6's found door (no colour door elsewhere)
RUN = 16                            # running, a tic (PLAN.md: "Running (16 a tic)")
SEC = 35
START = (256, 64)                   # the lab's own start, on room 2's near side
SEIZED2, SEIZED3 = 6031, 6032       # the seized levers' things (their causes' tids + 6000)

# === room 2: the bridge and the gate (the lab's room 1, at two ages) ==========================================
R2 = lab.bridge_room(m, t, 2, at=(0, 0), z=0, cause=31, tag=11, frame=102, n=0, name="MAP34 room 2",
                     zone_y=(-16, 1296 + 16), start=START, entry=START, aged=dict(seized=SEIZED2, bay=1))

# === room 3: the timetable ===================================================================================
Y3, Z3 = 1296, -64
CAUSE3, TAG3, FRAME3 = 32, 12, 103
# along y from the near side: (name, y1, y2, kind); kind "place" or a bridge's floors (setting 0, setting 1)
UP, DOWN = Z3, Z3 - 96
BANDS = [("near", 0, 320, None), ("t1", 320, 640, (UP, DOWN)), ("isl1", 640, 960, None),
         ("t2", 960, 1280, (DOWN, UP)), ("isl2", 1280, 1600, None), ("t3", 1600, 1920, (UP, DOWN)),
         ("far", 1920, 2240, None)]
LAMP3 = {"near": True, "isl1": False, "isl2": True, "far": False, "t1": True, "t2": False, "t3": True}
END3 = 2240                          # the far side's north wall; the passage to 2368, the drop into room 4
DOOR3 = (768, 832)                   # the fixed doorway, island 1's east wall
LEVER3 = ((512, 904), (512, 840))    # on that wall just north of it: live THEN, seized NOW
FIRST3 = len(m.polys)
for name, y1, y2, br in BANDS:
    if br is None:
        t.room((0, Y3 + y1, 512, Y3 + y2), floor=Z3, ceil=Z3 + 192,
               **lab.dress("place", lamp=LAMP3[name], stain=not LAMP3[name]))
        continue
    t.room((0, Y3 + y1, 192, Y3 + y2), floor=Z3 - 96, ceil=Z3 + 192, **lab.dress("trench"))
    t.room((192, Y3 + y1, 320, Y3 + y2), floor=br[0], ceil=Z3 + 192, id=TAG3,                # the bridge, at both times
           raw={"user_floors": 1, "user_f0": br[0], "user_f1": br[1]}, **lab.dress("bridge", lamp=LAMP3[name]))
    t.room((320, Y3 + y1, 512, Y3 + y2), floor=Z3 - 96, ceil=Z3 + 192, **lab.dress("trench"))
_d = lab.dress("place")
t.now.room((192, Y3 + END3, 320, Y3 + END3 + 128), floor=Z3, ceil=Z3 + 160, wall=_d["wall"], **_d["now"])   # the passage
t.then.room((192, Y3 + END3, 320, Y3 + END3 + 128), floor=Z3, ceil=Z3 + 160, wall=_d["wall"], **_d["then"])  # (THEN: to a wall)
t.lever((512, Y3 + LEVER3[0][1]), (512, Y3 + LEVER3[1][1]), CAUSE3)
t.seized((512, Y3 + LEVER3[0][1]), (512, Y3 + LEVER3[1][1]), CAUSE3, SEIZED3, (470, Y3 + 872))
t.then.thing(470, Y3 + 872, PDOX_CAUSE_T, id=CAUSE3, args=(2, TAG3, 0, 0, 0), user_snapnow=1)
for c in t.copies:
    c.frame((512, Y3 + DOOR3[0]), (512, Y3 + DOOR3[1]), (1, 0), FRAME3, Z3, only=CLOCK_ONLY, trim=CLOCK_TRIM)
t.clocked(480, Y3 + 800, 0, frame=FRAME3, n=2)
m.thing(64, Y3 + 64, PDOX_ROOM_T, args=(3, 0, 0, FRAME3))
# the bay numbers, on the east wall of each trench (its east half), fresh THEN and faded NOW
for name, y1, y2, br in BANDS:
    if br:
        a, b = (512, Y3 + y1 + 112), (512, Y3 + y1 + 176)
        t.cut(a, b)
        for c in t.copies:
            c.line(a, b, mid=f"AJ34N{name[1]}{c.look}", exact=True)
# time doors (hall lines 3301..): 1 the near side (the box's opens onto it), 2 trench 1 (west half, at its
# floor), 3 island 1, 4 trench 2, 5 island 2, 6 trench 3, 7 the far side; 8 THEN island 1 (across from the
# doorway); 9 to 14 THEN's near side, trenches 1 and 2, island 2, trench 3, far side; 15 to 17 the trenches' east
# halves (east wall, south of the bay number), 18 to 20 the same THEN
DOORS3 = {}
j = 1


def door3(key, a, b, out, floor):
    global j
    ajartime.hall_door(m, 3, j, a, b, out, floor)
    DOORS3[key] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    j += 1


def mid3(name, y1, y2):
    return {"near": 128, "isl1": DOOR3[0]}.get(name, (y1 + y2) // 2 - 32)     # (the near side's: by the box)


for name, y1, y2, br in BANDS:
    mid = mid3(name, y1, y2)
    door3(name, (0, Y3 + mid), (0, Y3 + mid + 64), (-1, 0), Z3 - 96 if br else Z3)
door3("isl1T", (0, Y3 + OFF + DOOR3[0]), (0, Y3 + OFF + DOOR3[1]), (-1, 0), Z3)
for name, y1, y2, br in BANDS:
    if name != "isl1":
        mid = mid3(name, y1, y2)
        door3(name + "T", (0, Y3 + OFF + mid), (0, Y3 + OFF + mid + 64), (-1, 0), Z3 - 96 if br else Z3)
for dy, sfx in ((0, ""), (OFF, "T")):
    for name, y1, y2, br in BANDS:
        if br:
            door3(name + "E" + sfx, (512, Y3 + dy + y1 + 32), (512, Y3 + dy + y1 + 96), (1, 0), Z3 - 96)
assert j - 1 == 20 and j < 50, "room 3's hall doors"
m.sector(rect(-400, Y3 + 64, -208, Y3 + 256), floor=Z3, ceil=Z3 + 160, light=210, color=BOX)
ajartime.box_door(m, 3, 1, (-208, Y3 + 128), (-208, Y3 + 192), (1, 0), Z3, color=BOX)
ajartime.zone(m, 3, 1, -400, Y3 + 64, -208, Y3 + 256, grow=64)
ajartime.anew(m, -398, Y3 + 160, 0)
ZONE3_NOW = (-80, Y3 + 16, 592, Y3 + END3 + 128 + 16)
ZONE3_THEN = (-80, Y3 + OFF - 16, 592, Y3 + OFF + END3 + 128 + 16)
for z in (ZONE3_NOW, ZONE3_THEN):
    ajartime.zone(m, 3, 0, *z, goes=True)
assert ZONE3_NOW[1] == R2["zone"][3], "rooms 2 and 3 meet 16 past the drop"
assert ZONE3_THEN[1] >= R2["then"][3], "room 2's zone THEN and room 3's overlap"

# the places, at both times (THEN's with a T)
REG3 = {}
for dy, sfx in ((0, ""), (OFF, "T")):
    for name, y1, y2, br in BANDS:
        if br is None:
            REG3[name + sfx] = (0, Y3 + dy + y1, 512, Y3 + dy + y2)
        else:
            REG3["bridge" + name[1] + sfx] = (192, Y3 + dy + y1, 320, Y3 + dy + y2)
            REG3["trench" + name[1] + sfx] = (0, Y3 + dy + y1, 192, Y3 + dy + y2)
            REG3["trench" + name[1] + "E" + sfx] = (320, Y3 + dy + y1, 512, Y3 + dy + y2)
    REG3["passage" + sfx] = (192, Y3 + dy + END3, 320, Y3 + dy + END3 + 128)
LINKS3 = [("isl1", "isl1T", True)]                  # the doorway: THEN joins NOW there only
for s in ("", "T"):
    LINKS3 += [("near" + s, "bridge1" + s, True), ("bridge1" + s, "isl1" + s, True), ("isl1" + s, "bridge2" + s, True),
               ("bridge2" + s, "isl2" + s, True), ("isl2" + s, "bridge3" + s, True), ("bridge3" + s, "far" + s, True),
               ("far" + s, "passage" + s, True)]
    for a, ns in (("near", "1"), ("bridge1", "1"), ("isl1", "12"), ("bridge2", "2"), ("isl2", "23"), ("bridge3", "3"),
                  ("far", "3")):
        for k in ns:
            LINKS3 += [(a + s, "trench" + k + s), (a + s, "trench" + k + "E" + s)]
DOORS_ON_FOOT = {"near": [DOORS3["near"]], "isl1": [DOORS3["isl1"]], "isl2": [DOORS3["isl2"]],
                 "far": [DOORS3["far"]], "passage": [(256, Y3 + END3 + 128)], "isl1T": [DOORS3["isl1T"]],
                 "nearT": [DOORS3["nearT"]], "isl2T": [DOORS3["isl2T"]], "farT": [DOORS3["farT"]]}
for s in ("", "T"):
    for k in "123":
        DOORS_ON_FOOT["trench" + k + s] = [DOORS3["t" + k + s]]
        DOORS_ON_FOOT["trench" + k + "E" + s] = [DOORS3["t" + k + "E" + s]]
ajartime.on_foot("MAP34 room 3", REG3, LINKS3, DOORS_ON_FOOT)
ajartime.covers(m, "MAP34 room 3", FIRST3, REG3, zone=ZONE3_NOW)
ajartime.covers(m, "MAP34 room 3 THEN", FIRST3, REG3, zone=ZONE3_THEN)
assert 640 - 320 >= 256 and 96 >= 48 and Z3 - 0 <= -48            # trenches not run across; the drop in not climbed


# The timetable, as a search: one body alone (no earlier self throws the lever) never stands on the far side
# NOW. A state is (place, setting), the places at both times (THEN's with a T); the bridges stand by the setting
# (BANDS) at both times; the doorway joins island 1 and island 1 THEN, and nothing else joins the times; the
# lever on island 1 THEN steps the setting on. NOW is at once in a new setting (user_snapnow), so a state is all
# there is to it NOW; THEN's bridges move over 64 tics, and whatever a body might win THEN by running over one
# while it moves is THEN's, which joins NOW only by the doorway (asserted below).
# Falling into a trench ends the go (its time door: the box, a new go, everything as at the start).
def up(bridge, s):
    return dict((n, br) for n, _, _, br in BANDS if br)[bridge][s] == UP


def moves(place, s):
    out = []
    sfx = "T" if place.endswith("T") else ""
    base = place[:-1] if sfx else place
    for a, b, bridge in (("near", "isl1", "t1"), ("isl1", "isl2", "t2"), ("isl2", "far", "t3")):
        if up(bridge, s) and base in (a, b):
            out.append(((b if base == a else a) + sfx, s))
    if place == "isl1":
        out.append(("isl1T", s))
    if place == "isl1T":
        out += [("isl1", s), ("isl1T", 1 - s)]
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
assert ("nearT", 0) in seen and ("isl2T", 1) in seen, "THEN's bridges are walkable"
# THEN joins NOW only by the doorway: every move between a THEN place and a NOW place is it
for p, s in seen:
    for q, _ in moves(p, s):
        assert p.endswith("T") == q.endswith("T") or {p, q} == {"isl1", "isl1T"}, f"{p} to {q} joins the times"
# two goes: go 2 walks while the setting is 0, 1, 0 (go 1's self throws twice), and every leg is a walk
TWO = [("near", 0), ("isl1", 0), ("isl1", 1), ("isl2", 1), ("isl2", 0), ("far", 0)]
for (p, s), (q, s2) in zip(TWO, TWO[1:]):
    assert (q, s) in moves(p, s) if s == s2 else p == q, f"go 2 cannot go from {p} to {q} in setting {s}"
WALK = {("near", "isl1"): ("near", "bridge1"), ("isl1", "isl2"): ("isl1", "bridge2"), ("isl2", "far"): ("isl2", "bridge3")}
for (p, s), (q, s2) in zip(TWO, TWO[1:]):
    if p != q:
        a, b = WALK[(p, q)]
        assert (a, b, True) in LINKS3, f"{a} to {b} is not on foot"
# and the timings, on foot (8 a tic): NOW's bridges are in the new setting at once, so go 2 is over bridge 2 if
# go 1's two throws are at least a walk over it (320 and a body) apart; go 1 reaches the lever from where it
# lands in GO1_TO_LEVER, and go 2 is on island 1 from the box's door in GO2_TO_ISL1 (the test, MODE 3, throws at
# 0:08 and 0:11)
GO1_TO_LEVER = ajartime.walk((256, Y3 + 32), (256, Y3 + 700), (440, Y3 + 800), (600, Y3 + 800)) + \
    ajartime.walk((440, Y3 + 800), (480, Y3 + 872))
GO2_TO_ISL1 = ajartime.walk((0, Y3 + 160), (256, Y3 + 300), (256, Y3 + 700))
THROWS_APART = (320 + 32) / 8
assert ajartime.walk(DOORS3["isl1"], (480, Y3 + 800)) / 8 < 2 * SEC, "the doorway is far from island 1's time door"

# === room 4: on credit (the lab's room 2), its gate blue and a window beside it ==============================
DY4, Z4 = 3664 - 1296, -128
COL1, COL2 = 0x90B0FF, 0xFFB070      # C1's colour (its plate's band and its gate's light; room 4's gate too), C2's
R4 = lab.credit_room(m, 4, at=(0, DY4), z=Z4, gate=601, way=602, name="MAP34 room 4", ledge=16, colour=COL1,
                     window=True)
assert R4["zones"][0][1] == ZONE3_NOW[3], "rooms 3 and 4 meet 16 past the drop"
# from B2 one watches through the window an earlier self come up to the gate (A2 x 128..704, y 1296..1488)
S4 = [(128, DY4 + 1296, 704, DY4 + 1488, Z4, Z4 + 192), (704, DY4 + 1432, 720, DY4 + 1480, Z4 + 32, Z4 + 120),
      (720, DY4 + 1232, 1360, DY4 + 1552, Z4, Z4 + 192)]
assert ajartime.seen(S4, (800, DY4 + 1520, Z4 + 41), (650, DY4 + 1400, Z4 + 40)), "room 4's window shows nothing"
# behind the way on: a passage east to the drop into room 5 (out of the room's zones)
m.sector(rect(1376, DY4 + 1328, 1600, DY4 + 1456), floor=Z4, ceil=Z4 + 160, light=200, color=OUT)

# === room 5: deeper in debt ==================================================================================
Z5 = -192
YM = 3760                            # the middle of the gates, the time door and the way across
NS5, M5, F5 = (1600, 3632, 1920, 3888), (1936, 3632, 2448, 3888), (2464, 2544, 2784, 4976)
C1, C2, WAY5 = 611, 612, 613
WIN5 = (YM + 40, YM + 120)           # the windows beside C1 and C2, north of them (y 3800..3880)
TDOOR5 = (2784, YM)                  # the time door's mouth, in F5's east wall
P1, P2 = (2744, YM - 1120), (2744, YM + 1120)
FIRST5 = len(m.polys)
m.sector(rect(*NS5), floor=Z5, ceil=Z5 + 192, light=200, color=NEAR2)
pdox_shutter(m, (1920, YM - 32), (1920, YM + 32), (1, 0), Z5, C1, CREDIT_GATE_T, color=COL1)
m.things[-1]["user_colour"] = COL1
m.sector(rect(*M5), floor=Z5, ceil=Z5 + 192, light=200, color=HALL_NOW)
pdox_shutter(m, (2448, YM - 32), (2448, YM + 32), (1, 0), Z5, C2, CREDIT_GATE_T, color=COL2)
m.things[-1]["user_colour"] = COL2
WINDOWS5 = [gate_window(m, (x, WIN5[0]), (x, WIN5[1]), (1, 0), Z5) for x in (1920, 2448)]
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
# the windows: nothing walks into them; from the far hall one sees through C2's into the middle room (by the
# time door, and where an earlier self comes up to C2), and along y 3840 through both into the near side
for w in WINDOWS5:
    assert ajartime.sealed(m, w), "something walks into a window of room 5"
S5 = [NS5 + (Z5, Z5 + 192), (1920, WIN5[0], 1936, WIN5[1], Z5 + 32, Z5 + 120), M5 + (Z5, Z5 + 192),
      (2448, WIN5[0], 2464, WIN5[1], Z5 + 32, Z5 + 120), F5 + (Z5, Z5 + 192)]
EYE = Z5 + 41
assert ajartime.seen(S5, (2740, YM + 40, EYE), (2200, 3880, Z5 + 40)), "the middle room is not seen from by the time door"
assert ajartime.seen(S5, (2560, 3920, EYE), (2380, YM + 10, Z5 + 40)), "C2's approach is not seen from the far hall"
assert ajartime.seen(S5, (2740, 3840, EYE), (1700, 3840, Z5 + 40)), "the near side is not seen through both windows"
assert ajartime.seen(S5, (2000, 3880, EYE), (1860, YM + 10, Z5 + 40)), "C1's approach is not seen from the middle room"
# the plates: four seconds of running apart, each within two of the time door (to where one stands on it, 28
# from its middle); 256 or more from their gates; off go 1's way from C2 to the time door
assert dist(P1, P2) >= 4 * SEC * RUN, f"the plates are {dist(P1, P2):.0f} apart"
for p, g in ((P1, (1928, YM)), (P2, (2456, YM))):
    assert dist(p, TDOOR5) - 28 <= 2 * SEC * RUN, f"a plate is {dist(p, TDOOR5):.0f} from the time door"
    assert dist(p, g) >= 256, "a plate is too near its gate"
    assert abs(p[1] - YM) >= 64, "a plate stands on the way from C2 to the time door"
    assert F5[0] + 40 <= p[0] - 28 and p[0] + 28 <= F5[2] and F5[1] + 40 <= p[1] - 28 and p[1] + 28 <= F5[3] - 40
# behind W5: a passage round the far hall's north-east corner and under room 6's box, to the drop into room 6
# (NOW lies under y 6144: room 6's A is come into from the south, so the passage turns back south first)
PASS6 = [(2560, 4992, 2688, 5120), (2688, 4992, 2992, 5120), (2864, 4672, 2992, 4992), (2992, 4672, 3840, 4800),
         (3712, 4800, 3840, 4928)]
for box in PASS6:
    m.sector(rect(*box), floor=Z5, ceil=Z5 + 160, light=200, color=OUT)
assert Z4 - Z5 >= 48 and 1600 - 1376 >= 64
assert PASS6[2][0] > ZONES5[2][2], "the passage lies in room 5's zone"

# === room 6: the found door (the found door lab's room, map_found.found_room; fight 6; floor -256) ============
X6, Y6, Z6 = 3520, 4928, Z5 - 64
CLOCK6, F6, S6, W6 = 104, 105, 631, 632            # the fixed clocked doorway (124 THEN), F (125), S's and W's tags


def beyond6(m):
    """Behind room 6's way on W: a passage north, and (for now) the exit."""
    m.sector(rect(X6 + 192, Y6 + 1056, X6 + 320, Y6 + 1152), floor=Z6, ceil=Z6 + 128, light=200, color=OUT)
    m.sector(rect(X6 + 192, Y6 + 1152, X6 + 320, Y6 + 1208), floor=Z6, ceil=Z6 + 128, light=230, color=OUT,
             ftex="AJTRIMF")
    m.line((X6 + 192, Y6 + 1152), (X6 + 320, Y6 + 1152), special=243, playercross=True)
    m.line((X6 + 192, Y6 + 1208), (X6 + 320, Y6 + 1208), mid="AJEXIT", exact=True)


import map_found
R6 = map_found.found_room(m, t, 6, at=(X6, Y6), z=Z6, clock=CLOCK6, frame=F6, n=3, s_tag=S6, w_tag=W6, zone_y=16,
                          start=None, beyond=beyond6, name="MAP34 room 6")
assert PASS6[-1][3] == Y6 and (PASS6[-1][0], PASS6[-1][2]) == (X6 + 192, X6 + 320), "the drop into room 6's A"
assert Z5 - Z6 >= 48 and R6["zones"][0][1] == Y6 + 16, "room 6's zone begins 16 past the drop"
for box in PASS6:
    assert box[2] <= X6 - 464 or box[3] <= R6["zones"][0][1] - 16 or box[1] >= Y6 + 416, "the passage runs into room 6"

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
# NOW lies within half the shift of the AjarThen thing, THEN beyond it; no THEN copy on anything
HALF = AT[1] + OFF / 2
then_polys = [p for p in m.polys if min(q[1] for q in p) > HALF]
now_polys = [p for p in m.polys if max(q[1] for q in p) < HALF]
assert len(then_polys) + len(now_polys) == len(m.polys), "a sector lies across the line between NOW and THEN"
assert all(min(q[1] for q in p) > AT[1] - OFF / 2 for p in now_polys), "a NOW room lies past half the shift"
assert all(max(q[1] for q in p) < AT[1] + 3 * OFF / 2 for p in then_polys)
# no weapon (nor anything to pick up) in the level
assert not [th for th in m.things if th["type"] in ajartime.AMMO or th["type"] in (2001, 2002, 2003, 2004, 2005, 2006, 82)]

MEASURE = [f"MAP34: one body alone in room 3 reaches {', '.join(f'{p}/{s}' for p, s in ALONE)}; never the far side",
           f"    room 3: go 1 at the lever in {GO1_TO_LEVER / 8:.0f} tics on foot, go 2 on island 1 in "
           f"{GO2_TO_ISL1 / 8:.0f}; the throws at least {THROWS_APART:.0f} tics apart for go 2 to cross bridge 2",
           f"    room 5's plates {dist(P1, P2):.0f} apart ({dist(P1, P2) / RUN / SEC:.2f} s running), "
           f"{dist(P1, TDOOR5):.0f} and {dist(P2, TDOOR5):.0f} from the time door"]

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
