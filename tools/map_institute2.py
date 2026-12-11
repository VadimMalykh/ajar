"""Act 2, level 2: "Going Up" (MAP12). It wears MAP11's look (AJAR_INSTITUTE).

The institute's goods wing: three floors round one lift shaft, and no stairs.
One new thing, the moving room (ajarmap.lift_button, src/zscript/lift.zs):
a door that opens onto the lift car opens onto whichever floor the car is at.

Places. The loading hall (ground; the start; RED; one frame), the car (one
frame, and RED's far side), the workshops (first floor, west of the shaft;
GREEN, a TEAL leaf; no frame), the winding room (top floor, north; key 1;
no frame), and beyond its door with locks 1 and 2 the night room, whose
brass frame takes any door; only VIOLET hung there makes the way out (since
2026-12-10, PLAN.md "The way out's brass frame takes any door"; until then
it took VIOLET only). The car's own panel is torn out: it is sent
from the landings (the hall and the workshops: ground and first), and from
the dispatcher's booth, which alone can send it to the top. The booth is
walled up behind glass on the first floor; the other TEAL leaf hangs in its
frame, which takes a TEAL leaf and nothing else. The battery room (GREEN's
far side; key 2) has no way in but GREEN. The store (VIOLET; two frames) is
sunk off the hall behind lock 1: a drop in, and a hole and steps out that
no door fits. From the top a gap drops to the workshops, and from the
workshops one to the hall: the way up is the lift.

So: RED in the hall's frame, send the car up, and through RED: the first
floor. The leaf in the car's frame: the booth opens onto the car, wherever
it has just been sent. Key 1 at the top, key 2 by GREEN, VIOLET out of the
store by RED hung down there (it opens onto the car), and from the car by
the leaf to the booth, the top button, and back: the top, with VIOLET.

The fitters' test bay (2026-12-11; PLAN.md, "MAP12: the Trio's test bay"):
the BLACK trio met simply, off the workshops by a squeeze (TEST BAY). Two
leaves are mounted, bolted to black frames: I in the bay, II in a sample
room behind glass; the third, leaning in the sample room, is to fit in the
black frame of a pit off the bay, beside YELLOW and a door stand. Hung, the
three make a ring one way, and YELLOW in the sample room's plain frame
reaches the strongroom behind a second pane, with key 3: the night room's
door has three locks. The bay is proved by a PUZZLE of its own (PUZZLES):
nothing but empty hands passes its squeeze, so it does not mix with the
lift's.

Secret: none yet.
"""
import ajarmap
import map_institute1 as I1
from ajarmap import RED, GREEN, YELLOW, VIOLET, TEAL, far_id, trio_key
from map_institute1 import T, dress, tint, over, named, hang, things, frame, LOOK, FACES
from map_institute1 import ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS
from udmf import Map, rect

m = Map()
# MAP11's helpers draw on the map `m` of their own module: for as long as
# this file runs that is this map (put back at the end). Names over ways and
# locked doors' faces go into MAP11's SIGNS and FACES, which gfx.py draws.
_theirs, I1.m = I1.m, m
if LOOK:
    import gfx_institute
    m.align |= gfx_institute.ALIGNED
Z1, Z2 = 192, 384                           # the first floor, the top
H = 256                                     # every room's height but those named
PALE, RUST, COLD, STEEL, DIM, PAPER = 0xDCE8DC, 0xE8C8B0, 0xA8C0D8, 0xC8D0E0, 0xB0B8C8, 0xF0E4C8
B0, B1, B2 = 711, 713, 715                  # thing ids of the buttons: the hall's two, the workshops', the booth's three
STAND = 321                                 # the test bay's door stand, in the pit (its tid)
# The test bay's own pictures, drawn by gfx_institute2.bay12 in each look: {tag: (wall, shift, what)}, `what` a numeral
# and a word for a black frame's plate (over its mouth), or the words over the squeeze (TEST BAY, on two lines)
PLATES = {}


def box(base, height, top="BT", side=None, **k):
    return dict(I1.box(height, top, side, **k), floor=base + height)


def solid(base, part, height=H):            # to the ceiling: a pillar, a stack, a tank, the winding engine
    return dict(floor=base + height, **dress(side=part))


def way_in(x1, y1, x2, y2, floor):
    """A landing: at any other stop of the car it is a wall."""
    m.sector(rect(x1, y1, x2, y2), floor=floor, ceil=floor + 112, light=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")


def button(a, b, n, tid, at):
    ajarmap.lift_button(m, a, b, (0, Z1, Z2)[n], tid, at, tex=f"AJLB{n}", foot=True)


def locked(a, b, out, floor, keys, line_id, near, far, words, **k):
    """A locked room door between the rooms whose walls are `near` and `far`."""
    ajarmap.roomdoor(m, a, b, out, floor, keys=keys, line_id=line_id, **k)
    if LOOK:
        c, d = I1._far(a, b, out)
        for (p, q), o, part, s in (((a, b), out, near, words), ((c, d), (-out[0], -out[1]), far, "")):
            key = (LOOK, part, I1._shift(p, q, o), keys, s)
            m.line(p, q, upper=FACES.setdefault(key, f"AJID{LOOK}{len(FACES):02d}"))


# --- the car and its three landings --------------------------------------------
m.sector(rect(-96, -96, 96, 96), ceil=128, light=200, color=tint(PAPER), id=ajarmap.LIFT,
         **dress(wall="EV", ftex="FE", ctex="KE"))
ajarmap.recess(m, (96, -80), (96, -16), (1, 0), 0, 110, far_id(RED), color=tint(PAPER), tag=ajarmap.LIFT)
ajarmap.recess(m, (96, 16), (96, 80), (1, 0), 0, far_id(RED), 101, far_colour=RED, color=tint(PAPER), tag=ajarmap.LIFT)
m.cut((48, -96), (80, -96))
m.line((48, -96), (80, -96), mid="AJLBX", exact=True, dontpegbottom=True)        # its own panel: torn out
way_in(-48, -128, 48, -96, 0)
way_in(-128, -48, -96, 48, Z1)
way_in(-48, 96, 48, 128, Z2)

# --- the loading hall (ground) ----------------------------------------------------
ajarmap.fitted(m, (-448, -832, 448, -128), [
    ((-336, -624, -208, -496), box(0, 64)), ((192, -656, 320, -528), box(0, 96)),
    ((208, -400, 336, -336), box(0, 48)), ((-304, -336, -240, -272), box(0, 48)),
], floor=0, ceil=H, light=190, color=tint(STEEL), **dress(wall="EX", ftex="FE", ctex="KE"))
over((-48, -128), (48, -128), "EX")
named((-48, -128), (48, -128), (0, 1), "EX", "LIFT", oh=112)
button((-112, -128), (-80, -128), 0, B0, (-96, -176))
button((80, -128), (112, -128), 1, B0 + 1, (96, -176))
frame((-448, -512), (-448, -448), (-1, 0), 101, STEEL)
hang((-448, -768), (-448, -704), "WS")
hang((448, -768), (448, -704), "WS")
hang((-64, -832), (64, -832), "CP")

# --- the store, sunk off the hall behind lock 1: a drop in, steps and a hole out ----
# The steps are in the store, under its own ceiling, and the hole is at the upper floor's height. (Until 2026-11-23
# the hole was at the store's floor with the steps beyond it: the hole's ceiling, 64 over the store's floor, was
# then over whoever stood on the first step, 21 up, and the way was shut in both directions. mapcheck's LINTEL.)
SUNK = -64
ajarmap.fitted(m, (464, -704, 896, -272), [
    ((464, -544, 528, -416), dict(floor=0)),                                 # the ledge inside the door
    ((656, -560, 720, -400), solid(SUNK, "SK")),                             # a stack
    ((560, -320, 608, -304), dict(floor=SUNK + 21)),                         # three steps up to the hole
    ((560, -304, 608, -288), dict(floor=SUNK + 42)),
    ((560, -288, 608, -272), dict(floor=0)),
], floor=SUNK, ceil=SUNK + H, light=150, color=tint(DIM), **dress(wall="AR", ftex="FR", ctex="KA"))
locked((448, -512), (448, -448), (1, 0), 0, "1", 302, "EX", "AR", "STORE")
frame((896, -640), (896, -576), (1, 0), 107, DIM, SUNK)
frame((896, -432), (896, -368), (1, 0), 109, DIM, SUNK)                      # two: hands can be emptied down here
hang((704, -704), (832, -704), "CI")
I1.squeeze((560, -272), (608, -272), (0, 1), 0, "AR", "AR")
m.sector(rect(560, -256, 608, -208), ceil=128, light=140, **dress(wall="AR", ftex="FR", ctex="KA"))
m.sector(rect(464, -208, 608, -144), ceil=128, light=150, color=tint(DIM), **dress(wall="AR", ftex="FR", ctex="KA"))
ajarmap.opening(m, (448, -208), (448, -144), (1, 0), 0, color=tint(STEEL))
over((448, -208), (448, -144), "EX")

# --- the workshops (first floor, west of the shaft) ------------------------------------
ajarmap.fitted(m, (-1024, -96, -128, 608), [
    ((-800, 64, -672, 192), box(Z1, 48)), ((-480, 288, -352, 416), box(Z1, 64)),
    ((-896, 416, -832, 480), box(Z1, 96)), ((-416, 0, -288, 64), box(Z1, 48)),
], floor=Z1, ceil=Z1 + H, light=180, color=tint(RUST), **dress(wall="LA", ftex="FA", ctex="KA"))
over((-128, -48), (-128, 48), "LA")
named((-128, -48), (-128, 48), (1, 0), "LA", "LIFT", oh=112)
button((-128, 64), (-128, 96), 1, B1, (-176, 80))
button((-128, 112), (-128, 144), 0, B1 + 1, (-176, 128))
# the gap: from the workshops down into the hall, and not back
m.sector(rect(-400, -128, -272, -96), floor=Z1, ceil=Z1 + 112, light=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
over((-400, -96), (-272, -96), "LA")
over((-400, -128), (-272, -128), "EX")
hang((-640, -96), (-512, -96), "BB")
hang((-320, 608), (-192, 608), "CB")

# --- the dispatcher's booth: walled up, behind glass; its frame takes a TEAL leaf only --
m.sector(rect(-1216, 160, -1040, 352), floor=Z1, ceil=Z1 + 160, light=180, color=tint(PAPER),
         **dress(wall="CK", ftex="FC", ctex="KC"))
m.sector(rect(-1040, 192, -1024, 320), floor=Z1 + 40, ceil=Z1 + 104, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
m.line((-1024, 192), (-1024, 320), mid="AJWIN", midboth=True, blocking=True)
over((-1024, 192), (-1024, 320), "LA")
over((-1040, 192), (-1040, 320), "CK")
ajarmap.recess(m, (-1216, 224), (-1216, 288), (-1, 0), Z1, 106, far_id(RED), color=tint(PAPER), home=TEAL, only=3)
button((-1200, 352), (-1168, 352), 0, B2, (-1184, 312))
button((-1152, 352), (-1120, 352), 1, B2 + 1, (-1136, 312))
button((-1104, 352), (-1072, 352), 2, B2 + 2, (-1088, 312))

# --- the battery room: GREEN's far side, and no other way in ------------------------------
ajarmap.fitted(m, (-1600, -640, -1216, -256), [
    ((-1504, -544, -1440, -480), solid(0, "TK", 192)), ((-1376, -416, -1312, -352), solid(0, "TK", 192)),
], floor=0, ceil=192, light=120, color=tint(COLD), **dress(wall="PU", ftex="FP", ctex="KP"))
ajarmap.recess(m, (-1216, -480), (-1216, -416), (1, 0), 0, far_id(GREEN), 101, far_colour=GREEN, color=tint(COLD))
hang((-1472, -256), (-1344, -256), "GA")

# --- the winding room (top floor, north of the shaft) --------------------------------------
PLATFORM = box(Z2, 64, "PT", "PS")
ajarmap.fitted(m, (-112, 128, 912, 896), [
    ((336, 448, 464, 576), solid(Z2, "MC")),                                 # the winding engine
    ((112, 320, 176, 384), solid(Z2, "PI")), ((624, 320, 688, 384), solid(Z2, "PI")),
    ((112, 640, 176, 704), solid(Z2, "PI")), ((624, 640, 688, 704), solid(Z2, "PI")),
    ((784, 128, 912, 256), PLATFORM), ((784, 768, 912, 896), PLATFORM), ((-112, 768, 16, 896), PLATFORM),
], floor=Z2, ceil=Z2 + H, light=200, color=tint(PALE), **dress(wall="LB", ftex="FL", ctex="KL"))
over((-48, 128), (48, 128), "LB")
named((-48, 128), (48, 128), (0, -1), "LB", "LIFT", oh=112)
hang((912, 448), (912, 576), "NB")
# the gap: from the top down into the workshops, and not back
m.sector(rect(-128, 400, -112, 528), floor=Z2, ceil=Z2 + 112, light=176, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
over((-112, 400), (-112, 528), "LB")
over((-128, 400), (-128, 528), "LA")
# the door with locks 1, 2 and 3 (3: the test bay's, since 2026-12-11), and beyond it the night room
m.sector(rect(336, 912, 464, 992), floor=Z2, ceil=Z2 + 160, light=150, color=tint(STEEL),
         **dress(wall="EV", ftex="FE", ctex="KE"))
locked((368, 896), (432, 896), (0, 1), Z2, "123", 301, "LB", "EV", "WAY OUT", free_inside=True)
ajarmap.way_home(m, 240, 992, VIOLET, floor=Z2)       # (plain brass: any door hangs there; VIOLET makes the way out)

# --- the fitters' test bay (first floor, north of the workshops): the BLACK trio met simply ------------------------
# The bay (x -800..-416, y 624..944): leaf I mounted in black frame 111 in its west wall; north of it behind two panes
# the sample room (leaf II mounted in 112, the plain frame 114, leaf III leaning) and the strongroom (YELLOW's far
# side, key 3 on a plinth); east of it, 96 down, the pit (black frame 113, YELLOW, the stand), whose steps go up a
# passage to a hole back into the bay. Nothing comes in but empty hands, and no monster.
BAY, PIT_Z = (-800, 624, -416, 944), Z1 - 96
SAMPLE, STRONG = (-800, 960, -560, 1216), (-544, 960, -416, 1120)
PIT, PASSAGE = (-416, 704, -192, 944), (-400, 624, -208, 688)
BAY_LOOK = dict(color=tint(STEEL), **dress(wall="EV", ftex="FE", ctex="KE"))
PIT_LOOK = dict(color=tint(DIM), **dress(wall="AR", ftex="FR", ctex="KA"))


def plate(a, b, out, part, tag, what):
    """In a look: over the frame a-b, seen looking `out`, its plate (gfx_institute2.bay12)."""
    if LOOK:
        PLATES[tag] = (part, I1._shift(a, b, out), what)
        m.line(a, b, upper=T(tag), dontpegtop=True)


def glass(x1, x2, near, far):
    """A pane in the bay's north wall (y 944..960), x1..x2, as the dispatcher's booth's: a sill, no way through."""
    m.sector(rect(x1, 944, x2, 960), floor=Z1 + 40, ceil=Z1 + 104, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.line((x1, 944), (x2, 944), mid="AJWIN", midboth=True, blocking=True)
    over((x1, 944), (x2, 944), near)
    over((x1, 960), (x2, 960), far)


ajarmap.fitted(m, BAY, [
    ((-800, 624, -688, 672), box(Z1, 48)),                                   # the workbench, against the south wall
    ((-624, 912, -528, 944), box(Z1, 32, "TT", "TS")),                       # the trestle, between the panes
], floor=Z1, ceil=Z1 + 160, light=180, **BAY_LOOK)
# the way in from the workshops: empty hands only, and no monster
I1.squeeze((-584, 608), (-536, 608), (0, 1), Z1, "LA", "EV")
if LOOK:
    PLATES["XS"] = ("LA", I1._shift((-584, 608), (-536, 608), (0, 1)), "TEST\nBAY")
    m.line((-584, 608), (-536, 608), upper=T("XS"), dontpegtop=True)
# leaf I's black frame, in the west wall
ajarmap.black_frame(m, (-800, 816), (-800, 880), (-1, 0), Z1, 111, (1,), color=tint(STEEL))
plate((-800, 816), (-800, 880), (-1, 0), "EV", "XD", (1, "FITTED"))
glass(-768, -640, "EV", "CK")                                                # onto the sample room
glass(-512, -448, "EV", "EV")                                                # onto the strongroom

# the sample room: no way in on foot
m.sector(rect(*SAMPLE), floor=Z1, ceil=Z1 + 160, light=180, color=tint(PAPER), **dress(wall="CK", ftex="FC", ctex="KC"))
ajarmap.black_frame(m, (-752, 1216), (-688, 1216), (0, 1), Z1, 112, (2,), color=tint(PAPER))
plate((-752, 1216), (-688, 1216), (0, 1), "CK", "XE", (2, "FITTED"))
frame((-800, 1040), (-800, 1104), (-1, 0), 114, PAPER, Z1)                    # a plain frame: YELLOW's

# the strongroom: YELLOW's far side, key 3 on a plinth, seen through the pane
ajarmap.fitted(m, STRONG, [
    ((-496, 1024, -464, 1056), box(Z1, 48)),                                 # the plinth
], floor=Z1, ceil=Z1 + 160, light=168, **BAY_LOOK)
ajarmap.recess(m, (-512, 1120), (-448, 1120), (0, 1), Z1, far_id(YELLOW), 101, far_colour=YELLOW, color=tint(STEEL))

# the pit: a drop from the bay, 96 down; black frame 113 for leaf III, YELLOW and the stand
m.sector(rect(*PIT), floor=PIT_Z, ceil=Z1 + 160, light=160, **PIT_LOOK)
over((-416, 704), (-416, 944), "AR")                                         # the bay's edge: the pit's wall under it
ajarmap.black_frame(m, (-192, 776), (-192, 840), (1, 0), PIT_Z, 113, (3,), color=tint(DIM))
plate((-192, 776), (-192, 840), (1, 0), "AR", "XF", (3, "TO FIT"))
ajarmap.stand(m, (-336, 944), (-208, 944), (0, 1), PIT_Z, STAND, ceil=Z1 + 160, **PIT_LOOK)
# out of the pit: into the passage by its south wall, four steps up west to a landing at the bay's floor, and the hole
# (no door fits) into the bay. The steps are under the passage's own ceiling; the landing is the hole's floor (LINTEL)
m.sector(rect(-272, 688, -208, 704), floor=PIT_Z, ceil=PIT_Z + 96, light=150, **PIT_LOOK)
ajarmap.fitted(m, PASSAGE, [
    ((-304, 624, -272, 688), dict(floor=PIT_Z + 24)), ((-336, 624, -304, 688), dict(floor=PIT_Z + 48)),
    ((-368, 624, -336, 688), dict(floor=PIT_Z + 72)), ((-400, 624, -368, 688), dict(floor=Z1)),
], floor=PIT_Z, ceil=Z1 + 96, light=150, **PIT_LOOK)
I1.squeeze((-400, 632), (-400, 680), (-1, 0), Z1, "AR", "EV")

# --- doors and keys ---------------------------------------------------------------------------
ajarmap.door(m, RED, -400, -300, angle=0)
ajarmap.door(m, GREEN, -200, -50, angle=180)
ajarmap.door(m, VIOLET, 850, -500, angle=180)
ajarmap.pair(m, TEAL, (-1190, 256, 0, 106), (-980, 560, 0))
ajarmap.key(m, 1, 744, 864)                                                  # at the foot of the far platform of the winding room
ajarmap.key(m, 2, -1560, -300)
# the test bay: leaves I and II mounted in their black frames, III leaning in the sample room; YELLOW in the pit
ajarmap.trio(m, (-780, 848, 0, 111), (-720, 1196, 270, 112), (-596, 1172, 270), mounted=(1, 2))
ajarmap.door(m, YELLOW, -376, 900, angle=270)
ajarmap.key(m, 3, -480, 1040)                                                # on the strongroom's plinth

# --- things: the loading hall -------------------------------------------------------------------
m.thing(0, -776, 1, angle=90)
m.thing(0, -700, 2001)                                                      # shotgun
things(2008, (-60, -700), (60, -700))
m.thing(380, -780, 2002)                                                    # chaingun
things(2048, (400, -700))
things(ZOMBIE, (-120, -420), (120, -420), (-380, -180), angle=270)
things(SERGEANT, (-272, -560), (256, -592), (380, -200), angle=270)         # two of them on crates
things(IMP, (0, -240), (-272, -304), (272, -368), (-400, -700), angle=270)
things(DEMON, (-100, -180), (100, -180), angle=270)
m.thing(390, -480, CHAINGUNNER, angle=180)
things(2011, (-400, -780), (-340, -780))
things(2012, (420, -160))
things(2049, (-420, -160))

# --- the workshops: the super shotgun by a bench (the bench is too tall to take it from) -----------
m.thing(-416, 260, 82)
things(2049, (-960, -40), (-180, 560))
things(2048, (-960, 20))
m.thing(-300, -50, 2018)                                                    # green armour
things(2012, (-180, 400), (-700, 560))
things(IMP, (-736, 128), (-864, 448), (-352, 32), (-600, 300), (-900, 100), angle=0)
things(DEMON, (-560, 80), (-560, 480), (-260, 250), angle=0)
things(SERGEANT, (-700, -40), (-240, 480), angle=0)
things(CHAINGUNNER, (-940, 300), (-420, 520), angle=0)
things(KNIGHT, (-760, 400), (-300, 180), angle=0)
m.thing(-900, -40, REVENANT, angle=0)

# --- the test bay: shells and a medikit; no monster in the bay, the pit, the sample room or the strongroom ------------
things(2049, (-760, 700))
things(2012, (-700, 700))

# --- the battery room: dark, and the plasma rifle -----------------------------------------------------
m.thing(-1400, -300, 2004)
things(17, (-1560, -600), (-1260, -600))
things(SPECTRE, (-1540, -400), (-1400, -580), (-1290, -300), angle=0)
m.thing(-1480, -340, KNIGHT, angle=0)
things(2012, (-1560, -480))

# --- the store ----------------------------------------------------------------------------------------
things(IMP, (600, -640), (780, -330), angle=180)
things(SOUL, (760, -620), (600, -340), angle=180)
m.thing(800, -480, KNIGHT, angle=180)
things(2049, (500, -650))
things(2046, (500, -320))
things(2012, (860, -310))

# --- the winding room ------------------------------------------------------------------------------------
m.thing(0, 220, 2019)                                                       # blue armour by the lift
m.thing(-60, 300, 2003)                                                     # rocket launcher
things(2046, (60, 300), (748, 148))
things(17, (240, 180), (-60, 600))
things(2049, (560, 180))
things(2012, (-60, 180), (240, 840), (720, 500), (500, 840))
m.thing(748, 192, 2013)                                                     # a soul sphere at the foot of a platform
things(MANCUBUS, (250, 512), (560, 512), angle=270)
things(REVENANT, (-48, 832), (840, 816), angle=270)                         # on the far platforms
things(IMP, (60, 420), (400, 320), (740, 420), (60, 700), (740, 700), (400, 700), angle=270)
things(KNIGHT, (240, 720), (560, 720), (400, 380), angle=270)
things(CACO, (240, 320), (560, 320), angle=270)
things(CHAINGUNNER, (840, 500), (-60, 500), angle=270)
m.thing(400, 800, BARON, angle=270)                                         # before the way out

# --- more of them, and what it takes: the level is a little bigger than MAP11 ---------------------------------
things(IMP, (-60, -560), (60, -560), angle=270)                             # the hall
things(DEMON, (0, -400), angle=270)
things(SERGEANT, (-400, -600), angle=0)
m.thing(-272, -272, 2012)
m.thing(-256, -320, 8)                                                      # a backpack on the low crate under the gap from the workshops
things(2049, (420, -800))
things(IMP, (-180, 300), (-960, 480), angle=0)                              # the workshops
things(SPECTRE, (-640, -40), (-500, 560), angle=0)
things(DEMON, (-860, 200), angle=0)
things(2048, (-180, -60))
things(2049, (-600, 180))
things(2046, (-960, 200))
things(2012, (-960, 120), (-420, 180))
m.thing(-700, 80, 2023)                                                    # berserk, at the edge of a bench
things(DEMON, (-1300, -560), (-1420, -440), angle=0)               # the battery room
things(2047, (-1260, -300), (-1260, -340))
things(IMP, (500, -480), angle=180)                                         # the store
things(DEMON, (600, -560), (780, -420), angle=180)
things(2012, (500, -600))
things(2049, (860, -660))
things(IMP, (-60, 640), (840, 320), (200, 610), (610, 610), angle=270)      # the winding room
things(KNIGHT, (400, 240), angle=270)
things(REVENANT, (240, 440), (560, 440), angle=270)
things(DEMON, (120, 220), (680, 220), angle=270)
m.thing(400, 640, CACO, angle=270)
things(2046, (-60, 240), (700, 840))
things(17, (700, 180))
things(2049, (100, 840), (840, 640))
things(2012, (560, 840), (-60, 420))
things(2049, (-420, -800), (300, 180))
things(17, (748, 236))

# --- ambushes ----------------------------------------------------------------------------------------------
# RED, taken: the hall
ajarmap.ambush(m, 10 + RED, IMP, (-200, -760), (200, -760), angle=90)
ajarmap.ambush(m, 10 + RED, SERGEANT, (-380, -420), (380, -420), angle=0, after=3)
# the leaf, taken: the workshops, round you
ajarmap.ambush(m, 10 + TEAL, SPECTRE, (-900, 380), (-760, 540), (-860, 250), angle=0)
ajarmap.ambush(m, 10 + TEAL, REVENANT, (-200, 100), (-200, 320), angle=180, after=4)
# key 1, at the top: cacodemons over the engine, then knights at the lift
ajarmap.ambush(m, 1, CACO, (250, 250), (560, 250), (400, 650), angle=90)
ajarmap.ambush(m, 1, KNIGHT, (-40, 400), (60, 220), angle=90, after=4)
# key 2, in the battery room: the car arrives with company, and they come by whatever door opens onto it
ajarmap.ambush(m, 2, DEMON, (-44, -44), (44, 44), angle=180)
ajarmap.ambush(m, 2, IMP, (-1300, -480), (-1560, -540), angle=0, after=2)
# VIOLET, taken: the store
ajarmap.ambush(m, 10 + VIOLET, SPECTRE, (600, -480), (780, -640), angle=0)
ajarmap.ambush(m, 10 + VIOLET, REVENANT, (780, -320), angle=180, after=3)
# key 3, in the test bay's strongroom: imps outside the squeeze, then a Hell knight
ajarmap.ambush(m, 3, IMP, (-660, 520), (-560, 470), (-460, 500), angle=90)
ajarmap.ambush(m, 3, KNIGHT, (-760, 330), angle=45, after=3)

LEAF_A, LEAF_B = ajarmap.LEAVES[TEAL]
PUZZLE = dict(
    start="hall", goal="exit", names=ajarmap.NAMES, complete=True, home_frame=ajarmap.HOME,
    walk=[("top", "first"), ("first", "hall"),                              # the gaps
          ("hall", "store", "1"),                                           # the store's door, and the drop inside it
          ("store", "hall", "", "squeeze"), ("hall", "store", "", "squeeze"),   # the hole and the steps
          ("top", "night", "123"), ("night", "top"),
          ("first", "bay", "", "squeeze"), ("bay", "first", "", "squeeze")],     # the test bay (key 3): its own PUZZLE
    keys={"1": "top", "2": "battery", "3": "bay"},
    frames={101: "hall", 110: "car", 106: "booth", 107: "store", 109: "store", ajarmap.HOME: "night"},
    only={106: (LEAF_A, LEAF_B)},             # (the brass frame HOME takes any door since 2026-12-10: tools/frame_survey.py)
    doors={
        RED: dict(home="car", lean="hall"),
        GREEN: dict(home="battery", lean="first"),
        VIOLET: dict(home="night", lean="store"),
        **ajarmap.leaves(TEAL, 106, "first"),
    },
    lift=dict(car="car", floors=["hall", "first", "top"],
              buttons={"hall": (0, 1), "first": (0, 1), "booth": (0, 1, 2)}),
)
# The test bay, proved by itself (tools/build.py proves each of PUZZLES beside PUZZLE): a stand and a Trio are not
# modelled with a lift, and nothing but empty hands passes its squeeze, so the two do not mix. From the workshops
# ("first") to "out", which key 3 opens. Leaves I and II mounted (stays), each black frame its own leaf (only), the
# plain frame 114 YELLOW's (the only door that reaches it); the stand: without it, YELLOW lifted before a leaf hangs in
# the pit fills the hands there for good.
I, II, III = (trio_key(1, i) for i in (1, 2, 3))
BAY_PUZZLE = dict(
    start="first", goal="out", complete=True, trio_rule="next", names={**ajarmap.NAMES, **ajarmap.trio_names(1)},
    walk=[("first", "bay", "", "squeeze"), ("bay", "first", "", "squeeze"),   # TEST BAY
          ("bay", "pit"), ("pit", "bay", "", "squeeze"),                    # the drop; the steps and the hole
          ("first", "out", "3")],
    keys={"3": "strong"},
    frames={111: "bay", 112: "sample", 113: "pit", 114: "sample"},
    only={111: (I,), 112: (II,), 113: (III,), 114: (YELLOW,)},
    stays={111: I, 112: II},
    stands={STAND: "pit"},
    doors={YELLOW: dict(home="strong", lean="pit"), **ajarmap.trio_leaves(1, 111, 112, "sample")},
)
PUZZLES = {"bay": BAY_PUZZLE}
I1.m = _theirs

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
