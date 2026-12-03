"""The after lab (map AFTER): MAP=AFTER ./run.sh

An engine and rules lab for MAP25's second half (PLAN.md, "MAP25: the second
half in after, as agreed" and "The after lab"), as LEAK was for its first: no
puzzle, no Doom piece. Three times: NOW, THEN (forty years earlier, 4096
north) and AFTER (forty years after NOW, 4096 south: tools/ajarthen.py,
Times(after=True)). NOW wears MAP11's look 3 (Post Box) and is cut into the
leak's regions (Doom's look taken, as LEAK's); THEN look 2 (Thaw); AFTER
Doom's textures (the IWAD's, by name), darker, no leak, and the horde.

NOW's coordinates (THEN y + 4096, AFTER y - 4096); a corridor 256 wide
(x -128..128) of three stretches, south to north:
  S3  y 0..512      F2 (a fire door, 128 wide) y 512..528
  S2  y 528..1040   F1 y 1040..1056; off its east wall F3 (x 128..144, y
                    720..848) into R (x 144..528, y 656..912)
  S1  y 1056..1568  RED's far side in its west wall (201 / 221 / 261)
  M   the machine room, x -384..384, y 1568..2080, open onto S1:
      - frame 101 in its north wall (x 192..256) at every time (121, 161);
      - the clock frame 105 in its west wall (y 1792..1856) NOW and THEN only
        (125): the clocked door hung there THEN is the flag; NOW a pocket 48
        deep in front of it whose three lines block monsters, hitscan,
        projectiles and sight (MAP34's clocked doorway's: nothing of AFTER's
        goes THEN through it);
      - the machine's second mouth in its north wall (x -32..32): NOW a Doom
        door with the red key's lock (y 2080..2096; from behind, no key; it
        stays open), a passage to y 2160 and the standing doorway's frame
        (153); AFTER the same passage without the door and the doorway's far
        end (253) at the same spot. THEN plain wall;
      - B, a small room off its east wall (x 400..640, y 1696..1952) behind F4
        (x 384..400, y 1760..1888), held open THEN ("The cables hold it
        open.", MAP25's D9); AFTER a frame (107, AFTER alone) in its east wall
        (y 1792..1856) with a cover in front of it (x 608..640), Doom's stone,
        F1's tag: its ceiling down on its floor while F1 is open THEN (the
        frame covered, as MAP25's brass frame), up while F1 is shut;
      - the machine's frame in its south wall (x -320..-256, its portal line
        at y 1552, MACH_MOUTH; PLAN.md "MAP25: the machine is the way AFTER,
        in one step", 2026-12-03): 108 NOW a plain frame, 128 THEN a machine's
        frame (Times.machine_frame: the clocked door's alone; hung there its
        other leaf is AFTER, in 168, the frame's far end, which takes nothing
        else), AFTER a pocket of three lines in front of 168 (MACH_POCKET).
F1 and F2 are worked THEN by USE and by a target each; F3 has a closer (MAP25's
D1: a Doom door THEN, never open for the leak); F4 is held. At the start F1,
F2 open, F3 shut, F4 open. Regions NOW: S1 1, S2 2, S3 3, R 4, M 5, B 6;
M and S1 (open onto it, no door between) are the sources. Every fire door
has a leaf AFTER (Times.fire_door), moved as NOW's by THEN's cause but
joining no regions: AFTER has no leak.
AFTER: twelve monsters in the three stretches, four each, facing south (the
horde of point 5). The player, the clocked door, RED, a shotgun and the red
key start NOW in M. The checks are src/zscript/aftertest.zs (MODE=1..12
tools/smoke.sh; MODE=12 the machine).
"""
import ajarmap
import ajarthen
from ajarmap import RED
from ajarthen import Times, NOW, THEN, AFTER, CO, LA, AR, FC, FA, FR, KC, KA, heights, leak, CLOCK_TRIM, CLOCK_ONLY
from udmf import Map

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are
t = Times(m, at=(0, 1000), old=True, after=True)    # the AjarThen thing, in S2 NOW; AFTER at NOW minus the offset

S1, S2, S3, R, M, B = range(1, 7)           # the regions (leak.zs)
F = {1: 11, 2: 12, 3: 13, 4: 14}            # the fire doors' causes (tids)
TAG = {1: 31, 2: 32, 3: 33, 4: 34}          # ... their leaves THEN (F1's tag moves the cover AFTER too)
HELD_T = 40                                 # F4's AjarLeakHeld
STANDING = 3                                # the standing doorway's number: frame 153 NOW, far end 253 AFTER
CLOCK = 105                                 # the flag: the clocked door in 125 THEN (its twin 105 NOW)
CEIL, OPEN = 160, 156

CORRIDOR = dict(wall=CO, ftex=FC, ctex=KC, ceil=CEIL)
ROOM = dict(wall=LA, ftex=FA, ctex=KA, ceil=CEIL)
MACHINE = dict(wall=AR, ftex=FR, ctex=KA, ceil=192)
# Doom's looks (the IWAD's textures by name: nothing of id's is in the repository): NOW taken, and AFTER as built
CORR_D = dict(wall="STARTAN3", ftex="FLOOR4_8", ctex="CEIL3_5")
ROOM_D = dict(wall="BROWN1", ftex="FLOOR5_1", ctex="CEIL5_1")
MACH_D = dict(wall="TEKGREN2", ftex="FLOOR7_1", ctex="CEIL3_5")
CORR_DOOM = t.look({CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"})
ROOM_DOOM = t.look({LA: "BROWN1", FA: "FLOOR5_1", KA: "CEIL5_1"})
MACH_DOOM = t.look({AR: "TEKGREN2", FR: "FLOOR7_1", KA: "CEIL3_5"})
LIGHT_DOOM = 176
AFTER_LIGHT = {"corridor": 128, "room": 112, "machine": 144}


def per(region, look, doom, kind, **k):
    """A sector's differences by time: NOW its region and its look taken, THEN plain, AFTER Doom's as built."""
    return dict(now=dict(light=104, raw=leak(region, look, LIGHT_DOOM)), then=dict(light=208),
                after=dict(doom, light=AFTER_LIGHT[kind], **k))


# --- the corridor ---------------------------------------------------------------------------------
YS = {S3: 0, S2: 528, S1: 1056}
for n, y in YS.items():
    t.room((-128, y, 128, y + 512), **CORRIDOR, **per(n, CORR_DOOM, CORR_D, "corridor"))
t.fire_door((-64, 512), (64, 512), (0, 1), F[2], TAG[2], high=OPEN, start=1, target=(116, 600), at=(-96, 470))
t.fire_door((-64, 1040), (64, 1040), (0, 1), F[1], TAG[1], high=OPEN, start=1, target=(116, 1500), at=(-96, 1000))

# R, off S2's east wall, behind F3 (a closer: MAP25's D1)
t.room((144, 656, 528, 912), **ROOM, **per(R, ROOM_DOOM, ROOM_D, "room"))
t.fire_door((128, 848), (128, 720), (1, 0), F[3], TAG[3], high=OPEN, closer=150, at=(96, 784))

# RED's far side in S1's west wall, at every time (201, 221, 261)
t.far((-128, 1312), (-128, 1248), (-1, 0), RED)

# --- M, the machine room --------------------------------------------------------------------------
POCKET = (-384, 1760, -336, 1888)           # NOW, in front of the clock frame
# the machine's frame (MODE=12; PLAN.md, "MAP25: the machine is the way AFTER, in one step"): in M's south wall, west
# of S1 (x -320..-256): THEN 128 (Times.machine_frame: the clocked door only, its other leaf AFTER), AFTER 168 (the
# leaf's), NOW 108 (a plain frame with no twin: it stays empty for the machine); AFTER a pocket in front of it whose
# three lines block monsters, hitscan, projectiles and sight (nothing of AFTER's goes THEN through it)
MACH = 108
MACH_MOUTH = ((-320, 1568), (-256, 1568))
MACH_POCKET = (-352, 1568, -224, 1616)      # AFTER


def machine(c):
    k = dict(MACHINE)
    if c.now:
        k.update(light=104, raw=leak(M, MACH_DOOM, LIGHT_DOOM))
    elif c.then:
        k.update(light=208)
    else:
        k.update(MACH_D, light=AFTER_LIGHT["machine"])
    if c.now:                               # round the pocket
        for box in ((-384, 1568, 384, 1760), (-384, 1888, 384, 2080), (-336, 1760, 384, 1888)):
            c.room(box, **k)
        c.room(POCKET, **k)
        for a, b in (((-384, 1760), (-336, 1760)), ((-336, 1760), (-336, 1888)), ((-336, 1888), (-384, 1888))):
            c.line(a, b, blockmonsters=True, blockhitscan=True, blockprojectiles=True, blocksight=True)
    elif c.after:                           # round the machine's pocket
        px0, py0, px1, py1 = MACH_POCKET
        for box in ((-384, py1, 384, 2080), (-384, py0, px0, py1), (px1, py0, 384, py1), MACH_POCKET):
            c.room(box, **k)
        for a, b in (((px0, py0), (px0, py1)), ((px0, py1), (px1, py1)), ((px1, py1), (px1, py0))):
            c.line(a, b, blockmonsters=True, blockhitscan=True, blockprojectiles=True, blocksight=True)
    else:
        c.room((-384, 1568, 384, 2080), **k)


t.both(machine)
t.machine_frame(*MACH_MOUTH, (0, -1), MACH, now=True)                             # 108 NOW, 128 THEN, 168 AFTER
t.frame((192, 2080), (256, 2080), (0, 1), 101)                                     # 101, 121, 161
for c in (t.now, t.then):                                                          # the clock frame: 105 NOW, 125 THEN
    c.frame((-384, 1856), (-384, 1792), (-1, 0), CLOCK, only=CLOCK_ONLY, trim=CLOCK_TRIM)

# the machine's second mouth: NOW the Doom door, the passage, the doorway's frame; AFTER the passage, its far end
LEAF = (-32, 2080, 32, 2096)
t.now.room(LEAF, wall="DOOR3", ftex="FLAT20", ctex="FLAT20", ceil=0, light=160)
leaf = len(m.sectors) - 1
t.now.line((-32, 2080), (32, 2080), special=13, args=(0, 24, 0, 129), playeruse=True, repeatspecial=True, exact=True,
           back=leaf)                                                               # the red key's lock; it stays open
t.now.line((-32, 2096), (32, 2096), special=11, args=(0, 24), playeruse=True, repeatspecial=True, exact=True,
           back=leaf)                                                               # from behind: no key, stays open
for x in (-32, 32):
    t.now.line((x, 2080), (x, 2096), mid="DOORRED", dontpegbottom=True)
PASSAGE = dict(wall=AR, ftex=FR, ctex=KA, ceil=128)
t.now.room((-32, 2096, 32, 2160), **PASSAGE, light=104, raw=leak(M, MACH_DOOM, LIGHT_DOOM))
t.after.room((-32, 2080, 32, 2160), **dict(PASSAGE, **MACH_D), light=AFTER_LIGHT["machine"])
t.standing(STANDING, (-32, 2160), (32, 2160), (0, 1), CLOCK + ajarthen.THEN_ID, (0, 1980))

# B, off M's east wall, behind F4 (held open THEN: MAP25's D9); AFTER the frame 107 and the cover (F1's tag)
COVER = (608, 1792, 640, 1856)
t.room((400, 1696, 608, 1952), **ROOM, **per(B, ROOM_DOOM, ROOM_D, "room"))
t.room((608, 1696, 640, 1792), **ROOM, **per(B, ROOM_DOOM, ROOM_D, "room"))
t.room((608, 1856, 640, 1952), **ROOM, **per(B, ROOM_DOOM, ROOM_D, "room"))
t.room(COVER, **ROOM, **per(B, ROOM_DOOM, ROOM_D, "room"), only=(NOW, THEN))
t.after.room(COVER, **dict(ROOM, **dict(ROOM_D, wall="ROCK3")), light=AFTER_LIGHT["room"], id=TAG[1],
             raw=heights(ceils=(CEIL, 0)))      # (built at setting 0, F1 shut: clear; open, its ceiling down on its floor, as MAP25's)
t.fire_door((384, 1888), (384, 1760), (1, 0), F[4], TAG[4], high=OPEN, held=(HELD_T, ajarthen.HELD_CABLES),
            at=(352, 1824))
t.frame((640, 1856), (640, 1792), (1, 0), 107, only=AFTER)

# --- things ---------------------------------------------------------------------------------------
m.thing(0, 1700, 1, angle=90)
t.clocked(-200, 1650, 90)
ajarmap.door(m, RED, 200, 1650, angle=90)
for x, kind in ((-96, 2001), (-64, 2008), (96, 2008)):                             # a shotgun, shells
    t.now.thing(x, 1600, kind)
t.now.thing(300, 2000, 38)                                                         # the red skull key (129: either red)
# AFTER: the horde, four in each stretch, facing south (away from M: what wakes them is heard, not seen)
HORDE = {S1: ((-64, 1200, 3001), (64, 1200, 3004), (-64, 1400, 3004), (64, 1400, 3001)),
         S2: ((-64, 680, 3001), (64, 680, 3002), (-64, 900, 3004), (64, 900, 3001)),
         S3: ((-64, 150, 3002), (64, 150, 3001), (-64, 350, 3001), (64, 350, 3002))}
for spots in HORDE.values():
    for x, y, kind in spots:
        t.after.thing(x, y, kind, angle=270)

# --- the regions, and limbo -----------------------------------------------------------------------
for n, (x, y) in {S1: (0, 1312), S2: (0, 784), S3: (0, 256), R: (336, 784), M: (0, 1824), B: (504, 1824)}.items():
    t.region(n, x, y, source=n in (M, S1))       # S1 opens onto M without a door: a source as M
t.limbo((1024, 0, 1536, 512), **dict(CORRIDOR, ceil=128))

# --- the times' ids: frames 101 / 121 / 161, 105 / 125, 107 (AFTER alone); RED's far side 201 / 221 / 261; the
# standing doorway 153 / 253. AFTER's step is 3 x THEN_ID (60): MAP25's AFTER frames 101, 102, 104 would be 161, 162,
# 164 and its far sides 261..263, none of which MAP25 uses today (PLAN.md, "The after lab (built 2026-12-02)")
problems = ajarthen.check_ids(m)
assert not problems, problems

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
