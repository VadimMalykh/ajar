"""Act 2, level 3: "Sight Unseen" (MAP13). It wears MAP11's look (AJAR_INSTITUTE).

The institute's optics wing. One new thing, sight lines (ajarmap.target,
emitter, watch; src/zscript/optics.zs): what a hung door lets through
besides the player.

Places. The optics hall (the start; GREEN, both TEAL leaves; frames 101 west
and 102 east, which face each other, and 103 north, which faces a wall). West
of it the darkroom: frame 104, which takes a TEAL leaf only, and across from
it the sensor. North, behind a steel door, the range: 1664 long, an emitter
at its west end, a pit across it, and beyond the pit RED's far side (key 1;
a drop into the pit and steps out of it west). RED and BLUE lean in the
range. North of the range two test cells behind steel doors: GREEN's far
side (knights and barons, key 2, and a target on the far wall) and BLUE's
(mancubi and cacodemons; the lens store beyond it has VIOLET). A rail stands
before both far sides: shots and sight, no walking. Off the hall behind
locks 1 and 2, the night room, whose brass frame takes VIOLET only.

So: GREEN hung in the hall and the target shot through it (the range
opens). RED in 101 or 102 and a leaf in the frame facing it, its twin in
the darkroom: the emitter's beam flies into RED's far side, out of RED's
frame, across the hall, in at the leaf and out at the sensor (the cells
open). BLUE in the leaf's place: the beam comes out of BLUE's far side
across its cell onto a second sensor (the lens store opens: VIOLET). VIOLET
hung in the hall, and the target beside the night room's brass frame shot
through it (the night room's steel door opens); VIOLET down again, key 1
by RED, key 2 from GREEN's cell, and in by locks 1 and 2.
Not needed, and worth doing: GREEN and BLUE in the two frames that face each
other, before the cells are opened. What lives in them fights it out.

The Trio's ring (2026-12-10, with Vadim: "yes build as designed", "Let me
build ring myself, otherwise what's the point?"). West of the hall the ring
bench: the BLACK trio's three leaves lean there, and two black frames face
each other across it, 106 and 107; a third black frame, 109, is in the
hall's south wall, facing 103. A black frame takes leaves only (109 leaf I,
106 and 107 leaves II and III), and a leaf hangs in no other frame
(AjarTrio.BlackRefuses, trio.zs). RED in 103, I in 109, II and III face to
face on the bench: the emitter's beam goes in at RED's far side, out of
103, across the hall in at I, out of II, across the bench in at III, out of
I (109) back across the hall, in at 103, out of RED's far side and back
down the range past its own lamp onto RETURN, on the wall behind it. RETURN
opens the strongroom in the lens store, where VIOLET leans now.

Secret: none yet.
"""
import ajarmap
import map_institute1 as I1
from ajarmap import RED, BLUE, GREEN, VIOLET, TEAL, far_id, trio_key
from map_institute1 import T, dress, tint, over, named, hang, things, frame, LOOK, FACES
from map_institute1 import ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS
from udmf import Map, rect

m = Map()
# MAP11's helpers draw on the map `m` of their own module: for as long as
# this file runs that is this map (put back at the end), as in MAP12.
_theirs, I1.m = I1.m, m
if LOOK:
    import gfx_institute
    import gfx_institute2                       # this level's own props and pictures
    m.align |= gfx_institute.ALIGNED | gfx_institute2.ALIGNED
H = 256
PALE, RUST, COLD, STEEL, DIM, PAPER = 0xDCE8DC, 0xE8C8B0, 0xA8C0D8, 0xC8D0E0, 0xB0B8C8, 0xF0E4C8
PIT = -128
EMIT = 721                                  # the emitter's thing id
RING = (-544, 416, -96, 704)                # the ring bench
RING_Y = 496                                # the line between its two black frames, 106 and 107 (the beam's, at 40)
HALL_X = 384                                # the line between 103 and 109 across the hall
STRONG = (576, 1760, 880, 1888)             # the strongroom, north of the lens store
VIOLA = 0xDCD8EC                            # the ring bench's own tint, a little violet
BENCH_LINES = []                            # the two new lines of the beam, for the checks at the end: (box, what)


def solid(part, height=H):                  # to the ceiling: a stack, a tank
    return dict(floor=height, **dress(side=part))


def passage(box, near, far, words, mouth, out):
    """A way through a thick wall, `mouth` its end in the room whose wall is `near`."""
    m.sector(rect(*box), ceil=96, light=160, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    a, b = mouth
    over(a, b, near)
    named(a, b, out, near, words)


def locked(a, b, out, floor, keys, line_id, near, far, words, **k):
    """A locked room door between the rooms whose walls are `near` and `far`."""
    ajarmap.roomdoor(m, a, b, out, floor, keys=keys, line_id=line_id, **k)
    if LOOK:
        c, d = I1._far(a, b, out)
        for (p, q), o, part, s in (((a, b), out, near, words), ((c, d), (-out[0], -out[1]), far, "")):
            key = (LOOK, part, I1._shift(p, q, o), keys, s)
            m.line(p, q, upper=FACES.setdefault(key, f"AJID{LOOK}{len(FACES):02d}"))


# --- the optics hall ----------------------------------------------------------------
# Nothing stands on the line between frames 101 and 102: the beam flies there.
ajarmap.fitted(m, (0, 0, 768, 640), [
    ((160, 448, 288, 512), I1.box(48, "OT", "OS")), ((480, 448, 608, 512), I1.box(64)), ((576, 176, 640, 240), I1.box(96)),
], floor=0, ceil=H, light=180, color=tint(RUST), **dress(wall="LA", ftex="FA", ctex="KA"))
frame((0, 288), (0, 352), (-1, 0), 101, RUST)
frame((768, 288), (768, 352), (1, 0), 102, RUST)
frame((352, 640), (416, 640), (0, 1), 103, RUST)
# 109, a black frame for leaf I, straight opposite 103, which until 2026-12-10 faced a wall: nothing on the line
# between them (asserted with the things at the end)
ajarmap.black_frame(m, (352, 0), (416, 0), (0, -1), 0, 109, (1,), color=tint(RUST))
if LOOK:
    m.line((352, 0), (416, 0), upper=T("XA"), dontpegtop=True)                                # its numeral plate: I
BENCH_LINES.append(((HALL_X - 32, 0, HALL_X + 32, 640), "103 to 109"))
hang((192, 0), (320, 0), "BB")
hang((544, 640), (672, 640), "CB")
hang((448, 0), (576, 0), "RD")                                               # how the beam goes

# --- the darkroom, west: the sensor, and a frame for a leaf --------------------------
DARK_H = 192
ajarmap.fitted(m, (-704, -64, -128, 256), [
    ((-576, -32, -480, 64), solid("TK", DARK_H)), ((-352, -32, -256, 64), solid("TK", DARK_H)),
    ((-576, 192, -512, 256), solid("TK", DARK_H)),
], floor=0, ceil=DARK_H, light=110, color=tint(COLD), **dress(wall="PU", ftex="FP", ctex="KP"))
passage((-128, 160, 0, 224), "LA", "PU", "DARKROOM", ((0, 160), (0, 224)), (-1, 0))
over((-128, 160), (-128, 224), "PU")
ajarmap.recess(m, (-704, 96), (-704, 160), (-1, 0), 0, 104, far_id(RED), color=tint(COLD), home=TEAL, only=3)
ajarmap.target(m, -146, 128, 2, beam=True, z=30)
hang((-448, 256), (-320, 256), "SL")                                         # the safelight, prints on a line

# --- the ring bench, west of the hall: the Trio's three leaves, two black frames face to face ---------------------
# Nothing stands on the line between 106 and 107 (RING_Y, the beam's): no furniture over its 64, nothing 40 or more
# high (asserted below), no monster (asserted with the things at the end).
RING_FURNITURE = [
    ((-512, 416, -384, 456), I1.box(48, "OT", "OS")),                      # an optical bench along the south wall
    ((-176, 640, -112, 704), I1.box(48)),                                  # a bench of the lab, by the way in (clear of its mouth)
]
for (x1, y1, x2, y2), part in RING_FURNITURE:
    assert y2 <= RING_Y - 32 or y1 >= RING_Y + 32, "furniture on the line between 106 and 107"
ajarmap.fitted(m, RING, RING_FURNITURE, floor=0, ceil=H, light=176, color=VIOLA, **dress(wall="LA", ftex="FA", ctex="KA"))
ajarmap.black_frame(m, (-544, RING_Y - 32), (-544, RING_Y + 32), (-1, 0), 0, 106, (2, 3), color=VIOLA)
ajarmap.black_frame(m, (-96, RING_Y - 32), (-96, RING_Y + 32), (1, 0), 0, 107, (2, 3), color=VIOLA)
if LOOK:
    m.line((-544, RING_Y - 32), (-544, RING_Y + 32), upper=T("XB"), dontpegtop=True)         # their numeral plates: II, III
    m.line((-96, RING_Y - 32), (-96, RING_Y + 32), upper=T("XC"), dontpegtop=True)
BENCH_LINES.append(((RING[0], RING_Y - 32, RING[2], RING_Y + 32), "106 to 107"))
# the way from the hall's west wall (its things moved off the mouth: the shells and an imp at (40..60, 600))
m.sector(rect(-96, 560, 0, 624), ceil=96, light=160, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", color=VIOLA)
over((0, 560), (0, 624), "LA")
over((-96, 560), (-96, 624), "LA")
if LOOK:
    m.line((0, 560), (0, 624), upper=T("TN"), exact=True)                   # its name over it, hall side: TRIO
hang((-384, 704), (-192, 704), "TP")                                         # the Trio's plate, over the leaves
hang((-544, 576), (-544, 704), "TC")                                         # a chart of the ring
# a window from the range's west end, by the firing desk, down onto the bench: a pane at each end, a sill at 32
m.sector(rect(-448, 704, -384, 816), floor=32, ceil=104, light=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for y, part in ((816, "EX"), (704, "LA")):
    over((-448, y), (-384, y), part)
    m.line((-448, y), (-384, y), mid="AJPANE", midboth=True, blocking=True, blockprojectiles=True, blockhitscan=True,
           exact=True, midscale=(2.0, 128 / 72))

# --- the range, north, behind the steel door the target opens -----------------------
ajarmap.fitted(m, (-448, 816, 1216, 1072), [
    ((-96, 832, 32, 896), I1.box(48, "OT", "OS")), ((160, 992, 288, 1056), I1.box(64)),
] + [((544 + 24 * i, 816, 568 + 24 * i, 1072), dict(floor=PIT * (i + 1) // 8)) for i in range(8)] + [
    ((736, 816, 992, 1072), dict(floor=PIT)),
], floor=0, ceil=H, light=190, color=tint(STEEL), **dress(wall="EX", ftex="FE", ctex="KE"))
passage((96, 656, 160, 816), "LA", "EX", "RANGE", ((96, 640), (160, 640)), (0, 1))
over((96, 816), (160, 816), "EX")
ajarmap.steel(m, (96, 640), (160, 640), (0, 1), 0, 1)
m.line((96, 640), (160, 640), id=311)
ajarmap.recess(m, (1216, 912), (1216, 976), (1, 0), 0, far_id(RED), 101, far_colour=RED, color=tint(STEEL))
ajarmap.watch(m, (992, 816, 1216, 1072), RED)
ajarmap.emitter(m, -400, 944, 0, EMIT, (-448, 1008), (-448, 1040), tex="AJLBF", foot=True)
frame((-320, 816), (-256, 816), (0, -1), 105, STEEL)                         # somewhere to put a door down: five doors, and hands for one
hang((-448, 832), (-448, 960), "CR")                                         # the desk it is fired from, RETURN on it
# RETURN: behind the lamp, on the beam's line (y 944, 40 up), where the beam comes home round the ring
ajarmap.target(m, -436, 944, 5, beam=True, z=30, back=True)
hang((-256, 816), (-192, 816), "WS")
hang((320, 1072), (384, 1072), "WS")
hang((192, 816), (256, 816), "R1")                                           # the range's marks
hang((416, 816), (480, 816), "R2")
hang((1024, 816), (1088, 816), "R3")


# --- the two test cells, north of the range, behind the steel doors the sensor opens --
def cell(box, colour, a, b, out, rail, door):
    x1, y1, x2, y2 = box
    xs = sorted({x1, x2, rail})
    for p, q in zip(xs, xs[1:]):
        m.sector(rect(p, y1, q, y2), ceil=160, light=170, color=tint(PAPER), **dress(wall="CK", ftex="FC", ctex="KC"))
    m.line((rail, y1), (rail, y2), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)
    ajarmap.recess(m, a, b, out, 0, far_id(colour), 101, far_colour=colour, color=tint(PAPER))
    ajarmap.watch(m, box, colour)
    ajarmap.steel(m, door[0], door[1], (0, 1), 0, 2)
    over(door[0], door[1], "EX")
    named(door[0], door[1], (0, 1), "EX", "TEST CELL")


CELL_A, CELL_B = (-384, 1088, 128, 1408), (384, 1088, 896, 1408)
cell(CELL_A, GREEN, (128, 1216), (128, 1280), (1, 0), 88, ((-160, 1072), (-96, 1072)))
m.line((-160, 1072), (-96, 1072), id=312)
ajarmap.target(m, -366, 1248, 1)
cell(CELL_B, BLUE, (384, 1216), (384, 1280), (-1, 0), 424, ((448, 1072), (512, 1072)))
m.line((448, 1072), (512, 1072), id=313)

# --- the lens store, beyond BLUE's cell ----------------------------------------------
ajarmap.fitted(m, (384, 1424, 896, 1744), [
    ((512, 1520, 576, 1680), solid("SK")), ((704, 1520, 768, 1680), solid("SK")),
], floor=0, ceil=H, light=150, color=tint(DIM), **dress(wall="AR", ftex="FR", ctex="KA"))
# a steel door, and its sensor on the cell's east wall, in line with BLUE's far side:
# the beam gets there by BLUE, hung where the leaf hung
ajarmap.steel(m, (608, 1408), (672, 1408), (0, 1), 0, 3)
m.line((608, 1408), (672, 1408), id=314)
over((608, 1408), (672, 1408), "CK")
over((608, 1424), (672, 1424), "AR")
named((608, 1408), (672, 1408), (0, 1), "CK", "LENS STORE")
ajarmap.target(m, 878, 1248, 3, beam=True, z=30)
hang((384, 1552), (384, 1680), "CI")
hang((896, 1552), (896, 1680), "LS")                                         # racks of lenses
# the strongroom, north of the store: a steel door RETURN opens, and a barred opening (shots and sight, no walking)
# down the store's middle aisle, from its way in, onto VIOLET
m.sector(rect(*STRONG), ceil=128, light=150, color=tint(STEEL), **dress(wall="EV", ftex="FE", ctex="KE"))
ajarmap.steel(m, (800, 1744), (864, 1744), (0, 1), 0, 5)
m.line((800, 1744), (864, 1744), id=316)
over((800, 1744), (864, 1744), "AR")
over((800, 1760), (864, 1760), "EV")
if LOOK:
    m.line((800, 1744), (864, 1744), upper=T("VD"), exact=True)             # STRONGROOM; on the door, OPENS ON RETURN
m.sector(rect(608, 1744, 672, 1760), ceil=96, light=150, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
over((608, 1744), (672, 1744), "AR")
over((608, 1760), (672, 1760), "EV")
m.line((608, 1744), (672, 1744), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)

# --- the door with locks 1 and 2, and beyond it the night room ----------------------
EV = dict(ceil=160, light=150, color=tint(STEEL), **dress(wall="EV", ftex="FE", ctex="KE"))
m.sector(rect(784, 96, 880, 160), **EV)
m.sector(rect(880, 80, 1008, 192), **EV)
locked((768, 96), (768, 160), (1, 0), 0, "12", 301, "LA", "EV", "WAY OUT", free_inside=True)
ajarmap.way_home(m, 784, -192, VIOLET, only=True)
# ... and a steel door: its target is in the night room, beside the brass frame,
# and is shot through VIOLET, which then has to come down again to be carried in
ajarmap.steel(m, (912, 80), (976, 80), (0, -1), 0, 4)
m.line((912, 80), (976, 80), id=315)
over((912, 80), (976, 80), "EV")
ajarmap.target(m, 1086, -8, 4)

# --- doors and keys ------------------------------------------------------------------
ajarmap.door(m, GREEN, 40, 440, angle=0)
ajarmap.pair(m, TEAL, (40, 520, 0), (728, 520, 180))
ajarmap.door(m, RED, -300, 850, angle=270)
ajarmap.door(m, BLUE, -200, 1040, angle=90)
ajarmap.door(m, VIOLET, 640, 1864, angle=270)                                 # in the strongroom, seen through its bars
ajarmap.trio(m, (-352, 684, 270), (-288, 684, 270), (-224, 684, 270))           # the BLACK trio, I, II, III, under its plate
ajarmap.key(m, 1, 1170, 850)
ajarmap.key(m, 2, -340, 1130)

# --- things: the optics hall ---------------------------------------------------------
m.thing(480, 64, 1, angle=90)                                                # (off the line between 103 and 109)
m.thing(384, 120, 2001)                                                     # shotgun
things(2008, (330, 120), (438, 120))
m.thing(608, 152, 2002)                                                     # chaingun, by the tall bench
things(2048, (700, 40))
things(2011, (40, 40), (90, 40))
things(2012, (700, 600))
things(2049, (40, 380))                                                     # (off the way to the ring bench)
things(ZOMBIE, (300, 250), (470, 250), (424, 400), angle=270)
things(SERGEANT, (270, 410), (500, 410), (680, 420), angle=270)              # by the benches, not on them: they could not get down
things(IMP, (120, 300), (650, 300), (250, 580), (520, 580), (440, 592), angle=270)
things(DEMON, (200, 380), (560, 380), angle=270)

# --- the darkroom: dark, and the super shotgun ------------------------------------------
m.thing(-640, 200, 82)
things(2049, (-660, -30), (-180, -30))
things(2012, (-660, 30), (-180, 230))
m.thing(-420, 100, 2018)                                                    # green armour
things(SPECTRE, (-420, 0), (-640, 100), (-420, 220), (-220, 100), angle=0)
things(DEMON, (-300, 150), (-520, 130), angle=0)
things(IMP, (-600, -40), (-200, 30), (-200, -30), (-640, 160), (-160, 40), angle=0)
m.thing(-640, 30, KNIGHT, angle=0)

# --- the range ---------------------------------------------------------------------------
m.thing(-32, 880, 2003)                                                     # rocket launcher, at the edge of a crate
things(2046, (200, 968), (-420, 850))
things(2049, (-420, 1040), (500, 840), (300, 840))
things(2048, (100, 1040), (-150, 840))
things(2012, (500, 1040), (-300, 944), (60, 1040))
m.thing(400, 1040, 2019)                                                    # blue armour
things(IMP, (-100, 1000), (120, 860), (330, 1000), (420, 900), (-200, 880), (480, 980), angle=180)
things(SERGEANT, (0, 944), (130, 1024), (350, 860), angle=180)
things(CHAINGUNNER, (200, 944), (500, 900), angle=180)
things(KNIGHT, (100, 944), (400, 980), angle=180)
things(DEMON, (-60, 944), (260, 900), (460, 1040), angle=180)
things(REVENANT, (520, 944), angle=180)
things(DEMON, (800, 860), (900, 1000), angle=180)                           # in the pit
things(SPECTRE, (840, 944), (940, 880), angle=180)
things(2012, (960, 1040))
things(2049, (780, 1040))
things(CHAINGUNNER, (1060, 880), (1060, 1010), (1150, 944), angle=180)      # beyond the pit, by RED's far side
things(IMP, (1040, 944), (1160, 1030), angle=180)
things(2046, (1180, 1040))
things(17, (1180, 890))

# --- the cells ------------------------------------------------------------------------------
things(BARON, (-200, 1248), (-300, 1350), angle=0)
things(KNIGHT, (-60, 1180), (-60, 1320), (-200, 1140), (0, 1248), angle=0)
things(2012, (-340, 1380))
things(MANCUBUS, (560, 1248), (720, 1160), (720, 1340), angle=180)
things(CACO, (840, 1180), (840, 1320), angle=180)
things(2012, (860, 1120))
things(17, (860, 1380))

# --- the lens store: the plasma rifle ----------------------------------------------------------
m.thing(440, 1700, 2004)
things(17, (440, 1460))
things(2046, (850, 1460))
things(2012, (640, 1700), (440, 1600))
things(IMP, (640, 1480), (460, 1560), (820, 1560), angle=270)
things(SOUL, (640, 1600), (420, 1720), (860, 1620), angle=270)
things(REVENANT, (640, 1710), angle=270)
m.thing(820, 1700, KNIGHT, angle=180)

# --- ambushes ------------------------------------------------------------------------------------
# GREEN, taken: the hall
ajarmap.ambush(m, 10 + GREEN, IMP, (300, 60), (470, 60), angle=90)
ajarmap.ambush(m, 10 + GREEN, SERGEANT, (120, 200), (700, 200), angle=0, after=3)
# a leaf, taken: the hall, and the darkroom's way
ajarmap.ambush(m, 10 + TEAL, DEMON, (296, 320), (340, 540), (430, 540), angle=90)
ajarmap.ambush(m, 10 + TEAL, REVENANT, (60, 100), (700, 240), angle=0, after=4)
# RED, taken: the range, behind you
ajarmap.ambush(m, 10 + RED, IMP, (-400, 880), (-400, 1000), (-250, 944), angle=0)
ajarmap.ambush(m, 10 + RED, KNIGHT, (-160, 880), angle=180, after=3)
# key 1, beyond the pit: cacodemons over it, then the range
ajarmap.ambush(m, 1, CACO, (800, 944), (900, 860), (900, 1030), angle=0)
ajarmap.ambush(m, 1, REVENANT, (300, 944), (420, 860), angle=0, after=4)
# key 2, in GREEN's cell: round you, and then the range outside
ajarmap.ambush(m, 2, SPECTRE, (-300, 1180), (-150, 1350), (-40, 1150), angle=180)
ajarmap.ambush(m, 2, KNIGHT, (-128, 980), (60, 980), angle=90, after=3)
# VIOLET, taken: the store, and BLUE's cell behind you
ajarmap.ambush(m, 10 + VIOLET, REVENANT, (460, 1460), (820, 1460), angle=270)
ajarmap.ambush(m, 10 + VIOLET, SPECTRE, (640, 1300), (520, 1150), angle=90, after=3)
m.thing(944, 128, BARON, angle=180)                                         # before the night room

# --- more of them, and what it takes: a little over MAP12 ---------------------------------------
things(IMP, (200, 612), (700, 120), angle=270)                              # the hall
things(SERGEANT, (-300, 1000), (480, 860), angle=180)                       # the range
things(IMP, (-380, 944), (40, 1000), angle=180)
things(DEMON, (500, 1480), (780, 1480), angle=270)                          # the store
things(2049, (384, 600), (120, 40), (-660, 230), (-180, 180), (-100, 1040), (440, 1040), (40, 880))
things(17, (-420, 944), (520, 1040), (640, 1440), (860, 1700))
things(2046, (700, 500), (-640, -40), (360, 1040), (1100, 850))
things(2048, (60, 150), (700, 400), (-200, 944), (300, 900))
things(2012, (384, 300), (60, 250), (-400, 220), (-150, 1000), (540, 840), (1190, 1000), (-60, 1380), (860, 1250), (440, 1500), (984, 168))
m.thing(-330, 1112, 2013)                                                   # a soul sphere, in GREEN's cell
things(8, (1120, 1000))                                                     # a backpack beyond the pit: seen from the range, got by RED

# --- the ring bench (2026-12-10): a few from the start; the first leaf taken, the bench and the hall behind him -------
things(IMP, (-480, 600), (-140, 440), angle=0)
things(DEMON, (-300, 580), angle=0)
things(SERGEANT, (-420, 650), angle=0)
ajarmap.ambush(m, ajarmap.TRIO_TAKEN, IMP, (-500, 660), (-150, 560), angle=0)
ajarmap.ambush(m, ajarmap.TRIO_TAKEN, SPECTRE, (-440, 560), angle=0)
ajarmap.ambush(m, ajarmap.TRIO_TAKEN, SERGEANT, (100, 600), (240, 610), angle=180, after=3)
ajarmap.ambush(m, ajarmap.TRIO_TAKEN, CHAINGUNNER, (120, 160), angle=180, after=3)
ajarmap.ambush(m, ajarmap.TRIO_TAKEN, IMP, (660, 580), angle=180, after=3)
things(2049, (-340, 440))                                                    # by the optical bench
things(2008, (-200, 600))
things(2007, (60, 620))
things(2012, (-120, 680))
# the strongroom: VIOLET, and a little for the way back
things(2046, (840, 1860))
things(2012, (720, 1860))

# nothing that blocks a beam stands on its two new lines: no monster's start, no ambush spot (furniture: above)
RADIUS = {ZOMBIE: 20, SERGEANT: 20, IMP: 20, DEMON: 30, SPECTRE: 30, CHAINGUNNER: 20, KNIGHT: 24, BARON: 24,
          REVENANT: 20, SOUL: 16, CACO: 31, MANCUBUS: 48}
for t in m.things:
    kind = t["args"][1] if t["type"] == ajarmap.AMBUSH_T else t["type"]
    if kind not in RADIUS:
        continue
    for (x1, y1, x2, y2), what in BENCH_LINES:
        r = RADIUS[kind] + 8
        across = x2 - x1 < y2 - y1                 # the line runs north and south
        mid = (x1 + x2) / 2 if across else (y1 + y2) / 2
        if x1 - r < t["x"] < x2 + r and y1 - r < t["y"] < y2 + r:
            assert abs((t["x"] if across else t["y"]) - mid) >= r, f"a monster ({kind}) at {t['x']}, {t['y']} on the line {what}"

LEAF_A, LEAF_B = ajarmap.LEAVES[TEAL]
I, II, III = LV = tuple(trio_key(1, i) for i in (1, 2, 3))
FACING = ((101, 102), (102, 101))
NOT_LEAVES = (RED, GREEN, BLUE, VIOLET, LEAF_A, LEAF_B)                     # what a plain frame takes: every door but the Trio's
PUZZLE = dict(
    start="hall", goal="exit", names={**ajarmap.NAMES, **ajarmap.trio_names(1)}, complete=True, home_frame=ajarmap.HOME,
    trio_rule="next",
    walk=[("hall", "dark"), ("dark", "hall"),
          ("hall", "ring"), ("ring", "hall"),                               # the way to the ring bench
          ("store", "strong", "e"), ("strong", "store", "e"),               # the strongroom's steel door, which RETURN opens
          ("hall", "range", "a"), ("range", "hall", "a"),                   # the steel door the target opens
          ("far", "range"),                                                 # the pit, and its steps
          ("range", "cellA", "b"), ("cellA", "range", "b"),                 # the steel doors the sensor opens
          ("range", "cellB", "b"), ("cellB", "range", "b"),
          ("cellB", "store", "c"), ("store", "cellB", "c"),                 # the steel door the cell's own sensor opens
          ("hall", "night", "12d"), ("night", "hall", "d")],                # locks 1 and 2, and the steel door VIOLET's target opens
    keys={"1": "far", "2": "cellA"},
    frames={101: "hall", 102: "hall", 103: "hall", 104: "dark", 105: "range", ajarmap.HOME: "night",
            106: "ring", 107: "ring", 109: "hall"},
    only={ajarmap.HOME: VIOLET, 104: (LEAF_A, LEAF_B),
          109: (I,), 106: (II, III), 107: (II, III),                        # the black frames
          **{f: NOT_LEAVES for f in (101, 102, 103, 105)}},
    doors={
        RED: dict(home="far", lean="range"),
        GREEN: dict(home="cellA", lean="hall", barred=True),
        BLUE: dict(home="cellB", lean="range", barred=True),
        VIOLET: dict(home="night", lean="strong"),
        **ajarmap.leaves(TEAL, "hall", "hall"),
        **ajarmap.trio_leaves(1, "ring", "ring", "ring"),
    },
    sights={
        "a": dict(through=GREEN, say="shoot the target through GREEN"),
        "b": dict(at="range", say="fire the emitter: the beam is on the sensor",
                  lines=[{RED: (r,), x: (f,), y: (104,)} for r, f in FACING for x, y in ((LEAF_A, LEAF_B), (LEAF_B, LEAF_A))]),
        "c": dict(at="range", say="fire the emitter: the beam is on the sensor in BLUE's cell",
                  lines=[{RED: (r,), BLUE: (f,)} for r, f in FACING]),
        "d": dict(through=VIOLET, say="shoot the target in the night room through VIOLET"),
        "e": dict(at="range", say="fire the emitter: the beam goes round the ring and comes home onto RETURN",
                  lines=[{RED: (103,), I: (109,), II: (106, 107), III: (106, 107)}]),
    },
)
I1.m = _theirs

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
