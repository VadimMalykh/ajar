"""Act 1, level 5: "Lost Property" (MAP05).

A railway terminus. There is no way out to find: you build it. Off platform
2 is the night room every level has ended in, but its two ends are not
joined. VIOLET's far side is in one of them and an empty frame in the
other. Hang VIOLET in that frame and the room opens onto itself.

The catch: VIOLET, hung anywhere, takes you to the night room, and then it
is behind you, not in your hands. It has to be carried there, and the only
way to platform 2 with a door is over the bridge (RED) and down. The
night room's own door is bolted on the inside, so the first visit is by
VIOLET, or by luck.

What is new:

- Building the way out (ajarmap.way_home).
- Stray doors (ajarmap.stray): one by the start, two in the lost property
  office, one in the loft. Each opens once, for five seconds, onto one of
  six places: the night room, the gallery, the lamp room, the parcels
  office, the engine shed, the kiosk.
- A turnstile is a squeeze: platform 2 is two steps from the concourse, for
  anyone with empty hands. BLUE leans just beyond it.

Places. The concourse (start), platform 1 and the tracks are one place to
walk about in. Off platform 1: the waiting room (RED), the lost property
office (keys 1 and 2; key 3), behind it the lockers (a squeeze; PINK) and
the lamp room. A train stands at platform 2; you can run along its roof
from the bridge. The bridge (RED's far side) crosses the east end, with
gaps in its rail over platform 1, the train, platform 2 and the yard, and
the signal box (key 1, GREEN, a lever) off it. The gallery (GREEN's far
side; key 2) looks down into the concourse. Off platform 2: the parcels
office (BLUE's far side; key 4), bolted inside, and the night room. North
of everything the goods yard, the engine shed, the loft over it (YELLOW's
far side) and the station master's office (keys 3 and 4): VIOLET.

Secrets: PINK's store (PINK hangs in the lockers); the lamp room (the
lever in the signal box, or a Stray door); the kiosk in the concourse
(shoot its bell through the bars, or a Stray door); a nook off the gallery.
"""
import os

import ajarmap
import seenearly as early
from ajarmap import RED, BLUE, GREEN, YELLOW, VIOLET, PINK, far_id
from udmf import Map, rect

m = Map()


def recess(*a, **k):
    return ajarmap.recess(m, *a, **k)


PIT, GALLERY, BRIDGE, ROOF, LOFT = -64, 192, 160, 112, 160
WARM, GOLD, SKY, LEAF, PLUM, ROSE = 0xFFD8CC, 0xFFE890, 0xA8C0FF, 0xD4F4D0, 0xD0A0FF, 0xFFC0DC
OPEN = dict(ceil=512, ctex="F_SKY1", wall="AJBRICK")
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True)
LOW = dict(ceil=128, ctex="AJBOARD")                  # a canopy, a porch
SEAT = dict(ftex="AJSOFA", side="AJSOFA")
WOOD = dict(ftex="AJWOOD", side="AJWOOD")
GATE, NIGHT_BOLT, PARCELS_BOLT, LAMPS, KIOSK = 401, 402, 403, 404, 405
NX, NY = 1280, 1296                                   # the night room's south-west corner


# The station's look (gfx_station.py): 1, a brick terminus, is the user's
# choice for the whole of it. AJAR_STATION=2 and 3 are the candidates that
# lost (a tiled station of the 1930s, a timber branch line); AJAR_STATION=0
# is the level as first built. A look changes textures only: no floor, wall
# or railing moves. Rooms are not tinted in a look.
LOOK = (os.environ.get("AJAR_STATION") or "1").replace("0", "")
if LOOK:
    WARM = GOLD = SKY = LEAF = PLUM = ROSE = None
    FRONT, GOODS, HALLW, LOWW = f"AJ5Y{LOOK}", f"AJ5G{LOOK}", f"AJ5H{LOOK}", f"AJ5A{LOOK}"
    OPEN = dict(ceil=512, ctex="F_SKY1", wall=FRONT)
    RAIL = dict(RAIL, mid=f"AJ5L{LOOK}", floorpeg=True)
    LOW = dict(ceil=128, ctex=f"AJ5C{LOOK}", wall=LOWW)
    SEAT = dict(ftex="AJ5XB", side="AJ5XB")
    PATH, DOOR, HOLE = f"AJ5P{LOOK}", f"AJ5D{LOOK}", "AJTRIM"
    HALL = dict(wall=HALLW, ftex=f"AJ5F{LOOK}", ctex=f"AJ5CH{LOOK}")
    GAL = dict(wall=HALLW, side=f"AJ5V{LOOK}", ftex="AJBOARD", ctex=f"AJ5CH{LOOK}")
    NOOK = dict(wall=LOWW, ftex="AJBOARD", ctex=f"AJ5CL{LOOK}")
    PLAT = dict(OPEN, ftex=PATH, side=f"AJ5E{LOOK}")
    TRAIN = dict(floor=ROOF, ftex="AJSTEEL", side=f"AJ5N{LOOK}")
    INSIDE = dict(ftex=f"AJ5I{LOOK}", ctex=f"AJ5CL{LOOK}")
    WAIT, OFFICE = dict(INSIDE, wall=f"AJ5W{LOOK}"), dict(INSIDE, wall=f"AJ5O{LOOK}")
    MASTER = dict(INSIDE, wall=f"AJ5R{LOOK}", ftex=f"AJ5T{LOOK}")
    BOX = dict(INSIDE, wall="AJ5XL")
    DECK = dict(OPEN, side=f"AJ5B{LOOK}", ftex="AJBOARD")
    PORCH = dict(ceil=BRIDGE + 128, ctex=f"AJ5C{LOOK}", wall=LOWW)
    YARD = dict(OPEN, wall=GOODS, ftex=f"AJ5J{LOOK}")
    SHED = dict(wall=f"AJ5S{LOOK}", ftex="AJRAILS", ctex="AJ5XR")
    ENGINE = dict(ftex="AJSTEEL", side="AJ5XE")
    LOFTL = dict(OPEN, wall=GOODS, side=f"AJ5M{LOOK}", ftex="AJBOARD")
    m.align = ({f"AJ5{k}{LOOK}" for k in ("Y", "YA", "YB", "K", "KA", "KB", "G", "GA", "B", "M", "H", "V",
                                           "A", "W", "O", "R", "S", "E")} | {"AJ5XL"})
else:
    FRONT = GOODS = HALLW = LOWW = None
    PATH, DOOR, HOLE = "AJARCHF", "", "AJBRICK"
    HALL = dict(wall="AJBRICK", ftex="AJFLOOR")
    GAL = NOOK = dict(wall="AJBRICK", ftex="AJBOARD")
    PLAT = dict(OPEN, ftex="AJARCHF")
    TRAIN = dict(floor=ROOF, ftex="AJSTEEL", side="AJTRN")
    WAIT = OFFICE = MASTER = BOX = {}
    DECK = LOFTL = dict(OPEN, ftex="AJBOARD")
    PORCH = dict(ceil=BRIDGE + 128, ctex="AJBOARD")
    YARD = dict(OPEN, ftex="AJPIT")
    SHED = dict(wall="AJBRICK", ftex="AJRAILS")
    ENGINE = dict(ftex="AJSTEEL", side="AJSTEEL")


def rail(*runs):
    for a, b in runs:
        m.cut(a, b)             # a railing ends where it says, not at the next corner of a room
        m.line(a, b, **RAIL)


def over(a, b, tex, **k):
    """In a look: the wall over the opening a-b (under a lower ceiling) carries
    on as `tex`, in line with the wall beside it."""
    if LOOK:
        m.line(a, b, upper=tex, dontpegtop=True, **k)


def low(box, tex, sides):
    """The walls over the open sides ("SENW") of a low-ceilinged piece of a
    taller place. Not the others: a door in one would be painted over."""
    x1, y1, x2, y2 = box
    ends = dict(S=((x1, y1), (x2, y1)), E=((x2, y1), (x2, y2)), N=((x2, y2), (x1, y2)), W=((x1, y2), (x1, y1)))
    for side in sides:
        over(*ends[side], tex)


def windows(tex, fixed, starts, axis="x", upper=False):
    """In a look: 64-long pieces of a wall with windows, lit below and above
    by turns. Each starts at a multiple of 64. `upper`: the wall is the one
    over an opening (a canopy's edge)."""
    for i, s in enumerate(starts if LOOK else ()):
        a, b = ((s, fixed), (s + 64, fixed)) if axis == "x" else ((fixed, s), (fixed, s + 64))
        name = tex if tex.startswith("AJ5G") else tex + "AB"[i % 2] + LOOK
        m.cut(a, b)
        if upper:
            m.line(a, b, upper=name, dontpegtop=True)
        else:
            m.line(a, b, mid=name)


def bars(a, b, out, floor, near=None, far=None):
    """A barred opening in a 16 thick wall: to look and shoot through. In a
    look, `near` and `far` are the walls it is cut through on either side."""
    c = (a[0] + out[0] * 16, a[1] + out[1] * 16)
    d = (b[0] + out[0] * 16, b[1] + out[1] * 16)
    m.sector([a, b, d, c], floor=floor + 32, ceil=floor + 96, light=170, wall=HOLE,
             ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(a, b, mid="AJWIN", midboth=True, blocking=True)
    if LOOK:
        m.line(a, b, upper=near, lower=near, dontpegtop=True, dontpegbottom=True)
        m.line(c, d, upper=far, lower=far, dontpegtop=True, dontpegbottom=True)


# === the concourse, platform 1, the tracks ====================================
ajarmap.fitted(m, (0, 0, 512, 1600), [
    ((0, 0, 512, 128), LOW),                                                 # the vestibule: start here
    ((224, 128, 288, 1536), dict(ftex=PATH)),                                # the way through
    ((160, 1536, 352, 1600), LOW),                                           # before the yard gate
    ((448, 1280, 512, 1600), LOW),                                           # the arcade by the kiosk
    ((96, 640, 160, 896), dict(SEAT, floor=16)),                             # benches
    ((352, 640, 416, 896), dict(SEAT, floor=16)),
], floor=0, ceil=384, light=190, **HALL)
for box, sides in (((0, 0, 512, 128), "N"), ((160, 1536, 352, 1600), "SEW"), ((448, 1280, 512, 1600), "SW")):
    low(box, HALLW, sides)
over((512, 256), (512, 320), HALLW)                                          # the end of platform 1's canopy
if LOOK:                                                                     # the concourse's mouth onto the platforms
    for a, b in (((512, 320), (512, 896)), ((512, 896), (512, 1024))):       # (its last stretch is railed: the turnstile)
        m.line(a, b, upper=FRONT, dontpegtop=True, lower=f"AJ5E{LOOK}")
recess((352, 0), (416, 0), (0, -1), 0, 101, 201, plate=True)                 # frame in the vestibule
if LOOK:                                                                     # right of it the trials room's plate of the station
    ajarmap.site_plate(m, (352, 0), (288, 0), 5)
# the concourse's clock, on its far wall beside the yard gate, seen all the way up from the vestibule: stopped at a
# quarter to twelve, as every clock of the town (gfx_station.station_clock, AJ5CK<look>, painted for this piece's
# place along the wall; PLAN.md, "Every stopped clock at 11:45"). It comes along into MAP10's and MAP22's copies of
# the concourse (ajarmap.excerpt); MAP22 THEN shows it new and going (AJ5CK<look>N)
CLOCK = ((96, 1600), (160, 1600))
if LOOK:
    m.cut(*CLOCK)
    m.line(*CLOCK, mid=f"AJ5CK{LOOK}", exact=True)

ajarmap.fitted(m, (512, 256, 2048, 512), [
    ((512, 256, 2048, 320), LOW),                                            # the canopy
    ((1920, 488, 1984, 512), dict(floor=PIT + 16)),                          # steps up from the tracks
    ((1920, 464, 1984, 488), dict(floor=PIT + 32)),
    ((1920, 440, 1984, 464), dict(floor=PIT + 48)),
    ((1200, 336, 1328, 368), dict(SEAT, floor=16)),
], floor=0, light=200, **PLAT)
over((512, 320), (2048, 320), f"AJ5K{LOOK}")
windows("AJ5K", 320, range(576, 2048, 128), upper=True)
recess((864, 256), (928, 256), (0, -1), 0, 102, 201, plate=True)             # frame on platform 1

# the tracks, and the train at platform 2: its roof is a way along
ajarmap.fitted(m, (512, 512, 2048, 1024), [
    ((832, 816, 2048, 1008), TRAIN),
], floor=PIT, light=200, ftex="AJRAILS", **OPEN)
if LOOK:                                                                     # the carriage's end is an end, not a side
    m.line((832, 816), (832, 1008), lower=f"AJ5NE{LOOK}", exact=True)

# --- off platform 1 -----------------------------------------------------------
# the waiting room: RED
ajarmap.fitted(m, (544, 16, 832, 240), [((544, 16, 576, 176), dict(SEAT, floor=16)),
                                        ((800, 16, 832, 176), dict(SEAT, floor=16))],
               ceil=128, light=170, color=WARM, **WAIT)
ajarmap.roomdoor(m, (656, 256), (720, 256), (0, -1), 0, skin=DOOR)
# the lost property office: two locks. A counter, and what nobody came back for: the shelves (gfx_seenearly.py; PLAN.md,
# "The seen-early props"), the things on them with the fitters' cards (MAP22's, MAP24's)
SHELVES = ((976, 16, 1072, 48), (1216, 16, 1312, 48))
ajarmap.fitted(m, (960, 16, 1408, 240), [((960, 128, 1280, 160), dict(WOOD, floor=40)),
                                         (SHELVES[1], dict(WOOD, floor=early.H)),
                                         (SHELVES[0], dict(WOOD, floor=early.H))],
               ceil=128, light=170, color=GOLD, **OFFICE)
for (_x1, _y1, _x2, _y2), _front in zip(SHELVES, ("AJ5LPA", "AJ5LPB")):          # (each front one picture: the counter's
    m.line((_x1, _y2), (_x2, _y2), lower=_front, exact="lower")                   # end cuts the east one's line)
    for _x in (_x1, _x2):
        m.line((_x, _y1), (_x, _y2), lower="AJ5LPE", exact="lower")
for _x, _y, _what in ((1002, 32, early.HATBOX), (1050, 32, early.HANDLAMP), (1243, 32, early.KITBAG)):    # on their tops
    m.thing(_x, _y, early.PROP_T, args=(_what,), scalex=early.TOP_SCALE, scaley=early.TOP_SCALE)
ajarmap.roomdoor(m, (1056, 256), (1120, 256), (0, -1), 0, keys="12", line_id=301, skin=DOOR)
# the lockers, through a hole behind the counter: PINK hangs here
m.sector(rect(1424, 16, 1600, 240), ceil=112, light=140, color=ROSE, wall="AJSAFE")
ajarmap.squeeze(m, (1408, 56), (1408, 104), (1, 0), 0)
recess((1600, 96), (1600, 160), (1, 0), 0, 106, 201, color=ROSE, plate=True)
# the lamp room (secret): the signal box's lever opens it, or you come by Stray door
m.sector(rect(1696, 128, 1920, 240), ceil=112, light=150, wall="AJSAFE", special=1024)
m.sector(rect(1696, 16, 1920, 128), ceil=112, light=150, wall="AJSAFE")
ajarmap.bolted(m, (1776, 256), (1840, 256), (0, -1), 0, LAMPS, line_id=307)
ajarmap.unbolt(m, (1696, 128), (1920, 128), LAMPS)
ajarmap.stray_place(m, 2, (1920, 40), (1920, 104), (1, 0), 0)

# === above ======================================================================
# --- the gallery (GREEN's far side), along the concourse's west wall -------------
m.sector(rect(-256, 256, 0, 1280), floor=GALLERY, ceil=384, light=190, color=LEAF, **GAL)
rail(((0, 256), (0, 400)), ((0, 528), (0, 1280)))
recess((-256, 960), (-256, 1024), (-1, 0), GALLERY, far_id(GREEN), 101, far_colour=GREEN, color=LEAF)
m.sector(rect(-176, 1280, -80, 1376), floor=GALLERY, ceil=GALLERY + 96, light=110, special=1024, **NOOK)   # a nook (secret)
over((-176, 1280), (-80, 1280), HALLW)

# --- the bridge (RED's far side) across the east end, and the signal box ---------
ajarmap.fitted(m, (2048, 256, 2240, 2192), [((2176, 960, 2240, 1088), PORCH)],
               floor=BRIDGE, light=210, color=WARM, **DECK)
low((2176, 960, 2240, 1088), FRONT, "SNW")
rail(((2048, 256), (2048, 352)), ((2048, 448), (2048, 848)), ((2048, 976), (2048, 1088)),
     ((2048, 1184), (2048, 1280)), ((2048, 1680), (2048, 1856)), ((2048, 1984), (2048, 2192)))
if LOOK:        # where a canopy ends against the bridge: the canopy's wall below, the station's front above
    for a, b in (((2048, 256), (2048, 320)), ((2048, 1216), (2048, 1280))):
        m.line(a, b, **dict(RAIL, lower=LOWW, upper=FRONT, dontpegtop=True))
windows("AJ5Y", 2240, (320, 448, 704, 832) + tuple(range(1216, 2176, 128)), "y")
windows("AJ5Y", 256, (2112,))
windows("AJ5Y", 2192, (2112,))
recess((2240, 544), (2240, 608), (1, 0), BRIDGE, far_id(RED), 101, far_colour=RED, color=WARM)
m.sector(rect(2256, 896, 2512, 1152), floor=BRIDGE, ceil=BRIDGE + 128, light=180, color=WARM, **BOX)
ajarmap.roomdoor(m, (2240, 992), (2240, 1056), (1, 0), BRIDGE, skin=DOOR)
m.cut((2512, 992), (2512, 1056))
m.line((2512, 992), (2512, 1056), special=11, args=(LAMPS, 32), playeruse=True, mid="AJ5LV" if LOOK else "AJLEVR", exact=True,
       id=306)

# === platform 2 and what is off it ================================================
ajarmap.fitted(m, (528, 1024, 2048, 1280), [
    ((528, 1216, 2048, 1280), LOW),
    ((1600, 1184, 1728, 1216), dict(SEAT, floor=16)),
], floor=0, light=200, **PLAT)
over((528, 1216), (2048, 1216), f"AJ5K{LOOK}")
windows("AJ5K", 1216, range(576, 2048, 128), upper=True)
ajarmap.squeeze(m, (512, 1128), (512, 1176), (1, 0), 0)                      # the turnstile
# The turnstile is the only way round: the concourse and the platform meet at
# a corner over the tracks, and a run across it (five tics in the air) would
# carry a door past. A rail each side of the corner makes it 190 units.
rail(((512, 896), (512, 1024)), ((528, 1024), (656, 1024)))
over((512, 1128), (512, 1176), HALLW)
over((528, 1128), (528, 1176), FRONT)
bars((512, 1048), (512, 1112), (1, 0), 0, HALLW, FRONT)
recess((1088, 1280), (1152, 1280), (0, 1), 0, 104, 201, plate=True)          # frame on platform 2

# the parcels office (BLUE's far side): its door is bolted inside
m.sector(rect(752, 1296, 1056, 1392), ceil=128, light=160, color=SKY, **OFFICE)
ajarmap.fitted(m, (752, 1392, 1056, 1552), [((784, 1504, 944, 1552), dict(WOOD, floor=48))],
               ceil=128, light=160, color=SKY, **OFFICE)
ajarmap.bolted(m, (880, 1280), (944, 1280), (0, 1), 0, PARCELS_BOLT, line_id=303)
ajarmap.unbolt(m, (752, 1392), (1056, 1392), PARCELS_BOLT)
recess((1056, 1440), (1056, 1504), (1, 0), 0, far_id(BLUE), 101, far_colour=BLUE, color=SKY)

# the night room: VIOLET's far side at one end, the frame at the other. Its
# door onto the platform is bolted inside
ajarmap.way_home(m, NX, NY, VIOLET)
ajarmap.bolted(m, (NX + 128, 1280), (NX + 192, 1280), (0, 1), 0, NIGHT_BOLT, line_id=304)
ajarmap.unbolt(m, (NX, NY + 96), (NX + 320, NY + 96), NIGHT_BOLT)

# the kiosk (secret), seen through bars from the concourse: shoot its bell
m.sector(rect(528, 1312, 656, 1568), ceil=112, light=170, color=ROSE, wall="AJSAFE", special=1024)
bars((512, 1400), (512, 1464), (1, 0), 0, LOWW, "AJSAFE")
ajarmap.bolted(m, (512, 1496), (512, 1560), (1, 0), 0, KIOSK)
m.cut((656, 1400), (656, 1464))
m.line((656, 1400), (656, 1464), special=11, args=(KIOSK, 32), impact=True, mid="AJTARG", exact=True)
ajarmap.stray_place(m, 5, (560, 1568), (624, 1568), (0, 1), 0, color=ROSE)

# === the goods yard ================================================================
ajarmap.fitted(m, (0, 1680, 1024, 2192), [
    ((192, 1680, 320, 1744), LOW),                                           # inside the gate
    ((400, 2128, 496, 2192), LOW),                                           # the station master's porch
    ((640, 1840, 768, 1968), dict(WOOD, floor=48)),                          # crates
    ((768, 1840, 832, 1904), dict(WOOD, floor=96)),
    ((96, 1936, 192, 2032), dict(WOOD, floor=48)),
], floor=0, light=200, **YARD)
low((192, 1680, 320, 1744), GOODS, "ENW")
low((400, 2128, 496, 2192), GOODS, "SEW")
windows(GOODS and GOODS.replace("G", "GA"), 0, (1792, 1920, 2048), "y")
windows(GOODS and GOODS.replace("G", "GA"), 1680, (64, 448, 576, 704, 832, 1856))
windows(GOODS and GOODS.replace("G", "GA"), 2192, (64, 192, 640, 768, 896))
ajarmap.bolted(m, (224, 1600), (288, 1600), (0, 1), 0, GATE, thick=80, line_id=305)
# the engine shed: an engine, and a frame with YELLOW in it
ajarmap.fitted(m, (1024, 1680, 1728, 2192), [
    ((1216, 1872, 1536, 2000), dict(ENGINE, floor=96)),
    ((1536, 1904, 1600, 1968), dict(ENGINE, floor=56)),
], floor=0, ceil=192, light=140, **SHED)
ajarmap.unbolt(m, (1024, 1680), (1024, 2192), GATE)
over((1024, 1680), (1024, 2192), GOODS)                                      # the shed's open ends
over((1728, 1680), (1728, 2192), GOODS)
if LOOK:                                                                     # the engine's ends
    for a, b in (((1216, 1872), (1216, 2000)), ((1536, 1872), (1536, 2000)), ((1600, 1904), (1600, 1968))):
        m.line(a, b, lower="AJ5XF")
recess((1344, 2192), (1408, 2192), (0, 1), 0, 105, 201, plate=True)          # the shed's frame
ajarmap.stray_place(m, 4, (1120, 1680), (1184, 1680), (0, -1), 0)
m.sector(rect(1728, 1680, 2048, 2192), floor=0, light=200, **YARD)

# the loft over the yard (YELLOW's far side)
m.sector(rect(1760, 2192, 2048, 2448), floor=LOFT, light=200, color=GOLD, **LOFTL)
rail(((1760, 2192), (1856, 2192)), ((1952, 2192), (2048, 2192)))
windows(GOODS and GOODS.replace("G", "GA"), 2448, (1792, 1920))
windows(GOODS and GOODS.replace("G", "GA"), 2048, (2240, 2368), "y")
recess((1760, 2288), (1760, 2352), (-1, 0), LOFT, far_id(YELLOW), 101, far_colour=YELLOW, color=GOLD)

# the station master's office: two locks. VIOLET
ajarmap.fitted(m, (256, 2208, 640, 2464), [((320, 2368, 480, 2416), dict(WOOD, floor=40)),
                                           ((576, 2240, 640, 2368), dict(SEAT, floor=16))],
               ceil=128, light=175, color=PLUM, **MASTER)
ajarmap.roomdoor(m, (416, 2192), (480, 2192), (0, 1), 0, keys="34", line_id=302, skin=DOOR)

# === far sides that are places of their own =====================================
# the store (PINK's far side): no other way in (secret)
ajarmap.store_fit(m, 4000, 0, True, light=150, color=ROSE)
recess((4000, 160), (4000, 224), (-1, 0), 0, far_id(PINK), 101, far_colour=PINK, color=ROSE)

ajarmap.store_shutter(m, color=ROSE)                                      # the store's shutter, down

# --- doors and keys ----------------------------------------------------------
m.thing(256, 64, 1, angle=90)                                             # player start, in the vestibule
ajarmap.stray(m, 20, 64, angle=0)                                         # a Stray door by the start
ajarmap.stray(m, 1300, 220, angle=270)                                    # two in the lost property office
ajarmap.stray(m, 1380, 220, angle=270)
ajarmap.stray(m, 2030, 2420, angle=180)                                   # one in the loft
ajarmap.door(m, RED, 690, 30, angle=90)                                   # leaning in the waiting room
ajarmap.door(m, GREEN, 2490, 920, angle=180)                              # leaning in the signal box
ajarmap.door(m, BLUE, 548, 1080, angle=0)                                 # leaning beyond the turnstile
ajarmap.door(m, YELLOW, 1376, 2100, frame=105)                            # hanging in the shed
ajarmap.door(m, VIOLET, 610, 2440, angle=180)                             # leaning in the master's office
ajarmap.door(m, PINK, 1580, 128, frame=106)                               # hanging in the lockers
ajarmap.key(m, 1, 2460, 1120)                                             # the signal box
ajarmap.key(m, 2, -128, 300)                                              # south end of the gallery
ajarmap.key(m, 3, 1000, 200)                                              # behind the counter
ajarmap.key(m, 4, 800, 1470)                                              # the parcels office

ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, LODGER = 3004, 9, 3001, 3002, 58, 20005
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, ARACHNO = 65, 69, 3003, 66, 3006, 3005, 67, 68
SHOTGUN, SUPER, CHAINGUN, LAUNCHER, PLASMA, SHELLS, SHELLBOX, CLIP, AMMOBOX, ROCKETS, ROCKETBOX, CELLS = (
    2001, 82, 2002, 2003, 2004, 2008, 2049, 2007, 2048, 2010, 2046, 17)
STIM, MEDIKIT, BONUS, HELMET, ARMOR, MEGA, SPHERE, BERSERK = 2011, 2012, 2014, 2015, 2018, 2019, 2013, 2023
CANDLE, CANDELABRA, LAMP, TECHLAMP = 34, 35, 2028, 86
TORCH_R, TORCH_G, TORCH_B = 46, 45, 55
POOL, BARREL = 24, 2035
BACKPACK = 8


def things(kind, *spots, angle=0, **k):
    for x, y in spots:
        m.thing(x, y, kind, angle=angle, **k)


# the vestibule: a shotgun for anyone who came without one
things(SHOTGUN, (420, 100))
things(SHELLS, (460, 100), (460, 60))
things(STIM, (60, 110))
# the concourse: travellers. The lodger wakes when you are well into it
# Fireballs and teeth at the front, guns at the back: from the vestibule the
# men at the far end shoot through everything that is coming for you
things(ZOMBIE, (256, 460), (120, 1100), (400, 1100), (120, 1450), (400, 1240), angle=270)
things(IMP, (60, 300), (460, 320), (180, 560), (330, 560), (128, 768), (384, 768), angle=270)
things(SERGEANT, (180, 1200), (330, 1200), (256, 1420), angle=270)
things(DEMON, (256, 700), (256, 1060), angle=270)
things(CACO, (256, 900), angle=270, ambush=True)
things(LODGER, (320, 960), args=(300,))
things(LAMP, (24, 152), (488, 152), (24, 1576), (424, 1576))
things(MEDIKIT, (40, 1560))
things(SHELLS, (128, 620), (384, 620), (480, 1240))
things(CLIP, (256, 300), (256, 380))
things(STIM, (480, 560), (40, 900))
things(MEDIKIT, (480, 1000))
# the gallery: watching the concourse
things(CHAINGUNNER, (-60, 800), angle=0)
things(IMP, (-180, 500), (-180, 1100), (-60, 1200), angle=0)
things(SERGEANT, (-120, 340), angle=90)
things(TORCH_G, (-232, 936), (-232, 1048))
things(STIM, (-40, 1250))
things(ARMOR, (-128, 1340))                                                # in the nook
# platform 1
# Porters round their barrels, and the imps beyond them down the platform. At
# its head, before you look down at the tracks: something for your hands
things(BERSERK, (600, 440))
things(ZOMBIE, (930, 340), (1030, 340), (1510, 340), angle=180)
things(IMP, (760, 380), (1400, 460), (1800, 360), (2000, 300), angle=180)
things(SERGEANT, (1610, 340), (1150, 440), angle=180)
things(DEMON, (1300, 440), angle=180)
things(BARREL, (980, 300), (1560, 300))
things(LAMP, (600, 290), (1900, 290))
things(SHELLS, (1264, 420))
things(STIM, (1750, 290))
# the tracks: what lives between the rails
things(DEMON, (700, 600), (1100, 700), (1500, 600), (1900, 700), angle=180)
things(SPECTRE, (900, 640), (1300, 700), (1700, 640), (640, 900), (760, 960), angle=180)
things(SOUL, (1000, 560), (1600, 760), angle=180)
things(POOL, (1200, 620), (700, 800))
things(MEDIKIT, (560, 990), (2020, 990))
things(SHELLBOX, (2000, 560))
# the waiting room: RED, and those still waiting
things(ZOMBIE, (620, 100), (760, 100), angle=90)
things(IMP, (690, 180), angle=90)
things(TORCH_R, (600, 200), (780, 200))
things(STIM, (590, 40))
things(BACKPACK, (770, 60))                                                # left by the bench
# the lost property office: the clerks
things(CHAINGUNNER, (1100, 60), angle=90)
things(SERGEANT, (1000, 80), (1340, 80), angle=90)
things(IMP, (1160, 200), (1340, 180), angle=180)
things(CHAINGUN, (1140, 40))
things(AMMOBOX, (1180, 40))
things(MEDIKIT, (1380, 40))
things(CANDELABRA, (984, 232), (1392, 150))
# the lockers
things(IMP, (1500, 60), (1500, 200), angle=180)
things(HELMET, (1450, 220))
things(CANDLE, (1440, 30), (1580, 30))
# the store: left luggage nobody dares claim
things(LAUNCHER, (4410, 192))                                              # on its bench, the rest on its crates
things(ROCKETBOX, (4416, 134), (4416, 250))
things(MEGA, (4424, 360))
things(AMMOBOX, (4424, 24))
things(REVENANT, (4250, 100), (4250, 290), angle=180)
things(KNIGHT, (4130, 192), angle=180)
things(CANDELABRA, (4424, 72), (4424, 312))                                # at the bench's two ends
# the lamp room
things(SPHERE, (1730, 60))
things(SHELLBOX, (1800, 40))
things(CELLS, (1860, 40))
things(LAMP, (1720, 216), (1896, 216))
things(SPECTRE, (1800, 190), angle=90)
# the train's roof
things(IMP, (1000, 912), (1300, 912), (1600, 912), angle=0)
things(SOUL, (1150, 860), (1450, 960), angle=0)
things(CLIP, (1900, 912))
things(BONUS, (900, 912), (940, 912), (980, 880))
# the bridge: snipers over the whole station
things(CHAINGUNNER, (2100, 700), (2100, 1500), angle=180)
things(IMP, (2180, 320), (2180, 1250), (2180, 1750), (2100, 2100), angle=180)
things(SERGEANT, (2140, 900), (2140, 1620), angle=180)
things(REVENANT, (2150, 2000), angle=270)
things(TORCH_R, (2216, 520), (2216, 632))
things(SUPER, (2200, 280))
things(SHELLS, (2160, 280), (2120, 280))
things(MEDIKIT, (2200, 1400))
# the signal box
things(SERGEANT, (2400, 960), angle=180)
things(ZOMBIE, (2440, 1080), (2330, 1100), angle=180)
things(TECHLAMP, (2290, 920))
things(STIM, (2290, 1120))
things(LAUNCHER, (2380, 1030))                                             # the yard and the shed are still to come
things(ROCKETBOX, (2340, 940))
# platform 2
things(ZOMBIE, (700, 1150), (1000, 1100), (1500, 1150), angle=180)
things(IMP, (900, 1200), (1250, 1080), (1800, 1200), (1950, 1080), angle=180)
things(SERGEANT, (1200, 1180), (1700, 1100), angle=180)
things(KNIGHT, (1440, 1150), angle=180)
things(CACO, (1000, 1160), angle=180, ambush=True)
things(LAMP, (560, 1250), (2016, 1250))
things(SHELLS, (1664, 1240))
things(STIM, (620, 1040), (1900, 1250))
things(MEDIKIT, (1250, 1250))
# the parcels office
things(DEMON, (840, 1340), (980, 1340), angle=270)
things(SERGEANT, (980, 1480), angle=180)
things(TORCH_B, (1032, 1416), (1032, 1528))
things(SHELLBOX, (780, 1340))
things(MEDIKIT, (1020, 1320))
# the night room: someone has been waiting
things(REVENANT, (NX + 160, NY + 200), angle=270)
things(SERGEANT, (NX + 96, NY + 40), (NX + 224, NY + 40), angle=90)
# the kiosk
things(PLASMA, (592, 1440))
things(CELLS, (560, 1360), (624, 1360))
things(MEGA, (592, 1520))
# the yard: goods, and those unloading them
things(ZOMBIE, (300, 1800), (700, 1760), (500, 2050), (900, 2100), angle=270)
things(IMP, (60, 1740), (960, 1740), (60, 2140), (704, 1904), (800, 1872), (144, 1984), angle=270)
things(SERGEANT, (500, 1880), (860, 2000), (250, 2100), angle=270)
things(DEMON, (400, 1960), (900, 1850), angle=270)
things(CACO, (512, 1936), angle=270, ambush=True)
things(BARREL, (600, 1800), (840, 1960), (220, 1960))
things(LAMP, (24, 1704), (24, 2168), (1000, 1704), (1000, 2168))
things(MEDIKIT, (60, 1900), (40, 2160))
things(SHELLBOX, (980, 2160))
things(ROCKETS, (700, 2160), (740, 2160))
# under the bridge
things(SERGEANT, (1800, 1760), (1960, 2100), angle=180)
things(IMP, (1900, 1800), (1800, 2040), angle=180)
things(KNIGHT, (1900, 1940), angle=180)
things(STIM, (2020, 1700))
things(MEDIKIT, (2020, 2160))
# the engine shed. A demon stands where the nailer did until it went out of
# the game (2026-11-28): there on every difficulty, as the nailer was, so
# that the demons after it are thinned as they were.
things(DEMON, (1376, 2080), angle=270, skill=1)
# The mancubus has the far end of the lane north of the engine, and all the
# teeth in the shed are between it and the yard
things(SPECTRE, (1100, 1780), (1260, 1800), (1100, 2100), (1650, 2100), angle=180)
things(DEMON, (1160, 1940), (1420, 1780), angle=180)
things(IMP, (1376, 1936), (1300, 1936), (1450, 1936), angle=180)                  # on the engine
things(SERGEANT, (1250, 2120), (1500, 2120), (1660, 1960), angle=180)
things(MANCUBUS, (1640, 1780), angle=180)
things(CANDLE, (1048, 1704), (1704, 1704), (1048, 2168), (1704, 2168))
things(AMMOBOX, (1680, 2160))
things(MEDIKIT, (1060, 2150), (1700, 1870))
# the loft
things(CHAINGUNNER, (1900, 2260), angle=270)
things(IMP, (1820, 2400), (2000, 2300), angle=270)
things(TORCH_R, (1784, 2264), (1784, 2376))
things(ARMOR, (1800, 2230))
things(ROCKETBOX, (2010, 2230))
# the station master's office: the master, on VIOLET, and deaf to the yard
things(BARON, (448, 2320), angle=270, ambush=True)
things(KNIGHT, (320, 2260), (560, 2420), angle=270, ambush=True)
things(TECHLAMP, (280, 2440), (616, 2232))
things(MEDIKIT, (280, 2232))

# --- ambushes: what taking a key brings (ajarmap.ambush) ----------------------
# No two alike (Vadim, 2026-11-17: they were all two imps and somebody).
# key 1, in the signal box: in the box with you; and then the bridge outside
# its door
ajarmap.ambush(m, 1, DEMON, (2403, 1063), (2460, 1000), angle=0)
ajarmap.ambush(m, 1, REVENANT, (2140, 1030), angle=0, after=4)
ajarmap.ambush(m, 1, IMP, (2120, 820), (2120, 1230), angle=0, after=4)
# key 3, in the lost property office: between you and the door, and not to be
# seen; then one who can be
ajarmap.ambush(m, 3, SPECTRE, (1340, 200), (1200, 200), angle=180)
ajarmap.ambush(m, 3, CHAINGUNNER, (1130, 90), angle=270, after=3)

# The same level as a graph, for tools/solve.py. Keep in step with the above.
# "hall" is the concourse, platform 1, the tracks and the waiting room, and
# also the lamp room and the kiosk, which open from inside. a is the yard
# gate's bolt, b the night room's, c the parcels office's. The lockers, PINK
# and the store are left out: nothing there leaves, and nothing else needs it.
PUZZLE = dict(
    start="hall", goal="exit", names=ajarmap.NAMES, complete=True, home_frame=ajarmap.HOME,
    walk=[("gallery", "hall"), ("bridge", "hall"), ("bridge", "p2"), ("bridge", "yard"), ("p2", "hall"),
          ("hall", "p2", "", "squeeze"), ("p2", "hall", "", "squeeze"),          # the turnstile
          ("yard", "hall", "a"), ("hall", "yard", "a"),
          ("loft", "yard"),
          ("yard", "master", "34"), ("master", "yard", "34"),
          ("hall", "lostprop", "12"), ("lostprop", "hall", "12"),
          ("parcels", "p2", "c"), ("p2", "parcels", "c"),
          ("night", "p2", "b"), ("p2", "night", "b")],
    keys={"1": "bridge", "2": "gallery", "3": "lostprop", "4": "parcels",
          "a": "yard", "b": "night", "c": "parcels"},
    auto="abc",
    frames={101: "hall", 102: "hall", 104: "p2", 105: "yard", ajarmap.HOME: "night"},
    doors={
        RED: dict(home="bridge", lean="hall"),
        GREEN: dict(home="gallery", lean="bridge"),
        BLUE: dict(home="parcels", lean="p2"),
        YELLOW: dict(home="loft", frame=105),
        VIOLET: dict(home="night", lean="master"),
    },
    pool=["hall", "yard"],                 # the lamp room and the kiosk; the shed
)
