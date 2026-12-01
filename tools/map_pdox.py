"""The paradox lab (map PDOX, "Ajar: the paradox lab"): MAP=PDOX ./run.sh

An engine and rules lab for the fourth secret level (PLAN.md, "The fourth
secret level: the paradox department", "The paradox lab: what it has to show"
and "The paradox lab (built 2026-11-30)"): rooms of goes (src/zscript/plate.zs)
joined with THEN and NOW (src/zscript/then.zs, tools/ajarthen.py) and with
credit; the rules are src/zscript/pdox.zs, the tests src/zscript/pdoxtest.zs
(MAP=PDOX MODE=1, 3..8 tools/smoke.sh). Plain colours, no look, no monsters.
THEN is NOW + (0, 4096).

Room 1, the bridge and the gate (fight 1, a room of goes in two times). NOW,
from south to north: the near side N (0..512 by 0..512, where the player
starts), the trench (y 512..832: 320 wide, 96 deep) with the bridge P (x
192..320) over it, the far side F (y 832..1152) and in its north wall the gate
G (x 224..288); behind G a passage that ends in a drop of 64 into room 2. THEN
the same hall, whole (no trench, no gate), with the cause's lever on its east
wall just north of the clocked doorway (y 264..328; on F's north wall before
Vadim's first play: PLAN.md, "The paradox lab after Vadim's first play"). One cause (tid 31, sector tag 11): setting 0 P up (floor 0)
and G shut; setting 1 P down (floor -96) and G open (128). A fixed clocked
doorway in N's east wall (frame 101 NOW, 121 THEN: the clocked door hung there
from the start and nailed, by the AjarPdoxRoom). Time doors (hall lines 3101..
3104): 1 N's west wall, 2 F's west wall, 3 THEN in the west wall where the
trench is NOW, 4 the trench's west wall (so that the trench is no dead end);
the box west of N, with the plate that forgets.

Room 2, on credit (fight 2, a room of goes NOW only; floor -64). The near side
A2 (x 128..704, y 1296..1488, under the drop), the credit gate C in its east
wall (sector tag 601; it opens on credit no sooner than 0:10 of the go: the
room thing's args[4]), the far side B2 (x 720..1360, y 1232..1552) with C's
plate by the time door (within 200 of its mouth, so that a later go is on it
in two or three seconds), the time door in its south wall and the box behind
it, and the way on W (sector tag 602) in its east wall; behind W the exit.
"""
import ajarmap
import ajartime
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM
from udmf import Map, rect

m = Map()
OFF = 4096
HALL_NOW, HALL_THEN = 0xD4D8DC, 0xF0E2C4
BRIDGE, TRENCH, BOX = 0xA8C0E0, 0x9C9890, 0xFFE8C0
NEAR2, FAR2, OUT = 0xDCE8D4, 0xE8DCD0, 0xE0F0D8

PDOX_CAUSE_T, PDOX_ROOM_T, CREDIT_GATE_T, CREDIT_WAY_T = 20260, 20261, 20262, 20263
CAUSE, CAUSE_TAG = 31, 11           # the cause's tid and the sector tag of P and G
FRAME = 101                         # the fixed clocked doorway (121 THEN)
GATE, WAY = 601, 602                # the credit gate's and the way on's sector tags
PLATE = (1136, 1296)                # by the time door's mouth (1040, 1232), off go 1's way along y 1392
NOT_BEFORE = 10                     # the credit gate opens on credit no sooner than this (seconds of the go)
START = (256, 64)
LEVER = ((512, 328), (512, 264))    # THEN, on N's east wall just north of the clocked doorway (192..256)

t = Times(m, off=(0, OFF), at=(64, 400))        # THEN if y > 2448


def pdox_shutter(a, b, out, floor, tag, kind):
    """A shutter (ajartime.shutter) whose thing is one of the lab's own kinds."""
    si = ajartime.shutter(m, a, b, out, floor, tag)
    assert m.things[-1]["type"] == ajartime.SHUTTER_T
    m.things[-1]["type"] = kind
    return si


# === room 1: the bridge and the gate =========================================
FIRST1 = len(m.polys)
t.now.room((0, 0, 512, 512), light=190, color=HALL_NOW)                                  # N
t.now.room((0, 512, 192, 832), floor=-96, light=170, color=TRENCH)                       # the trench, west of P
t.now.room((192, 512, 320, 832), light=190, color=BRIDGE, id=CAUSE_TAG,                  # P
           raw={"user_floors": 1, "user_f0": 0, "user_f1": -96})
t.now.room((320, 512, 512, 832), floor=-96, light=170, color=TRENCH)                     # the trench, east of P
t.now.room((0, 832, 512, 1152), light=190, color=HALL_NOW)                               # F
# G: shut (its ceiling at its floor) in setting 0, open 128 in setting 1; it does not come down on anyone
t.now.room((224, 1152, 288, 1168), ceil=0, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF", id=CAUSE_TAG,
           raw={"user_ceils": 1, "user_c0": 0, "user_c1": 128, "user_hold": 1})
for p, q in (((224, 1152), (288, 1152)), ((224, 1168), (288, 1168))):
    t.now.line(p, q, exact=True)
for p, q in (((224, 1152), (224, 1168)), ((288, 1152), (288, 1168))):
    t.now.line(p, q, mid="AJTRIM", dontpegbottom=True)
t.now.room((192, 1168, 320, 1296), ceil=160, light=190, color=HALL_NOW)                  # the passage, to the drop
# THEN: the same hall, whole
t.then.room((0, 0, 512, 512), light=225, color=HALL_THEN)
t.then.room((0, 512, 512, 832), light=225, color=HALL_THEN)
t.then.room((0, 832, 512, 1152), light=225, color=HALL_THEN)
t.lever(*LEVER, CAUSE)                                                                   # live THEN, dead NOW
t.then.thing(470, 296, PDOX_CAUSE_T, id=CAUSE, args=(2, CAUSE_TAG, 0, 0, 0))
# the fixed clocked doorway: the clocked door hung in 101 from the start (its other leaf in 121), nailed
for c, colour in ((t.now, HALL_NOW), (t.then, HALL_THEN)):                                # (as Times.clock_frame)
    c.frame((512, 192), (512, 256), (1, 0), FRAME, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
t.clocked(480, 224, 0, frame=FRAME)
m.thing(64, 64, PDOX_ROOM_T, args=(1, 0, 0, FRAME))
m.thing(*START, 1, angle=90)

# the time doors, the box and the zones
ajartime.hall_door(m, 1, 1, (0, 224), (0, 288), (-1, 0), 0, color=HALL_NOW)
ajartime.hall_door(m, 1, 2, (0, 960), (0, 1024), (-1, 0), 0, color=HALL_NOW)
ajartime.hall_door(m, 1, 3, (0, OFF + 640), (0, OFF + 704), (-1, 0), 0, color=HALL_THEN)
ajartime.hall_door(m, 1, 4, (0, 640), (0, 704), (-1, 0), -96, color=TRENCH)
m.sector(rect(-400, 160, -208, 352), ceil=160, light=210, color=BOX)
ajartime.box_door(m, 1, 1, (-208, 224), (-208, 288), (1, 0), 0, color=BOX)
ajartime.zone(m, 1, 1, -400, 160, -208, 352, grow=64)
ajartime.anew(m, -398, 256, 0)
ZONE1_NOW = (-80, -16, 592, 1296)       # N, the trench, F, the passage, the stubs of the time doors and of 101
ZONE1_THEN = (-80, OFF - 16, 592, OFF + 1176)
for z in (ZONE1_NOW, ZONE1_THEN):
    ajartime.zone(m, 1, 0, *z, goes=True)

# no dead end: from every place of room 1 a time door on foot (the passage: the drop, out of the room)
R1 = {"near": (0, 0, 512, 512), "bridge": (192, 512, 320, 832), "trench": (0, 512, 512, 832),
      "far": (0, 832, 512, 1152), "passage": (192, 1168, 320, 1296), "then": (0, OFF, 512, OFF + 1152)}
ajartime.on_foot("room 1", R1,
                 [("near", "bridge", True), ("bridge", "far", True), ("near", "trench"), ("bridge", "trench"),
                  ("far", "trench"), ("near", "then", True)],
                 {"near": [(0, 256)], "far": [(0, 992)], "then": [(0, OFF + 672)], "trench": [(0, 672)],
                  "passage": [(256, 1296)]})
ajartime.covers(m, "room 1", FIRST1, R1, zone=ZONE1_NOW)
ajartime.covers(m, "room 1 THEN", FIRST1, R1, zone=ZONE1_THEN)
# the trench is no gap to run across (320), and the drop into room 2 no step to climb back (64)
assert 832 - 512 >= 256 and 0 - (-64) >= 48


def dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


# a later go reaches the lever in well under the time a go needs to cross P: start -> the doorway -> the lever
# at most half of start -> P's north end
DOORWAY = (512, 224)
LEVER_MID = ((LEVER[0][0] + LEVER[1][0]) / 2, (LEVER[0][1] + LEVER[1][1]) / 2)
TO_LEVER, TO_P_END = dist(START, DOORWAY) + dist(DOORWAY, LEVER_MID), dist(START, (256, 832))
assert TO_LEVER <= TO_P_END / 2, f"the lever is {TO_LEVER:.0f} away, P's north end {TO_P_END:.0f}"
assert min(LEVER[0][1], LEVER[1][1]) >= 256 + 8, "the lever runs into the doorway's recess"

# === room 2: on credit ========================================================
FIRST2 = len(m.polys)
m.sector(rect(128, 1296, 704, 1488), floor=-64, ceil=128, light=200, color=NEAR2)       # A2, under the drop
pdox_shutter((704, 1360), (704, 1424), (1, 0), -64, GATE, CREDIT_GATE_T)               # C, worked from A2
m.sector(rect(720, 1232, 1360, 1552), floor=-64, ceil=128, light=200, color=FAR2)       # B2
ajartime.shutter_plate(m, *PLATE, GATE)
pdox_shutter((1376, 1360), (1376, 1424), (-1, 0), -64, WAY, CREDIT_WAY_T)              # W, worked from the exit side
m.thing(1300, 1500, PDOX_ROOM_T, args=(2, GATE, WAY, 0, NOT_BEFORE))
assert min(dist(PLATE, (712, 1392)), dist(PLATE, (720, 1392))) >= 256, "the plate is too near its gate"
assert dist(PLATE, (1040, 1232)) <= 200, "the plate is too far from the time door's mouth"
assert abs(PLATE[1] - 1392) >= 64, "the plate stands on the way from the gate to the way on"

# the time door, the box and the zones
ajartime.hall_door(m, 2, 1, (1008, 1232), (1072, 1232), (0, -1), -64, color=FAR2)
m.sector(rect(944, 880, 1136, 1072), floor=-64, ceil=96, light=210, color=BOX)
ajartime.box_door(m, 2, 1, (1008, 1072), (1072, 1072), (0, 1), -64, color=BOX)
ajartime.zone(m, 2, 1, 944, 880, 1136, 1072, grow=64)
ajartime.anew(m, 1134, 976, 180)
ZONE2 = [(120, 1296, 720, 1496), (720, 1160, 1360, 1560)]      # A2 with C's first half; B2 with the stub, to W
for z in ZONE2:
    ajartime.zone(m, 2, 0, *z, goes=True)
assert ZONE2[1][1] > 1072 + 64, "room 2's box zone and hall zone overlap"

R2 = {"near2": (128, 1296, 704, 1488), "far2": (720, 1232, 1360, 1552)}
ajartime.on_foot("room 2", R2, [("near2", "far2")], {"far2": [(1040, 1232)]})     # C always opens from A2
ajartime.covers(m, "room 2", FIRST2, R2, zone=(120, 1160, 1360, 1560))

# the exit, behind W (out of the room's zones)
m.sector(rect(1376, 1328, 1504, 1456), floor=-64, ceil=96, light=200, color=OUT)
m.sector(rect(1504, 1328, 1568, 1456), floor=-64, ceil=96, light=230, color=OUT, ftex="AJTRIMF")
m.line((1504, 1328), (1504, 1456), special=243, playercross=True)
m.line((1568, 1328), (1568, 1456), mid="AJEXIT", exact=True)

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(OFF + 0 > 400 + OFF / 2 > y for y in (1560, 1552)), "a NOW room lies past half the shift"

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
