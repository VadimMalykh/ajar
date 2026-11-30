"""Mirrors (map MIR): what MAP15 needs of a mirror. MAP=MIR ./run.sh; the
checks are in src/zscript/mirror.zs (MODE=1..3 tools/smoke.sh).

Three rooms with no way between them (the checks put the player in each).
  1. The hall: a mirror on the west wall. An emitter fires at it aslant, and
     a sensor on the east wall is where light would go on to. A GREEN door
     that only the mirror shows leans by the east wall; frame 101 north.
  2. The cell: a mirror on the west wall and an imp that only it shows.
  3. The lodging: frames 111 and 112, which face each other, both TEAL
     leaves and BLUE. The check brings a lodger.
  4. A mirror in a room of goes (MODE=4; for MAP32 room 1's secret, "the
     glass shows later"): a hall with a time door and the box (as the plate
     lab's), a mirror on its west wall, an ORANGE leaf leaning there that
     only the glass shows, and a sprung frame (141, ORANGE only) with its
     plate. North of the hall and 96 above it the cache, part of the room:
     its frame (142) with the other ORANGE leaf hung from the start, a
     megasphere (one that lies there again in every go, 20058), and a hole
     in its south wall that drops back into the hall.
"""
import ajarmap
import ajartime
from ajarmap import BLUE, GREEN, ORANGE, TEAL, far_id
from udmf import Map, rect

m = Map()
HALL, CELL, LODGE, FAR = 0xD8E8FF, 0xFFD8D8, 0xE0FFD8, 0xFFE8C0
MIRROR = 182        # Line_Mirror
UNSEEN_IMP_T = 20092


def mirror(a, b):
    m.cut(a, b)
    m.line(a, b, special=MIRROR)


# --- 1: the hall ------------------------------------------------------------
m.sector(rect(0, 0, 640, 640), ceil=192, light=200, color=HALL)
mirror((0, 96), (0, 416))
ajarmap.recess(m, (288, 640), (352, 640), (0, 1), 0, 101, 201, color=HALL)
# the beam leaves (382, 65) along 153 degrees, strikes the mirror at y = 260
# and would go on to (626, 579)
ajarmap.emitter(m, 400, 56, 153, 721, (480, 0), (512, 0))
ajarmap.target(m, 626, 579, 5, beam=True)
ajarmap.door(m, GREEN, 520, 420, angle=180, unseen=True)
m.sector(rect(0, 1000, 256, 1256), ceil=160, light=200, color=FAR)       # GREEN's far side
ajarmap.recess(m, (0, 1096), (0, 1160), (-1, 0), 0, far_id(GREEN), 101, far_colour=GREEN, color=FAR)
m.thing(320, 100, 1, angle=90)
m.thing(600, 40, 2028)

# --- 2: the cell ------------------------------------------------------------
m.sector(rect(2000, 0, 2384, 384), ceil=192, light=200, color=CELL)
mirror((2000, 64), (2000, 320))
m.thing(2080, 300, UNSEEN_IMP_T, angle=0)
m.thing(2340, 40, 2028)

# --- 3: the lodging ---------------------------------------------------------
m.sector(rect(4000, 0, 4512, 384), ceil=192, light=200, color=LODGE)
ajarmap.recess(m, (4000, 160), (4000, 224), (-1, 0), 0, 111, 201, color=LODGE)
ajarmap.recess(m, (4512, 160), (4512, 224), (1, 0), 0, 112, 201, color=LODGE)
ajarmap.pair(m, TEAL, (4200, 60, 90), (4260, 60, 90))
ajarmap.door(m, BLUE, 4320, 60, angle=90)
m.sector(rect(4000, 1000, 4256, 1256), ceil=160, light=200, color=FAR)   # BLUE's far side
ajarmap.recess(m, (4000, 1096), (4000, 1160), (-1, 0), 0, far_id(BLUE), 101, far_colour=BLUE, color=FAR)

# --- 4: a mirror in a room of goes (src/zscript/mirror.zs, GlassGoesScript) --
# The hall 640 by 512, ceiling 224 (over the hole's 192); fight 1, the map's
# only one. The time door in its south wall, the box south of it.
GOES, BOX, CACHE = 0xE8E0D0, 0xFFE8C0, 0xE0E8FF
HX, CF = 6000, 96                   # the hall's west wall; the cache's floor
FS, FC = 141, 142                   # the sprung frame (hall), the cache's frame
m.sector(rect(HX, 0, HX + 640, 512), ceil=224, light=200, color=GOES)
mirror((HX, 96), (HX, 416))
ajartime.hall_door(m, 1, 1, (HX + 64, 0), (HX + 128, 0), (0, -1), 0, color=GOES)
m.sector(rect(HX, -400, HX + 192, -208), ceil=160, light=210, color=BOX)
ajartime.box_door(m, 1, 1, (HX + 64, -208), (HX + 128, -208), (0, 1), 0, color=BOX)
ajartime.zone(m, 1, 1, HX, -400, HX + 192, -208, grow=64)
ajartime.anew(m, HX + 96, -398, 90)
# the sprung frame in the north wall, ORANGE only; its plate 312 from the mouth
ajarmap.recess(m, (HX + 160, 512), (HX + 224, 512), (0, 1), 0, FS, FC, home=ORANGE, only=3, color=GOES)
ajartime.plate(m, HX + 192, 200, FS)
# the cache, 96 up, north of the hall: its frame in its north wall, the hole in its south wall
m.sector(rect(HX + 400, 528, HX + 640, 768), floor=CF, ceil=CF + 128, light=190, color=CACHE)
ajarmap.recess(m, (HX + 480, 768), (HX + 544, 768), (0, 1), CF, FC, FS, color=CACHE)
m.sector(rect(HX + 496, 512, HX + 560, 528), floor=CF, ceil=CF + 96, light=150, wall="AJXA", ftex="AJTRIMF",
         ctex="AJTRIMF")
m.thing(HX + 512, 730, 20058)       # AjarSphereEachGo, on the way in from the frame
# the ORANGE Pair: the leaf only the glass shows leans in the hall, facing the
# mirror; its twin hangs in the cache's frame
ajarmap.pair(m, ORANGE, (HX + 520, 300, 180), (HX + 512, 740, 270, FC), unseen=0)
# one zone over the hall and the cache (the time door's stub, the frames' stubs)
ajartime.zone(m, 1, 0, HX, 0, HX + 640, 768, grow=72, goes=True)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
