"""MAP34 "Borrowed Time", the fourth secret level (second version): MAP=MAP34 ./run.sh

PLAN.md, "MAP34 "Borrowed Time", the fourth secret level: the first version, as
decided (2026-12-01)", "MAP34 "Borrowed Time": the first playable version" and
"MAP34 "Borrowed Time": the second version" and "... the sixth room and the
fight". Puzzle rooms in a row, no monsters in them, on the paradox lab's rules (src/zscript/pdox.zs; the lab is tools/map_pdox.py,
whose two rooms are rooms 2 and 4 here, built by its own functions). The level's
tests: src/zscript/map34.zs (MAP=MAP34 MODE=1, 3..10 tools/smoke.sh). THEN is NOW +
(0, 8192) (twice the lab's: the rooms lie in a row from y 0 to 5184).

There is no room 1 any more (the second version cut "Shoot the past": a shot that
opens a doorway had nothing of time in it). Rooms and fights keep their numbers,
2 to 6. The player starts in room 2 where the lab's start is; no weapon lies in
rooms 2 to 6 (only in the fight, Doom's).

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
   611, not before 0:05), the middle room, credit gate C2 (tag 612, no wait of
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
   the shutter S tag 631, the way on W a gate of cause 33 (tag 632) whose lever
   is in the booth X THEN (seized NOW: thing 6033), X east of B with a barred
   window between them (2026-12-02). Old doors are on (Times(old=True)) for it;
   no colour door hangs anywhere else. Behind W the passage on, north and east
   (about 1550) to the drop into the fight's A.
The fight at the end, "prepared forty years ahead" (floor -320; no room of goes:
the leak's rules, src/zscript/leak.zs, as MAP25's; the second version since
2026-12-02, PLAN.md "MAP34: the fight, the second version: a horde in the hub"):
A the approach (x 5280..5792, y 5728..6128) is the hub's (region 1): Doom's while
H is taken, the lab's when it is not. It is come into by a drop of 64 from the
passage; in its south wall a Doom door into H (x 5312..5440, USE from either
face, the player's only; monsters walk through it once it is open) and a barred
window onto H (x 5504..5760, sill 32, top 104: blocking, hitscan, projectiles
and sight blocked, MIDBARS3; seen through only); in its east wall the fixed
clocked doorway 106 (126 THEN, the clocked door number 4, nailed: pdox.zs
AjarPdoxRoom args (0, 0, 0, 106)) to A THEN, which joins H THEN by an open
doorway where the door is. NOW a pocket 48 deep before the doorway's mouth, its
three lines blocking monsters, hitscan, projectiles and sight: nothing of the
fight passes the doorway but the player. Beside it the fire plan (gfx_borrowed
AJ34FP2 THEN, AJ34FP3 NOW). H, the hub (region 1; 1024 by 960), as found a horde
facing A's door; W west of it (3), E east of it (2; 384 square), N south of all
three (4, the source; 1952 by 512) with the exit in its south wall behind Doom's
exit door, shut until no tenant of N lives (map34.zs, Map34Exit). Fire doors 128
wide (causes 41..45, leaves tagged 51..55, all open from the start): fd1 H|N, fd2
E|N, fd3 H|E, fd4 W|N (held open THEN by the cables: "The cables hold it
open."), fd5 H|W; every one but fd4 has a release button on each face, its card
numbered as on the plan (gfx_borrowed AJ34F<n>*). THEN the same wing, new and
empty. Doom's tenants and items at skill 3 ("Resident"; thinned to about three
quarters on 2 and half on 1); the budget is asserted and printed (MEASURE). The
plan is turned north for south (room 6's way on comes from the north): A at the
north end, N south.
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
# The credit gates' wait, room 4's and room 5's C1 (seconds of the go). Vadim, from play, 2026-12-06: "we probably
# don't need to wait 10 sec, it's too long, Let's make it 5 before door opens." The lab's own room keeps its 0:10.
WAIT = 5
R4 = lab.credit_room(m, 4, at=(0, DY4), z=Z4, gate=601, way=602, name="MAP34 room 4", ledge=16, colour=COL1,
                     window=True, not_before=WAIT)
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
m.thing(1660, 3660, PDOX_ROOM_T, args=(5, C1, WAY5, 0, WAIT))                     # C1: not before 0:05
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
# C1's wait is long enough for a later self to walk (8 a tic) from the time door to C1's plate before anybody
# can have gone through C1
assert (dist(P1, TDOOR5) - 28) / 8 <= WAIT * SEC - 35, f"C1's plate is {dist(P1, TDOOR5):.0f} from the time door: too far for 0:{WAIT:02d}"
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
CAUSE6, SEIZED6 = 33, 6033                          # W's cause (its lever in X THEN) and its seized lever's thing NOW
ZF = Z6 - 64                                        # the fight's floor (-320): A is come into by a drop of 64
import map_found
# behind W (in B's west wall since 2026-12-02): west, north (map_found.WAY), then east along y Y6 + 1056..1184 to the
# drop into the fight's approach A; the last box's east end is the fight's (A7, the drop line at x 5280)
PASS7 = [(X6 + a, Y6 + b, X6 + c, Y6 + d) for a, b, c, d in map_found.WAY] + \
        [(X6 + map_found.WAY_EAST[0], Y6 + map_found.WAY_EAST[1], 5280, Y6 + map_found.WAY_EAST[2])]


def beyond6(m):
    """Behind room 6's way on W: the passage west, north and east to the drop into the fight's approach A (its first
    leg lit bright: the open gate a bright opening, seen from the lever through the window)."""
    for i, box in enumerate(PASS7):
        m.sector(rect(*box), floor=Z6, ceil=Z6 + 128, light=240 if i == 0 else 200, color=OUT)


R6 = map_found.found_room(m, t, 6, at=(X6, Y6), z=Z6, clock=CLOCK6, frame=F6, n=3, s_tag=S6, w_tag=W6, cause=CAUSE6,
                          seized=SEIZED6, zone_y=16, start=None, beyond=beyond6, name="MAP34 room 6")
assert PASS6[-1][3] == Y6 and (PASS6[-1][0], PASS6[-1][2]) == (X6 + 192, X6 + 320), "the drop into room 6's A"
assert Z5 - Z6 >= 48 and R6["zones"][0][1] == Y6 + 16, "room 6's zone begins 16 past the drop"
for box in PASS6:
    assert box[2] <= X6 - 464 or box[3] <= R6["zones"][0][1] - 16 or box[1] >= Y6 + 416, "the passage runs into room 6"
# the booth X (east of B, 2026-12-02) and its recesses keep clear of the passages before and after room 6 (the one
# behind W runs west, north, and east at y Y6 + 1056..1184), and none of its zones takes in a passage
for box in PASS6 + PASS7:
    assert map_found.apart(R6["x_foot"], box), f"room 6's booth runs into the passage {box}"
    assert all(map_found.apart(z, box) for z in R6["zones"]), f"room 6's zones take in the passage {box}"

# === the fight at the end: "prepared forty years ahead" (leak.zs's rules; PLAN.md, "MAP34 "Borrowed Time": the
# sixth room and the fight" and "MAP34: the fight, the second version: a horde in the hub (2026-12-02)") =========
# A, the approach, is come into by the drop from the passage; south of it the hub H, W west of H, E east of H, N (the
# source) south of all three with the exit. (The plan is turned north for south: room 6's way on comes from the
# north, so A lies at the north end.) Floor ZF everywhere; THEN the same wing at + OFF.
# The second version (2026-12-02): A is the hub's (region 1), Doom's while H is taken and the lab's when it is not, and
# a monster standing in it when H goes untaken is sent home (leak.zs); A's door lets monsters through; H as found is
# a horde the pistol cannot beat; nothing of the fight passes the clocked doorway but the player (a pocket before its
# mouth NOW whose lines block monsters, shots and sight); the supplies of E and W are short of the hub; the exit is
# shut until N's tenants are dead (map34.zs, Map34Exit).
from ajarthen import (LA, FA, KA, NOW as T_NOW, THEN as T_THEN, leak, DOOMS, HELD_CABLES, REGION_TID)
import budget
FX = dict(wall=LA, ftex=FA, ctex=KA)                 # MAP11's lab look: 3 NOW (Post Box), 2 THEN (Thaw)
A7 = (5280, 5728, 5792, 6128)                        # the approach (region 1, the hub's)
H7 = (5280, 4752, 6304, 5712)                        # the hub (region 1)
E7 = (6320, 4752, 6704, 5136)                        # the east room (region 2)
W7 = (4752, 4752, 5264, 5712)                        # the west wing (region 3)
N7 = (4752, 4224, 6704, 4736)                        # the source (region 4), the exit south of it
RH, RE, RW, RN = 1, 2, 3, 4
CEIL7 = {"A": 192, RH: 256, RE: 192, RW: 192, RN: 256}
LIGHT7 = dict(now=160, then=208, doom=176)
DOOR7 = (5312, 5440)                                 # A's door into H (x), in the wall y 5712..5728
DOORA7 = ((DOOR7[0] + DOOR7[1]) / 2, 5712)           # ... its middle on H's face
WIN7 = (5504, 5760)                                  # the barred window onto H (x), the same wall; sill 32, top 104
CLOCK7 = 106                                         # the fixed clocked doorway in A's east wall (126 THEN), door no. 4
CLOCK7_Y = (5888, 5952)
POCKET7 = 48                                         # NOW, the clocked doorway's mouth kept clear this deep
PLAN7 = (5976, 6104)                                 # the fire plan on A's east wall, north of the doorway (y)
EXIT7 = (5696, 5824)                                 # the exit passage south of N (x)
EXIT_H7, EXITDOOR7 = 72, (4200, 4216)                # the exit door: as high as Doom's EXITDOOR; its leaf (y)
EXIT_TAG7, EXIT_ID7 = 341, 5341                      # its leaf's sector tag, its faces' line id (map34.zs, Map34Exit;
                                                    # not 3000..3999: time.zs HallLine and BoxLine, 3000 + 100 k + j)
LIMBO7 = (7200, 4224, 7712, 4736)
FD_TID = {1: 41, 2: 42, 3: 43, 4: 44, 5: 45}         # the fire doors' causes; their leaves THEN are tagged 50 + n
HELD7 = 46                                           # fd4's AjarLeakHeld
FD_OPEN = ZF + 128                                   # a fire door open: its leaf hung down to 128 over the floor
# fd: (a, b, out from the first region, the first region, the second); mouths on the 64s
FD7 = {1: ((5760, 4752), (5888, 4752), (0, -1), RH, RN),
       2: ((6464, 4752), (6592, 4752), (0, -1), RE, RN),
       3: ((6304, 4864), (6304, 4992), (1, 0), RH, RE),
       4: ((4928, 4752), (5056, 4752), (0, -1), RW, RN),
       5: ((5280, 5312), (5280, 5184), (-1, 0), RH, RW)}
DOOMLOOK7 = {RH: ("STARTAN3", "FLOOR4_8", "CEIL3_5"), RE: ("BROWN1", "FLOOR5_1", "CEIL5_1"),
             RW: ("GRAY1", "FLOOR0_1", "CEIL3_3"), RN: ("TEKGREN2", "FLOOR7_1", "CEIL3_5")}
DEAD7 = [f"AJ34F{n}D{k}" for n in (1, 2, 3, 5) for k in (3, 4)]          # the release buttons NOW (gfx_borrowed)
LOOK7 = {r: t.look({LA: w, FA: f, KA: c, **{d: w for d in DEAD7}}) for r, (w, f, c) in DOOMLOOK7.items()}
PRECACHE7 = sorted({x for v in DOOMLOOK7.values() for x in v} | {"DOOR3", "DOORTRAK", "EXITDOOR", "FLAT20", "MIDBARS3"})   # (mapinfo.txt)
import os
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "mapinfo.txt")) as _f:
    _mi = _f.read()
assert "PrecacheTextures = " + ", ".join(f'"{x}"' for x in PRECACHE7) in _mi[_mi.index('map MAP34 "'):], "MAP34's precache"


def room7(box, region, only=None, ceil=None):
    """A room of the wing: NOW of `region` with its look and light taken, THEN plain (`only` one of the two)."""
    ceil = ceil or CEIL7[region]
    return t.room(box, floor=ZF, ceil=ZF + ceil, **FX, only=only, now=dict(light=LIGHT7["now"],
                  raw=leak(region, LOOK7[region], LIGHT7["doom"])), then=dict(light=LIGHT7["then"]))


for box, region in ((H7, RH), (E7, RE), (W7, RW), (N7, RN)):
    room7(box, region)
# A: THEN one room; NOW the hub's, cut round the clocked doorway's mouth: a pocket POCKET7 deep before it, whose three
# lines no monster crosses and no shot or sight passes (the player walks through): nothing of the fight NOW reaches
# the doorway, nor anything of THEN's through it (the place the player arrives at stays free)
PX7 = A7[2] - POCKET7
A_NOW7 = [(A7[0], A7[1], PX7, A7[3]), (PX7, A7[1], A7[2], CLOCK7_Y[0]), (PX7, CLOCK7_Y[0], A7[2], CLOCK7_Y[1]),
          (PX7, CLOCK7_Y[1], A7[2], A7[3])]
for box in A_NOW7:
    room7(box, RH, only=T_NOW, ceil=CEIL7["A"])
t.room(A7, floor=ZF, ceil=ZF + CEIL7["A"], **FX, only=T_THEN, light=LIGHT7["then"])
POCKET_LINES7 = [((PX7, CLOCK7_Y[0]), (PX7, CLOCK7_Y[1])), ((PX7, CLOCK7_Y[0]), (A7[2], CLOCK7_Y[0])),
                 ((PX7, CLOCK7_Y[1]), (A7[2], CLOCK7_Y[1]))]
for a, b in POCKET_LINES7:
    t.now.line(a, b, blockmonsters=True, blockhitscan=True, blockprojectiles=True, blocksight=True)
# the drop from the passage into A: nothing of the fight walks up it (nor could)
m.line((5280, Y6 + 1056), (5280, Y6 + 1184), blockmonsters=True)
assert PASS7[-1][2] == A7[0] and A7[1] <= PASS7[-1][1] and PASS7[-1][3] <= A7[3] and Z6 - ZF >= 48

# A's door into H: NOW a Doom door (USE from either face, the player's only: no monsteruse; it shuts by itself) that
# monsters walk through once it is open; its leaf the hub's (a monster in it when H goes untaken is sent home); THEN
# an open doorway, the same place
leaf7 = t.now.room((DOOR7[0], 5712, DOOR7[1], 5728), floor=ZF, ceil=ZF, wall="DOOR3", ftex="FLAT20", ctex="FLAT20",
                   light=160, raw=leak(RH))
for y in (5712, 5728):
    t.now.line((DOOR7[0], y), (DOOR7[1], y), special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True,
               back=leaf7)
for x in DOOR7:
    t.now.line((x, 5712), (x, 5728), mid="DOORTRAK", dontpegbottom=True)
t.then.room((DOOR7[0], 5712, DOOR7[1], 5728), floor=ZF, ceil=ZF + 128, **FX, light=LIGHT7["then"])

# the barred window onto H, at both times: seen through, never walked, shot or seen through by a monster. Two
# halves of 8, both the hub's NOW (A is); the bars between them
for c in t.copies:
    for y1, y2 in ((5712, 5720), (5720, 5728)):
        extra = dict(raw=leak(RH, LOOK7[RH], LIGHT7["doom"])) if c.now else {}
        c.room((WIN7[0], y1, WIN7[1], y2), floor=ZF + 32, ceil=ZF + 104, **FX, light=LIGHT7["now" if c.now else "then"],
               **extra)
    for y in (5712, 5720, 5728):
        c.line((WIN7[0], y), (WIN7[1], y), blocking=True, blockmonsters=True, blockhitscan=True,
               blockprojectiles=True, blocksight=True, **(dict(mid="MIDBARS3", midboth=True) if y == 5720 else {}))
WINDOW7 = [si for si, poly in enumerate(m.polys) if poly and min(q[0] for q in poly) == WIN7[0]
           and min(q[1] for q in poly) in (5712, 5720) and max(q[1] for q in poly) in (5720, 5728)]
assert len(WINDOW7) == 2 and all(ajartime.sealed(m, si) for si in WINDOW7), "something walks into A's window"

# the fixed clocked doorway in A's east wall: the clocked door (no. 4) hung there from the start, nailed (pdox.zs,
# AjarPdoxRoom args (0, 0, 0, frame): outside any room of goes it only nails); A THEN is reached through it only
for c in t.copies:
    c.frame((A7[2], CLOCK7_Y[0]), (A7[2], CLOCK7_Y[1]), (1, 0), CLOCK7, ZF, only=CLOCK_ONLY, trim=CLOCK_TRIM)
t.clocked(A7[2] - 32, sum(CLOCK7_Y) / 2, 0, frame=CLOCK7, n=4)
m.thing(A7[0] + 64, A7[3] - 64, PDOX_ROOM_T, args=(0, 0, 0, CLOCK7))
# the fire plan beside it (on one's left, facing it), at both times: THEN fresh, NOW faded (gfx_borrowed.plan); it
# stays when A is Doom's (the doorway's own notice, as its frame stays)
t.cut((A7[2], PLAN7[0]), (A7[2], PLAN7[1]))
for c in t.copies:
    c.line((A7[2], PLAN7[0]), (A7[2], PLAN7[1]), mid=f"AJ34FP{c.look}", exact=True)
assert CLOCK7_Y[1] + 16 <= PLAN7[0] and PLAN7[1] - PLAN7[0] == 128 and PLAN7[1] + 16 <= A7[3]


# the fire doors, all open from the start; fd4 held open THEN by the cables. Release buttons beside each other
# door on both faces (as MAP25's): the 64 of wall past the mouth's end b, on the first region's face and on the
# second's (16 further along `out`); its card carries the door's number (the fire plan's)
def buttons7(n):
    a, b, out, r1, r2 = FD7[n]
    d = ((b[0] - a[0]) // 128, (b[1] - a[1]) // 128)
    made = []
    for face, region in ((0, r1), (1, r2)):
        p = (b[0] + out[0] * 16 * face, b[1] + out[1] * 16 * face)
        q = (p[0] + d[0] * 64, p[1] + d[1] * 64)
        k = 4 if CEIL7[region] == 256 else 3
        made.append((p, q, {T_NOW: f"AJ34F{n}D{k}", "open": f"AJ34F{n}O{k}", "shut": f"AJ34F{n}S{k}"}))
    return made


for n, (a, b, out, r1, r2) in FD7.items():
    held = n == 4
    t.fire_door(a, b, out, FD_TID[n], 50 + n, floor=ZF, high=FD_OPEN, start=1, hangs=True,
                held=(HELD7, HELD_CABLES) if held else None, buttons=[] if held else buttons7(n))
# THEN, beside fd4 on W's face (west of the mouth: on one's left facing it), the cables that hold it
t.cut((4864, 4752), (4928, 4752))
t.then.line((4864, 4752), (4928, 4752), mid="AJ34CBL")

# the exit, south of N (NOW only: THEN N's south wall is whole): N | a strip 8 deep as high as the door (the lintel
# over it N's wall) | the exit door, 16 thick, Doom II's EXITDOOR, shut from the start, the passage's side the same
# (map34.zs, Map34Exit: USE at it says why it stays shut; it opens once no tenant of N is alive) | the passage to the
# exit line | the AJEXIT wall
t.now.room((EXIT7[0], EXITDOOR7[1], EXIT7[1], 4224), floor=ZF, ceil=ZF + EXIT_H7, **FX, light=LIGHT7["now"],
           raw=leak(RN, LOOK7[RN], LIGHT7["doom"]))
m.line((EXIT7[0], 4224), (EXIT7[1], 4224), dontpegtop=True)
exitleaf7 = m.sector(rect(EXIT7[0], EXITDOOR7[0], EXIT7[1], EXITDOOR7[1]), floor=ZF, ceil=ZF, light=176,
                     wall="EXITDOOR", ftex="FLAT20", ctex="FLAT20", id=EXIT_TAG7)
for y in EXITDOOR7:      # (the special is never carried out: Map34Exit stops it and speaks; nothing has tid EXIT_TAG7)
    m.line((EXIT7[0], y), (EXIT7[1], y), id=EXIT_ID7, special=130, args=(EXIT_TAG7,), playeruse=True,
           repeatspecial=True, back=exitleaf7)
for x in EXIT7:
    m.line((x, EXITDOOR7[0]), (x, EXITDOOR7[1]), mid="DOORTRAK", dontpegbottom=True)
t.now.room((EXIT7[0], 4112, EXIT7[1], EXITDOOR7[0]), floor=ZF, ceil=ZF + EXIT_H7, **FX, light=LIGHT7["now"],
           raw=leak(RN, LOOK7[RN], LIGHT7["doom"]))
t.now.room((EXIT7[0], 4056, EXIT7[1], 4112), floor=ZF, ceil=ZF + 128, wall=LA, ftex="AJTRIMF", ctex=KA, light=230)
m.line((EXIT7[0], 4112), (EXIT7[1], 4112), special=243, playercross=True)
m.line((EXIT7[0], 4056), (EXIT7[1], 4056), mid="AJEXIT", exact=True)
assert not any(s.get("id") == EXIT_TAG7 for i, s in enumerate(m.sectors) if i != exitleaf7)
assert not any(th.get("id") == EXIT_TAG7 for th in m.things)

# the regions (N the source: always Doom's), and limbo
for n, (x, y) in {RH: (5312, 4784), RE: (6352, 5104), RW: (4784, 5680), RN: (4784, 4256)}.items():
    t.region(n, x, y, source=n == RN)
t.limbo(LIMBO7, floor=ZF, ceil=ZF + 128, **FX)


# --- the tenants and items. The counts are skill 3's ("Resident", the game as designed): of each kind in a region the
# i-th is there from skill 1 if i is even, from 3 if i % 4 == 3, else from 2 (skill 2 about three quarters, skill 1
# about half); skill 4 as 3, and N's arch-vile on skill 4 only.
def thin7(i):
    return 1 if i % 2 == 0 else 3 if i % 4 == 3 else 2


IMP, DEMON, CACO, HK, BARON, REV, MANC, VILE, ZOM, SGT = 3001, 3002, 3005, 69, 3003, 66, 67, 64, 3004, 9
HITSCAN = {ZOM, SGT, 65, 84, 7}                      # the monsters that shoot hitscan (zombies, sergeants, chaingunners, SS, the spider)
RADIUS = {MANC: 48, DEMON: 30, CACO: 31, VILE: 20, IMP: 20, ZOM: 20, SGT: 20}


def radius(kind):
    return RADIUS.get(kind, 24)


# H, the hub as found: a horde facing A's door, none nearer than 256 to it, demons and imps in front, then the
# cacodemons, the hell knights, the barons; on a grid of 80, the nearest places first
HORDE7 = [DEMON if i % 5 in (0, 2) else IMP for i in range(20)] + [CACO] * 4 + [HK] * 6 + [BARON] * 2


def clear_of_doors(x, y, r=0):
    for a, b, out, r1, r2 in FD7.values():
        if max(abs(x - (a[0] + b[0]) / 2), abs(y - (a[1] + b[1]) / 2)) < 96:
            return False
    return True


HUBSPOTS7 = sorted(((x, y) for x in range(5344, 6272, 80) for y in range(4816, 5680, 80)
                    if dist((x, y), DOORA7) >= 256 and clear_of_doors(x, y)), key=lambda p: dist(p, DOORA7))
assert len(HUBSPOTS7) >= len(HORDE7), len(HUBSPOTS7)


def facing(x, y, at):
    import math
    return int(round(math.degrees(math.atan2(at[1] - y, at[0] - x)))) % 360


# kind, (x, y), angle (None: the region's)
TENANTS7 = {
    RH: (None, [(k, HUBSPOTS7[i]) for i, k in enumerate(HORDE7)], []),
    RE: (180, [(ZOM, (6528, 4960)), (ZOM, (6640, 4864)), (ZOM, (6640, 5056)), (ZOM, (6528, 5072)),
               (SGT, (6448, 5040)), (SGT, (6416, 4976))],
         [(2001, (6400, 5072)), (2002, (6464, 4880)), (2008, (6400, 4816)), (2008, (6672, 4960)),
          (2048, (6512, 4816)), (2018, (6608, 4992)), (2011, (6672, 5104)), (2011, (6448, 4944))]),
    RW: (0, [(DEMON, (5168, 5008)), (DEMON, (5168, 5520)), (DEMON, (5040, 5136)), (DEMON, (5040, 5392)),
             (IMP, (5168, 4880)), (IMP, (5168, 5264)), (IMP, (5168, 5640)), (IMP, (5040, 4880)), (IMP, (5040, 5640)),
             (IMP, (5040, 5264)), (HK, (4912, 5008)), (HK, (4912, 5264)), (HK, (4912, 5520)),
             (CACO, (4800, 5136)), (CACO, (4800, 5392))],
         [(82, (4816, 5040)), (2003, (4816, 5456)),
          (2046, (4976, 4944)), (2046, (4976, 5200)), (2046, (4976, 5456)), (2046, (4976, 5584)), (2046, (4848, 5264)),
          (2049, (5104, 4944)), (2049, (5104, 5200)), (2049, (5104, 5456)), (2049, (5104, 5584)), (2049, (4848, 5584)),
          (2012, (4816, 4816)), (2012, (5232, 5680)), (2012, (4816, 5680))]),
    RN: (90, [(MANC, (5568, 4400)), (MANC, (6016, 4560)), (BARON, (5152, 4400)), (BARON, (6400, 4400)),
              (REV, (4880, 4560)), (REV, (5760, 4560)), (REV, (6560, 4560)),
              (IMP, (5344, 4640)), (IMP, (6176, 4640)), (IMP, (4880, 4320)), (IMP, (6560, 4320)), (VILE, (5952, 4352))],
         [(2012, (4816, 4480)), (2012, (6640, 4400)), (2012, (EXIT7[0] - 48, 4272))]),
}
BOXES7 = {RH: H7, RE: E7, RW: W7, RN: N7}
REGION7 = {}                                           # thing index -> region (the budget)
for region, (angle, tenants, items) in TENANTS7.items():
    x1, y1, x2, y2 = BOXES7[region]
    placed, seen = [], {}
    for kind, (x, y) in tenants:
        r = radius(kind)
        assert x1 + r + 8 <= x <= x2 - r - 8 and y1 + r + 8 <= y <= y2 - r - 8, (region, kind, x, y)
        assert all(max(abs(x - a), abs(y - b)) >= r + rb + 8 for a, b, rb in placed), (region, kind, x, y)
        placed.append((x, y, r))
        i = seen[kind] = seen.get(kind, -1) + 1
        REGION7[len(m.things)] = region
        t.now.thing(x, y, kind, angle=facing(x, y, DOORA7) if angle is None else angle, id=DOOMS,
                    skill=4 if kind == VILE else thin7(i))
    for kind, (x, y) in items:
        assert x1 + 16 <= x <= x2 - 16 and y1 + 16 <= y <= y2 - 16, (region, kind, x, y)
        REGION7[len(m.things)] = region
        t.now.thing(x, y, kind, id=DOOMS)
# no tenant stands in a door's way: 96 clear of every mouth's middle on either face
for n, (a, b, out, r1, r2) in FD7.items():
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    for i, th in enumerate(m.things):
        if i in REGION7 and th["type"] in budget.HP:
            assert max(abs(th["x"] - mx), abs(th["y"] - my)) >= 96, (n, th)
# H as found: a horde, none of it a hitscanner nor dropping anything, nothing lying there; none within 256 of A's door
HUB7 = [m.things[i] for i, r in REGION7.items() if r == RH]
assert all(th["type"] in budget.HP and th["type"] not in HITSCAN and th["type"] not in budget.DROP for th in HUB7)
NEAREST7 = min(dist((th["x"], th["y"]), DOORA7) for th in HUB7)
assert NEAREST7 >= 256, NEAREST7
assert all(dist((th["x"], th["y"]), DOORA7) >= dist(HUBSPOTS7[19], DOORA7) for th in HUB7
           if th["type"] not in (DEMON, IMP)), "demons and imps in front"
# no tenant in A, and nothing in it
assert not any(A7[0] <= th["x"] <= A7[2] and A7[1] <= th["y"] <= A7[3] for i, th in enumerate(m.things) if i in REGION7)


def reckon7(regions, lv):
    skills = m._skills()
    idx = [i for i, r in REGION7.items() if r in regions]
    return budget.reckon([m.things[i] for i in idx], [skills[i] for i in idx], lv)


def budget7():
    """The ammunition (as the damage it does, budget.reckon: what the region's items hold and its tenants drop)
    against the hit points of its tenants, by region and skill; and what E and W give against E, W and N."""
    lines = []
    for region, name in ((RH, "H"), (RE, "E"), (RW, "W"), (RN, "N")):
        row = []
        for lv in (1, 2, 3, 4):
            r = reckon7((region,), lv)
            row.append(f"skill {lv}: {sum(r['monsters'].values())} monsters {r['hp']} hp, ammunition {r['dmg']} "
                       f"(x{r['dmg'] / max(r['hp'], 1):.2f}), heal {r['heal']}, armour {r['armor']}")
        lines.append(f"    the fight's {name}: " + "; ".join(row))
    for lv in (1, 2, 3, 4):
        r = reckon7((RH, RE, RW, RN), lv)
        lines.append(f"    the fight, skill {lv}: {' '.join(f'{k}{v}' for k, v in sorted(r['monsters'].items()))}; "
                     f"{r['hp']} hp against ammunition {r['dmg']} (x{r['dmg'] / max(r['hp'], 1):.2f}; sh{r['ammo']['sh']} "
                     f"bu{r['ammo']['bu']} ro{r['ammo']['ro']}), heal {r['heal']}, armour {r['armor']}, {' '.join(r['weapons'])}")
    for lv in (1, 2, 3, 4):
        give, fight, h = reckon7((RE, RW), lv), reckon7((RE, RW, RN), lv), reckon7((RH,), lv)
        e = reckon7((RE,), lv)
        lines.append(f"    the fight prepared, skill {lv}: E and W give {give['dmg']} (sh{give['ammo']['sh']} "
                     f"bu{give['ammo']['bu']} ro{give['ammo']['ro']}) against E, W and N's {fight['hp']} hp: "
                     f"x{give['dmg'] / fight['hp']:.2f}; E alone {e['dmg']} against H's {h['hp']} hp: "
                     f"x{e['dmg'] / h['hp']:.2f}")
    return lines


# the budget, asserted at skill 3: E and W's ammunition x1.6 to x1.8 the hit points of E, W and N; 20 rockets or
# more; E's alone at most 0.35 of the hub's hit points (the guns cannot take the hub); the hub at skill 1 3500 hp or
# more
_give, _fight, _hub, _e = reckon7((RE, RW), 3), reckon7((RE, RW, RN), 3), reckon7((RH,), 3), reckon7((RE,), 3)
assert 1.6 <= _give["dmg"] / _fight["hp"] <= 1.8, (_give["dmg"], _fight["hp"])
assert _give["ammo"]["ro"] >= 20, _give["ammo"]
assert _e["dmg"] <= 0.35 * _hub["hp"], (_e["dmg"], _hub["hp"])
assert reckon7((RH,), 1)["hp"] >= 3500, reckon7((RH,), 1)["hp"]
assert not reckon7((RH,), 3)["dmg"] and not reckon7((RH,), 3)["heal"], "the hub holds nothing"


# --- the search: which regions are taken by what is left open THEN (fd4 always open, N the source) ------------
def taken7(open_):
    """The regions joined to N by open fire doors (leak.zs, Compute), `open_` the set of open doors."""
    got = {RN}
    grew = True
    while grew:
        grew = False
        for n, (a, b, out, r1, r2) in FD7.items():
            if n in open_ and (r1 in got) != (r2 in got):
                got |= {r1, r2}
                grew = True
    return got


import itertools
PREPARED7 = []                                          # the settings that leave H untaken and E taken
for bits in itertools.product((0, 1), repeat=4):
    o = {n for n, v in zip((1, 2, 3, 5), bits) if v} | {4}
    got = taken7(o)
    assert (RH not in got) == (1 not in o and 5 not in o and (3 not in o or 2 not in o)), o
    assert (RE in got) == (2 in o or (3 in o and RH in got)), o
    assert RW in got and RN in got, o
    if RH not in got and RE in got:
        PREPARED7.append(o)
assert PREPARED7 == [{2, 4}], PREPARED7                 # one: fd1, fd3 and fd5 shut, fd2 open

# no dead end: NOW every door of the wing opens on foot (a fire door shut THEN is a Doom door, by USE; one open
# THEN stands open; A's door by USE from either face), so from every region A is reached
REG7 = {"A": A7, "H": H7, "E": E7, "W": W7, "N": N7}
NAME7 = {RH: "H", RE: "E", RW: "W", RN: "N"}
ajartime.on_foot("MAP34 the fight", REG7, [(NAME7[r1], NAME7[r2], True) for a, b, out, r1, r2 in FD7.values()]
                 + [("H", "A", True)], {"A": [(A7[0] + 16, A7[3] - 16)]})
for k, (a, b, out, r1, r2) in FD7.items():                 # each fire door's leaf NOW: a USE line on both faces
    pts = {a, b, (a[0] + out[0] * 16, a[1] + out[1] * 16), (b[0] + out[0] * 16, b[1] + out[1] * 16)}
    assert any(set(poly) == pts for poly in m.polys), k

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
# NOW lies within half the shift of the AjarThen thing, THEN beyond it; no THEN copy on anything
HALF = AT[1] + OFF / 2
then_polys = [p for p in m.polys if min(q[1] for q in p) > HALF]
now_polys = [p for p in m.polys if max(q[1] for q in p) < HALF]
assert len(then_polys) + len(now_polys) == len(m.polys), "a sector lies across the line between NOW and THEN"
assert all(min(q[1] for q in p) > AT[1] - OFF / 2 for p in now_polys), "a NOW room lies past half the shift"
assert all(max(q[1] for q in p) < AT[1] + 3 * OFF / 2 for p in then_polys)
# no weapon (nor anything to pick up) in rooms 2 to 6: only in the fight, Doom's (its regions' items)
assert not [th for th in m.things if (th["type"] in ajartime.AMMO or th["type"] in (2001, 2002, 2003, 2004, 2005, 2006, 82))
            and th["x"] < W7[0]]

WALK7 = ajartime.walk(DOORA7, (DOOR7[0] + 64, 5776), (PX7 + 8, sum(CLOCK7_Y) / 2), (A7[2], sum(CLOCK7_Y) / 2))
MEASURE = [f"MAP34: one body alone in room 3 reaches {', '.join(f'{p}/{s}' for p, s in ALONE)}; never the far side",
           f"    room 3: go 1 at the lever in {GO1_TO_LEVER / 8:.0f} tics on foot, go 2 on island 1 in "
           f"{GO2_TO_ISL1 / 8:.0f}; the throws at least {THROWS_APART:.0f} tics apart for go 2 to cross bridge 2",
           f"    room 5's plates {dist(P1, P2):.0f} apart ({dist(P1, P2) / RUN / SEC:.2f} s running), "
           f"{dist(P1, TDOOR5):.0f} and {dist(P2, TDOOR5):.0f} from the time door",
           "    the fight: H untaken iff fd1 and fd5 shut and (fd3 or fd2 shut); E taken iff fd2 open or (fd3 open and H "
           "taken); W and N always (asserted over the 16 settings); H untaken and E taken in one setting only: fd1, "
           "fd3, fd5 shut, fd2 open",
           f"    the fight: the hub's nearest tenant {NEAREST7:.0f} from A's door (its middle on H's face); from that "
           f"door to the clocked doorway {WALK7:.0f} on foot ({WALK7 / 8:.0f} tics walking, {WALK7 / 16:.0f} running); "
           f"the doorway's mouth kept {POCKET7} clear NOW"] + budget7()

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
