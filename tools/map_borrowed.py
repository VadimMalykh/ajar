"""MAP34 "Borrowed Time", the fourth secret level (third version, 2026-12-09): MAP=MAP34 ./run.sh

PLAN.md, "MAP34 "Borrowed Time", the fourth secret level: the first version, as decided (2026-12-01)", "... the
second version" and "MAP34: the third version, as to be built (2026-12-09)"; as built: "MAP34: the third version
(built 2026-12-09)". Four puzzle rooms in a row, each a room of goes on the paradox lab's rules (src/zscript/pdox.zs),
then the end room (no goes); every room but the first two is a lab's room built by the lab's own function, moved and
lowered: the specimen (tools/map_spec.py, spec_room), the rig (tools/map_rig.py, rig_room), the end
(tools/map_end.py, end_room). The level's tests: src/zscript/map34.zs (MAP=MAP34 MODE=1, 3..7 tools/smoke.sh), which
drive the labs' own tests (spectest.zs, rigtest.zs, endtest.zs) where the level reaches their rooms. THEN is NOW +
(0, 8192): every room's NOW lies under y 6144 (the AjarThen thing at (64, 2048)), and the row turns east where it
would pass it. Floors fall 64 at each join: every room after the first is come into by a drop of 64 from a passage,
and a room of goes' zone begins 16 past its drop (the body wholly over it), so that nobody stands on the ledge
inside the room and walks back out of it (which would end the room).

His arms are kept at the door (map34.zs, Map34Arms): at the level's start everything but the fist is taken (what he
carried, the ammunition, what was in his hands remembered), and said ("Test wing. Your arms are kept at the door.");
behind the start, in room 2's south wall, a hatch with a window and shelves showing what he carried (Map34ArmsShelf),
and over it the plate TEST WING. NO ARMS PAST THIS DOOR. (Map34ArmsPlate); in the way out's passage the rack, the same
shelves again (Map34ArmsRack): passing it he has everything back as he left it ("Your arms, as you left them.").
Health and armour are never touched. The labs' own fist-only switches are off here (the specimen's cell keeps its
hands off, user_keeparms; the rig's crew room args[3] 0).

2. The bridge and the gate (fight 2; floor 0): the lab's room 1 at two ages (map_pdox.bridge_room, aged) at (0, 0);
   cause 31 (tag 11), the fixed doorway 102 (122 THEN), clocked door 0; the player starts on its near side at (256,
   64), the hatch behind him.
3. The timetable (fight 3; floor -64; y 1296..3664): from the near side north, trench 1 with bridge 1, island 1,
   trench 2 with bridge 2, island 2, trench 3 with bridge 3, the far side and a passage to the drop (THEN: to a
   wall). Trenches 320 wide and 96 deep. One cause (AjarPdoxCause 32, sector tag 12) of two settings: 0, bridges 1
   and 3 up and 2 down; 1, bridge 2 up and 1 and 3 down, at both times. Its lever on the east wall by the fixed
   doorway (frame 103 on island 1's east wall, 123 THEN; clocked door 2), live THEN (a second throw puts it back),
   seized NOW. Time doors on the west wall of every place and every trench's west half, at both times, and on the
   east wall of every trench's east half; the box west of the near side.
4. The specimen (fight 4; floor -128): the specimen lab's room (map_spec.spec_room) with H's south-west corner at
   (192, 3696): room 3's passage drops into a neck 96 wide (x 192..288, y 3664..3696: the creature sees H's south
   wall from x 104 on) that runs into H's south wall at its west end (H x 192..960, y 3696..4592);
   the cell, the creature (tid 42), F to y 5296, W1 (4211) into K, W2 (4212) out of F, K NOW and K THEN (y + 8192)
   with the tank and the valve (cause 41), the fixed clocked doorway 101 (121 THEN; clocked door 1); the box west
   of H; the starved creature kept aside at (-704, 2800). Behind W2 a passage east (y 5344..5472) to the drop into
   the rig.
5. The rig (fight 5; floor -192): the rig lab's room (map_rig.rig_room) at (1536, 4384): come into from the west
   by the drop (y 5344..5472, at x 1504) into its neck (x 1504..1536, N's floor) and onto N; causes a b c d 51..54
   (sector tags the same), the shutters s 55 and x 56, the way on W 57, the clocked doorways cdN 104 and cdS 105 (124, 125 THEN; clocked doors 3 and 4), the posts 61..66,
   the box east of the hall (x 3296..3488). A limit of four goes. Behind W (x 2960, y 5312..5376) a passage east,
   south (x 3024..3152) and east again (y 4800..4928) into the end's start room.
The end (no goes; floor -256): the end room lab's room (map_end.end_room) with the hall's south-west corner at
   (4224, 5056): the slow hall (zone 4600), the Cyberdemon (4621) and the Revenant (4622) caged, D (4610) and its
   latches A B C (4611..4613), RED's frame 106 (its far side 201), the megasphere. Come into from its start room
   (x 4000..4320, y 4800..4992, floor -192) by the neck and the drop of 64 at the hall's south-west, as the lab's;
   landing in the hall the game is saved (map34.zs, Map34Arms). Behind D the way out: a passage south with the
   rack in its east wall, Doom's exit door, the exit line.
"""
import ajarmap
import ajartime
import gfx_institute
import map_end
import map_pdox as lab
import map_rig
import look34
import map_spec
import puzzle34
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM
from map_pdox import BOX, OUT, PDOX_CAUSE_T, PDOX_ROOM_T
from udmf import Map, rect

m = Map()
m.align |= gfx_institute.ALIGNED            # MAP11's walls (rooms 2 and 3) are laid by where they are
OFF = 8192
AT = (64, 2048)                     # the AjarThen thing: THEN is past y 2048 + OFF / 2 = 6144
HALF = AT[1] + OFF / 2
t = Times(m, off=(0, OFF), at=AT)
LOOK34 = look34.chosen(m)            # the level's look (AJAR_LOOK34, tools/look34.py: unset look 2; 0: None, the plain level)
part = LOOK34.part if LOOK34 else lambda group: None
RUN = 16                            # running, a tic (PLAN.md: "Running (16 a tic)")
SEC = 35
START = (256, 64)                   # the lab's own start, on room 2's near side
SEIZED2, SEIZED3 = 6031, 6032       # the seized levers' things (their causes' tids + 6000)
SHELF_T, RACK_T, ARMS_PLATE_T = 20470, 20471, 20472     # map34.zs: Map34ArmsShelf, Map34ArmsRack, Map34ArmsPlate
SLOTS = 8                           # the shelves' places: one for each of Doom's weapons but the fist
ROOMS = {}                          # each room's sectors (first, last) and zones, for the asserts that they do not overlap


def built(name, first, zones=()):
    ROOMS[name] = (first, len(m.polys), list(zones))


# === room 2: the bridge and the gate (the lab's room 1, at two ages) ==========================================
_f = len(m.polys)
R2 = lab.bridge_room(m, t, 2, at=(0, 0), z=0, cause=31, tag=11, frame=102, n=0, name="MAP34 room 2",
                     zone_y=(-16, 1296 + 16), start=START, entry=START, aged=dict(seized=SEIZED2, bay=1))
built("room 2", _f, [R2["zone"], R2["then"], (-400 - 64, 160 - 64, -208 + 64, 352 + 64)])

# --- the hatch behind the start: a window in N's south wall (sill 40, head 112), behind it the store and its shelf,
#     what he carried on it (Map34ArmsShelf: the slot's weapon, shown while kept); the plate over the window ---------
HATCH = (160, 352)                  # the window (x)
STORE = (144, -176, 368, -16)       # behind it (NOW only: THEN the wall is whole)
_f = len(m.polys)
ajartime.glass(m, (HATCH[1], 0), (HATCH[0], 0), (0, -1), 0, sill=40, top=112)
m.sector(rect(STORE[0], STORE[1] + 40, STORE[2], STORE[3]), floor=0, ceil=128, light=176, color=0xE8E0D0)
m.sector(rect(STORE[0], STORE[1], STORE[2], STORE[1] + 40), floor=40, ceil=128, light=176, color=0xC8B898,
         wall="AJTRIM", ftex="AJTRIMF")                                              # the shelf, 40 deep, 40 high
SHELF_X = [176 + 24 * i for i in range(SLOTS)]
for i, x in enumerate(SHELF_X):
    m.thing(x, STORE[1] + 20, SHELF_T, angle=90, args=(i,))
m.thing((HATCH[0] + HATCH[1]) / 2, 1, ARMS_PLATE_T, angle=90, height=120.0)
built("the hatch", _f)
assert STORE[3] <= R2["zone"][1], "the store lies in room 2's zone"
assert all(HATCH[0] < x < HATCH[1] for x in (START[0] - 24, START[0] + 24)), "the window is not behind the start"


# === room 3: the timetable ===================================================================================
Y3, Z3 = 1296, -64
CAUSE3, TAG3, FRAME3 = 32, 12, 103
# along y from the near side: (name, y1, y2, kind); kind "place" or a bridge's floors (setting 0, setting 1)
UP, DOWN = Z3, Z3 - 96
BANDS = [("near", 0, 320, None), ("t1", 320, 640, (UP, DOWN)), ("isl1", 640, 960, None),
         ("t2", 960, 1280, (DOWN, UP)), ("isl2", 1280, 1600, None), ("t3", 1600, 1920, (UP, DOWN)),
         ("far", 1920, 2240, None)]
LAMP3 = {"near": True, "isl1": False, "isl2": True, "far": False, "t1": True, "t2": False, "t3": True}
END3 = 2240                          # the far side's north wall; the passage to 2368, the drop into the specimen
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
built("room 3", FIRST3, [ZONE3_NOW, ZONE3_THEN, (-400 - 64, Y3 + 64 - 64, -208 + 64, Y3 + 256 + 64)])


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

# === room 4: the specimen (the specimen lab's room), come into by a drop from room 3's passage ===============
# room 3's passage (x 192..320) drops 64 into a neck 96 wide that runs into H's south wall at its west end: what the
# creature sees of that wall from its cell ends at x 104 (P2's shadow), so the way in is narrowed to x 0..96 of H
SX, SY, Z4 = 192, 3696, -128
NECK4 = (192, Y3 + END3 + 128, 288, SY)
LANDING4, DROP4 = (48, 40), (NECK4[0] - SX, NECK4[2] - SX)      # (room coordinates: where he first stands in H; the way in)
assert NECK4[1] == 3664 and Z4 == Z3 - 64, "the specimen is come into by a drop of 64 from room 3's passage"
_f = len(m.polys)
m.sector(rect(*NECK4), floor=Z4, ceil=Z4 + 160, light=190, color=map_spec.HALL)
SPEC = map_spec.spec_room(m, t, 4, at=(SX, SY), z=Z4, frame=101, n=1, zone_y=NECK4[1] + 16 - SY, landing=LANDING4,
                          drop=DROP4, keep_arms=True, look=part("spec"), name="MAP34: the specimen")
if LOOK34 and LOOK34.groups["spec"]:
    LOOK34.part("spec").restyle(_f, _f + 1, {map_spec.HALL: ("place", 160)})           # (the neck)
built("the specimen", _f, SPEC["zones"][:1] + [SPEC["then"], tuple(v + (-64 if i < 2 else 64) for i, v in enumerate(SPEC["zones"][1]))])
LIMBO4 = (SX + map_spec.LIMBO[0], SY + map_spec.LIMBO[1], SX + map_spec.LIMBO[2], SY + map_spec.LIMBO[3])
assert SPEC["zones"][0][1] == ZONE3_NOW[3], "room 3 and the specimen meet 16 past the drop"
assert DROP4[1] - DROP4[0] >= 48 and SPEC["zones"][0][1] > NECK4[1] and SPEC["zones"][0][1] < NECK4[3]

# --- behind W2: a passage east to the drop onto the rig's N ---------------------------------------------------------
RX, RY, Z5 = 1536, SY + 1648 - 960, -192           # (W2's back, y 5344, level with the rig's way in)
W2A, W2B = SPEC["w2"]
PASS45 = (W2A[0], W2A[1] + 16, RX - map_rig.NECK_LONG, RY + 1088)    # (from W2's back to the rig's neck: the drop)
assert PASS45[1] == RY + 960 and PASS45[3] - PASS45[1] == 128, "the passage meets the rig's way in"
_f = len(m.polys)
m.sector(rect(*PASS45), floor=Z4, ceil=Z4 + 160, light=200, color=OUT)
built("passage 4-5", _f)

# === room 5: the rig (the rig lab's room), come into from the west ==========================================
RIG_IDS = dict(cause=dict(stair=51, b1=52, b2=53, span=54), tag=dict(stair=51, b1=52, b2=53, span=54), s=55, x=56,
               way=57, frame_n=104, frame_s=105, door_n=3, door_s=4, post=dict(E=61, P1=62, P5=63, P4=64, P2=65, P3=66),
               start=dict(N=67, F=68))
assert Z4 == Z5 + 64
_f = len(m.polys)
RIG = map_rig.rig_room(m, t, 5, at=(RX, RY), z=Z5, ids=RIG_IDS, fist=False, look=part("rig"), name="MAP34: the rig")
RIG_BOX = (RX + 1760 - 64, RY + 1088 - 64, RX + 1952 + 64, RY + 1280 + 64)
built("the rig", _f, RIG["zones"] + [RIG["then"], RIG_BOX])
RIG_MODEL = puzzle34.check(RIG["walks"], say=lambda s: None, name="MAP34's rig as built")

# --- behind W: east, south and east again into the end's start room ----------------------------------------------
EX, EY, ZE = 4224, 5056, -256
WX = RX + 1424                       # W's face on its far side
PASS_A = (WX, RY + 960, 3152, RY + 1024)                  # behind W
PASS_B = (3024, EY - 256, 3152, RY + 960)                 # south, clear of the rig's east wall and time door 10's stub
PASS_C = (3152, EY - 256, EX - 224, EY - 128)             # east into the start room's west wall
START_E = (EX - 224, EY - 256, EX + 96, EY - 64)          # the end's start room and neck (map_end's, at floor + 64)
NECK_E = (EX, EY - 64, EX + 96, EY)
_f = len(m.polys)
for b in (PASS_A, PASS_B, PASS_C):
    m.sector(rect(*b), floor=Z5, ceil=Z5 + 128, light=200, color=OUT)
m.sector(rect(*START_E), floor=ZE + 64, ceil=ZE + 64 + 128, light=192)
m.sector(rect(*NECK_E), floor=ZE + 64, ceil=ZE + 64 + 128, light=192)
built("passage 5-end", _f)
assert Z5 == ZE + 64, "the end is come into by a drop of 64"
assert PASS_B[0] > RIG["zones"][0][2] and PASS_A[3] <= RIG_BOX[1], "the passage behind W runs in the rig's zones"
assert min(b[2] - b[0] for b in (PASS_A, PASS_B)) >= 64 and min(b[3] - b[1] for b in (PASS_A, PASS_C)) >= 64

# === the end (the end room lab's room) ======================================================================
_f = len(m.polys)
END = map_end.end_room(m, (EX, EY), z=ZE, frame=106, look=part("end"))
# the glass's tunnel cut behind the portal lines of frame 106 and of RED's far side, one door at each end of it
# (ajarmap.cut_behind: GLES drew its sill into the door)
_x1, _y1, _x2, _y2 = map_end.WINDOW
_g = m.polys.index(rect(EX + _x1, EY + _y1, EX + _x2, EY + _y2), _f)
for _mouth, _way in ((map_end.RED_MOUTH[0], (1, 0)), (map_end.RED_FAR[0], (-1, 0))):
    _g = ajarmap.cut_behind(m, _g, (EX + _mouth[0], EY + _mouth[1]), _way)
built("the end", _f)
# its asserts with this level's way in (room coordinates, the hall's floor 0): the neck, the start room, the passage
R = lambda b, fl, ce: (b[0] - EX, b[1] - EY, b[2] - EX, b[3] - EY, fl, ce)
END_LINES = map_end.asserts([R(START_E, 64, 192), R(NECK_E, 64, 192), R(PASS_C, 64, 192)],
                            R(START_E, 64, 192)[:5])
END_START = (EX - 160, EY - 160)                          # where the lab's player starts (endtest.zs's MODE 4 sets out)

# --- behind D: the way out, the rack, Doom's exit door, the exit line ------------------------------------------
(DX1, DY0), (DX2, _) = END["out"]
OUT_H, EXIT_H, EXIT_TAG = 128, 72, 341                    # the passage's height, the exit door's (Doom's EXITDOOR)
WAY_OUT = (DX1, DY0 - 336, DX2, DY0)                      # south from D
RACK = (DX2, WAY_OUT[1] + 48, DX2 + 40, WAY_OUT[1] + 48 + 224)     # the rack: a shelf in the east wall, 40 high
LEAF = (WAY_OUT[1] - 24, WAY_OUT[1] - 8)                  # the exit door's leaf (y), 8 of door height each side of it
_f = len(m.polys)
m.sector(rect(*WAY_OUT), floor=ZE, ceil=ZE + OUT_H, light=200, color=OUT)
m.sector(rect(*RACK), floor=ZE + 40, ceil=ZE + 112, light=200, color=0xC8B898, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
RACK_Y = [RACK[1] + 20 + 26 * i for i in range(SLOTS)]
for i, y in enumerate(RACK_Y):
    m.thing(DX2 + 20, y, RACK_T, angle=180, args=(i,))
m.sector(rect(DX1, LEAF[1], DX2, WAY_OUT[1]), floor=ZE, ceil=ZE + EXIT_H, light=192, color=OUT)
leaf = m.sector(rect(DX1, LEAF[0], DX2, LEAF[1]), floor=ZE, ceil=ZE, light=176, wall="EXITDOOR", ftex="FLAT20",
                ctex="FLAT20", id=EXIT_TAG)
for y in LEAF:                                            # Doom's: USE opens it (Door_Raise, the sector behind)
    m.line((DX1, y), (DX2, y), special=12, args=(0, 16, 150), playeruse=True, repeatspecial=True, back=leaf)
for x in (DX1, DX2):
    m.line((x, LEAF[0]), (x, LEAF[1]), mid="DOORTRAK", dontpegbottom=True)
m.sector(rect(DX1, LEAF[0] - 72, DX2, LEAF[0]), floor=ZE, ceil=ZE + EXIT_H, light=192, color=OUT)
EXIT_Y = LEAF[0] - 72
m.sector(rect(DX1, EXIT_Y - 56, DX2, EXIT_Y), floor=ZE, ceil=ZE + OUT_H, light=230, color=OUT, ftex="AJTRIMF")
m.line((DX1, EXIT_Y), (DX2, EXIT_Y), special=243, playercross=True)
m.line((DX1, EXIT_Y - 56), (DX2, EXIT_Y - 56), mid="AJEXIT", exact=True)
built("the way out", _f)
assert not any(s.get("id") == EXIT_TAG for i, s in enumerate(m.sectors) if i != leaf)
assert DX2 - DX1 >= 48 and RACK[0] == WAY_OUT[2] and RACK[1] > WAY_OUT[1] and RACK[3] < WAY_OUT[3]


# the joins' look (the hatch, the passages, the start room, the way out and its rack)
JOINS = part("joins")
if JOINS:
    _p = {OUT: ("place", 152), None: ("place", 152), 0xE8E0D0: ("place", 208), 0xC8B898: ("place", 208)}
    for _n in ("the hatch", "passage 4-5", "passage 5-end", "the way out"):
        JOINS.join(*ROOMS[_n][:2], _p)
    JOINS.hatch(((HATCH[0] + HATCH[1]) / 2, 0), STORE)
    JOINS.rack(RACK[0], RACK[1], RACK[3], ZE)
    JOINS.done()


# === the level as a whole ===================================================================================
import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
# NOW lies within half the shift of the AjarThen thing, THEN beyond it
then_polys = [p for p in m.polys if min(q[1] for q in p) > HALF]
now_polys = [p for p in m.polys if max(q[1] for q in p) < HALF]
assert len(then_polys) + len(now_polys) == len(m.polys), "a sector lies across the line between NOW and THEN"
assert all(min(q[1] for q in p) > AT[1] - OFF / 2 for p in now_polys), "a NOW room lies past half the shift"
assert all(max(q[1] for q in p) < AT[1] + 3 * OFF / 2 for p in then_polys)


def box(poly):
    return (min(q[0] for q in poly), min(q[1] for q in poly), max(q[0] for q in poly), max(q[1] for q in poly))


def apart(a, b):
    return a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]


# no two rooms (nor a room and a passage) overlap, NOW or THEN: no sector of one within another's bounds, and no zone
# of one room over another's (a room's own zones may meet; each room's box zone is its box grown by 64; a room's hall
# zone reaches 16 into the next room, past the drop, as rooms 2 and 3 always have)
names = list(ROOMS)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        A, B = ROOMS[a], ROOMS[b]
        for si in range(A[0], A[1]):
            for sj in range(B[0], B[1]):
                assert apart(box(m.polys[si]), box(m.polys[sj])), f"{a} and {b} overlap at {box(m.polys[si])} {box(m.polys[sj])}"
        for za in A[2]:
            for zb in B[2]:
                assert apart(za, zb), f"{a}'s zone {za} and {b}'s {zb} overlap"
for name, (_, _, zones) in ROOMS.items():
    for z in zones:
        assert apart(z, LIMBO4), f"the specimen's limbo lies in {name}'s zone {z}"
# no weapon nor ammunition lies anywhere: his own are given back at the way out
assert not [th for th in m.things if th["type"] in ajartime.AMMO or th["type"] in (2001, 2002, 2003, 2004, 2005, 2006, 82)]
assert sum(1 for th in m.things if th["type"] == 1) == 1, "one start"

MEASURE = [f"MAP34: one body alone in room 3 reaches {', '.join(f'{p}/{s}' for p, s in ALONE)}; never the far side",
           f"    room 3: go 1 at the lever in {GO1_TO_LEVER / 8:.0f} tics on foot, go 2 on island 1 in "
           f"{GO2_TO_ISL1 / 8:.0f}; the throws at least {THROWS_APART:.0f} tics apart for go 2 to cross bridge 2",
           f"    the specimen: the landing out of its sight; from it to P1's hiding place "
           f"{map_spec.asserts(LANDING4, DROP4)[0]:.0f} in its sight ({map_spec.SEARCH})",
           f"    the rig: walks measured {', '.join(f'{w} {s:.2f}' for w, s in RIG['walks'].items())}",
           f"    the end: {END_LINES}"] + ["    the rig's model: " + s for s in RIG_MODEL]

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--lines"]:
        print("\n".join(MEASURE))
    else:
        sys.stdout.write(m.textmap())
