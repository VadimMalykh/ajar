"""The return wall lab (map UTURN): MAP=UTURN ./run.sh

A lab for the return wall (PLAN.md, "New doors in maps 8 to 13", B: "MAP11 or MAP12: the return wall"; "The return
wall lab"): both leaves of a Pair hung in two frames side by side in one wall. The engine joins the two frame lines,
so the wall is a half-turn about the point midway between them: what goes in by one leaf comes out of the other,
heading back into the same room. No new door, no change to the Pair's rule or to the solver. The lab measures what
that does in a fight (src/zscript/uturntest.zs, MODE=1..5) and is a room to play it in. src/zscript/uturn.zs: rule N
("a shot that has been through a door is nobody's", ajar_shot_nobodys, this map only) and the two levers.

  the hall     x 0..640, y 256..1152, ceiling 160 (with the company's end, x 0..640, y 0..1152). The player starts at
               (320, 640) facing north; his arms in two rows south of him. The north wall is the return wall: three
               free frames, 111 (x 176..240) and 112 (x 256..320), 16 of wall (the pier) between them, and 113 (x
               432..496), 112 of wall between it and 112. Both ORANGE leaves lean on the west wall, TEAL's loose leaf
               on the east wall. Lever "THE COMPANY" on the east wall (y 576..704), lever "A SHOT THROUGH A DOOR IS
               NOBODY'S: ON / OFF" on the west wall (y 576..704).
  the booth    x 528..624, y 1040..1152 (inside 536..616), ceiling 128, at the north wall's east end: frame 114 (x
               544..608) in its north wall, TEAL's other leaf hung in it from the start; its south side a pane of
               glass (seen through; stops bodies, shots and missiles), its other sides wall. The target (tag 1, hit
               only, no blast) stands 12 inside the glass straight opposite 114's middle: only a shot that comes out of
               114 reaches it.
  the cell     x -272..-16, y 768..960, ceiling 128, behind a steel door with no handle in the hall's west wall (tag
               1, y 832..896): RED leans in it.
  the night    ajarmap.way_home for RED, x -768..-448, y 416..672: RED's far side 201 in its west end, the brass frame
  room         190 in its east end; a corridor x -704..0, y 320..416 joins its south wall to the hall's west wall.
  the company  at the south end, behind a steel shutter the full width (x 0..640, y 240..256, sector tag 2) that the
               lever THE COMPANY opens for good: a dais x 0..640, y 0..160, floor 24, its edge a line that blocks
               monsters (3 imps, 2 shotgun guys, a mancubus, an arachnotron on it), and in front of the line, free to
               come, an apron y 160..240 at floor 0 (2 demons, 2 lost souls). Shut, nothing passes the shutter: they
               neither see nor hear the hall.
The answer: TEAL's loose leaf hung in 111, 112 or 113, a shot into it comes out of 114 at the target, the steel door
opens; RED out of the cell, RED in the brass frame. No solver (as the Pair's lab, map LAB): nothing here can be lost
(PLAN.md, "The return wall lab": the booth reached through the pair is the one place to think of).
"""
import ajarmap
from ajarmap import RED, TEAL, ORANGE
from udmf import Map, rect

WALL = "STONE2"              # plain stock walls: a lab
LEVER_T = 20600              # UturnLever (uturn.zs): a lever's work, by args[0]
COMPANY_TAG = 2              # the company's shutter
FRAMES = {111: (176, 240), 112: (256, 320), 113: (432, 496)}
BOOTH = (528, 1040, 624, 1152)
BOOTH_IN = (536, 616)        # the booth's inside, across (its side walls 8 and 24 thick, solid)
F114 = (544, 608)
GLASS_Y = 1040

m = Map()

# --- the hall: its walls, the return wall's three frames ---------------------------------------------------------
m.sector([(0, 256), (0, 1152), (BOOTH[0], 1152), (BOOTH[0], GLASS_Y), (640, GLASS_Y), (640, 256)],
         ceil=160, light=192, wall=WALL)
for n, (a, b) in FRAMES.items():
    ajarmap.recess(m, (a, 1152), (b, 1152), (0, 1), 0, n, 201)
m.thing(320, 640, 1, angle=90)

# --- the booth: frame 114, the glass, the target ------------------------------------------------------------------
m.sector(rect(BOOTH_IN[0], GLASS_Y, BOOTH_IN[1], 1152), ceil=128, light=200, wall=WALL)
ajarmap.recess(m, (F114[0], 1152), (F114[1], 1152), (0, 1), 0, 114, 201)
# the pane (as MAP26's night room's, ajarmap.way_home(grille="glass")): not blockeverything, so that sight passes
m.line((BOOTH_IN[0], GLASS_Y), (BOOTH_IN[1], GLASS_Y), mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True,
       blockhitscan=True, exact=True, midscale=(128 / (BOOTH_IN[1] - BOOTH_IN[0]), 1.0))
ajarmap.target(m, (F114[0] + F114[1]) / 2, GLASS_Y + 12, 1, noblast=True)
ajarmap.pair(m, TEAL, (576, 1100, 270, 114), (612, 800, 180))
ajarmap.pair(m, ORANGE, (28, 760, 0), (28, 840, 0))

# --- the arms, near the start ------------------------------------------------------------------------------------
m.thing(224, 560, 2001)                                  # a shotgun, and 8 shells (two boxes of 4)
m.thing(256, 560, 2008)
m.thing(288, 560, 2008)
m.thing(352, 560, 2003)                                  # a rocket launcher, and 5 rockets
for x in (384, 400, 416, 432, 448):
    m.thing(x, 536, 2010)
m.thing(208, 512, 2004)                                  # a plasma rifle, and one cell
m.thing(240, 512, 2047)
m.thing(320, 488, 2018)                                  # green armour, four medikits
for x in (288, 304, 336, 352):
    m.thing(x, 456, 2012)
for x, y in ((24, 1128), (504, 1128), (24, 280), (616, 280)):
    m.thing(x, y, 2028)                                  # lamps

# --- the two levers -------------------------------------------------------------------------------------------------
for x, tid, kind, tex, again in ((640, 6001, 1, "AJUTL1", False), (0, 6002, 2, "AJUTL2", True)):
    a, b = ((x, 704), (x, 576)) if x else ((x, 576), (x, 704))
    m.cut(a, b)
    m.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=again, mid=tex, exact=True)
    m.thing(320 + (x - 320) * 0.9, 640, LEVER_T, id=tid, args=(kind,))

# --- the cell and its steel door -------------------------------------------------------------------------------------
ajarmap.steel(m, (0, 832), (0, 896), (-1, 0), 0, 1)
m.sector(rect(-272, 768, -16, 960), ceil=128, light=176, wall=WALL)
ajarmap.door(m, RED, -240, 864, angle=0)
m.thing(-48, 928, 2028)

# --- the night room and its corridor ---------------------------------------------------------------------------------
ajarmap.way_home(m, -768, 416, RED)
m.sector(rect(-704, 320, 0, 416), ceil=128, light=176, wall=WALL)

# --- the company: the shutter, the apron, the dais ------------------------------------------------------------------
ajarmap.steel(m, (0, 256), (640, 256), (0, -1), 0, COMPANY_TAG)
m.sector(rect(0, 160, 640, 240), ceil=160, light=176, wall=WALL)                 # the apron
m.sector(rect(0, 0, 640, 160), floor=24, ceil=160, light=176, wall=WALL)         # the dais
m.line((0, 160), (640, 160), blockmonsters=True)
for x, y in ((240, 120), (320, 104), (400, 120)):
    m.thing(x, y, 3001, angle=90, skill=1)               # imps
for x in (224, 416):
    m.thing(x, 48, 9, angle=90, skill=1)                 # shotgun guys
m.thing(96, 72, 67, angle=90, skill=1)                   # a mancubus
m.thing(544, 80, 68, angle=90, skill=1)                  # an arachnotron
for x in (176, 464):
    m.thing(x, 200, 3002, angle=90, skill=1)             # demons
for x in (288, 352):
    m.thing(x, 200, 3006, angle=90, skill=1)             # lost souls

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
