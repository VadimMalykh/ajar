"""The leak lab (map LEAK): MAP=LEAK ./run.sh

An engine and rules lab for MAP25 (PLAN.md, "MAP25: the leak follows open
doors" and "The leak lab"), as THEN was for MAP21: no puzzle, no Doom piece.
NOW and THEN (forty years earlier, 4096 north: tools/ajarthen.py,
Times(old=True)); NOW is cut into regions (src/zscript/leak.zs). A region is
taken NOW (Doom's look, its tenants, its items, its Doom geometry) while a
chain of edges open THEN joins it to a source: a fire door left open THEN, or
a colour door left hanging THEN (an old door NOW). Untaken it is Post Box
(MAP11's look 3) as built.

One straight corridor, west to east, 256 wide: five stretches of 512 (S1 to
S5, x 0, 528, 1056, 1584, 2112), a fire door 128 wide between each two
(F1 .. F4) and one (F5) into the source room beyond the last (x 2640..3152,
always Doom's). From the west end the whole length is in one view.
  S1: the start (the clocked door, RED and a shotgun lean there NOW). Frame
      101 / 121 in its north wall; across from it, THEN, F1's target on the
      south wall. NOW, taken only: a Doom door in the south wall (its alcove
      plain wall while untaken), locked by a red key, onto a closet with a
      rocket launcher.
  S2: the sealed room off its south wall (x 656..912): THEN an opening from
      S2, NOW walled up; frame 103 / 123 in its own south wall. RED's far side
      (201 / 221) is in S5's south wall: RED left hanging THEN in 123 is old
      RED NOW in 103, onto S5.
  S3, S4: a side room off the north wall of each (R3, R4), behind its own fire
      door (F6, F7). R3 holds the red skull key. S4 has a pit of nukage in the
      middle of the corridor while taken (a plain floor untaken).
  S5: next to the source; RED's far side.
Each fire door THEN is a long cause (shut, open), worked by USE at the door and
by a target on the wall (F1's across from frame 101). At the start F1 is shut,
F2 to F7 open: S1 is Post Box, the rest Doom's. Tenants: Doom's commonest, a
few in each stretch, more towards the source; and one stranger in the source room,
no region's tenant. The checks are src/zscript/leaktest.zs (MODE=1..9
tools/smoke.sh).
"""
import ajarmap
import ajarthen
from ajarmap import RED
from ajarthen import Times, THEN, CO, LA, FC, FA, KC, KA, heights, leak, DOOMS
from udmf import Map

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are
t = Times(m, at=(64, -64), old=True)        # the AjarThen thing, in S1 NOW; a door left hanging is an old door later

S1, S2, S3, S4, S5, R3, R4, SEALED, SOURCE = range(1, 10)      # the regions (leak.zs: a bit each)
W, CEIL, OPEN = 512, 160, 156               # a stretch's length, the corridor's ceiling, a fire door open
X = [528 * k for k in range(5)]             # the stretches' west ends
SRC = (2640, -256, 3152, 256)               # the source room
F = {k: 10 + k for k in range(1, 8)}        # the fire doors' causes (tids): F1..F5 along the corridor, F6 R3's, F7 R4's
TAG = {k: 30 + k for k in range(1, 8)}      # ... their leaves THEN
START = {k: 0 if k == 1 else 1 for k in F}  # F1 shut THEN at the start, the rest open
ALCOVE, PIT = 41, 44                        # S1's and S4's sectors that stand differently taken (region causes' tags)

CORRIDOR = dict(wall=CO, ftex=FC, ctex=KC, ceil=CEIL)
ROOM = dict(wall=LA, ftex=FA, ctex=KA, ceil=CEIL)
NOW_LIGHT, THEN_LIGHT = dict(light=104), dict(light=208)
# Doom's looks, taken (the IWAD's textures by name: nothing of id's is in the repository)
CORR_DOOM = t.look({CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"})
ROOM_DOOM = t.look({LA: "BROWN1", FA: "FLOOR5_1", KA: "CEIL5_1"})
SEALED_DOOM = t.look({LA: "GRAY1", FA: "FLOOR0_1", KA: "CEIL3_3"})
ALCOVE_DOOM = t.look({CO: "STARTAN3", "AJTRIM": "DOORRED", FC: "FLOOR4_8", KC: "CEIL3_5"})
LEAF_DOOM = t.look({CO: "DOOR3", "AJTRIM": "DOORRED", "AJTRIMF": "FLAT20"})
PIT_DOOM = t.look({FC: "NUKAGE1", CO: "STARTAN3"})
LIGHT = {"corridor": 176, "room": 160, "sealed": 144}
PRECACHE = ("STARTAN3", "FLOOR4_8", "CEIL3_5", "BROWN1", "FLOOR5_1", "CEIL5_1", "GRAY1", "FLOOR0_1", "CEIL3_3",
            "DOOR3", "DOORRED", "FLAT20", "NUKAGE1", "NUKAGE2", "NUKAGE3")     # (src/mapinfo.txt: PrecacheTextures)


def now(region, look, light, base=None, **k):
    """The per-copy differences of a region's sector: NOW its region, its look and light taken (`base`: its
    light untaken, if not the time's), THEN plain."""
    return dict(now=dict(base or {}, raw=leak(region, look, light, **k)))


def tagged(region, build):
    """Runs build() and puts the sectors it made NOW (a frame's or a far side's recess and stub) in `region`."""
    first = len(m.sectors)
    build()
    for s, poly in zip(m.sectors[first:], m.polys[first:]):
        if all(p[1] < 2048 for p in poly):
            s["raw"]["user_leak"] = region


# --- the corridor ---------------------------------------------------------------------------------
for k in range(1, 6):
    x = X[k - 1]
    if k == 4:                                                             # S4: round the pit
        for box in ((x, -128, x + W, -64), (x, 64, x + W, 128), (x, -64, x + 128, 64), (x + 384, -64, x + W, 64)):
            t.room(box, **CORRIDOR, **now(S4, CORR_DOOM, LIGHT["corridor"], NOW_LIGHT), then=THEN_LIGHT)
        t.room((x + 128, -64, x + 384, 64), **CORRIDOR, then=THEN_LIGHT,
               now=dict(NOW_LIGHT, id=PIT, raw=dict(leak(S4, PIT_DOOM, LIGHT["corridor"], damage=5), **heights(floors=(0, -16)))))
    else:
        t.room((x, -128, x + W, 128), **CORRIDOR, **now(k, CORR_DOOM, LIGHT["corridor"], NOW_LIGHT), then=THEN_LIGHT)
    # the fire door east of it: F1..F4 into the next stretch, F5 into the source room
    t.fire_door((x + W, -64), (x + W, 64), (1, 0), F[k], TAG[k], high=OPEN, start=START[k],
                target=(288, -116) if k == 1 else (x + 464, 116), at=(x + 464, -96))
    m.line((x + W, 64), (x + W, 128), id=300 + k)                          # named walls: west of the door ...
    m.line((x + W + 16, 64), (x + W + 16, 128), id=310 + k)                # ... and east of it
t.room(SRC, wall=LA, ftex=FA, ctex=KA, ceil=192,
       now=dict(wall="TEKGREN2", ftex="FLOOR7_1", ctex="CEIL3_5", light=192, raw=leak(SOURCE)))     # always Doom's
m.cut((SRC[0], 128))

# --- S1: the start, frame 101, the Doom door ----------------------------------------------------
tagged(S1, lambda: t.frame((256, 128), (320, 128), (0, 1), 101))
t.now.room((256, -160, 320, -128), **dict(CORRIDOR, ceil=0, **NOW_LIGHT), id=ALCOVE,
           raw=dict(leak(S1, ALCOVE_DOOM, 160), **heights(ceils=(0, 72), hold=True)))      # plain wall untaken
for x in (256, 320):
    t.now.line((x, -160), (x, -128), mid="AJTRIM", dontpegbottom=True)
leaf = t.now.room((256, -176, 320, -160), wall=CO, ftex="AJTRIMF", ctex="AJTRIMF", ceil=0, light=160,
                  raw=leak(S1, LEAF_DOOM, doom=True))
t.now.line((256, -160), (320, -160), special=13, args=(0, 24, 150, 129), playeruse=True, repeatspecial=True,
           exact=True, back=leaf)                                          # a red key's lock (Doom's 129: either)
t.now.line((256, -176), (320, -176), special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True,
           exact=True, back=leaf)                                          # from inside, no key
for x in (256, 320):
    t.now.line((x, -176), (x, -160), mid="AJTRIM", dontpegbottom=True)
t.now.room((224, -304, 352, -176), **dict(CORRIDOR, ceil=72), raw=leak(S1, CORR_DOOM, 160))     # the closet
t.now.thing(288, -248, 2003, id=DOOMS)                                     # a rocket launcher in it
m.thing(64, 0, 1)
t.clocked(64, 104, 270)
ajarmap.door(m, RED, 144, 104, angle=270)
for x, kind in ((96, 2001), (128, 2008)):                                  # a shotgun and shells (not Doom's)
    m.thing(x, -96, kind)
t.now.thing(400, 64, 3004, angle=180, id=DOOMS, skill=1)                    # S1's tenant: a zombieman

# --- S2: the sealed room --------------------------------------------------------------------------
t.room((656, -528, 912, -144), **dict(ROOM, ceil=128), **now(SEALED, SEALED_DOOM, LIGHT["sealed"]))
t.room((720, -144, 848, -128), **dict(ROOM, ceil=128), only=THEN)          # THEN its way in; NOW walled up
tagged(SEALED, lambda: t.frame((752, -528), (816, -528), (0, -1), 103))
t.now.thing(784, -336, 3001, angle=90, id=DOOMS, skill=1)                  # its tenant: an imp
t.now.thing(700, 64, 3004, angle=180, id=DOOMS, skill=1)                   # S2's: a zombieman, a demon
t.now.thing(900, -40, 3002, angle=180, id=DOOMS, skill=1)
t.now.thing(640, -64, 2007, id=DOOMS)                                      # a clip

# --- S3, S4: the side rooms -----------------------------------------------------------------------
for k, region, room in ((3, R3, (1184, 144, 1440, 528)), (4, R4, (1712, 144, 1968, 528))):
    x0 = room[0]
    t.room(room, **ROOM, **now(region, ROOM_DOOM, LIGHT["room"]))
    door = 6 if region == R3 else 7
    t.fire_door((x0 + 192, 128), (x0 + 64, 128), (0, 1), F[door], TAG[door], high=OPEN, start=START[door],
                target=(x0 + 32, 116), at=(x0 + 128, 96))
    m.line((x0 + 192, 128), (X[k - 1] + W, 128), id=310 + door)            # named walls: the stretch's beside the door
    m.line((x0 + 192, 144), (x0 + 256, 144), id=320 + door)                # ... and the room's
t.now.thing(1312, 400, 3001, angle=270, id=DOOMS, skill=1)                 # R3: an imp and the red skull key
t.now.thing(1248, 300, 38, id=DOOMS)
t.now.thing(1840, 300, 3004, angle=270, id=DOOMS, skill=1)                 # R4: two zombiemen
t.now.thing(1840, 440, 3004, angle=270, id=DOOMS, skill=1)
t.now.thing(1200, 64, 3001, angle=180, id=DOOMS, skill=1)                  # S3: two imps, a stimpack
t.now.thing(1400, -64, 3001, angle=180, id=DOOMS, skill=1)
t.now.thing(1300, 0, 2011, id=DOOMS)
for x, y, kind in ((1640, 96, 9), (2040, -96, 3001), (1640, -96, 3002)):   # S4: a sergeant, an imp, a demon
    t.now.thing(x, y, kind, angle=180, id=DOOMS, skill=1)

# --- S5: RED's far side, more tenants -------------------------------------------------------------
tagged(S5, lambda: t.far((2336, -128), (2400, -128), (0, -1), RED))       # 201 NOW, 221 THEN
for x, y, kind in ((2200, 64, 3001), (2200, -64, 3001), (2500, 0, 3002), (2400, 96, 9)):
    t.now.thing(x, y, kind, angle=180, id=DOOMS, skill=1)
t.now.thing(2300, 0, 2012, id=DOOMS)                                       # a medikit

# --- the source room: always Doom's ---------------------------------------------------------------
for x, y, kind in ((2800, 160, 3001), (2800, -160, 3001), (3000, 160, 3002), (3000, -160, 3002), (3080, 0, 9),
                   (2900, 0, 3001)):
    t.now.thing(x, y, kind, angle=180, id=DOOMS, skill=1)
# a stranger: a monster NOW that is no region's tenant (no tid DOOMS; as MAP25's Entryway's in the classic join). The
# leak knows its start spot all the same, and sends it home there as a tenant (leaktest.zs MODE=9; PLAN.md, "MAP25: a
# door shut THEN keeps Doom out NOW")
t.now.thing(3100, -200, 3004, angle=180, skill=1)

# --- the regions, and limbo -----------------------------------------------------------------------
for n, (x, y) in {S1: (160, 0), S2: (784, 0), S3: (1312, -96), S4: (1840, -96), S5: (2368, 0),
                  R3: (1312, 200), R4: (1840, 200), SEALED: (720, -400), SOURCE: (2896, -96)}.items():
    t.region(n, x, y, source=n == SOURCE, tag={S1: ALCOVE, S4: PIT}.get(n, 0))
t.limbo((-1024, -1024, -512, -512), **dict(CORRIDOR, ceil=128))

# --- the times' ids (frames 101, 103 and their twins 121, 123; RED's far side 201, 221) ------------
problems = ajarthen.check_ids(m)
assert not problems, problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
