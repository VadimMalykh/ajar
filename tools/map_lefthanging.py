"""Act 3, level 4: "Left Hanging" (MAP24). PLAN.md, "MAP24 "Left Hanging": the
first version, as decided" and "... the first playable version", since
2026-12-04 "MAP24: the first door is found NOW and left BEFORE", and since
2026-12-05 "MAP24: found in any pier, the string moved by hand, a clean night
room"; the labs: "The three times lab", "The old door lab".

The endurance wing three times (tools/ajarthen.py, Times(before=True, old=True);
src/zscript/then.zs): NOW (the ruin), THEN (the 1960s, the doors on test), THEN
= NOW + (0, 8192), and BEFORE (ten years before THEN, the wing's site under the
sky), BEFORE = NOW + (0, 16384). Their dressing is tools/look24.py's (MIX: BEFORE
look 2, THEN and NOW look 4; AJAR_LOOK24=0 the plain level). A colour door hung at
an earlier time is an old door in the same frame at every later time.

In short, as built 2026-12-04: GREEN hangs NOW in 101 at the start (room A's
north wall, in line with the start); room A's mouth is always open; the brass
door (no lock) stands behind a plug that is the wall until a colour door hangs
BEFORE in 141; BEFORE, room A's plot is railed off, its gate (keys 1 and 2, both
sides) where the mouth will be; frames 121 and 141 refuse the ten-year door.

Four doors: the clocked door (NOW and THEN; leans in the lobby NOW), the ten-year
door (THEN and BEFORE; hangs on test in 122 / 142 at the start), GREEN (hangs NOW
in frame 101, room A's doorway, at the start: PLAN.md, "MAP24: the first door is
found NOW and left BEFORE", 2026-12-04; until then it hung BEFORE in 141 from the
start) and BLUE (leans in the night room NOW).

One history (2026-12-23, PLAN.md "MAP24 and the story: one history"): the Institute
studies doors THEN and NOW from the first tic, so what it knows hangs from the first
tic (the lobby's painting and plan, the frames' letters, record C, bay C's card and
maker's plate, the pattern plate at frame A). What the door itself leaves follows it:
frame A's own (the card over it, record A, the plate THE FIRST DOOR, the watchers;
BEFORE pier A's tag and the brass pier) and all of play (the cause 11: the plug, the
brass door, the last fight) a colour door hung BEFORE in 141; pier C's, D's, E's own
fitters' tag BEFORE and the card beside its frame THEN and NOW that pier's.
Such a part: a side with the UDMF user fields user_h1<part> and user_h2<part> (top,
mid, bot: the texture that part shows without its door and with it), a sector with
user_h1floor, user_h2floor, user_h1ceil, user_h2ceil, a decor thing with args[2] 1
(there with its door only); which frames it follows, user_hby<part> (decor args[3]:
a mask, BY; none: 141's); map24.zs (AjarLeftHanging.ShowMarks) sets them.
BEFORE a builders' board on the site says what the wing is for: clocks (SITE_BOARD).
GREEN's far side: NOW the sump, THEN the store, BEFORE the old building's cellar.
BLUE's: NOW the night room's west end, THEN the sealed store at its place, BEFORE
a sealed trial pit in yard A.

The way out is built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years
ago"): behind the brass door a vestibule with BLUE leaning in it and a hatch
(ajarmap.squeeze, empty hands only) into the night room, ajarmap.way_home, one
clean room since 2026-12-05 (until then a grille across its middle): BLUE's far
side in its west end, behind a pane of glass in its mouth since 2026-12-11
(way_home(grille="glass"), MAP26's: through BLUE hung anywhere NOW he comes out
behind it, sees the room and goes no further), the brass frame 106 in its east
end, plain brass that takes any door since 2026-12-11 (BLUE's alone, inlaid
BLUE, until then; PLAN.md, "The way out's brass frame with a pane: MAP24
(built 2026-12-11)"). Its twins stay BLUE's alone, inlaid: 126 THEN in
the sealed store, 146 BEFORE a brass pier standing free in yard A. BLUE hung
BEFORE in 146 is old BLUE in 126 and 106: the room opens onto itself
(AjarHandler.ComeHome) and walking into either end ends the level (the pane,
walked into, as the other mouth crossed); BLUE taken down again BEFORE, it
shuts again.

Places (NOW's coordinates; x east, y north):
  lobby    (0, 0, 640, 512) the start; frame 105 (B) in its west wall (no BEFORE);
           the clocked door leaning; in its north wall room A's mouth (256..384),
           open at all times (since 2026-12-04)
  room A   (128, 528, 512, 912) THEN and NOW, the test room: frame 101 / 121 (A)
           in its north wall (GREEN in 101 at the start), under the notice ON TEST.
           DO NOT REMOVE. while a door hangs BEFORE in 141; NOW the brass door in its north wall behind a plug (432..496,
           912..928) that is the wall while the cause 11 is 0 and open while it is
           1 (it waits for anything standing in it), the door without a lock, and
           behind it the vestibule, an L (the column 432..496 × 944..976 and,
           east of it, 496..576 × 928..976 and 512..576 × 912..928), BLUE
           leaning against its east wall, the hatch (440..488, 976..992) in its
           north side. BEFORE the plot of room
           A, railed off, its gate at the mouth's place (keys 1 and 2, both ways)
  night room (368, 992, 688, 1248) NOW: way_home, one clean room (2026-12-05);
           BLUE's far side 202 in its west wall behind a pane of glass (since
           2026-12-11), a grate before the pane (an outfall; the far side's recess
           behind it is the same outfall); the hatch from the vestibule in its
           south wall; the brass frame 106 (plain, any door) in its east wall. THEN on the same spot the programme's store, sealed (shelves;
           BLUE's far side 222 west, frame 126 east); BEFORE yard A there: the
           trial pit (368, 1040, 576, 1216), 160 deep behind railings, BLUE's far
           side 242 in its west wall, and the pier of frame 146 at x 688
  hall     (640, 0, 2048, 384): bay C (704, 384, 960, 576) off its north side with
           frame 102 / 122 (the test rig THEN); the sump's landing (NOW) or the
           store's wall (THEN) at x 1024..1600; the wet bay E (1664, 384, 1920,
           768) five steps down, 120 under the hall, frame 103 / 123 in its north
           wall: NOW the cistern (filled 96 deep by the valve THEN), THEN the dry
           pump bay; the strongroom's blank wall on its south side (x 1536..2048)
  sump / store (1024, 384, 1600, 1024): NOW the store's floor fallen in, a landing
           at the hall's level along its south side, a broken stair down the west
           side to the bottom 128 under the hall, GREEN's far side 203 in the
           bottom's north wall, and across the pit the ledge (1440, 864, 1600,
           1024) 112 over the bottom with key 2, 352 from the stair and 416 from
           the landing; a basin (96 deep when joined by old GREEN to the full
           cistern: the ledge then 16 over the water). THEN the store, locked for
           the night, its only way in GREEN's far side 223: the chaingun
  strongroom (1536, -512, 2048, -16): no way in but frame 104 / 124 in its south
           wall. NOW key 1 and the plasma rifle; THEN the megasphere (a secret)
  hoist bay (2048, 0, 2432, 384) off the hall's east end: a stair up to its top
           (2048, 384, 2176, 512) at 80, the hoist's shaft (2176, 384, 2304, 512),
           the gallery (2304, 384, 2560, 704) at 128 beyond it. The landing in the
           shaft is up (104: two steps of 24, top to deck to gallery) THEN and NOW
           only while the hoist was left up BEFORE; down (16) the gallery is 48 over
           the stair's top across the shaft, and the way back a drop. THEN the valve's lever on the gallery's east wall; NOW
           the rocket launcher (a secret)
  the site BEFORE: yard A (-192, -384, 1024, 1216) with frame 141 standing free
           in its pier, inside the railed plot (empty at the start), and pier 142; yard B (1600, -704, 2624,
           1216) with piers 143 and 144 (the strongroom's ground) and the hoist
           (its platform where the landing will be, its lever on a pier where the
           hoist bay's east wall will stand). Between them the old building
           (1024, 384, 1600, 1216: its cellar, GREEN's far side 243, inside) and
           the dig (1024, -384, 1600, 384) behind railings: no way across, in sight
Water (water.zs): the cistern NOW (held by the valve), the sump (a basin), and an
outfall before every other frame NOW (the test room's, the lobby's, bay C's, the
strongroom's), so that the sump's water runs out through an old GREEN hung there;
and before BLUE's far side in the night room, so that the cistern runs out there
through an old BLUE in 103.
The checks: src/zscript/map24.zs (MODE=1..3 tools/smoke.sh).
"""
import math

import ajarmap
import ajarthen
import ajarwater as W
import budget
import gfx_lefthanging as G
import map_institute1 as I1
import puzzle24
from ajarmap import BLUE, GREEN
from ajarthen import Times, Part, NOW, THEN, BEFORE, THEN_ID, heights
from udmf import Map, rect

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are

OFF = (0, 8192)                             # THEN north of NOW, BEFORE north of THEN
t = Times(m, off=OFF, at=(1024, 200), before=True, old=True)

CO, LA, AR, LB = Part("CO"), Part("LA"), Part("AR"), Part("LB")
FL, FC, FA, FR = Part("FL"), Part("FC"), Part("FA"), Part("FR")
KL, KC, KA = Part("KL"), Part("KC"), Part("KA")
TRIM, TRIMF = "AJTRIM", "AJTRIMF"
GRATE = "AJGRATE"                           # an outfall's grate before its frame (NOW)
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True)    # BEFORE: the dig's railings
H = 256
LATER = (NOW, THEN)

ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE = 3004, 9, 3001, 3002, 58
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, VILE, PAIN = 65, 69, 3003, 66, 3006, 3005, 67, 64, 71

# tags, tids, causes (map24.zs has the same)
PLUG_TAG, HOIST_TAG = 2401, 2402            # the plug before the brass door (NOW; until 2026-12-04 the test room's
                                            # mouth, THEN and NOW); the hoist's landing (all times)
CISTERN, SUMP = 2410, 2411                  # NOW's basins
OUT_A, OUT_B, OUT_C, OUT_D = 2412, 2413, 2414, 2415     # NOW's outfalls: before 101, 105, 102, 104
OUT_E = 2416                                # THEN's outfall: the pump bay, before 123 (the pumps run THEN)
OUT_N = 2417                                # NOW's outfall in the night room, before BLUE's far side 202
MOUTH, HOIST, VALVE = 11, 12, 13            # the causes' tids: the plug follows 141; the hoist BEFORE;
                                            # the valve THEN
# the second version (PLAN.md, "MAP24 "Left Hanging": the second version, as decided"): the alcove entered (a cause
# NOW the level's script sets, for the cacodemon's ambush); the belt THEN; the heap NOW (follows 123, gated by the
# belt, colour GREEN); the string line BEFORE
ALCOVE, BELT_RUN, HEAP, LINE = 14, 15, 16, 17
COMPANY = 18                                # THEN: set when he first stands THEN (map24.zs), for the hall's first company
HEAP_TAG, LINE_TAG = 2403, 2404             # the heap's sectors NOW (in the cistern and in the sump); the partitions
BELT_T = ajarmap.BELT_TAG + 24              # the belt THEN (and 123's recess and the grate before it)
BRASS_LINE = 2490                           # the brass door's mouth behind the plug (the tests)
BRASS_LEAF = 2418                           # its leaf (only so that mapcheck knows it for a door)
GATE_LINE = 2491                            # BEFORE: the plot's gate (its line: map24.zs, the tests)
A_FRAME = 141
HOME_N = puzzle24.HOME                      # 106: the night room's brass frame (any door); 126 THEN, 146 BEFORE (BLUE's alone)
# What a part that follows a door left BEFORE follows (2026-12-05; PLAN.md, "MAP24: found in any pier, the string moved
# by hand, a clean night room"): a mask of BEFORE's frames, bit k for frame 141 + k; the part shows its second texture
# while a colour door (GREEN or BLUE) hangs BEFORE in any frame of its mask, its first otherwise (map24.zs, the UDMF
# field user_hby<part> of a side, user_hby<plane> of a sector, args[3] of a decor thing). Without one: frame A's, 141
# (the cause 11: the card over frame A, record A, the brass door, the last fight)
BY = dict(A=1, C=2, E=4, D=8)


def fit(c, box, features, **base):
    """The room `box` cut along every feature's edges; a feature's changes (later ones win), or None: no
    sector there."""
    xs = sorted({box[0], box[2]} | {v for r, _ in features for v in (r[0], r[2])})
    ys = sorted({box[1], box[3]} | {v for r, _ in features for v in (r[1], r[3])})
    for x1, x2 in zip(xs, xs[1:]):
        for y1, y2 in zip(ys, ys[1:]):
            props, there = dict(base), True
            for (a, b, cc, d), change in features:
                if a <= x1 and x2 <= cc and b <= y1 and y2 <= d:
                    there = change is not None
                    if change:
                        props.update(change)
            if there:
                c.room((x1, y1, x2, y2), **props)


OVER = dict(dontpegtop=True)                # the wall over a way through: laid from the ceiling, as the wall beside it
PIERS = []          # BEFORE: what stands in the yards, (x1, y1, x2, y2) in NOW's coordinates


def pier(a, b, out):
    """BEFORE: a frame's pier, 16 of jamb either side, 16 behind its stub (as the labs')."""
    d = ajarmap.DEPTH + ajarmap.STUB + 16
    xs, ys = (a[0], b[0], a[0] + out[0] * d, b[0] + out[0] * d), (a[1], b[1], a[1] + out[1] * d, b[1] + out[1] * d)
    x1, x2, y1, y2 = min(xs), max(xs), min(ys), max(ys)
    if out[1]:
        x1, x2 = x1 - 16, x2 + 16
    else:
        y1, y2 = y1 - 16, y2 + 16
    PIERS.append((x1, y1, x2, y2))


def wet(tags, when):
    """A recess's basin tag at `when`. In a basin that fills (not an outfall, never wet while the door shows) its stub is dry
    but for the 1 behind the portal line: GLES drew the stub's water into the door (ajarmap.recess stub_dry; PLAN.md,
    "MAP20's stubs")."""
    if when not in tags:
        return {}
    return {"tag": tags[when], **({"stub_dry": True} if tags[when] in (CISTERN, SUMP) else {})}


def frame(a, b, out, n, wall, *, times=(NOW, THEN, BEFORE), floors=None, tags=None, only_at=None):
    """Frame n at `times` (n NOW, n + 20 THEN, n + 40 BEFORE), each its own floor (`floors` {time: z}) and
    recess tag (`tags`); the wall over its mouth the room's. BEFORE it stands in a pier, its mouth turned to
    face the yard (drawn before the yard round it, the use line would face into the recess), and it is the
    builders' doorway of new timber (ajarmap.RAW_FRAME; PLAN.md, "BEFORE's frames are builders' doorways, the
    pattern plate, the maker's plate", 2026-12-20): the Institute's frames are later copies of it."""
    floors, tags, only_at = floors or {}, tags or {}, only_at or {}
    for c in t.copies:
        if c.when not in times:
            continue
        others = [w for w in times if w != c.when]
        target = n + THEN_ID * (THEN if THEN in others else others[0])
        first = len(m.polys)
        c.frame(a, b, out, n, floors.get(c.when, 0), target=target, **wet(tags, c.when),
                **({"only": only_at[c.when]} if c.when in only_at else {}), **(ajarmap.RAW_FRAME if c.before else {}))
        if c.before:
            pier(a, b, out)
            a2, b2 = c.P(a), c.P(b)
            recess = next(i for i in range(first, len(m.polys)) if a2 in m.polys[i] and b2 in m.polys[i])
            m.line(a2, b2, back=recess)
        else:
            c.line(a, b, upper=wall, **OVER)


def far(a, b, out, colour, *, floors, tags=None):
    """A colour door's far side at every time, the same spot, each its own floor: line id 200 + colour NOW,
    + 20 THEN, + 40 BEFORE (Times.far, with a floor for each copy)."""
    tags = tags or {}
    for c in t.copies:
        other = t.copies[0 if c.then else 1]
        t.used(c.far_line(colour), f"far side {colour}")
        ajarmap.recess(m, c.P(a), c.P(b), out, floors[c.when], c.far_line(colour), other.far_line(colour),
                       far_colour=colour, **wet(tags, c.when))


# =================================================================================================================
# 1. THE LOBBY AND THE TEST ROOM (NOW and THEN)
# =================================================================================================================
LOBBY = (0, 0, 640, 512)
MOUTH_BOX = (256, 512, 384, 528)            # the test room's mouth: 128 wide, the wall's 16 deep
TEST = (128, 528, 512, 912)
FIRST = (288, 352)                          # the first frame 101 / 121 in the test room's north wall, in line with
                                            # the mouth and the start: the first sight of the level
BRASS = (432, 496)                          # NOW: the brass door in the same wall, east of it
PLUG = (BRASS[0], 912, BRASS[1], 928)       # NOW: the plug before it, in the wall's 16 (the door 16 further north)
PLOT = TEST                                 # BEFORE: room A's plot, railed off
GATE = MOUTH_BOX                            # BEFORE: its gate, where the mouth will be
GRATE_B = (16, 224, 48, 288)                # NOW: the outfall before 105
GRATE_A = (288, 864, 352, 912)              # NOW: ... before 101
LAMP_A = (256, 800, 384, 912)               # NOW: a working lamp over the first frame (a lit strip of ceiling)


def lobby(c):
    if c.before:
        return
    grate = [(GRATE_B, dict(ftex=GRATE, id=OUT_B))] if c.now else []
    fit(c, LOBBY, grate, floor=0, ceil=H, wall=LB, ftex=FL, ctex=KL)
    c.room(MOUTH_BOX, floor=0, ceil=128, wall=LB, ftex=FL, ctex=FL, light=c.light + (40 if c.now else 0))  # always open
    for y in (512, 528):
        c.line((MOUTH_BOX[0], y), (MOUTH_BOX[2], y), upper=LB, dontpegtop=True)
    lamp = [(LAMP_A, dict(ctex="TLITE6_4", light=208))] if c.now else []
    grate = [(GRATE_A, dict(ftex=GRATE, id=OUT_A))] if c.now else []
    fit(c, TEST, lamp + grate, floor=0, ceil=H, wall=LA, ftex=FA, ctex=KA, light=c.light + (24 if c.then else 40))


t.both(lobby)
frame((0, 288), (0, 224), (-1, 0), 105, LB, times=LATER, tags={NOW: OUT_B})
# frame A: 121 and 141 refuse the ten-year door (2026-12-04: hung in 121 it joined room A THEN to the plot BEFORE)
frame((FIRST[0], 912), (FIRST[1], 912), (0, 1), 101, LA, tags={NOW: OUT_A},
      only_at={THEN: ajarthen.NO_TENYEAR, BEFORE: ajarthen.NO_TENYEAR})
# THEN: the notice over the first frame (tools/gfx_lefthanging.py) with a door in 141; without, the bare wall
assert (t.then.look, I1._shift((FIRST[0], 912), (FIRST[1], 912), (0, 1))) == (G.LOOK, G.SHIFT)
t.then.line((FIRST[0], 912), (FIRST[1], 912), upper=G.NOTICE, exact=True, **OVER,
            sideuser=dict(user_h1top=G.NOTICE_FIRST, user_h2top=G.NOTICE))
t.frame_cause(320, 400, MOUTH, A_FRAME, tag=PLUG_TAG)
t.clocked(96, 128, 0)                                                   # leaning in the lobby NOW
START = (320, 96)
m.thing(*START, 1, angle=90)                                            # facing the test room: the old door in it, lit
# NOW: the brass door in room A's north wall (no lock since 2026-12-04), and the night room behind it. Before it, in
# the wall's 16, the plug: shut (its ceiling at the floor) the room's wall is whole there, the room's own wall
# texture over it; open while a colour door hangs BEFORE in 141 (the cause 11); it waits for anything standing in it
t.now.room(PLUG, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, id=PLUG_TAG, light=150,
           raw=heights(ceils=(0, 112), hold=True))                  # (drawn open: then.zs sets it at the first tic)
t.now.line((PLUG[0], 912), (PLUG[2], 912), upper=LA, dontpegtop=True)
ajarmap.roomdoor(m, (BRASS[0], 928), (BRASS[1], 928), (0, 1), 0, line_id=BRASS_LINE)
# (2026-12-05) its leaf with an id of its own (nothing uses it: its lines open their back sector), so that
# tools/mapcheck.py takes it as a door, open, as for the player who comes through it: the column before it is 32 deep
# with it shut (between the leaf and the hatch), 48 with it open
assert set(m.polys[-1]) == {(BRASS[0], 928), (BRASS[1], 928), (BRASS[1], 944), (BRASS[0], 944)}, m.polys[-1]
m.sectors[-1]["id"] = BRASS_LEAF
# The way out, built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago"; since 2026-12-05 "MAP24: found
# in any pier, the string moved by hand, a clean night room"): behind the brass door a small vestibule, BLUE leaning
# in it facing the way in; in its north side a hatch (ajarmap.squeeze: a hole through a wall, too small for a door)
# into the night room's south wall. The night room NOW is way_home, one clean room (no grille): BLUE's far side 202
# in its west end (a grate before it: an outfall), the brass frame 106 in its east end. BLUE cannot be carried
# through the hatch, so it cannot be carried to 106. No ready-made way out.
# (2026-12-11, PLAN.md "The way out's brass frame with a pane: MAP24") 106 is plain brass and takes any
# door, and BLUE's far side 202 is behind a pane of glass in the room's west mouth (grille="glass", MAP26's): through
# BLUE hung anywhere NOW he comes out in the far side's recess behind it, sees the room, and goes no further, so no
# door at all is carried into the room NOW (the hatch is for empty hands). The grate stays where it was, 32 deep
# before the pane in the room; the recess behind the pane carries the same outfall's tag (way_home's `grate`), so
# water that comes through old BLUE runs out there. 126 and 146 stay BLUE's alone, inlaid
# The vestibule is an L (2026-12-05, the session's choice after mapcheck): between the brass door's leaf (928..944)
# and the hatch (976..992) there are only 32 of depth, a slot a player gets along only dead in its middle. So the
# column before the door (432..496, 944..976) goes straight on to the hatch, and east of it the room runs south
# beside the leaf, past its east side (two-sided, its trim the upper) and, east of room A's wall (x 512), down to the
# wall's line y 912: 64 deep there, so that BLUE leaning against its east wall, facing west, fits its 64 of width.
VEST = (432, 944, 576, 976)                                             # NOW: the vestibule's box (the L's corners:)
VEST_POLY = [(432, 944), (BRASS[1], 944), (BRASS[1], 928), (512, 928), (512, 912), (576, 912), (576, 976), (432, 976)]
HATCH = (440, 488)                                                      # the hatch in its north side, 976..992
m.sector(VEST_POLY, floor=0, ceil=112, light=150, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
m.line((BRASS[1], 928), (BRASS[1], 944), mid=None, upper="AJTRIM")       # the leaf's east side, seen from the L
ajarmap.squeeze(m, (HATCH[0], VEST[3]), (HATCH[1], VEST[3]), (0, 1), 0)
NIGHT = (368, 992)                                                      # the night room's south-west corner
NIGHT_BOX = (NIGHT[0], NIGHT[1], NIGHT[0] + 320, NIGHT[1] + 256)
FAR_N = ((NIGHT[0], NIGHT[1] + 96), (NIGHT[0], NIGHT[1] + 160))         # BLUE's far side, at every time (out west)
HOME_AB = ((NIGHT[0] + 320, NIGHT[1] + 96), (NIGHT[0] + 320, NIGHT[1] + 160))     # the brass frame, its twins (out east)
GRATE_N = (NIGHT[0], NIGHT[1] + 96, NIGHT[0] + 32, NIGHT[1] + 160)
assert VEST[3] + 16 == NIGHT[1]                                         # (the hatch 16 thick, into the room's south wall)
BLUE_AT = (556, 944)        # BLUE leans against the vestibule's east wall (576), facing west, the way in: seen face on
                            # from the brass door's threshold, and taken by USE from the column (its box 536..576)
BRASS_BLUE = (f"AJXA{BLUE}", f"AJXF{BLUE}")                             # brass inlaid BLUE: BLUE's alone
ajarmap.way_home(m, *NIGHT, BLUE, grille="glass", frame=HOME_N, grate=(OUT_N, GRATE))
t.used(ajarmap.far_id(BLUE), "far side 2 (the night room's west end, behind the pane)")
t.used(HOME_N, "the brass frame")
ajarmap.door(m, BLUE, *BLUE_AT, angle=180)
W.basin(m, OUT_N, (GRATE_N[2] - GRATE_N[0]) * (GRATE_N[3] - GRATE_N[1]), 0, floor=0, kind=W.OUTFALL,
        at=((GRATE_N[0] + GRATE_N[2]) / 2, (GRATE_N[1] + GRATE_N[3]) / 2))
# THEN on the same spot the programme's store, sealed: shelves along its long walls; BLUE's far side 222 in its west
# end, frame 126 (BLUE's alone, the brass frame's twin) in its east end. Only BLUE leads there
SHELVES = [((NIGHT[0], NIGHT[1] + 224, NIGHT[0] + 320, NIGHT[1] + 256), dict(floor=40)),     # (wall to wall: no slot
           ((NIGHT[0], NIGHT[1], NIGHT[0] + 320, NIGHT[1] + 32), dict(floor=40))]                # at their ends)
fit(t.then, NIGHT_BOX, SHELVES, floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA, side=AR, light=t.then.light - 24)
PIT = (NIGHT[0], NIGHT[1] + 48, NIGHT[0] + 208, NIGHT[1] + 224)        # BEFORE: the trial pit (368, 1040, 576, 1216)
PIT_Z = -160
for c in (t.then, t.before):                                           # BLUE's far side THEN and BEFORE
    other = t.copies[0 if c.then else 1]
    t.used(c.far_line(BLUE), f"far side {BLUE}")
    ajarmap.recess(m, c.P(FAR_N[0]), c.P(FAR_N[1]), (-1, 0), PIT_Z if c.before else 0, c.far_line(BLUE),
                   other.far_line(BLUE), far_colour=BLUE, **(ajarmap.RAW_FAR if c.before else {}))
    if c.then:                                                          # over 222 the store's own wall (2026-12-23; until
        c.line(*FAR_N, upper=LA, **OVER)                                # then 32 of the far side's blue trim up to the ceiling)
# (242, the pit's, is a boarded-up doorway of the pit's timber, no blue: BEFORE nobody has studied doors yet. The wall
# over it is the pit's own, tools/look24.py's hook as over the piers' mouths. PLAN.md, task map24-pit-far-side)
# the trim of 146 (BEFORE) without a door in 141: since 2026-12-20 the builders' doorway of new timber, as every frame
# BEFORE (ajarmap.RAW_FRAME; PLAN.md, "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate"),
# its empty face too (AJRAWFR; with a door in 141 AJFRAME, as before); until then the plain trim (AJTRIM, AJTRIMF)
PLAIN_TRIM = ajarmap.RAW_TRIM
for c in (t.then, t.before):                                           # frames 126 and 146, BLUE's alone, no way out
    first = len(m.polys)
    c.frame(*HOME_AB, (1, 0), HOME_N, 0, trim=BRASS_BLUE, home=c.far_line(BLUE), only=5,
            **(dict(blank=ajarmap.RAW_FACE) if c.before else {}))
    if c.before:                                                        # the last frame: a brass pier in yard A
        pier(*HOME_AB, (1, 0))
        a2, b2 = c.P(HOME_AB[0]), c.P(HOME_AB[1])
        recess = next(i for i in range(first, len(m.polys)) if a2 in m.polys[i] and b2 in m.polys[i])
        m.line(a2, b2, back=recess)
        # its trim: brass inlaid BLUE with a door in 141, the plain trim without (the frame and its rule the
        # same): the recess's and the stub's walls (and the upper over the mouth) and flats (map24.zs, ShowMarks)
        for i in range(first, len(m.polys)):
            m.sectors[i]["raw"] = dict(m.sectors[i]["raw"], user_h1floor=PLAIN_TRIM[1], user_h2floor=BRASS_BLUE[1],
                                       user_h1ceil=PLAIN_TRIM[1], user_h2ceil=BRASS_BLUE[1])
            poly = m.polys[i]
            for p_, q_ in zip(poly, poly[1:] + poly[:1]):
                key = frozenset((p_, q_))
                portal = m.lineprops.get(key, {}).get("special") == 156     # the frame's own line: its empty face
                su = dict(user_h1mid=PLAIN_TRIM[0], user_h2mid=BRASS_BLUE[0], user_h1top=PLAIN_TRIM[0],
                          user_h2top=BRASS_BLUE[0])
                if portal:
                    su = dict(m.lineprops[key].get("sideuser", {}), **su)
                    su.update(user_h1mid=ajarmap.RAW_FACE, user_h2mid="AJFRAME")
                m.line(p_, q_, sideuser=su)
    else:
        c.line(*HOME_AB, upper=LA, **OVER)
PIERS.append(PIT)                                                       # (built in 5., with the dig)
PIERS.append((NIGHT[0] - 64, PIT[1], NIGHT[0], PIT[3]))                 # the far side's recess and stub BEFORE, in rock

# =================================================================================================================
# 2. THE HALL, BAY C, THE WET BAY, THE STRONGROOM (NOW and THEN)
# =================================================================================================================
HALL = (640, 0, 2048, 384)
BAY_C = (704, 384, 960, 576)
GRATE_C = (800, 528, 864, 576)
WET = (1664, 384, 1920, 768)
WET_LOW = -120                              # five steps down
STRONG = (1536, -512, 2048, -16)
GRATE_D = (1760, -512, 1824, -464)
GRATE_E = (1760, 720, 1824, 768)            # THEN: the pump bay's grate before 123
# The belt and its heap (the second version, 1; the old door lab's flow 8): THEN the endurance rig's goods belt runs
# on the pump bay's floor north into 123, a door wide (x 1760..1824), from the stairs' foot (y 544) over the grate to
# the frame, a curb 16 high either side, three crates on it, standing at the start; its lever on the bay's west wall.
# NOW a heap: run into the empty frame, a low one at the belt's end in the cistern before 103 (setting 1); run with
# GREEN (or old GREEN) in 123, the crates went through to GREEN's far side for forty years: five tiers in the sump
# (setting 2); else none
BELT_BOX = (1760, 544, 1824, 720)           # (and on over the grate, GRATE_E, to 123's mouth)
CURB_W, CURB_E = (1744, 544, 1760, 768), (1824, 544, 1840, 768)
CURB = dict(floor=WET_LOW + 16, ftex="STEP1", side="METAL")
CRATES = (584, 624, 664)                    # THEN: the crates on the belt at x 1792 (clear of the walks at 708 and 726)
BELT_LEVER = ((1664, 608), (1664, 672))     # THEN on the pump bay's west wall (dead NOW, in the cistern)
HEAP_E = [((1760, 672, 1824, 720), 12), ((1760, 720, 1824, 768), 24)]     # NOW in the cistern before 103
HEAP_SIDE, HEAP_LID = "AJDSTOR", "AJDSTOF"  # the heap's look: crates, their lids (the old door lab's)
m.own_sides.add(HEAP_SIDE)                  # each step is a crate of its own, whole from its lid (tools/stairside.py)


def hall(c):
    if c.before:
        return
    c.room(HALL, floor=0, ceil=H, wall=CO, ftex=FC, ctex=KC)
    grate = [(GRATE_C, dict(ftex=GRATE, id=OUT_C))] if c.now else []
    fit(c, BAY_C, grate, floor=0, ceil=H, wall=LA, ftex=FA, ctex=KA, light=c.light + 16)
    # the wet bay: five steps of 24 down, then its bottom; NOW the cistern (a basin)
    tag = dict(id=CISTERN) if c.now else {}
    lit = dict(light=c.light + 64) if c.now else {}                     # NOW lit enough to be seen through the bars
    for k in range(1, 6):
        y1 = WET[1] + 32 * (k - 1)
        c.room((WET[0], y1, WET[2], y1 + 32), floor=-24 * k, ceil=160, wall=CO, ftex=FC, ctex=KC,
               **(tag if k > 1 else {}), **lit)
    # THEN the pump bay is an outfall (a grate before 123): with the clocked door in 103 / 123 the cistern NOW runs
    # out through it into ten years ago and is pumped away there (PLAN.md, "Water goes through the clocked door")
    grate = [(GRATE_E, dict(ftex=GRATE, id=OUT_E))] if c.then else []
    if c.then:              # the goods belt on the bay's floor, north into 123 (it runs over the grate: both tags)
        grate = [(CURB_W, CURB), (CURB_E, CURB), (BELT_BOX, dict(ftex="FLAT20", id=BELT_T)),
                 (GRATE_E, dict(ftex=GRATE, id=OUT_E, raw=dict(moreids=str(BELT_T))))]
    if c.now:               # the low heap at the belt's end, in the cistern before 103 (setting 1: run into it empty)
        grate = [(box, dict(side=HEAP_SIDE, raw=dict(heights(floors=(WET_LOW, WET_LOW + up, WET_LOW), raised=HEAP_LID),
                                                     moreids=str(HEAP_TAG)))) for box, up in HEAP_E]
    fit(c, (WET[0], WET[1] + 160, WET[2], WET[3]), grate, floor=WET_LOW, ceil=160, wall=CO, ftex=FC, ctex=KC, **tag, **lit)
    grate = [(GRATE_D, dict(ftex=GRATE, id=OUT_D))] if c.now else []
    secret = dict(special=1024) if c.then else {}
    fit(c, STRONG, grate, floor=0, ceil=192, wall=AR, ftex=FR, ctex=KA, light=c.light - 8, **secret)


t.both(hall)
frame((800, 576), (864, 576), (0, 1), 102, LA, tags={NOW: OUT_C})
frame((1760, 768), (1824, 768), (0, 1), 103, CO, floors={NOW: WET_LOW, THEN: WET_LOW}, tags={NOW: CISTERN, THEN: OUT_E})
frame((1760, -512), (1824, -512), (0, -1), 104, AR, tags={NOW: OUT_D})
# the belt runs on into 123's recess THEN, up to the portal line (the recess is the pump bay's outfall too: both tags)
_mouth = (t.then.P((1760, 768)), t.then.P((1824, 768)))
_rec = [i for i, p in enumerate(m.polys) if _mouth[0] in p and _mouth[1] in p and m.sectors[i]["id"] == OUT_E
        and all(q[1] >= _mouth[0][1] for q in p)]                   # (the recess, not the grate before it)
assert len(_rec) == 1, _rec
m.sectors[_rec[0]]["raw"] = dict(m.sectors[_rec[0]]["raw"], moreids=str(BELT_T))
# (its pictures are the wet bay's own wall, CO, as high as its bottom's 280 and laid as the wall beside: gfx_lefthanging)
assert 160 - WET_LOW == 280 and BELT_LEVER[0][1] % 64 == 32 and BELT_LEVER[0][0] == WET[0]
t.lever(*BELT_LEVER, BELT_RUN, tex={NOW: G.BELT_TEX[0], THEN: G.BELT_TEX[1]})
t.cause(1700, 640, BELT_RUN, 2)
t.belt_run(1700, 660, BELT_RUN, BELT_T, (0, ajarmap.BELT_SPEED))
for _y in CRATES:
    t.then.thing(1792, _y, 20094, angle=90)
t.frame_cause(1880, 440, HEAP, 123, tag=HEAP_TAG, gate=BELT_RUN, colour=GREEN)    # (123: the frame THEN)
# NOW the wet bay's mouth is barred (a fallen grating): water, sight and shots pass, the player and monsters do not.
# Frame 103 NOW is entered only through a door in it (the clocked door hung THEN in 123; old GREEN from the sump)
t.now.line((WET[0], WET[1]), (WET[2], WET[1]), mid="MIDBARS3", midboth=True, blocking=True, wrapmidtex=True)
# the ten-year door on test in 122 (its other leaf in 142)
t.ten_year(832, 480, 90, frame=122 + 0, when=THEN)
# THEN the rig's second notice, on bay C's north wall east of 122 (gfx_lefthanging; the look hangs its own)
NOTICE2_AT = ((880, 576), (944, 576))
assert (t.then.look, I1._shift(*NOTICE2_AT, (0, 1))) == (G.LOOK, G.SHIFT2)
t.then.cut(*NOTICE2_AT)                     # (the plain level's own cut: a look cuts the same piece for its card)
t.then.line(*NOTICE2_AT, mid=G.NOTICE2, exact=True)
# a door found at C, D or E (2026-12-05): the card over frame A hangs beside that spot's frame too, THEN and NOW (the
# wall over the frame has its letter): (letter, a, b, the way the viewer looks, the wall's look slot, the frame's head);
# tools/look24.py hangs them (the plain level has no letters and no such card)
SPOT_CARDS = [("C", (960, 512), (960, 576), (1, 0), ("hall", "BW", dict(F=0)), 96),
              ("D", (1824, -512), (1888, -512), (0, -1), ("stores", "RW", {}), 96),
              ("E", (1824, 768), (1888, 768), (0, 1), ("water", "WW", {}), WET_LOW + 96)]
W.basin(m, CISTERN, 256 * 224 + 256 * 128, 0, floor=WET_LOW, at=(1792, 640))
t.cause(1792, 600, VALVE, 2, basin=CISTERN, depth=96)                  # THEN: the valve (its lever on the gallery)
for tag, box in ((OUT_A, GRATE_A), (OUT_B, GRATE_B), (OUT_C, GRATE_C), (OUT_D, GRATE_D)):
    W.basin(m, tag, (box[2] - box[0]) * (box[3] - box[1]), 0, floor=0, kind=W.OUTFALL,
            at=((box[0] + box[2]) / 2, (box[1] + box[3]) / 2))
W.basin(m, OUT_E, (GRATE_E[2] - GRATE_E[0]) * (GRATE_E[3] - GRATE_E[1]), 0, floor=WET_LOW, kind=W.OUTFALL,
        at=((GRATE_E[0] + GRATE_E[2]) / 2, OFF[1] + (GRATE_E[1] + GRATE_E[3]) / 2))

# =================================================================================================================
# 3. THE SUMP (NOW) AND THE STORE (THEN)
# =================================================================================================================
SUMP_BOX = (1024, 384, 1600, 1024)
LANDING_Y = 448                             # NOW: the landing at the hall's level, y 384..448
STAIR_X = (1024, 1088)                      # NOW: the broken stair down the west side, y 448..704
LEDGE = (1440, 864, 1600, 1024)             # NOW: 112 over the bottom (key 2)
BOTTOM = -128
SUMP_CEIL = 192
# NOW the heap in the sump (the belt run with GREEN or old GREEN in 123): five tiers of 24 from the bottom up to -8,
# a pile of crates against the west wall north of the stair's foot (x 1024..1152, y 704..1024, each tier 64 deep),
# 203's mouth (x 1152..1216) clear beside it; every tier 288 or more from the ledge (x 1440), so it is no dry way to
# key 2; the top 24 over the full water (-32). The third secret: the alcove in the west wall beside the top tier,
# its floor at 16, 24 over the top tier and 48 over the full water; void at that place THEN and BEFORE is yard A
TIERS = [((1024, 704 + 64 * (k - 1), 1152, 704 + 64 * k), BOTTOM + 24 * k) for k in range(1, 6)]
ALCOVE_BOX, ALCOVE_Z = (944, 960, 1024, 1024), 16


def store(c):
    if c.before:
        return
    if c.then:
        c.room((1024, 400, 1600, 1024), floor=0, ceil=SUMP_CEIL, wall=AR, ftex=FR, ctex=KA, light=c.light - 32)
        return
    c.room((1024, 384, 1600, LANDING_Y), floor=0, ceil=SUMP_CEIL, wall=AR, ftex=FR, ctex=KA, light=168)
    for k in range(8):                                                  # 16 a step, 32 deep
        y1 = LANDING_Y + 32 * k
        c.room((STAIR_X[0], y1, STAIR_X[1], y1 + 32), floor=-16 * (k + 1), ceil=SUMP_CEIL, wall=AR, ftex=FR, ctex=KA,
               side="TANROCK2", light=160, id=SUMP)
    # the heap's five tiers (setting 2), drawn up (then.zs puts them at their setting at once, Snap: so itemcheck,
    # which knows nothing of causes, climbs them to the alcove)
    tiers = [(box, dict(floor=z, side=HEAP_SIDE, raw=dict(heights(floors=(BOTTOM, BOTTOM, z), raised=HEAP_LID),
                                                          moreids=str(HEAP_TAG)))) for box, z in TIERS]
    fit(c, (1024, LANDING_Y, 1600, 1024), [((STAIR_X[0], LANDING_Y, STAIR_X[1], LANDING_Y + 256), None),
                                          (LEDGE, dict(floor=BOTTOM + 112, side="TANROCK2", ctex="TLITE6_4", light=224))]
        + tiers, floor=BOTTOM, ceil=SUMP_CEIL, wall=AR, ftex="RROCK09", ctex=KA, light=152, id=SUMP)    # (a lamp over the ledge)
    # the third secret: an alcove in the sump's west wall at the top tier, an opening high in the wall with a small
    # lamp of its own (a lamp strip in its ceiling, light 168), so that from the landing it reads as a way in with
    # something in it, not as a dark slot (2026-12-01)
    c.room(ALCOVE_BOX, floor=ALCOVE_Z, ceil=ALCOVE_Z + 88, wall=AR, ftex=FR, ctex="TLITE6_4", light=168, special=1024)


t.both(store)
far((1152, 1024), (1216, 1024), (0, 1), GREEN, floors={NOW: BOTTOM, THEN: 0, BEFORE: -64}, tags={NOW: SUMP})
W.basin(m, SUMP, 576 * 576 - 64 * 256, 0, floor=BOTTOM, at=(1280, 640))
W.rate(m, 1300, 600, 0, 0, W.FLOAT)                                     # the player floats up when idle under water

# =================================================================================================================
# 4. THE HOIST AND THE GALLERY (all times); the hoist's lever BEFORE, the valve's THEN
# =================================================================================================================
BAY = (2048, 0, 2432, 384)
STAIR_TOP = (2048, 384, 2176, 512)
SHAFT = (2176, 384, 2304, 512)
GALLERY = (2304, 384, 2560, 704)
# The landing rises in steps (2026-11-28; PLAN.md, "MAP24: the hoist's gap could be run across"): the stair's top
# at 80, the deck up at 104, the gallery at 128. Level with both sides, the 128 of the shaft were run across with the
# deck down (96 in the air, 6 tics at a run, a fall of 20, within the 24 the player steps up); now, with the deck
# down, the gallery is 48 over the stair's top across the shaft, which no run reaches
UP, DOWN = 104, 16                          # the hoist's deck: up, or a step over the ground
TOP = 80                                    # the stair's top
GALLERY_Z = 128                             # the gallery
DECK = dict(ftex="FLAT23", side="SUPPORT3")  # the deck's plate and edge, at every time


def hoist(c):
    # (the landing is drawn up: then.zs puts it at its setting at once, Snap; so itemcheck, which knows nothing of
    # causes, walks it)
    landing = dict(floor=UP, id=HOIST_TAG, raw=heights(floors=(DOWN, UP)), **DECK)
    if c.before:
        c.room(SHAFT, **dict(dict(wall=LA, ctex="F_SKY1", ceil=H, light=240), **landing))     # the hoist's deck
        PIERS.append(SHAFT)
        return
    c.room((BAY[0], BAY[1], BAY[2], 128), floor=0, ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room((2176, 128, BAY[2], BAY[3]), floor=0, ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room((2080, 128, 2176, 224), floor=0, ceil=320, wall=LA, ftex=FA, ctex=KA)
    for k in range(5):                                                  # the stair, 16 a step, up to its top at 80
        c.room((2080, 224 + 32 * k, 2176, 256 + 32 * k), floor=16 * (k + 1), ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room((2048, 128, 2080, 384), floor=0, ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room(STAIR_TOP, floor=TOP, ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room(SHAFT, ceil=320, wall=LA, ctex=KA, **landing)                 # the same deck, a landing
    secret = dict(special=1024) if c.now else {}                     # NOW the east piece, with the rocket launcher
    c.room((2304, 384, 2432, 512), floor=GALLERY_Z, ceil=320, wall=LA, ftex=FA, ctex=KA)
    c.room((2432, 384, 2560, 704), floor=GALLERY_Z, ceil=288, wall=LA, ftex=FA, ctex=KA, light=c.light - 8, **secret)
    c.room((2304, 512, 2432, 704), floor=GALLERY_Z, ceil=288, wall=LA, ftex=FA, ctex=KA, light=c.light - 8)


t.both(hoist)
# BEFORE the hoist's gantry: two posts at the deck's south corners and a beam between them over its edge; the
# lever on a post of its own beside the deck's west side, facing frame 143's side of the yard
POSTS = [(2160, 368, 2176, 384), (2304, 368, 2320, 384)]
BEAM = (2176, 368, 2304, 384)
LEVER_POST = (2096, 416, 2112, 480)            # (64 from the deck: room to walk between)
PIERS.extend(POSTS + [BEAM, LEVER_POST])
t.cause(2240, 300, HOIST, 2, tag=HOIST_TAG, when=BEFORE)
t.lever((2560, 576), (2560, 640), VALVE)                                # THEN: the valve, on the gallery's east wall

# =================================================================================================================
# 4b. THE FITTERS' ROOM (THEN and NOW) AND THE STRING LINE (BEFORE): the second version, 2
# =================================================================================================================
# South of the hall, a doorway from its south wall. BEFORE the builders' string lines lay on yard A's ground there,
# at A and at B, one strung; the partition was built along the strung one (the string bay of the three times lab):
# A at the start, which walls off the west strip; at B the west strip is open and the east one shut. The player moves
# the string by hand BEFORE (2026-12-05, PLAN.md "MAP24: found in any pier, the string moved by hand, a clean night
# room"; until then a lever on a post where the room's south wall will stand, dead plates THEN and NOW): every edge
# of both rows' strings and of their pegs is a USE line that steps the line's cause. NOW the west strip is the fourth
# secret. (The design's room is 512..1024 by -368..-32; its south wall is at -320 here, 48 nearer, where the post
# BEFORE stood in line with the wall's lever plates.)
FIT = (512, -320, 1024, -32)
FIT_DOOR = (736, -32, 800, 0)               # from the hall's south wall
FIT_H = 128
PART_A, PART_B = (672, 688), (848, 864)     # the partitions, 16 thick
FIT_WEST, FIT_MID, FIT_EAST = (FIT[0], FIT[1], PART_A[0], FIT[3]), (PART_A[1], FIT[1], PART_B[0], FIT[3]), \
    (PART_B[1], FIT[1], FIT[2], FIT[3])
STRING_A, STRING_B = 2405, 2406             # BEFORE: the strings on the ground (map24.zs shows the strung one)


def fitters(c):
    if c.before:
        return
    room = dict(floor=0, ceil=FIT_H, wall=LA, ftex=FA, ctex=KA, light=c.light)
    secret = dict(special=1024) if c.now else {}
    c.room(FIT_WEST, **room, **secret)
    c.room(FIT_MID, **room)
    c.room(FIT_EAST, **room)
    c.room(FIT_DOOR, **room)
    for (x1, x2), ceils in ((PART_A, (0, FIT_H)), (PART_B, (FIT_H, 0))):       # A built in setting 0, B in 1
        c.room((x1, FIT[1], x2, FIT[3]), floor=0, ceil=ceils[0], wall=LA, ftex=FA, ctex=KA, light=c.light,
               id=LINE_TAG, raw=heights(ceils=ceils, hold=True))
        for x in (x1, x2):                                                  # built, the wall goes on over it
            c.line((x, FIT[1]), (x, FIT[3]), upper=LA, dontpegtop=True)
    c.line((FIT_DOOR[0], 0), (FIT_DOOR[2], 0), upper=CO, **OVER)          # the hall's wall over the doorway


t.both(fitters)
t.cause(768, -200, LINE, 2, tag=LINE_TAG, when=BEFORE)
# BEFORE the pegs (8 square, 12 high: at each line's ends and middle) and the strings between them (4 wide; the
# ground's flat, the string's while that line is strung: map24.zs). Every edge of a string and of a peg, either row,
# is a USE line from both sides (two-sided, flat on the ground: Thing_Activate on the line's cause, which steps it to
# its other setting, as a lever does): the player moves the string to the other row of pegs by hand, both ways
PEG = dict(floor=12, ceil=H, wall="WOOD1", side="WOOD1", ftex="FLAT5_2", ctex="F_SKY1", light=240)
STRING_USE = dict(special=130, args=(LINE,), playeruse=True, playeruseback=True, repeatspecial=True)
YARD_BITS = []
STRING_EDGES = []                           # (a, b) BEFORE's coordinates: the USE lines
for _x, _tag in ((sum(PART_A) // 2, STRING_A), (sum(PART_B) // 2, STRING_B)):
    _ys = (FIT[1] + 4, (FIT[1] + FIT[3]) // 2, FIT[3] - 4)                  # the pegs' middles
    for _y in _ys:
        YARD_BITS.append(((_x - 4, _y - 4, _x + 4, _y + 4), PEG))
    for _ya, _yb in zip(_ys, _ys[1:]):
        YARD_BITS.append(((_x - 2, _ya + 4, _x + 2, _yb - 4), dict(id=_tag)))
for (_x1, _y1, _x2, _y2), _ in YARD_BITS:
    _c = [t.before.P(p_) for p_ in ((_x1, _y1), (_x2, _y1), (_x2, _y2), (_x1, _y2))]
    STRING_EDGES += [(p_, q_) for p_, q_ in zip(_c, _c[1:] + _c[:1])]

# =================================================================================================================
# 5. BEFORE: THE SITE (two yards, the old building and its cellar, the dig)
# =================================================================================================================
YARD = dict(wall=LA, ftex="FLAT10", ctex="F_SKY1", ceil=H, light=240)
YARD_A = (-192, -384, 1024, 1216)
YARD_B = (1600, -704, 2624, 1216)
OLD = (1024, 384, 1600, 1216)               # the old building (a block), its cellar inside
CELLAR = (1088, 704, 1536, 1024)
DIG = (1024, -384, 1600, 384)


def tiles(area, holes):
    """The rectangle `area` less the rectangles `holes`, as rectangles (map_before.tiles)."""
    x1, y1, x2, y2 = area
    xs = sorted({x1, x2} | {h[0] for h in holes if x1 < h[0] < x2} | {h[2] for h in holes if x1 < h[2] < x2})
    out, open_ = [], {}
    for xa, xb in zip(xs, xs[1:]):
        cover = sorted((h[1], h[3]) for h in holes if h[0] <= xa and h[2] >= xb)
        spans, y = [], y1
        for ha, hb in cover:
            if ha > y:
                spans.append((y, ha))
            y = max(y, hb)
        if y < y2:
            spans.append((y, y2))
        for s in [s for s in open_ if s not in spans]:
            out.append((open_.pop(s), s[0], xa, s[1]))
        for s in spans:
            open_.setdefault(s, xa)
    out += [(xa, s[0], x2, s[1]) for s, xa in open_.items()]
    return out


b = t.before
b.room(CELLAR, floor=-64, ceil=64, wall=LA, ftex=FA, ctex=KA, light=144)
# room A's plot (2026-12-04; PLAN.md, "MAP24: the first door is found NOW and left BEFORE"): railed off with the dig's
# railings along the lines where the room's walls will stand, pier A (its mouth on the north rail) inside; its gate
# where the room's mouth will be, a rail gate in line with the south rail, locked with keys 1 and 2 (a locked special,
# usable from both sides: Line_SetBlocking clears its blocking; map24.zs shows it open once it no longer blocks), its
# posts to the south. Pier 142, the brass pier 146 and the trial pit stand outside it
PIER_A = next(p_ for p_ in PIERS if p_[1] == PLOT[3] and p_[0] < FIRST[0] < p_[2])
b.room(PLOT, **YARD)
b.room(GATE, **YARD)
b.line((GATE[0], GATE[3]), (GATE[2], GATE[3]), special=55, args=(GATE_LINE, 0, 1), locknumber=ajarmap.LOCK["12"],
       playeruse=True, playeruseback=True, id=GATE_LINE, mid=G.GATE_SHUT, midboth=True, blocking=True,
       dontpegbottom=True)
for _x in (GATE[0], GATE[2]):                                           # its posts
    b.line((_x, GATE[1]), (_x, GATE[3]), mid=G.GATE_POST, midboth=True, dontpegbottom=True)
RAILS = [((PLOT[0], PLOT[1]), (PLOT[0], PLOT[3])), ((PLOT[2], PLOT[1]), (PLOT[2], PLOT[3])),        # west, east
         ((PLOT[0], PLOT[1]), (GATE[0], PLOT[1])), ((GATE[2], PLOT[1]), (PLOT[2], PLOT[1])),         # south, by the gate
         ((PLOT[0], PLOT[3]), (PIER_A[0], PLOT[3])), ((PIER_A[2], PLOT[3]), (PLOT[2], PLOT[3]))]     # north, by pier A
for e in RAILS:
    b.cut(*e)
    b.line(*e, **RAIL)

b.room(DIG, floor=-160, ceil=H, wall="TANROCK2", ftex="RROCK09", ctex="F_SKY1", light=220)
for area in (YARD_A, YARD_B):
    holes = PIERS + [box for box, _ in YARD_BITS] + [PLOT, GATE]
    for r in tiles(area, [p for p in holes if p[0] < area[2] and p[2] > area[0] and p[1] < area[3] and p[3] > area[1]]):
        b.room(r, **YARD)
for box, props in YARD_BITS:
    b.room(box, **{**YARD, **props})
b.room(BEAM, floor=0, ceil=200, wall="SUPPORT3", ftex="FLAT10", ctex="FLAT23", light=240)
# the trial pit, BLUE's far side BEFORE: 160 deep, open to the sky, railed off from yard A on its south and east sides
# (its north and west sides rock): nobody gets out, nobody falls in; only BLUE leads there
b.room(PIT, floor=PIT_Z, ceil=H, wall="TANROCK2", ftex="RROCK09", ctex="F_SKY1", light=220)
for e in (((PIT[0], PIT[1]), (PIT[2], PIT[1])), ((PIT[2], PIT[1]), (PIT[2], PIT[3]))):
    b.cut(*e)
    b.line(*e, **RAIL)
b.cut((LEVER_POST[0], LEVER_POST[1]), (LEVER_POST[0], LEVER_POST[3]))
b.line((LEVER_POST[0], LEVER_POST[1]), (LEVER_POST[0], LEVER_POST[3]), special=130, args=(HOIST,), playeruse=True,
       repeatspecial=True, mid=ajarthen.LIVE[BEFORE], exact=True, dontpegbottom=True)
for x1, y1, x2, y2 in POSTS + [LEVER_POST]:                            # the posts: plain steel
    for e in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x1, y2), (x2, y2))) + ((((x1, y1), (x1, y2)),)
                                                                                 if x1 != LEVER_POST[0] else ()):
        b.line(*e, mid="SUPPORT3")
for e in STRING_EDGES:                                                  # the strings and their pegs: USE moves the line
    m.line(*e, **STRING_USE)
for x in (DIG[0], DIG[2]):                                              # the railings along the dig, both yards
    b.cut((x, DIG[1]), (x, DIG[3]))
    b.line((x, DIG[1]), (x, DIG[3]), **RAIL)
ajarmap.door(m, GREEN, 320, 950, frame=101)        # GREEN, hung NOW in 101 (room A's doorway) from the start (2026-12-04)

# =================================================================================================================
# THE TIMES' IDS (frames n, n + 20, n + 40; GREEN's far side 203, 223, 243)
# =================================================================================================================
problems = ajarthen.check_ids(m)
assert not problems, problems

# =================================================================================================================
# COMPANY, SUPPLIES, THE BUDGET (Doom's monsters NOW and THEN; BEFORE is empty)
# =================================================================================================================
PART_OF = []            # (thing index, part) for every monster and pick-up: the budget by part
TAKEN = {NOW: [], THEN: []}
AVOID = {NOW: [START, (96, 128), (320, 470), (320, 870), (832, 560), (1792, 740), (1792, -490), (32, 256),
               (1184, 1000), (1520, 944), (464, 880), (2240, 440), (1792, 400)],
         THEN: [(320, 870), (832, 560), (1792, 740), (1792, -490), (32, 256), (2240, 440), (1792, 400), (320, 470)]}


def halton(i, base):
    f, r = 1, 0
    while i:
        f /= base
        r += f * (i % base)
        i //= base
    return r


def spot(box, r=20, when=NOW):
    """A free place for a thing of radius r in `box` (NOW's coordinates; a Halton sequence: the same every
    build)."""
    x1, y1, x2, y2 = box
    taken = TAKEN[when]
    for k in range(1, 4000):
        x = round((x1 + r + 8 + halton(k, 2) * (x2 - x1 - 2 * r - 16)) / 8) * 8
        y = round((y1 + r + 8 + halton(k, 3) * (y2 - y1 - 2 * r - 16)) / 8) * 8
        if any(max(abs(x - tx), abs(y - ty)) < r + tr + 12 for tx, ty, tr in taken):
            continue
        if any(math.hypot(x - ax, y - ay) < 72 + r for ax, ay in AVOID[when]):
            continue
        dy = OFF[1] * when
        if any(math.hypot(x - th["x"], y + dy - th["y"]) < r + 28 for th in m.things):
            continue
        taken.append((x, y, r))
        return x, y
    raise ValueError(f"no room in {box}")


R = {CACO: 31, MANCUBUS: 48, BARON: 24, KNIGHT: 24, DEMON: 30, SPECTRE: 30, REVENANT: 20, PAIN: 31, VILE: 20}


def mark(part, first):
    PART_OF.extend((i, part) for i in range(first, len(m.things)))


def put(part, box, kind, k, angle=0, when=NOW, **more):
    first = len(m.things)
    for _ in range(k):
        x, y = spot(box, R.get(kind, 20), when)
        m.thing(x, y + OFF[1] * when, kind, angle=angle, **more)
    mark(part, first)


def ambush(part, box, cause, kind, k, *, angle=0, after=0, near=0, arg=None, when=NOW):
    first = len(m.things)
    spots = [spot(box, R.get(kind, 20), when) for _ in range(k)]
    spots = [(x, y + OFF[1] * when) for x, y in spots]
    if arg is None:
        ajarmap.ambush(m, cause, kind, *spots, angle=angle, after=after, near=near)
    else:
        ajarthen.ambush(m, cause, arg, kind, *spots, angle=angle, after=after, near=near)
    mark(part, first)


def items(part, *spec, when=NOW):
    first = len(m.things)
    for x, y, kind in spec:
        m.thing(x, y + OFF[1] * when, kind)
    mark(part, first)


DEAF = dict(ambush=True)
HALL_IN = (656, 16, 2032, 368)
LOBBY_IN = (16, 16, 624, 496)
TEST_IN = (144, 544, 496, 896)
SUMP_IN = (1104, 464, 1424, 1008)
# --- the lobby NOW: the start; the shotgun; the last fight when GREEN is hung back in 141
items("lobby", (448, 160, 2001), (480, 200, 2008), (560, 120, 2008), (160, 400, 2011), (560, 440, 2049),
      (96, 440, 2012))
put("lobby", (320, 220, 624, 496), ZOMBIE, 4, 270)
put("lobby", (320, 220, 624, 496), SERGEANT, 3, 270)
_last = MOUTH * 16 + 1
ambush("lobby", LOBBY_IN, ajarthen.AMBUSH_CAUSE, KNIGHT, 3, angle=90, after=1, arg=_last)
ambush("lobby", LOBBY_IN, ajarthen.AMBUSH_CAUSE, IMP, 4, angle=90, after=1, arg=_last)
ambush("lobby", (656, 16, 1400, 368), ajarthen.AMBUSH_CAUSE, REVENANT, 3, angle=180, after=2, arg=_last)
ambush("lobby", (656, 16, 1400, 368), ajarthen.AMBUSH_CAUSE, BARON, 1, angle=180, after=3, arg=_last)
ambush("lobby", LOBBY_IN, ajarthen.AMBUSH_CAUSE, CACO, 2, angle=90, after=3, arg=_last)
items("lobby", (64, 64, 2046), (600, 64, 2049), (600, 480, 2046), (64, 480, 17), (320, 300, 2012))
# --- the test room NOW: a few imps round the old door
put("test room", TEST_IN, IMP, 3, 0)
items("test room", (200, 600, 2049), (180, 860, 2048))
# --- the hall NOW: the first fight; the super shotgun in bay C; the ambush when key 1 is taken
items("hall", (900, 448, 82), (760, 448, 2049), (1500, 64, 2048), (1300, 320, 2049), (1980, 64, 2046),
      (700, 300, 2012), (1980, 320, 2049), (1150, 64, 2048), (960, 200, 2012), (1800, 200, 17))
put("hall", HALL_IN, IMP, 7, 180)
put("hall", HALL_IN, SERGEANT, 5, 180)
put("hall", HALL_IN, CHAINGUNNER, 3, 180)
put("hall", HALL_IN, DEMON, 3, 180)
put("hall", HALL_IN, SPECTRE, 2, 180)
put("hall", (2192, 16, 2416, 368), IMP, 3, 180)                         # the hoist bay
ambush("hall", HALL_IN, 1, IMP, 4, angle=270, after=1)
ambush("hall", HALL_IN, 1, KNIGHT, 2, angle=270, after=1)
ambush("hall", HALL_IN, 1, REVENANT, 2, angle=180, after=2)
ambush("hall", HALL_IN, 1, CACO, 2, angle=180, after=2)
ambush("hall", (2192, 16, 2416, 368), 1, CHAINGUNNER, 2, angle=180, after=1)
# --- the wet bay NOW: what lives at the cistern's foot (it drowns when the valve is opened)
put("wet bay", (1680, 560, 1904, 752), IMP, 2, 270)
items("wet bay", (1700, 340, 2049), (1880, 340, 2048))                          # (before the bars, in the hall)
# --- the sump NOW: imps at its bottom; when key 2 is taken, cacodemons over the water
put("sump", SUMP_IN, IMP, 4, 270)
put("sump", SUMP_IN, DEMON, 2, 270)
items("sump", (1060, 420, 2049), (1560, 420, 2046), (1300, 420, 2012), (1500, 950, ajarmap.KEY_T["2"]),
      (1560, 1000, 2013))
ambush("sump", SUMP_IN, 2, CACO, 4, angle=90, after=1)
ambush("sump", SUMP_IN, 2, PAIN, 1, angle=90, after=2)
items("sump", (1100, 420, 17), (1250, 420, 2047))
# --- the strongroom NOW: key 1 and the plasma rifle
items("strongroom", (1792, -300, ajarmap.KEY_T["1"]), (1700, -200, 2004), (1900, -200, 17), (1600, -64, 2012))
# --- the gallery NOW: a secret (the rocket launcher); two revenants keep it
items("gallery", (2496, 640, 2003), (2496, 560, 2046), (2368, 640, 2046), (2496, 440, 2019))
put("gallery", (2320, 528, 2544, 688), REVENANT, 2, 270)
# --- THEN: a few in the hall once he first stands THEN; more come into it when the valve is opened; the store's chaingun.
# The first company (task map24-company, 2026-12-20; STORY.md, "Monsters THEN, the rule"): placed here as monsters, so
# that their spots and their turns in the thinning are as they were, and made ambushers on the cause COMPANY below
_company = len(m.things)
put("hall then", HALL_IN, ZOMBIE, 4, 180, when=THEN)
put("hall then", HALL_IN, SERGEANT, 3, 180, when=THEN)
put("hall then", (2192, 16, 2416, 368), IMP, 2, 180, when=THEN)
COMPANY_THINGS = range(_company, len(m.things))
items("hall then", (1100, 64, 2049), (1500, 320, 2048), (700, 64, 2012), (1980, 200, 2049), when=THEN)
_valve = VALVE * 16 + 1
ambush("hall then", HALL_IN, ajarthen.AMBUSH_CAUSE, IMP, 4, angle=90, after=1, arg=_valve, when=THEN)
ambush("hall then", HALL_IN, ajarthen.AMBUSH_CAUSE, DEMON, 3, angle=90, after=1, arg=_valve, when=THEN)
ambush("hall then", HALL_IN, ajarthen.AMBUSH_CAUSE, CHAINGUNNER, 2, angle=90, after=2, arg=_valve, when=THEN)
ambush("hall then", (2192, 16, 2416, 368), ajarthen.AMBUSH_CAUSE, KNIGHT, 1, angle=90, after=2, arg=_valve,
       when=THEN)
items("store then", (1300, 700, 2002), (1250, 760, 2048), (1350, 760, 2048), (1300, 900, 2049), when=THEN)
items("gallery then", (2496, 480, 2049), (2368, 640, 2012), when=THEN)
# --- THEN: a handful in the hall when BLUE first comes through (BLUE carried THEN, the player near them)
BLUE_IN = (656, 16, 1400, 368)
ambush("blue then", BLUE_IN, 10 + BLUE, IMP, 3, angle=180, near=768, when=THEN)
ambush("blue then", BLUE_IN, 10 + BLUE, SERGEANT, 2, angle=180, near=768, when=THEN)
ambush("blue then", BLUE_IN, 10 + BLUE, KNIGHT, 1, angle=180, after=1, near=768, when=THEN)
items("blue then", (560, 120, 2049), when=THEN)                        # (a box of shells in the lobby THEN, for them)
# --- secrets: the strongroom THEN (the megasphere); BEFORE: the cellar (armour, stimpacks)
items("secrets", (1792, -300, 83), (1700, -120, 2049), when=THEN)
items("cellar", (1200, 900, 2018), (1300, 900, 2011), (1400, 900, 2011), (1300, 800, 2011), when=BEFORE)
# --- the second version (PLAN.md, "MAP24 "Left Hanging": the second version, as decided"), after every thing of the
# first so that their places and their thinning by skill stay as they were. The third secret: the alcove, a soul
# sphere and a box of rockets; a cacodemon more over the sump when it is first entered (a cause NOW that the level's
# script sets: map24.zs)
items("alcove", (968, 992, 2013), (1000, 992, 2046))
t.cause(984, 976, ALCOVE, 2, when=NOW)
ambush("alcove", SUMP_IN, ajarthen.AMBUSH_CAUSE, CACO, 1, angle=180, arg=ALCOVE * 16 + 1)
# The fitters' room: the east strip THEN a medikit and shells, NOW a berserk pack; the west strip (the line at B) THEN
# bullets and a stimpack, NOW the fourth secret: blue armour and a backpack. Two imps and a chaingunner NOW
items("fitters then", (944, -240, 2012), (944, -112, 2008), (592, -240, 2048), (592, -112, 2011), when=THEN)
items("fitters", (944, -176, 2023), (592, -240, 2019), (592, -112, 8))
put("fitters", (FIT_MID[0], FIT_MID[1], FIT_MID[2], FIT_MID[3] - 48), IMP, 2, 90)
put("fitters", (FIT_MID[0], FIT_MID[1], FIT_MID[2], FIT_MID[3] - 48), CHAINGUNNER, 1, 90, skill=3)
# The lodger NOW (enemies.zs): its home bay C's frame 102; asleep till the player is within 320 of it; frames 102
# and 105 only (args); gone while an old door hangs NOW in 102 (enemies.zs, AjarLodger.TimesLaw)
_first = len(m.things)
m.thing(832, 500, 20005, angle=270, args=(320, 102, 105))
mark("bay C lodger", _first)

# The photograph at the lodge (PLAN.md, "The photograph at the lodge: the design" and "..., as built"; hanging.zs):
# BEFORE a plate camera on its tripod in yard B, 250 from pier D's mouth, its lens to it, 160 east of his way from
# pier E to pier D (solid, radius 10, 64 clear round it); its shutter goes once, when a colour door is first hung in
# 144 (map24.zs, TendCamera). The photograph it takes hangs THEN and NOW, from the first tic, on the lobby's west wall
# between frame 105 and the painting THE FIRST DOOR (the wall's 288..352 at eye height): THEN the bare print, NOW the
# same ringed in red with the card NOT STAFF. WHO? under it (MAP11's notice). After every thing of the level, so that
# their places and their thinning by skill stay as they were
CAMERA = (1952, -320)
PHOTO_T, CAMERA_T = 20214, 20213
m.thing(CAMERA[0], CAMERA[1] + 2 * OFF[1], CAMERA_T,
        angle=int(round(math.degrees(math.atan2(-512 - CAMERA[1], 1792 - CAMERA[0])) % 360)))
for _then in (0, 1):
    m.thing(1, 320 + _then * OFF[1], PHOTO_T, angle=0, height=18, args=(1 - _then,))      # (args[0] 1: NOW's, marked)

# The builders' board BEFORE (PLAN.md, "MAP24 and the story: one history", item 5; tools/gfx_siteboard.py, the model;
# hanging.zs, AjarSiteBoard): what the wing is built for: rooms for the clock department's clocks. It stands in yard A
# facing pier C, 256 south of its mouth: the first thing before him as he comes out of the ten-year door, in the middle of
# that doorway from bay C THEN too, and beside his way west to the plot's gate. 134 wide; clear of it 125 to the dig's
# railing in the east, the open yard on the other sides
SITE_BOARD, SITE_BOARD_T = (832, 320), 20215
m.thing(SITE_BOARD[0], SITE_BOARD[1] + 2 * OFF[1], SITE_BOARD_T, angle=90)

# The hall's first company THEN (task map24-company, 2026-12-20): THEN has no monsters but the kept animals and those
# that come once a door has joined the times (STORY.md, "Monsters THEN, the rule"). The nine placed above become
# ambushers (cause 63, AjarHandler.AmbushTick) on the cause COMPANY, which map24.zs sets the first tic he stands THEN;
# they come where they stood, facing as they faced, about a second after (the ambush's own 20..45 tics). Not cause 64:
# the ten-year door joins THEN and BEFORE from the start (PLAN.md). Every thing keeps the difficulties it had: the nine
# their own turns among the placed monsters, and the monsters of their kinds placed after them theirs, as fixed
# difficulties (an ambusher is no longer in the count of its kind)
_was = m._skills()
for _i in COMPANY_THINGS:
    _t = m.things[_i]
    m.things[_i] = dict(x=_t["x"], y=_t["y"], type=ajarmap.AMBUSH_T, angle=_t["angle"],
                        args=(ajarthen.AMBUSH_CAUSE, _t["type"], 0, 0, COMPANY * 16 + 1), skill=_was[_i])
for _i in range(COMPANY_THINGS.stop, len(m.things)):
    if m.things[_i]["type"] in (ZOMBIE, SERGEANT, IMP) and "skill" not in m.things[_i]:
        m.things[_i]["skill"] = _was[_i]
assert m._skills() == _was
t.cause(1344, 200, COMPANY, 2)                                          # (THEN, in the hall: no sectors, no lever)

SKILLS = m._skills()
BUDGET = {}
for part in dict.fromkeys(p for _, p in PART_OF):
    idx = [i for i, p in PART_OF if p == part]
    for level in (3, 1):
        BUDGET[(part, level)] = budget.reckon([m.things[i] for i in idx], [SKILLS[i] for i in idx], level)
ALL = [i for i, _ in PART_OF]
for level in (3, 1):
    BUDGET[("the level", level)] = budget.reckon([m.things[i] for i in ALL], [SKILLS[i] for i in ALL], level)
MONSTERS = {lv: sum(budget.reckon([m.things[i] for i in ALL], [SKILLS[i] for i in ALL], lv)["monsters"].values())
            for lv in (1, 2, 3, 4)}
assert 90 <= MONSTERS[3] <= 120, MONSTERS
r = BUDGET[("the level", 3)]
assert r["dmg"] >= 1.6 * r["hp"], budget.line("the level", r, 3)

PUZZLE = puzzle24.PUZZLE24

# THE LOOK (PLAN.md, "Look: MAP24, the endurance wing"): AJAR_LOOK24 unset (or mix) Vadim's choice (tools/look24.py,
# MIX: BEFORE look 2, THEN and NOW look 4), 1, 2, 3 a look for every group, 4 look 4 THEN and NOW; 0 the plain level,
# and the look's files are not imported. Last, so that its decor things come after every other thing
import os                                                               # noqa: E402
if (os.environ.get("AJAR_LOOK24") or "mix").strip() != "0":
    import sys                                                          # noqa: E402
    import look24                                                       # noqa: E402
    LOOK24 = look24.dress(sys.modules[__name__])

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["budget"]:
        for (part, level), r in BUDGET.items():
            print(budget.line(part, r, level))
        print("monsters by skill:", MONSTERS)
    else:
        sys.stdout.write(m.textmap())
