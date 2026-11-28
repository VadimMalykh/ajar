"""The Doom piece lab (map PIECE, "Ajar: a piece of Doom"; PLAN.md, "The Doom piece lab"): MAP=PIECE ./run.sh

The level's own map, joined by tools/classic.py (entryway_room()) with a part of Doom II's Entryway read from the
player's doom2.wad at build time; the joined level is in build/ajar-classic.pk3 only, never in ajar.pk3. This map
alone is not a level: nothing of id's is in it, only the few points of Entryway it is drawn to (SEAM, TWIN, IMP:
classic.py checks them against the map it reads, as the checksum guards the indices).

It is MAP25's far end in small: a place built at two times (tools/ajarthen.py, Times: THEN is NOW + (0, 4096)).
  * The corridor (both times; Post Box NOW, Thaw THEN): a room x -224..32, y 192..576 on the start ledge's
    floor (56), and its throat, 64 wide, x -128..-64, up to y 704. NOW the throat's end is Entryway's line 1, the
    wall behind Doom II's start: one line, id's ledge in front, Ajar's throat behind (Piece.seam), so that a
    player walking north sees Entryway as Doom II begins. Frame 102/122 in the west wall, RED's far side
    201/221 in the south wall. The player starts here NOW, facing the doorway; the clocked door and RED lean by
    the south wall.
  * THEN, where id's room is NOW, Ajar's own anteroom (Thaw's hall look; the machine hall's anteroom to be): the
    throat comes out on a platform at 56, five steps go down to a hall at 8, and the hall has two columns where
    id's has its two. Its outline lies inside id's (so whatever dies THEN lies NOW on id's floor). Frame 121
    in its north wall is the twin of frame 101, which classic.py cuts into Entryway's wall (line 16) at the
    same spot; frame 103 (line 11) has none.
The checks are src/zscript/piece.zs (MAP=PIECE MODE=1..5 tools/smoke.sh).
"""
import ajarmap
import gfx_institute
from ajarmap import RED
from ajarthen import Times, THEN, LB, CO, FL, FC, KL, KC
from udmf import Map

# --- what of Entryway this map is drawn to (classic.py, entryway_room(), stops the build if it is not so) ------
SEAM = ((-128, 704), (-64, 704))            # Entryway's line 1 (the ledge's south wall, behind the start), as this map's edge runs
TWIN = {101: ((-320, 1280), (-256, 1280), (0, 1), 8)}     # frame 101 in Entryway's line 16: its mouth, out, the floor
IMP = (-352, 672)                           # where classic.py puts the closet's imp: Entryway's low passage (sector 9)
LEDGE = 56                                  # the start ledge's floor (Entryway's sector 7), and so the corridor's
HALL = 8                                    # the hall's (sector 0), and so the anteroom's THEN

m = Map()
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are
t = Times(m, at=(-96, 400))                 # the AjarThen thing, in the corridor NOW: THEN is past y 2448
t.used(101, "frame 101 (Entryway's line 16, classic.py)")
t.used(103, "frame 103 (Entryway's line 11, classic.py; no twin)")

# --- the corridor, at both times -------------------------------------------------------------------------------
CORR = dict(wall=CO, ftex=FC, ctex=KC, floor=LEDGE)
t.room((-224, 192, 32, 576), ceil=LEDGE + 136, now=dict(light=112), then=dict(light=208), **CORR)
(a, b) = SEAM
t.room((a[0], 576, b[0], a[1]), ceil=LEDGE + 104, now=dict(light=104), then=dict(light=200), **CORR)    # the throat
t.frame((-224, 352), (-224, 416), (-1, 0), 102, floor=LEDGE)
t.far((-128, 192), (-64, 192), (0, -1), RED, floor=LEDGE)

# --- THEN: Ajar's anteroom where Entryway's room is NOW -----------------------------------------------------------
ROOM = dict(wall=LB, ftex=FL, ctex=KL, ceil=256, only=THEN)
t.sector([(-128, 704), (-128, 768), (-192, 768), (-192, 832), (64, 832), (64, 768), (-64, 768), (-64, 704)],
         floor=LEDGE, **ROOM)                                               # the platform
for i in range(5):                                                          # five steps of 8 down to the hall
    t.room((-192, 832 + 24 * i, 64, 856 + 24 * i), floor=LEDGE - 8 * (i + 1), **ROOM)
t.sector([(-256, 832), (-320, 960), (192, 960), (128, 832), (64, 832), (64, 952), (-192, 952), (-192, 832)],
         floor=HALL, **ROOM)                                                # the hall: its south part, round the steps
for x1, x2 in ((-320, -256), (-192, 64), (128, 192)):                       # between and beside the two columns
    t.room((x1, 960, x2, 1024), floor=HALL, **ROOM)
t.room((-320, 1024, 192, 1280), floor=HALL, **ROOM)                         # its north part
m1, m2, out, floor = TWIN[101]
t.then.frame(m1, m2, out, 101, floor=floor)                                 # 121: frame 101's twin

# --- things ------------------------------------------------------------------------------------------------------
m.thing(-96, 260, 1, angle=90)                                              # the start: the corridor NOW, facing the doorway
t.clocked(-176, 232, 90)
ajarmap.door(m, RED, -16, 232, angle=90)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
