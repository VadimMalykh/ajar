"""The joints' lab (MAP29's fourth version, stage 1; not in the package): map LAB29, built by tools/m29v4/lab.sh into the
task's scratch folder, played with src/zscript's handlers and this folder's lab_joints.zs.

MAP29 has MAP30's X1 on its own ground and X2, X3 and the chain X3 -> X2 as one body (tools/backrooms.py) in the void
south-east of the market, shifted by BODY_OFF; three fixed doorways join the body to the real ground (backrooms.joint):
  4  X2's way out at the exchange's front (x 2400, y -1008..-944): the real piece a corridor 12 deep into the front (the
     front is solid to the call office's wall at x 2444), its doorway line at x 2412, its stub to 2444;
  5  X3's way out at the houses' front under the roof (floor 320, the parapet x 2400..2416 at 344): the real piece a
     corridor 16 deep under the parapet (floor 144; over it a slab 240..352, the parapet's coping over the doorway, 8
     higher than the parapet: one cannot step onto it from the roof (32), so the doorway line, a portal, needs no
     blocking flag), its doorway line at x 2416 (the parapet's back), its stub 2416..2448 under the roof (a slab 240..320
     whose top is the roof, walked over). The corridor's own ceiling is sky at 360: a line portal is drawn over its
     front sector's whole height, and from the pavement nothing over the coping reaches x 2416 under ~365;
  6  the chain X2 -> X1: the real piece the chain's north end (x 2656..2720, y -368..-256, floor 96), its doorway line at
     y -368, its stub to -448 (MAP04's balcony ends at -448).
Here they stand as in MAP29: the street (pavement 8, sky 512) with the exchange's front and the houses' front and roof,
X1 on the night room's ground with the hall, the market hall's east wall with frame c (107) and PINK hung in it
ten years old (ajarmap.door(old=10)), its far side 206 in X3.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ajarmap                  # noqa: E402
import backrooms as XR          # noqa: E402
from udmf import Map, rect      # noqa: E402

BODY_OFF = (1536, -2816)
m = Map()
LT = 160
SKY = dict(ceil=512, ctex="F_SKY1")
EXCH = "AJ9Y1"
FRONT = "AJ4Y1W"
SLATES = dict(ftex="AJ4M1", wall="AJ4G1", side="AJ4L1")
WAY_LIGHT = 186
ROOM_LIGHT = 176
CONTROL = (1000, -3000)
T_COPING, T_ROOF = 2990, 2991       # the 3D floors' tags (MAP29: free tags, reading.md)


def control(k, tag, bottom, top, ftex, ctex, side):
    c = (CONTROL[0] + 96 * k, CONTROL[1], CONTROL[0] + 96 * k + 64, CONTROL[1] + 64)
    m.sector(rect(*c), floor=bottom, ceil=top, light=LT, wall=side, ftex=ftex, ctex=ctex)
    m.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 1, 255), dontdraw=True, mid=side)


# the street
m.sector(rect(2048, -1760, 2400, -256), floor=8, light=LT, wall=EXCH, ftex="AJ4F1", **SKY)
m.thing(2200, -1200, 1, angle=0)

# X2's way out (joint 4): the real corridor x 2400..2412, its stub to 2444 (the call office's wall)
m.sector(rect(2400, -1008, 2412, -944), floor=96, ceil=192, light=WAY_LIGHT, **XR.WAY)
m.line((2400, -1008), (2400, -944), upper=EXCH, lower=EXCH, dontpegtop=True, dontpegbottom=True)

# the houses' front and roof; X3's way out (joint 5) under the parapet
m.sector(rect(2400, -1744, 2416, -1648), floor=344, light=LT + 6, **SKY, **dict(SLATES, ftex="AJTRIMF"))
m.sector(rect(2400, -1584, 2416, -1472), floor=344, light=LT + 6, **SKY, **dict(SLATES, ftex="AJTRIMF"))
for r in ((2416, -1744, 2800, -1648), (2448, -1648, 2800, -1584), (2416, -1584, 2800, -1472)):
    m.sector(rect(*r), floor=320, light=LT + 6, **SKY, **SLATES)
m.line((2416, -1744), (2416, -1648), blocking=True)
m.line((2416, -1584), (2416, -1472), blocking=True)
m.sector(rect(2400, -1648, 2416, -1584), floor=144, ceil=360, light=WAY_LIGHT, id=T_COPING, **dict(XR.WAY, ctex="F_SKY1"))
for y1, y2 in ((-1744, -1648), (-1648, -1584), (-1584, -1472)):
    m.line((2400, y1), (2400, y2), lower=FRONT, dontpegbottom=True)
control(0, T_COPING, 240, 352, XR.WAY["ctex"], "AJTRIMF", FRONT)
control(1, T_ROOF, 240, 320, XR.WAY["ctex"], SLATES["ftex"], FRONT)
# a way up to the roof for the lab: none (the checks pose him on it)

# X1, its hall and its way out; the chain's real end (joint 6)
R = XR.Shifted(m, 0, 0)          # the real ground, as a drawer
XR.cells(R, XR.X1, light=ROOM_LIGHT)
XR.way(R, XR.X1_OUT, XR.X1, light=WAY_LIGHT)
m.sector(rect(*XR.HALL), floor=0, ceil=128, light=LT + 10, wall=XR.NIGHT["wall"], ftex=XR.NIGHT["ftex"],
         ctex=XR.NIGHT["ctex"])
m.line((2400, -368), (2400, -272), upper=FRONT, dontpegtop=True)
XR.way(R, (2656, -368, 2720, -256), XR.X2, light=WAY_LIGHT)

# the market hall's east part, frame c with PINK hung in it, ten years old
m.sector(rect(2960, -3520, 3216, -3296), floor=8, ceil=264, light=120, wall="AJ29MW", ftex="AJTRIMF", ctex="AJTRIMF")
m.sector([(3216, -3456), (3216, -3392), (3220, -3392), (3220, -3456)], floor=8, ceil=8 + ajarmap.DOOR_H, light=104,
         wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
m.cut((3216, -3456), (3216, -3392))
m.line((3216, -3456), (3216, -3392), upper="AJ29MW", dontpegtop=True)
ajarmap.recess(m, (3220, -3456), (3220, -3392), (1, 0), 8, 107, 206)
ajarmap.door(m, ajarmap.PINK, 3184, -3424, frame=107, old=int(os.environ.get("LAB_PINK_OLD", "10")))

# the body: X2, X3, the chain X3 -> X2, their ways out and the chain X2 -> X1 to the joints
B = XR.Shifted(m, *BODY_OFF)
for x in (XR.X2, XR.X3):
    XR.cells(B, x, light=ROOM_LIGHT)
B.room((2412, -1008, 2528, -944), floor=96, ceil=192, light=WAY_LIGHT, **XR.WAY)
B.room((2416, -1648, 2592, -1584), floor=144, ceil=240, light=WAY_LIGHT, **XR.WAY)
B.room(XR.CHAIN[XR.X3], floor=144, ceil=240, light=WAY_LIGHT, **XR.WAY)
B.room((2656, -752, 2720, -368), floor=96, ceil=192, light=WAY_LIGHT, **XR.WAY)
far, home, out = XR.ends(XR.X3)
ajarmap.recess(m, B.P(far[0]), B.P(far[1]), out, 144, 206, 107, far_colour=ajarmap.PINK)

XR.joint(m, 4, (B.P((2412, -1008)), B.P((2412, -944))), (-1, 0), ((2412, -1008), (2412, -944)), (1, 0),
         floor=96, stub_a=80, stub_b=32)
XR.joint(m, 5, (B.P((2416, -1648)), B.P((2416, -1584))), (-1, 0), ((2416, -1648), (2416, -1584)), (1, 0),
         floor=144, stub_a=80, stub_b=32, b_sector=dict(ceil=512, ctex="F_SKY1", id=T_ROOF))
XR.joint(m, 6, (B.P((2656, -368)), B.P((2720, -368))), (0, 1), ((2656, -368), (2720, -368)), (0, -1),
         floor=96, stub_a=80, stub_b=80)

if __name__ == "__main__":
    open(sys.argv[1], "wb").write(m.wad("LAB29"))
