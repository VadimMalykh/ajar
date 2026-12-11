"""The loop lab (map LOOP, "Ajar: the loop lab"): MAP=LOOP ./run.sh; MAP=LOOP MODE=n tools/smoke.sh.

MAP30's end (PLAN.md, "The end's lab, as designed") with stand-ins for everything that is not the end itself. The rules
are src/zscript/loop.zs (AjarLoop), the tests src/zscript/looptest.zs (LoopTest).

  A  hall A     the stand-in for the old MAP01's hall: x 0..768, y 2000..2640, ceiling 160, plain walls. RED's far side
                in its west wall (y 2288..2352, line HALL_A_FAR), arms and ammunition on the floor. The player starts here
                (384, 2320) facing west. In its east wall a steel shutter (y 2256..2384, sector tag FLOOD_TAG) and behind it
                the pen (x 784..1040, y 2160..2480): four imps and two demons. North of the shutter a lever bay (y
                2496..2560) whose lever (THE FLOOD, a lab stand-in) opens the shutter for good (Door_Open).
  B  old cell   MAP01's cell (map_hinges1.cell) at (+2000, +4000): x 2000..2256, y 2500..2756, its frame OLD_FRAME (111) in
                its north wall (x 2096..2160). RED hangs there from the start, open onto hall A.
  C, D          the rescue and RED taken off the frame: loop.zs. With RED off OLD_FRAME, the frame opens onto the
                capsule's door (the time door).
  E  watched    MAP01's cell again at (+4000, 0): x 4000..4256, y -1500..-1244, frame WATCH_FRAME (112), the middle of its
     cell and   south wall (x 4048..4208) the capsule's pane. The capsule (MAP31's box, its look 3, hall 1's): x
     capsule    4016..4240, y -1756..-1516 (224 by 240; the pane 160 wide, sill 8, top 120, 16 thick), floor 0, ceiling
                128; its door CAPSULE_DOOR in the middle of its south wall (x 4096..4160), the time door's look.
  F  true cell  MAP01's cell and MAP01's hall, pit, ledge and gallery at MAP01's own place (map_hinges1.cell and
     and MAP01  .borrowed(whole=False): no vault, no way out, no player start, no RED or VIOLET of MAP01's own; YELLOW,
                BLUE and GREEN and every other thing and monster as MAP01 has them). The cell's south wall has a 64 piece
                in its middle (x 96..160, y -1500) with line id CELL_SOUTH: the mouth's target. A plain one-sided wall
                there held whoever came through at a walk (his box still over the wall, every next step refused: PLAN.md,
                the lab's findings), so it is two-sided, brick in the middle on both sides, wrapped, shut to shots,
                missiles and sight, with a nook 32 deep behind it (x 96..160, y -1532..-1500) for his box to come out
                of; loop.zs makes it a wall to everything once he is clear of it.
  G  night room the night room as ajarmap.way_home builds it, with no door of its own: x 6000..6320, y -2400..-2144. Its
                west end (line NIGHT_WEST, the time door's look) is the capsule door's other end; its east end, the brass
                frame's recess (no frame: nothing hangs there), is the mouth: a line portal (NIGHT_MOUTH) onto CELL_SOUTH.
  H  the step   loop.zs: RED hung in frame 101 by hand, crossed into MAP01's hall: the picture held, THE END, the level
                left.
"""
import ajarmap
import ajartime
import map_hinges1 as H1
from ajarmap import RED
from ajartime import TIME
from udmf import Map, rect

OLD_FRAME, WATCH_FRAME, TRUE_FRAME = 111, 112, 101
HALL_A_FAR = 2681           # RED's far side in hall A (RED's own, far_id(RED) = 201, is in MAP01's hall)
CAPSULE_DOOR = 2682         # the capsule's door: its portal line
NIGHT_WEST = 2683           # the night room's west end: the capsule door's other end
NIGHT_MOUTH = 2684          # the night room's east end: the brass frame's mouth
CELL_SOUTH = 2685           # the true cell's south wall, its middle 64: the mouth's target (T1)
FLOOD_TAG = 2686            # the steel shutter between hall A and the pen
OLD = (2000, 4000)          # where the old cell is, off MAP01's cell
WATCH = (4000, 0)           # ... and the watched cell
NIGHT = (6000, -2400)       # the night room's south-west corner
HALL_A = (0, 2000, 768, 2640)
PEN = (784, 2160, 1040, 2480)

m = Map()
m.align |= {"AJYB3"}        # the capsule's wall, laid by its place in the world (as MAP31's look has it)

# --- F: the true cell and MAP01's hall, first: the things of MAP01 in MAP01's order (their difficulties alike) ---------
H1.cell(m)
H1.borrowed(m, whole=False)
m.cut((96, -1500), (160, -1500))
m.sector(rect(96, -1532, 160, -1500), ceil=128, light=170, wall="AJBRICK")
m.line((96, -1500), (160, -1500), id=CELL_SOUTH, mid="AJBRICK", midboth=True, wrapmidtex=True, blockhitscan=True,
       blockprojectiles=True, blocksight=True)

# --- A: hall A, the shutter, the pen, the lever ------------------------------------------------------------------------
x1, y1, x2, y2 = HALL_A
ajarmap.room(m, [x1, x2], [y1, 2288, 2352, y2], lambda i, j: j == 1, ceil=160, light=176)
ajarmap.recess(m, (0, 2288), (0, 2352), (-1, 0), 0, HALL_A_FAR, OLD_FRAME, far_colour=RED)
ajarmap.steel(m, (768, 2256), (768, 2384), (1, 0), 0, FLOOD_TAG)
m.sector(rect(*PEN), ceil=160, light=150)
m.sector(rect(768, 2496, 784, 2560), ceil=128, light=176)              # the lever bay: AJLEVR is 128 high
m.line((784, 2496), (784, 2560), special=11, args=(FLOOD_TAG, 16), playeruse=True, mid="AJLEVR", exact=True)
m.thing(384, 2320, 1, angle=180)                                       # the player start
for x, y in ((48, 2048), (48, 2592), (720, 2048), (720, 2592)):
    m.thing(x, y, 2028)                                                # lamps
for (x, y), kind in (((256, 2160), 2001), ((300, 2160), 2008), ((340, 2160), 2008), ((256, 2480), 2002),
                     ((300, 2480), 2007), ((340, 2480), 2007), ((200, 2400), 2048), ((520, 2160), 2049)):
    m.thing(x, y, kind)                                                # shotgun, shells, chaingun, clips, ammo boxes
for x, y in ((840, 2220), (840, 2420), (900, 2260), (900, 2380)):
    m.thing(x, y, 3001, angle=180, skill=1)                            # four imps
for x, y in ((980, 2280), (980, 2360)):
    m.thing(x, y, 3002, angle=180, skill=1)                            # two demons

# --- B: the old cell, RED hung in its frame -----------------------------------------------------------------------------
H1.cell(m, *OLD, frame=OLD_FRAME)
for x, y in H1.CANDLES:
    m.thing(x + OLD[0], y + OLD[1], 34)
m.thing(128 + OLD[0], -1300 + OLD[1], ajarmap.DOOR_T, args=(HALL_A_FAR, RED, OLD_FRAME, 0))    # RED, the one RED

# --- E: the watched cell and the capsule -------------------------------------------------------------------------------
H1.cell(m, *WATCH, frame=WATCH_FRAME)
for x, y in H1.CANDLES:
    m.thing(x + WATCH[0], y + WATCH[1], 34)
CX, CY = WATCH[0] + 128, WATCH[1] - 1500 - 136                          # the capsule's middle
BOX = (CX - 112, CY - 120, CX + 112, CY + 120)                         # x 4016..4240, y -1756..-1516
m.sector(rect(*BOX), ceil=128, light=210, wall="AJYB3", ftex="AJYBF3", ctex="AJYBC3")
#     the pane: the cell's south wall is brick over and under it, the capsule's wall on the capsule's side
ga, gb = (CX - 80, WATCH[1] - 1500), (CX + 80, WATCH[1] - 1500)
ia, ib = (ga[0], ga[1] - 16), (gb[0], gb[1] - 16)
ajartime.glass(m, gb, ga, (0, -1), 0, trim=("AJYGT3", "AJYGT3"))
m.line(ga, gb, upper="AJBRICK", lower="AJBRICK", dontpegtop=True, dontpegbottom=True)
m.line(ia, ib, upper="AJYB3", lower="AJYB3", dontpegbottom=True, mid="AJYGL3", midboth=True)
#     its door, in the middle of its south wall: the time door's look (ajartime.box_door)
da, db = (CX + 32, BOX[1]), (CX - 32, BOX[1])
ajarmap.recess(m, da, db, (0, -1), 0, CAPSULE_DOOR, NIGHT_WEST, far_colour=TIME)
m.line(da, db, upper="AJYB3", dontpegtop=True)

# --- G: the night room, as way_home builds it, with no door of its own ----------------------------------------------
NX, NY = NIGHT
ajarmap.room(m, [NX, NX + 320], [NY, NY + 96, NY + 160, NY + 256], lambda i, j: j == 1, ceil=160, light=150,
             wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2")
LO, HI = NY + 128 - 32, NY + 128 + 32
#     west: the capsule door's other end (the time door's look, where a way-out door's far side is in every level)
ajarmap.recess(m, (NX, LO), (NX, HI), (-1, 0), 0, NIGHT_WEST, CAPSULE_DOOR, far_colour=TIME)
#     east: the brass frame's recess, no frame in it: the mouth, a line portal onto the true cell's south wall
ajarmap.recess(m, (NX + 320, LO), (NX + 320, HI), (1, 0), 0, NIGHT_MOUTH, CELL_SOUTH, arch="far", trim=("AJXA", "AJXAF"))
for cx, cy in ((32, 48), (32, 208), (288, 48), (288, 208)):
    m.thing(NX + cx, NY + cy, 35)                                      # candelabra

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
