"""The Flip as an ordinary door: the lab FLIP (MAP=FLIP ./run.sh)

A lab for the Flip on an ordinary 64 door (PLAN.md, "Owed", "New doors in maps 8 to 13", B: "the Flip door in one of
maps 5 to 20"; "The Flip as an ordinary door: the lab FLIP (built 2026-12-11)"), and the trial of the puzzle MAP14's
room is to have ("The Flip in MAP14: the room in the fitters' store"). One leaf with two far sides, YELLOW and PINK
(colours with no door of their own here): it has a next side, YELLOW at the start; every hang, plain or a swap, makes
it open onto the next side, and the other becomes next; taken down, nothing changes; while it hangs, nothing changes.
The rule is src/zscript/flip.zs; the tests src/zscript/fliptest.zs (MODE=1..5). Plain stock walls: a lab.

  the hall   x 0..896, y 0..512, ceiling 192 (region "hall"). The player starts at (448, 192) facing north; a shotgun
             and shells before him. Frame 101 in the north wall (x 416..480), the FLIP door leaning west of it; frame
             102 in the east wall (y 224..288); RED leans on the south wall. In the north wall, west and east of 101,
             two windows (x 96..224 and x 672..800, 64 deep, sill 16, top 128), each with a pane of glass at its far
             end (AJPANE: sight passes, nothing else): room A and room B beyond. In the south wall the door locked
             with key 3 (x 416..480), to the corridor and the night room.
  room A     x 64..352, y 576..832, ceiling 128 (region "a"): YELLOW's side, its far side 204 in the north wall (x
             176..240). No way in on foot. A lever on its east wall (y 704..768) opens the cage in room B for good
             (Door_Open on the cage's gate, tag CAGE_TAG; the lever stays thrown). One imp, all skills, asleep, facing
             north (away from the glass): a shot wakes it, or the sight of him.
  room B     x 544..864, y 576..832 but the cage, ceiling 128 (region "b"): PINK's side, its far side 206 in the north
             wall (x 592..656). No way in on foot. The cage in its north-east corner (x 688..864, y 656..832, its walls
             16 thick; region "cage"): on its south face, which the hall's east window looks at, a barred opening (x
             704..768, brass bars AJGRIL) through which key 3 is seen, and its gate (x 784..848), a steel door with no
             handle (ajarmap.steel) that the lever in A opens for good, as the fitters' vault's (map_fitter.py). Key 3
             lies behind the bars.
  the night  ajarmap.way_home for RED, x 288..608, y -704..-448 (region "night"): RED's far side 201 in its west end,
  room       the brass frame 190 in its east end; a corridor (x 416..480, y -448..-16) to the hall's locked door.

The answer (solve.py, PUZZLE below; 6 door actions): the Flip in 101: YELLOW; the lever; the Flip taken down and hung
again: PINK; key 3 in the cage; RED through the locked door into the night room, hung in the brass frame. Whoever
hangs it twice before the lever finds the cage shut, goes round once more, and loses nothing.
"""
import ajarmap
from ajarmap import RED, YELLOW, PINK
from udmf import Map, rect

WALL = "STONE2"              # plain stock walls: a lab
HALL = (0, 0, 896, 512)
ROOM_A = (64, 576, 352, 832)
ROOM_B = (544, 576, 864, 832)
WIN_A = (96, 224)            # the windows in the hall's north wall (x), 64 deep (y 512..576)
WIN_B = (672, 800)
SILL, TOP = 16, 128           # (a sill of 32 hid key 3 on the cage's floor from the hall's eye)
F101 = (416, 480)            # frame 101 in the hall's north wall
F102 = (224, 288)            # frame 102 in the east wall (y)
FAR_A = (176, 240)           # YELLOW's far side in A's north wall
FAR_B = (592, 656)           # PINK's far side in B's north wall
LEVER = (704, 768)           # the lever on A's east wall (y)
LEVER_ID = 681               # its line (fliptest.zs)
CAGE = (688, 656, 864, 832)  # the cage's block in B's north-east corner (its west and south walls 16 thick)
BARS = (704, 768)            # the barred opening in its south face (x)
SHUT = (784, 848)            # its gate (x)
CAGE_TAG = 68                # the gate's sector tag (the lever's Door_Open)
SHUT_ID = 682                # the gate's mouth line on B's side (fliptest.zs)
PANE_A, PANE_B = 683, 684    # the panes' lines (fliptest.zs)
NIGHT = (288, -704)          # the night room's south-west corner (320 by 256)
DOOR3 = (416, 480)           # the door locked with key 3, in the hall's south wall
DOOR3_ID = 685               # its mouth on the hall's side (fliptest.zs)
KEY3 = (736, 752)            # key 3, in the cage behind the bars
IMP = (208, 768)             # the imp in A

m = Map()

# --- the hall --------------------------------------------------------------------------------------------------------
m.sector(rect(*HALL), ceil=192, light=192, wall=WALL)
ajarmap.recess(m, (F101[0], 512), (F101[1], 512), (0, 1), 0, 101, 201)
ajarmap.recess(m, (896, F102[0]), (896, F102[1]), (1, 0), 0, 102, 201)
m.thing(448, 192, 1, angle=90)
ajarmap.flip(m, YELLOW, PINK, 360, 496, angle=270)        # the FLIP door, leaning west of 101
ajarmap.door(m, RED, 800, 16, angle=90)                    # RED, on the south wall
m.thing(448, 256, 2001)                                    # a shotgun, two boxes of shells
m.thing(400, 256, 2049)
m.thing(496, 256, 2049)
for x, y in ((32, 32), (864, 32), (32, 480), (864, 480)):
    m.thing(x, y, 2028)                                    # lamps

# the two windows: a sill recess 64 deep, its pane at the far end (as MAP26's night room's, ajarmap.way_home(grille=
# "glass")): blocking, projectiles and hitscan stopped, not blockeverything, so that sight passes
for (x1, x2), pane in ((WIN_A, PANE_A), (WIN_B, PANE_B)):
    m.sector(rect(x1, 512, x2, 576), floor=SILL, ceil=TOP, light=176, wall=WALL)
    m.line((x1, 576), (x2, 576), id=pane, mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True,
           blockhitscan=True, exact=True, midscale=(128 / (x2 - x1), 128 / (TOP - SILL)))

# --- room A: YELLOW's side, the lever, the imp ---------------------------------------------------------------------
m.sector(rect(*ROOM_A), ceil=128, light=176, wall=WALL)
ajarmap.recess(m, (FAR_A[0], 832), (FAR_A[1], 832), (0, 1), 0, ajarmap.far_id(YELLOW), 101, far_colour=YELLOW)
m.cut((352, LEVER[0]), (352, LEVER[1]))
m.line((352, LEVER[0]), (352, LEVER[1]), id=LEVER_ID, special=11, args=(CAGE_TAG, 16), playeruse=True,
       mid="AJLEVR", exact=True)                           # Door_Open: once, and it stays up (and the lever thrown)
m.thing(*IMP, 3001, angle=90, skill=1)                     # an imp, all skills, facing away from the glass
m.thing(88, 808, 2028)

# --- room B: PINK's side, the cage ---------------------------------------------------------------------------------
x1, y1, x2, y2 = ROOM_B
cx1, cy1 = CAGE[0], CAGE[1]
m.sector([(x1, y1), (x1, y2), (cx1, y2), (cx1, cy1), (x2, cy1), (x2, y1)], ceil=128, light=176, wall=WALL)
ajarmap.recess(m, (FAR_B[0], 832), (FAR_B[1], 832), (0, 1), 0, ajarmap.far_id(PINK), 101, far_colour=PINK)
m.sector(rect(cx1 + 16, cy1 + 16, x2, y2), ceil=128, light=200, wall=WALL)          # the cage's inside
# the barred opening (as a night room's grille, ajarmap.way_home(grille=)): brass bars, nothing passes
m.sector(rect(BARS[0], cy1, BARS[1], cy1 + 16), ceil=96, light=176, wall=WALL)
m.line((BARS[0], cy1), (BARS[1], cy1), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True, exact=True)
# its gate: a steel door with no handle (ajarmap.steel), opened for good by the lever in A (as the fitters' vault in
# map_fitter.py: a Door_Open lever on a steel door's tag)
ajarmap.steel(m, (SHUT[0], cy1), (SHUT[1], cy1), (0, 1), 0, CAGE_TAG)
m.line((SHUT[0], cy1), (SHUT[1], cy1), id=SHUT_ID)
ajarmap.key(m, 3, *KEY3)
m.thing(840, 600, 2028)

# --- the night room and its corridor -------------------------------------------------------------------------------
ajarmap.way_home(m, *NIGHT, RED)
m.sector(rect(DOOR3[0], -448, DOOR3[1], -16), ceil=128, light=176, wall=WALL)
ajarmap.roomdoor(m, (DOOR3[0], 0), (DOOR3[1], 0), (0, -1), 0, keys="3", line_id=DOOR3_ID)

PUZZLE = dict(
    start="hall", goal="exit", complete=True, home_frame=ajarmap.HOME,
    names={**ajarmap.NAMES, **ajarmap.FLIP_NAMES},
    walk=[("hall", "night", "3"), ("night", "hall", "3"),        # the door locked with key 3, the corridor
          ("b", "cage", "L"), ("cage", "b")],                    # the cage's gate: open for good once the lever is thrown
    keys={"L": "a", "3": "cage"},                                # L: the lever in A (thrown on being there)
    frames={101: "hall", 102: "hall", ajarmap.HOME: "night"},
    doors={RED: dict(home="night", lean="hall"), ajarmap.FLIP_KEY: dict(flip=("a", "b"), lean="hall")},
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
