"""The jigsaw wall lab (map JIGSAW): MAP=JIGSAW ./run.sh

An engine lab for the jigsaw wall (PLAN.md, "Effects (what doors that see
their own room can show)", and "The jigsaw wall lab"): six far sides side
by side in one place, six frames in a row elsewhere. In order the six
openings are one wide window; out of order a scrambled picture; the order
is a lock. And the question the idea left open: whether something wider
than one door passes two neighbouring openings.

The six colour doors and ordinary frames, 64 wide; the openings are 128
high (as MAP26's), not 96, so that a cyberdemon (110 high) and a spider
mastermind (100) fit through at all, and their stubs 160 deep, not 48, so
that a spider (radius 128) can cross a line at all (ajarmap.recess, `stub`).

  the hall  x 0..768, y 0..512, ceiling 192; the player starts at (384,
            128) facing north. In its north wall (y 512) the row of six
            frames 101..106, FLUSH: jamb to jamb, x 192..576, frame k at
            x 128 + 64k .. 192 + 64k. Their recesses (y 512..528) and stubs
            (y 528..688) touch, so the row is one opening 384 wide and 16
            deep with six portal lines in its back (y 528). The six doors
            lean along the south wall. In the south wall, x 352..416, a
            steel shutter (tag 960) before a closet: the lock (J5,
            src/zscript/jigsaw.zs) opens it while the six hang in order.
  the yard  x -832..1600, y 1536..2944, under the sky, joined to the hall by
            the doors only. In its south wall (y 1536) the six far sides,
            flush as the frames, in the order 1 to 6 west to east: RED,
            BLUE, GREEN, YELLOW, VIOLET, PINK, far side k at the same x as
            frame k. So door k hung in frame k carries (x, y) to (x, y +
            992), the same for all six: in order the row is one window.
            What shows the order: a black and yellow stripe 96 wide across
            the floor at a slant (16 degrees, west low to east high, about
            y 1900..2100 where the window looks); a row of 22 pillars at y
            2400..2464, x -320..1088, each 32 wide, 10 higher than the one
            west of it (16 to 226); the far wall (y 2944) with one picture
            1536 wide (x -384..1152): the figures 1 to 6, each in its
            door's colour, and a black stripe from its bottom left corner
            to its top right one (tools/gfx_jigsaw.py). The floor has a
            grid every 16. A mancubus, a cyberdemon and a spider mastermind
            stand in the yard for play by hand (deaf; the tests make their
            own).
The checks are in src/zscript/jigsawtest.zs (MODE=1..6 tools/smoke.sh).
"""
import ajarmap
from ajarmap import RED, BLUE, GREEN, YELLOW, VIOLET, PINK, far_id
from udmf import Map, rect

m = Map()

ORDER = (RED, BLUE, GREEN, YELLOW, VIOLET, PINK)   # far side k (1..6, west to east) is ORDER[k - 1]'s
ROW_X = 192         # the row's west end, in the hall and in the yard
PITCH = 64          # frame k's opening: ROW_X + PITCH (k - 1) .. + 64; flush, no pier between
HIGH = 128          # the openings' height (DOOR_H is 96)
STUB = 160          # the stubs' depth (ajarmap.STUB is 48): more than a spider's radius and step
FRAME = 100         # frame k's line id: FRAME + k
SHUT_TAG = 960      # the lock's steel shutter (jigsaw.zs, JigsawLock)
HALL = (0, 0, 768, 512)
YARD = (-832, 1536, 1600, 2944)
DY = 992            # the yard less the hall, in order: frame line y 528, far side line y 1520

# --- the hall -------------------------------------------------------------------
m.sector(rect(*HALL), ceil=192, light=192)
for k in range(1, 7):
    x = ROW_X + PITCH * (k - 1)
    ajarmap.recess(m, (x, HALL[3]), (x + 64, HALL[3]), (0, 1), 0, FRAME + k, far_id(ORDER[k - 1]),
                   height=HIGH, stub=STUB, fit=True)
# the lock's shutter and the closet behind it
m.sector(rect(320, -160, 448, -16), ceil=128, light=160)
ajarmap.steel(m, (416, 0), (352, 0), (0, -1), 0, SHUT_TAG)
m.thing(384, -96, 2028)
m.thing(384, 128, 1, angle=90)
for k, x in zip(range(1, 7), (64, 160, 256, 512, 608, 704)):
    ajarmap.door(m, ORDER[k - 1], x, 40, angle=90)
m.thing(64, 256, 2003)                       # a rocket launcher and rockets, for play by hand
m.thing(704, 256, 2046)
m.thing(704, 320, 2046)

# --- the yard ---------------------------------------------------------------------
X1, Y1, X2, Y2 = YARD
SKY = dict(ctex="F_SKY1", ceil=256, light=255)
FLOOR = dict(wall="STONE2", ftex="AJJIGF", **SKY)
# A: the south part, cut by the stripe (its edges from (X1, 1600) and (X1, 1696) to (X2, 2304) and (X2, 2400))
m.sector([(X1, Y1), (X1, 1600), (X2, 2304), (X2, Y1)], **FLOOR)
m.sector([(X1, 1600), (X1, 1696), (X2, 2400), (X2, 2304)], **dict(FLOOR, ftex="AJJIGB"))
m.sector([(X1, 1696), (X1, 2400), (X2, 2400)], **FLOOR)
# B: the row of pillars, y 2400..2464
m.sector(rect(X1, 2400, -320, 2464), **FLOOR)
for i in range(22):
    x = -320 + 64 * i
    m.sector(rect(x, 2400, x + 32, 2464), floor=16 + 10 * i, wall="MARBLE1", ftex="FLAT1", ctex="F_SKY1", ceil=256,
             light=255, color=0xFFF0D0)
    m.sector(rect(x + 32, 2400, x + 64, 2464), **FLOOR)
m.sector(rect(1088, 2400, X2, 2464), **FLOOR)
# C: the north part, and the far wall's picture
m.sector(rect(X1, 2464, X2, Y2), **FLOOR)
m.cut((-384, Y2), (1152, Y2))
m.line((-384, Y2), (1152, Y2), mid="AJJIGW")
for k in range(1, 7):
    x = ROW_X + PITCH * (k - 1)
    ajarmap.recess(m, (x, Y1), (x + 64, Y1), (0, -1), 0, far_id(ORDER[k - 1]), FRAME + k, far_colour=ORDER[k - 1],
                   height=HIGH, stub=STUB, fit=True)
# for play by hand (the tests clear these and make their own): deaf, facing the far sides
m.thing(-160, 1760, 67, angle=270, ambush=True)
m.thing(960, 1760, 16, angle=270, ambush=True)
m.thing(384, 2250, 7, angle=270, ambush=True)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
