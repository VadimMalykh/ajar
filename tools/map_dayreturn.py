"""Act 3, level 2: "Day Return" (MAP22). PLAN.md, "MAP22 "Day Return": the
first version, as decided", "... the first playable version", "MAP22: BLUE's
ambush ... gated" and "MAP22 bigger"; the puzzle is tools/puzzle22.py, the
level's script src/zscript/map22.zs.

All of MAP10's town twice (tools/ajarthen.py, src/zscript/then.zs):
  NOW   MAP10's own, at night, at MAP10's own coordinates: the old bus, the
        kiosk (a secret, its bell seen and shot only through a shutter left
        up THEN), the shelter, the depot with its company, the theatre
        (MAP03's excerpt with MAP03's monsters and pick-ups), the night room
        over the shelter, whole (frame 105; its hole down into the shelter
        shut by Doom's stone); the other stop with the old 20; the
        observatory (library and dome: key 3 lies on the dome's floor); the
        museum (great hall, gallery, cellar; PINK's store a secret). No hotel,
        no station: doors 1 and 5 of the old bus are Doom's stone.
  THEN  forty years earlier, by day, NOW + OFF (12288 north): the new bus, the
        kiosk shut (its door a plain wall; behind its barred window the same
        room as NOW's, bare), the shelter, the depot (the clocked door leans
        in its fitters' corner, under their tag: FOUND IN THE YARD. NOT
        OURS.), the theatre, the other
        stop with the new 20, the observatory, the museum, and the two places
        the fixed lines go, the hotel (MAP02, line 1) and the station (MAP05,
        line 5; YELLOW on its far platform), the excerpts as MAP10 lifts them
        out (ajarmap.excerpt) but with no monsters and no pick-ups. Behind the
        shelter's brass door (keys 3 and 4) a stair up to the night room:
        BLUE's far side THEN west of a gate (a bolted door, bolted on its east
        side), the brass frame HOME and frame 125 east of it.

The 10's doors (south face 1..6, back 7 and 8), THEN / NOW:
  1  the hotel (doorway 1)                 / Doom's stone
  2  frame 121, RED hangs in it             / frame 101
  3  GREEN's far side, shut (no GREEN)      / the same
  4  frame 124, any door                    / frame 104, any door
  5  the station (doorway 2)                / Doom's stone
  6  frame 123, brass, any door, no twin    / MAP10's brass frame, stone in it
  7  frame 122                              / frame 102
  8  the 20's door 1 (doorway 4)            / the same (doorway 3)
The 20's doors (south face 1..3, back 4), the same at both times: 1 door 8 of
the 10; 2 the pit under the theatre's stage door (doorways 6 THEN, 5 NOW); 3
frames 126 / 106, any door; 4 the observatory's library (doorways 8, 7). No
frame of a bus is the clocked door's alone; 105 / 125 in the night room are.
Far sides at both times (Times.far): RED in the theatre's foyer, YELLOW in the
depot's south wall, BLUE in the night room's west end. Locked doors (both
sides): the museum's (key 1), the dome's (key 2), the shelter's brass door
(keys 3 and 4).

The turn (map22.zs): the first time the clocked door hangs in a twinned
frame. Ambush cause 64 (the turn) brings every THEN place its company, each
when the player is next there (near=); three of them carry keys (args[4]): key
1 the hotel lobby's baron, key 2 the theatre's baron in the orchestra pit, key
4 the museum's mancubus in the great hall. Key 3 taken (cause 3): the dome's
ambush now. Cause 65 with args[4] 34: keys 3 and 4 both in hand, the last
fight at the stop then. BLUE taken (cause 10 + BLUE): the theatre now's
ambush, an arch-vile with it. The gate's bolt drawn (AMBUSH_BOLTS): a small
company west of it.

The peace's long causes (PLAN.md, "MAP22: the second version of the peace:
the depot's gate and the first-aid posts"; DGATE and POSTS below), each one
fixture at two times, worked THEN where it stands and found NOW at that very
spot: the depot's bus gate onto the lane (cause 2210, its leaves tag 2203; its
lever inside the depot), down at the start, and NOW as it was left THEN; three
first-aid posts (causes 2211 the stop, 2212 the depot, 2213 the other stop;
shutters tags 2204..2206), each a niche with a roll shutter and a handle, two
medikits and two stimpacks in it (AjarKept, src/zscript/left.zs): THEN while
left out, NOW while put away, gone at both once taken at either. And (PLAN.md,
"MAP22: the kiosk's shutter, a long cause that opens a secret") the kiosk's
roll shutter behind its bars (cause 2214, its sectors tag 2207; its handle
THEN on the fence beside the canopy, x -256..-192), down at the start: NOW the
bell behind it can be seen and shot only while it was left up THEN.
"""
import math
import os

import ajarmap
import ajarthen
import budget
import dress28
import map_hinges10 as ten
import map_hinges2
import map_hinges3
import map_hinges5
import puzzle22
import square22
from ajarmap import RED, BLUE, GREEN, YELLOW, far_id, HOME
from ajarthen import Times, NOW, THEN, THEN_ID
from udmf import Map, rect, MONSTERS

m = Map()
OFF = (0, 12288)                    # THEN is NOW shifted by this: the NOW theatre (to y -2464) and the THEN theatre
                                    # (from y 7552) lie either side of the half (6144 + AT's y)
AT = (0, -200)                      # the AjarThen thing, in the square NOW
t = Times(m, off=OFF, at=AT, old=True)      # a door left hanging: the old door rule (2026-11-28, PLAN.md, "The two
                                            # laws in MAP21, MAP22 and MAP24"): RED hung THEN in 121 is old RED NOW in 101
if ten.LOOK:
    import gfx_square
    m.align |= gfx_square.ALIGNED

D, DY, LINE, NX, NY = ten.D, ten.DY, ten.LINE, ten.NX, ten.NY
HX, SX, TY = ten.HX, ten.SX, ten.TY
Q, FENCE, BRICK = ten.Q, ten.FENCE, ten.BRICK
PAVE, STOP, SQUARE, SEAT, WOOD, OPEN = ten.PAVE, ten.STOP, ten.SQUARE, ten.SEAT, ten.WOOD, ten.OPEN
STALLS, FOYER, BACKSTAGE = ten.STALLS, ten.FOYER, ten.BACKSTAGE
NIGHT, DAY = ten.NIGHT, 224         # the square's light NOW (MAP10's) and THEN
LIVERY = {NOW: "B", THEN: "E"}      # the old bus (gfx_bus) and the new one (gfx_dayreturn)
STONE = "TANROCK2"                  # Doom's stone (as MAP21's), where a way was THEN and is not NOW
BRASS = ("AJXA", "AJXAF")
TOWN_DEFAULT = "mix"                # THE LOOK (below): AJAR_TOWN unset is "mix", Vadim's picks (look22.MIX)


def then_look_name(slot):
    """THEN's name of the look's picture of a slot without parameters (AJJ<look><slot>0), or None in the plain level
    (AJAR_TOWN=0, no look)."""
    if (os.environ.get("AJAR_TOWN") or TOWN_DEFAULT).strip() == "0":
        return None
    import look22
    n = look22.setting(TOWN_DEFAULT)
    lk = look22.MIX[look22.gfx_look22.SLOTS[slot]["group"]] if n == "mix" else n
    return f"AJJ{lk}{slot}0"


SKY_TAG = 2200                      # THEN's sky sectors: the day sky (a sky transfer, Static_Init 255)
SQUARE_TID = 2201                   # the square's company NOW, woken by the turn (map22.zs)
KIOSK = ten.KIOSK
TURN, LAST_KEYS = 64, 65            # ambush causes (ajar.zs): the turn; the two keys args[4] names in hand (34)
DAYLIGHT = 40                       # THEN the excerpts are this much lighter than in MAP10
SKY_LOW, SKY_TOP = ajarmap.BUS_H, 512   # the square's sky NOW (nothing taller than the bus); THEN's open air over the
                                    # square (HOUSES ROUND THE SQUARE THEN, below), the High Street's and the depot's


class At:
    """The map as one copy (ajarthen.Copy) sees it: every point given in NOW's
    coordinates is put at that copy's, so that ajarmap's pieces and MAP10's
    code can build either time unchanged."""

    def __init__(self, c):
        self.__dict__.update(c=c, dx=c.dx, dy=c.dy)

    def P(self, p):
        return (p[0] + self.dx, p[1] + self.dy)

    def sector(self, poly, **k):
        return m.sector([self.P(p) for p in poly], **k)

    def line(self, a, b, **k):
        m.line(self.P(a), self.P(b), **k)

    def cut(self, *pts):
        m.cut(*(self.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        m.thing(x + self.dx, y + self.dy, type, **k)

    def __getattr__(self, k):
        return getattr(m, k)

    def __setattr__(self, k, v):
        setattr(m, k, v)


AT_ = {c.when: At(c) for c in t.copies}


# --- MAP10's helpers (map_hinges10.py), for a copy --------------------------------------------------------------
def low(floor=0, wall=None, ctex=None):
    return ten.low(floor, wall, ctex)


def over(S, a, b, tex, **k):
    if tex:
        S.line(a, b, upper=tex, dontpegtop=True, **k)


def porch(S, box, tex, sides, peg=True):
    x1, y1, x2, y2 = box
    ends = dict(S=((x1, y1), (x2, y1)), E=((x2, y1), (x2, y2)), N=((x2, y2), (x1, y2)), W=((x1, y2), (x1, y1)))
    for side in sides if tex else ():
        S.line(*ends[side], upper=tex, **(dict(dontpegtop=True) if peg else dict(exact=True)))


def pieces(S, fixed, starts, axis, tex, **k):
    for s in starts if tex else ():
        a, b = ((s, fixed), (s + 64, fixed)) if axis == "x" else ((fixed, s), (fixed, s + 64))
        S.cut(a, b)
        S.line(a, b, mid=tex, **k)


def bars(S, a, b, out, floor, thick=16, near=None, far=None):
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    S.sector([a, b, d, c], floor=floor + 32, ceil=floor + 96, light=170, wall="AJTRIM" if near else "AJBRICK",
             ftex="AJTRIMF", ctex="AJTRIMF")
    S.line(a, b, mid="AJWIN", midboth=True, blocking=True)
    if near:
        S.line(a, b, upper=near, lower=near, dontpegtop=True, dontpegbottom=True)
    if far:
        S.line(c, d, upper=far, lower=far, dontpegtop=True, dontpegbottom=True)


def stone(S, a, b, out, floor=0, trim=None):
    """NOW: Doom's stone in a way that was there THEN (a door of the bus, a
    frame): a shallow recess with the stone at its back."""
    p = lambda q: (q[0] + out[0] * 16, q[1] + out[1] * 16)
    wall, flat = trim or ("AJTRIM", "AJTRIMF")
    S.sector([a, b, p(b), p(a)], floor=floor, ceil=floor + 96, light=150, wall=wall, ftex=flat, ctex=flat)
    S.line(p(a), p(b), mid=STONE, dontpegbottom=True)


def things(S, kind, *spots, angle=0, **k):
    for x, y in spots:
        S.thing(x, y, kind, angle=angle, **k)


def to_now(c, place):
    """An excerpt's recess place (in the map's coordinates) in NOW's."""
    a, b, out, floor = place
    return (a[0] - c.dx, a[1] - c.dy), (b[0] - c.dx, b[1] - c.dy), out, floor


ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE = 3004, 9, 3001, 3002, 58
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, ARACH, PAIN, VILE = 65, 69, 3003, 66, 3006, 3005, 67, 68, 71, 64
SHOTGUN, SUPER, CHAINGUN, LAUNCHER, PLASMA, SHELLS, SHELLBOX, CLIP, AMMOBOX, ROCKETS, ROCKETBOX, CELLS, CELL = (
    2001, 82, 2002, 2003, 2004, 2008, 2049, 2007, 2048, 2010, 2046, 17, 2047)
STIM, MEDIKIT, BONUS, HELMET, ARMOR, MEGARMOR, SPHERE, BERSERK, MEGA, BACKPACK = (
    2011, 2012, 2014, 2015, 2018, 2019, 2013, 2023, 83, 8)
CANDLE, CANDELABRA, LAMP, TECHLAMP = 34, 35, 2028, 86
PICKUPS = (set(budget.AMMO) | set(budget.HEAL) | set(budget.ARM) | set(budget.WEAP)
           | {MEGA, 2022, 2024, 2025, 2026, 2045, 5, 6, 13, 38, 39, 40})
GORE = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 79, 80, 81}          # what was left lying about in part 1


def peaceful(first_thing, first_sector):
    """THEN: what an excerpt brought along since these indices loses its
    monsters and its pick-ups (lamps, furniture and scenery stay: nothing lies
    about in a town at peace), and its rooms are lit by day."""
    m.things[first_thing:] = [th for th in m.things[first_thing:]
                              if th["type"] not in MONSTERS | PICKUPS | GORE]
    for s in m.sectors[first_sector:]:
        s["light"] = min(255, s["light"] + DAYLIGHT)


# =================================================================================================================
# THE SQUARE, THE BUS, THE SHELTER, THE LANE (both times, MAP10's plan)
# =================================================================================================================
TIMETABLE28 = "AJ28DT2"                 # THEN the shelter's timetable: MAP28's sheet (MAP22's rows, each line's hours,
                                        # N4 at night under a rule; gfx_return_dressb.timetable28): AJ22TT until
                                        # 2026-12-11 (PLAN.md, "MAP22: the town THEN behind the square's gate", C)
MOUTHS = {}         # (copy, door number 1..8): its mouth (NOW's coordinates)
LANE_LAMPS_THEN = ((-256, 424), (288, 424))     # THEN on the lane's north side (MAP28's and MAP29's; task square-now)
for c in t.copies:
    S, L, then = AT_[c.when], (DAY if c.then else NIGHT), c.then
    ajarmap.fitted(S, (-512, -640, 224, -48), [
        ((-448, -640, -256, -576), low(wall="AJQK", ctex="AJQSC")),              # before the kiosk: its canopy
        ((-512, -432, -448, -304), low(wall="AJQMP")),                           # before the museum's door
        ((-192, -400, -64, -368), SEAT), ((64, -400, 192, -368), SEAT),
    ], floor=0, light=L, **PAVE, **SQUARE)
    porch(S, (-448, -640, -256, -576), Q("AJQKF"), "NEW", peg=False)
    porch(S, (-512, -432, -448, -304), Q("AJQMF"), "NES", peg=False)
    for a, b in (((-512, -640), (-512, -432)), ((-512, -304), (-512, -128))):    # the museum's side of the square
        S.cut(a, b)
        if ten.LOOK:
            S.line(a, b, mid="AJQM")
    pieces(S, -512, (-576, -256), "y", Q("AJQMA"))
    pieces(S, -640, (-192,), "x", Q("AJQFA"))
    if c.now:                                        # (x 64..128 until 2026-12-11: the gateway stands there now. THEN
        pieces(S, -640, (-64,), "x", Q("AJQFB"))     # a plain panel in the look; since 2026-12-13 the fence there is
                                                     # MAP29's, two-sided, before the forecourt: no piece of its own)
    # (the museum's door, a real one with the plate 1, is built with the museum below)
    # the shelter, its roof, the route board; THEN its timetable
    SHELTER = low(wall="AJQS", ctex="AJQSC")
    ajarmap.fitted(S, (224, -208, 512, -48), [
        ((256, -208, 512, -144), SHELTER),
        ((448, -208, 512, -48), SHELTER),
    ], floor=0, light=L + 10, **STOP, **SQUARE)
    if ten.LOOK:
        for a, b in (((256, -144), (448, -144)), ((256, -208), (256, -144)), ((448, -144), (448, -48)), ((448, -48), (512, -48))):
            S.line(a, b, upper="AJQSF", exact=True)
        pieces(S, -208, (448,), "x", TIMETABLE28 if then else "AJQSA")
    # the bus stands free: past its two ends and along the lane behind it
    ajarmap.fitted(S, (-640, -48, -400, 192), [], floor=0, light=L, **PAVE, **SQUARE)
    ajarmap.fitted(S, (400, -48, 640, 192), [], floor=0, light=L, **PAVE, **SQUARE)
    ajarmap.fitted(S, (-640, 192, 640, 448), [
        ((416, 384, 512, 448), low(wall=Q("AJQB"))),                             # under the depot's gate
        ((-192, 304, -64, 336), SEAT), ((64, 304, 192, 336), SEAT),
    ], floor=0, light=L, **PAVE, **SQUARE)
    porch(S, (416, 384, 512, 448), Q("AJQDF"), "SEW", peg=False)
    pieces(S, 448, (-448, 256), "x", Q("AJQFA"))
    pieces(S, 448, (-128,), "x", Q("AJQFB"))
    pieces(S, 640, (64,), "y", Q("AJQFA"))
    pieces(S, -640, (256,), "y", Q("AJQFB"))
    # THEN the bus a true block (HOUSES ROUND THE SQUARE THEN, below; as MAP30's since task map30-square2): its faces'
    # strips laid under the low sky as the square's ground, so that raise_square_sky() raises them with it
    block = dict(block=SKY_TOP) if then else {}
    k1 = len(m.sectors)
    south = ajarmap.bus(S, -400, 0, face=1, floor=0, first=1, free=True, livery=LIVERY[c.when], light=L + 20, **STOP,
                        **block)
    k2 = len(m.sectors)
    north = ajarmap.bus(S, -400, 144, face=-1, floor=0, first=7, slots=(4, 1), free=True, livery=LIVERY[c.when],
                        light=L + 20, **STOP, **block)
    if then:
        for k in (k1, k2):
            m.sectors[k]["ceil"] = SKY_LOW
    ajarmap.bus_ends(S, -400, 0, livery=LIVERY[c.when], block=bool(then))
    for n, mouth in enumerate(south + north):
        MOUTHS[c.when, n + 1] = mouth
    if c.now:
        S.line(*south[3], upper="AJBN0")                                         # 4: the plate lost
        stone(S, *south[0], (0, 1))                                              # 1 and 5: Doom's stone NOW
        stone(S, *south[4], (0, 1))
        stone(S, *south[5], (0, 1), trim=BRASS)                                  # 6: MAP10's brass frame, stone in it
        stone(S, (288, -208), (352, -208), (0, -1), trim=BRASS)                  # ... and the shelter's, facing it
        # (a lamp for GREEN, which is not in the level, is never lit: doors 1, 3, 5 and 6 run nowhere NOW)
        ajarmap.route_board(S, (512, -56), [(1, GREEN), (2, 101), (3, GREEN), (4, 104), (5, GREEN), (6, GREEN),
                                            (7, 102), (8, None)], step=(0, -16))
    else:
        ajarmap.route_board(S, (512, -56), [(1, None), (2, 121), (3, GREEN), (4, 124), (5, None), (6, 123),
                                            (7, 122), (8, None)], step=(0, -16))
    # lamps and benches, at both times
    things(S, LAMP, (-480, -176), (192, -80), (-480, -608), (192, -608), (480, -80), (-616, 424), (616, 424))
    if then:                                         # THEN the two lamps on the lane's north side that MAP28 and MAP29
        things(S, LAMP, *LANE_LAMPS_THEN)            # have there (task square-now: the reference mended)

# THEN every bench a body (task square-now; PLAN.md, "The square with the bus is one place": the reference's own mend,
# MAP30's lane benches: seat 16, ends 28, back 44), facing the bus; its sides THEN the look's bench (the picture MAP30's
# and the forecourt's bench wear by name; the slabs of the other stop keep the look's slot in use)
square22.bench_bodies(m, AT_[THEN], side=then_look_name("BE"))

# THEN door 6: frame 123, brass, any colour door; no twin (the clocked door will not hang there)
t.then.frame(*MOUTHS[THEN, 6], (0, 1), 123, twin=False, trim=BRASS)
# doors 2, 4 and 7: twins at both times, any door, in the bus's ordinary trim. No frame of a bus is the clocked
# door's alone (PLAN.md, "MAP22 bigger"): that it hangs there is the accident
t.frame(*MOUTHS[NOW, 2], (0, 1), 101)
t.frame(*MOUTHS[NOW, 7], (0, -1), 102)
t.frame(*MOUTHS[NOW, 4], (0, 1), 104)
# door 3: GREEN's far side at both times, shut for good (there is no GREEN here)
t.far(*MOUTHS[NOW, 3], (0, 1), GREEN)

# The kiosk NOW (MAP10's secret), seen through bars: shoot its bell. THEN it is shut: its door a plain wall, the
# same room behind its window, bare, and nothing to do in it. At both times a roll shutter behind the bars (8 of bars,
# 8 of shutter: the window's mouth y -640..-656), a long cause like the depot's gate (PLAN.md, "MAP22: the kiosk's
# shutter, a long cause that opens a secret"): 0 down (the start: it shuts sight and shots), 1 up; its handle THEN on
# the fence piece east of the canopy; NOW the handle is dead and the shutter stands as it was left THEN (up: its edge
# rusted, 8 under the window's top). So the bell NOW can be seen and shot only once the shutter was left up THEN
KIOSK_CAUSE, KIOSK_TAG = 2214, 2207     # the shutter's cause (tid); its sectors' tag (THEN and NOW)
KIOSK_SILL, KIOSK_TOP = 32, 96          # the window's sill and top (bars())
KIOSK_UP = {THEN: KIOSK_TOP, NOW: KIOSK_TOP - 8}        # the shutter's edge, up
KIOSK_SHUTTER = {THEN: "AJ22FS", NOW: "AJ22FSN"}        # its face: the posts' slats, new and rusted (gfx_dayreturn)
KIOSK_WINDOW = ((-320, -640), (-256, -640))
KIOSK_HANDLE = ((-256, -640), (-192, -640))             # the fence piece east of the canopy (the notice is the next)
KIOSK_ROOM = {NOW: dict(light=170, color=ten.ROSE, wall="AJSAFE"),
              THEN: dict(light=DAY - 64, wall=Q("AJQS") or "AJSAFE")}     # THEN: by day but dim; the look's steel
for c in t.copies:
    S = AT_[c.when]
    S.sector(rect(-464, -720, -240, -656), ceil=112, **KIOSK_ROOM[c.when])
    S.sector(rect(-464, -848, -240, -720), ceil=112, **KIOSK_ROOM[c.when], special=1024 if c.now else 0)
    (wa, wb), side = KIOSK_WINDOW, KIOSK_ROOM[c.when]["wall"]
    bars(S, wa, wb, (0, -1), 0, thick=8, near=Q("AJQK"))
    S.sector(rect(wa[0], -656, wb[0], -648), floor=KIOSK_SILL, ceil=KIOSK_SILL, light=170, wall=KIOSK_SHUTTER[c.when],
             side=side, ftex="AJTRIMF", ctex="AJTRIMF", id=KIOSK_TAG,
             raw=ajarthen.heights(ceils=(KIOSK_SILL, KIOSK_UP[c.when])))
    for x in (wa[0], wb[0]):                            # the shutter's channels
        S.line((x, -648), (x, -656), mid="AJTRIM")
Sn = AT_[NOW]
ajarmap.bolted(Sn, (-448, -640), (-384, -640), (0, -1), 0, KIOSK, line_id=305)
ajarmap.unbolt(Sn, (-464, -720), (-240, -720), KIOSK)
Sn.cut((-320, -848), (-256, -848))
Sn.line((-320, -848), (-256, -848), special=11, args=(KIOSK, 32), impact=True, mid="AJTARG", exact=True)
t.cause(-352, -688, KIOSK_CAUSE, 2, tag=KIOSK_TAG, start=0)                    # (THEN, in the shut kiosk)
t.lever(*KIOSK_HANDLE, KIOSK_CAUSE, foot=False, tex={NOW: "AJ22KLN", THEN: "AJ22KL"})

# =================================================================================================================
# THE GATE AND THE HIGH STREET (PLAN.md, "MAP22: the town THEN behind the square's gate"; Vadim, 2026-12-11: "Also
# as we have city THEN, logical to have it in map22, right? Just gate can be closed, so we won't make map22
# essentially bigger"). MAP29's square is this square at + (2176, 704) (map_return_square.MX, MY): its fence at y 64
# is the square's south side here, its gate x 2224..2352 is GATE here, its street runs south from it.
# - The gateway, at both times: two stone piers in the square's south side (16 wide, outside the gate's 128), a
#   passage 16 deep (y -656..-640) under a stone soffit at GATE_TOP, the lintel over it to the wall's top (144). No
#   sky in the gateway: what is seen through it is cut by the lintel, never by the square's sky (at 144, as before).
# - THEN the gate at the passage's far end: MAP29's iron bars (AJ8XG, as GATE_BARS there), shut for good, a blocking
#   middle texture (MAP29's own gate has no words: nothing to use). Its top rail just under the soffit, the spikes
#   in the lintel (BARS_SCALE). Behind it MAP29's forecourt and the High Street's first 896, seen and never entered,
#   by day: the slabs, the gate's bench facing it, the gate's lamp, the street clock on its post by the gate's east
#   end, the carriageway between kerbed pavements, the lamps, the fronts to 512 under the sky at 512 in MAP29's
#   order (the department store and MAP08's houses west, MAP09's houses and the telephone exchange east), and the
#   far end closed by a cross street's far side (MAP08's houses, their shops shut). The street's doorways are shut
#   or plain front (the store's dock doorway plain, the night room's hall plain, the exchange's door shut in its
#   porch, the first-aid post a picture). No frame, no door, no pick-up, no monster, nothing that sounds.
# - NOW the same gateway walled up: the piers and the lintel weathered, NOW's fence panels in the opening at the
#   passage's far end; nothing behind.
GATE = (48, 176)                        # the gate's x (MAP29's 2224..2352)
GATE_PIERS = ((32, 48), (176, 192))
GATE_Y, GATE_BACK = -640, -656          # the square's south side; the passage's far end, where the gate stands
GATE_TOP = 128                          # the soffit: the bars' top rail just under it, the lintel 128..144 over it
GATE_STONE = {THEN: "AJ22GP", NOW: "AJ22GPN"}           # the piers' and the lintel's stone (gfx_dayreturn.gateway)
GATE_BARS, BARS_SCALE = "AJ8XG", 1.15   # MAP29's (MAP08's) iron gate, 160 high: its top rail at 120, spikes hidden
GATE_LIGHT = 8                          # the passage this much darker than the square (24 read as a black
                                        # hole NOW from across the square)
HS = dict(WF=-128, EF=224, CW=(-48, 144), FORE_S=-960, END=-1856, CROSS=(-2048, -1856), CROSS_X=(-320, 416))
HS_PAVE = 8                             # the pavements' height (MAP29's PAVE)
HS_LOOK = dict(asphalt="AJJ1AS", slabs="AJJ1PV", soffit="AJJ1SC", kerb="AJ28DKB", fence="AJJ1QF0",
               seat="AJJ1BE", seat_side="AJJ1BE0")     # MAP22's look 1, Working Day, as MAP28 and MAP29 write it
HOUSES_W, HOUSES_E = "AJ8XS", "AJ9XS"   # MAP29's fronts: MAP08's houses (shops, shut), MAP09's (doors as pictures)
STORE_FRONT, BLIND, BLIND_SLOT = "AJ8Y3", "AJ29W1", "AJ29W2"    # the department store (MAP08's look 3), blinds down
EXCH, EXCH_WIN, EXCH_PORCH, EXCH_SIGN = "AJ9Y1", "AJ9YB1", "AJ9YP1", "AJ29S2"     # the telephone exchange (MAP09's)
FIRST_AID_FRONT = "AJ29FA"              # MAP29's first-aid post on the forecourt's west wall, its plate over a pier
EXCH_PORCH_BOX = (224, -1616, 256, -1488)               # MAP29's (2400, -912, 2432, -784)
EXCH_DOOR = (-1584, -1520)              # its shut door's y, in a reveal 4 deep at the porch's back
GATE_BENCH = dict(seat=(64, -872, 160, -848), back=(56, -880, 168, -872),
                  ends=((56, -872, 64, -848), (160, -872, 168, -848)))      # MAP29's BENCH, facing north to the gate
STREET_CLOCK = (160, -688)              # the street clock on its post, by the gate's east end, in sight through it
STREET_CLOCK_T = 20222                  # town.zs AjarTownStand: look 1's post with its clock going, at 11.40 (args 1):
                                        # MAP22's own THEN (MAP29's Map29Clock shows 23.50 outside MAP29's script)
HS_LAMPS = [(-104, -904), (28, -856), (-104, -1124), (-104, -1584), (200, -1344), (200, -1824)]   # MAP29's, the
                                        # gate's by the bench's west end; Doom's lamp, as MAP22's square has them
m.align |= {HOUSES_W, HOUSES_E, STORE_FRONT, BLIND, BLIND_SLOT, EXCH, EXCH_WIN}    # (laid by their place, as MAP29)


def high_front(S, x, y1, y2, tex, windows=()):
    """A run of a front at x from y1 to y2 (NOW's coordinates) in `tex`, the pieces starting at `windows` (y,
    texture) 64 long in theirs (map_secondfix.front)."""
    cur = y1
    for y, w in sorted(windows):
        assert cur <= y and y + 64 <= y2 and (y % 64 == 0 or w not in m.align), (x, y1, y2, y)
        if cur < y:
            S.cut((x, cur), (x, y))
            S.line((x, cur), (x, y), mid=tex)
        S.cut((x, y), (x, y + 64))
        S.line((x, y), (x, y + 64), mid=w)
        cur = y + 64
    if cur < y2:
        S.cut((x, cur), (x, y2))
        S.line((x, cur), (x, y2), mid=tex)


# THEN since task map22-square2 (2026-12-13; HOUSES ROUND THE SQUARE THEN, below): the street open to the sky over the
# gate, as MAP29's and MAP30's (map_asyouwere.gate(): Vadim of MAP30's, "it shouldn't be house above the street. It's
# properly done in map29"): no lintel and no soffit; the forecourt runs on to the square's south side (y GATE_Y) under the
# street's sky; along that line MAP29's fence (the panels a two-sided blocking middle texture, laid from the ground) from
# the street's west front to the west pier; the two piers stone bodies the fence's height (PIER_TOP) under the sky, the
# east one running on to the street's east front (MAP30's: a slab 32 wide between them would be a slot), their faces on
# the square's side blocking (nothing flies over them into the street); the passage between them open to the sky; the
# bars at its far end as before, laid from the ground at their own height (MAP29's), their spikes over the piers. The
# street's two fronts come down to the square's side (high_front below), the houses over the square end at them with
# their returns (HOUSES22). NOW as before: the gateway walled up under its lintel, the square's sky at 144.
GATE_PIERS_THEN = ((32, 48), (176, HS["EF"]))
PIER_TOP = SKY_LOW
for c in t.copies:
    S, L = AT_[c.when], (DAY if c.then else NIGHT)
    stone = GATE_STONE[c.when]
    if c.now:
        S.cut((GATE_PIERS[0][0], GATE_Y), (GATE[0], GATE_Y), (GATE[1], GATE_Y), (GATE_PIERS[1][1], GATE_Y))
        for x1, x2 in GATE_PIERS:                                           # the piers' faces, laid from the ground
            S.line((x1, GATE_Y), (x2, GATE_Y), mid=stone, dontpegbottom=True)
        S.sector(rect(GATE[0], GATE_BACK, GATE[1], GATE_Y), floor=0, ceil=GATE_TOP, light=L - GATE_LIGHT, wall=stone,
                 ftex="AJTRIMF", ctex="AJTRIMF")                            # the passage: the piers' returns, the soffit
        for x in GATE:
            S.line((x, GATE_BACK), (x, GATE_Y), dontpegbottom=True)
        S.line((GATE[0], GATE_Y), (GATE[1], GATE_Y), upper=stone, dontpegtop=True)    # the lintel, 128..144
        S.line((GATE[0], GATE_BACK), (GATE[1], GATE_BACK), mid=FENCE, dontpegbottom=True)  # walled up: the fence's panels
        continue
    (p1, p2), (q1, q2) = GATE_PIERS_THEN
    wf = HS["WF"]
    street_sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=L)
    S.cut((wf, GATE_Y), (p1, GATE_Y), (GATE[0], GATE_Y), (GATE[1], GATE_Y), (q2, GATE_Y))
    S.sector(rect(wf, GATE_BACK, p1, GATE_Y), floor=0, ftex=HS_LOOK["slabs"], wall=HOUSES_W, **street_sky)
    pier = dict(street_sky, floor=PIER_TOP, ftex="AJTRIMF", wall=stone, side=stone)
    S.sector(rect(p1, GATE_BACK, p2, GATE_Y), **pier)
    S.sector(rect(q1, GATE_BACK, q2, GATE_Y), **pier)
    S.sector(rect(GATE[0], GATE_BACK, GATE[1], GATE_Y), floor=0, ftex=HS_LOOK["slabs"], wall=HOUSES_W, **street_sky)
    for x1, x2 in GATE_PIERS_THEN:                                          # the piers' faces on the square's side
        S.line((x1, GATE_Y), (x2, GATE_Y), lower=stone, blocking=True)
    for x in GATE:              # their returns to the passage, pegged as the faces: the stone is not the passage's
        S.line((x, GATE_BACK), (x, GATE_Y), lower=stone)    # wall, so `carried` does not hang it from the passage's sky
    S.line((wf, GATE_Y), (p1, GATE_Y), mid=HS_LOOK["fence"], midboth=True, blocking=True, dontpegbottom=True,
           exact=True)

# THEN: the gate, and behind it the forecourt, the street, the cross street at its end
St = AT_[THEN]
WF, EF, (CW1, CW2), FORE_S, END = HS["WF"], HS["EF"], HS["CW"], HS["FORE_S"], HS["END"]
(XS1, XS2), (CS1, CS2) = HS["CROSS_X"], HS["CROSS"]
SEAT_HS = dict(ftex=HS_LOOK["seat"], side=HS_LOOK["seat_side"])
OPEN_HS = dict(ceil=512, ctex="F_SKY1", light=DAY)
ajarmap.shaped(St, (WF, FORE_S, EF, GATE_BACK), [
    (GATE_BENCH["seat"], dict(SEAT_HS, floor=16)), (GATE_BENCH["back"], dict(SEAT_HS, floor=44)),
    (GATE_BENCH["ends"][0], dict(SEAT_HS, floor=28)), (GATE_BENCH["ends"][1], dict(SEAT_HS, floor=28))],
    floor=0, ftex=HS_LOOK["slabs"], wall=HS_LOOK["fence"], **OPEN_HS)
ajarmap.shaped(St, (WF, END, EF, FORE_S), [((CW1, END, CW2, FORE_S), dict(floor=0, ftex=HS_LOOK["asphalt"]))],
               floor=HS_PAVE, ftex=HS_LOOK["slabs"], side=HS_LOOK["kerb"], wall=HOUSES_W, **OPEN_HS)
ajarmap.shaped(St, (XS1, CS1, XS2, CS2), [
    ((XS1, CS2 - 32, CW1, CS2), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"])),
    ((CW2, CS2 - 32, XS2, CS2), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"])),
    ((XS1, CS1, XS2, CS1 + 32), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"]))],
    floor=0, ftex=HS_LOOK["asphalt"], side=HS_LOOK["kerb"], wall=HOUSES_W, **OPEN_HS)
St.line((GATE[0], GATE_BACK), (GATE[1], GATE_BACK), mid=GATE_BARS, midboth=True, blocking=True, dontpegbottom=True,
        exact=True)                     # (MAP29's: laid from the ground, 160 high; until 2026-12-13 scaled to its soffit)
# the exchange's porch, its shut door in a reveal, its sign under the porch's edge
px1, py1, px2, py2 = EXCH_PORCH_BOX
St.sector(rect(*EXCH_PORCH_BOX), floor=HS_PAVE, ceil=128, light=DAY - 16, wall=EXCH_PORCH, ftex=HS_LOOK["slabs"],
          ctex=HS_LOOK["soffit"])
St.line((EF, py1), (EF, py2), upper=EXCH, dontpegtop=True)
St.sector(rect(px2, EXCH_DOOR[0], px2 + 4, EXCH_DOOR[1]), floor=HS_PAVE, ceil=HS_PAVE + 96, light=DAY - 40,
          wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
St.line((px2, EXCH_DOOR[0]), (px2, EXCH_DOOR[1]), upper=EXCH_PORCH, dontpegtop=True)
St.line((px2 + 4, EXCH_DOOR[0]), (px2 + 4, EXCH_DOOR[1]), mid="AJHDOR")
St.cut((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]))
St.line((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]), mid=EXCH_SIGN, upper=EXCH, dontpegtop=True)
# the fronts, in MAP29's order from the gate south (its windows on the same bays: the y here is MAP29's less 704)
high_front(St, WF, FORE_S, GATE_Y, HOUSES_W, windows=((-848, FIRST_AID_FRONT),))    # (to the square's side: the
high_front(St, WF, END, FORE_S, STORE_FRONT, windows=((-1792, BLIND_SLOT), (-1664, BLIND), (-1536, BLIND),   # forecourt's
                                                       (-1152, BLIND_SLOT), (-1024, BLIND)))                # north part,
high_front(St, EF, -1360, GATE_Y, HOUSES_E)                                                                 # the east pier)
high_front(St, EF, -1488, -1360, EXCH, windows=((-1472, EXCH_WIN),))
high_front(St, EF, END, -1616, EXCH, windows=((-1792, EXCH_WIN), (-1728, EXCH_WIN)))
# the cross street: the corners' sides, its two ends, its far side across the whole of it (MAP08's houses, shut)
for a, z, tex in (((XS1, CS2), (WF, CS2), STORE_FRONT), ((EF, CS2), (XS2, CS2), EXCH),
                  ((XS1, CS1), (XS1, CS2), HOUSES_W), ((XS2, CS1), (XS2, CS2), HOUSES_E),
                  ((XS1, CS1), (XS2, CS1), HOUSES_W)):
    St.line(a, z, mid=tex)
for x, y in HS_LAMPS:
    St.thing(x, y, LAMP)
St.thing(*STREET_CLOCK, STREET_CLOCK_T, angle=90, args=(1,))

# =================================================================================================================
# THE NIGHT ROOM, over the shelter: the same plan at both times
# =================================================================================================================
# THEN (PLAN.md, "MAP22: BLUE's ambush with an arch-vile; the way out is gated"): ajarmap.way_home's room, but gated:
# a wall 16 thick across it at GATE_X, a bolted door in it on the runner (the bolt on its east side) and a barred
# window either side. West of it BLUE's far side THEN and the stair's landing; east of it the brass frame HOME
# (BLUE's alone) and, in the south wall, frame 125 (the clocked door's alone). The only way of arriving east of
# the wall is the clocked door in 125, and its unbolt line (GATE_LINE_Y) is crossed on coming out of that frame.
# The way in from below: the shelter's brass door (keys 3 and 4) and a stair up to it.
# NOW: one room, the wall down (a stub of it at the north wall and at the south wall); BLUE's far side NOW, frame
# 105 (twin of 125), Doom's stone where HOME is THEN. MAP10's hole down into the shelter is shut: the short passage
# north of the room ends in Doom's stone (with the hole open the level could be lost: puzzle22.py).
St = AT_[THEN]
GATE_X = NX + 192                       # the wall's west face; its east face is GATE_X + 16, the east part 112 wide
GATE_TAG, GATE_LINE = 2202, 311         # the bolted door's sector tag; its line on the bolt side (USE opens it)
GATE_LINE_Y = NY + 32                   # the unbolt line across the east part, just north of frame 125's mouth
CLOCK5 = ((NX + 216, NY), (NX + 280, NY))  # frames 105 / 125: their mouth in the south wall, 8 from the gate's wall
WALL_STUB = 64                          # NOW: the length of each stub of the wall left standing
NIGHT_ROOM = dict(ceil=LINE + 160, light=150, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=LINE)
RUNNER_ROW = (NY + 96, NY + 160)
on_runner = lambda ys: (lambda i, j: (ys[j], ys[j + 1]) == RUNNER_ROW)
WEST_YS = [NY, NY + 96, NY + 160, NY + 256]
EAST_YS = [NY, GATE_LINE_Y, NY + 96, NY + 160, NY + 256]
ajarmap.room(St, [NX, GATE_X], WEST_YS, on_runner(WEST_YS), **NIGHT_ROOM)
ajarmap.room(St, [GATE_X + 16, NX + 320], EAST_YS, on_runner(EAST_YS), **NIGHT_ROOM)
ajarmap.bolted(St, (GATE_X, NY + 96), (GATE_X, NY + 160), (1, 0), LINE, GATE_TAG, line_id=GATE_LINE)
ajarmap.unbolt(St, (GATE_X + 16, GATE_LINE_Y), (NX + 320, GATE_LINE_Y), GATE_TAG)
for y in (NY + 16, NY + 176):                       # the barred windows, 16 of wall either side of each
    bars(St, (GATE_X, y + 64), (GATE_X, y), (1, 0), LINE, near="AJXW2", far="AJXW2")
ajarmap.recess(St, (NX, NY + 96), (NX, NY + 160), (-1, 0), LINE, far_id(BLUE) + THEN_ID, HOME, far_colour=BLUE)
ajarmap.recess(St, (NX + 320, NY + 96), (NX + 320, NY + 160), (1, 0), LINE, HOME, far_id(BLUE) + THEN_ID,
               trim=(f"AJXA{BLUE}", f"AJXF{BLUE}"), home=far_id(BLUE) + THEN_ID, only=True)
for xx in (NX, NX + 320):
    St.line((xx, NY + 96), (xx, NY + 160), id=ajarmap.HOME_MOUTH)
# (the candelabra of way_home, those of the east part moved clear of frame 125's mouth)
things(St, CANDELABRA, (NX + 32, NY + 48), (NX + 32, NY + 208), (NX + 296, NY + 24), (NX + 296, NY + 232))
# NOW
NOW_XS = [NX, GATE_X, GATE_X + 16, NX + 320]
NOW_YS = [NY, NY + WALL_STUB, NY + 96, NY + 160, NY + 256 - WALL_STUB, NY + 256]
for i, (x1, x2) in enumerate(zip(NOW_XS, NOW_XS[1:])):
    ys = NOW_YS if i != 1 else NOW_YS[1:-1]         # the wall's line: its two stubs stand, the middle is open
    ajarmap.room(Sn, [x1, x2], ys, on_runner(ys), **NIGHT_ROOM)
ajarmap.recess(Sn, (NX, NY + 96), (NX, NY + 160), (-1, 0), LINE, far_id(BLUE), far_id(BLUE) + THEN_ID, far_colour=BLUE)
Sn.cut((NX + 320, NY + 96), (NX + 320, NY + 160))
Sn.line((NX + 320, NY + 96), (NX + 320, NY + 160), mid=STONE)
things(Sn, CANDELABRA, (NX + 32, NY + 48), (NX + 32, NY + 208), (NX + 296, NY + 24), (NX + 296, NY + 232))
t.clock_frame(*CLOCK5, (0, -1), 105, floor=LINE, when=(NOW, THEN))
for c in t.copies:                                  # over frames 105 / 125, the room's wall
    over(AT_[c.when], *CLOCK5, "AJXW2")
# the passage north of the room NOW: where MAP10 has its hole down into the shelter, Doom's stone
PASSAGE_END = -240
Sn.sector(rect(384, NY + 256, 448, PASSAGE_END), floor=LINE, ceil=LINE + 96, light=150, wall="AJBRICK",
          ftex="AJTRIMF", ctex="AJTRIMF")
over(Sn, (384, -304), (448, -304), "AJXW2")
Sn.line((384, PASSAGE_END), (448, PASSAGE_END), mid=STONE, dontpegbottom=True)
# THEN: the brass door in the shelter's south wall, where MAP10 has its brass frame; behind it a stair up by
# LINE in four steps of 16, and a landing under the night room's north wall
PASSAGE = dict(light=170, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
ajarmap.stairs(St, (288, -224), (448, -224), (0, -1), 0, LINE, steps=4, depth=16, ceil=LINE + 96, **PASSAGE)
St.sector(rect(288, NY + 256, 448, -288), floor=LINE, ceil=LINE + 96, **PASSAGE)
ajarmap.roomdoor(St, (288, -208), (352, -208), (0, -1), 0, keys="34", skin="AJ22D", line_id=310)   # (the rooms first)
over(St, (304, NY + 256), (448, NY + 256), "AJXW2")
for c in t.copies:                                       # over BLUE's far side (both) and HOME (THEN), the room's wall
    over(AT_[c.when], (NX, NY + 96), (NX, NY + 160), "AJXW2")
over(St, (NX + 320, NY + 96), (NX + 320, NY + 160), "AJXW2")

# =================================================================================================================
# THE DEPOT (YELLOW's far side), beyond the lane, at both times
# =================================================================================================================
FITTERS = (320, 944, 512, 992)          # THEN: the fitters' bench along the north wall, east of the clocked door
PLATE4 = ((192, 992), (320, 992))       # ... the fitters' tag over the clocked door: FOUND IN THE YARD. NOT OURS.
STAND22 = ((192, 972), (320, 972))      # THEN: the door rest under the tag (dress28.rest; MAP28's rests' body, as wide as
                                        # the tag and the wing's), its rail's line; the rail 5 behind it (the
                                        # test's walk stands at (200, 960)), 18 deep, 2 of floor behind it
STAND22_TAGS = (2296, 2297)             # ... its 3D floors, the rail's and the stretchers'
STAND22_CONTROLS = None                 # ... their control sectors (set below: east of everything)
CACHE = (-496, 992, -400, 1056)         # NOW: the cache in the far corner (MAP10's key 2), a secret
for c in t.copies:
    S = AT_[c.when]
    buses = dict(ftex="AJQRF" if ten.LOOK else "AJSTEEL", side=f"AJ{LIVERY[c.when]}US", floor=D + ajarmap.BUS_H)
    feats = [((-448, 384 + DY, -128, 512 + DY), buses), ((128, 448 + DY, 448, 576 + DY), buses),
             ((-64, 576 + DY, 64, 640 + DY), dict(WOOD, floor=D + 48)),
             ((-64, 192 + DY, 64, 256 + DY), dict(low(D), lift=D + 128 - 512))]       # over YELLOW's far side
    if c.then:
        feats.append((FITTERS, dict(ftex="AJWOOD", side="AJWOOD", floor=D + 40)))
        # the fitters' door rest under the tag, where MAP28 leaves the clocked door the night before: MAP28's rests'
        # body (dress28.rest, laid below in this hole; the dressing, 2026-12-11: until then three wall sprites, town.zs
        # Map22Stand), its rail 2 behind the door that leans on it
        feats.append(((STAND22[0][0], STAND22[0][1], STAND22[1][0], 992), dict(d_hole=1)))
    first = len(m.sectors)
    ajarmap.fitted(S, (-512, 192 + DY, 512, 640 + DY), feats, floor=D, light=DAY if c.then else NIGHT,
                   ftex="AJQOC" if ten.LOOK else "AJSTEEL", **OPEN)
    if c.then:
        for i in range(len(m.sectors) - 1, first - 1, -1):
            if m.sectors[i].get("d_hole"):
                del m.sectors[i], m.polys[i]
        dress28.rest(S, *STAND22, 18, D, STAND22_TAGS, back=992 - STAND22[0][1] - 18, front=5, light=DAY,
                     ftex="AJQOC" if ten.LOOK else "AJSTEEL", **OPEN)
    # the gate: out to the lane behind the bus, a step down, and never in. NOW its sill is 8 higher, 56 over the
    # lane: with bones as steps (kennel.zs), a big one killed THEN in the lane is a step 24 high NOW, and 48 from
    # it would let the player into the depot NOW (its cache a secret) without YELLOW (2026-11-28, tools/stepscan.py)
    ajarmap.opening(S, (432, 192 + DY), (496, 192 + DY), (0, -1), D if c.then else D + 8, thick=96)
    for a, b in (((-32, 192 + DY), (32, 192 + DY)), ((432, 192 + DY), (448, 192 + DY)), ((448, 192 + DY), (496, 192 + DY))):
        over(S, a, b, BRICK)
    S.line((432, 448), (496, 448), lower=BRICK, upper="AJTRIM")
    things(S, LAMP, (-488, 968), (-440, 568))
    if c.then:
        S.cut(*PLATE4)
        S.line(*PLATE4, mid="AJ22P4", dontpegbottom=True, exact=True)
        things(S, TECHLAMP, (472, 968))
    else:
        S.sector(rect(*CACHE), floor=D, ceil=D + 112, light=120, wall=BRICK, ftex="AJQOC" if ten.LOOK else "AJSTEEL",
                 ctex="AJTRIMF", special=1024)
t.far((-32, 192 + DY), (32, 192 + DY), (0, -1), YELLOW, floor=D)

# =================================================================================================================
# THE THEATRE (RED's far side), both times: MAP03's foyer, house and the rooms behind; the stage door's ledge
# and the pit, whose doorway is door 8 of the bus at the same time
# =================================================================================================================
THEATRE = {}
for c in t.copies:
    S, ft, fs = AT_[c.when], len(m.things), len(m.sectors)
    places = ajarmap.excerpt(m, map_hinges3.m, (-200, 1352), c.dx, TY + c.dy, nailed=c.now,
                             without=[(224 + c.dx, 912 + TY + c.dy, 672 + c.dx, 1008 + TY + c.dy),
                                      (224 + c.dx, 896 + TY + c.dy, 288 + c.dx, 912 + TY + c.dy)])
    THEATRE[c.when] = [to_now(c, p) for p in places]
    if c.then:
        peaceful(ft, fs)
    else:
        MAP03_NOW = (ft, len(m.things))             # MAP03's monsters and pick-ups, as MAP10 has them
    ajarmap.opening(S, (224, 896 + TY), (288, 896 + TY), (0, 1), 0)              # the stage door
    ajarmap.fitted(S, (224, 912 + TY, 608, 1008 + TY), [
        ((224, 912 + TY, 288, 1008 + TY), dict(floor=0, ftex="AJBOARD", side="AJWOOD")),     # the ledge
    ], floor=-48, ceil=128, light=160 + (DAYLIGHT if c.then else 0), **BACKSTAGE)
    for a, b in (((288, 912 + TY), (608, 912 + TY)), ((608, 912 + TY), (608, 1008 + TY)), ((224, 1008 + TY), (608, 1008 + TY))):
        S.line(a, b, lower=BACKSTAGE["wall"])
    BAR, GREENROOM, HOUSE, CIRCLE = "AJ3B1", "AJ3XG", "AJ3H1D", "AJ3H1B"
    for a, b, tex in (((608, 928 + TY), (608, 992 + TY), BACKSTAGE["wall"]),
                      ((224, 912 + TY), (288, 912 + TY), BACKSTAGE["wall"]),
                      ((224, 896 + TY), (288, 896 + TY), STALLS["wall"]),
                      ((672, 928 + TY), (672, 976 + TY), CIRCLE), ((672, 976 + TY), (672, 992 + TY), CIRCLE),
                      ((-256, 1024 + TY), (-192, 1024 + TY), FOYER["wall"]),
                      ((240, 1488 + TY), (240, 1552 + TY), FOYER["wall"]), ((256, 1488 + TY), (256, 1552 + TY), BAR),
                      ((2112, 992 + TY), (2112, 1056 + TY), BACKSTAGE["wall"]), ((2128, 992 + TY), (2128, 1056 + TY), GREENROOM),
                      ((512, -96 + TY), (640, -96 + TY), HOUSE)):
        over(S, a, b, tex)
    # (the pit's doorway is door 2 of the 20, at the other stop: below)
assert THEATRE[NOW][0] == THEATRE[THEN][0]
_a, _b, _out, _floor = THEATRE[NOW][0]
t.far(_a, _b, _out, RED, floor=_floor)                                          # RED's far side in the foyer


def daylight(first_sector):
    """THEN: this level's own rooms (the museum, the observatory) since this index are lit by day, as the
    excerpts are (peaceful)."""
    for s in m.sectors[first_sector:]:
        s["light"] = min(255, s["light"] + DAYLIGHT)


# =================================================================================================================
# THE OTHER STOP (PLAN.md, "MAP22 bigger"): MAP10's second square at both times, the 20 standing at it: new THEN
# (livery F, gfx_dayreturn), MAP10's old one NOW (C). Its doors, the same at both times: 1 is door 8 of the 10, 2
# the pit under the theatre's stage door, 3 frames 106 / 126 (twins, any door), 4 (in its back) the observatory
# =================================================================================================================
BY = 3168                                           # the 20's south face (MAP10's)
LIVERY20 = {NOW: "C", THEN: "F"}
MOUTHS20 = {}                                       # (copy, door 1..4 of the 20): its mouth
for c in t.copies:
    S, L = AT_[c.when], (DAY if c.then else NIGHT)
    for box, feats in (((-640, BY - 288, 640, BY - 48), [((-192, BY - 208, -64, BY - 176), SEAT),
                                                         ((64, BY - 208, 192, BY - 176), SEAT)]),
                       ((-640, BY - 48, -400, BY + 192), []), ((400, BY - 48, 640, BY + 192), []),
                       ((-640, BY + 192, 640, BY + 432), [])):
        ajarmap.fitted(S, box, feats, floor=0, light=L, **(PAVE if ten.LOOK else dict(ftex="AJ5P1")), **SQUARE)
    STOP2 = STOP if ten.LOOK else dict(ftex="AJ5P1")
    south2 = ajarmap.bus(S, -400, BY, face=1, first=1, slots=(0, 2, 4), free=True, livery=LIVERY20[c.when],
                         light=L + 20, **STOP2)
    north2 = ajarmap.bus(S, -400, BY + 144, face=-1, first=4, slots=(3,), free=True, livery=LIVERY20[c.when],
                         light=L + 20, **STOP2)
    pieces(S, BY - 288, (-320, 384), "x", Q("AJQFA"))
    pieces(S, BY + 432, (128,), "x", Q("AJQFB"))
    pieces(S, BY + 432, (-512,), "x", Q("AJQFA"))
    ajarmap.bus_ends(S, -400, BY, livery=LIVERY20[c.when])
    for n, mouth in enumerate(south2 + north2):
        MOUTHS20[c.when, n + 1] = mouth
    # door 8 of the 10 is door 1 of the 20 (doorways 3 NOW, 4 THEN); door 2 of the 20 is the pit's doorway under the
    # theatre's stage door (5 NOW, 6 THEN): whoever drops off the ledge comes out here
    ajarmap.doorway(S, 3 if c.now else 4, *MOUTHS[c.when, 8], (0, -1), 0, *south2[0], (0, 1), 0)
    ajarmap.doorway(S, 5 if c.now else 6, *south2[1], (0, 1), 0, (608, 928 + TY), (608, 992 + TY), (1, 0), -48)
    things(S, LAMP, (-616, BY - 264), (616, BY - 264), (-616, BY + 408), (616, BY + 408))
t.frame(*MOUTHS20[NOW, 3], (0, 1), 106)                                         # 3: frames 106 / 126, any door

# =================================================================================================================
# THE PEACE'S LONG CAUSES (PLAN.md, "MAP22: the second version of the peace: the depot's gate and the first-aid
# posts"). Each fixture is one fixture at two times: worked THEN where it stands, found NOW at that very spot, forty
# years older. Neither is needed for the way through. (A third, the kiosk's shutter, is built with the kiosk above.)
# =================================================================================================================
# --- the depot's bus gate, in its south wall onto the lane (x 128..256: clear of YELLOW's far side, of the wicket
# and of the lane's poster piece at 256..320). In the wall's thickness (96) a roller shutter at the lane's mouth
# (the leaf, 16 deep) and behind it three steps of 16 up to the depot's ground. A long cause of two settings, 0 down
# (the start), 1 up, worked by a lever on the depot's wall beside it (inside the depot only); NOW the leaf stands as
# it was left THEN (up: open, rusted, its edge 16 under the top), the lever there dead. The leaf never comes down on
# anything standing under it (hold)
DGATE = (128, 256)                      # its x
DGATE_CAUSE, DGATE_TAG = 2210, 2203     # the cause's tid; its leaves' sector tag (THEN and NOW)
DGATE_TOP = 176                         # the passage's ceiling (the lane's ground + 176: the depot's + 128)
DGATE_UP = {THEN: DGATE_TOP, NOW: DGATE_TOP - 16}       # the leaf's top, up
DGATE_LEAF = {THEN: "AJ22GS", NOW: "AJ22GSN"}           # its face: the new shutter, the rusted one (gfx_dayreturn)
DGATE_LEVER = ((256, 192 + DY), (320, 192 + DY))        # on the depot's south wall, east of the gate
for c in t.copies:
    S, L = AT_[c.when], (DAY if c.then else NIGHT)
    gx1, gx2 = DGATE
    S.sector(rect(gx1, 448, gx2, 464), floor=0, ceil=0, light=L, wall=DGATE_LEAF[c.when], ftex="AJTRIMF",
             ctex="AJTRIMF", id=DGATE_TAG, raw=ajarthen.heights(ceils=(0, DGATE_UP[c.when]), hold=True))
    for y1, y2, f in ((464, 480, 16), (480, 496, 32), (496, 192 + DY, D)):
        S.sector(rect(gx1, y1, gx2, y2), floor=f, ceil=DGATE_TOP, light=L, wall="AJTRIM", ftex="AJTRIMF",
                 ctex="AJTRIMF")
    for x in DGATE:                                     # the leaf's channels
        S.line((x, 448), (x, 464), mid="AJTRIM")
    over(S, (gx1, 192 + DY), (gx2, 192 + DY), BRICK)    # the depot's wall over it
t.cause(192, 600, DGATE_CAUSE, 2, tag=DGATE_TAG, start=0)
t.lever(*DGATE_LEVER, DGATE_CAUSE, foot=False, tex={NOW: "AJ22GLN", THEN: "AJ22GL"})

# --- the first-aid posts: at the stop (on the square's wall by the shelter, facing the bus), in the depot (its
# north wall by the fitters' corner), at the other stop (its south fence, facing the 20's door 3; there is no
# shelter there). Each a niche in a wall, 64 wide and 32 deep, its sill 40 over the ground, the plate FIRST AID over
# it on the roll shutter's box, the shutter in the niche's mouth (4 in), and its handle on the 64 of wall beside it.
# A long cause of two settings: 0 left out (the start: the shutter up THEN), 1 put away (down THEN). NOW the niche is
# always open, its shutter rusted away (a stub 8 under the box; no moving sector NOW). In each two medikits and two
# stimpacks, each one thing at two times (AjarKept, src/zscript/left.zs): THEN in the niche while left out, NOW in
# it while put away, gone at both for good once taken at either
KEPT_T = 20270                          # AjarKept: args[0] its post's cause, args[1] 1 a medikit, 2 a stimpack
POST_SILL, POST_TOP = 40, 120           # over the ground
POSTS = [   # name, the niche's mouth a-b (a at the handle's side), into the wall, the ground, its handle, the wall's
            # kind (Q the fence, D the depot's brick), cause tid, sector tag
    ("stop", (224, -320), (224, -256), (1, 0), 0, ((224, -384), (224, -320)), "Q", 2211, 2204),
    ("depot", (128, 992), (192, 992), (0, 1), D, ((64, 992), (128, 992)), "D", 2212, 2205),
    ("stop2", (256, BY - 288), (192, BY - 288), (0, -1), 0, ((256, BY - 288), (320, BY - 288)), "Q", 2213, 2206),
]
POST_TEX = {   # the wall's kind: the plate on the shutter's box THEN / NOW, the handle THEN / NOW, the wall
    "Q": dict(plate={THEN: "AJ22FQ", NOW: "AJ22FQN"}, handle={THEN: "AJ22HQ", NOW: "AJ22HQN"}, wall=FENCE),
    "D": dict(plate={THEN: "AJ22FD", NOW: "AJ22FDN"}, handle={THEN: "AJ22HD", NOW: "AJ22HDN"}, wall=BRICK),
}
POST_SHUTTER = {THEN: "AJ22FS", NOW: "AJ22FSN"}         # the roll shutter THEN, its rusted stub NOW
m.align |= {"AJ22FQ", "AJ22FQN", "AJ22FD", "AJ22FDN"}   # (laid by world position, as the walls they are on)
KEPT = []                               # (x, y THEN, kind, cause): the posts' things
for name, a, b, out, g, handle, kind, tid, tag in POSTS:
    def at(p, d):
        return (p[0] + out[0] * d, p[1] + out[1] * d)
    sill, top = g + POST_SILL, g + POST_TOP
    for c in t.copies:
        S, L = AT_[c.when], (DAY if c.then else NIGHT) - 16
        nook = dict(floor=sill, light=L, ftex="AJTRIMF", ctex="AJTRIMF")
        S.sector([a, b, at(b, 4), at(a, 4)], ceil=top, wall="AJTRIM", **nook)
        if c.then:
            S.sector([at(a, 4), at(b, 4), at(b, 12), at(a, 12)], ceil=top, wall=POST_SHUTTER[THEN], id=tag,
                     raw=ajarthen.heights(ceils=(top, sill)), **nook)
        else:
            S.sector([at(a, 4), at(b, 4), at(b, 12), at(a, 12)], ceil=top - 8, wall=POST_SHUTTER[NOW], **nook)
        S.sector([at(a, 12), at(b, 12), at(b, 32), at(a, 32)], ceil=top, wall="AJTRIM", **nook)
        for p in (a, b):                                # the shutter's channels
            S.line(at(p, 4), at(p, 12), mid="AJTRIM")
        S.line(a, b, upper=POST_TEX[kind]["plate"][c.when], lower=POST_TEX[kind]["wall"], dontpegtop=True,
               dontpegbottom=True)
    t.cause(*at(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), -24), tid, 2, tag=tag, start=0)
    t.lever(*handle, tid, foot=False, tex=POST_TEX[kind]["handle"])
    u = ((b[0] - a[0]) / 64, (b[1] - a[1]) / 64)
    for k, (along, what) in enumerate(((12, 1), (26, 2), (40, 1), (54, 2))):     # medikit, stimpack, ...
        KEPT.append((a[0] + u[0] * along + out[0] * 16, a[1] + u[1] * along + out[1] * 16, what, tid))

# =================================================================================================================
# THE OBSERVATORY (door 4 of the 20), at both times: MAP10's library and dome, dressed and lit as MAP07's. Not
# MAP10's: no frame in the dome (MAP10's 116 is plain wall), and the top of the stair out is a plain opening 64
# wide, not a squeeze, so that a door carried in can be carried out (puzzle22.py: with MAP10's drop, squeeze and a
# frame RED can be shut in for good). The dome's door opens with key 2 at both times. THEN lit by day
# =================================================================================================================
seven = ten.seven
m.align |= seven.m.align | ten.six.m.align
LIB, DOME, LOW7 = seven.LIB, seven.DOME, seven.low()
PASSAGE7 = dict(wall=seven.LOWW or LIB["wall"], ftex=LIB["ftex"], ctex=LOW7["ctex"])
TORCHES = [(1616, 1100), (2088, 1100), (1616, 1290), (2088, 1290)]   # (MAP10's east ones at 2096 touch the wall)
LBOX = (1600, 1000, 2112, 1384)
PIT7 = -96                                          # the dome's sunk floor
LEDGE = (1792, 1400, 1920, 1464)
DOME_DOOR = {NOW: 302, THEN: 322}                   # its mouth's line id (the library's side), for the tests
STAIR_TOP = ((1408, 1700), (1472, 1700))            # the opening at the top of the dome's stair
KEY3 = (2000, 1736)                                 # NOW, on the sunk floor, near where MAP10 leans BLUE
for c in t.copies:
    S, fs = AT_[c.when], len(m.sectors)
    ajarmap.shaped(S, LBOX, ten.pools(TORCHES, seven.DARK) + [
        ((1824, 1000, 1888, 1384), seven.RUN),
        ((1600, 1160, 1760, 1224), dict(seven.BOOKS, floor=96)),                         # stacks, against the walls
        ((1952, 1160, 2112, 1224), dict(seven.BOOKS, floor=96)),                         # (MAP10's leave 32 slots)
        ((1792, 1000, 1920, 1064), LOW7),                                                # before the bus's door
        ((1792, 1320, 1920, 1384), LOW7),                                                # before the dome's
        ((1600, 1320, 1664, 1384), LOW7),                                                # before the way round
    ], floor=0, ceil=320, light=seven.DARK, **LIB)
    porch(S, (1792, 1000, 1920, 1064), LIB["wall"] if seven.LOOK else None, "NEW")
    porch(S, (1792, 1320, 1920, 1384), LIB["wall"] if seven.LOOK else None, "SEW")
    porch(S, (1600, 1320, 1664, 1384), LIB["wall"] if seven.LOOK else None, "SE")
    # door 4 of the 20: doorways 7 NOW, 8 THEN
    ajarmap.doorway(S, 7 if c.now else 8, *MOUTHS20[c.when, 4], (0, -1), 0, (1824, 1000), (1888, 1000), (0, -1), 0)
    ajarmap.shaped(S, (1664, 1400, 2048, 1784), ten.pools([(1688, 1424), (2024, 1424)], seven.DARK) + [
        (LEDGE, dict(LOW7, floor=0, **seven.WOOD)),                                      # the ledge inside the door
        ((1808, 1544, 1904, 1640), dict(seven.PIER, floor=PIT7 + 64,
                                        light=min(255, seven.DARK + 85) if seven.DIM else seven.DARK)),   # the pier
    ], floor=PIT7, ceil=448, light=seven.DARK, **DOME)
    porch(S, LEDGE, DOME["wall"] if seven.LOOK else None, "NEW")
    ajarmap.roomdoor(S, (1824, 1384), (1888, 1384), (0, 1), 0, keys="2", line_id=DOME_DOOR[c.when])
    if seven.LOOK:                                                               # its two faces, each under a porch
        S.line((1824, 1384), (1888, 1384), upper=seven._face("D", "A", (1824, 1384), (0, 1), "2"))
        S.line((1824, 1400), (1888, 1400), upper=seven._face("D", "A", (1824, 1384), (0, -1), "2"))
    ajarmap.stairs(S, (1664, 1700), (1664, 1764), (-1, 0), PIT7, 96, steps=6, ceil=160, light=150,
                   lift=160 - 448, **DOME)              # its walls laid as the dome's are, from the dome's ceiling
    over(S, (1664, 1700), (1664, 1764), DOME["wall"] if seven.LOOK else None)
    S.sector(rect(1408, 1700, 1472, 1764), floor=0, ceil=128, light=150, **PASSAGE7)
    ajarmap.opening(S, *STAIR_TOP, (0, -1), 0)                                   # (MAP10: a squeeze)
    S.sector(rect(1408, 1320, 1472, 1684), floor=0, ceil=128, light=150, **PASSAGE7)
    S.sector(rect(1472, 1320, 1584, 1384), floor=0, ceil=128, light=150, **PASSAGE7)
    ajarmap.opening(S, (1600, 1320), (1600, 1384), (-1, 0), 0)
    for a, b, tex in (((1824, 1000), (1888, 1000), seven.LOWW),                  # door 4 of the 20, in the library
                      ((1600, 1320), (1600, 1338), seven.LOWW), ((1600, 1338), (1600, 1370), seven.LOWW),
                      ((1600, 1370), (1600, 1384), seven.LOWW),                  # the way round, from the library
                      ((1584, 1320), (1584, 1384), PASSAGE7["wall"]),            # ... and from the passage
                      ((1408, 1684), (1472, 1684), PASSAGE7["wall"]),            # the opening at the stair's top
                      ((1408, 1700), (1472, 1700), PASSAGE7["wall"]),
                      ((1472, 1700), (1472, 1764), DOME["wall"] if seven.LOOK else None)):   # the stair's top
        over(S, a, b, tex)
    things(S, 46, *TORCHES)                                                      # the library's torches, as MAP07's
    things(S, 20021, (1856, 1592), angle=90)                                     # the telescope on its pier
    things(S, TECHLAMP, (1688, 1424), (2024, 1424))
    if c.then:
        daylight(fs)

# =================================================================================================================
# THE MUSEUM, on the square, at both times: MAP10's great hall, gallery and cellar, dressed as MAP06's. Its door
# on the square is a real door with the plate 1 and opens with key 1, from either side (it was a face with a CLOSED
# card). The cellar as MAP10's (the hole in the hall's floor to drop through, the stair up to the gallery), but no
# frame in it (MAP10's 114 is plain wall) and a plain opening, 64 wide, at the top of its stair (MAP10: a
# squeeze). PINK's store off the gallery NOW: a secret behind bars, opened by shooting its bell (a megasphere in
# it); THEN shut, plain wall, as the kiosk is
# =================================================================================================================
six, T6 = ten.six, ten.T6
HK, LOW6 = T6("HK"), six.LOW
MUSEUM_DOOR = {NOW: 301, THEN: 321}                 # its mouth's line id (the square's side), for the tests
CELL = dict(floor=-128, ceil=0, light=140, wall=six.CELLW, ftex="AJPIT")
STORE = ten.STORE
for c in t.copies:
    S, fs = AT_[c.when], len(m.sectors)
    ajarmap.fitted(S, (-1168, -640, -528, -128), [
        ((-592, -432, -528, -304), LOW6),                                        # inside its door
        ((-1168, -464, -1104, -336), LOW6),                                      # before the way down
        ((-932, -192, -804, -128), LOW6),                                        # before the gallery
        ((-960, -480, -832, -352), six.CASE),                                    # a case
        ((-720, -608, -592, -576), six.SEAT),
    ], floor=0, ceil=384, light=190, **six.HALL)
    porch(S, (-592, -432, -528, -304), HK, "NSW")
    porch(S, (-1168, -464, -1104, -336), HK, "NSE")
    porch(S, (-932, -192, -804, -128), HK, "SEW")
    pieces(S, -128, (-1088,), "x", T6("H", "1"))                                 # its two big pictures
    pieces(S, -640, (-896,), "x", T6("H", "2"))
    ajarmap.roomdoor(S, (-512, -400), (-512, -336), (-1, 0), 0, keys="1", line_id=MUSEUM_DOOR[c.when])
    if ten.LOOK:
        S.line((-512, -400), (-512, -336), upper="AJQMD1")                       # its face on the square: the plate 1
    if six.LOOK:
        S.line((-528, -400), (-528, -336), upper=T6("D") + "P")                  # ... and inside, under the hall's porch
    # the cellar: dropped into through the hole in the hall's floor, left by its stair up to the gallery
    ajarmap.fitted(S, (-1600, -560, -1184, -112), [
        ((-1440, -400, -1344, -304), dict(six.CRATE, floor=-128 + 48)),          # crates
        ((-1248, -176, -1184, -112), dict(six.CRATE, floor=-128 + 48)),          # (in the corner: MAP10's leaves a 32 slot)
        ((-1248, -464, -1184, -336), dict(ceil=128, wall=six.STAIR["wall"], ctex=six.STAIR.get("ctex", "AJBOARD"))),
    ], **CELL)
    ajarmap.opening(S, (-1168, -432), (-1168, -368), (-1, 0), 0)
    over(S, (-1168, -432), (-1168, -368), six.LOWW)
    ajarmap.stairs(S, (-1560, -112), (-1496, -112), (0, 1), -128, 128, ceil=128, light=140, **six.STAIR)
    S.sector(rect(-1560, 144, -1496, 208), floor=0, ceil=128, light=150, **six.LANDING)
    ajarmap.opening(S, (-1496, 144), (-1496, 208), (1, 0), 0)                    # (MAP10: a squeeze)
    over(S, (-1496, 144), (-1496, 208), six.CELLW if six.LOOK else None)
    over(S, (-1480, 144), (-1480, 208), six.WA.get("wall"))
    # the gallery
    ajarmap.fitted(S, (-1480, -96, -720, 400), [
        ((-1320, 64, -1192, 192), six.CASE),                                     # cases
        ((-1000, 64, -872, 192), six.CASE),
        ((-784, 256, -720, 384), six.SEAT),
    ], floor=0, ceil=160, light=175, **six.WA)
    for i, (fixed, start) in enumerate(((400, -1408), (400, -960), (400, -832), (-96, -1344), (-96, -1152), (-96, -1024))):
        pieces(S, fixed, (start,), "x", T6("WA", "123"[i % 3]))                  # its pictures
    ajarmap.opening(S, (-900, -128), (-836, -128), (0, 1), 0, thick=32)
    over(S, (-900, -128), (-836, -128), six.LOWW)
    over(S, (-900, -96), (-836, -96), six.WA.get("wall"))
    for a, b in (((-1184, -432), (-1184, -400)), ((-1184, -400), (-1184, -368))):  # the hall, from the cellar's bay
        S.line(a, b, lower=six.STAIR["wall"], upper=six.STAIR["wall"])
    over(S, (-1560, -112), (-1496, -112), six.STAIR["wall"])                     # the foot of the cellar's stairs
    things(S, TECHLAMP, (-552, -616), (-1144, -616))
    if c.now:
        # PINK's store (secret), seen through bars: shoot its bell. A megasphere in it
        S.sector(rect(-1320, 416, -1000, 480), ceil=112, light=150, color=ten.ROSE, wall="AJSAFE")
        S.sector(rect(-1320, 480, -1000, 640), ceil=112, light=150, color=ten.ROSE, wall="AJSAFE", special=1024)
        ajarmap.bolted(S, (-1260, 400), (-1196, 400), (0, 1), 0, STORE, line_id=306)
        if six.LOOK:
            S.line((-1260, 400), (-1196, 400), upper=f"AJ6Z{six.LOOK}G")         # its face in the gallery's wall
        ajarmap.unbolt(S, (-1320, 480), (-1000, 480), STORE)
        bars(S, (-1100, 400), (-1036, 400), (0, 1), 0, near=six.WA.get("wall"), far="AJSAFE" if six.LOOK else None)
        S.cut((-1100, 640), (-1036, 640))
        S.line((-1100, 640), (-1036, 640), special=11, args=(STORE, 32), impact=True, mid="AJTARG", exact=True)
        things(S, CANDLE, (-1020, 500), (-1020, 620))
    else:
        daylight(fs)

# =================================================================================================================
# THE HOTEL (line 1) AND THE STATION (line 5): THEN only, as MAP10 lifts them out, at peace
# =================================================================================================================
ft, fs = len(m.things), len(m.sectors)
# (nothing is nailed up THEN: a door that an excerpt leaves behind is its own face, shut; the hotel's front doors
# are whole, with the day in their glass)
hotel = [to_now(t.then, p) for p in ajarmap.excerpt(m, map_hinges2.m, (256, 96), HX + t.then.dx, t.then.dy,
                                                    nailed=False)]
station = [to_now(t.then, p) for p in ajarmap.excerpt(m, map_hinges5.m, (256, 64), SX + t.then.dx, t.then.dy,
                                                      nailed=False)]
peaceful(ft, fs)
for p in m.lineprops.values():
    if map_hinges2.LOOK and p.get("mid") == f"AJ2X{map_hinges2.LOOK}":
        p["mid"] = f"AJ2X{map_hinges2.LOOK}N"
    # the lobby's and the concourse's clocks (map_hinges2.CLOCK, map_hinges5.CLOCK), stopped at a quarter to twelve
    # NOW: THEN they are new and go, at twenty to (PLAN.md, "Every stopped clock at 11:45")
    for look, tex in ((map_hinges2.LOOK, "AJ2Z"), (map_hinges5.LOOK, "AJ5CK")):
        if look and p.get("mid") == f"{tex}{look}":
            p["mid"] = f"{tex}{look}N"
m.things = [th for th in m.things if (th["x"], th["y"]) != (HX - 16 + t.then.dx, 272 + t.then.dy)]   # (MAP10's candle)
ajarmap.doorway(St, 1, *MOUTHS[THEN, 1], (0, 1), 0, *hotel[0])
ajarmap.doorway(St, 2, *MOUTHS[THEN, 5], (0, 1), 0, *station[0])
for a, b, tex in (((HX + 224, 0), (HX + 288, 0), ten.HOTEL["wall"]),
                  ((HX - 352, -64), (HX - 352, 0), ten.HROOM["wall"]), ((HX - 368, -64), (HX - 368, 0), "AJ2T1"),
                  ((HX - 1696, 848), (HX - 1632, 848), "AJ2KW"),
                  ((SX + 352, 0), (SX + 416, 0), "AJ5A1"),
                  ((SX + 1088, 1280), (SX + 1152, 1280), "AJ5A1")):
    over(St, a, b, tex)


# --- walls that carry on (MAP10's rules 2 and 3, map_hinges10.py) ----------------------------------------------
def carried(ld, sides, a, b, si, other, given):
    if other is None or given["mid"] not in (None, "AJWIN"):
        return
    for part, flag, shows in (("top", "dontpegtop", lambda s, o: s["ceil"] > o["ceil"]),
                              ("bottom", "dontpegbottom", lambda s, o: o["floor"] > s["floor"])):
        seen = [(k, m.sectors[x]) for k, x, y in (("sidefront", si, other), ("sideback", other, si))
                if shows(m.sectors[x], m.sectors[y])]
        if ld.get(flag) or not seen or any(sides[ld[k]].get("texture" + part) != s["wall"] for k, s in seen):
            continue
        ld[flag] = True
        for k, s in seen:
            if s["lift"]:
                sides[ld[k]]["offsety_" + part] = float(-s["lift"])


m.line_hook = carried
BOXES = None


def sector_index():
    """The sectors by cells of 256, for sector_at."""
    global BOXES
    BOXES = {}
    for i, poly in enumerate(m.polys):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        for cx in range(int(min(xs) // 256), int(max(xs) // 256) + 1):
            for cy in range(int(min(ys) // 256), int(max(ys) // 256) + 1):
                BOXES.setdefault((cx, cy), []).append(i)


def sector_at(x, y):
    if BOXES is None:
        sector_index()
    for i in BOXES.get((int(x // 256), int(y // 256)), ()):
        poly, hit = m.polys[i], False
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                hit = not hit
        if hit:
            return m.sectors[i]
    return None


def laid_from(low_, room):
    low_["lift"] = low_["ceil"] - (room["ceil"] - room["lift"])


for key, p in list(m.lineprops.items()):            # the hotel's windows' reveals (MAP02's ajarmap.window)
    if p.get("mid") != "AJWIN" or p.get("upper") or p.get("dontpegtop"):
        continue
    (ax, ay), (bx, by) = sorted(key)
    mx, my, n = (ax + bx) / 2, (ay + by) / 2, ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    ux, uy = (by - ay) / n, (ax - bx) / n
    for s in (1, -1):
        sill, room = sector_at(mx + s * ux * 4, my + s * uy * 4), sector_at(mx - s * ux * 4, my - s * uy * 4)
        if sill and room and sill["ftex"] == "AJTRIMF" and sill["ceil"] - sill["floor"] == 56:
            laid_from(sill, room)
            laid_from(sector_at(mx + s * ux * 10, my + s * uy * 10), room)
laid_from(sector_at(HX + 1800 + t.then.dx, 224 + t.then.dy), sector_at(HX + 1700 + t.then.dx, 224 + t.then.dy))

# =================================================================================================================
# DOORS
# =================================================================================================================
m.thing(-64 + t.then.dx, -592 + t.then.dy, 1, angle=90)                         # the start: where MAP10 starts, THEN
ajarmap.door(m, RED, *St.P((-192, 8)), frame=101 + THEN_ID)                    # RED hung in door 2 THEN
ajarmap.door(m, YELLOW, *St.P((SX + 1700, 1250)), angle=180)                   # on the station's far platform THEN
ajarmap.door(m, BLUE, 600, 1450 + TY, angle=180)                               # in the rooms behind the foyer NOW
t.clocked(256, 966, 270, when=THEN)                                            # the fitters' corner THEN, under the plate

# =================================================================================================================
# THE NEW BUS'S ROUTE PLATES, AS MAP28'S (PLAN.md, "MAP28: the dressing of the goods cellar and the exit": the same
# bus in MAP22 to follow it; tools/map_return_square.py, "the dressing"; gfx_return_dressb.PLATES). THEN each door's
# route plate on the 10's side beside it at the eye (41..63 over the ground: AJ28BP<n>), on the piece to the door's
# right as one faces it (the south face's piece east of the door, door 6's the bus's end; the north face's west of
# it), and over the door no plate (AJ28BTP). Their words are MAP22's own (1 the hotel, 2 the theatre, where RED's
# far side is, 5 the station, 7 the depot, 8 the other stop; 3 and 6 the number only) with the timetable's hours.
# Not door 4: MAP28's plate there is N4, 23.30 - 4.30, the night line's; MAP22's door 4 is an ordinary frame whose
# plate "stays blank THEN" (PLAN.md, "No frame on the bus is the time door's alone"; nothing runs on line 4): MAP22's
# blank plate stays over it, and nothing beside it. NOW's old bus is not touched.
PLATE_DOORS = (1, 2, 3, 5, 6, 7, 8)


def route_plates():
    for n in PLATE_DOORS:
        a, b = MOUTHS[THEN, n]
        St.line(a, b, upper="AJ28BTP")
        p, q = (b, (b[0] + (48 if n == 6 else 64), b[1])) if n <= 6 else ((a[0] - 64, a[1]), a)
        St.line(p, q, lower=f"AJ28BP{n}")       # (the bus a block THEN: its face's pictures are its body's lowers;
                                                # a middle texture of a one-sided line until 2026-12-13)


route_plates()

# =================================================================================================================
# HOUSES ROUND THE SQUARE THEN, THE BUS A BLOCK (task map22-square2, 2026-12-13). Vadim on MAP22's square by day, the
# square's low walls under the sky and the High Street seen only through the gate: "Map22 - no no, it's wrong. Houses
# should be visible above, same as in map29"; before (2026-12-12): "no it's wrong (in map22 too). It should be done as
# in map29", "not sky over fence, definetely. It looks super ubly. Houses should be visible in full like in map29".
# MAP30's square is this square at + (2176, 704), and since task map30-square2 it stands as asked (map_asyouwere.py,
# HOUSES ROUND THE SQUARE): MAP29's THE SKY OVER THE SQUARE (map_secondfix.py) with the bus a true block and the lane
# behind it walked. The same here, THEN only (NOW keeps MAP10's square: its low walls under the night sky):
# - the bus a block (ajarmap.bus(block=), bus_ends(block=True) in the square's loop above, bus_body() here, once every
#   room in its footprint is made), so that the houses stand whole over it from the square and from the lane;
# - the square's open ground, its pockets, the strips round the bus and the lane go up to SKY_TOP, and along each of
#   their edges with no open ground at SKY_TOP beyond it a closing strip RING deep keeps the low sky (raise_square_sky);
# - those strips are the houses' feet: no sky, a soffit at SKY_LOW, and each edge of a foot on open ground carries the
#   house's front from SKY_LOW to SKY_TOP, top-pegged; each house's outer corner closed (houses22). The kiosk stands
#   under a storey, the museum's porch is its entrance bay, the shelter and the depot's porch are arcades;
# - the street open over the gate (above): no house over the street's mouth, the houses' returns at the fronts.
# sky_rule22() asserts it. The lane's ways, things and lines are as before: the feet are walked as the ground was.
# =================================================================================================================
RING = 8
HOUSE_W, HOUSE_M = "AJ29QW", "AJ29QM"   # gfx_secondfix: MAP29's south houses (MAP08's houses' storeys, 368 high), the
m.align |= {HOUSE_W, HOUSE_M}           # museum's storeys (MAP29's own over the same museum)
SOFFIT22 = "AJQSC" if ten.LOOK else "AJBOARD"   # the feet's soffit: the kiosk's canopy's and the shelter's (look22's)
SQUARE_BOX = (-640, GATE_BACK, 640, 448)    # the square with its pockets, the strips round the bus, the lane, and the
                                            # street's mouth before the square's side (NOW's coordinates)
# the houses: their name, the box in which every closing strip is a house's foot (the first box that holds a foot
# names it), the front over it. MAP29's order and pictures on the three sides it has: the kiosk's side west of the street
# (its south houses), the museum's side and the west pocket's south wall (the museum's storeys), the east side with the
# first-aid post, the shelter and the east pocket (the street's east front, MAP09's houses); MAP30's behind the bus: the
# west house on along the west pocket's and the lane's west walls, the east house on along the east pocket and the
# lane's east end, the lane's north side between them
DEPOT = "AJBD"                          # the lane's north side: the bus depot's street range, not a house (task
                                        # map30-depot; MAP30's DEPOT, depot(): the same range over the same things)
DEPOT_SIGN = (0, 384)                   # its name over the bus gate (DGATE, x 128..256), three bays (MAP30's 2176..2560)
DEPOT_PHASE = -2176                     # the piers at every 128 of x as MAP30's, and each bay the variant MAP30's has
                                        # there (the bay k from MAP30's x 0: MAP30's square is this one + 2176 in x)
HOUSES22 = [("south", (-504, GATE_Y, HS["WF"], -568), HOUSE_W),
            ("museum", (-640, GATE_Y, -440, -40), HOUSE_M),
            ("north", (-640 + RING, 376, 640 - RING, 448), DEPOT),          # the depot's own range (depot22)
            ("west", (-640, -40, -600, 448), HOUSE_W),
            ("east", (HS["EF"] - RING, GATE_Y, 640, 448), HOUSES_E)]
BUS_BOX = (-400, 0, 400, ajarmap.BUS_H)     # the bus's footprint (NOW's coordinates)
BUS_HEAD_TAG = 2280                         # bus_body's heads' 3D floors: tags from here on (none of MAP22's own)


def bbox(poly):
    xs, ys = [v[0] for v in poly], [v[1] for v in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_rect(poly):
    x1, y1, x2, y2 = bbox(poly)
    return {(x1, y1), (x1, y2), (x2, y1), (x2, y2)} <= set(map(tuple, poly)) and \
        all(v[0] in (x1, x2) or v[1] in (y1, y2) for v in poly)


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def at(box, cp):
    return (box[0] + cp.dx, box[1] + cp.dy, box[2] + cp.dx, box[3] + cp.dy)


def open_top(j):
    s = m.sectors[j]
    return s["ctex"] == "F_SKY1" and s["ceil"] == SKY_TOP


def raise_square_sky(cp):
    """The square's open ground (cp's time) up to SKY_TOP, its closing strips RING deep at SKY_LOW (map_asyouwere's,
    map_secondfix's)."""
    from udmf import _clockwise
    box = at(SQUARE_BOX, cp)
    low = [i for i, s in enumerate(m.sectors) if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW
           and inside(bbox(m.polys[i]), box)]
    for i in low:
        assert is_rect(m.polys[i]), f"MAP22's square THEN: a sector that is not a rectangle {m.polys[i]}"
        m.sectors[i]["ceil"] = SKY_TOP
    on = {}                                 # open ground at SKY_TOP: the edges it lies on, by line
    for j, (poly, s) in enumerate(zip(m.polys, m.sectors)):
        if s["ctex"] != "F_SKY1" or s["ceil"] != SKY_TOP:
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if a[0] == b[0]:
                on.setdefault(("v", a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), j))
            elif a[1] == b[1]:
                on.setdefault(("h", a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), j))

    def gaps(key, s, e, own):
        cov = sorted((max(s, u), min(e, v)) for u, v, j in on.get(key, ()) if j != own and u < e and v > s)
        out, p = [], s
        for u, v in cov:
            if u > p:
                out.append((p, u))
            p = max(p, v)
        if p < e:
            out.append((p, e))
        return out

    n = 0
    for i in low:
        x1, y1, x2, y2 = bbox(m.polys[i])
        rings = [(x1, u, min(x1 + RING, x2), v) for u, v in gaps(("v", x1), y1, y2, i)]
        rings += [(max(x2 - RING, x1), u, x2, v) for u, v in gaps(("v", x2), y1, y2, i)]
        rings += [(u, y1, v, min(y1 + RING, y2)) for u, v in gaps(("h", y1), x1, x2, i)]
        rings += [(u, max(y2 - RING, y1), v, y2) for u, v in gaps(("h", y2), x1, x2, i)]
        if not rings:
            continue
        xs = sorted({x1, x2} | {c for r in rings for c in (r[0], r[2])})
        ys = sorted({y1, y2} | {c for r in rings for c in (r[1], r[3])})
        base, first = dict(m.sectors[i]), True
        for c1, c2 in zip(xs, xs[1:]):          # the first piece takes the sector's own place, the others go at the end
            for d1, d2 in zip(ys, ys[1:]):
                props = dict(base)
                if any(r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3] for r in rings):
                    props["ceil"] = SKY_LOW
                    n += 1
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[i], m.sectors[i], first = poly, props, False
                else:
                    m.polys.append(poly)
                    m.sectors.append(props)
    return len(low), n


def square_rects(cp):
    box = at(SQUARE_BOX, cp)
    return {i: bbox(p) for i, p in enumerate(m.polys) if inside(bbox(p), box)}


def beside(rects, i):
    """What lies across each side of rectangle i: [(side, j, the shared part's ends)] (map_secondfix's)."""
    x1, y1, x2, y2 = rects[i]
    out = []
    for j, (u1, v1, u2, v2) in rects.items():
        if j == i:
            continue
        for hit, mine, lo, hi in ((u2 == x1, "W", max(y1, v1), min(y2, v2)), (u1 == x2, "E", max(y1, v1), min(y2, v2)),
                                  (v2 == y1, "S", max(x1, u1), min(x2, u2)), (v1 == y2, "N", max(x1, u1), min(x2, u2))):
            if hit and lo < hi:
                x = {"W": x1, "E": x2}.get(mine)
                y = {"S": y1, "N": y2}.get(mine)
                out.append((mine, j, ((x, lo), (x, hi)) if x is not None else ((lo, y), (hi, y))))
    return out


def props_at(a, b):
    """The properties the line a-b is written with (udmf Map.parts' props_for)."""
    p = m.lineprops.get(frozenset((a, b)))
    if p is not None:
        return p
    for key, val in m.lineprops.items():
        if ajarmap._on(key, a, b):
            return dict(val, whole=tuple(key)) if val.get("exact") else val
    return {}


def front_over(a, b, tex):
    """The front `tex` from a house's foot (SKY_LOW) to the sky's edge (SKY_TOP) on the line a-b, top-pegged."""
    for key in m.lineprops:
        if key != frozenset((a, b)) and len(key) == 2 and all(ajarmap._on(frozenset((a, b)), v, v) for v in key):
            raise ValueError(f"MAP22: a house's front {a}-{b}: the line {tuple(key)} lies inside it")
    m.lineprops[frozenset((a, b))] = dict(props_at(a, b), upper=tex, dontpegtop=True)


def houses22(cp):
    """The closing strips in the houses' boxes become their feet (a soffit at SKY_LOW), their outer corners closed,
    and every edge of a foot on open ground at SKY_TOP gets the house's front (map_asyouwere's, map_secondfix's).
    Returns the feet and the fronts."""
    from udmf import _clockwise
    rects = square_rects(cp)
    boxes = [(name, at(box, cp), tex) for name, box, tex in HOUSES22]
    foot = {}
    for i, b in rects.items():
        s = m.sectors[i]
        if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW:
            for name, box, tex in boxes:
                if inside(b, box):
                    foot[i] = (name, tex)
                    break
    feet = [rects[i] for i in foot]

    def covered(x1, y1, x2, y2):            # a foot along the whole of this side
        return any(g[0] <= x1 and x2 <= g[2] and g[1] <= y1 and y2 <= g[3] for g in feet)
    corners = []
    for i, house in list(foot.items()):
        x1, y1, x2, y2 = rects[i]
        if x2 - x1 <= RING:
            ends = [((x1, y2, x2, y2 + RING), "EW"), ((x1, y1 - RING, x2, y1), "EW")]
        else:
            ends = [((x2, y1, x2 + RING, y2), "NS"), ((x1 - RING, y1, x1, y2), "NS")]
        for q, across in ends:
            sides = [(q[2], q[1], q[2], q[3]), (q[0], q[1], q[0], q[3])] if across == "EW" else \
                [(q[0], q[3], q[2], q[3]), (q[0], q[1], q[2], q[1])]
            if q[2] - q[0] == RING and q[3] - q[1] == RING and any(covered(*sd) for sd in sides) \
                    and q not in [c for c, h in corners]:
                corners.append((q, house))
    for q, house in corners:
        hits = [j for j, b in rects.items() if open_top(j) and j not in foot and inside(q, b)
                and not inside(b, at(BUS_BOX, cp))]
        if not hits:
            continue
        j = hits[0]
        x1, y1, x2, y2 = rects[j]
        xs, ys = sorted({x1, x2, q[0], q[2]}), sorted({y1, y2, q[1], q[3]})
        base, first = dict(m.sectors[j]), True
        for c1, c2 in zip(xs, xs[1:]):
            for d1, d2 in zip(ys, ys[1:]):
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[j], m.sectors[j], k, first = poly, dict(base), j, False
                else:
                    m.polys.append(poly)
                    m.sectors.append(dict(base))
                    k = len(m.sectors) - 1
                rects[k] = (c1, d1, c2, d2)
                if (c1, d1, c2, d2) == q:
                    foot[k] = house
    for i, (name, tex) in foot.items():
        m.sectors[i].update(ceil=SKY_LOW, ctex=SOFFIT22, d_house=name)
    fronts = []
    for i, (name, tex) in sorted(foot.items()):
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                front_over(a, b, tex)
                fronts.append((a, b, tex))
    return foot, fronts


def depot22(fronts):
    """The lane's north side THEN is the bus depot's own street range, as MAP30's (map_asyouwere.depot(), task
    map30-depot: "houses cannot be there - ther's bus depot"): the north foot's fronts as houses22() laid them (DEPOT)
    become the depot's pictures by day (AJBD?0): along the lane (y 440) the range in bays (ajarmap.depot_front, the
    piers at every 128 of x, over the bus gate's channels), its name over the bus gate (DEPOT_SIGN); over the porch
    the bay standing forward, its front (y 376, 112) and its two sides (x 408, 520; 64) (ajarmap.depot_piece). The
    foot, its soffit and every height stay."""
    cp, t = St, "0"
    runs = {}
    for a, b, tex in fronts:
        if tex != DEPOT:
            continue
        p = m.lineprops.pop(frozenset((a, b)))
        assert set(p) <= {"upper", "dontpegtop"}, f"MAP22's depot: a front {a}-{b} with more on it: {p}"
        if a[1] == b[1]:
            runs.setdefault(("y", a[1] - cp.dy), []).append(sorted((a[0], b[0])))
        else:
            runs.setdefault(("x", a[0] - cp.dx), []).append(sorted((a[1] - cp.dy, b[1] - cp.dy)))
    laid = []
    for (axis, c), spans in sorted(runs.items()):
        spans.sort()
        merged = [list(spans[0])]
        for u, v in spans[1:]:
            if u == merged[-1][1]:
                merged[-1][1] = v
            else:
                merged.append([u, v])
        for u, v in merged:
            if axis == "y" and c == 448 - RING:                 # along the lane: the range
                sign = DEPOT_SIGN if u <= DEPOT_SIGN[0] and DEPOT_SIGN[1] <= v else None
                ajarmap.depot_front(m, cp.P((u, c)), cp.P((v, c)), t=t, sign=sign, phase=DEPOT_PHASE)
                laid.append(("range", u, v))
            elif axis == "y" and c == 384 - RING and v - u == 112:          # the porch's bay: its front
                ajarmap.depot_piece(m, cp.P((u, c)), cp.P((v, c)), "P", t=t)
                laid.append(("porch front", u, v))
            elif axis == "x" and c in (416 - RING, 512 + RING) and v - u == 64:
                ajarmap.depot_piece(m, cp.P((c, u)), cp.P((c, v)), "Q", t=t)
                laid.append(("porch side", u, v))
            else:
                raise AssertionError(f"MAP22's depot: a front of the north side not placed: {axis} {c} {u}..{v}")
    return laid


def depot_covers22(cp, a, b):
    """The edge a-b of the depot's foot on open ground is covered end to end by the depot's pictures by day,
    top-pegged, each piece naming the whole picture it is a part of (map_asyouwere.depot_covers)."""
    names = {f"AJBD{v}0" for v in "ABCSPQ"}
    horiz = a[1] == b[1]
    c, lo, hi = (a[1], min(a[0], b[0]), max(a[0], b[0])) if horiz else (a[0], min(a[1], b[1]), max(a[1], b[1]))
    got = 0
    for k, v in m.lineprops.items():
        if len(k) != 2:
            continue
        p1, p2 = tuple(k)
        if horiz and p1[1] == p2[1] == c:
            u1, u2 = sorted((p1[0], p2[0]))
        elif not horiz and p1[0] == p2[0] == c:
            u1, u2 = sorted((p1[1], p2[1]))
        else:
            continue
        if min(u2, hi) > max(u1, lo):
            assert v.get("upper") in names and v.get("dontpegtop") and v.get("whole"), \
                f"MAP22's sky rule: the depot's front at {tuple(k)} is not its picture ({v})"
            w = v["whole"]
            span = abs(w[1][0] - w[0][0]) + abs(w[1][1] - w[0][1])
            along = [q[0] for q in w] if horiz else [q[1] - cp.dy for q in w]
            assert span == {"S": 384, "P": 112, "Q": 64}.get(v["upper"][4], 128) and \
                (v["upper"][4] in "PQ" or all((e - DEPOT_PHASE) % ajarmap.DEPOT_BAY == 0 for e in along)), \
                f"MAP22's sky rule: the depot's picture at {tuple(k)} laid off its place ({v})"
            got += min(u2, hi) - max(u1, lo)
    assert got == hi - lo, f"MAP22's sky rule: the depot's front at {a}-{b} not whole ({got})"


def sky_rule22(cp):
    """The square's open air THEN (MAP30's sky rule, map_asyouwere.sky_rule, for MAP22's square): no sky in the square's
    box lower than SKY_TOP, but the stubs behind the bus's doors (their portal as high as the door, their ceiling the
    sky at the door's height, inside the bus); every closing strip a house's foot (SKY_LOW under the soffit, at most RING
    across, inside its house's box), every edge of a foot on open ground at SKY_TOP with its house's front, top-pegged;
    each house there; the bus a block: its footprint the body (its floor BUS_H under the sky at SKY_TOP) and the door
    rooms (the sky at SKY_TOP, a 3D floor's tag for their heads); nothing blocking across the lane (y 192) or across
    the pockets, the pockets whole, at the ground's height; between the street's fronts no house over the street's
    mouth, the returns carrying their fronts, the fence from the west front to the west pier, the bars in the gate.
    Returns the bus's sectors, the feet and the fronts."""
    rects = square_rects(cp)
    lows, feet = 0, []
    for i, b in rects.items():
        s = m.sectors[i]
        x1, y1, x2, y2 = b
        if s.get("d_house"):
            box = at({name: box for name, box, tex in HOUSES22}[s["d_house"]], cp)
            assert s["ceil"] == SKY_LOW and s["ctex"] == SOFFIT22 and min(x2 - x1, y2 - y1) <= RING and inside(b, box), \
                f"MAP22's sky rule: a house's foot that is not one: {b} {s['ceil']} {s['ctex']}"
            feet.append(i)
            continue
        if inside(b, at(BUS_BOX, cp)):
            if s.get("d_bus_stub"):
                ok = s["ctex"] == "F_SKY1" and s["ceil"] == s["floor"] + ajarmap.DOOR_H
            elif s.get("d_bus") == "body":
                ok = open_top(i) and s["floor"] == ajarmap.BUS_H
            else:
                ok = s.get("d_bus") == "room" and open_top(i) and str(s["raw"].get("moreids", "")).split()
            assert ok, f"MAP22's sky rule: the bus is no block at {b}: {s.get('d_bus')} {s['floor']} {s['ceil']} {s['ctex']}"
            lows += 1
            continue
        assert s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP, \
            f"MAP22's sky rule: an open-air sector under a sky at {s['ceil']} where a house should stand: {b}"
    for name, box, tex in HOUSES22:
        assert any(m.sectors[i]["d_house"] == name for i in feet), f"MAP22's sky rule: no house on the {name} side"
    n = 0
    for i in feet:
        tex = {name: tex for name, box, tex in HOUSES22}[m.sectors[i]["d_house"]]
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                if tex == DEPOT:
                    depot_covers22(cp, a, b)
                    n += 1
                    continue
                p = props_at(a, b)
                assert p.get("upper") == tex and p.get("dontpegtop"), \
                    f"MAP22's sky rule: a house's foot {rects[i]} borders open ground at {a}-{b} with no front ({p})"
                n += 1
    lane_y, (px1, px2) = 192 + cp.dy, (-640 + cp.dx, 640 + cp.dx)
    across = [k for k, v in m.lineprops.items() if v.get("blocking") and len(k) == 2
              and all(q[1] == lane_y and px1 <= q[0] <= px2 for q in k)]
    assert not across, f"MAP22's sky rule: something blocking across the lane: {across}"
    for box in ((-640, -48, -400, 192), (400, -48, 640, 192)):      # the pockets past the bus's ends, whole
        bx = at(box, cp)
        part = [r for r in rects.values() if inside(r, bx)]
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in part) == (bx[2] - bx[0]) * (bx[3] - bx[1]) and \
            all(m.sectors[i]["floor"] == 0 for i, r in rects.items() if inside(r, bx)), f"MAP22's sky rule: a pocket not whole {box}"
    # the street open over the gate: between the street's fronts no foot, no soffit, no low sky from the forecourt's
    # north part to the houses' depth over the square (but the east house's foot along its first RING); the returns at
    # the west front and over the east pier carry their fronts; the fence from the west front to the west pier; the bars
    wf, ef = HS["WF"], HS["EF"]
    box = at((wf, GATE_BACK, ef - RING, GATE_Y + 32), cp)
    for i, p in enumerate(m.polys):
        b = bbox(p)
        if inside(b, box):
            s = m.sectors[i]
            assert open_top(i) and not s.get("d_house"), \
                f"MAP22's sky rule: over the street's mouth a house's foot, a soffit or a low sky {b} {s['ceil']} {s['ctex']}"
    for (a, b), tex in ((((wf, GATE_Y), (wf, GATE_Y + RING)), HOUSE_W), (((ef - RING, GATE_Y), (ef, GATE_Y)), HOUSES_E)):
        p = props_at(cp.P(a), cp.P(b))
        assert p.get("upper") == tex and p.get("dontpegtop"), f"MAP22's sky rule: no return at {a}-{b} ({p})"
    for (a, b), tex in ((((wf, GATE_Y), (GATE_PIERS_THEN[0][0], GATE_Y)), HS_LOOK["fence"]),
                        (((GATE[0], GATE_BACK), (GATE[1], GATE_BACK)), GATE_BARS)):
        p = m.lineprops.get(frozenset((cp.P(a), cp.P(b))), {})
        assert p.get("mid") == tex and p.get("blocking"), f"MAP22's sky rule: no fence or bars at {a}-{b} ({p})"
    return lows, len(feet), n


# the bus a block THEN: its body and the door rooms' heads, once every room in it is made (the doors' recesses, the
# far side, the doorways' ends); the heads' control sectors west of everything
_used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
_ctl = (min(p[0] for poly in m.polys for p in poly) - 512, OFF[1])
_rooms = {i: s["ceil"] for i, (p, s) in enumerate(zip(m.polys, m.sectors)) if inside(bbox(p), at(BUS_BOX, St))}
_next = ajarmap.bus_body(m, *St.P(BUS_BOX[:2]), sky=SKY_TOP, tag=BUS_HEAD_TAG, control=_ctl, livery=LIVERY[THEN])
assert not _used & set(range(BUS_HEAD_TAG, _next)), ("MAP22: the bus's head tags are taken", _used & set(range(BUS_HEAD_TAG, _next)))
for _i, _c in _rooms.items():           # each door room's head, from its old ceiling to the roof: look22's hook paints
    if m.sectors[_i].get("d_bus") == "room":   # the plate over door 4 (the mouth's upper, the head's side) in the look
        m.sectors[_i]["d_head"] = (_c, ajarmap.BUS_H)
HOUSE_COUNT = raise_square_sky(St)
DEPOT_LAID = depot22(houses22(St)[1])
HOUSE_COUNT += sky_rule22(St)        # (raised sectors, closing strips; the bus's sectors, feet, fronts)
BOXES = None                         # (sector_at's index: the square's sectors are cut anew)

# =================================================================================================================
# THE SKY: THEN by day. The map's own sky (mapinfo sky1) is MAP10's NOW; every THEN sector open to the sky is
# tagged SKY_TAG, and a sky transfer (Static_Init(tag, 255): the line's upper texture) gives them AJ22SKY.
# =================================================================================================================
THEN_HALF = AT[1] + OFF[1] / 2
for poly, s in zip(m.polys, m.sectors):
    if "F_SKY1" not in (s["ctex"], s["ftex"]) or min(v[1] for v in poly) < THEN_HALF:
        continue
    if s["id"]:
        ids = s["raw"].get("moreids", "")
        s["raw"] = dict(s["raw"], moreids=(ids + " " + str(SKY_TAG)).strip())
    else:
        s["id"] = SKY_TAG
# the transfer line: between two pieces of the square THEN that are alike (its upper is never drawn)
St.line((-256, -432), (-256, -400), special=190, args=(SKY_TAG, 255), upper="AJ22SKY")

# =================================================================================================================
# THE FIGHTS AND WHAT IS PICKED UP (PLAN.md, "Fights"). Then is quiet until the turn; then every place there gets
# its company by ambush (cause 64), each when the player next comes near it, the stop in two waves. The supplies
# are not then: they lie in the square now and in the theatre now (MAP03's own, as MAP10 has them), and in the
# depot now; then there is only the station's megasphere.
# =================================================================================================================
ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE = 3004, 9, 3001, 3002, 58
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, ARACH = 65, 69, 3003, 66, 3006, 3005, 67, 68
NEAR = 640              # a place's company then comes when the player is this near and in sight

AREAS = {   # name: the box things stand in, in NOW's coordinates, and at which time
    # the square (at both times): south of the bus, its ends, the lane behind it
    "sqS": ((-440, -300, 190, -60), NOW), "sqE": ((410, -40, 630, 180), NOW), "sqW": ((-630, -40, -410, 180), NOW),
    "lane": ((-630, 196, 410, 300), NOW),
    "sqST": ((-440, -300, 190, -60), THEN), "sqET": ((410, -40, 630, 180), THEN), "sqWT": ((-630, -40, -410, 180), THEN),
    "laneT": ((-630, 196, 410, 300), THEN),
    "depotN": ((-500, 560, 500, 980), NOW), "depotT": ((-500, 560, 500, 940), THEN),
    # the theatre: the stage, the house, the foyer
    "stageT": ((1160, -4470, 1780, -3850), THEN), "houseT": ((0, -4410, 1020, -3655), THEN),
    "foyerT": ((-470, -3450, 90, -3165), THEN),
    "foyerN": ((-470, -3450, 90, -3165), NOW), "behindN": ((260, -2988, 475, -2868), NOW),
    # the hotel: the lobby, the long hall, the kitchen
    "lobby": ((HX - 10, 16, HX + 500, 420), THEN), "hall": ((HX - 1400, 165, HX - 10, 285), THEN),
    "kitchen": ((HX - 1870, 565, HX - 1415, 810), THEN),
    # the station: the far platform, the tracks, the concourse
    "farplat": ((SX + 530, 1030, SX + 1595, 1180), THEN), "tracks": ((SX + 520, 520, SX + 2040, 810), THEN),
    "conc": ((SX + 580, 20, SX + 795, 172), THEN),
    # the night room then, west of the gate
    "gateW": ((NX + 24, NY + 24, GATE_X - 24, NY + 232), THEN),
}
for _w, _s in ((NOW, ""), (THEN, "T")):     # the places of "MAP22 bigger", at both times
    AREAS.update({
        # the other stop: south of the 20, its two ends, the lane behind it
        "st2S" + _s: ((-630, BY - 280, 630, BY - 60), _w), "st2E" + _s: ((410, BY - 40, 630, BY + 180), _w),
        "st2W" + _s: ((-630, BY - 40, -410, BY + 180), _w), "st2B" + _s: ((-630, BY + 196, 630, BY + 424), _w),
        # the observatory: the library, the dome's sunk floor
        "lib" + _s: ((1608, 1008, 2104, 1376), _w), "dome" + _s: ((1672, 1472, 2040, 1776), _w),
        # the museum: the great hall, the gallery, the cellar
        "hall" + _s: ((-1160, -632, -536, -136), _w), "gallery" + _s: ((-1472, -88, -728, 392), _w),
        "cellar" + _s: ((-1592, -552, -1192, -120), _w),
    })
# mouths of frames and doorways, far sides, the doors where they lean: nothing stands there
AVOID = [(x, y + 24 * s) for x in (-320, -192, -64, 64, 192, 320) for y, s in ((0, -1), (144, 1))]
AVOID += [(320, -208), (0, 544), (256, 966), (-224, -3456), (256, -3584), (600, 1450 + TY), (590, -432),
          (SX + 1700, 1250), (SX + 384, 0), (HX + 256, 0), (-448, 1024), (640, 960 + TY),
          (NX, NY + 128), (376, NY + 256), (GATE_X, NY + 128)]       # the night room: BLUE's far side, the stair, the gate
AVOID += [(-320, BY - 24), (-64, BY - 24), (192, BY - 24), (64, BY + 168),     # the 20's doors
          (1856, 1024), (1856, 1360), (1632, 1352), (1440, 1700), (1440, 1732), (1680, 1732),   # the library's ways
          (KEY3[0], KEY3[1]),                                                  # ... key 3 on the dome's floor
          (-480, -368), (-560, -368), (-1150, -400), (-868, -150), (-868, -70),   # the museum's ways
          (-1460, 176), (-1528, -136), (-1216, -400)]
AVOID += [(192, 424), (192, 560), (288, 568)]                               # the depot's bus gate, its lever
AVOID += [(-288, -616), (-224, -616)]                                       # the kiosk's window, its shutter's handle
AVOID += [(p[0] - o[0] * 24, p[1] - o[1] * 24) for _, a, b, o, _, (h1, h2), *_ in POSTS
          for p in (((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((h1[0] + h2[0]) / 2, (h1[1] + h2[1]) / 2))]   # the posts
TAKEN = []
R = {CACO: 31, MANCUBUS: 48, ARACH: 64, BARON: 24, KNIGHT: 24, DEMON: 30, SPECTRE: 30, REVENANT: 20}
TALL = {CACO: 56, MANCUBUS: 64, ARACH: 64, BARON: 64, KNIGHT: 64}
PART_OF = []            # (thing index, part) for every monster and pick-up: the budget by part
PROBLEMS = []


def halton(i, b):
    f, r = 1, 0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


def stands(x, y, r, tall):
    """True if a thing of radius r and height tall can stand at (x, y) (absolute): the floor under its middle, its
    corners and its sides is one floor, with room over it, and no secret's floor."""
    mid = sector_at(x, y)
    if not mid or mid.get("special") or mid["ceil"] - mid["floor"] < tall + 8:
        return False
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, -1), (0, 1), (-1, 0), (1, 0)):
        s = sector_at(x + dx * (r + 2), y + dy * (r + 2))
        if not s or s["floor"] != mid["floor"] or s["ceil"] - s["floor"] < tall + 8 or s.get("special"):
            return False
    return True


def spot(name, r=20, tall=56):
    """A free place for a thing of radius r in area `name` (a Halton sequence: the same every build)."""
    (x1, y1, x2, y2), when = AREAS[name]
    c = t.copies[when]
    for k in range(1, 4000):
        x = round((x1 + r + halton(k, 2) * (x2 - x1 - 2 * r)) / 8) * 8
        y = round((y1 + r + halton(k, 3) * (y2 - y1 - 2 * r)) / 8) * 8
        if not (x1 + r <= x <= x2 - r and y1 + r <= y <= y2 - r):
            continue
        if any(max(abs(x - tx), abs(y - ty)) < r + tr + 8 for tx, ty, tr, tw in TAKEN if tw == when):
            continue
        if any(math.hypot(x - ax, y - ay) < 64 + r for ax, ay in AVOID):
            continue
        px, py = c.P((x, y))
        if any(math.hypot(px - th["x"], py - th["y"]) < r + 28 for th in m.things):     # lamps, pick-ups, the others
            continue
        if not stands(px, py, r, tall):
            continue
        TAKEN.append((x, y, r, when))
        return x, y
    PROBLEMS.append(f"no room in {name}")
    return x1 + 64, y1 + 64


def mark(part, first, last=None):
    PART_OF.extend((i, part) for i in range(first, len(m.things) if last is None else last))


def put(part, name, kind, n, angle=0, **k):
    first = len(m.things)
    for _ in range(n):
        x, y = spot(name, R.get(kind, 20), TALL.get(kind, 56))
        t.copies[AREAS[name][1]].thing(x, y, kind, angle=angle, **k)
    mark(part, first)


def ambush(part, name, cause, kind, n, *, angle=0, after=0, near=0, arg=0):
    """n of `kind` at free spots of `name`, coming when `cause` is due (ajar.zs, AmbushTick)."""
    first = len(m.things)
    spots = [t.copies[AREAS[name][1]].P(spot(name, R.get(kind, 20), TALL.get(kind, 56))) for _ in range(n)]
    ajarthen.ambush(m, cause, arg, kind, *spots, angle=angle, after=after, near=near)
    mark(part, first)


def bearer(part, x, y, kind, key, angle=0, near=NEAR):
    """The turn's ambusher that carries room key `key` (map22.zs, AjarKeyBearer): there on every difficulty."""
    first = len(m.things)
    m.thing(*St.P((x, y)), ajarmap.AMBUSH_T, angle=angle, args=(TURN, kind, 0, near, key), skill=1)
    TAKEN.append((x, y, R.get(kind, 20), THEN))
    mark(part, first)


def items(part, *spec):
    """Pick-ups: (x, y, kind) in NOW's coordinates, or (x, y, kind, THEN)."""
    first = len(m.things)
    for x, y, kind, *when in spec:
        t.copies[when[0] if when else NOW].thing(x, y, kind)
    mark(part, first)


MEGA = 83
BEHIND_SUPPLIES = [(480, -2860, ROCKETBOX), (560, -2860, CELLS), (400, -3060, MEDIKIT), (480, -3060, MEDIKIT)]
mark("theatre now", *MAP03_NOW)
# --- the square now: a standing company, deaf until the turn wakes it (map22.zs); MAP10's weapons and more
items("square", (-576, -16, 2001), (576, -16, 2049), (-560, 160, 2048), (560, 160, 2049), (-400, -280, 2012),
      (180, -120, 2012), (-160, 280, 2046), (160, 280, 2046), (-576, 120, 2002), (576, 120, 2048),
      (0, -280, 2018), (-300, 280, 2049), (300, 280, 2049), (-576, 60, 82), (576, 60, 2003), (0, 280, 2049),
      (-240, -200, 2048), (80, -200, 2046), (-480, 240, 17), (600, 240, 2004), (-600, 280, 2046), (600, -30, 2049),
      (-600, -30, 2049), (-420, 120, 2049), (420, 120, 17), (-100, 240, 2046), (100, 240, 2046), (-560, 100, 2012),
      (560, 100, 2012), (-320, -120, 2011), (-160, -120, 2011), (120, -120, 2011), (420, -20, 2012), (-400, 280, 2015),
      (400, 280, 2015))
SQ = dict(id=SQUARE_TID, ambush=True)
put("square", "sqS", IMP, 4, 90, **SQ)
put("square", "sqS", SERGEANT, 3, 90, **SQ)
put("square", "sqE", CHAINGUNNER, 2, 180, **SQ)
put("square", "sqE", IMP, 2, 180, **SQ)
put("square", "sqW", KNIGHT, 2, 0, **SQ)
put("square", "sqW", SERGEANT, 2, 0, **SQ)
put("square", "lane", REVENANT, 2, 270, **SQ)
put("square", "lane", IMP, 3, 270, **SQ)
put("square", "sqS", CACO, 2, 90, **SQ)
# --- the stop then: the two waves of the turn
ambush("then", "sqST", TURN, IMP, 5, angle=90, after=3)
ambush("then", "sqET", TURN, SERGEANT, 3, angle=180, after=3)
ambush("then", "laneT", TURN, DEMON, 2, angle=270, after=3)
ambush("then", "sqWT", TURN, KNIGHT, 2, angle=0, after=30)
ambush("then", "sqST", TURN, CHAINGUNNER, 3, angle=90, after=30)
ambush("then", "laneT", TURN, REVENANT, 2, angle=270, after=30)
ambush("then", "sqST", TURN, CACO, 2, angle=90, after=30)
# --- the hotel then: key 1's baron in the lobby; MAP02's kind in the halls
bearer("then", HX + 360, 300, BARON, 1, angle=270)
ambush("then", "lobby", TURN, IMP, 4, angle=270, near=NEAR)
ambush("then", "lobby", TURN, SERGEANT, 2, angle=270, near=NEAR)
ambush("then", "hall", TURN, ZOMBIE, 3, angle=0, near=NEAR)
ambush("then", "hall", TURN, SPECTRE, 2, angle=0, near=NEAR)
ambush("then", "kitchen", TURN, KNIGHT, 1, angle=0, near=NEAR)
ambush("then", "kitchen", TURN, IMP, 2, angle=0, near=NEAR)
# --- the theatre then: key 2's baron down by the stage, in the orchestra pit where MAP10 has key 1 (no
# mancubus: the pit is 96 wide, and the stage cannot be seen from the house, so that what stands on it would hold
# back until the player is up there); the stage, the house and the foyer
bearer("then", 1104, 520 + TY, BARON, 2, angle=180, near=900)
ambush("then", "stageT", TURN, IMP, 3, angle=180, near=900)
ambush("then", "houseT", TURN, DEMON, 3, angle=90, near=NEAR)
ambush("then", "houseT", TURN, SERGEANT, 3, angle=90, near=NEAR)
ambush("then", "foyerT", TURN, IMP, 3, angle=270, near=NEAR)
ambush("then", "foyerT", TURN, CHAINGUNNER, 2, angle=270, near=NEAR)
ambush("then", "stageT", TURN, REVENANT, 1, angle=180, near=900)
# --- the station then: a big one on the platforms, not needed; a megasphere for whoever goes
items("station", (SX + 1060, 1100, MEGA, THEN))
ambush("station", "farplat", TURN, SERGEANT, 4, angle=270, near=900)
ambush("station", "farplat", TURN, CHAINGUNNER, 3, angle=270, near=900)
ambush("station", "tracks", TURN, IMP, 4, angle=90, near=900)
ambush("station", "tracks", TURN, DEMON, 2, angle=90, near=900)
ambush("station", "conc", TURN, IMP, 2, angle=90, near=NEAR)
ambush("station", "tracks", TURN, ARACH, 1, angle=90, near=900)
# --- the depot then, on coming back: MAP10's mix
ambush("then", "depotT", TURN, IMP, 4, angle=270, near=NEAR)
ambush("then", "depotT", TURN, SERGEANT, 3, angle=270, near=NEAR)
ambush("then", "depotT", TURN, DEMON, 2, angle=270, near=NEAR)
ambush("then", "depotT", TURN, KNIGHT, 1, angle=270, near=NEAR)
# --- the last one: keys 3 and 4 both in hand (cause 65, args[4] 34), at the stop then
ambush("then", "sqST", LAST_KEYS, KNIGHT, 2, angle=90, after=1, arg=34)
ambush("then", "sqWT", LAST_KEYS, REVENANT, 2, angle=0, after=2, arg=34)
ambush("then", "sqET", LAST_KEYS, CACO, 2, angle=180, after=2, arg=34)
ambush("then", "laneT", LAST_KEYS, IMP, 3, angle=270, after=1, arg=34)
# --- the theatre now: an ambush when BLUE is taken, in the rooms behind the foyer and the foyer (PLAN.md, "MAP22:
# BLUE's ambush with an arch-vile"): the foyer's dead to raise, the rooms behind it for cover. The arch-vile is
# there on every difficulty but the easiest (skill 2 up: ajarmap.ambush's own `skill`, in its turn in the count)
items("theatre now", *BEHIND_SUPPLIES)          # for it: a box of rockets, a cell pack, two medikits
ambush("theatre now", "behindN", 10 + BLUE, IMP, 2, angle=0, after=1)
ambush("theatre now", "foyerN", 10 + BLUE, CHAINGUNNER, 2, angle=90, after=1)
ambush("theatre now", "foyerN", 10 + BLUE, KNIGHT, 2, angle=90, after=1)
_first = len(m.things)
ajarmap.ambush(m, 10 + BLUE, VILE, t.now.P(spot("foyerN", R.get(VILE, 20), TALL.get(VILE, 56))), angle=90, after=3,
               skill=2)
mark("theatre now", _first)
ambush("theatre now", "foyerN", 10 + BLUE, REVENANT, 2, angle=90, after=6)
items("theatre now", (-400, -3200, 2049), (40, -3200, 2048), (-400, -3420, 2012), (40, -3420, 2046),
      (300, -2900, 2049), (440, -2900, 17))
# --- the gate's small company: when its bolt is drawn (the player east of it, come through frame 125), in the
# west part then
ambush("then", "gateW", ajarthen.AMBUSH_BOLTS, IMP, 2, angle=0, after=1, arg=GATE_TAG)
ambush("then", "gateW", ajarthen.AMBUSH_BOLTS, REVENANT, 1, angle=0, after=1, arg=GATE_TAG)
# --- the depot now: MAP10's company and its stores
put("depot now", "depotN", IMP, 4, 270)
put("depot now", "depotN", SERGEANT, 3, 270)
put("depot now", "depotN", ZOMBIE, 3, 270)
put("depot now", "depotN", DEMON, 2, 270)
put("depot now", "depotN", CHAINGUNNER, 2, 270)
items("depot now", (-480, 580, 2049), (480, 580, 2048), (-480, 900, 2046), (480, 900, 2012), (0, 940, 2049),
      (-200, 580, 2008), (200, 580, 2007))
items("secrets", (-448, 1024, 2019), (-352, -784, 2013))       # the depot's cache; the kiosk: inside it, where MAP10 has its plasma rifle


# --- MAP22 bigger (PLAN.md, "Fights and supplies"): the other stop, the observatory, the museum. The supplies are
# now only, and each part now pays for itself; the fights then are paid for by the square now, the museum now and
# the observatory now together (the budget below). Nothing that comes at the player through hung doors is a
# cacodemon, but for the dome's, which stay in it, and the other stop's two, standing deaf in its lane


def ambush_at(part, cause, kind, when, *spots, angle=0, after=0, near=0, arg=0):
    """As ambush(), at given spots (NOW's coordinates) in copy `when`; each must be one a `kind` can stand at."""
    first, c = len(m.things), t.copies[when]
    for x, y in spots:
        if not stands(*c.P((x, y)), R.get(kind, 20), TALL.get(kind, 56)):
            PROBLEMS.append(f"no room for {kind} at {(x, y)}")
        TAKEN.append((x, y, R.get(kind, 20), when))
    ajarthen.ambush(m, cause, arg, kind, *(c.P(p) for p in spots), angle=angle, after=after, near=near)
    mark(part, first)


# the other stop now: standing, as MAP10's (not woken by the turn: it is not the square's company); bullets and
# stimpacks
items("stop2 now", (-600, BY - 120, AMMOBOX), (600, BY - 120, AMMOBOX), (-560, BY + 400, AMMOBOX),
      (560, BY + 400, AMMOBOX), (0, BY + 400, AMMOBOX), (-560, BY + 60, STIM), (560, BY + 60, STIM),
      (-240, BY - 240, STIM), (432, BY - 240, STIM), (-560, BY + 120, MEDIKIT))
# (two pick-ups lay NOW at the foot of a first-aid post, the square's medikit at (160, -280) and this stop's stimpack
# at (240, BY - 240): first aid on the ground before a post said to be empty. Moved off to (180, -120) and
# (432, BY - 240), 2026-12-01)
put("stop2 now", "st2S", IMP, 3, 90)
put("stop2 now", "st2S", SERGEANT, 3, 90)
put("stop2 now", "st2B", KNIGHT, 1, 270)
put("stop2 now", "st2E", IMP, 1, 180)
put("stop2 now", "st2B", CACO, 2, 270, ambush=True)
# the other stop then: the turn, when the player is next there
ambush("stop2 then", "st2ST", TURN, IMP, 4, angle=90, near=NEAR)
ambush("stop2 then", "st2ET", TURN, CHAINGUNNER, 2, angle=180, near=NEAR)
ambush("stop2 then", "st2WT", TURN, CHAINGUNNER, 1, angle=0, near=NEAR)
ambush("stop2 then", "st2WT", TURN, KNIGHT, 1, angle=0, near=NEAR)
ambush("stop2 then", "st2BT", TURN, REVENANT, 1, angle=270, near=NEAR)
ambush("stop2 then", "st2BT", TURN, IMP, 1, angle=270, near=NEAR)
# the observatory now: the library standing; the dome standing (cacodemons and lost souls: it is 448 high), key 3
# on its sunk floor and a box of rockets by it; key 3 taken (cause 3), revenants on the ledge and knights at the
# top of the stair out, 2 s on
items("observatory now", (1632, 1040, CELLS), (2080, 1040, CELLS), (1700, 1340, SHELLBOX), (2032, 1340, SHELLBOX),
      (1632, 1300, MEDIKIT), (2080, 1300, MEDIKIT), (1956, 1736, ROCKETBOX), (1720, 1736, MEDIKIT),
      (1440, 1380, SHELLBOX), (1520, 1352, MEDIKIT))
ajarmap.key(m, 3, *KEY3)
put("observatory now", "lib", IMP, 4, 270)
put("observatory now", "lib", REVENANT, 2, 270)
put("observatory now", "lib", KNIGHT, 1, 270)
put("observatory now", "lib", CHAINGUNNER, 1, 270)
put("observatory now", "dome", CACO, 3, 270)
put("observatory now", "dome", SOUL, 2, 270)
ambush_at("observatory now", 3, REVENANT, NOW, (1824, 1432), (1888, 1432), angle=270, after=2)
ambush_at("observatory now", 3, KNIGHT, NOW, (1440, 1732), (1440, 1640), angle=0, after=2)
# the observatory then: the turn, when next there; nothing to find there
ambush("observatory then", "libT", TURN, IMP, 5, angle=270, near=NEAR)
ambush("observatory then", "libT", TURN, KNIGHT, 1, angle=270, near=NEAR)
ambush("observatory then", "domeT", TURN, CACO, 2, angle=270, near=NEAR)
# the museum then: the turn, when the player is next in it: the mancubus in the great hall carries key 4
MANCUBUS_AT = (-736, -280)
if not stands(*St.P(MANCUBUS_AT), R[MANCUBUS], TALL[MANCUBUS]):
    PROBLEMS.append("no room for key 4's mancubus")
bearer("museum then", *MANCUBUS_AT, MANCUBUS, 4, angle=0)
ambush("museum then", "hallT", TURN, KNIGHT, 2, angle=0, near=NEAR)
ambush("museum then", "hallT", TURN, IMP, 2, angle=0, near=NEAR)
ambush("museum then", "galleryT", TURN, IMP, 5, angle=270, near=NEAR)
ambush("museum then", "cellarT", TURN, DEMON, 4, angle=0, near=NEAR)
# the cellar's stock THEN (task map22-square2; Vadim, 2026-12-13, in the cellar after its demons, 27 health and nothing
# found: "Map22 - could we have something useful here?"): on the large crate's top a medikit and a box of shells, on
# the small one's a box of bullets, each 12 in from the edge the cellar is walked from (the crates are 48 high: their
# tops are reached from the floor, itemcheck), seen from the bay he drops into. On every difficulty
CELLAR_STOCK = [(-1356, -324, MEDIKIT), (-1356, -384, SHELLBOX), (-1216, -164, AMMOBOX)]
items("museum then", *((x, y, kind, THEN) for x, y, kind in CELLAR_STOCK))
# the museum now: standing, MAP10's kind; a rocket launcher and its rockets, shells, medikits, armour in the
# cellar, cells in the gallery; the megasphere in PINK's store (a secret)
items("museum now", (-576, -600, LAUNCHER), (-560, -560, ROCKETBOX), (-1080, -600, ROCKETBOX), (-576, -170, SHELLBOX),
      (-1130, -170, MEDIKIT), (-560, -480, MEDIKIT), (-1560, -150, ARMOR), (-1220, -420, SHELLS),
      (-760, -60, SHELLBOX), (-1440, 360, MEDIKIT), (-1440, -40, MEDIKIT), (-1500, -480, MEDIKIT), (-1096, 240, CELLS), (-824, 360, ROCKETBOX))
items("secrets", (-1160, 560, MEGA))
put("museum now", "hall", SERGEANT, 3, 0)
put("museum now", "hall", IMP, 4, 0)
put("museum now", "hall", KNIGHT, 1, 0)
put("museum now", "cellar", SPECTRE, 3, 180)
put("museum now", "gallery", REVENANT, 2, 270)
put("museum now", "gallery", CHAINGUNNER, 1, 270)
# the first-aid posts (above): each thing once, THEN, the post's part of its own (budget.py counts an AjarKept as
# what it is)
_first = len(m.things)
for x, y, what, tid in KEPT:
    St.thing(x, y, KEPT_T, args=(tid, what))
mark("posts", _first)

# --- the budget, part by part: each part now pays for itself (ammunition at least 1.6 times its monsters' health
# on "Resident"); the fights then (the square's waves, the districts', the last one) are paid for by the square
# now, the museum now and the observatory now together
SKILLS = m._skills()
BUDGET = {}
for part in dict.fromkeys(p for _, p in PART_OF):
    idx = [i for i, p in PART_OF if p == part]
    for level in (3, 1):
        BUDGET[(part, level)] = budget.reckon([m.things[i] for i in idx], [SKILLS[i] for i in idx], level)
PAY_THEN = ("square", "museum now", "observatory now", "then", "station", "stop2 then", "observatory then",
            "museum then")
for level in (3, 1):
    idx = [i for i, p in PART_OF if p in PAY_THEN]
    BUDGET[("square, museum, observatory now and then", level)] = budget.reckon(
        [m.things[i] for i in idx], [SKILLS[i] for i in idx], level)
for part in ("theatre now", "depot now", "stop2 now", "museum now", "observatory now",
             "square, museum, observatory now and then"):
    r = BUDGET[(part, 3)]
    assert r["dmg"] >= 1.6 * r["hp"], budget.line(part, r, 3)
MONSTERS = {lv: sum(budget.reckon(m.things, SKILLS, lv)["monsters"].values()) for lv in (1, 2, 3, 4)}
assert 200 <= MONSTERS[3] <= 250, MONSTERS
assert not PROBLEMS, PROBLEMS

PUZZLE = puzzle22.PUZZLE22

# THE LOOK (tools/look22.py, tools/gfx_look22.py): THEN's own surfaces, forty years younger than NOW's. AJAR_TOWN 1, 2,
# 3: that look for every group; 0: the plain level as it was before the looks, and the look's files are not imported;
# unset or mix: Vadim's picks (look22.MIX), the level in the game (chosen 2026-11-29: look 1, Working Day).
if (os.environ.get("AJAR_TOWN") or TOWN_DEFAULT).strip() != "0":
    import sys                                                          # noqa: E402
    import look22                                                       # noqa: E402
    TOWN = look22.setting(TOWN_DEFAULT)
    look22.apply(sys.modules[__name__], TOWN)

# The stop's post NOW (PLAN.md, "Four small owed items", 2026-12-09): MAP10's, forty years on, its clock stopped at a
# quarter to twelve (AjarTownStand args[0] 4, MAP10's frame D), at MAP10's spot (208, -232): the spot where THEN has
# its post with the clock going (look22.SPOTS, there shifted by OFF). After every other thing, as MAP10's: a picture,
# not solid, no tid, nothing stops at it. Only with MAP10's look, whose picture it is.
if ten.LOOK:
    m.thing(*ten.STAND_AT, ten.STAND_T, angle=0, args=(4,))

# the fitters' door rest's two 3D floors (THEN, under the tag; dress28.rest_controls): their control sectors east of
# everything
STAND22_CONTROLS = (max(p[0] for poly in m.polys for p in poly) + 256, OFF[1])
dress28.rest_controls(m, STAND22_CONTROLS, STAND22_TAGS, DAY, D)

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["budget"]:
        for (part, level), r in BUDGET.items():
            print(budget.line(part, r, level))
        print("monsters by skill:", MONSTERS)
    else:
        sys.stdout.write(m.textmap())
