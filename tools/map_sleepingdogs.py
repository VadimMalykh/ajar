"""Act 3, level 3: "Sleeping Dogs" (MAP23). PLAN.md, "MAP23 "Sleeping Dogs": the
first version, as decided" (with its part "Corrected by the solver") and "... the
first playable version"; the lab: "The kennel lab"; the way out: "MAP23: the way out
built, BLUE, the press" (as decided, and built 2026-11-28); the third version: "MAP23
"Sleeping Dogs": the third version, as decided" and "... (built 2026-12-04)": the row
of pens 2 and 3 and their tenants, the panes, the one-way round (its bus at the
stop was taken out again: PLAN.md, "MAP23: the bus taken out (2026-12-04)").

The institute's animal house twice: NOW (night, the ruin, Doom's tenants; the runs
open to the hall, their gates and turnstiles gone) and THEN, forty years before
(day; every part locked for the night from the next and entered only by the
clocked door; the specimens in their runs). THEN is NOW + (0, -8192), south of it
(tools/ajarthen.py, src/zscript/then.zs): a monster THEN that is after a player
NOW walks north, so every pen and stall lies on the south side or at the south
end of its run, and one left with its gate open walks away from it.

A monster alive THEN shows NOW as its bones while the clocked door hangs nowhere
(from the first tic); killed THEN, its bones are there for good. Bones weigh (pen
1's scales, AjarKennelScales) and a big one's are a step (AjarKennel, kennel.zs).
Each run THEN has a stock rig that stocks it (RIGS; AjarStockGate, map23.zs), a machine of the clock department's:
rig 3 on the kennels' run's north wall at its east end, rig 4 on the stalls' run's west wall, rig 5 on the big run's
north end; NOW the same three bodies, dead and shuttered.

Places (NOW's coordinates; x east, y north):
  yard     (0, -256, 640, 512) the start: line 6's shelter, the clocked door
           leaning in it, a shotgun. North: the house's front door (Doom's, USE;
           THEN locked) into the hall, and frame 101 (the clocked door's alone).
           East: glass onto the big run (nothing passes, monsters do not see
           through), and the big run's gateway (open NOW, shut THEN). THEN
           sealed; behind the shelter a secret (a megasphere).
  hall     (0, 592, 768, 1216) NOW only: the hub.
  kennels  west of the hall: the run (-912, 960, -16, 1216), three pens along its
           south side (pen 1 the scales), the keeper's passage (-1040, 544, -16,
           672) south of the pens with a hatch into each and its leg up the west
           side to the turnstile; frame 102 in the passage's south wall; S1 in it
           (key 1, the super shotgun) and the second shutter (1000): BLUE's room
           (BLUE, the plasma rifle, the blue armour). The row (both times): on the
           line y 816 the west hatch from the leg into pen 1 (-928, 784, -880,
           848) and an opening in each wall between pens (-640.. and -368..,
           784..848), all of the hatch's shape; the east leg (-80, 672, -16, 944)
           from the passage up to the run, its turnstile (-80, 944, -16, 960).
           THEN: pens 2 and 3 hold a tenant each (ARRANGEMENT), asleep, deaf,
           facing east on the row's line; their gates real, shut, each on a lever
           east of its pane (AjarPenLever: "Occupied." while the tenant lives);
           the passage sees into them through panes (GLASS, sill 24 to 120); the
           prizes in their north halves (pen 2 two cell packs, two medikits; pen
           3, a secret, the BFG9000 and a cell pack); the round one way: the west
           turnstile in from the leg only, the east one out to its leg only
           (AjarSleepingDogs bars the line; "The turnstile turns one way.").
           NOW the panes are hatches, the gates gone, the levers dead plates.
  stalls   east: the run (1152, 640, 1408, 1536), at its south end behind a
           funnel the stall (1240, 304, 1320, 496), the passage south of it (frame
           103) and its leg up the east side to the turnstile. NOW the ledge at
           48 along both sides and round the end: key 2 and a soul sphere.
  guards   north of the hall: THEN the isolation run (0, 1280, 768, 1472), frame
           124 in its west end, the turnstile into the passage (0, 1488, 1040,
           1616) north of it, the pen at its east end (784, 1280, 1024, 1472).
           NOW the antechamber (frame 104), a doorway, the guard room: two barons
           and an arch-vile; RED on its far side.
  big run  (656, -896, 912, 560) east of the yard; at its south end behind a
           funnel the crush (720, -1296, 848, -1040). NOW the big one's bones in
           its middle; the ledge round the crush and in its east wall the brass
           door (keys 1 and 2) to a passage and the night room (way_home: BLUE's
           far side, the brass frame 109: any door hangs there since
           2026-12-10, only BLUE makes the way out). THEN the cyberdemon; the
           crush's roof a press (AjarCrushPress); the night room's place a sealed
           store with BLUE's far side THEN.
  big run's keeper's passage (560, -1456, 1072, -1312 THEN; -1360 NOW): sealed at
           both times, RED's far side and frame 105; THEN the crush's hatch, the
           pier, the lever behind it, the crush's gate's lever and the press's
           lever by the glass, the press's notice on the east wall (NOW the
           levers dead, the notice aged).
The old door rule is on (Times(old=True)).
The checks: src/zscript/map23.zs (MODE=1..4 tools/smoke.sh).
"""
import math

import ajarmap
import ajarthen
import budget
import puzzle23
import rig_body
from ajarmap import RED, BLUE, far_id
from ajarthen import Times, Part, NOW, THEN, heights
from udmf import Map, rect

m = Map()
import gfx_institute
m.align |= gfx_institute.ALIGNED            # MAP11's walls are laid by where they are

OFF = (0, -8192)                            # THEN is south of NOW
t = Times(m, off=OFF, at=(320, 64), old=True)        # a door left hanging: the old door rule (PLAN.md)

CO, LA, AR, LB = Part("CO"), Part("LA"), Part("AR"), Part("LB")
FL, FC, FA, FR = Part("FL"), Part("FC"), Part("FA"), Part("FR")
KL, KC, KA = Part("KL"), Part("KC"), Part("KA")
STONE = "TANROCK2"                          # Doom's stone NOW
TRIM, TRIMF = "AJTRIM", "AJTRIMF"
GLASS = dict(mid="AJGLAS", midboth=True, blocking=True, blockeverything=True, blockhitscan=True,
             blockprojectiles=True, blocksight=True, blocksound=True)
CRUSH_GLASS = {k: v for k, v in GLASS.items() if k != "blocksound"}

ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE = 3004, 9, 3001, 3002, 58
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, VILE, CYBER = 65, 69, 3003, 66, 3006, 3005, 67, 64, 16

# tags, tids, causes (map23.zs has the same)
KEN_DOGS, STALL_DOGS, BIG_ONE, GUARDS = 2311, 2312, 2313, 2314      # the specimens' tids (not counted as kills)
TENANT2, TENANT3 = 2315, 2316               # THEN: the tenants of pens 2 and 3 (specimens; the third version)
KEN_RUN, STALL_RUN, BIG_RUN, CRUSH = 2321, 2322, 2323, 2324         # THEN: the sectors a stock rig watches; the crush
PEN1_GATE, STALL_GATE, ISO_GATE, CRUSH_GATE = 21, 22, 23, 24        # THEN: the gates' causes (tid), lever by lever
PEN2_GATE, PEN3_GATE = 26, 27               # THEN: pens 2 and 3's gates (the third version), on AjarPenLever
GATE_TAG = {PEN1_GATE: 61, STALL_GATE: 62, ISO_GATE: 63, CRUSH_GATE: 64, PEN2_GATE: 65, PEN3_GATE: 66}
PEN2_LEVER, PEN3_LEVER = 2317, 2318         # THEN: their levers' AjarPenLever (tid): "Occupied." while the tenant lives
PENLEVER_T = 20204                          # AjarPenLever (map23.zs)
TURN_W, TURN_E = 2392, 2393                 # THEN: the one-way turnstiles' lines that AjarSleepingDogs bars for the player
S1, S2 = 71, 72                             # NOW: pen 1's shutters (400: key 1; 1000: BLUE's room)
PEN1 = 81                                   # NOW: pen 1's floor, the scales
BRASS_TAG = 2330                            # NOW: the brass door's sector (its ambush when it first opens)
LOCKED = 2340                               # THEN: "Locked for the night." (the house's front door)
BRASS_LINE = 2390                           # its mouth on the crush's side (the tests)
SCALES_T, GATE_T = 20193, 20194             # AjarKennelScales (kennel.zs), AjarStockGate (map23.zs)
RIG_MOUTH = {3: 2395, 4: 2396, 5: 2397}      # THEN: the lines before the stock rigs' mouths (AjarStockGate opens them to what comes)
RIG_LIT = 140                               # NOW the dead rigs' pictures' own light, as MAP21's dead machine's (the runs: 120)
PRESS, PRESS_T = 25, 20209                  # THEN: the crush's press (its lever's tid), AjarCrushPress (map23.zs)
HOME23 = puzzle23.HOME23                    # NOW: the night room's brass frame (any door); BLUE's far sides 202, 222
HATCH_FLOOR, HATCH_CEIL = 24, 56
PRESS_FACE = "AJSHUT"                       # THEN: the press's face, where the crush's roof comes below its neighbours'
LEDGE = 48
# The tenants of pens 2 and 3 THEN (PLAN.md, "MAP23 "Sleeping Dogs": the third version, as decided": the rule that
# picks them from the kennel lab's ninth pair). "A": a mancubus in pen 2, a hell knight in pen 3; "B" the other way.
ARRANGEMENT = "A"


def moreids(*tags):
    return {"moreids": " ".join(str(x) for x in tags)}


def fit(c, box, features, **base):
    """The room `box` cut along every feature's edges; a feature's changes, or
    None: no sector there (a pier)."""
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


def hatch(c, box):
    """A feeding hatch: 64 wide, floor 24, 32 high (the lab's): sight and shots pass, nobody walks through."""
    c.room(box, floor=HATCH_FLOOR, ceil=HATCH_CEIL, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)


PANE_FLOOR, PANE_CEIL = 24, 120


def pane(c, box):
    """A pane that shows one way (the kennel lab's row): a hatch's 64 of wall, sill 24, up to 120, both faces
    GLASS: the player sees through it, the tenant never sees him, nothing passes."""
    c.room(box, floor=PANE_FLOOR, ceil=PANE_CEIL, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
    x1, y1, x2, y2 = box
    for y in (y1, y2):
        c.line((x1, y), (x2, y), **GLASS)


def gate(c, box, cause, high, *, tags=(), start=1):
    """A pen's or a stall's gate THEN: a shutter on its lever (found open), held while anything stands under
    it; NOW gone (open floor). `tags`: more tags for the sector THEN (the run a stock rig watches)."""
    if c.then:
        c.room(box, floor=0, ceil=high, wall="AJSHUT", ftex=TRIMF, ctex=TRIMF, light=c.light, id=GATE_TAG[cause],
               raw=dict(heights(ceils=(0, high), hold=True), **moreids(*tags)))
        x1, y1, x2, y2 = box
        across = (x2 - x1) > (y2 - y1)
        for e in (((x1, y1), (x2, y1)), ((x1, y2), (x2, y2))) if across else (((x1, y1), (x1, y2)), ((x2, y1), (x2, y2))):
            c.line(*e, upper="AJSHUT", dontpegtop=True)
    else:
        c.room(box, floor=0, ceil=high, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)


def shut_gate(c, box, high):
    """A pen's gate THEN that is shut and has no lever (pens 2 and 3): a closed shutter."""
    c.room(box, floor=0, ceil=0, wall="AJSHUT", ftex=TRIMF, ctex=TRIMF, light=c.light)


def turnstile(c, box, along_x, barred=None):
    """The turnstile THEN (the lab's): a gap 64 wide, 96 high, two block-monsters lines; the player passes
    both ways with a door or without. NOW gone: a plain gap. `barred` (the kennels' two, the third version):
    (which line, 0 the west or south one, 1 the other; its id): THEN that line is the one AjarSleepingDogs bars
    to the player while he is on its far side, so that he passes one way only."""
    c.room(box, floor=0, ceil=96, wall="SUPPORT3", ftex="FLAT23", ctex="FLAT23", light=c.light)
    if c.then:
        x1, y1, x2, y2 = box
        for k, e in enumerate((((x1, y1), (x1, y2)), ((x2, y1), (x2, y2))) if along_x else (((x1, y1), (x2, y1)), ((x1, y2), (x2, y2)))):
            c.line(*e, blockmonsters=True, **(dict(id=barred[1]) if barred and barred[0] == k else {}))


def lever_then(a, b, cause):
    """A gate's lever THEN on the 64-long wall piece a-b (USE steps its cause)."""
    t.then.cut(a, b)
    t.then.line(a, b, special=130, args=(cause,), playeruse=True, repeatspecial=True, mid=ajarthen.LEVER[THEN],
                exact=True, dontpegbottom=True)


def stone(c, a, b):
    """NOW: Doom's stone on the wall piece a-b (where a hatch was)."""
    c.cut(a, b)
    c.line(a, b, mid=STONE, exact=True)


# The stock rigs (PLAN.md, "MAP23: the keepers' story and the stock rigs"): the clock department's machines 3, 4 and 5,
# one in each stocked run at both times, small brothers of Machine 7 (the body: tools/rig_body.py). THEN the mouth is
# open onto a dark throat that goes on behind the wall (nothing of the map is there THEN); the animal is put there and
# walks out (AjarStockGate). NOW the mouth is shut by a rusted shutter.
# at: the middle of the body's back, on the wall; out: the way the mouth looks; deep: the throat's last part, where
# the animal is put (wider than it is), behind RIG_LIP of a lighter one
RIG_LIP = 16
RIGS = {3: dict(at=(-80, 1216), out=(0, -1), size="S", deep=64),
        4: dict(at=(1152, 1472), out=(1, 0), size="S", deep=64),
        5: dict(at=(784, 560), out=(0, -1), size="B", deep=88)}
RIG_BOX = {n: rig_body.Body(r["at"], r["out"], r["size"]).all for n, r in RIGS.items()}


def rig(c, n, tag):
    """Rig n's body, and THEN its throat; the features the run round it is cut with."""
    r = RIGS[n]
    raw = dict(raw=moreids(tag)) if c.then else {}
    first = len(m.sectors)
    b = rig_body.body(c, r["at"], r["out"], n, size=r["size"], dead=c.now, light=152 if c.then else c.light,
                      lit=None if c.then else RIG_LIT, ftex=TRIMF, ctex=TRIMF, **raw)
    dressing(first, group="pens", ftex="ST", ctex="ST")                 # (brushed steel)
    h, back = b.half, -RIG_LIP - r["deep"]
    if c.then:
        base = dict(floor=0, ceil=b.size["high"], wall=f"AJRGV{r['size']}T", ftex=TRIMF, ctex=TRIMF, **raw)
        first = len(m.sectors)
        c.room(b.box(-h, -RIG_LIP, h, 0), light=96, **base)
        c.room(b.box(-h, back, h, -RIG_LIP), light=64, **base)
        dressing(first, group="runs", ftex="RF", ctex="ST")
        c.line(b.P(-h, back), b.P(h, back), mid=f"AJRGB{r['size']}T", exact=True)
        # the line between the towers' fronts lets no monster in; it lets out what the rig brings (AjarStockGate)
        c.line(b.P(-h, rig_body.WING), b.P(h, rig_body.WING), id=RIG_MOUTH[n], blockmonsters=True)
    return b.features


def rig_gate(n, *args):
    """Rig n's AjarStockGate THEN, in its throat's deep part, facing out."""
    r = RIGS[n]
    b = rig_body.Body(r["at"], r["out"], r["size"])
    t.then.thing(*b.P(0, -RIG_LIP - r["deep"] // 2), GATE_T, angle={(0, -1): 270, (1, 0): 0}[r["out"]],
                 args=(*args, *(0,) * (4 - len(args)), RIG_MOUTH[n]))


def run(c, box, n, tag, ceil, features=()):
    """A run and the stock rig n in it: THEN its sectors, the rig's mouth and throat too, carry `tag` (the rig
    watches them)."""
    body = rig(c, n, tag)
    first = len(m.sectors)
    fit(c, box, [*features, *body], floor=0, ceil=ceil, wall=CO, ftex=FC, ctex=KC, light=c.light,
        **(dict(raw=moreids(tag)) if c.then else {}))
    for i in range(first, len(m.sectors)):                              # the towers: the run's wall behind (their tops are never seen)
        if m.sectors[i].get("d_rig"):
            DRESS[i] = dict(group="runs", wall="RW", ftex="RF", ctex="RC")


# =================================================================================================================
# 1. THE YARD (the start)
# =================================================================================================================
YARD = (0, -256, 640, 512)
# (the third version had a road south of the yard and a bus at its kerb, scenery; taken out the same day: Vadim,
# "don't quite get why we need the bus here at all". The stop is the shelter and its plate, as before.)
SHELTER = (32, 128, 192, 320)
GLASS_Y = (-176, 336)
GATEWAY_Y = (384, 496)


def yard(c):
    fit(c, YARD, [(SHELTER, dict(ceil=112, ctex=KL, light=c.light - 16))], floor=0, ceil=256, wall=LB, ftex=FL,
        ctex="F_SKY1", light=c.light + 16)
    # the glass onto the big run: a strip 16 deep, sill 8, 128 of glass; nothing passes, nobody sees through
    c.room((640, GLASS_Y[0], 656, GLASS_Y[1]), floor=8, ceil=136, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
    for x in (640, 656):
        c.line((x, GLASS_Y[0]), (x, GLASS_Y[1]), **GLASS)
    # the big run's gateway: open NOW, shut THEN
    if c.now:
        c.room((640, GATEWAY_Y[0], 656, GATEWAY_Y[1]), floor=0, ceil=160, wall=TRIM, ftex=TRIMF, ctex=TRIMF,
               light=c.light)
    else:
        for x in (640, 656):
            c.cut((x, GATEWAY_Y[0]), (x, GATEWAY_Y[1]))
            c.line((x, GATEWAY_Y[0]), (x, GATEWAY_Y[1]), mid="AJSHUT", exact=True)
    # the house's front door: NOW Doom's (USE), THEN the institute's, locked for the night
    if c.now:
        c.room((288, 512, 352, 528), floor=0, ceil=96, wall="DOORTRAK", ftex="FLAT20", ctex="FLAT20", light=c.light)
        d = c.room((288, 528, 352, 576), floor=0, ceil=0, wall="BIGDOOR2", ftex="FLAT20", ctex="FLAT20", light=c.light)
        c.room((288, 576, 352, 592), floor=0, ceil=96, wall="DOORTRAK", ftex="FLAT20", ctex="FLAT20", light=c.light)
        for y in (528, 576):
            c.line((288, y), (352, y), back=d, special=12, args=(0, 32, 150), playeruse=True, monsteruse=True,
                   repeatspecial=True)
        for x in (288, 352):
            for y1, y2 in ((512, 528), (576, 592)):
                c.line((x, y1), (x, y2), mid="DOORTRAK", dontpegbottom=True)
    else:
        c.room((288, 512, 352, 528), floor=0, ceil=128, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
        c.line((288, 528), (352, 528), mid="AJHDOR", special=130, args=(LOCKED,), playeruse=True, repeatspecial=True,
               exact=True, dontpegbottom=True)
    # THEN: the secret behind the shelter (a gap in the yard's west wall, a closet)
    if c.then:
        c.room((-16, 192, 0, 256), floor=0, ceil=96, wall=LB, ftex=FL, ctex=KL, light=c.light - 40)
        c.room((-112, 176, -16, 272), floor=0, ceil=96, wall=LB, ftex=FL, ctex=KL, light=c.light - 40, special=1024)


t.both(yard)
t.clock_frame((480, 512), (544, 512), (0, 1), 101, when=(NOW, THEN))
t.line((480, 512), (544, 512), upper=LB, dontpegtop=True)
t.locked(320, 480, LOCKED)
t.clocked(112, 224, 0)                                                  # leaning in the shelter
START = (320, 32)
m.thing(*START, 1, angle=10)                                            # facing the glass: the bones beyond it

# =================================================================================================================
# 2. THE HALL (NOW only)
# =================================================================================================================
# The house bigger (PLAN.md, "MAP23: the house bigger, the same puzzle: as designed"): the hall doubled east to x 1136,
# over the corridor to the stalls' run (gone; the run's own opening stays at x 1136..1152); four piers 64 square in
# the new east half for cover (none in the strip y 1024..1152 the tests walk, none west of x 800); a visitors' desk by
# the front door: a counter 160 long and 32 deep, 40 high, its short return at the east end northward (an L), east of
# the door, 72 out from the south wall (the staff's side behind it), clear of the tests' walks west of the door.
HALL = (0, 592, 1136, 1216)
PIERS = [(864, 704, 928, 768), (1008, 704, 1072, 768), (864, 880, 928, 944), (1008, 880, 1072, 944)]
COUNTER = (400, 664, 560, 696)
RETURN = (528, 696, 560, 744)
# the fronts that face the room, drawn from their own ends (tools/dogs23.py hangs them): (a, b, the way the viewer
# looks, picture, its parameters); the surgery's cabinets' come with them below
FRONTS = [((400, 696), (528, 696), (0, -1), "counter", dict(plate=True)),
          ((528, 696), (528, 744), (1, 0), "counter", {}),
          ((528, 744), (560, 744), (0, -1), "counter", {})]
DRESS = {}                  # NOW's new sectors: how the look dresses each (tools/dogs23.py; index -> what)


def dressing(first, **how):
    """The look's word on the sectors made since `first` (tools/dogs23.py reads DRESS)."""
    for i in range(first, len(m.sectors)):
        DRESS[i] = how


n = t.now
_first = len(m.sectors)
fit(n, HALL, [(p, None) for p in PIERS] + [(b, dict(floor=40, side=AR, ftex=FR, d_desk=1)) for b in (COUNTER, RETURN)],
    floor=0, ceil=192, wall=LB, ftex=FL, ctex=KL, light=136)
for i in range(_first, len(m.sectors)):     # the desk: polished wood in panels, a dark leather top
    DRESS[i] = dict(group="hall", wall="HW", side="FU", kind="desk", ftex="FT", ctex="HC") if \
        m.sectors[i].get("d_desk") else dict(group="hall", wall="HW", ftex="HF", ctex="HC")
n.room((-16, 600, 0, 664), floor=0, ceil=128, wall=LB, ftex=FL, ctex=KL, light=128)        # to the kennels' passage
n.room((-16, 1056, 0, 1184), floor=0, ceil=160, wall=LB, ftex=FL, ctex=KL, light=128)      # to the kennels' run
n.room((96, 1216, 160, 1280), floor=0, ceil=128, wall=LB, ftex=FL, ctex=KL, light=128)     # to the antechamber
HALL_OPENING = (1136, 1024, 1152, 1152)
n.room(HALL_OPENING, floor=0, ceil=160, wall=CO, ftex=FC, ctex=KC, light=120)              # to the stalls' run

# =================================================================================================================
# 3. THE KENNELS
# =================================================================================================================
KRUN = (-912, 960, -16, 1216)
PENS = ((-880, -640), (-608, -368), (-336, -96))
PMID = tuple((a + b) // 2 for a, b in PENS)                             # -760, -488, -216
PEN_Y = (688, 944)
KPASS = (-1040, 544, -16, 672)
KLEG = (-1040, 672, -928, 1216)
KTURN = (-928, 1056, -912, 1120)
# the third version (PLAN.md, "MAP23 "Sleeping Dogs": the third version, as decided"): the row on the line y 816,
# the east leg and its turnstile; the keeper's round runs one way THEN (in at the west, out at the east)
ROW_Y = 816
WEST_HATCH = (-928, ROW_Y - 32, -880, ROW_Y + 32)                       # from the leg into pen 1 (48 deep)
OPENINGS = [(-640, ROW_Y - 32, -608, ROW_Y + 32), (-368, ROW_Y - 32, -336, ROW_Y + 32)]
KLEG_E = (-80, 672, -16, 944)
KTURN_E = (-80, 944, -16, 960)
S1_BOX, CLOSET = (-792, 528, -728, 544), (-808, 448, -712, 528)
S2_BOX, SECRET2 = (-824, 456, -808, 520), (-920, 440, -824, 536)   # the second shutter; BLUE's room behind it
BLUE_AT = (-884, 488)                                                   # BLUE leans there, facing the shutter


def kennels(c):
    run(c, KRUN, 3, KEN_RUN, 160)
    for i, (x1, x2) in enumerate(PENS):
        tags = dict(id=PEN1) if c.now and i == 0 else dict(raw=moreids(KEN_RUN)) if c.then else {}
        if c.then and i == 2:
            tags["special"] = 1024                                      # pen 3 THEN: the map's second secret
        c.room((x1, PEN_Y[0], x2, PEN_Y[1]), floor=0, ceil=128, wall=AR, ftex=FR, ctex=KA, **tags)
        mid = PMID[i]
        box = (mid - 64, PEN_Y[1], mid + 64, PEN_Y[1] + 16)
        gate(c, box, (PEN1_GATE, PEN2_GATE, PEN3_GATE)[i], 128, tags=(KEN_RUN,))
        if c.then and i > 0:
            pane(c, (mid - 32, 672, mid + 32, 688))                     # THEN pens 2 and 3: panes; NOW hatches
        else:
            hatch(c, (mid - 32, 672, mid + 32, 688))
    hatch(c, WEST_HATCH)                                                # the row: the west hatch, the openings
    for box in OPENINGS:
        hatch(c, box)
    c.room(KPASS, floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    c.room(KLEG, floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    c.room(KLEG_E, floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    turnstile(c, KTURN, True, barred=(1, TURN_W))                       # in from the leg only: x -912 barred from the run
    turnstile(c, KTURN_E, False, barred=(0, TURN_E))                    # out to the east leg only: y 944 barred from it
    if c.now:                                                           # S1 and its closet; the second shutter, the secret
        c.room(S1_BOX, floor=0, ceil=0, wall="AJSHUT", ftex=TRIMF, ctex=TRIMF, id=S1)
        for y in (528, 544):
            c.line((S1_BOX[0], y), (S1_BOX[2], y), upper="AJSHUT", dontpegtop=True)
        c.room(CLOSET, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, light=144)
        c.room(S2_BOX, floor=0, ceil=0, wall="AJSHUT", ftex=TRIMF, ctex=TRIMF, id=S2)
        for x in (-824, -808):
            c.line((x, S2_BOX[1]), (x, S2_BOX[3]), upper="AJSHUT", dontpegtop=True)
        c.room(SECRET2, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, light=160)          # BLUE's room (no secret)


t.both(kennels)
t.frame((-400, 544), (-336, 544), (0, -1), 102)
t.line((-400, 544), (-336, 544), upper=LA, dontpegtop=True)
t.lever((PMID[0] + 112, 672), (PMID[0] + 48, 672), PEN1_GATE)           # pen 1's gate, east of its hatch (dead NOW)
t.cause(PMID[0], 620, PEN1_GATE, 2, tag=GATE_TAG[PEN1_GATE], start=1)
# pens 2 and 3's gates THEN, shut at the start; each lever east of its pane goes through an AjarPenLever: "Occupied."
# while the pen's tenant lives, else it steps the gate's cause (dead plates NOW, as pen 1's)
for k, (lever, cause, tenant) in enumerate(((PEN2_LEVER, PEN2_GATE, TENANT2), (PEN3_LEVER, PEN3_GATE, TENANT3))):
    mid = PMID[k + 1]
    t.lever((mid + 112, 672), (mid + 48, 672), lever)
    t.then.thing(mid + 80, 620, PENLEVER_T, id=lever, args=(cause, tenant))
    t.cause(mid, 600, cause, 2, tag=GATE_TAG[cause], start=0)
# the tenants (specimens: their own tid, not counted as kills, bones NOW from the first tic, not restocked): asleep,
# deaf, facing east, in their pens' middles on the row's line
TENANTS = {"A": (MANCUBUS, KNIGHT), "B": (KNIGHT, MANCUBUS)}[ARRANGEMENT]
for k, (kind, tid) in enumerate(zip(TENANTS, (TENANT2, TENANT3))):
    t.then.thing(PMID[k + 1], ROW_Y, kind, angle=0, id=tid, ambush=True, skill=1)
t.now.thing(PMID[0] - 72, 670, SCALES_T, angle=270, height=40, args=(PEN1, 400, S1, 96))   # the readout, west of the hatch
t.now.thing(-760, 450, SCALES_T, angle=90, height=40, args=(PEN1, 1000, S2, 96))        # ... and in the closet: 1000
rig_gate(3, KEN_RUN, DEMON, KEN_DOGS)
for x, y in ((-600, 1088), (-480, 1136), (-360, 1040)):                 # three demons, asleep, facing the turnstile
    t.then.thing(x, y, DEMON, angle=180, id=KEN_DOGS, skill=1)

# =================================================================================================================
# 4. THE STALLS
# =================================================================================================================
SRUN = (1152, 640, 1408, 1920)                                         # (the house bigger: north to 1920, was 1536)
STALL = (1240, 304, 1320, 496)                                          # 80 wide, 192 deep
SFUNNEL = [(1152, 640), (1408, 640), (1320, 512), (1240, 512)]
SGATE = (1240, 496, 1320, 512)
SHATCH = (1248, 288, 1312, 304)
SPASS = {THEN: (1088, 160, 1536, 288), NOW: (1088, 160, 1536, 224)}
SLEG = {THEN: (1424, 288, 1536, 1536), NOW: (1424, 224, 1536, 1536)}
STURN = (1408, 1344, 1424, 1408)
SLEDGES = [(1176, 240, 1240, 496), (1320, 240, 1384, 496), (1240, 240, 1320, 304)]   # NOW: west, east, round the end


def stalls(c):
    run(c, SRUN, 4, STALL_RUN, 160)
    c.sector(SFUNNEL, floor=0, ceil=160, wall=CO, ftex=FC, ctex=KC, **(dict(raw=moreids(STALL_RUN)) if c.then else {}))
    gate(c, SGATE, STALL_GATE, 128, tags=(STALL_RUN,))
    if c.then:
        c.room(STALL, floor=0, ceil=128, wall=AR, ftex=FR, ctex=KA, raw=moreids(STALL_RUN))
        hatch(c, SHATCH)
    else:
        c.room((1240, 304, 1320, 496), floor=0, ceil=128, wall=AR, ftex=FR, ctex=KA)
        for box in SLEDGES:
            c.room(box, floor=LEDGE, ceil=128, wall=AR, ftex=FR, ctex=KA, side=TRIM)
    c.room(SPASS[c.when], floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    c.room(SLEG[c.when], floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    turnstile(c, STURN, True)


t.both(stalls)
stone(t.now, (1312, 240), (1248, 240))                                  # the hatch NOW: Doom's stone behind the ledge
t.frame((1216, 160), (1152, 160), (0, -1), 103)
t.line((1216, 160), (1152, 160), upper=LA, dontpegtop=True)
lever_then((1392, 288), (1328, 288), STALL_GATE)                        # the stall's gate, east of its hatch
t.cause(1280, 224, STALL_GATE, 2, tag=GATE_TAG[STALL_GATE], start=1)
rig_gate(4, STALL_RUN, KNIGHT, STALL_DOGS)
for x, y in ((1232, 1152), (1328, 1248)):                               # two knights, asleep, facing the turnstile
    t.then.thing(x, y, KNIGHT, angle=0, id=STALL_DOGS, skill=1)

# =================================================================================================================
# 5. THE GUARDS
# =================================================================================================================
IRUN = (0, 1280, 768, 1472)
IGATE = (768, 1312, 784, 1440)
IPEN = (784, 1280, 1024, 1472)
IHATCH = (872, 1472, 936, 1488)
IPASS = (0, 1488, 1040, 1616)
ITURN = (176, 1472, 240, 1488)


def guards(c):
    if c.then:
        c.room(IRUN, floor=0, ceil=160, wall=CO, ftex=FC, ctex=KC)
        gate(c, IGATE, ISO_GATE, 128)
        c.room(IPEN, floor=0, ceil=128, wall=AR, ftex=FR, ctex=KA)
        hatch(c, IHATCH)
        c.room(IPASS, floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
        turnstile(c, ITURN, False)
    else:
        c.room((0, 1280, 256, 1472), floor=0, ceil=160, wall=CO, ftex=FC, ctex=KC)       # the antechamber
        c.room((256, 1344, 272, 1408), floor=0, ceil=128, wall=TRIM, ftex=TRIMF, ctex=TRIMF)
        c.room((272, 1280, 1024, 1472), floor=0, ceil=160, wall=CO, ftex=FC, ctex=KC, light=104)   # the guard room


t.both(guards)
t.frame((0, 1408), (0, 1344), (-1, 0), 104)
t.line((0, 1408), (0, 1344), upper=CO, dontpegtop=True)
lever_then((952, 1488), (1016, 1488), ISO_GATE)                         # the pen's gate, east of its hatch
t.cause(904, 1552, ISO_GATE, 2, tag=GATE_TAG[ISO_GATE], start=1)
for x, y, kind in ((600, 1328, BARON), (600, 1424, BARON), (760, 1376, VILE)):     # NOW, facing the doorway
    t.now.thing(x, y, kind, angle=180, id=GUARDS, ambush=True, skill=1)
ajarmap.door(m, RED, 984, 1376, angle=180)                              # RED, on the guard room's far side
ajarmap.door(m, BLUE, *BLUE_AT, angle=0)                                # BLUE, in the room behind the second shutter

# =================================================================================================================
# 6. THE BIG RUN, THE CRUSH, ITS PASSAGE
# =================================================================================================================
BRUN = (656, -896, 912, 560)
BFUNNEL = [(656, -896), (912, -896), (848, -1024), (720, -1024)]
BGATE = (720, -1040, 848, -1024)
CRUSH_BOX = (720, -1296, 848, -1040)                                    # 128 wide, 256 deep
CGLASS = (720, -1312, 848, -1296)                                       # THEN: the crush's end wall, glass (sill 24, to 120)
CLEDGES = [(656, -1344, 720, -1040), (848, -1344, 912, -1040), (720, -1344, 848, -1296)]
BPASS = {THEN: (560, -1456, 1072, -1312), NOW: (560, -1456, 1072, -1360)}
BONES_LIT = (720, 32, 848, 160)                                         # NOW: a hole in the roof over the big one's bones
DOOR_LIT = (848, -1168, 912, -1040)                                     # NOW: the east ledge before the brass door, lit
BIG_AT = (784, 96)                                                      # the big one THEN; its bones NOW
BRASS_Y = (-1136, -1072)


def big(c):
    run(c, BRUN, 5, BIG_RUN, 192, [(BONES_LIT, dict(light=200, ctex="F_SKY1"))] if c.now else ())
    c.sector(BFUNNEL, floor=0, ceil=192, wall=CO, ftex=FC, ctex=KC, **(dict(raw=moreids(BIG_RUN)) if c.then else {}))
    gate(c, BGATE, CRUSH_GATE, 160, tags=(BIG_RUN,))
    if c.then:
        c.room(CRUSH_BOX, floor=0, ceil=160, wall=AR, ftex=FR, ctex=KA, id=CRUSH, raw=moreids(BIG_RUN))
        # the glass that shows one way: the player sees the whole crush and its gate from the passage; nothing
        # passes, no shot, and the big one never sees him (blocksight); sound passes
        c.room(CGLASS, floor=24, ceil=120, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
        for y in (CGLASS[1], CGLASS[3]):
            c.line((CGLASS[0], y), (CGLASS[2], y), **CRUSH_GLASS)
        # the press: the crush's roof comes down (AjarCrushPress); its face over the glass and the gate, seen as it does
        c.line((CGLASS[0], CGLASS[3]), (CGLASS[2], CGLASS[3]), upper=PRESS_FACE)
        c.room(BPASS[THEN], floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    else:
        c.room(CRUSH_BOX, floor=0, ceil=160, wall=AR, ftex=FR, ctex=KA)
        for box in CLEDGES:
            lit = [(DOOR_LIT, dict(light=208))] if box[0] == 848 else []
            fit(c, box, lit, floor=LEDGE, ceil=160, wall=AR, ftex=FR, ctex=KA, side=TRIM, light=c.light)
        c.room(BPASS[NOW], floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)


t.both(big)
stone(t.now, (816, -1344), (752, -1344))                                # the hatch NOW: Doom's stone behind the ledge
t.clock_frame((560, -1376), (560, -1440), (-1, 0), 105, when=(NOW, THEN))
t.line((560, -1376), (560, -1440), upper=LA, dontpegtop=True)
t.far((928, -1456), (864, -1456), (0, -1), RED)
t.line((928, -1456), (864, -1456), upper=LA, dontpegtop=True)
lever_then((848, -1312), (912, -1312), CRUSH_GATE)                      # the crush's gate, beside its glass
# the press (PLAN.md, "MAP23: the way out built, BLUE, the press"): its lever THEN beside the gate's (east of the
# gate's plate), the crush's roof its press (AjarCrushPress, map23.zs); NOW both levers dead where they were
PRESS_LEVER = ((1000, -1312), (1064, -1312))
lever_then(*PRESS_LEVER, PRESS)
t.then.thing(784, -1168, PRESS_T, id=PRESS, args=(CRUSH,))
for a, b in (((848, -1360), (912, -1360)), ((1000, -1360), (1064, -1360))):
    t.now.cut(a, b)
    t.now.line(a, b, mid=ajarthen.LEVER[NOW], exact=True, dontpegbottom=True)
t.cause(1000, -1400, CRUSH_GATE, 2, tag=GATE_TAG[CRUSH_GATE], start=1)
rig_gate(5, BIG_RUN, CYBER, BIG_ONE, CRUSH)
t.then.thing(*BIG_AT, CYBER, angle=270, id=BIG_ONE, ambush=True, skill=1)    # deaf: it wakes by scent (the passage)
# NOW: the brass door in the crush's east wall, on the ledge (keys 1 and 2, from either side), a passage east, and
# the night room north of it: ajarmap.way_home with BLUE (PLAN.md, "MAP23: the way out built, BLUE, the press").
# BLUE's far side in its west end, the brass frame HOME23 (plain brass since 2026-12-10: any door hangs there, only BLUE
# makes the way out; PLAN.md "The way out's brass frame takes any door") in its east end; the way in by a neck in
# its south wall. THEN on the same spot the night room's place, sealed: BLUE's far side THEN (a colour door joins
# places, never times), nothing else.
NIGHT = (1008, -1056)                                                   # the night room's south-west corner
NIGHT_PASS = (928, BRASS_Y[0], 1200, BRASS_Y[1])                        # from the brass door east
NIGHT_NECK = (1136, BRASS_Y[1], 1200, NIGHT[1])                         # into the room's south wall
first = len(m.sectors)
ajarmap.roomdoor(m, (912, BRASS_Y[0]), (912, BRASS_Y[1]), (1, 0), LEDGE, keys="12", line_id=BRASS_LINE)
m.sectors[first]["id"] = BRASS_TAG
for box in (NIGHT_PASS, NIGHT_NECK):
    m.sector(rect(*box), floor=LEDGE, ceil=LEDGE + 112, light=150, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
ajarmap.way_home(m, *NIGHT, BLUE, floor=LEDGE, frame=HOME23)              # (any door hangs there: puzzle23.PUZZLE23)
t.used(far_id(BLUE), "far side 2 (the night room)")
t.used(HOME23, "the brass frame")
NIGHT_BOX = (NIGHT[0], NIGHT[1], NIGHT[0] + 320, NIGHT[1] + 256)
t.then.room(NIGHT_BOX, floor=LEDGE, ceil=LEDGE + 128, wall=LA, ftex=FA, ctex=KA, light=168)     # a keepers' store, sealed
t.used(far_id(BLUE) + ajarthen.THEN_ID, "far side 2 THEN (the night room's place)")
ajarmap.recess(m, t.then.P((NIGHT[0], NIGHT[1] + 96)), t.then.P((NIGHT[0], NIGHT[1] + 160)), (-1, 0), LEDGE,
               far_id(BLUE) + ajarthen.THEN_ID, far_id(BLUE), far_colour=BLUE)

# =================================================================================================================
# 7. THE HOUSE BIGGER (PLAN.md, "MAP23: the house bigger, the same puzzle: as designed (2026-12-05)")
# =================================================================================================================
# NOW only, on the ground, joined on foot to the hall, no frame in it and no way into a place that bones, the scales
# or a door open: the solver's graph gains nothing (tools/puzzle23.py is not touched). The round: the hall, the north
# passage, the lecture room, the surgery, the bone room, the gallery, the kennels' run, the hall. THEN only the
# gallery's windows and doorway show in the kennels' run's north wall, shuttered; nothing else THEN looks at them.
NPASS = (1040, 1216, 1136, 1504)                                        # from the hall's north-east corner
LECTURE = (560, 1504, 1136, 1888)
AISLE_X = 656                                                           # the lecture room's west aisle (floor 0) ends
TIERS = [(1632, 1696, 16), (1696, 1760, 32), (1760, 1824, 48), (1824, 1888, 64)]     # rising north, walked up
BOARD = ((704, 1504), (960, 1504))                                      # the board on the south wall, behind the lectern
DAIS = (768, 1504, 896, 1584)                                           # under the board, 8 high: where the lecturer stands
LECTERN = (816, 1560, 848, 1584)                                        # a stand on the dais' front edge, its top at 52
# (the dais 80 deep, not 64: behind a stand 24 deep the lecturer needs 48, as everybody)
SURGERY = (16, 1504, 496, 1888)
SURG_DOOR = (496, 1632, 560, 1728)                                      # into the lecture room's aisle, 96 wide
TABLE = (192, 1744, 320, 1792)                                          # a block 32 high
CABINETS = [(16, 1856, 144, 1888), (368, 1856, 496, 1888), (176, 1504, 304, 1536)]   # 96 high, against the walls
FRONTS += [((16, 1856), (144, 1856), (0, 1), "cabinet", {}), ((368, 1856), (496, 1856), (0, 1), "cabinet", {}),
           ((176, 1536), (304, 1536), (0, -1), "cabinet", {})]
CUPBOARD = (256, 1888, 320, 1904)                                       # the drug cupboard's panel (USE): the secret
CUPBOARD_IN = (224, 1904, 352, 1984)
BCORR = (-400, 1632, 16, 1728)                                          # the surgery's west door to the bone room
BONES = (-1040, 1504, -400, 1952)
# the exhibits' plinths, 48 square and 8 high, beside or between the cases (none in front of a picture): between the
# west cases, west of the south ones, south of the east one by the corridor's door, one in the room
PLINTHS = [(-1040, 1704, -992, 1752), (-776, 1504, -728, 1552), (-448, 1736, -400, 1784), (-680, 1704, -632, 1752)]
CASES = [((-1056, 1568, -1040, 1696), (-1, 0), "bones", dict(beast="demon", label=("DAEMON ROSEUS", "NO 14"))),
         ((-1056, 1760, -1040, 1888), (-1, 0), "skulls", dict(label=("CRANIA", "VARIA"))),
         ((-400, 1792, -384, 1920), (1, 0), "bones", dict(beast="knight", label=("EQUES INFERNI", "NO 3"))),
         ((-704, 1488, -576, 1504), (0, -1), "skulls", dict(label=("CRANIA", "MINORA"), small=True)),
         ((-544, 1488, -416, 1504), (0, -1), "bones", dict(beast="imp", label=("DIABOLUS VULGARIS", "NO 31"))),
         ((-1008, 1952, -880, 1968), (0, 1), "bones", dict(beast="hound", label=("DAEMON ROSEUS", "JUV"))),
         ((-848, 1952, -592, 1968), (0, 1), "bigbones", dict(label=("BARO INFERNI", "NO 1")))]
CASE_Z = (32, 128)                                                      # a case's sill and head; the largest 24..160
BIG_CASE_Z = (24, 160)
BPANEL = (-576, 1952, -512, 1968)                                       # beside the largest case: a panel (USE)
BSTUB = (-576, 1968, -512, 1984)
BSECRET = (-880, 1984, -480, 2112)                                      # behind the largest case: the secret
GCORR = (-912, 1360, -784, 1504)                                        # from the bone room to the gallery
GALLERY = (-912, 1232, -144, 1360)
WINDOWS = [(-848, -720), (-656, -528), (-464, -336)]                    # in the run's north wall, y 1216..1232
# sill and head. The design's sill was 40: a shot from the floor (the player's and a sergeant's at 36, an imp's
# fireball at 32) would hit it. So 24, under them, and both lines blocking: shots and sight pass, nobody walks or
# flies through
WIN_Z = (24, 120)
GDOOR = (-272, -176)                                                    # the gallery's doorway into the run


def house(c):
    """The new places NOW; THEN the gallery's windows and doorway in the kennels' run's north wall, shuttered."""
    if c.then:
        for x1, x2 in WINDOWS + [GDOOR]:
            low, high = WIN_Z if (x1, x2) != GDOOR else (0, 128)
            first = len(m.sectors)
            c.room((x1, 1216, x2, 1232), floor=low, ceil=high, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
            dressing(first, group="pens", wall="GR", side="RW", ftex="GT", ctex="GT", way=True, shutter=True)
            c.cut((x1, 1232), (x2, 1232))
            c.line((x1, 1232), (x2, 1232), mid="AJSHUT", exact=True)
        return
    room = dict(floor=0, wall=LB, ftex=FL, ctex=KL)
    hall_look = dict(group="hall", wall="HW", ftex="HF", ctex="HC")
    first = len(m.sectors)
    c.room(NPASS, ceil=160, light=128, **room)
    dressing(first, **hall_look, way=True)                              # (a way: the rooms' own walls over its mouths)
    # the lecture room: the front and the west aisle at 0, the tiers rising north in steps of 16; the lectern
    first = len(m.sectors)
    feats = [((AISLE_X, y1, LECTURE[2], y2), dict(floor=z, side=AR, d_tier=1)) for y1, y2, z in TIERS]
    feats.append((DAIS, dict(floor=8, side=AR, d_tier=5)))
    feats.append((LECTERN, dict(floor=52, side=AR, d_tier=2)))
    fit(c, LECTURE, feats, ceil=224, light=136, **room)
    for i in range(first, len(m.sectors)):
        k = m.sectors[i].get("d_tier")
        DRESS[i] = dict(hall_look, side="PW", ftex="GT") if k == 1 else \
            dict(hall_look, side="FU", kind="lectern", ftex="FT") if k == 2 else \
            dict(hall_look, side="FU", kind="plinth", ftex="HF") if k == 5 else hall_look
    # the surgery (the pens' look): the table, the cabinets; the drug cupboard behind a panel in the north wall
    first = len(m.sectors)
    feats = [(TABLE, dict(floor=32, side=AR, d_tier=3))] + [(b, dict(floor=96, side=AR, d_tier=4)) for b in CABINETS]
    fit(c, SURGERY, feats, ceil=160, light=144, floor=0, wall=AR, ftex=FR, ctex=KA)
    for i in range(first, len(m.sectors)):
        k = m.sectors[i].get("d_tier")
        DRESS[i] = dict(group="pens", wall="PW", ftex="RF", ctex="PC")
        if k == 3:                                                      # the table: an enamelled base, a steel top
            DRESS[i].update(side="FU", kind="steel", ftex="ST")
        elif k == 4:                                                    # the cabinets: wood, doors drawn on their fronts
            DRESS[i].update(side="FU", kind="cabinet", ftex="FT")
    first = len(m.sectors)
    c.room(SURG_DOOR, floor=0, ceil=128, wall=AR, ftex=FR, ctex=KA, light=128)
    dressing(first, group="pens", wall="GR", ftex="GT", ctex="GT", way=True)
    S_CUP = c.room(CUPBOARD, floor=0, ceil=0, wall=AR, ftex=FR, ctex=KA, light=128)
    DRESS[S_CUP] = dict(group="pens", wall="PW", ftex="GT", ctex="GT", panel=True)
    c.line((CUPBOARD[0], CUPBOARD[1]), (CUPBOARD[2], CUPBOARD[1]), special=11, args=(0, 32), playeruse=True,
           back=S_CUP)
    first = len(m.sectors)
    c.room(CUPBOARD_IN, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, light=144, special=1024)
    dressing(first, group="passages", wall="KW", ftex="KF", ctex="KK")
    # the corridor west; the bone room and its cases (niches 16 deep behind a pane, a drawn picture each)
    first = len(m.sectors)
    c.room(BCORR, ceil=128, light=120, **room)
    dressing(first, **hall_look, way=True)
    first = len(m.sectors)
    fit(c, BONES, [(p, dict(floor=8, d_plinth=1)) for p in PLINTHS], ceil=192, light=144, **room)
    for i in range(first, len(m.sectors)):                              # the plinths: the cases' trim
        DRESS[i] = dict(hall_look, side="SL", ftex="SF") if m.sectors[i].get("d_plinth") else hall_look
    for box, out, kind, spec in CASES:
        lo, hi = BIG_CASE_Z if kind == "bigbones" else CASE_Z
        first = len(m.sectors)
        c.room(box, floor=lo, ceil=hi, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=200)     # lit: the room's point
        dressing(first, group="hall", wall="SL", ftex="SF", ctex="SF", way=True)
        x1, y1, x2, y2 = box
        front = {(-1, 0): ((x2, y1), (x2, y2)), (1, 0): ((x1, y1), (x1, y2)), (0, -1): ((x1, y2), (x2, y2)),
                 (0, 1): ((x1, y1), (x2, y1))}[out]
        c.line(*front, mid="AJGLAS", blocking=True, blockhitscan=True, blockprojectiles=True)
    S_PANEL = c.room(BPANEL, floor=0, ceil=0, wall=LB, ftex=FL, ctex=KL, light=128)
    DRESS[S_PANEL] = dict(hall_look, ftex="GT", ctex="GT", panel=True)
    c.line((BPANEL[0], BPANEL[1]), (BPANEL[2], BPANEL[1]), special=11, args=(0, 32), playeruse=True, back=S_PANEL)
    first = len(m.sectors)
    c.room(BSTUB, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, light=112)
    dressing(first, group="passages", wall="KW", ftex="KF", ctex="KK", way=True)
    first = len(m.sectors)
    c.room(BSECRET, floor=0, ceil=112, wall=LA, ftex=FA, ctex=KA, light=136, special=1024)
    dressing(first, group="passages", wall="KW", ftex="KF", ctex="KK")
    # the corridor to the gallery; the gallery; its windows and doorway in the run's north wall
    first = len(m.sectors)
    c.room(GCORR, ceil=128, light=120, **room)
    dressing(first, **hall_look, way=True)
    first = len(m.sectors)
    c.room(GALLERY, ceil=160, light=128, **room)
    dressing(first, **hall_look)
    for x1, x2 in WINDOWS:
        first = len(m.sectors)
        c.room((x1, 1216, x2, 1232), floor=WIN_Z[0], ceil=WIN_Z[1], wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=128)
        dressing(first, group="pens", wall="GR", side="RW", ftex="GT", ctex="GT", way=True)
        for y in (1216, 1232):
            c.line((x1, y), (x2, y), blocking=True)                     # nobody passes, flying or not; shots do
    first = len(m.sectors)
    c.room((GDOOR[0], 1216, GDOOR[1], 1232), floor=0, ceil=128, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=128)
    dressing(first, group="pens", wall="GR", ftex="GT", ctex="GT", way=True)


t.both(house)

# =================================================================================================================
# 8. THE KEEPERS' SPECIMEN ROOM (PLAN.md, "MAP23: the keepers' specimen room")
# =================================================================================================================
# At the west end of the kennels' passage, in the wall x -1040, straight ahead of who walks down it. THEN a door that
# opens by USE under the section's plate, a short corridor west and the room: no animal of the house passes the doorway
# (its line and the door's bar monsters, who cannot open it either). In the classic package the room is MAP27's study,
# cut from it (map_parts.level23); here, in the plain package, a stand-in of the house's own look and measure
# (spec23.ROOM), the last sector of the map, its furniture (spec23.furnish) the last things, so that level23 takes both
# off again. NOW nothing is behind the door: its leaf shut for good, whole, the notice on it, a gap 2 high at its foot
# with the light behind it (AJSPLT) and its pool on the passage's floor (Doom's point light).
import spec23
SPEC_Y = (576, 640)                                                     # the door
SPEC_X = (-1040, -1048, -1064, spec23.MOUTH[0][0] + spec23.AT[0])       # the wall, the leaf's face, its back, the mouth
SPEC_MOUTH = tuple(y + spec23.AT[1] for _, y in spec23.MOUTH)           # the corridor's width: the study's mouth's
SPEC_DOOR, SPEC_WAY = 2398, 2399                                        # THEN: the leaf's line, the doorway's (the tests)
SPEC_GAP = 2
SPEC_WING = {}


def specimens(c):
    (y1, y2), (wall, face, back, mouth) = SPEC_Y, SPEC_X
    first = len(m.sectors)
    c.room((face, y1, wall, y2), floor=0, ceil=96, wall=TRIM, ftex=TRIMF, ctex=TRIMF, light=c.light)
    dressing(first, group="pens", wall="GR", ftex="GT", ctex="GT", way=True)
    if c.now:
        c.room((face - 8, y1, face, y2), floor=0, ceil=SPEC_GAP, wall="AJSPLT", ftex="AJSPLT", ctex="AJSPLT", light=255)
        c.line((face, y1), (face, y2), upper="AJSPDN", exact=True, dontpegtop=True, blocking=True)
        return
    SPEC_WING["first"] = first
    c.line((wall, y1), (wall, y2), id=SPEC_WAY, blockmonsters=True)
    ajarmap.roomdoor(m, c.P((face, y1)), c.P((face, y2)), (-1, 0), 0, skin="AJSPDT", line_id=SPEC_DOOR)
    for x in (face, back):
        c.line((x, y1), (x, y2), monsteruse=False, blockmonsters=True)
    first = len(m.sectors)
    c.room((mouth, SPEC_MOUTH[0], back, SPEC_MOUTH[1]), floor=0, ceil=128, wall=LA, ftex=FA, ctex=KA)
    dressing(first, group="passages", wall="KW", ftex="KF", ctex="KK", way=True)


t.both(specimens)
SPEC_WING["room"] = len(m.sectors)                                      # the stand-in: the last sector
SPEC_ROOM = tuple(v + spec23.AT[k % 2] for k, v in enumerate(spec23.ROOM))
t.then.room(SPEC_ROOM, floor=0, ceil=160, wall=LB, ftex=FL, ctex=KL)
dressing(SPEC_WING["room"], group="hall", wall="HW", ftex="HF", ctex="HC")

# =================================================================================================================
# COMPANY, SUPPLIES, THE BUDGET (NOW's tenants; the specimens apart)
# =================================================================================================================
PART_OF = []            # (thing index, part) for every monster and pick-up: the budget by part
TAKEN = []
AVOID = [START, (512, 540), (320, 540), (112, 224), (-368, 512), (1184, 128), (-32, 1376), (528, -1408),
         (896, -1488), BIG_AT, (1280, 272), (984, 1376), (920, -1104)]


def halton(i, b):
    f, r = 1, 0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


def spot(box, r=20):
    """A free place for a thing of radius r in `box` (NOW; a Halton sequence: the same every build)."""
    x1, y1, x2, y2 = box
    for k in range(1, 4000):
        x = round((x1 + r + 8 + halton(k, 2) * (x2 - x1 - 2 * r - 16)) / 8) * 8
        y = round((y1 + r + 8 + halton(k, 3) * (y2 - y1 - 2 * r - 16)) / 8) * 8
        if any(max(abs(x - tx), abs(y - ty)) < r + tr + 12 for tx, ty, tr in TAKEN):
            continue
        if any(math.hypot(x - ax, y - ay) < 72 + r for ax, ay in AVOID):
            continue
        if any(b[0] - r - 8 < x < b[2] + r + 8 and b[1] - r - 8 < y < b[3] + r + 8 for b in RIG_BOX.values()):
            continue
        if any(math.hypot(x - th["x"], y - th["y"]) < r + 28 for th in m.things):
            continue
        TAKEN.append((x, y, r))
        return x, y
    raise ValueError(f"no room in {box}")


R = {CACO: 31, MANCUBUS: 48, BARON: 24, KNIGHT: 24, DEMON: 30, SPECTRE: 30, REVENANT: 20}


def mark(part, first):
    PART_OF.extend((i, part) for i in range(first, len(m.things)))


def put(part, box, kind, k, angle=0, **more):
    first = len(m.things)
    for _ in range(k):
        m.thing(*spot(box, R.get(kind, 20)), kind, angle=angle, **more)
    mark(part, first)


def ambush(part, box, cause, kind, k, *, angle=0, after=0, near=0, arg=None):
    first = len(m.things)
    spots = [spot(box, R.get(kind, 20)) for _ in range(k)]
    if arg is None:
        ajarmap.ambush(m, cause, kind, *spots, angle=angle, after=after, near=near)
    else:
        ajarthen.ambush(m, cause, arg, kind, *spots, angle=angle, after=after, near=near)
    mark(part, first)


def items(part, *spec):
    first = len(m.things)
    for x, y, kind in spec:
        m.thing(x, y, kind)
    mark(part, first)


DEAF = dict(ambush=True)
# --- the yard: a few zombies by the gateway; the shotgun
items("yard", (448, -64, 2001), (480, -160, 2008), (560, -200, 2008), (240, -200, 2049), (400, 420, 2011))
put("yard", (360, 160, 620, 480), ZOMBIE, 5, 180)
# --- the hall: the first fight; the chaingun
items("hall", (384, 640, 2002), (420, 660, 2048), (64, 1160, 2049), (704, 1160, 2049), (64, 640, 2048),
      (704, 640, 2012), (384, 1160, 2046), (600, 900, 2049), (160, 900, 2048), (384, 1100, 2012))
put("hall", (32, 720, 736, 1184), IMP, 8, 270)
put("hall", (32, 720, 736, 1184), SERGEANT, 5, 270)
put("hall", (32, 720, 736, 1184), ZOMBIE, 4, 270)
put("hall", (32, 720, 736, 1184), CHAINGUNNER, 3, 270)
# --- the kennels NOW: demons and spectres in the run, imps in the passage; S1's closet: key 1 and the super
# shotgun; behind the second shutter BLUE's room (the plasma rifle, a cell pack, the blue armour that was the
# yard's secret's; its megasphere went to that secret)
items("kennels", (-760, 480, ajarmap.KEY_T["1"]), (-736, 500, 82), (-780, 500, 2049), (-848, 456, 2004), (-848, 512, 2019),
      (-900, 456, 17), (-600, 620, 2049), (-200, 620, 2049), (-860, 1180, 2048), (-100, 1136, 2012), (-984, 1000, 2049),
      (-40, 1000, 2046), (-500, 1180, 2008))
put("kennels", (-880, 980, -48, 1200), DEMON, 5, 0)
put("kennels", (-880, 980, -48, 1200), SPECTRE, 4, 0)
put("kennels", (-1020, 560, -40, 656), IMP, 5, 0)
ambush("kennels", (-1020, 560, -40, 656), 1, IMP, 4, angle=270, after=1)
ambush("kennels", (-880, 980, -48, 1200), 1, SERGEANT, 2, angle=270, after=1)
ambush("kennels", (-880, 980, -48, 1200), 1, KNIGHT, 1, angle=270, after=2)
# --- the stalls NOW: imps, revenants, a knight; the rocket launcher; on the ledge key 2, a soul sphere and rockets
items("stalls", (1280, 272, ajarmap.KEY_T["2"]), (1352, 272, 2013), (1280, 900, 2003), (1250, 920, 2046),
      (1320, 920, 2046), (1180, 1568, 2049), (1380, 1500, 2048), (1480, 600, 2046), (1480, 1200, 2049),
      (1180, 700, 2012), (1380, 700, 2010), (1380, 760, 2010), (1112, 192, 2046), (1500, 192, 2049),
      (1208, 272, 2046), (1380, 1100, 2046), (1180, 1100, 2049), (1280, 1300, 2049), (1280, 1100, 2012))
put("stalls", (1168, 700, 1392, 1520), IMP, 7, 270)
put("stalls", (1168, 700, 1392, 1520), REVENANT, 4, 270)
put("stalls", (1168, 1200, 1392, 1520), KNIGHT, 1, 270)
put("stalls", (1440, 300, 1520, 1500), CHAINGUNNER, 1, 270)
ambush("stalls", (1168, 700, 1392, 1520), 2, IMP, 3, angle=270, after=1)
ambush("stalls", (1168, 700, 1392, 1520), 2, REVENANT, 2, angle=270, after=2)
ambush("stalls", (1440, 300, 1520, 1500), 2, CHAINGUNNER, 2, angle=180, after=1)
# ... and the rest of it (Vadim, 2026-11-28: "when I take key 2, ambush could be bigger": from the ledge the seven
# above all came far up the run and fell in the stall's mouth). An imp at the far end of either side ledge at once,
# level with the player; more imps in the run; cacodemons in the funnel, that come over the ledge; two knights last, down the
# stall. In this order for the thinning (ajarmap.ambush: 1, 3, 1, 2 and again): the four imps on every
# difficulty, the cacodemons from 2, the knights on 3. Eight, so the ambushers after them are thinned as before.
_first = len(m.things)
ajarmap.ambush(m, 2, IMP, (1208, 456), angle=270)
mark("stalls", _first)
ambush("stalls", (1168, 700, 1392, 1100), 2, KNIGHT, 1, angle=270, after=3)
_first = len(m.things)
ajarmap.ambush(m, 2, IMP, (1352, 456), angle=270)
mark("stalls", _first)
_first = len(m.things)
ajarmap.ambush(m, 2, CACO, (1232, 608), angle=270, after=2)             # in the funnel (the run has no room for it)
mark("stalls", _first)
ambush("stalls", (1168, 700, 1392, 1520), 2, IMP, 1, angle=270, after=1)
ambush("stalls", (1168, 700, 1392, 1100), 2, KNIGHT, 1, angle=270, after=3)
ambush("stalls", (1168, 700, 1392, 1520), 2, IMP, 1, angle=270, after=1)
_first = len(m.things)
ajarmap.ambush(m, 2, CACO, (1328, 608), angle=270, after=2)
mark("stalls", _first)
# --- the guards' wing NOW: when RED is taken, in the antechamber and the hall
items("guards", (128, 1440, 2049), (64, 1300, 17), (200, 1300, 2012), (640, 1176, 2046))
ambush("guards", (16, 1296, 240, 1456), 10 + RED, IMP, 4, angle=0, after=1)
ambush("guards", (32, 720, 736, 1184), 10 + RED, DEMON, 2, angle=90, after=1)
ambush("guards", (32, 720, 736, 1184), 10 + RED, CACO, 2, angle=90, after=3)
# --- the big run NOW: cacodemons, lost souls, a mancubus at the crush; the last fight when the brass door opens
items("big run", (700, 464, 2049), (870, 464, 17), (700, -800, 2046), (870, -800, 2012), (680, 300, 2047),
      (880, 300, 2047), (680, -400, 2049), (880, -400, 17), (784, -600, 2046), (680, -1200, 2012),
      (880, -1250, 17))
_first = len(m.things)
m.thing(784, -848, MANCUBUS, angle=90, **DEAF)                          # at the crush
TAKEN.append((784, -848, 48))
mark("big run", _first)
put("big run", (672, -880, 896, 540), CACO, 5, 90, **DEAF)
put("big run", (672, -880, 896, 540), SOUL, 7, 90, **DEAF)
ambush("big run", (672, -880, 896, -300), 62, KNIGHT, 2, angle=270, after=1, arg=BRASS_TAG)
ambush("big run", (672, -880, 896, -300), 62, IMP, 3, angle=270, after=1, arg=BRASS_TAG)
ambush("big run", (672, -880, 896, 200), 62, CACO, 2, angle=270, after=2, arg=BRASS_TAG)
ambush("big run", (672, -880, 896, -300), 62, REVENANT, 1, angle=270, after=3, arg=BRASS_TAG)
items("secrets", (-64, 224, 83), (-96, 200, 2049))                      # THEN behind the shelter (THEN's coordinates below)
for i, _ in PART_OF[-2:]:
    m.things[i]["y"] += OFF[1]
# the third version: the pens' prizes THEN, in their north halves, in sight from the passage through the panes (off the
# tenant's line): pen 2 two cell packs and two medikits; pen 3 (a secret) the BFG9000 and a cell pack
items("pens THEN", (PMID[1] - 96, 904, 17), (PMID[1] - 64, 904, 2012), (PMID[1] + 64, 904, 2012),
      (PMID[1] + 96, 904, 17), (PMID[2] - 72, 904, 2006), (PMID[2] + 72, 904, 17))
for i, _ in PART_OF[-6:]:
    m.things[i]["y"] += OFF[1]

# --- the house bigger (PLAN.md, "MAP23: the house bigger, the same puzzle: as designed"): NOW only, after every
# old thing, so that `spot` gives every old thing its old place and the thinning by skill is as it was. About fifty
# more on skill 3; each new part paid at 1.6 to 2.0 times its own monsters' hit points, in shells, bullets, health
# and armour only (the bone room's backpack, its prize, brings its own rocket and cells: budget.reckon counts them)
BONE_REVS, PRIZE = 2319, 2320               # the revenants among the cases (dormant until the prize is taken); the prize
for box in PIERS + [COUNTER, RETURN, DAIS, TABLE] + CABINETS + PLINTHS:  # furniture, piers, plinths: no thing in them
    x1, y1, x2, y2 = box
    half = min(x2 - x1, y2 - y1) // 2
    for cx in range(x1 + half, x2 - half + 1, max(1, half)):
        for cy in range(y1 + half, y2 - half + 1, max(1, half)):
            TAKEN.append((cx, cy, half))
# the hall's east half: more of the hall's kind
put("hall east", (800, 608, 1120, 1200), IMP, 4, 180)
put("hall east", (800, 608, 1120, 1200), ZOMBIE, 2, 180)
put("hall east", (800, 608, 1120, 1200), SERGEANT, 1, 180)
put("hall east", (800, 608, 1120, 1200), CHAINGUNNER, 1, 180)
items("hall east", (1104, 640, 2007), (1104, 1184, 2007), (976, 824, 2011))
# the north passage
put("north passage", (1048, 1232, 1128, 1496), IMP, 3, 270)
put("north passage", (1048, 1232, 1128, 1496), ZOMBIE, 1, 270)
items("north passage", (1112, 1256, 2008))
# the lecture room: imps on the tiers, two cacodemons
put("lecture room", (AISLE_X + 8, 1640, 1128, 1880), IMP, 12, 270)
put("lecture room", (600, 1540, 1100, 1860), CACO, 2, 270)
items("lecture room", (600, 1540, 2049), (1100, 1560, 2048), (600, 1860, 2008), (1100, 1864, 2012),
      (700, 1560, 2007), (1000, 1540, 2008))
# the surgery: demons and spectres, a hell knight, an imp
put("surgery", (40, 1560, 480, 1840), DEMON, 3, 0)
put("surgery", (40, 1560, 480, 1840), SPECTRE, 2, 0)
put("surgery", (40, 1560, 480, 1840), KNIGHT, 1, 0)
put("surgery", (40, 1560, 480, 1840), IMP, 1, 0)
items("surgery", (464, 1580, 2049), (48, 1580, 2008), (48, 1820, 2008), (256, 1720, 2012), (470, 1820, 2007),
      (40, 1700, 2007))
# the drug cupboard (a secret): a berserk pack and medikits
items("secrets", (288, 1944, 2023), (248, 1960, 2012), (328, 1960, 2012))
# the corridor to the bone room: imps; the bone room: the revenants among the cases, dormant (exhibits) until the
# prize (a backpack, before the largest case) is taken: AjarSleepingDogs.Exhibits (map23.zs) wakes them
put("bone room", (-392, 1640, 8, 1720), IMP, 3, 180)
_first = len(m.things)
for (x1, y1, x2, y2), a in zip(PLINTHS, (0, 90, 180, 0)):              # each on its plinth's middle
    m.thing((x1 + x2) // 2, (y1 + y2) // 2, REVENANT, angle=a, id=BONE_REVS, dormant=True)
mark("bone room", _first)
_first = len(m.things)
m.thing(-720, 1904, 8, id=PRIZE)                                        # the prize, before the largest case
mark("bone room", _first)
items("bone room", (-1016, 1528, 2008), (-424, 1528, 2008), (-1016, 1928, 2012), (-424, 1928, 2048),
      (-1016, 1640, 2008))
# behind the largest case (a secret): green armour and shells
items("secrets", (-680, 2048, 2018), (-760, 2048, 2049))
# the corridor to the gallery; the gallery: imps and sergeants that fire through the windows into the run
put("gallery", (-904, 1376, -792, 1496), ZOMBIE, 1, 270)
put("gallery", (-904, 1240, -152, 1352), ZOMBIE, 1, 270)
put("gallery", (-904, 1240, -152, 1352), IMP, 6, 270)
put("gallery", (-904, 1240, -152, 1352), SERGEANT, 2, 270)
items("gallery", (-168, 1336, 2007), (-888, 1336, 2011))
# --- for a pistol start (PLAN.md, "MAP23: the plasma rifle in the hall, as built"): his first shot in the hall wakes all
# the house NOW, and until the stalls' launcher he had two guns for it. NOW, on every skill, a plasma rifle and a cell
# pack inside the front door, straight before who opens it: seen from the yard through the open door, reached before the
# hall's first fight, 64 clear of the door's mouth. After every other company and pick-up, so that nothing placed before moves
items("hall", (320, 656, 2004), (272, 656, 17))
NEW_PARTS = ("hall east", "north passage", "lecture room", "surgery", "bone room", "gallery")

SKILLS = m._skills()
SPECIMENS = {KEN_DOGS, STALL_DOGS, BIG_ONE, GUARDS, TENANT2, TENANT3}
BUDGET = {}
for part in dict.fromkeys(p for _, p in PART_OF):
    idx = [i for i, p in PART_OF if p == part]
    for level in (3, 1):
        BUDGET[(part, level)] = budget.reckon([m.things[i] for i in idx], [SKILLS[i] for i in idx], level)
ALL = [i for i, _ in PART_OF]
for level in (3, 1):
    BUDGET[("the level", level)] = budget.reckon([m.things[i] for i in ALL], [SKILLS[i] for i in ALL], level)
SPEC = [i for i, th in enumerate(m.things) if th.get("id") in SPECIMENS]
BUDGET[("specimens (not paid for)", 3)] = budget.reckon([m.things[i] for i in SPEC], [SKILLS[i] for i in SPEC], 3)
for part in ("yard", "hall", "kennels", "stalls", "guards", "big run", "the level"):
    r = BUDGET[(part, 3)]
    assert r["dmg"] >= 1.6 * r["hp"], budget.line(part, r, 3)
# the house bigger: each new part paid at 1.6 to 2.0 times its own monsters' hit points and no more ("the guards'
# lesson is kept"), with no rockets and no cells but the bone room's backpack's own (one rocket, 20 cells)
PAID = [budget.line(part, BUDGET[(part, 3)], 3) for part in NEW_PARTS
        if not 1.6 * BUDGET[(part, 3)]["hp"] <= BUDGET[(part, 3)]["dmg"] <= 2.0 * BUDGET[(part, 3)]["hp"]
        or (BUDGET[(part, 3)]["ammo"]["ro"], BUDGET[(part, 3)]["ammo"]["ce"]) != ((1, 20) if part == "bone room" else (0, 0))]
assert not PAID, PAID
MONSTERS = {lv: sum(budget.reckon([m.things[i] for i in ALL], [SKILLS[i] for i in ALL], lv)["monsters"].values())
            for lv in (1, 2, 3, 4)}
assert 150 <= MONSTERS[3] <= 175, MONSTERS                              # (90..120 before the house was bigger)

PUZZLE = puzzle23.PUZZLE23

problems = ajarthen.check_ids(m)                                        # frames 101..105, 121..125, 109; far sides 201, 221, 202, 222
assert not problems, problems

# THE LOOK (PLAN.md, "Look: MAP23, the animal house"): AJAR_DOGS unset (or mix) the picks (tools/dogs23.py, MIX:
# The Kennels since 2026-11-27), 1, 2, 3 a look for every group; 0 the plain level, and the look's files are not
# imported
import os                                                               # noqa: E402
if (os.environ.get("AJAR_DOGS") or "mix").strip() != "0":
    import sys                                                          # noqa: E402
    import dogs23                                                       # noqa: E402
    DOGS = dogs23.setting()
    dogs23.apply(sys.modules[__name__], DOGS)

# the specimen room's things, after every other: NOW the light under its door; THEN its furniture (the last)
t.now.thing(SPEC_X[1] + 4, sum(SPEC_Y) // 2, 9800, height=4, args=(255, 196, 112, 104))
SPEC_WING["things"] = len(m.things)
SPEC_PLACED = spec23.furnish(m, OFF, stand_in=True)

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["budget"]:
        for (part, level), r in BUDGET.items():
            print(budget.line(part, r, level))
        print("monsters by skill (the specimens apart):", MONSTERS)
    else:
        sys.stdout.write(m.textmap())
