"""The hatch door lab (map HATCH): MAP=HATCH ./run.sh

A lab for the hatch door (PLAN.md, "New doors in maps 8 to 13", B: MAP09; "The hatch door lab"): a colour door in every
respect, except that hung it never opens as a door. Only the hatch in its leaf is open: both recesses (its frame's and
its far side's) stand with their floor at SILL and their ceiling at TOP while it hangs, so sight, shots and sound pass
and no body does. Picked up, hung, taken down and swapped by USE as any door. The rule is src/zscript/hatch.zs; the
tests src/zscript/hatchtest.zs (MODE=1..4).

  the hall     x 0..768, y 0..512, ceiling 160 (region "hall"). The player starts at (384, 96) facing north; a
               shotgun, two boxes of shells, a rocket launcher and a box of rockets on the floor round him. The HATCH
               door leans at (160, 40), on the south wall. Two plain frames in the north wall: 101 (x 160..224) and
               102 (x 544..608). In the east wall (y 224..288) the cell's steel door; in the west wall (y 352..448)
               the way to the night room.
  the cell     x 784..1168, y 64..448, ceiling 128 (region "cell"), 16 east of the hall: no way in on foot but its
               steel door (ajarmap.steel, tag 1, x 768..784), which has no handle on either side and opens for good
               when the target is shot; shut, nothing joins the cell to anything (no sound in). The HATCH door's far
               side (216) in its north wall (x 944..1008), its recess and stub going north. The target (tag 1, z 32)
               12 clear of its south wall straight opposite, at (976, 76). RED leans in its south-west corner at
               (824, 80). Two imps (864, 352), (1104, 320) and a demon (976, 256), on every skill, awake to sound.
  the night    ajarmap.way_home for RED (no grille, no only), x -768..-448, y 448..704 (region "night"): RED's far
  room         side 201 in its west end, the brass frame 190 in its east end. A hall (x -704..0, y 352..448) joins
               its south wall to the hall's west wall: it is walked into with a door in hand.
The answer: HATCH hung in 101 or 102, the three in the cell killed through the hatch (or not: the shot at the target
lets out whatever is still alive), the target shot through it, into the cell by the steel door, RED taken, RED in the
brass frame.
"""
import ajarmap
from ajarmap import RED, far_id
from udmf import Map, rect

HATCH = 16                   # the hatch door's args[1] (AjarHatch.HATCH); its far side far_id(16) = 216
HALL = (0, 0, 768, 512)
CELL = (784, 64, 1168, 448)
NIGHT = (-768, 448)          # the night room's south-west corner (320 by 256)
FAR = (944, 1008)            # the hatch door's far side, in the cell's north wall
WALL = "STONE2"              # plain stock walls: a lab

m = Map()

# --- the hall ---------------------------------------------------------------------------------------------------
m.sector(rect(*HALL), ceil=160, light=192, wall=WALL)
ajarmap.recess(m, (160, 512), (224, 512), (0, 1), 0, 101, 201)
ajarmap.recess(m, (544, 512), (608, 512), (0, 1), 0, 102, 201)
m.thing(384, 96, 1, angle=90)
ajarmap.door(m, HATCH, 160, 40, angle=90)
m.thing(384, 168, 2001)                                  # a shotgun, two boxes of shells
m.thing(336, 136, 2049)
m.thing(432, 136, 2049)
m.thing(288, 96, 2003)                                   # a rocket launcher, a box of rockets
m.thing(480, 96, 2046)
m.thing(64, 448, 2028)                                   # lamps
m.thing(704, 448, 2028)

# --- the cell and its steel door ---------------------------------------------------------------------------------
ajarmap.steel(m, (768, 224), (768, 288), (1, 0), 0, 1)
m.sector(rect(*CELL), ceil=128, light=176, wall=WALL)
ajarmap.recess(m, (FAR[0], 448), (FAR[1], 448), (0, 1), 0, far_id(HATCH), 101, far_colour=HATCH)
ajarmap.target(m, (FAR[0] + FAR[1]) / 2, 76, 1)
ajarmap.door(m, RED, 824, 80, angle=90)
for x, y in ((864, 352), (1104, 320)):
    m.thing(x, y, 3001, angle=90, skill=1)               # imps
m.thing(976, 256, 3002, angle=90, skill=1)               # a demon
m.thing(1136, 96, 2028)

# --- the night room and its hall -------------------------------------------------------------------------------
ajarmap.way_home(m, *NIGHT, RED)
m.sector(rect(-704, 352, 0, 448), ceil=128, light=176, wall=WALL)

PUZZLE = dict(
    start="hall", goal="exit", complete=True, home_frame=ajarmap.HOME,
    names={**ajarmap.NAMES, HATCH: "HATCH"},
    walk=[("hall", "cell", "a"), ("cell", "hall", "a"),     # the steel door: the target opens it
          ("hall", "night"), ("night", "hall")],            # the hall to the night room
    frames={101: "hall", 102: "hall", ajarmap.HOME: "night"},
    doors={RED: dict(home="night", lean="cell"),
           HATCH: dict(hatch=True, home="cell", lean="hall")},
    sights={"a": dict(through=HATCH, say="shoot the target in the cell through the HATCH door")},
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
