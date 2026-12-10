"""The Trio lab (map TRIO): MAP=TRIO ./run.sh

A lab for the Trio (PLAN.md, "New doors in maps 8 to 13", B: MAP13; "The Trio lab"): three leaves of BLACK, chalked I,
II and III, with no far side of their own. Hung, a leaf opens ONE WAY onto the frame where another leaf of the trio
hangs; which one is the rule, and the lab has both, switched by a lever on the loft's face (and by the cvar
ajar_trio_rule in the tests). The level starts in rule B, the game's rule (Vadim, 2026-12-09: "B"), and is solved in 4
door actions under it; rule A is kept on the lever as the other rule to compare (6 door actions under it):
  rule A, the ring: I onto II, II onto III, III onto I, always; a leaf whose next one hangs nowhere is shut;
  rule B, the next that hangs: each leaf onto the next of I, II, III, I that hangs somewhere.
The rule is src/zscript/trio.zs; the tests src/zscript/triotest.zs (MODE=1..5).

  the hall   x 0..1024, y 0..512, ceiling 256 (region "hall"). The player starts at (512, 160) facing north; a
             shotgun, shells, a rocket launcher and rockets round him. Frames 101 (x 160..224) and 102 (x 352..416) in
             the south wall, 103 in the west wall (y 224..288). Leaves I and II lean on the south wall between 101 and
             102. In the west wall (y 352..448) the way to the night room; in the east wall (y 432..496) the doorway to
             the pen, with a line across it that no monster crosses.
  the loft   x 0..1024, y 512..704, floor 128 (region "loft"): too high to climb, open to the hall above a low rail
             along its edge (a blocking line with a railing drawn on it: nothing stands in the way of the eye). Frame
             105 in its north wall (x 480..544) with leaf III hung in it from the start; RED leans beside it. One gap in
             the rail (x 96..144), a squeeze (line SQUEEZE: empty hands only, no monster): the way off the loft for
             a player whose way back is shut, and no way down for a door.
             On the loft's face, under the rail (hall side): the rule's lever (x 416..480, line LEVER) and its sign
             (x 480..992, line SIGN), the rule that holds lit.
  the pen    east of the hall (region "pen"): its room x 1136..1472, y 0..512, ceiling 160, joined to the hall's doorway
             by a vestibule (x 1088..1120, y 288..496) that turns behind a baffle (x 1120..1136, y 352..512: no line of
             sight from the room to the doorway). Frame 104 in the room's south wall (x 1272..1336). Three imps and two
             demons near its north wall, deaf (ambush), facing north, their backs to 104; all skills.
  the night  ajarmap.way_home for RED, x -768..-448, y 448..704 (region "night"): RED's far side 201 in its west end,
  room       the brass frame 190 in its east end; a corridor (x -704..0, y 352..448) joins it to the hall's west wall.
"""
import ajarmap
from ajarmap import RED
from udmf import Map, rect

HALL = (0, 0, 1024, 512)
LOFT = (0, 512, 1024, 704)
UP = 128                     # the loft's floor
PEN = (1136, 0, 1472, 512)
VESTIBULE = (1088, 288, 1120, 496)
LINK = (1120, 288, 1136, 352)          # from the vestibule round the baffle into the pen's room
DOORWAY = (1024, 432, 1088, 496)
NIGHT = (-768, 448)          # the night room's south-west corner (320 by 256)
GAP = (96, 144)              # the squeeze in the loft's rail
LEVER_X = (416, 480)         # the rule's lever on the loft's face
SIGN_X = (480, 992)          # and its sign
LEVER, SIGN, LEVER_TID = 660, 661, 660     # line ids of the lever and the sign; the AjarTrioLever's tid
LEVER_T = 20620              # AjarTrioLever (trio.zs)
WALL = "STONE2"              # plain stock walls: a lab
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True)

m = Map()

# --- the hall and the loft ---------------------------------------------------------------------------------------
m.sector(rect(*HALL), ceil=256, light=192, wall=WALL)
m.sector(rect(*LOFT), floor=UP, ceil=256, light=200, wall=WALL)
ajarmap.recess(m, (160, 0), (224, 0), (0, -1), 0, 101, 201)
ajarmap.recess(m, (352, 0), (416, 0), (0, -1), 0, 102, 201)
ajarmap.recess(m, (0, 224), (0, 288), (-1, 0), 0, 103, 201)
ajarmap.recess(m, (480, 704), (544, 704), (0, 1), UP, 105, 201)
# the loft's edge: the rail, its gap (the squeeze), the lever and the sign
cuts = sorted({0, 1024, *GAP, *LEVER_X, *SIGN_X})
m.cut(*[(x, 512) for x in cuts])
for a, b in zip(cuts, cuts[1:]):
    if (a, b) == GAP:
        m.line((a, 512), (b, 512), id=ajarmap.SQUEEZE, blockmonsters=True)
    elif (a, b) == LEVER_X:
        m.line((a, 512), (b, 512), lower="AJTRLV1", special=130, args=(LEVER_TID,), playeruse=True, repeatspecial=True,
               id=LEVER, **RAIL)
    elif (a, b) == SIGN_X:
        m.line((a, 512), (b, 512), lower="AJTRSB", id=SIGN, **RAIL)
    else:
        m.line((a, 512), (b, 512), floorpeg=True, **RAIL)
m.thing(448, 480, LEVER_T, id=LEVER_TID, args=(LEVER, SIGN))

m.thing(512, 160, 1, angle=90)
ajarmap.trio(m, (256, 40, 90), (320, 40, 90), (512, 690, 270, 105))
ajarmap.door(m, RED, 640, 684, angle=270)
m.thing(512, 232, 2001)                                  # a shotgun, two boxes of shells
m.thing(464, 200, 2049)
m.thing(560, 200, 2049)
m.thing(416, 160, 2003)                                  # a rocket launcher, a box of rockets
m.thing(608, 160, 2046)
for x, y in ((64, 448), (960, 448), (64, 64), (960, 64), (64, 640), (960, 640)):
    m.thing(x, y, 2028)                                  # lamps

# --- the pen ----------------------------------------------------------------------------------------------------
m.sector(rect(*DOORWAY), ceil=128, light=176, wall=WALL)
m.line((DOORWAY[0], DOORWAY[1]), (DOORWAY[0], DOORWAY[3]), blockmonsters=True)
m.sector(rect(*VESTIBULE), ceil=128, light=160, wall=WALL)
m.sector(rect(*LINK), ceil=128, light=160, wall=WALL)
m.sector(rect(*PEN), ceil=160, light=176, wall=WALL)
ajarmap.recess(m, (1272, 0), (1336, 0), (0, -1), 0, 104, 201)
for x in (1200, 1304, 1408):
    m.thing(x, 448, 3001, angle=90, skill=1, ambush=True)            # imps
for x in (1252, 1356):
    m.thing(x, 400, 3002, angle=90, skill=1, ambush=True)            # demons
m.thing(1448, 32, 2028)

# --- the night room and its corridor ----------------------------------------------------------------------------
ajarmap.way_home(m, *NIGHT, RED)
m.sector(rect(-704, 352, 0, 448), ceil=128, light=176, wall=WALL)

PUZZLE = dict(
    start="hall", goal="exit", complete=True, home_frame=ajarmap.HOME, trio_rule="next",
    names={**ajarmap.NAMES, **ajarmap.trio_names(1)},
    walk=[("hall", "pen"), ("pen", "hall"),                 # the doorway and the vestibule
          ("loft", "hall", "", "squeeze"),                  # the gap in the rail: empty hands, and a drop
          ("hall", "night"), ("night", "hall")],            # the corridor
    frames={101: "hall", 102: "hall", 103: "hall", 104: "pen", 105: "loft", ajarmap.HOME: "night"},
    doors={RED: dict(home="night", lean="loft"), **ajarmap.trio_leaves(1, "hall", "hall", 105)},
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
