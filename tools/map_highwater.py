"""Act 2, level 10: "High Water" (MAP20), the waterworks behind and under the
institute. PLAN.md, "MAP20 'High Water': the first version, as decided"; the
water is the water lab's (map WATER, tools/map_water.py, tools/ajarwater.py,
src/zscript/water.zs). It wears MAP19's look (AJAR_INSTITUTE) for now.

The rule (the lab's): water stands level on both sides of a hung door,
measured from the door's sill. BLUE's far side is in the reservoir (96 over
its sill), GREEN's in the outfall (always dry). Four doors only: BLUE, GREEN
and the two TEAL leaves.

Places (x east, y north; floor 0 is the baths' floor):
  the baths (stage 1, "see it"): the changing room (the start), the swimming
    bath off it (a room only in this version), the plunge hall P (101 at the
    floor, 102 on the gallery at 128, the ledge at 216 behind its coaming),
    the changing room's upper floor at 240 (from the ledge; the gallery's
    own door, bolted on its side, comes out in it)
  the pump corridor and the pump house (GREEN), the cooling hall C (stage 2,
    "drain it"; 111 on the walkway at 104, 112 on the landing at 0, 113 at
    the floor at -128; E2 and two cells in its floor, pressure doors)
  the passage from E2 and the boiler house with the feed tank T (stage 3,
    "the pipe"; 121 in T, the float that raises the yard gate)
  the lower yard (0) and the upper yard (192), the lock K between them
    (stage 4; 131, 135 at its floor, 133 on a shelf at 88), the wheel house
    (stage 5; L at -96 with 107 and 109, U at 128 with 108, the spillway and
    the wheel), the sluice, the tunnel (the sluice's bolt; the inner gate at
    its east end, which the bolt raises) and the machine hall, and behind its
    Doom exit door the night room: the way out, built with the Pair (two plain
    brass frames that take any door, a grate before each; PLAN.md, "MAP20: the
    way out built with the Pair" and "MAP20: the night room's frames are
    plain, the grates, the inner gate")
  the reservoir (behind glass from the upper yard) and the outfall (from the
    lower yard): BLUE's and GREEN's far sides, not walked but through a door
  the secret way out: behind the swimming bath's fourth pane the left-handed
    bath (its copy, reflected: tools/lefthand.py), swum to with the bath at
    the panes' sill and left at any level by its steps at that pane; its
    door, a passage (the level's first secret), and the secret night room, a
    second pair home in PINK's rose: both leaves of the Pair hung in its two
    plain brass frames and its mouths end the level by Exit_Secret (PLAN.md,
    "MAP20: the secret way out built by the player"). No line ends the level
    at load: both ways out are built
  the coal dock (the second version, 2026-12-02; PLAN.md, "MAP20: the coal
    dock, the float and the stream"): west of the lower yard through a
    gateway, a quay along the cut Q (floor -32, brim -8; 151 in its east end
    wall, 152 in its west, a stair notch at each end of the quay) and the
    float (a coal lighter, water.zs AjarLighter) on it; BLUE at one end and
    GREEN at the other hold Q at -32 + 96/7 and the stream carries the float
    from end to end; at the west end over its stop the alcove, floor 36, the
    level's second secret, which only the float's deck reaches
  the filter house (2026-12-19; PLAN.md, "The blank door in MAP20: the
    filter house"): off the lower yard, south of it, entered by a squeeze
    (no door goes in or out); its intake W one basin with a sunk chamber at
    the foot of the yard's wall (frame 161, a frame of the yard), the clear-
    water tank F (163, found full; the key 3 in a cell behind a pressure
    door), the wash-water tower G (164, a float at 80: a cabinet); the
    BLANK door inside, cut at one of 162..164 and hung in another, a pipe
    between two basins. The key is a lock on the machine hall's exit door

No solver PUZZLE: water levels are numbers, not places. Instead the measure
(MEASURE, every build) runs the lab's rule of flow, written again here, to
rest for every hanging the plan names, and checks the four facts of "nothing
can be lost" on a graph of the places; and the float on the stream, written
again here too (float_run; its lines 14..16); the build fails on a broken rule.
"""
import math
import os as _os

import ajarmap
import ajarwater as W
import lefthand
import map_institute1 as I1
import map_clockdept as CD
from ajarmap import GREEN, BLUE, TEAL, far_id
from map_institute1 import dress, tint, over, LOOK
from map_institute1 import ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, CHAINGUNNER, KNIGHT, REVENANT, CACO
from map_institute1 import BARON, SOUL, MANCUBUS
from udmf import MONSTERS, Map, rect

ARACH, PAIN, VILE = 68, 71, 64

m = Map()
_theirs, I1.m = I1.m, m                     # MAP11's helpers draw on their module's map: this one while this file runs
_cd, CD.m = CD.m, m
if LOOK:
    import gfx_institute
    m.align |= gfx_institute.ALIGNED

# === the rate and the rules (water.zs reads them from the rate thing) =================================
K_FLOW = 1000           # volume a tic per unit of head difference through a hung door (the lab's is 2048)
FREE = 6                # ... this many times that onto a dry sill (the lab's)
K_WEIR = K_FLOW         # over the spillway's crest, per unit over it (as in the lab: the same as K)
WHEEL_FLOW = 2 * K_WEIR  # the wheel counts as turning over this (2 over the crest) ...
WHEEL_TICS = 192        # ... for this long (the lab's is 105: 3 s; here 5.5 s, so that the wait is not under 5 s)
HOLD = W.HOLD
REACH = 24              # the player climbs out from water no more than this under a ledge (the lab)
DIVE = 260              # the deepest dive "nothing can be lost" allows
WAIT = (5, 25)          # no wait the level asks for is shorter or longer (s)
FLOAT_MARK, FLOAT_SECONDS = 216, 2

# === tags ========================================================================================
TP, TC, TT, TK, TL, TU, TSB, TR, TO = 21, 22, 23, 24, 25, 26, 27, 28, 29     # basins
TN = 31                 # ... the night room's grates (an outfall; 30 is the left-handed bath's, TSBL)
TNS = 32                # ... the secret night room's grates (an outfall)
TQ = 33                 # ... the coal dock's cut (PLAN.md, "MAP20 'High Water': the second version", 1)
ALCOVE_TAG = 69         # the dock's alcove (the level's second secret; a tag only so that itemcheck starts a walk there:
                        # the float brings the player, which no sector shows)
PD_P, PD_E2, PD_CA, PD_CB, PD_T, PD_K = 41, 42, 43, 44, 45, 46                # pressure doors (sector tags)
LAMP0 = 50              # + (pressure door tag - 40): its two lamps
GD_TAG, GW_TAG, LEDGE_TAG, YARD_TAG, SLUICE, WLAMP, CHUTE = 61, 62, 63, 64, 65, 66, 67
GATE_TAG = 68           # the tunnel's inner gate, which the sluice's bolt raises
FOUNTAIN_TAG = W.FOUNTAIN + CHUTE        # the lower yard's fountain: dry at rest, plays while the wheel turns (water.zs)
MAPSPOT = 9001
NAMES = {TP: "P (the plunge hall)", TC: "C (the cooling hall)", TT: "T (the feed tank)", TK: "K (the lock)",
         TL: "L (the lower pool)", TU: "U (the upper pool)", TSB: "the swimming bath", TR: "the reservoir",
         TO: "the outfall", TN: "the night room's grates", TNS: "the secret night room's grates",
         TQ: "Q (the coal dock's cut)"}
SHORT = {TP: "P", TC: "C", TT: "T", TK: "K", TL: "L", TU: "U", TSB: "SB", TR: "R", TO: "O", TN: "N", TNS: "NS",
         TQ: "Q"}

# === the look ======================================================================================
# "Municipal" (PLAN.md, "Look: MAP20, Municipal"): a town waterworks and public baths of 1900-1930, drawn
# by tools/gfx_highwater.py (names AJV...). It is what any AJAR_INSTITUTE but 0 builds; AJAR_INSTITUTE=0 is
# the plain level. A look changes textures and hangs pictures on walls: nothing moves. Walls are laid at
# absolute heights (see `hook`), so that courses, tide lines and plaques stand where the water can.
SKY = "F_SKY1"
# material -> (wall, floor, ceiling)
MATS = {
    "CR": ("AJVCR", "AJVFQ", "AJVKP"),          # the changing room: cream tile to 96, an oxblood capping, plaster
    "CU": ("AJVCU", "AJVFQ", "AJVKP"),          # ... its upper floor
    "CS": ("AJVCS", "AJVFQ", "AJVKP"),          # ... the stair between the two (2026-12-17): the same tile, from 0 up to 400
    "PL": ("AJVPL", "AJVFP", "AJVKG"),          # the plunge hall: white tile, a black course every 64, oxblood at the brim
    "SB": ("AJVSB", "AJVFB", "AJVKG"),          # the swimming bath: the same family, all the build's own
    "EC": ("AJVEC", "AJVFC", "AJVKB"),          # the engine house: cream brick over a maroon dado, chequered floor
    "PH": ("AJVPH", "AJVFC", "AJVKB"),          # ... the pump house: riveted plate under the brick
    "PA": ("AJVPA", "AJVFC", "AJVKB"),          # ... the passage from E2
    "CH": ("AJVCH", "AJVFS", "AJVKB"),          # the cooling hall: iron plate, the tide line at 96; silt on its floor
    "CW": ("AJVCH", "AJVFW", "AJVKB"),          # ... its walkway: chequer plate
    "BH": ("AJVBH", "AJVFR", "AJVKB"),          # the boiler house: red brick, sooty above; brick paving
    "BS": ("AJVBH", "AJVFW", "AJVKB"),          # ... its stairs (and the gangway's): iron treads
    "TK": ("AJVTK", "AJVFT", "AJVKB"),          # the feed tank: riveted plate
    "CT": ("AJVTK", "AJVFW", "AJVKB"),          # ... its catwalk
    "LY": ("AJVYD", "AJVFG", SKY),              # the lower yard: brick on a stone plinth; setts
    "UY": ("AJVYU", "AJVFL", SKY),              # the upper yard: the same at 192; grass
    "KS": ("AJVKS", "AJVFK", SKY),              # the lock: buff stone, stained to its brim
    "BU": ("AJVBU", "AJVFK", SKY),              # buff stone, clean: the squeeze stair, the terrace
    "WL": ("AJVWL", "AJVFK", SKY),              # the wheel house: L, stained to -4
    "WU": ("AJVWU", "AJVFK", SKY),              # ... U, stained to 184
    "WT": ("AJVWT", "AJVFD", SKY),              # ... the spillway: timber
    "OV": ("AJVOV", "AJVFO", "AJVKO"),          # the outfall: a tide-stained brick vault
    "RS": ("AJVRS", "AJVFT", "AJVKR"),          # the reservoir: riveted plate
    "TN": ("AJVTN", "AJVFG", "AJVKO"),          # the tunnel, its first half: the yard's brick
    "TD": ("MARBGRAY", "FLOOR4_8", "TLITE6_1"),  # ... its second half: Doom's (the leak)
    "CL": ("MARBLE1", "DEM1_6", "FLOOR7_2"),    # the cells off C: Doom's stone
    "MH": ("MARBGRAY", "FLOOR4_8", "TLITE6_1"),  # the machine hall: a Doom room
    "FH": ("AJVFH", "AJVFR", "AJVKB"),          # the filter house (2026-12-19): the boiler house's brick, brick paving
    "FI": ("AJVFI", "AJVFT", "AJVKB"),          # ... its intake and its tank F: riveted plate to 0, the brick above
    "FU": ("AJVFU", "AJVFT", "AJVKB"),          # ... its tower G: riveted plate to its rim 112
}


def look(mat, light, ceil, color=None):
    d = dict(ceil=ceil, light=light, color=tint(color))
    if LOOK:
        d.update(zip(("wall", "ftex", "ctex"), MATS[mat]))
    return d


def sky(mat, light, ceil):
    d = look(mat, light, ceil)
    d["ctex"] = SKY
    return d


PALE, MINT, PAPER, DIM, RUST, COLD, STEEL = 0xDCE8DC, 0xC8E0C8, 0xF0E4C8, 0xB0B8C8, 0xE8C8B0, 0xA8C0D8, 0xC8D0E0
CHANGE = look("CR", 200, 192, PAPER)
BATH = look("PL", 210, 320, PALE)
PUMP = look("PH", 180, 352, COLD)
CORR = look("EC", 180, 344, MINT)
HALL = look("CH", 170, 400, COLD)
BOIL = look("BH", 176, 448, RUST)
YARD = sky("LY", 220, 512)
UPYARD = dict(sky("UY", 230, 640), **({} if LOOK else dict(ftex="GRASS1")))
MH_CEIL = 256
WORKS = look("MH", 190, MH_CEIL, STEEL)
# Doom's own elements (PLAN.md: "what looks like Doom behaves like Doom"): names in the player's doom2.wad
DOOR_FACE = "SPCDOOR1"          # a door opened by USE that stays where it is: the pressure doors and the ledge door
SURROUND = "SUPPORT2"           # ... the wall over a pressure door's mouth (its lamp strips')
SWITCH = "SW1BRIK"              # the gangway's bolt, from the boiler house (GZDoom turns it to SW2BRIK)
EXIT_FACE, EXIT_SIGN = "EXITDOOR", "EXITSIGN"


def pdoor_look():
    """The pressure doors' leaf and surround: Doom's in the look, the placeholder in the plain level."""
    if LOOK:
        return dict(look=dict(wall=DOOR_FACE, ftex="FLAT20", ctex="FLAT20"), strip=dict(wall=SURROUND, ftex="FLAT20"))
    return {}


# --- walls at absolute heights ------------------------------------------------------------------
# A wall texture of the look is H high and its row 0 stands at z0 (the rows go down from there): `hook` sets
# every side's vertical offset so, whatever the floor and ceiling of the sector it is on and however the line
# is pegged. Each is drawn by gfx_highwater (its `mat` and the heights given here, from the constants below);
# the build fails if a wall shows one where it has no rows.
WALLS = {}              # name -> dict(H, z0, mat, ...): the look's wall textures
PICS = {}               # name -> dict(H, z0, w, kind, base, shift, ...): pictures and plates (gfx_highwater)
OPENINGS = set()        # sector indices of open ways: the wall over and under them is the room's own
LOOK_PROBLEMS = []
DOOM = set()            # every Doom name the level uses (the report's list; checked against the IWAD by hand)


def wall_tex(name, H, z0, mat, **k):
    WALLS[name] = dict(H=H, z0=z0, mat=mat, **k)


def zpeg(name):
    if name in WALLS:
        return WALLS[name]["H"], WALLS[name]["z0"]
    if name in PICS:
        return PICS[name]["H"], PICS[name]["z0"]
    return ZDOOM.get(name)


ZDOOM = {SWITCH: (128, 240)}    # Doom textures laid at a height: the switch's plate from 168 down to 136


def make_hook(mm, openings):
    """udmf's line hook for the look: the wall over an open way is the room's own; every texture in
    WALLS, PICS or ZDOOM gets the vertical offset that puts its row 0 at its z0 (Doom's pegging rules:
    a one-sided wall from its ceiling, or its floor if lower-unpegged; an upper from the lower ceiling,
    or its own if upper-unpegged; a lower from the higher floor, or its own ceiling if lower-unpegged)."""
    secs = mm.sectors

    def hook(ld, sides, a, b, si, other, given):
        both = [(sides[ld["sidefront"]], si, other, a, b)]
        if other is not None:
            both.append((sides[ld["sideback"]], other, si, b, a))
        for sd, f, o, p, q in both:
            F, B = secs[f], (secs[o] if o is not None else None)
            if LOOK and B is not None and o in openings and f not in openings:
                if given["upper"] is None and sd.get("texturetop") == "AJTRIM":
                    sd["texturetop"] = F["wall"]
                if given["lower"] is None and sd.get("texturebottom") == "AJTRIM":
                    sd["texturebottom"] = F["side"]
            if B is not None and sd.get("texturetop") == DOOR_FACE and F["ceil"] > B["ceil"]:
                sd["scaley_top"] = round(128 / (F["ceil"] - B["ceil"]), 4)   # the whole Doom door in its mouth
            sw = SWITCH_AT.get((p, q))
            if sw is not None:
                sd["texturemiddle"] = SWITCH
                sd["offsetx_mid"] = float(sw)
            for part, key in (("top", "texturetop"), ("mid", "texturemiddle"), ("bottom", "texturebottom")):
                z = zpeg(sd.get(key))
                if z is None:
                    continue
                H, z0 = z
                if part == "mid":
                    if B is not None:
                        continue
                    anchor, lo, hi = (F["floor"] + H if ld.get("dontpegbottom") else F["ceil"]), F["floor"], F["ceil"]
                elif part == "top":
                    if B is None or F["ceil"] <= B["ceil"] or F["ctex"] == B["ctex"] == SKY:
                        continue                # (no upper is drawn between two skies)
                    anchor, lo, hi = (F["ceil"] if ld.get("dontpegtop") else B["ceil"] + H), B["ceil"], F["ceil"]
                else:
                    if B is None or F["floor"] >= B["floor"]:
                        continue
                    anchor, lo, hi = (F["ceil"] if ld.get("dontpegbottom") else B["floor"]), F["floor"], B["floor"]
                off = (z0 - anchor) % H
                if off:
                    sd["offsety_" + part] = float(off)
                else:
                    sd.pop("offsety_" + part, None)
                if sd[key] not in ZDOOM and (lo < z0 - H or hi > z0):
                    LOOK_PROBLEMS.append(f"{sd[key]} (rows {z0 - H}..{z0}) shown {lo}..{hi} at {p}-{q}")
    return hook


SWITCH_AT = {}          # (start, end) of a side -> the switch texture's column at its start
m.line_hook = make_hook(m, OPENINGS)
if LOOK:
    m.align |= {w for w, f, c in MATS.values() if w.startswith("AJV")}
GLASS = dict(mid="AJGLAS", midboth=True, blocking=True, blockhitscan=True, blockprojectiles=True)

BASINS = {}             # tag -> dict(name, floor, area, brim, kind, depth, at)
AREAS = {}              # name -> (box, floor): where monsters and things may stand
TAKEN = []              # (x, y, r): what stands where
AVOID = []              # (x, y): fronts of frames and doors: nothing placed near


def basin(tag, brim, kind=W.NORMAL, depth=0, at=None):
    BASINS[tag] = dict(name=NAMES[tag], floor=None, area=0, brim=brim, kind=kind, depth=depth, at=at)


def S(box, floor, lk, *, ceil=None, tag=0, area=None, mm=None, **k):
    """A rectangular sector `box` at `floor` in the look `lk`; `tag` a basin's
    (its plan area counts, unless `area` False) or any other sector tag.
    `mm`: into another Map than the level's (the left-handed bath's source)."""
    d = dict(lk)
    c = d.pop("ceil")
    d.update(k)
    i = (mm or m).sector(rect(*box), floor=floor, ceil=c if ceil is None else ceil, id=tag, **d)
    if tag in BASINS:
        b = BASINS[tag]
        b["floor"] = floor if b["floor"] is None else min(b["floor"], floor)
        if area is not False:
            b["area"] += (box[2] - box[0]) * (box[3] - box[1])
    return i


def stairs(a, b, out, floor, rise, steps, depth, lk, *, ceil=None, tag=0, mm=None):
    d = dict(lk)
    c = d.pop("ceil")
    ajarmap.stairs(mm or m, a, b, out, floor, rise, steps=steps, depth=depth, ceil=c if ceil is None else ceil, id=tag, **d)
    if tag in BASINS:
        bb = BASINS[tag]
        w = abs(a[0] - b[0]) + abs(a[1] - b[1])
        bb["area"] += w * depth * steps
        lowest = min(floor + rise * (i + 1) // steps for i in range(steps))
        bb["floor"] = lowest if bb["floor"] is None else min(bb["floor"], lowest)


def area(name, box, floor):
    AREAS[name] = (box, floor)


FRAMES = {}             # n -> dict(basin, sill, place, mouth, out)
FARS = {}               # colour -> dict(basin, sill)


def front(a, b, out, d=32):
    return ((a[0] + b[0]) / 2 - out[0] * d, (a[1] + b[1]) / 2 - out[1] * d)


def frame(a, b, out, n, sill, tag, place):
    ajarmap.recess(m, a, b, out, sill, n, far_id(BLUE), tag=tag, stub_dry=True)
    FRAMES[n] = dict(basin=tag, sill=sill, place=place, mouth=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), out=out)
    AVOID.append(front(a, b, out))


def far(a, b, out, colour, sill, tag):
    ajarmap.recess(m, a, b, out, sill, far_id(colour), 101, far_colour=colour, tag=tag, stub_dry=True)
    FARS[colour] = dict(basin=tag, sill=sill, mouth=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), out=out)


def gauge(a, b):
    W.gauge(m, a, b)


def opening(box, floor, lk=None, height=96):
    lk = lk or dict(light=170, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", ceil=0)
    d = dict(lk)
    d.pop("ceil")
    if d.get("ctex") == SKY:            # a way through a wall has a head: under a sky of its own the wall over it
        d["ctex"] = d.get("ftex", "AJTRIMF")    # is not drawn between two skies (the squeeze stair's top, 2026-11-25)
    OPENINGS.add(m.sector(rect(*box), floor=floor, ceil=floor + height, **d))
    AVOID.append(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2))


def squeeze(a, b, out, floor, *, thick=16):
    ajarmap.squeeze(m, a, b, out, floor, thick=thick)
    OPENINGS.add(len(m.sectors) - 1)


def pressure(a, b, out, sill, tag, sides, *, thick=32, auto=False, relief=0):
    W.pressure_door(m, a, b, out, sill, tag, sides, LAMP0 + tag - 40, thick=thick, auto=auto, relief=relief, **pdoor_look())
    PDOORS[tag] = dict(sill=sill, sides=sides, auto=auto)
    AVOID.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))


PDOORS = {}
_PICKEYS = {}


def hang(mm, a, b, out, kind, base, *, part="mid", H=None, z0=None, **k):
    """In the look: the wall piece a-b, seen looking `out`, shows a picture of `kind` (gfx_highwater) on
    the wall texture `base` (its H and z0 unless given): `part` "mid" on a wall, "upper" over a way,
    "lower" under one. The same picture asked for twice is one texture."""
    if not LOOK:
        return None
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    spec = dict(kind=kind, w=w, H=H, z0=z0, base=base, shift=I1._shift(a, b, out), **k)     # (H, z0: the base's, at the end)
    key = repr(sorted(spec.items()))
    name = _PICKEYS.get(key)
    if name is None:
        name = _PICKEYS[key] = f"AJVP{len(_PICKEYS):02d}"
        PICS[name] = spec
    mm.cut(a, b)
    mm.line(a, b, exact=True, **{part: name})
    return name


def named(a, b, out, base, words, head):
    """A plate over the way a-b (seen looking `out`, through the wall `base`), whose head is at `head`:
    the words of what is beyond, one line each."""
    return hang(m, a, b, out, "sign", base, part="upper", words=words, head=head)

# =================================================================================================
# THE BATHS (stage 1, "see it")
# =================================================================================================
basin(TP, 232, at=(800, 256))
basin(TSB, 0, at=(-704, 256))
# --- the changing room: the start ----------------------------------------------------------------
CR0 = (0, 0, 448, 384)
S(CR0, 0, CHANGE)
area("cr0", CR0, 0)
m.thing(224, 64, 1, angle=90)
TAKEN.append((224, 64, 64))
# --- the swimming bath, off it: the pool (the pit at -160, the shallow end at -96, steps up to the poolside)
# and the secret way out (PLAN.md, "MAP20: the secret way out, as decided"; since 2026-11-29 "MAP20: the secret
# way out built by the player"): the fourth of the five panes in the pit's far wall is not a mirror but a fixed
# line portal onto the left-handed bath, the bath built a second time reflected in the panes' plane
# (tools/lefthand.py), whose water is kept at this one's (water.zs, a FOLLOW basin) and which has two things
# more: a door in the north wall by the shallow end and a passage behind it (its first part the level's one
# secret sector) to the secret night room (built into the level's map, below), and in its pit at the fourth
# pane a flight of steps up to 20 under the sill, so that from the copy the player comes back into the room at
# any level of the water, with a door or without (into it he comes only by swimming). AJAR_SBMIRROR=1
# ./build.sh makes the fourth pane a mirror like the others (for the comparison of the two only).
SBL = look("SB", 215, 320, PALE)
SB_PIT = -160
wall_tex("AJVSB", SBL["ceil"] - SB_PIT, SBL["ceil"], "bath", rim=0)     # the pit's floor to the roof
TSBL = 30                       # the left-handed bath's sectors (a FOLLOW basin: TSB's level)
SB_GLASS = -848                 # the panes' glass, the plane the copy is reflected in
SB_PANES = (32, 128, 224, 320, 416)
SB_OPEN = 3                     # the fourth pane (y 320..384) is the opening
SB_OPENING, SB_FAR = 1440, 1441     # its portal line, and its image in the copy
SB_SHIFT = (32, -2048)          # the copy is reflected in x = -848, then moved by this: (x, y) -> (-1664 - x, y - 2048)


def _copy_x(x):
    return 2 * SB_GLASS - x + SB_SHIFT[0]


SB_MIRROR = bool(_os.environ.get("AJAR_SBMIRROR"))
SB_BOX = (-896, -64, 0, 640)    # the bath, its panes' stub and its frames' recesses (the build's checks)
SB_DOOR = (-480, -416)          # the copy's door in the north wall (y 640), by the shallow end
SB_PASSAGE_END = 856            # the end of the passage behind it (the copy's y -1192): the secret night room's way in
# the copy's steps at the fourth pane (PLAN.md, "MAP20: the secret way out built by the player"): from the pit's floor
# up to SB_STEP under the panes' sill (0), so that nothing of them shows over it, each tread SB_TREAD deep and as wide
# as the pane, running out from the pane's wall (x -832) into the pit; the room has none
SB_STEP, SB_STEPS, SB_TREAD = 20, 7, 24     # 7 treads at -140 .. -20, 8 risers of 20 (the last up to the sill)
SB_STEPS_X = -832 + SB_STEPS * SB_TREAD     # -664: the foot of the steps
EXIT_SECRET = 244               # (no line carries it at load: the secret way out is built)
TRIM = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")


def empty_recess(mm, a, b, out, sill, tag):
    """A frame's recess as ajarmap.recess makes it, empty for good: the blank frame on its back line
    (the look of an empty frame at load, AjarHandler.Link), no portal, no AjarFrame, no number."""
    q = lambda p, d: (p[0] + out[0] * d, p[1] + out[1] * d)
    b1, b2 = q(a, ajarmap.DEPTH), q(b, ajarmap.DEPTH)
    mm.sector([a, b, b2, b1], floor=sill, ceil=sill + ajarmap.DOOR_H, light=176, id=tag, **TRIM)
    # (the stub as recess(stub_dry=True) makes it: only the 1 behind the back line has the water)
    for near, deep, t in ((0, 1, tag), (1, ajarmap.STUB, 0)):
        mm.sector([q(b1, near), q(b2, near), q(b2, deep), q(b1, deep)], floor=sill, ceil=sill + ajarmap.DOOR_H,
                  light=96, id=t, **TRIM)
    mm.line(q(b1, 1), q(b2, 1), upper="-", lower="-")
    mm.line(b1, b2, mid="AJFRAME", blocking=True, blockeverything=True, blocksound=True)


def swimming_bath(mm, tag, copy=False):
    """The swimming bath into the Map mm, its water's sectors tagged `tag`: the room (mm the level's map),
    or the source of the left-handed bath (`copy`: its frames empty recesses, its way in a door that does
    not open, and the two things more: the steps at the fourth pane, and the door in the north wall with the
    passage behind it to the secret night room)."""
    if copy:                                                                   # the pit (in the copy round its steps) ...
        S((-832, 0, -576, SB_PANES[SB_OPEN]), SB_PIT, SBL, tag=tag, mm=mm)
        S((SB_STEPS_X, SB_PANES[SB_OPEN], -576, SB_PANES[SB_OPEN] + 64), SB_PIT, SBL, tag=tag, mm=mm)
        # the copy's steps at the fourth pane: from the pit's floor up to 20 under the sill, out from the pane's wall
        stairs((SB_STEPS_X, SB_PANES[SB_OPEN] + 64), (SB_STEPS_X, SB_PANES[SB_OPEN]), (-1, 0), SB_PIT,
               SB_STEP * SB_STEPS, SB_STEPS, SB_TREAD, SBL, tag=tag, mm=mm)
    else:
        S((-832, 0, -576, 384), SB_PIT, SBL, tag=tag, mm=mm)                   # the pit ...
    S((-832, 384, -672, 512), -160, SBL, tag=tag, mm=mm)
    stairs((-672, 384), (-672, 512), (1, 0), -160, 64, 4, 24, SBL, tag=tag, mm=mm)     # ... its steps up to the shallow end
    S((-576, 0, -416, 512), -96, SBL, tag=tag, mm=mm)                          # the shallow end
    stairs((-416, 0), (-416, 512), (1, 0), -96, 96, 4, 24, SBL, tag=tag, mm=mm)    # up to the poolside (the last step is 0)
    S((-320, 0, -32, 640), 0, SBL, mm=mm)                                      # the poolside
    S((-832, 512, -320, 640), 0, SBL, mm=mm)
    # the way in from the changing room: a door in a trim surround (so that nothing beyond it is seen in the
    # panes: the copy has no changing room); in the copy it does not open
    mm.sector(rect(-32, 128, -24, 192), floor=0, ceil=96, light=170, **TRIM)
    d = mm.sector(rect(-24, 128, -8, 192), floor=0, ceil=0, light=160, wall="AJHDOR", ftex="AJTRIMF", ctex="AJTRIMF")
    mm.sector(rect(-8, 128, 0, 192), floor=0, ceil=96, light=170, **TRIM)
    for x in (-24, -8):
        mm.line((x, 128), (x, 192), back=d, **({} if copy else dict(special=12, args=(0, 16, 150), playeruse=True,
                                                                         repeatspecial=True)))
    for y in (128, 192):
        mm.line((-24, y), (-8, y), mid="AJTRIM", dontpegbottom=True)
    # five tall panes in the pit's far wall: four mirrors and the opening
    for k, y in enumerate(SB_PANES):
        mm.sector(rect(SB_GLASS, y, -832, y + 64), floor=0, ceil=288, light=200, **TRIM)
        if k == SB_OPEN and not SB_MIRROR:
            mm.sector(rect(SB_GLASS - 48, y, SB_GLASS, y + 64), floor=0, ceil=288, light=96, **TRIM)   # the stub behind the portal
            ids = (SB_FAR, SB_OPENING) if copy else (SB_OPENING, SB_FAR)
            mm.line((SB_GLASS, y), (SB_GLASS, y + 64), id=ids[0], special=156, args=(ids[1], 0, 1, 1))  # Line_SetPortal
        else:
            mm.line((SB_GLASS, y), (SB_GLASS, y + 64), special=182)                # Line_Mirror
            mm.line((-832, y), (-832, y + 64), blocking=True, blockeverything=True)
    if copy:
        empty_recess(mm, (-768, 0), (-704, 0), (0, -1), -160, tag)
        empty_recess(mm, (-528, 0), (-464, 0), (0, -1), -96, tag)
    else:
        frame((-768, 0), (-704, 0), (0, -1), 141, -160, tag, "sb")
        frame((-528, 0), (-464, 0), (0, -1), 142, -96, tag, "sb")
    W.gauge(mm, (-640, 0), (-576, 0))
    # painted on the pool's north wall under its rim: read mirrored in the copy, as in a mirror
    hang(mm, (-832, 512), (-704, 512), (0, 1), "words", "AJVSB", part="lower", H=160, z0=0, words=("DEEP END",), at=-12)
    hang(mm, (-576, 512), (-448, 512), (0, 1), "words", "AJVSB", part="lower", H=96, z0=0, words=("SHALLOW END",), at=-12)
    if copy:
        # the one thing not as it was: a door in the north wall by the shallow end (an ordinary one, in a trim
        # surround), a short passage whose first part is the level's one secret sector, and at its end, as wide as
        # the door, the way into the secret night room (built into the level's map: it is joined to this end)
        x1, x2 = SB_DOOR
        mm.sector(rect(x1, 640, x2, 648), floor=0, ceil=96, light=170, **TRIM)
        mm.line((x1, 640), (x2, 640), upper=SBL.get("wall", "AJWALL"))                           # the bath's own wall over it
        d = mm.sector(rect(x1, 648, x2, 664), floor=0, ceil=0, light=160, wall="AJHDOR", ftex="AJTRIMF", ctex="AJTRIMF")
        mm.sector(rect(x1 - 16, 664, x2 + 16, 792), floor=0, ceil=128, light=200, special=1024, **TRIM)   # secret
        mm.sector(rect(x1, 792, x2, SB_PASSAGE_END), floor=0, ceil=128, light=200, **TRIM)
        for y in (648, 664):
            mm.line((x1, y), (x2, y), back=d, special=12, args=(0, 16, 150), playeruse=True, repeatspecial=True)
        for x in (x1, x2):
            mm.line((x, 648), (x, 664), mid="AJTRIM", dontpegbottom=True)


swimming_bath(m, TSB)
area("sb", (-320, 0, -32, 640), 0)
AVOID.append((-16, 160))
PANE_SILL = 0

# --- the plunge hall P ---------------------------------------------------------------------------------
P_BOX = (480, 0, 1120, 512)
GALLERY, LANDING, LEDGE, COAMING = 128, 240, 216, 232
S((480, 0, 544, 128), 0, BATH, tag=TP)
stairs((480, 128), (544, 128), (0, 1), 0, GALLERY, 8, 32, BATH, tag=TP)       # up to the gallery, under water
S((544, 0, 1040, 384), 0, BATH, tag=TP)
S((1040, 0, 1120, 128), 0, BATH, tag=TP)
S((1040, 320, 1120, 384), 0, BATH, tag=TP)
S((480, 384, 1120, 448), GALLERY, BATH, tag=TP)                                # the gallery
S((480, 448, 576, 512), GALLERY, BATH, tag=TP)
stairs((576, 448), (576, 512), (1, 0), GALLERY, LANDING - GALLERY, 7, 32, BATH, tag=TP)   # on up, to the gallery door
S((800, 448, 864, 512), LANDING, BATH)                                         # the landing, over the brim
S((864, 448, 1120, 512), GALLERY, BATH, tag=TP)
S((1040, 128, 1056, 320), COAMING, BATH)                                       # the ledge's coaming, round three sides ...
S((1056, 128, 1120, 144), COAMING, BATH)
S((1056, 304, 1120, 320), COAMING, BATH)
S((1056, 144, 1120, 304), LEDGE, BATH)                                         # ... and the ledge: no stair
area("p", (544, 0, 1040, 384), 0)
area("ledge", (1056, 144, 1120, 304), LEDGE)
# P's own door from the changing room. It shuts as soon as water rises in P (2026-12-17): BLUE hung in 101 at the very
# start and a run straight out left the player in the changing room with empty hands, the door held for good and the back
# stair still bolted (MODE=16); whoever is let out all the same (a monster in the doorway) has the back stair's bolt drawn
pressure((448, 32), (448, 96), (1, 0), 0, PD_P, (0, TP), relief=GD_TAG)
ajarmap.bolted(m, (800, 512), (864, 512), (0, 1), LANDING, GD_TAG, thick=96)   # the gallery's door, bolted on its far side
frame((736, 0), (800, 0), (0, -1), 101, 0, TP, "p")
frame((960, 512), (1024, 512), (0, 1), 102, GALLERY, TP, "p_gal")
gauge((544, 0), (608, 0))
# the ledge door: opens by USE and stays open (a stage gate)
m.sector(rect(1120, 192, 1152, 256), floor=LEDGE, ceil=LEDGE, light=160, wall=DOOR_FACE if LOOK else "BIGDOOR2",
         ftex="FLAT20", ctex="FLAT20", id=LEDGE_TAG)
for x in (1120, 1152):
    m.line((x, 192), (x, 256), special=11, args=(LEDGE_TAG, 32), playeruse=True, repeatspecial=True)
for y in (192, 256):
    m.line((1120, y), (1152, y), mid="DOORTRAK", dontpegbottom=True)
AVOID.append((1136, 224))

# --- the changing room's upper floor (240): from the ledge by the pump corridor ---------------------------------
UPPER = look("CU", 196, 400, PAPER)
S((0, 608, 1056, 864), LANDING, UPPER)
S((1056, 608, 1120, 864), LANDING, UPPER)
area("cr1", (0, 608, 1056, 864), LANDING)

# --- the changing room's back stair (PLAN.md, "MAP20: a second way out of the changing room, and the slow music after
# the Pair's company", 2026-12-17): a second way out of the changing room, up to its upper floor, so that a player in
# the changing room and the swimming bath with P's pressure door held and no door in hand is never shut in (Vadim's
# case: come back from the left-handed bath by its steps with BLUE in P). At its foot, in the changing room's north wall
# (x 16..112, west of the rules and the clock), a steel door bolted on the stair's side with the gallery's door's tag:
# the line that draws the gallery's bolt draws this one, for good, and USE from the stair's side opens both; before the
# ledge it gives nothing. Two flights of 7 risers of 16 and a landing (128) between them, each 96 wide, in the ground
# x 16..448, y 384..608 between the two floors (nothing of the level there), an 8 thick wall between the flights and
# along cr1's edge; at the top it opens into cr1 (x 16..112, y 608). Walls of the changing room's tile laid from 0 up
# to cr1's ceiling (AJVCS), lit as the room each flight leads from. CARRY's cr0 <-> cr1.
CR_STAIR_DOOR = ((16, 384), (112, 384))
CR_STAIR = look("CS", 200, 400, PAPER)
CR_STAIR_UP = look("CS", 196, 400, PAPER)
ajarmap.bolted(m, *CR_STAIR_DOOR, (0, 1), 0, GD_TAG, thick=16)                 # (the gallery's door's tag: one bolt)
# (the USE line's front is the door's own sector, made before the foot, and GZDoom takes a USE from a line's front
# only: so the line takes it from its back too, the stair's side; MODE=15 USEs it there by the engine's own USE)
m.line((16, 400), (112, 400), playeruseback=True)
S((16, 400, 112, 496), 0, CR_STAIR, ceil=160)                                  # the foot, behind the door (its door opens to 156)
stairs((112, 400), (112, 496), (1, 0), 0, 112, 7, 32, CR_STAIR)               # the first flight, east: 16 .. 112
S((336, 400, 448, 600), 128, CR_STAIR)                                         # the landing
stairs((336, 504), (336, 600), (-1, 0), 128, 112, 7, 32, CR_STAIR_UP)         # the second flight, west: 144 .. 240
S((16, 504, 112, 608), LANDING, CR_STAIR_UP)                                   # the top, open onto cr1

# =================================================================================================
# THE PUMP CORRIDOR, THE PUMP HOUSE, THE COOLING HALL (stage 2, "drain it")
# =================================================================================================
S((1152, 160, 1184, 288), LEDGE, CORR)
S((1184, 160, 1472, 288), LEDGE, CORR)
ajarmap.unbolt(m, (1184, 160), (1184, 288), GD_TAG)                            # the first steps from the ledge draw the gallery's bolt
S((1152, 288, 1216, 672), LEDGE, CORR)
# ... and the first steps north from the ledge's door too, into the corridor up to cr1 (2026-12-17: with only the line
# east, the way north to cr1 and back south into the corridor east, x 1184..1216, passed no line, and the bolts of the
# gallery's door and of the changing room's back stair stayed drawn: now every way from the ledge on passes one)
ajarmap.unbolt(m, (1152, 288), (1184, 288), GD_TAG)
ajarmap.unbolt(m, (1184, 288), (1216, 288), GD_TAG)
opening((1120, 608, 1152, 672), LANDING)
area("pc", (1184, 160, 1472, 288), LEDGE)
area("pcn", (1152, 288, 1216, 672), LEDGE)
PH_Z = 104
stairs((1472, 160), (1472, 288), (1, 0), LEDGE, PH_Z - LEDGE, 8, 32, CORR)
opening((1728, 160, 1760, 288), PH_Z)
PH = (1760, 0, 2272, 768)
S(PH, PH_Z, PUMP, ceil=PH_Z + 288)
area("ph", PH, PH_Z)
opening((2272, 672, 2304, 736), PH_Z)

C_FLOOR, C_LAND, WALK, C_BRIM, C_FOUND = -128, 0, 104, 100, 96
basin(TC, C_BRIM, depth=C_FOUND - C_FLOOR, at=(2816, 384))
CH = dict(HALL)
CW = look("CW", 170, 400, COLD)
S((2304, 640, 3328, 768), WALK, CW)                                            # the walkway: north ...
S((2304, 256, 2368, 640), WALK, CW)                                            # ... west ...
S((3264, 256, 3328, 640), WALK, CW)                                            # ... and east
stairs((2304, 256), (2368, 256), (0, -1), WALK, C_LAND - WALK, 5, 32, CH, tag=TC)     # down to the landing
S((2304, 0, 2496, 96), C_LAND, CH, tag=TC)                                     # the landing
stairs((2496, 0), (2496, 96), (1, 0), C_LAND, C_FLOOR - C_LAND, 6, 32, CH, tag=TC)    # on down to the floor
S((2368, 96, 3264, 640), C_FLOOR, CH, tag=TC)
S((2688, 0, 3264, 96), C_FLOOR, CH, tag=TC)
S((3264, 0, 3328, 256), C_FLOOR, CH, tag=TC)
area("cwalk", (2304, 640, 3328, 768), WALK)
area("cwalkw", (2304, 256, 2368, 640), WALK)
area("cwalke", (3264, 256, 3328, 640), WALK)
area("cfloor", (2368, 96, 3264, 640), C_FLOOR)
frame((2944, 768), (3008, 768), (0, 1), 111, WALK, TC, "cwalk")
frame((2368, 0), (2432, 0), (0, -1), 112, C_LAND, TC, "c")
frame((2752, 0), (2816, 0), (0, -1), 113, C_FLOOR, TC, "c")
gauge((2880, 0), (2944, 0))
pressure((2944, 0), (3008, 0), (0, -1), C_FLOOR, PD_E2, (TC, 0))               # E2: to the passage and the boiler house
CELL_A, CELL_B = (3024, -400, 3200, -32), (3216, -400, 3424, -32)
CELL = look("CL", 120, C_FLOOR + 128, RUST)
S(CELL_A, C_FLOOR, CELL)
S(CELL_B, C_FLOOR, dict(CELL, **(dict(wall="MARBLE2") if LOOK else {})))
pressure((3104, 0), (3168, 0), (0, -1), C_FLOOR, PD_CA, (TC, 0), auto=True)    # the cells: open when C is first dry
pressure((3232, 0), (3296, 0), (0, -1), C_FLOOR, PD_CB, (TC, 0), auto=True)
# the passage from E2, and its stair up to the boiler house
PASS = look("PA", 150, C_FLOOR + 128, COLD)
S((2944, -480, 3008, -32), C_FLOOR, PASS)
S((3008, -480, 3712, -416), C_FLOOR, PASS)
stairs((3648, -416), (3712, -416), (0, 1), C_FLOOR, 0 - C_FLOOR, 8, 48, PASS, ceil=160)
opening((3648, -32, 3712, 0), 0)
area("pass", (3008, -480, 3712, -416), C_FLOOR)
# the gangway: from the east walkway down to the boiler house, bolted on its side
ajarmap.bolted(m, (3328, 384), (3328, 448), (1, 0), WALK, GW_TAG, thick=32)
stairs((3360, 384), (3360, 448), (1, 0), WALK, -WALK, 8, 28, look("BS", 180, 344, MINT), ceil=WALK + 160)
GANGWAY_STEP = 28
# the bolt's Doom switch (PLAN.md, "Look: MAP20"): on the gangway's north wall beside the door, the plate's
# lamp and lever (the columns SW1 and SW2 differ in: 22..40) on the top step's piece of wall, which alone
# has the special; the switch's texture runs on over the next step's
SWITCH_X0 = 3344                # the switch texture's column 0 is at this x (its plate's left edge at 3360)
m.cut((SWITCH_X0 + 64, 448))
for _x1, _x2 in ((3360, 3360 + GANGWAY_STEP), (3360 + GANGWAY_STEP, SWITCH_X0 + 64)):
    SWITCH_AT[((_x1, 448), (_x2, 448))] = _x1 - SWITCH_X0
m.line((3360, 448), (3360 + GANGWAY_STEP, 448), special=11, args=(GW_TAG, 32), playeruse=True)   # as the door's own line

# =================================================================================================
# THE BOILER HOUSE AND THE FEED TANK (stage 3, "the pipe")
# =================================================================================================
T_BRIM = 272
basin(TT, T_BRIM, at=(4200, 640))
BH = (3584, 0, 4352, 768)
S((3584, 0, 4352, 416), 0, BOIL)
S((3584, 416, 4064, 704), 0, BOIL)
S((3584, 704, 3712, 768), 0, BOIL)
TANK = look("TK", 176, 448, RUST)
stairs((3712, 704), (3712, 768), (1, 0), 0, T_BRIM, 16, 22, look("BS", 176, 448, RUST))   # the dry stair up to the rim
S((4064, 416, 4352, 480), T_BRIM, look("CT", 176, 448, RUST))                  # the catwalk
S((4064, 480, 4096, 528), T_BRIM, TANK)                                        # the tank's west wall, its rim at 272 ...
pressure((4064, 528), (4064, 592), (1, 0), 0, PD_T, (0, TT))                    # ... the manhole ...
S((4064, 592, 4096, 608), T_BRIM, TANK)
m.sector(rect(4064, 608, 4096, 624), floor=8, ceil=T_BRIM - 8, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
         id=TT)                                                                # ... the gauge glass (the water stands in it) ...
for x in (4064, 4096):
    m.line((x, 608), (x, 624), **GLASS)
S((4064, 624, 4096, 768), T_BRIM, TANK)
m.cut((4064, 624), (4064, 688))
m.line((4064, 624), (4064, 688), lower="AJFLOATM", dontpegbottom=False)       # ... and the float mark beside it
S((4096, 480, 4352, 512), T_BRIM, TANK)                                        # the south wall's rim
S((4096, 512, 4288, 768), 0, TANK, tag=TT)                                     # in the tank
stairs((4288, 768), (4352, 768), (0, -1), 0, T_BRIM, 16, 16, TANK, tag=TT)     # its stair up to the rim, under water
area("bh", (3584, 0, 4352, 416), 0)
area("bhw", (3584, 416, 4064, 704), 0)
area("catwalk", (4064, 416, 4352, 480), T_BRIM)
frame((4160, 768), (4224, 768), (0, 1), 121, 0, TT, "t")
gauge((4224, 768), (4288, 768))
W.float_gate(m, 4200, 704, TT, FLOAT_MARK, YARD_TAG, FLOAT_SECONDS)
# the yard gate, which the float raises
m.sector(rect(3616, 768, 3680, 864), floor=0, ceil=0, light=160, wall="AJSHUT", ftex="AJTRIMF", ctex="AJTRIMF", id=YARD_TAG)
for x in (3616, 3680):
    m.line((x, 768), (x, 864), mid="AJTRIM", dontpegbottom=True)
AVOID.append((3648, 816))

# =================================================================================================
# THE YARDS, THE LOCK, THE WHEEL HOUSE (stages 4 and 5)
# =================================================================================================
LY = (3584, 864, 5184, 1856)
UY_Z, K_SILL, K_SHELF, K_BRIM = 192, 192, 88, 200
L_FLOOR, L_BRIM, U_FLOOR, CREST, U_BRIM = -96, -4, 128, 160, 184
FOUNTAIN = (4352, 1216, 4864, 1536)
CD.fit(LY, [(FOUNTAIN, dict(floor=40, **(dict(side="AJVBU", ftex="AJVFK") if LOOK else {}))),   # a fountain's basin: its curb is 40 high
            ((4384, 1248, 4832, 1504), dict(floor=16, ftex="AJVFK" if LOOK else "FLAT5_4", id=FOUNTAIN_TAG)),   # dry at rest (water.zs)
            ((5168, 1280, 5184, 1344), dict(ceil=112, ctex="TLITE6_5", light=96, id=WLAMP))],   # the wheel's lamp
       floor=0, **YARD)
area("ly", LY, 0)
AREAS["ly"] = (LY, 0)
LY_OBST = [FOUNTAIN]
# the sluice, the tunnel, the machine hall (the way out)
m.sector(rect(5184, 1280, 5216, 1344), floor=0, ceil=0, light=160, wall="AJSHUT", ftex="AJTRIMF", ctex="AJTRIMF", id=SLUICE)
for y in (1280, 1344):
    m.line((5184, y), (5216, y), mid="AJTRIM", dontpegbottom=True)
AVOID.append((5160, 1312))
TUNNEL = (5216, 1248, 5600, 1376)
SEAM = 5408                     # the tunnel's brick gives way to Doom's here (the look)
# the sluice's bolt, on the tunnel's side only (PLAN.md, "MAP20: the way out built with the Pair"): a hand wheel on
# a plate marked SLUICE in the tunnel's north wall by the sluice, a lamp of its own over it (a strip of ceiling
# before the plate, BLAMP: bright while the sluice is held open, by the wheel or by the bolt, and never so dark
# that the plate cannot be read: water.zs). Drawn, it holds the sluice open for good, whatever the wheel does
# (water.zs, AjarSluiceBolt); and since 2026-11-29 (PLAN.md, "MAP20: the night room's frames are plain, the grates,
# the inner gate") the same turn raises the inner gate at the tunnel's east end for good. Until then no door comes
# past it to the machine hall and the night room; between the sluice and the inner gate is nothing a door hangs in
BOLT_AT = ((5232, TUNNEL[3]), (5296, TUNNEL[3]))
GATE = (5568, TUNNEL[1], 5600, TUNNEL[3])       # the inner gate: across the tunnel's 128, where it meets the hall
GATE_TID = 9800 + SLUICE
BOLT_LAMP = (5232, TUNNEL[3] - 16, 5296, TUNNEL[3])
BOLT_TID = BOLT_LINE = 9600 + SLUICE
BLAMP = 9700 + SLUICE             # the bolt's lamp (a sector tag)
_tn = look("TN", 140, 128, COLD)
_lamp = [(BOLT_LAMP, dict(ceil=112, ctex="TLITE6_5", light=144, id=BLAMP))]
if LOOK:
    CD.fit((TUNNEL[0], TUNNEL[1], SEAM, TUNNEL[3]), _lamp, floor=0, **_tn)
    S((SEAM, TUNNEL[1], GATE[0], TUNNEL[3]), 0, look("TD", 140, 128, COLD))
else:
    CD.fit((TUNNEL[0], TUNNEL[1], GATE[0], TUNNEL[3]), _lamp, floor=0, **_tn)
area("tunnel", (TUNNEL[0], TUNNEL[1], GATE[0], TUNNEL[3]), 0)       # (nothing stands in the gate)
W.inner_gate(m, GATE, GATE_TAG, ((GATE[0], GATE[3]), (GATE[0], GATE[1])), GATE_TID, (GATE[0] - 32, 1312))
W.bolt(m, *BOLT_AT, SLUICE, BOLT_TID, (5264, 1320), "SW1STON1", BOLT_LINE, lamp=BLAMP, gate=GATE_TAG)
AVOID.append((5264, TUNNEL[3] - 8))                    # (nothing stands before the bolt)
# the machine hall, and the way out: a Doom exit door in the middle of its east wall (a strip as high as the
# door before it, the door 16 thick, Door_Raise by USE), Doom's EXIT sign on a box hung from the hall's ceiling
# before the door (nothing stands or walks so high), and behind the door our own way out, the night room, turned
# a quarter so that the door opens straight into it (Vadim, 2026-11-24: "door can be marked this way, yes, but
# inside should be our portal exit"); since 2026-11-28 a way out the player builds with the Pair (ajarmap.way_pair)
MH = (5600, 1056, 6048, 1568)
EXIT_MOUTH, EXIT_H = (1280, 1344), 72               # EXITDOOR is 72 high
SIGNBOX = (5992, 1296, 6008, 1328)                  # (EXITSIGN's sign is its left 32)
CD.fit(MH, [(SIGNBOX, dict(ceil=MH_CEIL - 16, wall=EXIT_SIGN, ctex="CEIL5_1"))], floor=0, **WORKS)
for _y in (SIGNBOX[1], SIGNBOX[3]):
    m.line((SIGNBOX[0], _y), (SIGNBOX[2], _y), upper="METAL")
EX = MH[2]
m.sector(rect(EX, EXIT_MOUTH[0], EX + 8, EXIT_MOUTH[1]), floor=0, ceil=EXIT_H, light=190,
         wall=WORKS.get("wall", "AJWALL"), ftex="FLAT20", ctex="FLAT20")
m.line((EX, EXIT_MOUTH[0]), (EX, EXIT_MOUTH[1]), dontpegtop=True)                # the hall's wall over the door
_d = m.sector(rect(EX + 8, EXIT_MOUTH[0], EX + 24, EXIT_MOUTH[1]), floor=0, ceil=0, light=190, wall=EXIT_FACE,
              ftex="FLAT20", ctex="FLAT20")
# since 2026-12-19 (PLAN.md, "The blank door in MAP20: the filter house"; Vadim's way 1) it is locked from the hall: key 3,
# from the filter house's cell (Door_LockedRaise, lock 43: "Locked. The plate says 3."), its face there Doom's EXITDOOR
# with the institute's brass lock plate on it (AJVXD3, gfx_highwater.exit_lock); from the night room's side it opens
# as before, so that nobody is shut in there
EXIT_LOCK = 3
m.line((EX + 8, EXIT_MOUTH[0]), (EX + 8, EXIT_MOUTH[1]), back=_d, special=13, args=(0, 16, 150, ajarmap.LOCK["3"]),
       playeruse=True, repeatspecial=True, upper="AJVXD3")
m.line((EX + 24, EXIT_MOUTH[0]), (EX + 24, EXIT_MOUTH[1]), back=_d, special=12, args=(0, 16, 150), playeruse=True,
       repeatspecial=True)
for _y in EXIT_MOUTH:
    m.line((EX, _y), (EX + 24, _y), mid="DOORTRAK", dontpegbottom=True)
# the night room's side of the door, as the hall's: a strip 8 deep as high as the door (its threshold: the night
# room's carpet under, its starry ceiling over, its wall on the two short sides, laid from the floor as the room's),
# so that from inside too the door's back is EXITDOOR, under the night room's wall
NIGHT_STRIP = (EX + 24, EXIT_MOUTH[0], EX + 32, EXIT_MOUTH[1])
m.sector(rect(*NIGHT_STRIP), floor=0, ceil=EXIT_H, light=180, wall="AJXW2", ftex="AJXR2", ctex="AJXC2",
         raw=dict(rotationfloor=90.0, rotationceiling=90.0))
for _y in EXIT_MOUTH:
    m.line((NIGHT_STRIP[0], _y), (NIGHT_STRIP[2], _y), dontpegbottom=True)
# the night room: 256 by 320, its west wall's middle the strip (its way in, y 1280..1344), and in its south and
# north ends (x 6176..6240 at y 1152 and 1472) two empty frames of plain brass, facing each other down the room,
# which take any door (PLAN.md, "MAP20: the way out built with the Pair"; plain since 2026-11-29, "MAP20: the night
# room's frames are plain, the grates, the inner gate": Vadim, "This is something player should come up with,
# without us pointing with specific frames"). Both leaves of the Pair hung, one in each, the room opens onto itself,
# both mouths end the level (Exit_Normal) until a leaf is taken down again (ajarmap.way_pair; AjarHandler.Hang,
# PairHome; they stayed until 2026-12-02, PLAN.md, "A built way out comes down again"); any
# other door there opens where it always opens. Before each frame a grate 32 deep across the runner, it and both
# frames' recesses one OUTFALL basin (MAP24's idiom): what comes through a door hung there (the reservoir through
# BLUE, L or U through a leaf whose twin hangs in 107 or 108) falls out and runs away, and the two frames, in one
# basin, link no water. No ready-made way out: way_out is not called in this level.
NIGHT = (NIGHT_STRIP[2], EXIT_MOUTH[0] - 128)      # its south-west corner, (6080, 1152)
NIGHT_BOX = (NIGHT[0], NIGHT[1] - ajarmap.DEPTH - ajarmap.STUB, NIGHT[0] + 256, NIGHT[1] + 320 + ajarmap.DEPTH + ajarmap.STUB)
NIGHT_SECTORS = range(len(m.sectors), len(m.sectors) + 21)  # its 15 cells (cut for the grates), its two frames' recesses and stubs (each in two)
GRATE = "AJGRATE"                                   # MAP24's outfall grate
GRATE_S = (NIGHT[0] + 96, NIGHT[1], NIGHT[0] + 160, NIGHT[1] + 32)               # before the south frame
GRATE_N = (NIGHT[0] + 96, NIGHT[1] + 288, NIGHT[0] + 160, NIGHT[1] + 320)        # before the north frame
basin(TN, 0, kind=W.OUTFALL, at=((GRATE_S[0] + GRATE_S[2]) / 2, (GRATE_S[1] + GRATE_S[3]) / 2))
BASINS[TN].update(floor=0, area=2 * 64 * 32)
ajarmap.way_pair(m, *NIGHT, turned=True, grate=(TN, GRATE))
assert len(m.sectors) == NIGHT_SECTORS.stop
BRASS_S, BRASS_N = ajarmap.PAIR_HOME, ajarmap.PAIR_HOME2       # the south frame (mouth y 1152) and the north (y 1472)
BRASS_MOUTH = {BRASS_S: (NIGHT[0] + 128, NIGHT[1]), BRASS_N: (NIGHT[0] + 128, NIGHT[1] + 320)}
BRASS = {n: dict(basin=TN, sill=0, place="night") for n in BRASS_MOUTH}       # (the measure's)
# the wall over the strip, from inside, hung from the room's ceiling as the walls beside it (the stars run on)
m.line((NIGHT[0], EXIT_MOUTH[0]), (NIGHT[0], EXIT_MOUTH[1]), dontpegtop=True)
area("mh", MH, 0)
# the outfall (GREEN's far side), seen from the lower yard through glass
basin(TO, 256, kind=W.OUTFALL, at=(5408, 1664))
S((5248, 1504, 5568, 1824), 0, look("OV", 140, 256, COLD), tag=TO)
far((5568, 1632), (5568, 1696), (1, 0), GREEN, 0, TO)
m.sector(rect(5184, 1600, 5248, 1728), floor=24, ceil=168, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for x in (5184, 5248):
    m.line((x, 1600), (x, 1728), **GLASS)

# --- the lock K ------------------------------------------------------------------------------------------
basin(TK, K_BRIM, at=(4032, 2080))
KL = sky("KS", 210, 512)
BU = sky("BU", 210, 512)
S((3904, 1920, 4160, 2240), 0, KL, tag=TK)
S((4160, 1920, 4224, 2112), 0, KL, tag=TK)
S((4160, 2112, 4224, 2240), K_SHELF, KL, tag=TK)                               # the shelf: only a swimmer reaches it
S((3968, 2240, 4096, 2304), K_SILL, KL)                                        # the open sill onto the upper yard
pressure((3968, 1856), (4032, 1856), (0, 1), 0, PD_K, (0, TK), thick=64)        # from the lower yard
frame((3904, 1984), (3904, 2048), (-1, 0), 131, 0, TK, "k")
frame((4224, 1984), (4224, 2048), (1, 0), 135, 0, TK, "k")
frame((4224, 2144), (4224, 2208), (1, 0), 133, K_SHELF, TK, "shelf")
gauge((3904, 2176), (3904, 2240))
# the lock's own way out at any level, empty handed: through a squeeze at its floor and up a stair behind
# its west wall to the upper yard (a door cannot go through the squeeze, so it is not a way up for one)
_k = S((3840, 2080, 3888, 2144), 0, KL, tag=TK)
stairs((3840, 2144), (3888, 2144), (0, 1), 0, K_SILL, 8, 12, KL, tag=TK)
for _i in (_k, _k + 1):                                                        # it and the lowest step, cut behind frame 131's
    ajarmap.cut_behind(m, _i, (3904, 2016), (-1, 0))                           # portal line, which they touch
S((3840, 2240, 3888, 2304), K_SILL, KL, tag=TK)
squeeze((3904, 2096), (3904, 2144), (-1, 0), 0, thick=16)
area("k", (3904, 1920, 4160, 2240), 0)

# --- the squeeze stair (empty hands, both ways) and the terrace (a drop, any hands) between the yards ------
squeeze((3648, 1856), (3696, 1856), (0, 1), 0, thick=32)
S((3632, 1888, 3712, 1936), 0, BU)
stairs((3632, 1936), (3712, 1936), (0, 1), 0, UY_Z, 10, 32, BU)
S((3632, 2256, 3712, 2272), UY_Z, BU)
opening((3632, 2272, 3712, 2304), UY_Z, sky("BU", 200, UY_Z + 128))
if LOOK:
    m.line((3632, 2304), (3712, 2304), upper=UPYARD["wall"])                    # the yard's own wall over the way
S((3744, 1856, 3808, 2304), UY_Z, BU)                                          # the terrace: a drop into the lower yard

# --- the upper yard --------------------------------------------------------------------------------------
UY = (3584, 2304, 5184, 3264)
S(UY, UY_Z, UPYARD)
area("uy", UY, UY_Z)
# the reservoir (BLUE's far side) in the water tower, behind glass
basin(TR, 448, kind=W.RESERVOIR, depth=96, at=(5408, 2784))
S((5248, 2624, 5568, 2944), UY_Z, look("RS", 200, 448, STEEL), tag=TR)
far((5568, 2752), (5568, 2816), (1, 0), BLUE, UY_Z, TR)
m.sector(rect(5184, 2720, 5248, 2848), floor=UY_Z + 24, ceil=UY_Z + 168, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for x in (5184, 5248):
    m.line((x, 2720), (x, 2848), **GLASS)

# --- the wheel house: L (the lower pool), U (the upper pool), the spillway and its wheel ------------------
basin(TL, L_BRIM, at=(4700, 2000))
basin(TU, U_BRIM, at=(4600, 2192))
WH, WHU, WHT = sky("WL", 200, 448), sky("WU", 200, 448), sky("WT", 200, 448)
stairs((4480, 1856), (4608, 1856), (0, 1), 0, L_FLOOR, 4, 16, WH, tag=TL)      # down into L from the lower yard
S((4416, 1920, 5120, 2080), L_FLOOR, WH, tag=TL)
stairs((4480, 2304), (4608, 2304), (0, -1), UY_Z, U_FLOOR - UY_Z, 4, 16, WHU, tag=TU)   # down into U from the upper yard
S((4416, 2144, 4800, 2240), U_FLOOR, WHU, tag=TU)
S((4800, 2144, 4832, 2240), CREST, WHU, tag=TU)                                # the crest
stairs((4832, 2240), (4960, 2240), (0, -1), CREST, L_FLOOR - CREST, 8, 20, WHT, tag=CHUTE)   # the spillway, down into L
frame((5120, 1984), (5120, 2048), (1, 0), 107, L_FLOOR, TL, "l")
frame((4416, 1952), (4416, 2016), (-1, 0), 109, L_FLOOR, TL, "l")
frame((4416, 2160), (4416, 2224), (-1, 0), 108, U_FLOOR, TU, "u")
gauge((4672, 1920), (4736, 1920))
gauge((4672, 2240), (4736, 2240))
W.weir(m, 4896, 2176, TU, TL, CREST, CHUTE, WLAMP, SLUICE)

# --- the coal dock (PLAN.md, "MAP20 'High Water': the second version, as decided", 1; built 2026-12-02): the
# waterworks' coal came by water. West of the lower yard, through a gateway in its west wall (128 wide, floor 0, a
# head at 128), the quay (floor 0, 128 wide) runs west along the south side of the cut, basin Q (96 wide, 1024 long,
# floor -32, brim -8, a gauge on its north wall); frame 151 in the middle of the cut's east end wall, 152 in the middle
# of its west end wall, both sills at the cut's floor; at each end of the quay, beside the end wall, a stair notch (two
# steps of 16 down to the cut's floor, 64 wide, Q's water in them), so that the cut is left on foot at any level and
# each frame is come to on foot; in the north wall at the west end, where the float comes to rest, the alcove (mouth 96
# wide, floor 36, roofed, 128 deep): the level's second secret, a soulsphere, a box of rockets and a backpack in it.
# The float (water.zs, AjarLighter; ajarwater.lighter): a coal lighter 80 square and 44 high, drawing 8 (afloat its
# deck is 36 over the water, aground 44 over the floor), carried along the cut towards the door the most water leaves
# Q by, its middle kept between LIGHTER_LO and LIGHTER_HI so that its side stops DOCK_STOP short of each end wall (the
# frame's pocket and the notch are always clear). At load aground at the east end. The dock wears the lower yard's look
DOCK = sky("LY", 220, 512)
Q_FLOOR, Q_BRIM = -32, -8
CUT = (2432, 1536, 3456, 1632)                  # the cut: its west and east end walls at x 2432 and 3456
QUAY = (CUT[0], 1408, 3552, CUT[1])             # the quay, from the cut's west end wall to the gateway
DOCK_GATE = (3552, QUAY[1], LY[0], QUAY[3])     # the gateway in the lower yard's west wall (x 3584)
NOTCH, NOTCH_STEP, NOTCH_DEPTH = 64, 16, 32     # a stair notch: 64 wide, steps of 16 and 32 deep, from the quay down
NOTCH_W = (CUT[0], QUAY[3] - 2 * NOTCH_DEPTH, CUT[0] + NOTCH, QUAY[3])         # the west notch, by the west end wall
NOTCH_E = (CUT[2] - NOTCH, QUAY[3] - 2 * NOTCH_DEPTH, CUT[2], QUAY[3])         # the east notch, by the east end wall
LIGHTER_R, LIGHTER_H, DRAFT = 40, 44, 8         # the float: 80 square, 44 high, drawing 8 (water.zs, AjarLighter)
LIGHTER_SPEED, LIGHTER_DRIFT = 2.0, 0.25        # ... carried as the lab's raft is: at most 2 a tic (AjarRaft's)
DOCK_STOP = 64                                  # ... its side stops this short of an end wall
LIGHTER_LO, LIGHTER_HI = CUT[0] + DOCK_STOP + LIGHTER_R, CUT[2] - DOCK_STOP - LIGHTER_R    # its middle: 2536 .. 3352
LIGHTER_Y = (CUT[1] + CUT[3]) // 2              # ... on the cut's middle line, 8 clear of each side wall
ALCOVE_Z, ALCOVE_DEEP, ALCOVE_MOUTH = 36, 128, 96
ALCOVE = (LIGHTER_LO - ALCOVE_MOUTH // 2, CUT[3], LIGHTER_LO + ALCOVE_MOUTH // 2, CUT[3] + ALCOVE_DEEP)   # over the float at rest
ALCOVE_CEIL = ALCOVE_Z + 104
basin(TQ, Q_BRIM, at=(2992, 1600))
_q = S((QUAY[0], QUAY[1], DOCK_GATE[0], NOTCH_W[1]), 0, DOCK)                  # the quay: its south half, whole ...
S((NOTCH_W[2], NOTCH_W[1], NOTCH_E[0], QUAY[3]), 0, DOCK)                      # ... its north half between the notches
_r = S((NOTCH_E[2], NOTCH_E[1], DOCK_GATE[0], QUAY[3]), 0, DOCK)               # ... and east of them, to the gateway
for _i in (_q, _r):                                                            # both cut behind frame 151's portal line
    ajarmap.cut_behind(m, _i, (CUT[2], 1552), (1, 0))
for _n in (NOTCH_W, NOTCH_E):                                                  # the stair notches, Q's water in them
    stairs((_n[0], _n[1]), (_n[2], _n[1]), (0, 1), 0, Q_FLOOR, 2, NOTCH_DEPTH, DOCK, tag=TQ)
# The fender posts (PLAN.md, "Four small owed items", 2026-12-09; the second version's "two iron fender posts or a
# chain there are the look's"): at each of the float's stops two iron posts stand in the water on its stop line, one
# against each of the cut's side walls, FENDER square and FENDER_GAP short of the float's end at rest, so that it is
# seen to come to rest against them. The look's only: the stop is the script's (AjarLighter's lo and hi), the float
# never comes onto them (it moves by SetOrigin between its stops), and their tops (FENDER_TOP, over the deck at the
# brim and out of every step from the quay, the cut's floor and the water) are no way to anywhere. Between a post and
# the end wall FENDER_WAY is left: the way from a frame's mouth to its notch, and the notch's own mouth beside the
# south post. The cut round them is cut into pieces, its plan area counted whole as before (the posts are piles in
# the water: the model of Q does not change).
FENDER, FENDER_GAP, FENDER_TOP = 12, 2, 40
FENDER_X = (LIGHTER_LO - LIGHTER_R - FENDER_GAP - FENDER, LIGHTER_HI + LIGHTER_R + FENDER_GAP)   # their west edges
FENDER_Y = (CUT[1], CUT[3] - FENDER)                                                            # their south edges
FENDER_WAY = min(FENDER_X[0] - CUT[0], CUT[2] - FENDER_X[1] - FENDER)
assert FENDER_WAY >= 48 and FENDER_TOP > Q_BRIM + LIGHTER_H - DRAFT and FENDER_TOP > 24, FENDER_WAY   # (24: a player's step up)
_xs = [CUT[0], FENDER_X[0], FENDER_X[0] + FENDER, FENDER_X[1], FENDER_X[1] + FENDER, CUT[2]]
for _i, (_x1, _x2) in enumerate(zip(_xs, _xs[1:])):
    _ys = [CUT[1], CUT[3]] if _i % 2 == 0 else [FENDER_Y[0] + FENDER, FENDER_Y[1]]
    S((_x1, _ys[0], _x2, _ys[1]), Q_FLOOR, DOCK, tag=TQ, area=False)           # the cut, round the posts
BASINS[TQ]["area"] += (CUT[2] - CUT[0]) * (CUT[3] - CUT[1])
_fender = dict(DOCK, light=DOCK["light"] - 24)
if LOOK:
    _fender.update(side="AJVFN", ftex="AJVKR")         # black iron, a dark iron plate on top (the wall over it the dock's)
else:
    _fender.update(side="METAL", ftex="FLAT23")
for _x in FENDER_X:
    for _y in FENDER_Y:
        S((_x, _y, _x + FENDER, _y + FENDER), FENDER_TOP, _fender)             # a fender post
opening(DOCK_GATE, 0, sky("LY", 210, 128), height=128)                         # the gateway, a head at 128
_alc = dict(look("LY", 168, ALCOVE_CEIL, PAPER))
if LOOK:
    _alc.update(ftex="AJVFD", ctex="AJVKB")                                    # a plank floor under a boarded roof
S(ALCOVE, ALCOVE_Z, _alc, tag=ALCOVE_TAG, special=1024)                        # the alcove: the level's second secret
frame((CUT[2], 1552), (CUT[2], 1616), (1, 0), 151, Q_FLOOR, TQ, "dock")
frame((CUT[0], 1552), (CUT[0], 1616), (-1, 0), 152, Q_FLOOR, TQ, "dock")
gauge((3264, CUT[3]), (3328, CUT[3]))
LIGHTER_TID = 9900
W.lighter(m, LIGHTER_HI, LIGHTER_Y, LIGHTER_LO, LIGHTER_HI, tid=LIGHTER_TID)  # aground at the east end
area("quay", QUAY, 0)
area("cut", CUT, Q_FLOOR)
area("alcove", ALCOVE, ALCOVE_Z)
NOTCHES = [NOTCH_W, NOTCH_E]

# --- the basins' things, the rate -------------------------------------------------------------------------
for tag, b in BASINS.items():
    W.basin(m, tag, b["area"], b["brim"], floor=b["floor"], kind=b["kind"], depth=b["depth"], at=b["at"])
W.rate(m, 224, 192, K_FLOW, FREE, W.FLOAT | W.OVERFLOW, WHEEL_TICS)

# --- the left-handed bath: the swimming bath built again on its own (with its two things more), reflected in
# the panes' plane and put far south, joined to the level by the opening and, at its passage's end, to the secret
# night room (udmf.Map.join); off the automap until the player stands in it. Its water is not a basin of its own:
# it follows the swimming bath's every tic.
SB_SRC = Map()
SB_SRC.align = set(m.align)
SB_SRC.line_hook = make_hook(SB_SRC, set())
swimming_bath(SB_SRC, TSBL, copy=True)
SB_COPY_BOX = lefthand.left_handed(m, SB_SRC, "x", SB_GLASS, SB_SHIFT, hide=True)
W.basin(m, TSBL, BASINS[TSB]["area"], BASINS[TSB]["brim"], floor=BASINS[TSB]["floor"], kind=W.FOLLOW, depth=TSB,
        at=(-704, 320))                     # (the thing only names it: it stands by the swimming bath's own)

# --- the secret night room (PLAN.md, "MAP20: the secret way out built by the player"): at the end of the copy's
# passage, a second pair home, the secret one: the night room of way_pair in PINK's rose, not turned, its way in the
# middle of its south wall (x -1248..-1184 at y -1192: the passage's end, joined to it), two empty frames of plain
# brass in its west and east ends facing each other down the room, each taking any door and naming the other, a grate
# before each, the grates and both recesses one OUTFALL basin of their own (TNS, as TN for the plain night room).
# Both leaves of the Pair hung there, one in each: the room opens onto itself, and the mouths end the level by
# Exit_Secret (AjarHandler.SecretFrame, ComeHome) until a leaf comes down again; the plain way out is not touched. Its carpet is no secret: the
# passage is the level's one (PLAN.md, "One find, one secret"). It is the level's own (things stand in it, which the
# copy may not have), outside the copy's box, and kept off the automap until the player stands in it (its own marker).
SNIGHT = (_copy_x(SB_DOOR[1]) - 128, SB_PASSAGE_END + SB_SHIFT[1])     # its south-west corner, (-1376, -1192)
SNIGHT_BOX = (SNIGHT[0] - ajarmap.DEPTH - ajarmap.STUB, SNIGHT[1], SNIGHT[0] + 320 + ajarmap.DEPTH + ajarmap.STUB,
              SNIGHT[1] + 256)
SECRET_W, SECRET_E = ajarmap.SECRET_PAIR, ajarmap.SECRET_PAIR2         # the west frame (mouth x -1376) and the east (-1056)
SGRATE_W = (SNIGHT[0], SNIGHT[1] + 96, SNIGHT[0] + 32, SNIGHT[1] + 160)        # before the west frame
SGRATE_E = (SNIGHT[0] + 288, SNIGHT[1] + 96, SNIGHT[0] + 320, SNIGHT[1] + 160)  # before the east frame
basin(TNS, 0, kind=W.OUTFALL, at=((SGRATE_W[0] + SGRATE_W[2]) / 2, (SGRATE_W[1] + SGRATE_W[3]) / 2))
BASINS[TNS].update(floor=0, area=2 * 64 * 32)
SNIGHT_SECTORS = range(len(m.sectors), len(m.sectors) + 21)
ajarmap.way_pair(m, *SNIGHT, grate=(TNS, GRATE), frames=(SECRET_W, SECRET_E), mouth=ajarmap.SECRET_MOUTH, rose=True)
assert len(m.sectors) == SNIGHT_SECTORS.stop
W.basin(m, TNS, BASINS[TNS]["area"], BASINS[TNS]["brim"], floor=BASINS[TNS]["floor"], kind=W.OUTFALL,
        at=BASINS[TNS]["at"])
SECRET_MOUTHS = {SECRET_W: (SNIGHT[0], SNIGHT[1] + 128), SECRET_E: (SNIGHT[0] + 320, SNIGHT[1] + 128)}
SBRASS = {n: dict(basin=TNS, sill=0, place="snight") for n in SECRET_MOUTHS}     # (the measure's)
SNIGHT_IN = ((SNIGHT[0] + 128, SNIGHT[1]), (SNIGHT[0] + 192, SNIGHT[1]))        # its way in: the passage's end
assert SNIGHT_IN == tuple(sorted((_copy_x(x), SNIGHT[1]) for x in SB_DOOR)), "the way in is not the passage's end"
m.join(*SNIGHT_IN)
m.line(*SNIGHT_IN, dontpegtop=True)     # the room's wall over the passage, from inside, hung from its ceiling (the stars run on)
# off the automap until the player stands in it: seen from the void while the view crosses the opening (a frame of the
# teleporting portal), its lines were sometimes mapped on first coming into the copy (MODE=6, 2026-11-29)
lefthand.hidden(m, SNIGHT_BOX)

# --- the filter house (PLAN.md, "The blank door in MAP20: the filter house", 2026-12-18; built 2026-12-19) -----------
# A part sealed for doors, as MAP08's, MAP17's and MAP29's blanks live in: a blank cut at a frame the level needs loses
# the level, so the house has frames of its own and its door, the BLANK, never leaves it. Water passes where no door does.
# South of the lower yard and east of the boiler house (the ground x 4352..5600, y -1200..864 was free), its north wall the
# yard's south wall (96 thick, y 768..864), and in that wall from the west: the window (glass, the well and the key's
# cell seen through it from the yard), the chamber (a sunk pit at the wall's foot, open to the yard, frame 161 in its
# back wall at its floor, a stair down at its east end; through a culvert west of it, a grating at each end, one basin
# with the well inside: W), the squeeze (the way in, empty hands; the plate FILTER HOUSE over it). Inside:
#   W, the well (the intake's inner end), floor -96, its brim 0: frame 162 in its west wall at its floor; steps out
#     east at any level; found dry. BLUE in 161 fills it to 0 (96 over the sill), GREEN there empties it.
#   F, the clear-water tank, a pit in the floor: 64 deep, found full to its brim 0; frame 163 in its south wall at its
#     floor, steps out at its south-east corner; in its north wall at its floor the cell's pressure door (the level's
#     device: held while the water stands 16 or more over its sill; by USE, not by itself), behind it the cell, its
#     stair up to a landing at 16 by the pane: the key 3 there. Out of the cell at any time by its own steel door on
#     the landing, bolted on the cell's side (ajarmap.bolted: USE from inside, for good), so that nobody is shut in.
#   G, the wash-water tower, a tank stood on the floor: its rim 112, found dry; frame 164 in its south wall at its
#     floor, a stair down inside from its rim, a stair up to the rim outside; the float, its mark 80: held 2 s it opens
#     the cabinet in the house's east wall for good (W.float_gate), a megasphere in it.
# The BLANK leans in the hall. Each basin has its staff gauge; the tower's mark is painted at 80, the tank's gauge ends
# at 64 (the look). No door comes in (the squeeze), and the blank goes out by no way: the measure checks the house's
# edge (fact 25).
TW, TF, TG = 34, 35, 36                 # basins: the intake, the clear-water tank, the wash-water tower
NAMES.update({TW: "W (the filter house's intake)", TF: "F (the clear-water tank)", TG: "G (the wash-water tower)"})
SHORT.update({TW: "W", TF: "F", TG: "G"})
BLANK = 14                              # MAP08's plain BLANK (blank.zs BLANK1: "BLANK" while it is the level's one)
PD_F = PD_K + 2                         # 48 (its lamps 58): the key's cell
CELL_BOLT, CAB_TAG = 70, 71             # the cell's steel door; the cabinet's doors (the float raises them)
W_FLOOR, F_FLOOR, F_BRIM, G_FLOOR, G_BRIM, G_MARK, G_SECONDS = -96, -64, 0, 0, 112, 80, 2
CELL_LAND = 16                          # the cell's landing (the key on it, seen from the yard over the window's sill)
HOUSE = (4432, -176, 5120, 768)         # the house's floor and its basins (the ground south of y 0 free too)
HOUSE_WALL = (HOUSE[0], HOUSE[3], HOUSE[2], LY[1])       # its north wall, the yard's south wall: 96 thick
FH_CEIL = 288
FH = look("FH", 160, FH_CEIL, PAPER)
FH_W = dict(look("FI", 160, FH_CEIL, PAPER), **({"side": "AJVFI"} if LOOK else {}))
FH_F = dict(FH_W)
FH_G = dict(look("FU", 160, FH_CEIL, PAPER), **({"side": "AJVFU"} if LOOK else {}))
FH_RIM = dict(FH_G, **({"ftex": "AJVKR"} if LOOK else {}))
if LOOK:
    FH["side"] = "AJVFI"                # a step down from the floor into a basin: its plate
FH_CELL = dict(look("FH", 140, 144, PAPER))
basin(TW, 0, at=(4640, 704))      # (its buoy off the line from the window to the key)
basin(TF, F_BRIM, depth=F_BRIM - F_FLOOR, at=(4544, 240))
basin(TG, G_BRIM, at=(5040, 240))
HOUSE_FIRST = len(m.sectors)
# the north wall: the window, the chamber and its culvert, the squeeze
WINDOW = (4464, HOUSE_WALL[1], 4592, HOUSE_WALL[3])
m.sector(rect(*WINDOW), floor=16, ceil=160, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for _y in (WINDOW[1], WINDOW[3]):
    m.line((WINDOW[0], _y), (WINDOW[2], _y), **GLASS)
CHAMBER = (4656, 800, 4768, HOUSE_WALL[3])                # its pit, floor -96; its stair east of it, up to the yard
CHAMBER_STAIR = (CHAMBER[2], CHAMBER[1], CHAMBER[2] + 64, CHAMBER[3])
_ch = dict(look("LY", 200, 96, PAPER))
if LOOK:
    _ch.update(ftex="AJVFK", ctex="AJVKO", side="AJVYD")
S(CHAMBER, W_FLOOR, _ch, tag=TW)
stairs((CHAMBER_STAIR[0], CHAMBER[1]), (CHAMBER_STAIR[0], CHAMBER[3]), (1, 0), W_FLOOR, -W_FLOOR, 4, 16, _ch, ceil=96, tag=TW)
# the culvert: from the chamber's west wall to the well's north wall, 48 high (nobody stands in it), a grating at each
# end (brass bars: water through, nobody). West of the chamber, not under frame 161's recess: a sector there reaching
# behind 161's portal line would be drawn into the view through the door whose far side is 161 on his GLES
# (tools/portalcheck.py; a leaf of the Pair hung in 161, its twin elsewhere)
CULVERT = (CHAMBER[0] - 32, HOUSE_WALL[1], CHAMBER[0], CHAMBER[1] + 32)
S(CULVERT, W_FLOOR, dict(light=140, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF", ceil=W_FLOOR + 48), tag=TW)
_grate = dict(mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True)
m.line((CULVERT[0], CULVERT[1]), (CULVERT[2], CULVERT[1]), **_grate)
m.line((CULVERT[2], CHAMBER[1]), (CULVERT[2], CULVERT[3]), **_grate)
FH_SQUEEZE = ((4880, HOUSE_WALL[3]), (4928, HOUSE_WALL[3]))
squeeze(*FH_SQUEEZE, (0, -1), 0, thick=HOUSE_WALL[3] - HOUSE_WALL[1])
HOUSE_SQUEEZE_SECTOR = len(m.sectors) - 1
# the well W and its steps; the pane and the cell behind it; the tank F; the tower G
WELL = (HOUSE[0], 672, 4688, HOUSE[3])
WELL_STAIR = (WELL[2], WELL[1], WELL[2] + 96, WELL[1] + 48)
S(WELL, W_FLOOR, FH_W, tag=TW)
stairs((WELL_STAIR[0], WELL_STAIR[1]), (WELL_STAIR[0], WELL_STAIR[3]), (1, 0), W_FLOOR, -W_FLOOR, 4, 24, FH_W, tag=TW)
PANE = (4464, WELL[1] - 16, 4592, WELL[1])          # (16 deep: nobody stands between its glasses)
m.sector(rect(*PANE), floor=0, ceil=128, light=170, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for _y in (PANE[1], PANE[3]):
    m.line((PANE[0], _y), (PANE[2], _y), **GLASS)
F_BOX = (HOUSE[0], -128, 4656, 416)
F_STAIR = (F_BOX[2], F_BOX[1], F_BOX[2] + 64, F_BOX[1] + 64)
CELL = (4464, F_BOX[3] + 32, 4592, PANE[1])               # behind the pressure door: its foot, its stair, the landing
S((CELL[0], CELL[1], CELL[2], CELL[1] + 32), F_FLOOR, FH_CELL)
stairs((CELL[0], CELL[1] + 32), (CELL[2], CELL[1] + 32), (0, 1), F_FLOOR, CELL_LAND - F_FLOOR, 4, 16, FH_CELL, ceil=144)
CELL_LANDING = (CELL[0], CELL[1] + 96, CELL[2], CELL[3])
S(CELL_LANDING, CELL_LAND, FH_CELL)
S(F_BOX, F_FLOOR, FH_F, tag=TF)
stairs((F_STAIR[0], F_STAIR[1]), (F_STAIR[0], F_STAIR[3]), (1, 0), F_FLOOR, F_BRIM - F_FLOOR, 4, 16, FH_F, tag=TF)
pressure((4496, F_BOX[3]), (4560, F_BOX[3]), (0, 1), F_FLOOR, PD_F, (TF, 0))
CELL_DOOR = ((CELL[2] + 16, 560), (CELL[2] + 16, 624))     # the cell's own steel door, from its landing to the hall
ajarmap.bolted(m, *CELL_DOOR, (-1, 0), CELL_LAND, CELL_BOLT, thick=16)
m.line((CELL[2], 560), (CELL[2], 624), playeruseback=True)  # (USE from the landing, whichever side the line's front is)
G_BOX = (4880, HOUSE[1], HOUSE[2], 512)                    # the tower with its rim
G_RIM_N = (G_BOX[0], 464, G_BOX[2], G_BOX[3])               # its north rim, a landing 48 deep at the rim's height
G_RIM_W = (G_BOX[0], G_BOX[1], G_BOX[0] + 16, G_RIM_N[1])
G_IN_STAIR = (G_RIM_W[2], G_RIM_N[1] - 7 * 16, G_RIM_W[2] + 64, G_RIM_N[1])
G_OUT_STAIR = (G_BOX[0], G_BOX[3], G_BOX[0] + 64, G_BOX[3] + 7 * 24)
S(G_RIM_N, G_BRIM, FH_RIM)
S(G_RIM_W, G_BRIM, FH_RIM)
S((G_IN_STAIR[2], G_BOX[1], G_BOX[2], G_RIM_N[1]), G_FLOOR, FH_G, tag=TG)
S((G_RIM_W[2], G_BOX[1], G_IN_STAIR[2], G_IN_STAIR[1]), G_FLOOR, FH_G, tag=TG)
stairs((G_IN_STAIR[0], G_IN_STAIR[3]), (G_IN_STAIR[2], G_IN_STAIR[3]), (0, -1), G_BRIM, G_FLOOR - G_BRIM, 7, 16, FH_G,
       tag=TG)
stairs((G_OUT_STAIR[0], G_OUT_STAIR[3]), (G_OUT_STAIR[2], G_OUT_STAIR[3]), (0, -1), 0, G_BRIM, 7, 24, FH_G)
# the cabinet in the east wall (the float opens its doors: their ceiling goes up to 112) and its closet
CABINET = (HOUSE[2], 560, HOUSE[2] + 8, 656)
CLOSET = (CABINET[2], CABINET[1], CABINET[2] + 48, CABINET[3])
m.sector(rect(*CABINET), floor=0, ceil=0, light=160, wall=FH.get("wall", "AJWALL"), ftex="FLAT20", ctex="FLAT20",
         id=CAB_TAG)
S(CLOSET, 16, dict(look("FH", 150, 112, PAPER), **({"ftex": "AJVFD", "ctex": "AJVFD"} if LOOK else {})))
for _y in (CABINET[1], CABINET[3]):
    m.line((CABINET[0], _y), (CABINET[2], _y), mid="AJTRIM", dontpegbottom=True)
# the hall: the house's floor round all of it
HOUSE_HOLES = [F_BOX, F_STAIR, (HOUSE[0], HOUSE[1], F_STAIR[2], F_BOX[1]), (HOUSE[0], F_BOX[3], CELL[2] + 16, WELL[1]), (HOUSE[0], WELL[1], WELL_STAIR[2], HOUSE[3]),
               G_BOX, (G_OUT_STAIR[0], G_OUT_STAIR[1], G_OUT_STAIR[2], G_OUT_STAIR[3])]
CD.fit(HOUSE, [], HOUSE_HOLES, floor=0, **FH)
FH_HALL = (F_STAIR[2], HOUSE[1] + 64, G_BOX[0], 672)        # where things stand (its spine, between F and G)
area("house", FH_HALL, 0)
# the frames: 161 in the chamber's back wall (a frame of the lower yard), 162..164 the house's own
frame((CHAMBER[2] - 64, CHAMBER[1]), (CHAMBER[2], CHAMBER[1]), (0, -1), 161, W_FLOOR, TW, "ly")   # (the culvert west of the chamber)
HFRAMES = {}            # the house's frames: no door but the blank ever hangs in them (the measure's)


def hframe(a, b, out, n, sill, tag):
    ajarmap.recess(m, a, b, out, sill, n, far_id(BLUE), tag=tag, stub_dry=True)
    HFRAMES[n] = dict(basin=tag, sill=sill, place="house", mouth=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), out=out)
    AVOID.append(front(a, b, out))


hframe((WELL[0], 752), (WELL[0], 688), (-1, 0), 162, W_FLOOR, TW)
hframe((4528, F_BOX[1]), (4592, F_BOX[1]), (0, -1), 163, F_FLOOR, TF)
hframe((5024, G_BOX[1]), (5088, G_BOX[1]), (0, -1), 164, G_FLOOR, TG)
W.float_gate(m, 5040, 160, TG, G_MARK, CAB_TAG, G_SECONDS, words=1)
HOUSE_LAST = len(m.sectors)
for _t in (TW, TF, TG):                                     # (the level's other basins' things are placed above)
    _b = BASINS[_t]
    W.basin(m, _t, _b["area"], _b["brim"], floor=_b["floor"], kind=_b["kind"], depth=_b["depth"], at=_b["at"])
# the staff gauges: W's on the well's north wall between the window and the culvert, F's on its west wall, G's on its
# east wall (the look paints its own, with the tank's ending at 64 and the tower's mark at 80: below)
W_GAUGE = ((CULVERT[0], HOUSE[3]), (WINDOW[2], HOUSE[3]))
F_GAUGE = ((HOUSE[0], 192), (HOUSE[0], 256))
G_GAUGE = ((HOUSE[2], 256), (HOUSE[2], 192))
if not LOOK:
    for _g in (W_GAUGE, F_GAUGE, G_GAUGE):
        gauge(*_g)

# =================================================================================================
# THE DOORS
# =================================================================================================
ajarmap.door(m, BLUE, 672, 160, angle=0)                                       # BLUE leans by the plunge
ajarmap.door(m, GREEN, 2208, 384, angle=180)                                   # GREEN in the pump house
ajarmap.pair(m, TEAL, (2624, 352, 90), (2944, 288, 90))                        # both TEAL leaves on C's floor
for x, y in ((672, 160), (2208, 384), (2624, 352), (2944, 288)):
    TAKEN.append((x, y, 40))


# =================================================================================================
# THE LOOK: the walls at their heights, the pictures and the plates (PLAN.md, "Look: MAP20, Municipal")
# =================================================================================================
wall_tex("AJVCR", CHANGE["ceil"], CHANGE["ceil"], "tiled", floor=0)
wall_tex("AJVCU", UPPER["ceil"] - LANDING, UPPER["ceil"], "tiled", floor=LANDING)
wall_tex("AJVCS", UPPER["ceil"], UPPER["ceil"], "tiled", floor=0)              # the back stair's (2026-12-17)
wall_tex("AJVPL", BATH["ceil"], BATH["ceil"], "plunge", brim=BASINS[TP]["brim"], step=64)
wall_tex("AJVEC", CORR["ceil"] - PH_Z, CORR["ceil"], "engine", dados=(LEDGE, PH_Z))
wall_tex("AJVPH", 288, PH_Z + 288, "pumps", floor=PH_Z)
wall_tex("AJVPA", 160 - C_FLOOR, 160, "engine", dados=(C_FLOOR,))
wall_tex("AJVCH", HALL["ceil"] - C_FLOOR, HALL["ceil"], "hall", tide=C_FOUND)
wall_tex("AJVBH", BOIL["ceil"], BOIL["ceil"], "boiler")
wall_tex("AJVTK", BOIL["ceil"], BOIL["ceil"], "tank", rim=T_BRIM)
wall_tex("AJVYD", YARD["ceil"] - L_FLOOR, YARD["ceil"], "yard", floor=0)              # (down to L's floor: the stair into L)
wall_tex("AJVYU", UPYARD["ceil"] - U_FLOOR, UPYARD["ceil"], "yard", floor=UY_Z)        # (down to U's floor: the stair into U)
wall_tex("AJVTW", UPYARD["ceil"] - UY_Z, UPYARD["ceil"], "tower", floor=UY_Z)
wall_tex("AJVTN", 128, 128, "yard", floor=0)
wall_tex("AJVOV", 256, 256, "vault", tide=64)
wall_tex("AJVRS", 448 - UY_Z, 448, "reservoir", water=BASINS[TR]["floor"] + BASINS[TR]["depth"])
wall_tex("AJVKS", KL["ceil"], KL["ceil"], "stone", stain=K_BRIM)
wall_tex("AJVBU", KL["ceil"], KL["ceil"], "stone", stain=None)
wall_tex("AJVWL", WH["ceil"] - L_FLOOR, WH["ceil"], "stone", stain=L_BRIM)
wall_tex("AJVWU", WH["ceil"] - L_FLOOR, WH["ceil"], "stone", stain=U_BRIM)           # (the crest's side, down the spillway)
wall_tex("AJVWT", WH["ceil"] - L_FLOOR, WH["ceil"], "timber", top=CREST + 32)
wall_tex("AJVFN", 80, FENDER_TOP, "fender", face=FENDER, water=Q_BRIM)               # the coal dock's fender posts


def pieces(a, b, spec):
    """In the look: the wall from a towards b in pieces (length, Doom texture); a texture None is the room's."""
    if not LOOK:
        return
    n = (abs(b[0] - a[0]) + abs(b[1] - a[1]))
    d = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
    p = a
    for ln, tex in spec:
        q = (p[0] + round(d[0] * ln), p[1] + round(d[1] * ln))
        m.cut(p, q)
        if tex:
            m.line(p, q, mid=tex)
            DOOM.add(tex)
        p = q
    assert p == b, (a, b, p)


# stage 1, the baths: the changing room's lockers, rules and clock; the plates; P's high water at 224
hang(m, (64, 0), (192, 0), (0, -1), "lockers", "AJVCR", first=1)
hang(m, (256, 0), (384, 0), (0, -1), "lockers", "AJVCR", first=9)
hang(m, (128, 384), (320, 384), (0, 1), "rules", "AJVCR")
hang(m, (320, 384), (384, 384), (0, 1), "clock", "AJVCR")
named((0, 128), (0, 192), (-1, 0), "AJVCR", ("SWIMMING", "BATH"), 96)
hang(m, (448, 96), (448, 160), (1, 0), "plate", "AJVCR", words=("PLUNGE",), at=100, arrow=1)
P_HIGH = "BLUE in 102"          # the measure's run whose level the plaque marks: P at 224 (BLUE's 96 over 102's sill)
hang(m, (1120, 32), (1120, 96), (1, 0), "plaque", "AJVPL", level=P_HIGH, year=1928)
named((1120, 608), (1120, 672), (1, 0), "AJVCU", ("PUMPS",), LANDING + 96)
# stage 2, the engine house
named((1728, 160), (1728, 288), (1, 0), "AJVEC", ("PUMPS",), PH_Z + 96)
named((1760, 160), (1760, 288), (-1, 0), "AJVPH", ("PLUNGE",), PH_Z + 96)
named((2272, 672), (2272, 736), (1, 0), "AJVPH", ("COOLING", "HALL"), PH_Z + 96)
named((2304, 672), (2304, 736), (-1, 0), "AJVCH", ("PUMPS",), PH_Z + 96)
C_HIGH = "GREEN in 111"         # C as found: at C_FOUND (96), its tide line
hang(m, (3008, 0), (3072, 0), (0, -1), "plaque", "AJVCH", level=C_HIGH, year=1936)
named((3648, -32), (3712, -32), (0, 1), "AJVPA", ("BOILERS",), 96)
# stage 3, the boiler house: the boilers' fronts, the section drawing (the hint for the pipe), the plates
named((3648, 0), (3712, 0), (0, -1), "AJVBH", ("COOLING", "HALL"), 96)
named((3584, 384), (3584, 448), (-1, 0), "AJVBH", ("COOLING", "HALL"), WALK + 160)
hang(m, (3776, 0), (4160, 0), (0, -1), "boilers", "AJVBH")
SECTION = (4352, 32), (4352, 352)
hang(m, *SECTION, (1, 0), "section", "AJVBH")
# stage 4, the yards and the lock
named((3648, 1856), (3696, 1856), (0, 1), "AJVYD", ("YARD",), 64)
named((3632, 2272), (3712, 2272), (0, 1), "AJVBU", ("YARD",), UY_Z + 128)
hang(m, (4032, 1856), (4096, 1856), (0, 1), "plate", "AJVYD", words=("LOCK",), at=100, arrow=-1)
K_HIGH = ("then BLUE in 133", "BLUE in 131 (alone)")    # K at 184 and at 96: the flood marks by the sill
hang(m, (4096, 1920), (4160, 1920), (0, -1), "flood", "AJVKS", levels=K_HIGH, years=(1947, 1911))
named((4480, 1856), (4608, 1856), (0, 1), "AJVYD", ("WHEEL HOUSE",), 448)
named((4480, 2304), (4608, 2304), (0, -1), "AJVYU", ("WHEEL HOUSE",), 448)
hang(m, (5184, 1216), (5184, 1280), (1, 0), "plate", "AJVYD", words=("MACHINE", "HALL"), at=100, arrow=-1)
named((LY[0], DOCK_GATE[1]), (LY[0], DOCK_GATE[3]), (-1, 0), "AJVYD", ("COAL DOCK",), 128)     # over the dock's gateway
# the outfall's glass as a culvert's mouth in the lower yard, the reservoir's in the water tower's foot
hang(m, (5184, 1600), (5184, 1728), (1, 0), "culvert", "AJVYD", part="upper", words=("OUTFALL",), head=168)
if LOOK:
    m.line((5184, 1600), (5184, 1728), lower="AJVYD")
    m.line((5184, UY[1]), (5184, 2720), mid="AJVTW")
    m.line((5184, 2848), (5184, UY[3]), mid="AJVTW")
    m.line((5184, 2720), (5184, 2848), lower="AJVTW")
hang(m, (5184, 2720), (5184, 2848), (1, 0), "tower", "AJVTW", part="upper", words=("RESERVOIR",), head=UY_Z + 168)
# stage 5, the wheel house: L's high water at -4, the patent office's answer
L_HIGH = "BLUE in 109"          # L at its brim, -4
hang(m, (4800, 1920), (4864, 1920), (0, -1), "plaque", "AJVWL", level=L_HIGH, year=1953)
hang(m, (4544, 2080), (4672, 2080), (0, 1), "patent", "AJVWL")
# stage 6: Doom leaks in. The tunnel's brick ends at the seam (a plate says so), then SUPPORT3 ribs and marble;
# the cells are Doom's stone with a demon's face; the machine hall is a Doom room; the exit door is Doom's (behind
# it, our night room)
hang(m, (SEAM - 64, TUNNEL[3]), (SEAM, TUNNEL[3]), (0, 1), "seam", "AJVTN")
for _y in (TUNNEL[1], TUNNEL[3]):
    pieces((SEAM, _y), (TUNNEL[2], _y), [(32, "SUPPORT3"), (64, None), (32, "SUPPORT3"), (64, None)])
pieces((CELL_B[0] + 40, CELL_B[1]), (CELL_B[0] + 168, CELL_B[1]), [(128, "MARBFACE")])
for _y in (MH[1], MH[3]):
    pieces((MH[0], _y), (MH[2], _y), [(64, "SUPPORT3"), (64, None), (64, None), (64, "SUPPORT3"), (64, None), (64, None),
                                      (64, "SUPPORT3")])
for _ya, _yb in ((MH[1], TUNNEL[1]), (MH[3], TUNNEL[3])):
    pieces((MH[0], _ya), (MH[0], _yb), [(64, None), (64, "SUPPORT3"), (64, None)])
for _ya, _yb in ((MH[1], EXIT_MOUTH[0]), (MH[3], EXIT_MOUTH[1])):
    pieces((MH[2], _ya), (MH[2], _yb), [(64, None), (64, "SUPPORT3"), (64, None), (32, "SUPPORT3")])
# the sluice's bolt in the tunnel (2026-11-28), and the same plate with the bolt drawn (its name and D: water.zs,
# AjarSluiceBolt, swaps it in)
BOLT_PIC = hang(m, *BOLT_AT, (0, 1), "bolt", "AJVTN")
if BOLT_PIC:
    PICS[BOLT_PIC + "D"] = dict(PICS[BOLT_PIC], drawn=True)
# the filter house (2026-12-19): its walls (the boiler house's brick; the tanks' riveted plate to their brims, 0 and the
# tower's 112); FILTER HOUSE over its squeeze from the yard and YARD over it from inside; the staff gauges, the tank's
# ending at 64 over its floor and the tower's with the float's mark at 80; the cabinet's doors on its east wall
wall_tex("AJVFH", FH_CEIL - W_FLOOR, FH_CEIL, "boiler")
wall_tex("AJVFI", FH_CEIL - W_FLOOR, FH_CEIL, "tank", rim=0)
wall_tex("AJVFU", FH_CEIL - W_FLOOR, FH_CEIL, "tank", rim=G_BRIM)
named(*FH_SQUEEZE, (0, -1), "AJVYD", ("FILTER", "HOUSE"), 64)
named((FH_SQUEEZE[0][0], HOUSE[3]), (FH_SQUEEZE[1][0], HOUSE[3]), (0, 1), "AJVFH", ("YARD",), 64)
hang(m, *W_GAUGE, (0, 1), "staff", "AJVFI", floor=W_FLOOR, top=0)
hang(m, *F_GAUGE, (-1, 0), "staff", "AJVFI", floor=F_FLOOR, top=F_BRIM)
hang(m, *G_GAUGE, (1, 0), "staff", "AJVFU", floor=G_FLOOR, top=G_BRIM, mark=G_MARK)
hang(m, (CABINET[0], CABINET[3]), (CABINET[0], CABINET[1]), (1, 0), "cabinet", "AJVFH", part="upper", top=112)
m.line((CABINET[0], CABINET[3]), (CABINET[0], CABINET[1]), dontpegtop=True)  # (the picture stays as the doors go up)


# =================================================================================================
# THE FIGHTS AND WHAT IS PICKED UP (MAP19's weapons in MAP19's order; what walks drowns)
# =================================================================================================
area("l", (4416, 1920, 5120, 2080), L_FLOOR)
area("u", (4416, 2144, 4800, 2240), U_FLOOR)
area("cella", CELL_A, C_FLOOR)
area("cellb", CELL_B, C_FLOOR)
OBST = {"ly": LY_OBST}
NOROOM = []


def halton(i, b):
    f, r = 1, 0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


def spot(name, r=20):
    """A free place for a thing of radius r in area `name`: off its walls, clear of every other
    thing and of the fronts of frames and doors (a Halton sequence: the same every build)."""
    (x1, y1, x2, y2), _ = AREAS[name]
    obs = OBST.get(name, [])
    mx = min(16, (x2 - x1) / 2 - r - 1)
    my = min(16, (y2 - y1) / 2 - r - 1)
    for k in range(1, 4000):
        x = round((x1 + mx + r + halton(k, 2) * (x2 - x1 - 2 * mx - 2 * r)) / 8) * 8
        y = round((y1 + my + r + halton(k, 3) * (y2 - y1 - 2 * my - 2 * r)) / 8) * 8
        if not (x1 + r < x < x2 - r and y1 + r < y < y2 - r):
            continue
        if any(o[0] - r - 24 < x < o[2] + r + 24 and o[1] - r - 24 < y < o[3] + r + 24 for o in obs):
            continue
        if any(max(abs(x - tx), abs(y - ty)) < r + tr + 8 for tx, ty, tr in TAKEN):
            continue
        if any(math.hypot(x - ax, y - ay) < 80 for ax, ay in AVOID):
            continue
        TAKEN.append((x, y, r))
        return x, y
    NOROOM.append(name)
    return x1 + 64, y1 + 64


R = {CACO: 31, PAIN: 31, MANCUBUS: 48, ARACH: 64, BARON: 24, KNIGHT: 24, DEMON: 30, SPECTRE: 30}
COMPANY = {}            # place -> {kind: count} (the write-up)


def put(name, kind, n, angle=0, skill=None):
    for _ in range(n):
        x, y = spot(name, R.get(kind, 20))
        if skill:
            m.thing(x, y, kind, angle=angle, skill=skill)
        else:
            m.thing(x, y, kind, angle=angle)
    COMPANY.setdefault(name, {})
    COMPANY[name][kind] = COMPANY[name].get(kind, 0) + n


def wambush(name, over, tag, height, kind, n, angle=0, after=0, near=0):
    spots = [spot(name, R.get(kind, 20)) for _ in range(n)]
    W.water_ambush(m, over, tag, height, kind, *spots, angle=angle, after=after, near=near)
    key = f"{name} (water)"
    COMPANY.setdefault(key, {})
    COMPANY[key][kind] = COMPANY[key].get(kind, 0) + n


def ambush(name, cause, kind, n, angle=0, after=0, near=0, arg=0):
    spots = [spot(name, R.get(kind, 20)) for _ in range(n)]
    ajarmap.ambush(m, cause, kind, *spots, angle=angle, after=after, near=near, arg=arg)
    key = f"{name} (ambush)"
    COMPANY.setdefault(key, {})
    COMPANY[key][kind] = COMPANY[key].get(kind, 0) + n


def item(kind, x, y):
    m.thing(x, y, kind)
    TAKEN.append((x, y, 16))


def items(name, kind, n):
    for _ in range(n):
        m.thing(*spot(name, 16), kind)


# what is picked up: the weapons where MAP19 has them in the order of the way (shotgun, chaingun,
# super shotgun, rocket launcher, plasma rifle)
item(2001, 320, 288)                                    # the shotgun: the changing room
item(2002, 1088, 224)                                   # the chaingun: on the ledge, the stage's prize
item(82, 1968, 160)                                     # the super shotgun: the pump house
item(2003, 4160, 448)                                   # the rocket launcher: the boiler house's catwalk
item(2004, 4960, 3008)                                  # the plasma rifle: the upper yard, by the reservoir's glass
item(2018, 640, 736)                                    # green armour: the changing room's upper floor
AMMO = [("cr0", 2008, 3), ("cr0", 2011, 2), ("cr0", 2008, 2), ("cr0", 2012, 1),    # (the bath's: nothing in it) ("p", 2008, 2), ("cr1", 2007, 3),
        ("cr1", 2049, 1), ("cr1", 2012, 1), ("pc", 2007, 1), ("pcn", 2011, 1), ("cr1", 2011, 1), ("ph", 2049, 2), ("ph", 2048, 1),
        ("ph", 2012, 2), ("cwalk", 2049, 2), ("cwalk", 2048, 1), ("cwalkw", 2011, 1), ("ph", 2011, 2), ("bh", 2049, 1),
        ("bh", 2046, 1), ("pass", 2012, 1), ("bh", 2046, 2), ("bh", 2049, 2), ("bh", 2048, 1), ("bh", 2012, 2),
        ("bhw", 2010, 4), ("bhw", 2011, 3), ("ly", 2046, 3), ("ly", 2049, 2), ("ly", 2048, 2), ("ly", 17, 1),
        ("ly", 2012, 3), ("ly", 2047, 3), ("uy", 17, 2), ("uy", 2046, 2), ("uy", 2049, 2), ("uy", 2012, 3),
        ("uy", 2047, 2), ("l", 2049, 1), ("l", 2012, 1), ("tunnel", 2046, 1), ("tunnel", 2012, 1),
        ("mh", 17, 1), ("mh", 2012, 2), ("mh", 2046, 1),
        ("cr1", 2049, 1), ("ph", 2049, 1), ("bh", 2049, 1), ("bhw", 2046, 1), ("ly", 2046, 1), ("ly", 17, 1),
        ("ly", 2048, 1), ("uy", 2048, 1), ("p", 2012, 1), ("pc", 2012, 1), ("bhw", 2012, 1), ("ly", 2012, 1),
        ("uy", 2012, 1), ("bhw", 2019, 1)]
AMMO.append(("ph", 8, 1))                              # a backpack: the pump house
for name, kind, n in AMMO:
    items(name, kind, n)

# the baths: a few to learn on; cacodemons over the water when P first stands over 200
put("cr0", ZOMBIE, 2, angle=270)
put("cr0", ZOMBIE, 3, angle=270)                       # the swimming bath's: nothing may stand in it (the left-handed bath)
put("cr0", SERGEANT, 1, angle=270)
put("p", IMP, 3, angle=180)
put("p", SERGEANT, 2, angle=180)
put("cr1", IMP, 4, angle=0)
put("cr1", CHAINGUNNER, 2, angle=0)
put("cr1", SERGEANT, 2, angle=0)
wambush("p", True, TP, 200, CACO, 3, angle=180)
# the pump corridor and the pump house: the fight for GREEN
put("pc", SERGEANT, 2, angle=180)
put("pcn", SERGEANT, 1, angle=270)
put("pcn", IMP, 2, angle=270)
put("ph", IMP, 6, angle=180)
put("ph", DEMON, 3, angle=180)
put("ph", SPECTRE, 2, angle=180)
put("ph", CHAINGUNNER, 2, angle=180)
put("ph", REVENANT, 1, angle=180)
ambush("ph", 10 + GREEN, IMP, 4, angle=180, after=2)
ambush("ph", 10 + GREEN, KNIGHT, 2, angle=180, after=4)
# the cooling hall: revenants and imps on the walkway while it is full; the cells
put("cwalk", REVENANT, 2, angle=270)
put("cwalke", REVENANT, 1, angle=180)
put("cwalk", IMP, 4, angle=270)
put("cwalkw", IMP, 3, angle=0)
put("cella", DEMON, 3, angle=90)
put("cella", KNIGHT, 2, angle=90)
put("cellb", DEMON, 3, angle=90)
put("cellb", KNIGHT, 2, angle=90)
put("cellb", BARON, 1, angle=90)
wambush("cwalke", False, TC, C_FLOOR + 8, IMP, 2, angle=180, after=3)
wambush("cwalk", False, TC, C_FLOOR + 8, IMP, 2, angle=270, after=3)          # when C is first dry: the walkway's second lot
# the passage and the boiler house: chaingunners on the catwalk, company when the float trips
put("pass", ZOMBIE, 4, angle=0)
put("pass", SPECTRE, 2, angle=180)
put("catwalk", CHAINGUNNER, 2, angle=180)
put("bhw", CHAINGUNNER, 2, angle=0)
put("bh", IMP, 4, angle=90)
put("bh", KNIGHT, 2, angle=90)
put("bhw", REVENANT, 2, angle=0)
wambush("bh", True, TT, FLOAT_MARK, CACO, 3, angle=90, after=1)
wambush("bhw", True, TT, FLOAT_MARK, IMP, 4, angle=0, after=2)
# the lower yard: the big open fight
put("ly", MANCUBUS, 2, angle=270)
put("ly", ARACH, 2, angle=270)
put("ly", CACO, 3, angle=270)
put("ly", PAIN, 1, angle=270)
put("ly", IMP, 6, angle=270)
put("ly", SERGEANT, 4, angle=270)
put("ly", CHAINGUNNER, 2, angle=270)
put("ly", REVENANT, 2, angle=270)
# the lock: lost souls and cacodemons at the sill when K first stands over 150
wambush("uy", True, TK, 150, SOUL, 6, angle=270)
wambush("uy", True, TK, 150, CACO, 2, angle=270, after=2)
# the upper yard: an arch-vile and its court
put("uy", VILE, 1, angle=270)
put("uy", KNIGHT, 3, angle=270)
put("uy", REVENANT, 2, angle=270)
put("uy", IMP, 4, angle=270)
put("uy", CHAINGUNNER, 2, angle=270)
put("uy", MANCUBUS, 1, angle=270)
# the wheel house
put("l", IMP, 3, angle=90)
put("u", SERGEANT, 2, angle=270)
# behind the sluice: what it lets out when the wheel first turns (the tunnel's); the machine hall's wait behind the
# inner gate until the bolt raises it
put("tunnel", DEMON, 2, angle=180)
put("mh", DEMON, 1, angle=180)
put("tunnel", IMP, 1, angle=180)
put("mh", IMP, 2, angle=180)
put("mh", KNIGHT, 2, angle=180)
put("mh", BARON, 1, angle=180)
put("mh", REVENANT, 2, angle=180)
put("mh", CHAINGUNNER, 2, angle=180)
# when the first leaf is hung in the night room: company in the machine hall and the tunnel for the walk back for the
# second (PLAN.md, "MAP20: the way out built with the Pair"; AjarAmbush cause 66: a leaf of the Pair first hung in
# either brass frame; BLUE or GREEN there brings nothing, AjarHandler.PairLeafIn). Each holds back until the player is near it and in sight (the exit door shut between: not while he is in
# the night room, which stays empty), facing the way he comes back; thinned by skill as the level's others
PAIR_COMPANY = 66
AVOID.append((EX - 32, sum(EXIT_MOUTH) / 2))           # (nothing before the exit door)
ambush("mh", PAIR_COMPANY, KNIGHT, 2, angle=0, near=640, arg=BRASS_S)
ambush("mh", PAIR_COMPANY, REVENANT, 2, angle=0, near=640, arg=BRASS_S)
ambush("mh", PAIR_COMPANY, CHAINGUNNER, 2, angle=0, near=640, arg=BRASS_S)
ambush("mh", PAIR_COMPANY, IMP, 3, angle=0, near=640, arg=BRASS_S)
ambush("mh", PAIR_COMPANY, CACO, 2, angle=0, after=4, near=640, arg=BRASS_S)
ambush("mh", PAIR_COMPANY, DEMON, 2, angle=0, near=640, arg=BRASS_S)
# the tunnel is full (128 wide, its things, the sluice's and the bolt's fronts): its company comes where the
# tunnel's own monsters stood (they came out when the wheel first turned; one still there is waited for)
for _t in [t for t in m.things if t["type"] in (DEMON, IMP) and TUNNEL[0] < t["x"] < TUNNEL[2] and TUNNEL[1] < t["y"] < TUNNEL[3]]:
    _kind = SPECTRE if _t["type"] == DEMON else IMP
    ajarmap.ambush(m, PAIR_COMPANY, _kind, (_t["x"], _t["y"]), angle=0, near=384, arg=BRASS_S)
    COMPANY.setdefault("tunnel (ambush)", {})
    COMPANY["tunnel (ambush)"][_kind] = COMPANY["tunnel (ambush)"].get(_kind, 0) + 1

# the coal dock (2026-12-02): a few on the quay to clear, facing the gateway; when Q first stands at or over -20 (the
# first water) cacodemons and lost souls over the cut (a water ambush); ammunition on the quay; the alcove's secret.
# Placed after everything else, so that nothing placed before moves
OBST["quay"] = NOTCHES
TAKEN.append((LIGHTER_HI, LIGHTER_Y, LIGHTER_R))      # (the float at load)
put("quay", IMP, 3, angle=0)
put("quay", SERGEANT, 2, angle=0)
Q_AMBUSH = -20
wambush("cut", True, TQ, Q_AMBUSH, CACO, 2, angle=270)
wambush("cut", True, TQ, Q_AMBUSH, SOUL, 3, angle=270, after=1)
DOCK_AMMO = [("quay", 2049, 2), ("quay", 2046, 2), ("quay", 17, 1), ("quay", 2048, 1), ("quay", 2012, 1)]
for name, kind, n in DOCK_AMMO:
    items(name, kind, n)
item(2013, ALCOVE[0] + 24, ALCOVE[3] - 40)              # the alcove: a soulsphere, a box of rockets, a backpack
item(2046, ALCOVE[2] - 24, ALCOVE[3] - 40)
item(8, (ALCOVE[0] + ALCOVE[2]) // 2, ALCOVE[1] + 48)

# where the tests stand the player (map20.zs: MapSpot tids)
TEST_SPOTS = {}


def test_spot(tid, x, y, angle):
    TEST_SPOTS[tid] = (x, y, angle)
    m.thing(x, y, MAPSPOT, id=tid, angle=angle)


for n, fr in FRAMES.items():                            # 1000 + n: before frame n, facing it
    (x, y), o = fr["mouth"], fr["out"]
    test_spot(1000 + n, x - o[0] * 40, y - o[1] * 40, round(math.degrees(math.atan2(o[1], o[0]))) % 360)
VIEWS = {2001: (520, 480, 315), 2002: (2336, 736, 315), 2003: (2976, 200, 270), 2004: (3900, 640, 0),
         2005: (4200, 448, 90), 2006: (3648, 900, 0), 2007: (4032, 2280, 270), 2008: (4544, 2288, 270),
         2009: (4900, 1312, 0), 2010: (-200, 300, 180), 2011: (1088, 224, 0), 2012: (832, 640, 270),
         2013: (5300, 1312, 0), 2014: (4032, 2340, 270), 2015: (4000, 1820, 90), 2016: (2000, 400, 0),
         2017: (3300, -448, 0), 2018: (3296, 416, 0), 2019: (3560, 416, 180), 2020: (416, 64, 0),
         2021: (2944, 64, 270), 2022: (4064, 704, 0),
         # the look's (PLAN.md, "Look: MAP20"): the plaques P, C, K, L; the section drawing; the cells' demon;
         # the tunnel's seam; the exit door
         2023: (700, 64, 0), 2024: (3040, 680, 270), 2025: (4100, 2150, 270), 2026: (4832, 2040, 270),
         2027: (3950, 192, 0), 2028: (3320, -230, 270), 2029: (5280, 1280, 30), 2030: (5850, 1312, 0)}
for tid, (x, y, a) in VIEWS.items():
    test_spot(tid, x, y, a)
for _n, (_x, _y) in BRASS_MOUTH.items():               # 1000 + n: before the brass frame n, facing it
    test_spot(1000 + _n, _x, _y + (40 if _n == BRASS_S else -40), 270 if _n == BRASS_S else 90)
test_spot(2031, (BOLT_AT[0][0] + BOLT_AT[1][0]) // 2, BOLT_AT[0][1] - 44, 90)     # before the bolt, facing it
for _n, (_x, _y) in SECRET_MOUTHS.items():             # 1000 + n: before the secret night room's frame n, facing it
    test_spot(1000 + _n, _x + (40 if _n == SECRET_W else -40), _y, 180 if _n == SECRET_W else 0)


# =================================================================================================
# THE MEASURE: the lab's rule of flow written again (water.zs, AjarWaterHandler: Links, Spills,
# Apply), run to rest for every hanging the plan names; the four facts of "nothing can be lost"
# =================================================================================================
TIC = 35


def _frame(n):
    """A frame of the measure's: a door's frame, the filter house's, a brass frame of the night room or of the secret
    one."""
    return FRAMES.get(n) or HFRAMES.get(n) or BRASS.get(n) or SBRASS[n]


class Flow:
    """The water of the level, as water.zs keeps it, one tic at a time."""

    def __init__(self, levels=None, k=K_FLOW, overflow=True):
        self.k, self.overflow = k, overflow
        self.w = {}
        for tag, b in BASINS.items():
            if b["kind"] == W.OUTFALL:
                self.w[tag] = b["floor"] - 32
            else:
                self.w[tag] = min(max(b["floor"] + b["depth"], b["floor"]), b["brim"])
        self.w.update(levels or {})
        self.links = []             # (basin a, sill a, basin b, sill b)
        self.turning = 0            # tics the spill has stayed over WHEEL_FLOW
        self.spill = 0

    def fixed(self, t):
        return BASINS[t]["kind"] != W.NORMAL

    def hang(self, door, n, twin=None):
        """`door` hung in frame n: BLUE, GREEN (to their far sides), a TEAL leaf (`twin`: the frame its twin hangs
        in) or the BLANK (`twin`: the frame it is cut at, its far side: blank.zs, B4)."""
        f = _frame(n)
        if door in (TEAL, BLANK):
            g = _frame(twin)
            self.links.append((f["basin"], f["sill"], g["basin"], g["sill"]))
        else:
            g = FARS[door]
            self.links.append((f["basin"], f["sill"], g["basin"], g["sill"]))
        return self

    def take(self, n):
        f = _frame(n)
        s = f["sill"], f["basin"]
        self.links = [l for l in self.links if (l[1], l[0]) != s and (l[3], l[2]) != s]
        return self

    def q(self, a, sa, b, sb):
        w = self.w
        sign = 1
        ha, hb = w[a] - sa, w[b] - sb
        if ha < hb:
            a, b, sa, sb, ha, hb, sign = b, a, sb, sa, hb, ha, -1
        if ha <= 0:
            return 0
        q = (self.k * FREE if hb <= 0 else self.k) * (ha - max(hb, 0))
        ia = 0 if self.fixed(a) else 1 / BASINS[a]["area"]
        ib = 0 if self.fixed(b) else 1 / BASINS[b]["area"]
        if ia + ib > 0:
            q = min(q, (ha - hb) / (ia + ib))
        if not self.fixed(a):
            q = min(q, ha * BASINS[a]["area"])
        if not self.fixed(b) and not self.overflow:
            q = min(q, (BASINS[b]["brim"] - w[b]) * BASINS[b]["area"])
        return max(q, 0) * sign

    def move(self, a, b, q):
        for t, d in ((a, -q), (b, q)):
            if not self.fixed(t):
                bb = BASINS[t]
                self.w[t] = min(max(self.w[t] + d / bb["area"], bb["floor"]), bb["brim"])

    def tic(self):
        qs = [(a, b, self.q(a, sa, b, sb)) for a, sa, b, sb in self.links]
        over = self.w[TU] - CREST
        s = self.k * over if over > 0 else 0          # K_WEIR is the level's K
        s = min(s, max(over, 0) * BASINS[TU]["area"])
        if not self.overflow:
            s = min(s, (BASINS[TL]["brim"] - self.w[TL]) * BASINS[TL]["area"])
        self.spill = max(s, 0)
        for a, b, q in qs:
            self.move(a, b, q)
        self.move(TU, TL, self.spill)
        self.turning = self.turning + 1 if self.spill > 2 * self.k else 0

    def run(self, watch, ok, seconds=120, hold=0):
        """Runs `seconds`; returns (where `watch` rests, seconds until within 1 of it, seconds until
        ok(level) first held `hold` seconds on end and for good (None: never), seconds the wheel
        first counted as turning (None: never))."""
        trace, wheel = [], None
        for t in range(seconds * TIC):
            self.tic()
            trace.append(self.w[watch])
            if wheel is None and self.turning >= WHEEL_TICS:
                wheel = (t + 1) / TIC
        rest = trace[-1]
        settle = 0
        for i in range(len(trace) - 1, -1, -1):
            if abs(trace[i] - rest) > 1:
                settle = (i + 1) / TIC
                break
        at = None
        if ok(rest):
            i = len(trace)
            while i > 0 and ok(trace[i - 1]):
                i -= 1
            at = i / TIC + hold
        return rest, settle, at, wheel


def _found():
    return Flow()


# Each named hanging: (what it is, what is hung, the basin to read, what it is for and the height
# that must be reached for it (the water no more than REACH under it), meant: True an answer meant
# (must reach), False a wrong one named (must not), None a step (reported only), a wait the level asks for?)
def _runs():
    runs = []
    def add(name, flow, watch, what, need, meant, wait, mark=None, hold=0):
        runs.append(dict(name=name, flow=flow, watch=watch, what=what, need=need, meant=meant, wait=wait, mark=mark,
                         hold=hold))
    add("BLUE in 101", Flow().hang(BLUE, 101), TP, "the ledge (its coaming 232)", COAMING, False, False)
    add("BLUE in 102", Flow().hang(BLUE, 102), TP, "the ledge (its coaming 232)", COAMING, True, True)
    add("GREEN in 111", Flow().hang(GREEN, 111), TC, "E2 opens (under 16 at its sill)", None, None, False)
    add("GREEN in 112", Flow().hang(GREEN, 112), TC, "E2 opens (under 16 at its sill)", None, False, True)
    add("GREEN in 113", Flow().hang(GREEN, 113), TC, "E2 opens (under 16 at its sill)", None, True, True)
    add("BLUE in 121", Flow({TC: C_FLOOR}).hang(BLUE, 121), TT, "the float mark 216, 2 s", None, False, False,
        FLOAT_MARK, FLOAT_SECONDS)
    add("TEAL 113-121, BLUE in 111", Flow().hang(TEAL, 113, 121).hang(TEAL, 121, 113).hang(BLUE, 111), TT,
        "the float mark 216, 2 s", None, True, True, FLOAT_MARK, FLOAT_SECONDS)
    add("TEAL 101-121 from P 224, BLUE in 102", Flow({TP: 224}).hang(TEAL, 101, 121).hang(TEAL, 121, 101).hang(BLUE, 102), TT,
        "the float mark 216, 2 s", None, True, True, FLOAT_MARK, FLOAT_SECONDS)
    add("TEAL 101-121 from P 224, no BLUE", Flow({TP: 224}).hang(TEAL, 101, 121).hang(TEAL, 121, 101), TT,
        "the float mark 216, 2 s", None, False, False, FLOAT_MARK, FLOAT_SECONDS)
    add("BLUE in 131 (alone)", Flow().hang(BLUE, 131), TK, "the sill 192", K_SILL, False, False)
    add("  ... the shelf", Flow().hang(BLUE, 131), TK, "frame 133 on the shelf 88", K_SHELF, True, False)
    add("then BLUE in 133", Flow({TK: 96}).hang(BLUE, 133), TK, "the sill 192", K_SILL, True, True)
    add("BLUE in 141", Flow().hang(BLUE, 141), TSB, "the panes (sills 0)", PANE_SILL, False, False)
    add("BLUE in 142", Flow().hang(BLUE, 142), TSB, "the panes (sills 0)", PANE_SILL, True, True)
    add("BLUE in 109", Flow().hang(BLUE, 109), TL, "L at its brim -4", L_BRIM, True, True)
    add("circle, L full: TEAL 107-108", Flow({TL: L_BRIM}).hang(TEAL, 107, 108).hang(TEAL, 108, 107), TU,
        "the wheel turning", None, True, True)
    add("circle, L dry: TEAL 107-108", Flow().hang(TEAL, 107, 108).hang(TEAL, 108, 107), TU,
        "the wheel turning", None, False, False)
    return runs


def _pair_once(flow):
    """A Pair links once (water.zs: from the leaf in the lower-numbered frame): the runs above
    hang both leaves, so keep one of the two links."""
    seen, keep = set(), []
    for l in flow.links:
        key = frozenset(((l[0], l[1]), (l[2], l[3])))
        if key not in seen:
            seen.add(key)
            keep.append(l)
    flow.links = keep
    return flow


def _maxlevels():
    """The highest each basin can ever stand: through any door, from the reservoir down."""
    top = {t: (b["floor"] + b["depth"] if b["kind"] != W.OUTFALL else b["floor"]) for t, b in BASINS.items()}
    # (any door joins any two frames of the level, but the filter house's (162..164) only one another: the blank)
    sills = [(f["basin"], f["sill"], 0) for f in list(FRAMES.values()) + list(FARS.values())] \
        + [(f["basin"], f["sill"], 1) for f in HFRAMES.values()]
    for _ in range(50):
        for t, b in BASINS.items():
            if b["kind"] != W.NORMAL:
                continue
            best = top[t]
            for a, sa, ga in sills:
                if a != t:
                    continue
                for c, sc, gc in sills:
                    if c != t and gc == ga and top[c] > sc:
                        best = max(best, top[c] - sc + sa)
            if t == TL:
                best = max(best, L_FLOOR)
            top[t] = min(best, b["brim"])
    top[TL] = L_BRIM
    return top


# the ways out of each basin with empty hands, and the levels they are good for (lo, hi): the
# pressure door while it is under HOLD at its sill; a stair that goes on under water out over the
# brim (any level); a ledge or sill while the water is no more than REACH under it
EXITS = {
    TP: [("its pressure door", 0, HOLD), ("the stair to the landing and the gallery's door", 0, 999),
         ("over the coaming to the ledge", COAMING - REACH, 999)],
    TC: [("the stair up to the walkway", C_FLOOR, 999), ("E2", C_FLOOR, C_FLOOR + HOLD)],
    TT: [("the manhole", 0, HOLD), ("its stair up to the rim", 0, 999)],
    TK: [("its pressure door", 0, HOLD), ("the squeeze and the stair behind it", 0, 999),
         ("over the sill", K_SILL - REACH, 999)],
    TL: [("the stair up to the lower yard", L_FLOOR, 999)],
    TU: [("the stair up to the upper yard", U_FLOOR, 999)],
    TSB: [("the steps up to the poolside", -160, 999)],
    TQ: [("the stair notches up to the quay", Q_FLOOR, 999)],
    TW: [("the chamber's stair up to the lower yard", W_FLOOR, 999), ("the well's steps up to the house's floor", W_FLOOR,
                                                                         999)],
    TF: [("its steps up to the house's floor", F_FLOOR, 999),
         ("the cell's pressure door, the cell and its steel door", F_FLOOR, F_FLOOR + HOLD)],
    TG: [("its stair up to the rim", G_FLOOR, 999)],
}

# Where a door can be carried (places, by name; FRAMES[n]["place"]); squeezes are not ways for it.
# A pressure door is: the basin behind it can always be emptied through a frame at its floor (GREEN).
# ("water", basin, level): only while the basin stands at least so high (a swim with the door).
CARRY = [
    ("cr0", "p", None), ("p", "cr0", None), ("p", "p_gal", None), ("p_gal", "p", None),
    ("p_gal", "cr1", None), ("cr1", "p_gal", None),                     # the gallery's door: bolt drawn from the ledge on
    ("cr0", "cr1", None), ("cr1", "cr0", None),                         # the back stair (2026-12-17): the same bolt
    ("p", "ledge", (TP, COAMING - REACH)), ("ledge", "p", None),
    ("ledge", "pc", None), ("pc", "ledge", None), ("cr1", "pc", None), ("pc", "cr1", None),
    ("pc", "ph", None), ("ph", "pc", None), ("ph", "cwalk", None), ("cwalk", "ph", None),
    ("cwalk", "c", None), ("c", "cwalk", None),
    ("c", "pass", None), ("pass", "c", None), ("pass", "bh", None), ("bh", "pass", None),
    ("cwalk", "bh", None), ("bh", "cwalk", None),                       # the gangway, once its bolt is drawn
    ("bh", "t", None), ("t", "bh", None), ("cr0", "sb", None), ("sb", "cr0", None),
    ("bh", "ly", None), ("ly", "bh", None),                             # the yard gate, once raised
    ("ly", "k", None), ("k", "ly", None), ("k", "uy", (TK, K_SILL - REACH)), ("uy", "k", None),
    ("k", "shelf", (TK, K_SHELF - REACH)), ("shelf", "k", None),
    ("uy", "ly", None),                                                 # the terrace: a drop
    ("ly", "l", None), ("l", "ly", None), ("uy", "u", None), ("u", "uy", None),
    ("ly", "dock", None), ("dock", "ly", None),                         # the gateway; 151, 152 by the notches, any level
]
LOWER = {"cr0", "p", "p_gal", "ledge", "cr1", "pc", "ph", "cwalk", "c", "pass", "bh", "t", "sb", "ly", "k", "l", "dock"}
UPPER = {"uy", "u", "shelf"}


def _reach(start, levels):
    seen, todo = {start}, [start]
    while todo:
        a = todo.pop()
        for x, y, need in CARRY:
            if x == a and y not in seen and (need is None or levels[need[0]] >= need[1]):
                seen.add(y)
                todo.append(y)
    return seen


REST = {}               # each named hanging's level at rest (the measure)
REACHED = {}            # ... and the seconds until what it is for is reached (None: never)
# the ones map20.zs compares its own with: MapSpot 3100 + n, args[0] the level at rest x 100
EXPECT = ["BLUE in 102", "GREEN in 112", "GREEN in 113", "TEAL 113-121, BLUE in 111", "BLUE in 131 (alone)",
          "then BLUE in 133", "BLUE in 109", "circle, L full: TEAL 107-108", "BLUE in 101", "BLUE in 121",
          "TEAL 101-121 from P 224, no BLUE", "BLUE in 142", "BLUE in 141"]


def measure():
    lines, problems = [], []
    lines.append(f"MAP20 measure: K {K_FLOW} (the lab's 2048), FREE {FREE}, overflow to the outfall; "
                 f"waits the level asks for {WAIT[0]}..{WAIT[1]} s")
    lines.append(f"  {'hanging':36} {'basin':5} {'rests at':>9} {'after':>8} {'reached':>7}  for (the time it is reached)")
    for r in _runs():
        f = _pair_once(r["flow"])
        what, need = r["what"], r["need"]
        if r["mark"] is not None:
            ok = lambda v: v >= r["mark"]
        elif what.startswith("E2"):
            ok = lambda v: v < C_FLOOR + HOLD
        elif need == L_BRIM:
            ok = lambda v: v >= L_BRIM - 0.5
        elif need is None:
            ok = lambda v: True
        else:
            ok = lambda v: v >= need - REACH
        rest, settle, at, wheel = f.run(r["watch"], ok, hold=r["hold"])
        REST[r["name"]] = rest
        if what.startswith("the wheel"):
            at = wheel
        REACHED[r["name"]] = at
        ok, t = at is not None, at
        tt = f"{t:.1f} s" if t is not None else "-"
        lines.append(f"  {r['name']:36} {SHORT[r['watch']]:5} {rest:9.1f} {settle:6.1f} s {tt:>7}  {what}: "
                     f"{'yes' if ok else 'no'}{'' if r['meant'] is None else ' (meant)' if r['meant'] else ' (not meant)'}")
        if r["meant"] is True and not ok:
            problems.append(f"{r['name']}: {what} not reached")
        if r["meant"] is False and ok:
            problems.append(f"{r['name']}: {what} reached, which it must not be")
        if r["wait"] and ok and not (WAIT[0] <= t <= WAIT[1]):
            problems.append(f"{r['name']}: the wait is {t:.1f} s")
    # the four facts
    top = _maxlevels()
    lines.append("  the highest each basin can stand: " + ", ".join(f"{SHORT[t]} {top[t]:.0f}" for t in top
                                                                   if BASINS[t]["kind"] == W.NORMAL))
    deep = []
    for n, f in sorted({**FRAMES, **HFRAMES}.items()):
        d = top[f["basin"]] - f["sill"]
        deep.append(f"{n} {max(d, 0):.0f}")
        if d > DIVE:
            problems.append(f"frame {n}: a dive of {d:.0f} at its deepest")
    lines.append(f"  1. every frame by a dive of at most {DIVE} (the deepest, by frame): " + ", ".join(deep)
                 + f"; frame 133 on the shelf ({K_SHELF}) needs K at {K_SHELF - REACH} or over, which BLUE in 131"
                 " or 135 gives (the one frame that is not come to on foot when its basin is dry)")
    for t, ways in EXITS.items():
        lo, hi = BASINS[t]["floor"], top[t]
        cover = sorted((max(a, lo), b) for _, a, b in ways)
        x = lo
        for a, b in cover:
            if a > x + 1e-6:
                break
            x = max(x, b)
        if x < hi:
            problems.append(f"{NAMES[t]}: no way out with empty hands from {x} up to {hi}")
    lines.append("  2. every basin can be left with empty hands at any level it can have: "
                 + "; ".join(f"{SHORT[t]} {', '.join(n for n, _, _ in w)}" for t, w in EXITS.items()))
    places = sorted({f["place"] for f in FRAMES.values()})
    worst = {t: (top[t] if BASINS[t]["kind"] == W.NORMAL else 0) for t in BASINS}
    bad = []
    for a in places:
        got = _reach(a, worst)
        for b in places:
            if b in got:
                continue
            if a in LOWER and b in UPPER:
                continue                                    # up from the lower yard: the lock's
            bad.append(f"{a}->{b}")
    if bad:
        problems.append("a door cannot be carried " + ", ".join(bad))
    lines.append(f"  3. every door can be carried from any frame to any other ({len(places)} places), up from the "
                 "lower side to the upper only by the lock: " + ("yes" if not bad else "no"))
    lines.append("  4. the stage gates stay open once opened (the ledge door and the gallery's and gangway's bolts:"
                 " Door_Open; the yard gate: the float raises it for good): by construction; MODE=3 tries them")
    pair_lines, pair_problems = pair_facts(top)
    secret_lines, secret_problems = secret_facts(top)
    dock_lines, dock_problems = dock_facts(top)
    return lines + pair_lines + secret_lines + dock_lines, problems + pair_problems + secret_problems + dock_problems


# --- the way out built with the Pair (PLAN.md, "MAP20: the way out built with the Pair"; "MAP20: the night room's
# frames are plain, the grates, the inner gate") --------------------------------------------------------------------
# Behind the sluice: the tunnel ("tunnel": the bolt), the inner gate at its east end, the machine hall ("mh"), and the
# night room with its two plain brass frames ("night"), which take any door, a grate before each (an outfall). The
# sluice is open while the wheel turns, for SHUT_AFTER after it stops and for good once the bolt (in the tunnel) is
# drawn; the inner gate is shut until the bolt is drawn and then up for good; the exit door opens from both sides.
SHUT_AFTER, SHUTTER_UP, SHUTTER_SPEED = 105, 96, 4      # water.zs: a shutter waits 3 s after its wheel stops, then comes down 4 a tic
PLAYER_H = 56
RUN, SWIM = 16.7, 8.35                                  # the player's top speed running on foot, and swimming (half: GZDoom's water)
# the shortest runs with a leaf to the sluice's mouth (x 5184), as polylines (swum, then run)
RUNS = {107: dict(swim=[(5080, 2016), (4608, 1936)], run=[(4608, 1936), (4560, 1856), (5184, 1312)]),
        108: dict(swim=[(4456, 2192), (4544, 2240)], run=[(4544, 2240), (4544, 2304), (3776, 2304), (3776, 1856),
                                                           (5184, 1312)])}
SLUICE_X = (5184, 5216)                                 # the sluice's shutter (x), in the lower yard's east wall
# the ways behind the sluice, for the graph of CARRY: the sluice (taken as open: the worst case), the inner gate, the
# exit door
BEHIND_SLUICE = [("ly", "tunnel", None), ("tunnel", "ly", None)]
BEHIND_GATE = [("tunnel", "mh", None), ("mh", "tunnel", None), ("mh", "night", None), ("night", "mh", None)]


def _length(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def _wheel_turns(flow, seconds=60):
    """Does the wheel turn (for good) with these hangings?"""
    return _pair_once(flow).run(TU, lambda v: True, seconds=seconds)[3] is not None


def sluice_open_after(n):
    """Tics from taking the leaf out of frame n (the circle at rest, L full) to the sluice shut below the
    player's height: the wheel stops when the spill is no more than 2 over the crest, the shutter waits
    SHUT_AFTER, then comes down."""
    f = _pair_once(Flow({TL: L_BRIM}).hang(TEAL, 107, 108).hang(TEAL, 108, 107))
    f.run(TU, lambda v: True, seconds=60)
    f.take(n)
    stop = 0
    while f.spill > 2 * f.k:
        f.tic()
        stop += 1
    return stop, stop + SHUT_AFTER + (SHUTTER_UP - PLAYER_H) / SHUTTER_SPEED


def _reach_in(start, ways, levels):
    seen, todo = {start}, [start]
    while todo:
        a = todo.pop()
        for x, y, need in ways:
            if x == a and y not in seen and (need is None or levels[need[0]] >= need[1]):
                seen.add(y)
                todo.append(y)
    return seen


def _rest_with(levels, links, seconds=120):
    """Runs the flow with these links from these levels; returns (the levels at rest, seconds until every basin is
    within 1 of its rest, the flow a tic through the first link at the start)."""
    f = Flow(levels)
    f.links = list(links)
    q0 = f.q(*links[0][:4]) if links else 0
    trace = []
    for t in range(seconds * TIC):
        f.tic()
        trace.append(dict(f.w))
    rest = trace[-1]
    settle = 0
    for i in range(len(trace) - 1, -1, -1):
        if any(abs(trace[i][k] - rest[k]) > 1 for k in rest):
            settle = (i + 1) / TIC
            break
    return rest, settle, q0


def pair_facts(top):
    lines, problems = [], []
    worst = {t: (top[t] if BASINS[t]["kind"] == W.NORMAL else 0) for t in BASINS}
    # what turns the wheel (and so holds the sluice open, the bolt not drawn): U is fed only through 108, its one frame
    turns = {"the circle 107-108, L full": Flow({TL: L_BRIM}).hang(TEAL, 107, 108).hang(TEAL, 108, 107),
             "L full, nothing in 108": Flow({TL: L_BRIM}),
             "BLUE in 108 (if it could be got up there)": Flow().hang(BLUE, 108)}
    said = {k: _wheel_turns(f) for k, f in turns.items()}
    if not said["the circle 107-108, L full"] or said["L full, nothing in 108"]:
        problems.append("the wheel turns otherwise than the plan has it: " + repr(said))
    # before the bolt: from every frame, with the sluice open, the tunnel and no further; nothing a door hangs in between
    # the sluice and the inner gate
    places = sorted({f["place"] for f in FRAMES.values()})
    before = {a: _reach_in(a, CARRY + BEHIND_SLUICE, worst) for a in places}
    past = sorted(a for a, got in before.items() if got & {"mh", "night"})
    between = sorted(n for n, f in FRAMES.items() if SLUICE_X[1] < f["mouth"][0] < GATE[2]
                     and TUNNEL[1] <= f["mouth"][1] <= TUNNEL[3])
    if past or between:
        problems.append(f"before the bolt a door comes past the inner gate (from {past}) or hangs between the gates "
                        f"({between})")
    lines.append("  5. the sluice, the bolt not drawn, is open only while the wheel turns (and 3 s after), and the"
                 " wheel turns only while a door in 108, U's one frame, feeds U: " + "; ".join(
                     f"{k}: {'turns' if v else 'still'}" for k, v in said.items())
                 + f". Behind it the inner gate (x {GATE[0]}..{GATE[2]}, across the tunnel) is shut until the bolt is"
                 " drawn, and between the two is nothing a door hangs in: so before the bolt is drawn no door comes to a"
                 " brass frame, whichever door and however fast (from every frame, the sluice open: the tunnel and no"
                 " further: " + ("yes" if not past and not between else "no") + ")")
    # taken from 107 or 108: how long the sluice stays open, against the quickest run with the leaf to it
    races = []
    for n in (107, 108):
        stop, shut = sluice_open_after(n)
        r = RUNS[n]
        sw, rn = _length(r["swim"]), _length(r["run"])
        t = sw / SWIM + rn / RUN
        races.append((n, t, shut))
        lines.append(f"  {'6.' if n == 107 else '  '} the leaf taken from {n}: the wheel stops after {stop / TIC:.1f} s, the sluice is under the"
                     f" player's height {shut / TIC:.1f} s after the take; the quickest run with the leaf to it is"
                     f" {sw:.0f} swum and {rn:.0f} run, {t / TIC:.1f} s: "
                     + ("it comes past before the sluice shuts" if t < shut else "the sluice shuts before it comes"))
    beaten = [n for n, t, shut in races if t < shut]
    bolt_x = (BOLT_AT[0][0], BOLT_AT[1][0])
    if not (SLUICE_X[1] < min(bolt_x) and max(bolt_x) < GATE[0]):
        problems.append(f"the bolt ({bolt_x}) is not between the sluice and the inner gate")
    bolts = [t for t in m.things if t["type"] == W.BOLT_T]
    if len(bolts) != 1 or tuple(bolts[0]["args"][:4]) != (SLUICE, BOLT_LINE, BLAMP, GATE_TAG):
        problems.append(f"the bolt does not hold both the sluice and the inner gate: {bolts}")
    lines.append("     so a leaf comes past the sluice with the bolt not drawn " + (
        f"only by a run quicker than the sluice (from {', '.join(map(str, beaten))}), and it ends between the gates,"
        f" where the bolt is (x {bolt_x[0]}..{bolt_x[1]}): drawn, the inner gate goes up and the sluice is bolted open,"
        " both for good (MODE=8 runs it)" if beaten else "never"))
    lines.append("  7. no one is shut in: between the gates is the bolt (drawn from there at any time: both gates then"
                 " open for good); beyond the inner gate is come to only once it is drawn, and then both gates are open"
                 " for good; the circle is broken only from outside (107 in L, 108 in U)")
    # with the bolt drawn: every door from a brass frame to every frame, from every frame to a brass frame
    after = CARRY + BEHIND_SLUICE + BEHIND_GATE
    low = LOWER | {"tunnel", "mh", "night"}
    bad = []
    for a in places + ["night"]:
        got = _reach_in(a, after, worst)
        for b in places + ["night"]:
            if (a == "night" or b == "night") and b not in got and not (a in low and b in UPPER):
                bad.append(f"{a}->{b}")
    got = {n: "night" in _reach_in(FRAMES[n]["place"], after, worst) for n in (107, 108)}
    if bad or not all(got.values()):
        problems.append("with the bolt drawn a door cannot be carried " + ", ".join(bad or [f"{n}->night" for n in got]))
    lines.append(f"  8. with the bolt drawn every door (BLUE, GREEN, each leaf) is carried from a brass frame to every"
                 f" frame ({len(places)} places), and from every frame to a brass frame, up from the lower side to the"
                 f" upper only by the lock: {'yes' if not bad else 'no'}; the leaf from 107 (a dive of"
                 f" {max(top[TL] - FRAMES[107]['sill'], 0):.0f} at most, out by L's stair, the lower yard, the sluice):"
                 f" {'yes' if got[107] else 'no'}; from 108 (U, its stair, the upper yard, the terrace's drop, the lower"
                 f" yard, the sluice): {'yes' if got[108] else 'no'}; the two frames of the night room are come to"
                 " with empty hands by the same ways (the tunnel, the inner gate, the machine hall, the exit door)")
    # what each door does in a brass frame (the night room's grates: an outfall, always dry)
    s_ = BRASS[BRASS_S]
    rb, _, qb = _rest_with({}, [(FARS[BLUE]["basin"], FARS[BLUE]["sill"], TN, s_["sill"])], seconds=20)   # (q > 0: into N)
    rg, _, qg = _rest_with({}, [(TN, s_["sill"], FARS[GREEN]["basin"], FARS[GREEN]["sill"])], seconds=20)
    found = Flow().w
    if any(abs(rb[t] - found[t]) > 1e-9 for t in found) or qb <= 0:
        problems.append(f"BLUE in a brass frame: the water moves otherwise than into the grate ({qb})")
    if any(abs(rg[t] - found[t]) > 1e-9 for t in found) or qg != 0:
        problems.append(f"GREEN in a brass frame: water runs ({qg})")
    runs = {}
    for n, f in sorted(FRAMES.items()):
        start = {t: top[t] for t in BASINS if BASINS[t]["kind"] == W.NORMAL}
        leaf, _, _ = _rest_with(start, [(TN, s_["sill"], f["basin"], f["sill"])])
        green, _, _ = _rest_with(start, [(f["basin"], f["sill"], FARS[GREEN]["basin"], FARS[GREEN]["sill"])])
        if any(abs(leaf[t] - green[t]) > 0.5 for t in leaf) or any(leaf[t] > start[t] + 1e-9 for t in start):
            problems.append(f"a leaf in a brass frame, its twin in {n}: not as GREEN in {n} ({leaf[f['basin']]:.1f}, "
                            f"{green[f['basin']]:.1f})")
        runs[n] = leaf
    rl, tl, _ = _rest_with({TL: L_BRIM}, [(TN, s_["sill"], TL, FRAMES[107]["sill"])])
    ru, tu, _ = _rest_with({TU: U_BRIM}, [(TN, s_["sill"], TU, FRAMES[108]["sill"])])
    lines.append(f"  9. in a brass frame (the grate before it an outfall, always dry): BLUE runs the reservoir into the"
                 f" grate, {qb:.0f} a tic, for as long as it hangs (nothing fills, nothing drains: R stays at"
                 f" {rb[TR]:.0f}); GREEN does nothing (both sides dry); one leaf alone is shut, and with its twin in"
                 f" 107 L runs out down the grate from {L_BRIM} to {rl[TL]:.0f} (107's sill) in {tl:.1f} s, in 108 U from"
                 f" {U_BRIM} to {ru[TU]:.0f} (108's sill) in {tu:.1f} s (L is filled again by BLUE in 109, as before);"
                 f" with its twin in any frame the same as GREEN in that frame, and no basin rises ({len(runs)} frames:"
                 f" {'yes' if len(runs) == len(FRAMES) else 'no'}); both leaves, one in each, the two frames one basin"
                 " and no water: the way out (AjarHandler.PairHome); a leaf in one and BLUE in the other:"
                 " nothing between them. A leaf there comes down again, also when both hang: the way out is shut"
                 " again (AjarHandler.UnHome, 2026-12-02); MODE=8 tries them")
    return lines, problems


# --- the secret way out built with the Pair (PLAN.md, "MAP20: the secret way out built by the player") ------------
# The left-handed bath ("copy") is come into from the swimming bath only by swimming through the fourth pane, the
# water no more than REACH under the panes' sill; it is left at any level, with a door or without, by its steps at the
# fourth pane (up to the sill, through the opening and down into the room's pit, out by the pit's steps); its door and
# passage lead to the secret night room ("snight") and back
SECRET_WAYS = [("sb", "copy", (TSB, PANE_SILL - REACH)), ("copy", "sb", None), ("copy", "snight", None),
               ("snight", "copy", None)]
STEP_UP = 24            # the most a player steps up (GZDoom's MaxStepHeight)


def copy_steps():
    """The floors from the copy's pit, at the foot of its steps at the fourth pane, up to the pane's sill, as
    built in the copy's source (room terms): [(x of the step's foot, floor)], and the problems with them."""
    y1, y2 = SB_PANES[SB_OPEN], SB_PANES[SB_OPEN] + 64
    got, problems = [], []
    for p, sec in zip(SB_SRC.polys, SB_SRC.sectors):
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        if min(ys) == y1 and max(ys) == y2 and min(xs) >= -832 and max(xs) <= SB_STEPS_X:
            got.append((max(xs), sec["floor"]))
            if sec["id"] != TSBL:
                problems.append(f"the copy's step at x {min(xs)}..{max(xs)} is not the copy's water's (tag {sec['id']})")
    got.sort(reverse=True)
    if [f for _, f in got] != sorted(f for _, f in got) or not got:
        problems.append(f"the copy's steps do not rise towards the pane: {got}")
    return [(SB_STEPS_X, SB_PIT)] + got + [(-832, PANE_SILL)], problems


def secret_facts(top):
    lines, problems = [], []
    worst = {t: (top[t] if BASINS[t]["kind"] == W.NORMAL else 0) for t in BASINS}
    # 10. the bath filled to the panes' sill, so that a door is swum to the opening
    full, t142 = REST["BLUE in 142"], REACHED["BLUE in 142"]
    full = 0.0 if abs(full) < 0.05 else full            # (-0.0 at rest: printed as 0)
    if full < PANE_SILL - REACH or t142 is None:
        problems.append(f"BLUE in 142 brings the bath to {full:.1f}, not within {REACH} of the panes' sill")
    lines.append(f"  10. the secret way out (the left-handed bath, its passage, the secret night room and its two plain "
                 f"brass frames, a grate before each): BLUE in 142 brings the swimming bath to {full:.1f} (the panes' "
                 f"sill {PANE_SILL}), within {REACH} of it after {t142 or 0:.1f} s, so that a door is swum to the "
                 f"fourth pane; taken down again, BLUE leaves the bath at that level, so that it too is swum through")
    # 11. every door carried to the secret night room with the bath so filled, and back from it at any level
    places = sorted({f["place"] for f in FRAMES.values()}) + ["night"]
    ways = CARRY + BEHIND_SLUICE + BEHIND_GATE + SECRET_WAYS
    filled = {**worst, TSB: full}
    to_bad = [a for a in places if "snight" not in _reach_in(a, ways, filled)]
    levels = {"dry": BASINS[TSB]["floor"], "at -64 (BLUE in 141)": REST["BLUE in 141"], "full": full}
    back_bad = []
    for name, v in levels.items():
        got = _reach_in("snight", ways, {**worst, TSB: v})
        back_bad += [f"{b} ({name})" for b in places if b not in got and b not in UPPER]   # (up only by the lock)
    no_water = [a for a in places if "snight" in _reach_in(a, ways, {**worst, TSB: PANE_SILL - REACH - 1})]
    leaves = {n: "snight" in _reach_in(FRAMES[n]["place"], CARRY + SECRET_WAYS, filled) for n in (107, 108)}
    if to_bad or back_bad or no_water or not all(leaves.values()):
        problems.append(f"the secret night room: a door is not carried to it from {to_bad} or back from it to "
                        f"{back_bad}, or is carried to it with the bath under {PANE_SILL - REACH} from {no_water}, "
                        f"or the leaves from 107, 108: {leaves}")
    lines.append(f"  11. every door (BLUE, GREEN, each leaf) is carried from every frame's place ({len(places)}, the "
                 f"night room's with them) to the secret night room with the bath so filled: "
                 f"{'yes' if not to_bad else 'no'} (and with it under {PANE_SILL - REACH} from none: "
                 f"{'yes' if not no_water else 'no'}); the leaf from 107 (L, its stair, the lower yard, the gate, the "
                 f"boiler house and back to the baths, the swim, the copy's door): {'yes' if leaves[107] else 'no'}; "
                 f"from 108 (U, the upper yard, the terrace's drop, the same): {'yes' if leaves[108] else 'no'}; "
                 f"and from the secret night room back to every frame's place with the bath dry, at -64 and full, "
                 f"up from the lower side to the upper only by the lock: {'yes' if not back_bad else 'no'}")
    # 12. what each door does in a secret brass frame (its grates an outfall of their own, always dry)
    s_ = SBRASS[SECRET_W]
    rb, _, qb = _rest_with({}, [(FARS[BLUE]["basin"], FARS[BLUE]["sill"], TNS, s_["sill"])], seconds=20)
    rg, _, qg = _rest_with({}, [(TNS, s_["sill"], FARS[GREEN]["basin"], FARS[GREEN]["sill"])], seconds=20)
    found = Flow().w
    if any(abs(rb[t] - found[t]) > 1e-9 for t in found) or qb <= 0:
        problems.append(f"BLUE in a secret brass frame: the water moves otherwise than into the grate ({qb})")
    if any(abs(rg[t] - found[t]) > 1e-9 for t in found) or qg != 0:
        problems.append(f"GREEN in a secret brass frame: water runs ({qg})")
    same = 0
    for n, f in sorted(FRAMES.items()):
        start = {t: top[t] for t in BASINS if BASINS[t]["kind"] == W.NORMAL}
        leaf, _, _ = _rest_with(start, [(TNS, s_["sill"], f["basin"], f["sill"])])
        green, _, _ = _rest_with(start, [(f["basin"], f["sill"], FARS[GREEN]["basin"], FARS[GREEN]["sill"])])
        if any(abs(leaf[t] - green[t]) > 0.5 for t in leaf) or any(leaf[t] > start[t] + 1e-9 for t in start):
            problems.append(f"a leaf in a secret brass frame, its twin in {n}: not as GREEN in {n} "
                            f"({leaf[f['basin']]:.1f}, {green[f['basin']]:.1f})")
        else:
            same += 1
    bath = {}
    for n in (141, 142):
        r, t, _ = _rest_with({TSB: full}, [(TNS, s_["sill"], TSB, FRAMES[n]["sill"])])
        bath[n] = (r[TSB], t)
        if abs(r[TSB] - FRAMES[n]["sill"]) > 0.5:
            problems.append(f"a leaf in a secret brass frame, its twin in {n}: the bath rests at {r[TSB]:.1f}, not at "
                            f"{n}'s sill {FRAMES[n]['sill']}")
    lines.append(f"  12. in a secret brass frame (the grate before it an outfall of its own, tag {TNS}, always dry): "
                 f"BLUE runs the reservoir into the grate, {qb:.0f} a tic (R stays at {rb[TR]:.0f}); GREEN does nothing; "
                 f"one leaf alone is shut, and with its twin in any frame the same as GREEN in that frame, no basin "
                 f"rising ({same} of {len(FRAMES)} frames); with its twin in 141 the bath runs down from {full:.0f} to "
                 f"{bath[141][0]:.0f} (141's sill) in {bath[141][1]:.1f} s, in 142 to {bath[142][0]:.0f} (142's sill) in "
                 f"{bath[142][1]:.1f} s, the copy with it, and a player in the copy leaves it by its steps (13.); both "
                 f"leaves, one in each, one basin and no water: the secret way out (Exit_Secret), the plain "
                 f"way out untouched; a leaf comes down again from it, and it is shut again. MODE=6 tries them")
    # 13. no one is shut in the copy: its steps at the fourth pane
    floors, step_problems = copy_steps()
    problems += step_problems
    risers = [b[1] - a[1] for a, b in zip(floors, floors[1:])]
    if not risers or max(risers) > STEP_UP or min(risers) <= 0 or PANE_SILL - floors[-2][1] < SB_STEP:
        problems.append(f"the copy's steps at the fourth pane: risers {risers} (no more than {STEP_UP}), the top tread "
                        f"at {floors[-2][1]} (at least {SB_STEP} under the sill)")
    room_steps = [p for p, sec in zip(m.polys, m.sectors) if sec["id"] == TSB and min(q[1] for q in p) >= SB_PANES[SB_OPEN]
                  and max(q[1] for q in p) <= SB_PANES[SB_OPEN] + 64 and sec["floor"] > SB_PIT]
    if room_steps:
        problems.append(f"the swimming bath has steps at the fourth pane: {room_steps}")
    lines.append(f"  13. no one is shut in the left-handed bath at any level: from its pit's floor ({SB_PIT}) {len(risers)}"
                 f" risers of {', '.join(str(r) for r in sorted(set(risers)))} (a player steps up {STEP_UP}) up its "
                 f"steps at the fourth pane, the top tread {PANE_SILL - floors[-2][1]} under the sill (nothing of them "
                 f"over it), {len(floors) - 2} treads {SB_TREAD} deep and 64 wide (the pane's), the copy's water's; "
                 f"through the opening and down into the room's pit, out by its steps; with a door or without. The "
                 f"room has no such steps: into the copy only by swimming, the bath at {PANE_SILL - REACH} or over")
    return lines, problems


# --- the coal dock: the float and the stream (PLAN.md, "MAP20 'High Water': the second version, as decided", 1) -------
# The float (water.zs, AjarLighter) as the script moves it, written again here: each tic, after the water has moved,
# afloat while DRAFT or more of water stands under it, it is carried along the cut towards the door the most water
# leaves Q by (that door's mouth, along x), at min(LIGHTER_SPEED, outflow / (64 x depth) x LIGHTER_DRIFT) a tic (the
# lab's raft's rule, AjarRaft), its middle kept between LIGHTER_LO and LIGHTER_HI
PLAYER_HALF = 28        # the player swims only with the water over his middle (GZDoom's waterlevel 2); under it he wades
DOCK_NUM = {}           # the numbers map20.zs's MODE=9 reads (MapSpot 3151)


def float_run(levels, hangs, x, seconds=60):
    """The flow and the float together, tic by tic, from these levels with these doors hung ((door, frame, twin)),
    the float's middle at x: returns [(Q's level, the float's middle, afloat)] a tic."""
    f = Flow(levels)
    mouths = []
    for door, n, twin in hangs:
        f.hang(door, n, twin)
        q_side = [k for k in (n, twin) if k and _frame(k)["basin"] == TQ]
        mouths.append(FRAMES[q_side[0]]["mouth"][0] if q_side else None)
    trace = []
    for _ in range(seconds * TIC):
        qs = [f.q(*l) for l in f.links]
        f.tic()
        w = f.w[TQ]
        depth = max(w - Q_FLOOR, 0)
        afloat = w > Q_FLOOR + 0.5 and w - Q_FLOOR >= DRAFT
        best, stream = 0, 0
        for l, q, mx in zip(f.links, qs, mouths):
            leaving = q if l[0] == TQ else -q if l[2] == TQ else 0
            if leaving <= best:
                continue
            best = leaving
            sp = min(LIGHTER_SPEED, leaving / (64 * max(depth, 8)) * LIGHTER_DRIFT)
            stream = sp if mx > x else -sp if mx < x else 0
        if afloat:
            x = min(max(x + stream, LIGHTER_LO), LIGHTER_HI)
        trace.append((w, x, afloat))
    return trace, f


def _deck(w, afloat):
    return (w - DRAFT if afloat else Q_FLOOR) + LIGHTER_H


def _settle(trace):
    rest = trace[-1][0]
    for i in range(len(trace) - 1, -1, -1):
        if abs(trace[i][0] - rest) > 1:
            return (i + 1) / TIC
    return 0


def _arrives(trace, x):
    """Seconds until the float's middle is at x for good (None: never)."""
    if abs(trace[-1][1] - x) > 1e-9:
        return None
    i = len(trace)
    while i > 0 and abs(trace[i - 1][1] - x) <= 1e-9:
        i -= 1
    return i / TIC


def dock_facts(top):
    lines, problems = [], []
    brim = {TQ: Q_BRIM}
    held = Q_FLOOR + (BASINS[TR]["floor"] + BASINS[TR]["depth"] - FARS[BLUE]["sill"]) / (1 + FREE)   # 96 / 7 over the sills
    rows = [  # (what, levels, hangs, the float from, watch: where it should end, or None: stays)
        ("BLUE in 151 alone (Q dry)", {}, [(BLUE, 151, None)], LIGHTER_HI, None),
        ("BLUE in 152 alone (Q dry)", {}, [(BLUE, 152, None)], LIGHTER_HI, None),
        ("GREEN in 152 alone (Q at its brim)", brim, [(GREEN, 152, None)], LIGHTER_HI, "west"),
        ("GREEN in 151 alone (Q at its brim)", brim, [(GREEN, 151, None)], LIGHTER_LO, "east"),
        ("BLUE in 151, GREEN in 152 (Q at its brim): the stream west", brim, [(BLUE, 151, None), (GREEN, 152, None)],
         LIGHTER_HI, LIGHTER_LO),
        ("BLUE in 152, GREEN in 151 (Q at its brim): the stream east", brim, [(BLUE, 152, None), (GREEN, 151, None)],
         LIGHTER_LO, LIGHTER_HI),
    ]
    lines.append(f"  14. the coal dock (west of the lower yard, through its gateway): Q, the cut x {CUT[0]}..{CUT[2]}, "
                 f"{CUT[3] - CUT[1]} wide, floor {Q_FLOOR}, brim {Q_BRIM}; 151 in its east end wall and 152 in its west, "
                 f"sills {Q_FLOOR}; the float {2 * LIGHTER_R} square and {LIGHTER_H} high, drawing {DRAFT} (afloat its deck "
                 f"{LIGHTER_H - DRAFT} over the water, aground {LIGHTER_H} over the floor), carried towards the door the "
                 f"most water leaves Q by at most {LIGHTER_SPEED:.0f} a tic, its middle kept between x {LIGHTER_LO} and "
                 f"{LIGHTER_HI} (its side {DOCK_STOP} short of each end wall), aground at the east end at load")
    lines.append(f"      {'hanging (from)':62} {'Q rests at':>10} {'after':>8}  the float (its middle)        its deck")
    got = {}
    for what, levels, hangs, x0, watch in rows:
        trace, _ = float_run(levels, hangs, x0)
        w, x, afloat = trace[-1]
        d = _deck(w, afloat)
        moved = x - x0
        if watch is None:
            say = f"stays at {x:.0f}" + (" (still water)" if afloat else "")
            if abs(moved) > 1e-9:
                problems.append(f"{what}: the float moves {moved:.1f}")
        elif isinstance(watch, str):
            say = f"{abs(moved):.0f} {watch} to {x:.0f}, " + ("afloat" if afloat else "aground")
            if afloat:
                problems.append(f"{what}: the float is still afloat")
        else:
            t = _arrives(trace, watch)
            say = f"{x0} to {x:.0f} in {t:.1f} s" if t is not None else f"{x0} to {x:.0f}, not to {watch}"
            if t is None or not (WAIT[0] <= t <= WAIT[1]):
                problems.append(f"{what}: the float does not cross in {WAIT[0]}..{WAIT[1]} s ({t})")
            if abs(w - held) > 0.05:
                problems.append(f"{what}: Q is held at {w:.2f}, not at {held:.2f}")
            got[watch] = t
        lines.append(f"      {what:62} {w:10.2f} {_settle(trace):6.1f} s  {say:28} {d:+.1f}")
        got[what] = (w, x, d, moved)
    blue_alone = got["BLUE in 151 alone (Q dry)"]
    drain = abs(got["GREEN in 152 alone (Q at its brim)"][3])
    stream_w = got["BLUE in 151, GREEN in 152 (Q at its brim): the stream west"][0]
    stream_deck = got["BLUE in 151, GREEN in 152 (Q at its brim): the stream west"][2]
    if abs(blue_alone[0] - Q_BRIM) > 0.05 or abs(blue_alone[2] - (Q_BRIM + LIGHTER_H - DRAFT)) > 0.05:
        problems.append(f"BLUE alone: Q at {blue_alone[0]:.2f}, the deck at {blue_alone[2]:.2f}")
    # a leaf in 152, its twin in each other frame, BLUE in 151, from the levels as found
    leaf = []
    others = sorted(n for n in list(FRAMES) + list(BRASS) + list(SBRASS) if n not in (151, 152))
    for n in others:
        trace, _ = float_run({}, [(BLUE, 151, None), (TEAL, 152, n)], LIGHTER_HI)
        w, x, afloat = trace[-1]
        t = _arrives(trace, LIGHTER_LO)
        leaf.append(f"{n} Q {w:.1f}, " + (f"to the alcove in {t:.1f} s" if t is not None else
                                         "stays" if abs(x - LIGHTER_HI) < 1e-9 else f"to {x:.0f}"))
        got[n] = t
    lines.append(f"      BLUE in 151 and a leaf in 152, its twin in each other frame ({len(others)}), from the levels "
                 f"as found, the float at {LIGHTER_HI}: " + "; ".join(leaf))
    # 15. the alcove
    up = stream_deck                                    # from the quay (0) onto the deck
    into = ALCOVE_Z - stream_deck
    aground = Q_FLOOR + LIGHTER_H
    brim_deck = Q_BRIM + LIGHTER_H - DRAFT
    wade = Q_BRIM - Q_FLOOR
    if up > STEP_UP or into > STEP_UP:
        problems.append(f"the alcove: from the quay onto the deck {up:.1f} up, into the alcove {into:.1f} up")
    if brim_deck <= STEP_UP or ALCOVE_Z <= STEP_UP or wade >= PLAYER_HALF or ALCOVE_Z - Q_FLOOR <= STEP_UP:
        problems.append(f"the alcove: a way in that must not be (the deck at the brim {brim_deck}, the alcove "
                        f"{ALCOVE_Z} over the quay, {wade} of water at the brim)")
    if ALCOVE_Z - aground > STEP_UP:
        problems.append("the alcove: not from the float aground under it (said by the measure)")
    walk = math.ceil((LIGHTER_HI - LIGHTER_LO) / drain) if drain > 0 else None
    lines.append(f"  15. the alcove (the level's second secret: in the cut's north wall over the float's west stop, mouth "
                 f"x {ALCOVE[0]}..{ALCOVE[2]}, floor {ALCOVE_Z}, roofed, {ALCOVE_DEEP} deep): the stream west brings the "
                 f"float under it, Q held at {stream_w:.2f} (-32 + 96/7), its deck {stream_deck:+.1f}: from the quay onto "
                 f"the deck {up:.1f} up and from the deck into the alcove {into:.1f} up (a player steps {STEP_UP}): yes; "
                 f"the float aground under it (the stream, then GREEN alone in 152): from the quay {aground} up and into "
                 f"the alcove {ALCOVE_Z - aground} up: yes (the most a player steps). Not: from the water at the brim "
                 f"({wade} deep: he wades, the alcove {ALCOVE_Z - Q_FLOOR} over the cut's floor; walking into its mouth the engine's "
                 f"water climb lifts his feet only a little over the surface, {Q_BRIM}: MODE=9 records how far); from the quay ("
                 f"{ALCOVE_Z} up across {CUT[3] - CUT[1]} of cut, by a run and a run with strafe: no step, no jump); from "
                 f"the quay onto the float with Q at its brim ({brim_deck} up). A way round, accepted: GREEN's draining "
                 f"moves the float {drain:.0f} towards GREEN each time, so {walk} fillings and drainings walk it to the "
                 f"alcove, where BLUE alone lifts it to {brim_deck:+d} and GREEN grounds it at {aground:+d}. MODE=9 walks "
                 f"them")
    # 16. nothing is lost at the dock
    found = Flow().w
    bad = []
    for door, n in ((BLUE, 151), (BLUE, 152)):
        rest, _, _ = _rest_with({}, [(TQ, Q_FLOOR, FARS[door]["basin"], FARS[door]["sill"])])
        bad += [f"{SHORT[t]} ({door} in {n})" for t in rest if t != TQ and abs(rest[t] - found[t]) > 1e-9]
    start = {t: top[t] for t in BASINS if BASINS[t]["kind"] == W.NORMAL}
    alone, _, _ = _rest_with(start, [])                 # (what the others do anyway: U spills over the crest)
    for n in (151, 152):
        rest, _, _ = _rest_with(start, [(TQ, Q_FLOOR, FARS[GREEN]["basin"], FARS[GREEN]["sill"])])
        bad += [f"{SHORT[t]} (GREEN in {n})" for t in start if t != TQ and abs(rest[t] - alone[t]) > 1e-9]
    pocket = LIGHTER_LO - LIGHTER_R - CUT[0], CUT[2] - LIGHTER_HI - LIGHTER_R
    beside = NOTCH_W[1] - QUAY[1]                        # the quay beside a notch
    side_gap = (CUT[3] - CUT[1] - 2 * LIGHTER_R) / 2
    if bad or min(pocket) < 48 or NOTCH < 48 or beside < 48 or NOTCH_STEP > STEP_UP or side_gap >= 16:
        problems.append(f"the dock: BLUE or GREEN in 151 or 152 moves {bad}, or the pockets {pocket}, the notches "
                        f"{NOTCH}, the quay beside them {beside}, their steps {NOTCH_STEP}, the float's side {side_gap} "
                        f"from the cut's walls")
    lines.append(f"  16. nothing is lost at the dock: it is one place with the lower yard (the gateway) for every door, "
                 f"both ways, any hands (3. and 8. count it); 151 and 152 are come to on foot at every level of Q by the "
                 f"stair notches at the quay's ends ({NOTCH} wide, 2 steps of {NOTCH_STEP}, Q's water in them; the quay "
                 f"{beside} wide beside them), also with the float at rest before them (the pocket between its side and "
                 f"the end wall {pocket[0]} long and {CUT[3] - CUT[1]} wide); Q is left on foot at every level by the "
                 f"notches (2.); the float never leaves Q (its stops), never covers a frame's mouth, and shuts nobody in "
                 f"(a notch at each end; {side_gap:.0f} between its sides and the cut's walls, where nobody stands); a "
                 f"player in its way stops it and is not hurt; BLUE or GREEN left in 151 or 152 changes no other basin: "
                 f"{'yes' if not bad else 'no'}")
    DOCK_NUM.update(stream=stream_w, blue=blue_alone[0], west=got[LIGHTER_LO], east=got[LIGHTER_HI], drain=drain)
    return lines, problems


def bath_checks():
    """What "The left-handed room lab" asks of a room with an opening, checked on the swimming bath (the
    level's own records in SB_BOX) and on the left-handed bath's source: (1) no mirror the opening can see:
    every mirror is a pane, in the glass's own plane; (2) nothing in the bath moves by itself: no thing in it
    but the invisible markers, no light effect, no line special but the bath's own (mirrors, the opening,
    frames, doors, the way out); (3) every wall and flat is the game's own (made by tools/gfx*.py, so that
    lefthand.flip_all can flip it: it stops the build on any other). The water's surface is the one
    exception, and it is not in the copy: it is the control sector's (ajarwater.basin), FWATER1 unflipped.
    And since the secret way out is built by the player (2026-11-29): no line with Exit_Secret anywhere at
    load; the secret night room's two frames plain pair homes naming each other, its mouths SECRET_MOUTH; one
    secret sector in the level."""
    problems = []
    x1, y1, x2, y2 = SB_BOX
    inside = lambda p: x1 <= p[0] <= x2 and y1 <= p[1] <= y2
    mirrors = 0
    for key, props in list(m.lineprops.items()) + list(SB_SRC.lineprops.items()):
        a, b = tuple(key)
        if not (inside(a) and inside(b)):
            continue
        sp = props.get("special", 0)
        if sp == 182:
            mirrors += 1
            if not a[0] == b[0] == SB_GLASS:
                problems.append(f"the swimming bath: a mirror at {a}-{b}, which the opening can see")
        elif sp not in (0, 156, 130, 12):
            problems.append(f"the swimming bath: line special {sp} at {a}-{b} (only mirrors, the opening, frames, doors)")
    # the secret way out is built by the player: no line carries Exit_Secret at load, anywhere
    exits = [tuple(k) for mm in (m, SB_SRC) for k, props in mm.lineprops.items() if props.get("special") == EXIT_SECRET]
    if exits:
        problems.append(f"a line with Exit_Secret at load: {exits}")
    # the secret night room: two plain brass pair homes naming each other, their mouths SECRET_MOUTH
    frames = {t["id"]: tuple(t["args"]) for t in m.things if t["type"] == ajarmap.FRAME_T and t.get("id") in SBRASS}
    want = {SECRET_W: (SECRET_W, 0, SECRET_E, 0, ajarmap.PAIR_ANY), SECRET_E: (SECRET_E, 0, SECRET_W, 0, ajarmap.PAIR_ANY)}
    mouths = [m.lineprops.get(frozenset(((x, y - 32), (x, y + 32))), {}).get("id") for x, y in SECRET_MOUTHS.values()]
    if frames != want or mouths != [ajarmap.SECRET_MOUTH] * 2:
        problems.append(f"the secret night room's frames are not two plain pair homes naming each other ({frames}) or "
                        f"its mouths not {ajarmap.SECRET_MOUTH} ({mouths})")
    # three secret sectors (since 2026-12-02): the copy's passage, the dock's alcove and the cell under the deep end,
    # no two touching
    secrets = sum(1 for mm in (m, SB_SRC) for sec in mm.sectors if sec["special"] == 1024)
    boxes = []
    for mm, place in ((SB_SRC, lambda p: (_copy_x(p[0]), p[1] + SB_SHIFT[1])), (m, lambda p: p)):
        for poly, sec in zip(mm.polys, mm.sectors):
            if sec["special"] == 1024:
                pts = [place(p) for p in poly]
                boxes.append((min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts),
                              max(p[1] for p in pts)))
    touching = [(a, b) for i, a in enumerate(boxes) for b in boxes[i + 1:]
                if a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]]
    alcove = [b for b in boxes if b == ALCOVE]
    cell = [b for b in boxes if b == LCELL]
    if secrets != 3 or touching or not alcove or not cell:
        problems.append(f"{secrets} secret sectors in the level (the copy's passage, the dock's alcove and the cell are "
                        f"the three), touching {touching}, the alcove's {alcove}, the cell's {cell}")
    still = {MAPSPOT, W.BASIN_T, ajarmap.FRAME_T}
    for t in m.things:
        if inside((t["x"], t["y"])) and t["type"] not in still:
            problems.append(f"the swimming bath: thing {t['type']} at ({t['x']}, {t['y']}): nothing may stand in it")
    if SB_SRC.things:
        problems.append(f"the left-handed bath's source has {len(SB_SRC.things)} things")
    walls, flats = set(), set()
    _, _, sides, sectors, _ = SB_SRC.parts()
    for sd in sides:
        walls |= {sd[k] for k in ("texturetop", "texturemiddle", "texturebottom") if sd.get(k) not in (None, "-", "")}
    for d in sectors:
        flats |= {d["texturefloor"], d["textureceiling"]}
        if d.get("special", 0) not in (0, 1024) or d.get("lightfloor") or d.get("lightceiling"):
            problems.append(f"the swimming bath: a sector with a light effect or special: {d}")
    for name in sorted(walls | flats):
        if not name.startswith("AJ"):
            problems.append(f"the swimming bath: {name} is not the game's own and cannot be flipped")
    line = (f"  the swimming bath's opening (pane {SB_OPEN + 1}{', a mirror: AJAR_SBMIRROR' if SB_MIRROR else ''}): "
            f"{mirrors} mirror lines in it and its copy, all in the glass's plane x {SB_GLASS}; nothing stands in it; "
            f"its copy at {SB_COPY_BOX}, {len(sectors)} sectors, {len(walls)} wall textures and {len(flats)} flats, "
            f"all the game's own (the water's surface, FWATER1, is the control sector's and not flipped); no line "
            f"with Exit_Secret; the secret night room's frames {SECRET_W} and {SECRET_E} plain pair homes naming each "
            f"other, its mouths {ajarmap.SECRET_MOUTH}; {secrets} secret sectors (the copy's passage, the dock's "
            f"alcove, the cell under the deep end), no two touching")
    return line, problems


# --- the lodgers (PLAN.md, "MAP20 "High Water": the second version, as decided", 2: Ajar's own company) -------------
# Three, each kept to one place's frames by its args (enemies.zs, AjarLodger.Lets: args[1..4] the only frames it may
# use; args[0] it sleeps until the player is that near where it was placed). A frame with water standing in it (its
# basin HOLD or more over its sill) is shut to a lodger as one with a door in it is (AjarLodger.Flooded). Each stands
# on dry floor (no basin) near its place's frames, inside it (invisible, not solid) until it first knocks.
LODGER = 20005
LODGERS = [  # (place, where it is placed, wake radius, its frames, the lowest skill it is there on)
    ("the cooling hall", (3248, 704), 512, (111, 112, 113), 1),    # the walkway, east of 111
    ("the dock", (3488, 1440), 448, (151, 152), 2),                # the quay's east end, by the gateway
    ("the lock", (4000, 2344), 480, (131, 133, 135), 3),           # the upper yard at the lock's open sill
]
# where each place's lodger may stand (its frames' room, or beside it), and the frames no lodger may use
LODGER_BOX = {"the cooling hall": (2304, 0, 3328, 768), "the dock": (2432, 1408, 3584, 1760),
              "the lock": (3840, 1856, 4224, 2432)}
NO_LODGER = {141: "the swimming bath", 142: "the swimming bath", 101: "the plunge hall", 102: "the plunge hall",
             107: "the wheel house", 108: "the wheel house", 109: "the wheel house", 121: "the feed tank",
             BRASS_S: "the night room", BRASS_N: "the night room", SECRET_W: "the secret night room",
             SECRET_E: "the secret night room", 161: "the filter house", 162: "the filter house",
             163: "the filter house", 164: "the filter house"}


def _sector_at(x, y):
    """The level's sector at (x, y) (its last polygon that holds the point: as thingcheck finds it)."""
    found = None
    for poly, sec in zip(m.polys, m.sectors):
        n = False
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if (a[1] > y + .5) != (b[1] > y + .5) and x + .5 < a[0] + (y + .5 - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
                n = not n
        if n:
            found = sec
    return found


def lodger_checks():
    """Every lodger names only its own place's frames (never one of NO_LODGER), at least one (all 0 would be any
    frame), stands in its place's box on dry floor (no basin) clear of every other thing and of the fronts of frames
    and doors (AVOID), and is there from the skill decided; three in the level. A lodger moves no door: the measure's
    "nobody but the player moves a door" holds."""
    problems = []
    want = {place: (frames, skill) for place, _, _, frames, skill in LODGERS}
    basins = set(BASINS) | {TSBL}
    skills = m._skills()
    seen = []
    for i, t in enumerate(m.things):
        if t["type"] != LODGER:
            continue
        x, y = t["x"], t["y"]
        names = tuple(a for a in t.get("args", ())[1:5] if a)
        places = [p for p, (x1, y1, x2, y2) in LODGER_BOX.items() if x1 < x < x2 and y1 < y < y2]
        if len(places) != 1:
            problems.append(f"a lodger at ({x}, {y}) is in no one place's box ({places})")
            continue
        place = places[0]
        frames, skill = want[place]
        seen.append(place)
        if not names or any(n not in frames for n in names) or any(n in NO_LODGER for n in names):
            problems.append(f"{place}'s lodger at ({x}, {y}) names frames {names}: only {frames} are its own"
                            + "".join(f"; {n} is {NO_LODGER[n]}'s" for n in names if n in NO_LODGER))
        if skills[i] != skill:
            problems.append(f"{place}'s lodger is there from skill {skills[i]}, not {skill}")
        sec = _sector_at(x, y)
        if not sec or sec["id"] in basins:
            problems.append(f"{place}'s lodger at ({x}, {y}) stands in a basin (sector tag {sec and sec['id']})")
        for o in m.things:
            if o is t or o["type"] == MAPSPOT:
                continue
            if max(abs(o["x"] - x), abs(o["y"] - y)) < 20 + 20 + 8:
                problems.append(f"{place}'s lodger at ({x}, {y}) stands by thing {o['type']} at ({o['x']}, {o['y']})")
        for ax, ay in AVOID:
            if math.hypot(x - ax, y - ay) < 80:
                problems.append(f"{place}'s lodger at ({x}, {y}) stands before a frame or door at ({ax}, {ay})")
    if sorted(seen) != sorted(want):
        problems.append(f"the lodgers' places {sorted(seen)}, not {sorted(want)}")
    line = ("  the lodgers (Ajar's own company; a frame with water 16 or more over its sill is shut to them as one "
            "with a door in it): " + "; ".join(
                f"{place}'s at ({x}, {y}), awake within {wake}, frames {', '.join(map(str, frames))}, "
                f"{'every skill' if skill == 1 else f'skill {skill} and over'}"
                for place, (x, y), wake, frames, skill in LODGERS)
            + "; none uses a frame of the swimming bath, the plunge hall, the wheel house, the feed tank or a night "
            f"room, each stands on dry floor, and none moves a door: {'yes' if not problems else 'no'}")
    return line, problems


# --- the cell under the deep end (PLAN.md, "MAP20 "High Water": the second version, as decided", 3) ----------------
# The copy's water is the room's (a FOLLOW basin), so the cell's door is held while the swimming bath stands HOLD or
# more over the pit's floor. Its tenants (Doom's, deaf and asleep, facing the door) and its finds; a door of the Pair
# hung in a frame is a way through it to its twin's frame, as everywhere (the measure's ways are those of carrying).
CELL_SWIM_FROM, CELL_SWIM_TO = (-736, 40, SB_PIT), (-816, 352, PANE_SILL - REACH)    # 141's front, the opening
CELL_TENANTS = [(KNIGHT, 2), (REVENANT, 1), (IMP, 3)]  # skill 3 (thinned on 1 and 2 as placed monsters are)
CELL_NIGHT = [(KNIGHT, 1), (IMP, 1)]                    # ... and these more on 4 ("Night shift")
CELL_FINDS = [(83, -808, -2144), (17, -872, -2336), (17, -760, -2336)]     # a megasphere, two cell packs
CELL_NUM = {}           # the numbers map20.zs's MODE=11 reads (MapSpot 3152)
# the race (PLAN.md, "The race: a second answer, accepted"): (the twin's frame, the third door, its frame), as accepted
CELL_RACES = [(102, "BLUE", 101), (107, "GREEN", 109), (109, "GREEN", 107), (112, "BLUE", 113), (112, "GREEN", 113),
              (131, "GREEN", 135), (133, "BLUE", 131), (133, "BLUE", 135), (135, "GREEN", 131), (151, "GREEN", 152),
              (152, "GREEN", 151)]


def _cell_run(levels, links, seconds=60):
    """The bath with these links from these levels: (its trace a tic, the levels at the end)."""
    f = Flow(levels)
    f.links = list(links)
    trace = []
    for _ in range(seconds * TIC):
        f.tic()
        trace.append(f.w[TSB])
    return trace, f.w


def _first(trace, ok):
    """Seconds until ok(level) first holds (None: never)."""
    for i, v in enumerate(trace):
        if ok(v):
            return (i + 1) / TIC
    return None


def _settled(trace):
    rest = trace[-1]
    for i in range(len(trace) - 1, -1, -1):
        if abs(trace[i] - rest) > 1:
            return (i + 1) / TIC
    return 0.0


def cell_facts():
    lines, problems = [], []
    sill, f141, f142 = SB_PIT, FRAMES[141], FRAMES[142]
    held = lambda w: w - sill >= HOLD
    free = lambda w: not held(w)
    word = lambda w: "held" if held(w) else "free"
    top = _maxlevels()
    full = REST["BLUE in 142"]
    full = 0.0 if abs(full) < 0.05 else full
    leaf141 = (TSB, f141["sill"], TNS, SBRASS[SECRET_W]["sill"])       # a leaf in 141, its twin in a secret frame
    leaf142 = (TSB, f142["sill"], TNS, SBRASS[SECRET_W]["sill"])
    blue142 = (TSB, f142["sill"], FARS[BLUE]["basin"], FARS[BLUE]["sill"])
    green141 = (TSB, f141["sill"], FARS[GREEN]["basin"], FARS[GREEN]["sill"])
    # 17. the door against every level the bath rests at in the measure
    rests = {"as found": Flow().w[TSB], "BLUE in 142 (or taken down again)": full, "BLUE in 141": REST["BLUE in 141"]}
    ans, _ = _cell_run({TSB: full}, [leaf141])
    a142, _ = _cell_run({TSB: full}, [leaf142])
    both, _ = _cell_run({TSB: full}, [leaf141, blue142])
    again, _ = _cell_run({TSB: ans[-1]}, [leaf141, blue142])
    green, _ = _cell_run({TSB: full}, [green141])
    night = (TSB, f141["sill"], TN, BRASS[BRASS_S]["sill"])
    plain, _ = _cell_run({TSB: full}, [night])
    rests.update({"the answer": ans[-1], "a leaf in 142": a142[-1], "BLUE in 142 with the leaves": both[-1],
                  "GREEN in 141": green[-1], "a leaf in the night room": plain[-1]})
    # (water.zs: held while the water at the sill, max(w - sill, 0), is HOLD or more on either side; the cell's dry)
    bad = [k for k, v in rests.items() if held(v) != (max(v - sill, 0) >= HOLD)]
    if bad or not free(sill) or not held(sill + HOLD) or not free(ans[-1]):
        problems.append(f"the cell's door: held otherwise than at {HOLD} over its sill: {bad}")
    lines.append(f"  17. the cell under the deep end (the left-handed bath only: its pit's south wall at the floor, x "
                 f"{CELL_MOUTH[0][0]}..{CELL_MOUTH[1][0]}, east of its recess of 141; the room has plain tile there): a "
                 f"pressure door (tag {PD_CELL}, lamps {LAMP0 + PD_CELL - 40}), its sill {sill}, the copy's water on one "
                 f"side (a FOLLOW basin: the bath's level) and the cell's dry floor on the other; held while the water "
                 f"stands {HOLD} or more over its sill, the bath at {sill + HOLD} or over. At every level the measure "
                 f"rests the bath at: " + ", ".join(f"{k} {v:.1f} {word(v)}" for v, k in sorted(
                     ((v, k) for k, v in rests.items()), reverse=True)) + f"; held at every level of {sill + HOLD} "
                 f"or over and free under it, as at {sill} (dry): " + ("yes" if not bad and free(sill) and held(sill + HOLD) else "no"))
    # 18. the answer
    t_free, t_rest = _first(ans, free), _settled(ans)
    if t_free is None or abs(ans[-1] - sill) > 0.5:
        problems.append(f"the answer does not free the cell's door: the bath rests at {ans[-1]:.1f}")
    if REACHED["BLUE in 142"] is None or full < PANE_SILL - REACH:
        problems.append("the answer: BLUE in 142 does not bring the bath to the opening")
    lines.append(f"  18. the answer: BLUE in 142 brings the bath to {full:.1f} (10.); taken down again the water stays; "
                 f"a leaf hung in 141 under the water ({full - f141['sill']:.0f} deep at its sill) is shut, alone; its "
                 f"twin swum through the fourth pane into the copy (the bath at {full:.0f}, the sill {PANE_SILL}), "
                 f"through its door and passage, hung in a secret brass frame ({SECRET_W} or {SECRET_E}): the bath runs "
                 f"out down the grate, the copy with it, under {sill + HOLD} (the door free) {t_free or 0:.1f} s after "
                 f"the hanging and at {ans[-1]:.1f} (within 1) after {t_rest:.1f} s; back through the passage and down "
                 f"the copy's steps into its dry pit: USE, the door opens. MODE=11 walks and swims it")
    # 19. what is not the answer
    t24 = {k: _first(tr, lambda v: v < PANE_SILL - REACH) for k, tr in (("green", green), ("plain", plain))}
    p0, p1 = CELL_SWIM_FROM, CELL_SWIM_TO
    swim = math.dist(p0, p1) / SWIM / TIC
    if held(a142[-1]) is False or held(both[-1]) is False or t24["green"] is None or t24["green"] >= swim \
            or t24["plain"] is None or t24["plain"] >= swim:
        problems.append("a 'not answer' of the cell's opens its door or lets the player into the copy: "
                        f"{a142[-1]:.1f} {both[-1]:.1f} {t24} (the swim {swim:.2f} s)")
    ways = CARRY + BEHIND_SLUICE + BEHIND_GATE + SECRET_WAYS
    worst = {t: (top[t] if BASINS[t]["kind"] == W.NORMAL else 0) for t in BASINS}
    from_night = "copy" in _reach_in("night", ways, {**worst, TSB: plain[-1]})
    if from_night:
        problems.append("from the night room the copy is reached with the bath dry")
    lines.append(f"  19. not the answer: a leaf in 142 (not 141), its twin in a secret frame: the bath rests at "
                 f"{a142[-1]:.1f} (142's sill), {a142[-1] - sill:.0f} over the door's sill: {word(a142[-1])}; BLUE "
                 f"left in 142 while the leaves hang (141, a secret frame): the bath held at {both[-1]:.1f}: "
                 f"{word(both[-1])}; GREEN in 141 (hung from the room's pit, under the water): the bath at "
                 f"{green[-1]:.1f}, the door {word(green[-1])}, but under {PANE_SILL - REACH} {t24['green']:.2f} s after "
                 f"the hanging, and the swim from 141's front to the opening ({math.dist(p0, p1):.0f} at {SWIM} a tic) "
                 f"takes {swim:.2f} s: nobody gets into the copy; a leaf in the plain night room ({BRASS_S} or "
                 f"{BRASS_N}), its twin in 141: the bath at {plain[-1]:.1f}, the door {word(plain[-1])}, but the "
                 f"player is not in the copy (hung there last, from the night room the copy is "
                 f"{'reached' if from_night else 'not reached'} with the bath dry; its twin hung in 141 last, under "
                 f"{PANE_SILL - REACH} {t24['plain']:.2f} s after, as GREEN in 141)")
    # 19 (cont.): a later draining, from outside: the twin in any other frame, BLUE, GREEN or nothing in another frame
    # of that frame's basin (or in 142), every basin at its highest and the bath full, the leaf hung in 141 last: does
    # the bath stay at -24 or over for the swim and then fall to -144 or under by itself?
    # "The race", a second answer (PLAN.md, "MAP20: the cell under the deep end", "The race: a second answer, accepted";
    # decided 2026-12-02 by the session on Fable): the twin hung where a third door drains its basin, the leaf hung in 141
    # last and the swim made before the bath falls under -24; the copy is left by its steps at any level, so nothing is
    # lost by it. The build fails only if the list changes (a change to the level that opens or shuts one is noticed).
    tried, races = 0, []
    start = {t: top[t] for t in BASINS if BASINS[t]["kind"] == W.NORMAL}
    start[TSB] = full
    outside = {**{n: f for n, f in FRAMES.items() if n not in (141, 142)}, **BRASS}
    for x, fx in sorted(outside.items()):
        ys = [n for n, f in list(FRAMES.items()) + list(BRASS.items()) if n != x and (f["basin"] == fx["basin"] or n == 142)]
        for other in [None] + [(d, y) for d in (BLUE, GREEN) for y in ys]:
            links = [(TSB, f141["sill"], fx["basin"], fx["sill"])]
            if other:
                g, fy = FARS[other[0]], _frame(other[1])
                links.append((fy["basin"], fy["sill"], g["basin"], g["sill"]))
            tr, _ = _cell_run(start, links, seconds=90)
            tried += 1
            window = _first(tr, lambda v: v < PANE_SILL - REACH)
            window = 90.0 if window is None else window
            freed = _first(tr, free)
            if freed is not None and window >= swim:
                races.append((x, None if not other else ("BLUE" if other[0] == BLUE else "GREEN"),
                              other[1] if other else None, window, freed))
    found = sorted((x, d, y) for x, d, y, _, _ in races)
    if found != sorted(CELL_RACES):
        problems.append(f"the race (a second answer to the cell, accepted as 11): now {found}, not {sorted(CELL_RACES)}")
    CELL_NUM["races"] = races
    lines.append(f"      also answers, by a race (accepted 2026-12-02: PLAN.md, \"The race\"): the twin hung where a third "
                 f"door drains its basin, the leaf hung in 141 last (every basin at its highest and the bath at {full:.0f}; "
                 f"{tried} hangings looked at, the twin in each of {len(outside)} other frames with BLUE, GREEN or nothing "
                 f"in another frame of its basin or in 142, 90 s each), the bath stays at {PANE_SILL - REACH} or over for "
                 f"longer than the swim ({swim:.2f} s) and frees the door later by itself: {len(races)}, "
                 + ", ".join(f"the twin in {x}" + (f" and {d} in {y}" if d else "") + f" (at -24 or over {w:.1f} s, "
                             f"free after {fr:.1f} s)" for x, d, y, w, fr in races)
                 + f"; the list as accepted: " + ("yes" if found == sorted(CELL_RACES) else "no"))
    CELL_NUM.update(free=round(t_free * TIC), rest=round(t_rest * TIC), both=round(both[-1] * 100),
                    again=round((_first(again, held) or 0) * TIC))
    # 20. nothing is lost, and the tenants
    inside = []
    for links in ([leaf141, (FARS[BLUE]["basin"], FARS[BLUE]["sill"], TNS, 0)],      # BLUE in the other secret frame
                  [leaf141, (TNS, 0, FARS[GREEN]["basin"], FARS[GREEN]["sill"])],    # GREEN there
                  []):                                                                 # the twin taken down again
        tr, _ = _cell_run({TSB: ans[-1]}, links, seconds=60)
        inside.append(max(tr))
    if max(inside) >= sill + HOLD:
        problems.append(f"from inside the copy the bath is raised: {inside}")
    lines.append(f"  20. nothing is lost at the cell: the copy is left by its steps at any level (13.), so is the cell, "
                 f"by its door, while the water at its sill is under {HOLD}; the door shuts itself only when the water "
                 f"comes (never on anyone: it waits), and water comes to the bath only by a door hung in 141 or 142 or "
                 f"a leaf there linked to a fuller basin, from outside the cell (no thief in the level, and no lodger uses "
                 f"141 or 142): from the answer's rest, from inside the copy, its passage and the secret night room, BLUE "
                 f"in the other secret frame, GREEN there, or the twin taken down again leave the bath at "
                 f"{max(inside):.1f} at the most for 60 s: nobody is in the cell when it shuts; again, BLUE hung in 142 "
                 f"with the leaves still in 141 and the secret frame brings it to {sill + HOLD} {CELL_NUM['again'] / TIC:.1f}"
                 f" s after and the door shuts. Once the leaf hangs in 141 and its twin in a secret frame, the room's "
                 f"pit and the secret night room are one place through the Pair at any level: the copy is then come into "
                 f"on foot, dry, but only after the swim that put the twin there")
    return lines, problems


def cell_checks():
    """The cell under the deep end: nothing stands in the bath or its copy but in the cell (its tenants and finds) and the
    door's own thing; the cell is shut at load (its door's ceiling at its floor) and no line a monster or a sound passes
    leads out of it but the shut door's; the tenants in it, deaf, facing the door, clear of its walls and its front."""
    problems = []
    x1, y1, x2, y2 = SB_MARKER_BOX
    cx1, cy1, cx2, cy2 = LCELL
    in_cell = lambda t: cx1 < t["x"] < cx2 and cy1 < t["y"] < cy2
    still = {MAPSPOT, W.BASIN_T, ajarmap.FRAME_T, lefthand.LEFTHANDED_T}
    for t in m.things:
        if x1 <= t["x"] <= x2 and y1 <= t["y"] <= y2 and not in_cell(t) and t["type"] not in still \
                and not (t["type"] == W.PDOOR_T and t["args"][0] == PD_CELL):
            problems.append(f"the left-handed bath: thing {t['type']} at ({t['x']}, {t['y']}): only the cell's may stand in it")
    verts, lds, sds, secs, _ = m.parts()
    door = [i for i, s in enumerate(m.sectors) if s["id"] == PD_CELL]
    lamps = [i for i, s in enumerate(m.sectors) if s["id"] == LAMP0 + PD_CELL - 40]
    inner = {LCELL_SECTOR} | {i for i in lamps if m.sectors[i].get("raw", {}).get("moreids") is None}
    if len(door) != 1 or len(lamps) != 2 or len(inner) != 2:
        problems.append(f"the cell's door: sectors {door}, lamps {lamps}")
    door = door[0] if door else -1
    shut = door >= 0 and secs[door]["heightceiling"] == secs[door]["heightfloor"]
    leaks = []
    for ld in lds:
        a = sds[ld["sidefront"]]["sector"]
        b = sds[ld["sideback"]]["sector"] if "sideback" in ld else None
        if b is None or (a in inner) == (b in inner):
            continue
        other = b if a in inner else a
        if other != door:
            leaks.append((verts[ld["v1"]], verts[ld["v2"]]))
        elif ld.get("special") not in (None, 11) or not ld.get("playeruse"):
            leaks.append((verts[ld["v1"]], verts[ld["v2"]], ld.get("special")))
    joins = [j for j in m.joins if any(x1 <= p[0] <= x2 and p[1] <= SB_SHIFT[1] for p in j)]
    if not shut or leaks or joins != [CELL_MOUTH]:
        problems.append(f"the cell is not shut at load ({shut}) or a way leads out of it but its door: {leaks}, joins {joins}")
    skills = m._skills()
    tenants = [(t, s) for t, s in zip(m.things, skills) if t["type"] in MONSTERS and in_cell(t)]
    for t, s in tenants:
        if not t.get("ambush") or t["angle"] != 90:
            problems.append(f"a tenant of the cell at ({t['x']}, {t['y']}) is not deaf or does not face the door")
        r = R.get(t["type"], 20)
        if not (cx1 + r + 16 <= t["x"] <= cx2 - r - 16 and cy1 + r + 16 <= t["y"] <= cy2 - r - 16):
            problems.append(f"a tenant of the cell at ({t['x']}, {t['y']}) is not clear of its walls")
    on3 = sorted(t["type"] for t, s in tenants if s <= 3)
    want = sorted(k for k, n in CELL_TENANTS for _ in range(n))
    if on3 != want:
        problems.append(f"the cell's tenants on skill 3: {on3}, not {want}")
    count = lambda lv: len([1 for t, s in tenants if s <= lv])
    names = {KNIGHT: "hell knight", REVENANT: "revenant", IMP: "imp"}
    line = (f"      the cell (x {cx1}..{cx2}, y {cy1}..{cy2}, {cx2 - cx1} by {cy2 - cy1}, floor {SB_PIT}, one sector, special 1024: the "
            f"level's third secret) is shut at load (its door's ceiling at its floor) and no line leads out of it "
            f"but the shut door's: {'yes' if shut and not leaks else 'no'}; nothing stands in the bath or its copy but "
            f"in the cell: {'yes' if not any('only the cell' in p for p in problems) else 'no'}; the copy's marker's "
            f"box {SB_COPY_BOX} grown to {SB_MARKER_BOX} to hold it (its tenants and finds are left-handed), the cell's "
            f"lines off the automap until the player stands in it (a marker of its own); its tenants, deaf, asleep and "
            f"facing the door, {count(1)} on skill 1, {count(2)} on 2, {count(3)} on 3, {count(4)} on 4: "
            + "; ".join(f"{names[t['type']]} ({t['x']}, {t['y']}){'' if s <= 3 else ' (4)'}" for t, s in tenants)
            + "; its finds: a megasphere and two cell packs: " + ("yes" if not problems else "no"))
    return line, problems


# --- nobody shut in on the dry side of a held pressure door (PLAN.md, "MAP20: a second way out of the changing room,
# and the slow music after the Pair's company", 2026-12-17) ----------------------------------------------------------
# Vadim, 2026-12-17, stuck in the swimming bath and the changing room: back from the left-handed bath by its steps, the
# bath low (the pane is come to only by swimming), P's pressure door held (BLUE in P: P rests at 96 or 224) and no door
# in hand. CARRY takes a pressure door as passable ("the basin behind it can always be emptied"), which is not so for a
# player on its dry side with empty hands. This check takes every pressure door as shut: with empty hands (CARRY
# without the ways through a pressure door, with the squeezes), the bolts drawn, every basin at its highest and the
# swimming bath dry, at -96 and full, from every place (the copy, the secret night room and the night room included)
# the player reaches every place a door hangs in (the night room's too), or a place where a door of the basin that
# holds such a pressure door hangs, from which (that door down, the pressure door open) the place is reached.
PRESSURE_WAYS = {("cr0", "p"): PD_P, ("p", "cr0"): PD_P, ("c", "pass"): PD_E2, ("pass", "c"): PD_E2,
                 ("ly", "k"): PD_K, ("k", "ly"): PD_K}         # CARRY's ways that pass only a pressure door
PRESSURE_BASIN = {PD_P: TP, PD_E2: TC, PD_K: TK}             # ... and the basin each holds back
EMPTY_WAYS = [("ly", "uy", None), ("uy", "ly", None),         # the squeeze stair (both ways, empty hands)
              ("k", "uy", None)]                              # the lock's squeeze and the stair behind it


def dry_side_ways(carry=None):
    carry = CARRY if carry is None else carry
    return [w for w in carry + BEHIND_SLUICE + BEHIND_GATE + SECRET_WAYS if (w[0], w[1]) not in PRESSURE_WAYS] \
        + EMPTY_WAYS


def dry_side_facts(carry=None):
    """(the line, the problems, the misses): the misses as (start, the bath, [places not reached])."""
    problems, misses = [], []
    for w in PRESSURE_WAYS:
        if (w[0], w[1], None) not in CARRY:
            problems.append(f"the dry side's check: {w} is not one of CARRY's ways")
    ways = dry_side_ways(carry)
    top = _maxlevels()
    worst = {t: (top[t] if BASINS[t]["kind"] == W.NORMAL else 0) for t in BASINS}
    targets = sorted({f["place"] for f in FRAMES.values()} | {"night", "snight"})
    starts = sorted({w[0] for w in ways} | {w[1] for w in ways})
    full = REST["BLUE in 142"]
    baths = {"dry": BASINS[TSB]["floor"], "at -96": -96, "full": 0.0 if abs(full) < 0.05 else full}
    excused = 0
    for name, v in baths.items():
        lv = {**worst, TSB: v}
        for a in starts:
            got = _reach_in(a, ways, lv)
            miss = [b for b in targets if b not in got and b != "snight"]
            for b in list(miss):      # the water's own door reached: down with it, the pressure door opens
                for w, tag in PRESSURE_WAYS.items():
                    t = PRESSURE_BASIN[tag]
                    if {f["place"] for f in FRAMES.values() if f["basin"] == t} & got \
                            and b in _reach_in(a, ways + [(w[0], w[1], None)], lv):
                        miss.remove(b)
                        excused += 1
                        break
            if miss:
                misses.append((a, name, miss))
    for a, name, miss in misses:
        problems.append(f"with every pressure door held and empty hands, from {a} (the bath {name}) no way to "
                        + ", ".join(miss))
    line = (f"  21. nobody is shut in on the dry side of a held pressure door ({len(PRESSURE_WAYS) // 2} of CARRY's ways "
            f"pass one: P's from the changing room, E2, K's from the lower yard): with every pressure door held, empty "
            f"hands (the squeezes too), the bolts drawn, every basin at its highest and the swimming bath dry, at -96 "
            f"and full, from each of {len(starts)} places every place a door hangs in ({len(targets) - 1}, the night "
            f"room's with them) is reached: " + ("yes" if not misses else "no")
            + (f" ({excused} of them only past the water's own door, down)" if excused else "") + "; the changing room and the swimming "
            f"bath by the back stair (its door bolted as the gallery's, drawn from the ledge on), the copy and the "
            f"secret night room by the bath; the secret night room itself only with the bath at {PANE_SILL - REACH} or "
            f"over (the swim), as ever")
    return line, problems, misses


# --- the filter house's measure (PLAN.md, "The blank door in MAP20: the filter house") -----------------------------
# The house's three basins and the two far sides, by the level's own rule (Flow). What hangs in 161 outside (nothing,
# BLUE, GREEN), where the blank is cut (once, for good) and where it hangs: a link between the cut frame and that one.
# The cell's door is free while F stands under F_FLOOR + HOLD; the cabinet opens once G has stood at G_MARK or over for
# G_SECONDS. Water levels are numbers, so the search below is stopped at H_CAP states (nearest first); what is claimed
# of every state is then checked by fixed recipes run from each state seen.
H_KEY = F_FLOOR + HOLD
H_CAP = 3000
H_REST = {}             # each named house run: (where its basin rests, seconds until what it is for, from the hanging)
HOUSE_NUM = {}          # the numbers map20.zs compares (MapSpot 3170)


def _hlinks(out, cut, hung):
    """The links of the house: `out` hanging in 161 (None, BLUE, GREEN); the blank cut at `cut`, hung in `hung`."""
    links = []
    if out:
        f, g = FRAMES[161], FARS[out]
        links.append((f["basin"], f["sill"], g["basin"], g["sill"]))
    if cut and hung:
        f, g = HFRAMES[hung], HFRAMES[cut]
        links.append((f["basin"], f["sill"], g["basin"], g["sill"]))
    return links


def _hrest(levels, links, seconds=180, exact=False):
    """Runs the house from `levels` (W, F, G) with `links` until it rests: (W, F, G) at rest (whole numbers unless
    `exact`), whether the float held its mark, the seconds until the last change, the seconds until F first stood
    under H_KEY (None: never), until the float first held (None)."""
    f = Flow({TW: levels[0], TF: levels[1], TG: levels[2]})
    f.links = list(links)
    over, held, t_end, key_at, cab_at = 0, False, 0, None, None
    for t in range(seconds * TIC):
        was = (f.w[TW], f.w[TF], f.w[TG])
        for a, b, q in [(a, b, f.q(a, sa, b, sb)) for a, sa, b, sb in f.links]:
            f.move(a, b, q)
        moved = max(abs(f.w[x] - y) for x, y in zip((TW, TF, TG), was))
        over = over + 1 if f.w[TG] >= G_MARK else 0
        if not held and over >= G_SECONDS * TIC:
            held, cab_at = True, (t + 1) / TIC
        if key_at is None and f.w[TF] < H_KEY:
            key_at = (t + 1) / TIC
        if moved > 0.002:
            t_end = t + 1
        elif t + 1 - t_end > 3 * TIC and not 0 < over < G_SECONDS * TIC:
            break
    lv = tuple(f.w[x] if exact else float(round(f.w[x])) for x in (TW, TF, TG))
    return lv, held, t_end / TIC, key_at, cab_at


def _house_runs():
    """The named house runs: (name, from levels, links, the basin read, what for, meant: True / False / None (a step),
    a wait the house asks for?)."""
    dry, found = (W_FLOOR, F_BRIM, G_FLOOR), (W_FLOOR, F_BRIM, G_FLOOR)
    runs = [("BLUE in 161", found, _hlinks(BLUE, None, None), TW, "the intake at its kerb 0", None, True),
            ("GREEN in 161, the intake full", (0, F_BRIM, G_FLOOR), _hlinks(GREEN, None, None), TW, "the intake dry",
             None, False),
            ("the key: GREEN in 161, BLANK 162-163", found, _hlinks(GREEN, 163, 162), TF,
             f"the cell's door free (F under {H_KEY})", True, True),
            ("the cabinet: W full, BLUE in 161, BLANK 162-164", (0, F_BRIM, G_FLOOR), _hlinks(BLUE, 164, 162), TG,
             f"the float's mark {G_MARK}, {G_SECONDS} s", True, True),
            ("cut at 163: BLUE in 161, BLANK 163-164", (0, F_BRIM, G_FLOOR), _hlinks(BLUE, 163, 164), TG,
             f"the float's mark {G_MARK}, {G_SECONDS} s", False, False),
            ("cut at 164, the buckets: BLANK 164-163", found, _hlinks(None, 164, 163), TF,
             f"the cell's door free (F under {H_KEY})", None, True)]
    return runs, dry


def house_facts():
    lines, problems = [], []
    runs, _ = _house_runs()
    lines.append(f"  22. the filter house (PLAN.md, \"The blank door in MAP20: the filter house\"): W the intake "
                 f"{BASINS[TW]['area']} in plan (the well, its steps, the culvert and the chamber in the yard), floor "
                 f"{W_FLOOR}, brim 0, found dry, frames 161 (the chamber's, a frame of the lower yard) and 162 (the "
                 f"well's); F the clear-water tank {BASINS[TF]['area']}, floor {F_FLOOR}, brim {F_BRIM}, found full, "
                 f"frame 163, the cell's door free under {H_KEY}; G the wash-water tower {BASINS[TG]['area']}, floor "
                 f"{G_FLOOR}, rim {G_BRIM}, found dry, frame 164, the float's mark {G_MARK} held {G_SECONDS} s opens "
                 f"the cabinet")
    lines.append(f"      {'hanging (from)':52} {'basin':5} {'rests at':>9} {'after':>8} {'reached':>8}  for")
    for name, lv, links, watch, what, meant, wait in runs:
        r, held, t_end, key_at, cab_at = _hrest(lv, links, exact=True)
        rest = r[(TW, TF, TG).index(watch)]
        if "mark" in what:
            at = cab_at
        elif "free" in what:
            at = key_at
        elif "kerb" in what:
            at = _first_at(lv, links, lambda w: w[0] >= -0.5)
        else:
            at = _first_at(lv, links, lambda w: w[0] <= W_FLOOR + 0.5)
        H_REST[name] = (r, at, t_end)
        tt = f"{at:.1f} s" if at is not None else "-"
        lines.append(f"      {name:52} {SHORT[watch]:5} {rest:9.1f} {t_end:6.1f} s {tt:>8}  {what}: "
                     f"{'yes' if at is not None else 'no'}{'' if meant is None else ' (meant)' if meant else ' (not meant)'}")
        if meant is True and at is None:
            problems.append(f"the filter house, {name}: {what} not reached")
        if meant is False and at is not None:
            problems.append(f"the filter house, {name}: {what} reached, which it must not be")
    # the buckets, cut at 164: the tank into the dry tower, the tower out by GREEN, and again
    lv, rounds, steps = (W_FLOOR, F_BRIM, G_FLOOR), 0, []
    key_round = None
    while rounds < 4 and key_round is None:
        rounds += 1
        r, _, t1, key_at, _ = _hrest(lv, _hlinks(None, 164, 163), exact=True)
        steps.append(f"round {rounds}: BLANK in 163, F {lv[1]:.1f} to {r[1]:.1f} and G to {r[2]:.1f} in {t1:.1f} s")
        if key_at is not None:
            key_round = rounds
            HOUSE_NUM["bucket"] = (r, key_at)
            break
        lv = r
        r, _, t2, _, _ = _hrest(lv, _hlinks(GREEN, 164, 162), exact=True)
        steps.append(f"GREEN in 161 and BLANK in 162, G {lv[2]:.1f} to {r[2]:.1f} in {t2:.1f} s")
        lv = r
    lines.append("      the buckets, cut at 164 (from as found): " + "; ".join(steps)
                 + f": the cell's door free in round {key_round}")
    if key_round != 2:
        problems.append(f"the filter house: cut at 164 the key comes in round {key_round} of the buckets, not 2")
    # the waits the house asks for
    slow = [f"{n} {H_REST[n][1]:.1f} s" for n, _, _, _, _, _, wait in runs
            if wait and H_REST[n][1] is not None and not WAIT[0] <= H_REST[n][1] <= WAIT[1]]
    lines.append(f"      the waits (the time until what each is for, from its hanging) in the level's band "
                 f"{WAIT[0]}..{WAIT[1]} s: " + ("all" if not slow else "not " + ", ".join(slow)))
    s_lines, s_problems = _house_search()
    return lines + s_lines, problems + s_problems


def _first_at(lv, links, ok, seconds=120):
    f = Flow({TW: lv[0], TF: lv[1], TG: lv[2]})
    f.links = list(links)
    for t in range(seconds * TIC):
        f.tic()
        if ok((f.w[TW], f.w[TF], f.w[TG])):
            return (t + 1) / TIC
    return None


def _house_search():
    """Every state the house can be brought to from as found (nearest first, to H_CAP): what hangs in 161, the cut,
    where the blank hangs, the three levels at rest, whether the key and the cabinet have been had. Then the claims."""
    lines, problems = [], []
    start = (None, None, None, float(W_FLOOR), float(F_BRIM), float(G_FLOOR), False, False)
    cache = {}

    def rest(lv, links):
        k = (lv, tuple(links))
        if k not in cache:
            cache[k] = _hrest(lv, links)
        return cache[k]

    def moves(s):
        out, cut, hung, w, f, g, key, cab = s
        res = [(f"{_CNAME[o]} in 161", (o, cut, hung)) for o in (None, BLUE, GREEN) if o != out]
        if cut is None:
            res += [(f"cut at {n}", (out, n, None)) for n in HFRAMES]
        else:
            res += [(f"BLANK in {n}", (out, cut, n)) for n in HFRAMES if n not in (cut, hung)]
            if hung:
                res.append(("BLANK down", (out, cut, None)))
        for name, (o, c, h) in res:
            r, held, t, key_at, _ = rest((w, f, g), _hlinks(o, c, h))
            yield name, t, (o, c, h) + r + (key or key_at is not None, cab or held)

    seen, todo, edges = {start: None}, [start], {}
    stopped = False
    while todo and not stopped:
        nxt = []
        for s in todo:
            for name, t, n in moves(s):
                edges.setdefault(s, []).append((name, t, n))
                if n not in seen:
                    seen[n] = (s, name, t)
                    nxt.append(n)
            if len(seen) >= H_CAP:
                stopped = True
                break
        todo = nxt

    def path(s):
        out = []
        while seen[s]:
            p, name, t = seen[s]
            out.append(name)
            s = p
        return list(reversed(out))

    def shortest(goal, cut):
        best = [s for s in seen if goal(s) and s[1] == cut]
        return min((path(s) for s in best), key=len) if best else None
    # the fixed recipes, from each state seen: the key (every cut), the cabinet (cut at 162 or 164)
    recipe_key = {162: [GREEN, 163], 163: [GREEN, 162], 164: [GREEN, 163, 162, 163, 162, 163, 162, 163]}
    recipe_cab = {162: [BLUE, 164], 164: [BLUE, 162]}

    def do(s, acts):
        out, cut, hung, w, f, g, key, cab = s
        for a in acts:
            if a in (BLUE, GREEN):
                if out == a:
                    continue
                out = a
            else:
                if hung == a:
                    continue
                hung = a
            r, held, _, key_at, _ = rest((w, f, g), _hlinks(out, cut, hung))
            w, f, g = r
            key, cab = key or key_at is not None, cab or held
        return key, cab
    bad_key, bad_cab, counted = {}, {}, {}
    for s in seen:
        if s[1] is None:
            continue
        counted[s[1]] = counted.get(s[1], 0) + 1
        if not do(s, recipe_key[s[1]])[0]:
            bad_key[s[1]] = bad_key.get(s[1], 0) + 1
        if s[1] in recipe_cab and not do(s, recipe_cab[s[1]])[1]:
            bad_cab[s[1]] = bad_cab.get(s[1], 0) + 1
    cab_163 = [s for s in seen if s[1] == 163 and s[7]]
    g_top = {c: max((s[5] for s in seen if s[1] == c), default=None) for c in HFRAMES}

    def without(door):
        sub, todo2 = {start}, [start]
        while todo2:
            s = todo2.pop()
            for name, t, n in edges.get(s, []):
                if name.startswith(_CNAME[door]) or n in sub:
                    continue
                sub.add(n)
                todo2.append(n)
        return any(s[6] for s in sub), any(s[7] for s in sub), len(sub)
    key_no_green, cab_no_green, n_ng = without(GREEN)
    key_no_blue, cab_no_blue, n_nb = without(BLUE)
    # (without the blank: nothing in the house moves but W, by 161)
    still = all(s[4] == F_BRIM and s[5] == G_FLOOR for s in seen if s[1] is None)
    longest = max(t for v in edges.values() for _, t, _ in v)
    lines.append(f"  23. the search over the house (what hangs in 161, the cut, where the blank hangs, each move run to "
                 f"rest): {len(seen)} states{' (stopped there: the levels are numbers)' if stopped else ''}, the "
                 f"longest move {longest:.1f} s. The quickest: " + "; ".join(
                     f"{what} cut at {c}: " + (f"{len(p)} actions ({', '.join(p)})" if p else "never")
                     for what, goal in (("the key", lambda s: s[6]), ("the cabinet", lambda s: s[7]),
                                        ("both", lambda s: s[6] and s[7]))
                     for c in sorted(HFRAMES) for p in [shortest(goal, c)]))
    lines.append(f"  24. nothing lost in the house: from each state seen with a cut made ({', '.join(f'cut at {c}: {n}' for c, n in sorted(counted.items()))}) "
                 f"the key by a fixed recipe (GREEN in 161, the blank to the other end; cut at 164 the buckets): "
                 f"{'yes' if not bad_key else 'no ' + str(bad_key)}; the cabinet, cut at 162 or 164 (BLUE in 161, the "
                 f"blank to the other end): {'yes' if not bad_cab else 'no ' + str(bad_cab)}; cut at 163 never (G at "
                 f"its highest {g_top[163]:.0f}, the tank {F_BRIM - F_FLOOR} deep, the mark {G_MARK}): "
                 f"{'yes' if not cab_163 else 'no'}; the highest G by the cut: "
                 + ", ".join(f"{c} {g_top[c]:.0f}" for c in sorted(g_top) if g_top[c] is not None)
                 + f". Without GREEN ({n_ng} states) the key: {'got' if key_no_green else 'never'} (meant never); "
                 f"without BLUE ({n_nb} states) the cabinet: {'got' if cab_no_blue else 'never'} (meant never); "
                 f"before the cut nothing in the house moves but W, by 161: {'yes' if still else 'no'}. (A leaf of the "
                 f"Pair in 161 brings or takes water as BLUE or GREEN does: the claims are of water from outside "
                 f"through 161)")
    if bad_key:
        problems.append(f"the filter house: the key not got by its recipe from {bad_key}")
    if bad_cab:
        problems.append(f"the filter house: the cabinet not got by its recipe from {bad_cab}")
    if cab_163:
        problems.append("the filter house: the cabinet got with the cut at 163")
    if key_no_green:
        problems.append("the filter house: the key got without GREEN")
    if cab_no_blue:
        problems.append("the filter house: the cabinet got without BLUE")
    if not still:
        problems.append("the filter house: something in it moves before the cut")
    HOUSE_NUM["states"] = len(seen)
    return lines, problems


_CNAME = {None: "nothing", BLUE: "BLUE", GREEN: "GREEN"}


def house_seal():
    """25. No door goes into the filter house or out of it: from its hall, through every two-sided line that is not
    the squeeze's (a door does not go through), glass or a grating (nothing does) or a frame's portal (the house's
    frames open only onto one another: no door but the blank hangs in them), only the house's own sectors are come to;
    and the lines that part it from the level are those three kinds only. The lodgers keep out of 161..164 (NO_LODGER)
    and there is no thief in the level (none walks into the house by a frame)."""
    polys = m.polys

    def segs(p):
        return list(zip(p, p[1:] + p[:1]))
    flagged = []                    # (a, b, kind) of the lines a walker cannot cross
    for key, props in m.lineprops.items():
        k = list(key)
        if len(k) != 2:
            continue
        if props.get("id") == ajarmap.SQUEEZE:
            flagged.append((k[0], k[1], "the squeeze"))
        elif props.get("blocking") and props.get("mid") == "AJGLAS":
            flagged.append((k[0], k[1], "glass"))
        elif props.get("blocking") and props.get("mid") == "AJGRIL":
            flagged.append((k[0], k[1], "a grating"))
        elif props.get("special") == 156:
            flagged.append((k[0], k[1], "a frame's portal"))

    def overlap(a, b, c, d):
        """The part of a-b that c-d (collinear) covers, or None."""
        if a[0] == b[0] == c[0] == d[0]:
            lo, hi = max(min(a[1], b[1]), min(c[1], d[1])), min(max(a[1], b[1]), max(c[1], d[1]))
            return ((a[0], lo), (a[0], hi)) if hi > lo else None
        if a[1] == b[1] == c[1] == d[1]:
            lo, hi = max(min(a[0], b[0]), min(c[0], d[0])), min(max(a[0], b[0]), max(c[0], d[0]))
            return ((lo, a[1]), (hi, a[1])) if hi > lo else None
        return None

    def kind_of(seg):
        for a, b, kd in flagged:
            o = overlap(seg[0], seg[1], a, b)
            if o and o == seg or o and sorted(o) == sorted(seg):
                return kd
        return None
    box = (HOUSE[0] - 80, G_BOX[1] - 80, HOUSE[2] + 80, LY[1] + 80)
    near = [i for i, p in enumerate(polys) if min(q[0] for q in p) < box[2] and max(q[0] for q in p) > box[0]
            and min(q[1] for q in p) < box[3] and max(q[1] for q in p) > box[1]]
    edges = {i: segs(polys[i]) for i in near}
    adj = {i: [] for i in near}
    for i in near:
        for j in near:
            if j <= i:
                continue
            for a, b in edges[i]:
                for c, d in edges[j]:
                    o = overlap(a, b, c, d)
                    if o:
                        adj[i].append((j, o))
                        adj[j].append((i, o))
    start = _sector_index_at((FH_HALL[0] + FH_HALL[2]) / 2, (FH_HALL[1] + FH_HALL[3]) / 2)
    seen, todo, crossings = {start}, [start], {}
    while todo:
        i = todo.pop()
        for j, o in adj[i]:
            kd = kind_of(o)
            if kd:
                crossings[kd] = crossings.get(kd, 0) + 1
                continue
            if j not in seen:
                seen.add(j)
                todo.append(j)
    own = set(range(HOUSE_FIRST, HOUSE_LAST)) - {i for i in range(HOUSE_FIRST, HOUSE_LAST)
                                                 if FH_OUTSIDE(polys[i]) and i != HOUSE_SQUEEZE_SECTOR}
    out = sorted(seen - own)
    problems = [f"the filter house: from its hall the level's sector {i} {polys[i][0]} is come to" for i in out]
    line = (f"  25. no door into the filter house or out of it: from its hall {len(seen)} sectors are come to, all its "
            f"own; what parts it from the level is the squeeze (no door goes through), glass (the window, the pane) "
            f"and the culvert's gratings (nothing goes through), and its frames' portals open only onto one another "
            f"(only the blank hangs in them, and it never leaves): {'yes' if not out else 'no'} (stopped at "
            + ", ".join(f"{kd} {n}" for kd, n in sorted(crossings.items())) + "); the lodgers keep out "
            f"of 161..164 (NO_LODGER) and the level has no thief")
    return line, problems


def FH_OUTSIDE(p):
    """A sector of the house's section in its north wall: the window, the chamber and its stair, the culvert (water
    only), the squeeze (the house's own way in, for empty hands)."""
    return min(q[1] for q in p) >= HOUSE[3]


def _sector_index_at(x, y):
    found = None
    for i, poly in enumerate(m.polys):
        n = False
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
                n = not n
        if n:
            found = i
    return found


I1.m, CD.m = _theirs, _cd                   # MAP11's and MAP18's helpers draw on their own maps again
MEASURE, PROBLEMS = measure()


def _level(run):
    """A level the water can be made to stand at, as the measure has it (the plaques mark these)."""
    v = REST[run]
    if abs(v - round(v)) > 0.05:
        PROBLEMS.append(f"the look: {run} rests at {v:.2f}, not a whole height for a plaque")
    return round(v)


def finish_look():
    """The pictures' heights from their walls, the plaques' levels from the measure, the section drawing's
    basins and frames from the generator's own records; then the walls are laid once (the hook's checks)."""
    for p in PICS.values():
        base = WALLS[p["base"]]
        p["H"] = base["H"] if p["H"] is None else p["H"]
        p["z0"] = base["z0"] if p["z0"] is None else p["z0"]
        p["basespec"] = base
        if p["kind"] == "plaque":
            p["at"] = _level(p["level"])
        if p["kind"] == "flood":
            p["ats"] = tuple(_level(r) for r in p["levels"])
        if p["kind"] == "section":
            p["basins"] = [(SHORT[t], BASINS[t]["floor"], BASINS[t]["brim"],
                            sorted((n, f["sill"]) for n, f in FRAMES.items() if f["basin"] == t))
                           for t in (TP, TC, TT, TK, TL, TU)]
            p["reservoir"] = BASINS[TR]["floor"] + BASINS[TR]["depth"]
    del LOOK_PROBLEMS[:]
    m.parts()
    PROBLEMS.extend("the look: " + s for s in LOOK_PROBLEMS)


# =================================================================================================
# THE CELL UNDER THE DEEP END (PLAN.md, "MAP20 "High Water": the second version, as decided", 3; "MAP20: the cell
# under the deep end"): in the left-handed bath only, in its pit's south wall at the pit's floor, beside its empty
# recess of 141 on the side where the wall is plain and the ground behind it free: the room's piece of wall between
# 141 and the panes' corner (x -832..-768), reflected (x -896..-832 in the copy, east of the copy's recess). There a
# pressure door of the level's own kind (water.zs, AjarPressureDoor: by USE only while the water at its sill is under
# 16; it shuts itself when the water comes, never on anyone; its lamps red while water holds it), and behind it the
# cell, dry ground, 192 by 288 (the design's 160 by 288 did not hold its tenants clear of each other), shut at load, one sector and the level's third secret. The room keeps plain tile
# there. Built in the level's map (things stand in it), south of the copy, the door's mouth joined to the copy's wall
# (udmf.Map.join) as the secret night room is to the passage; its door's west side and the cell's first 32 stand back
# to back with the copy's recess of 141 (two walls, one of each). Its geometry here, so that the look's walls are laid
# with the rest; its things after every other thing (below), so that nothing placed before moves.
# =================================================================================================
PD_CELL = PD_K + 1                                      # 47 (its lamps 57)
CELL_MOUTH = ((_copy_x(-768), SB_SHIFT[1]), (_copy_x(-832), SB_SHIFT[1]))      # (-896, -2048)-(-832, -2048)
CELL_THICK = 32                                         # the door, a lamp strip on each side (as every pressure door)
LCELL = (CELL_MOUTH[0][0], SB_SHIFT[1] - CELL_THICK - 288, CELL_MOUTH[0][0] + 192, SB_SHIFT[1] - CELL_THICK)
LCELL_LOOK = look("CL", 120, SB_PIT + 128, RUST)        # the cells off C's: Doom's stone, a ceiling 128 over the floor
LCELL_SECTOR = S(LCELL, SB_PIT, LCELL_LOOK, special=1024)
pressure(*CELL_MOUTH, (0, -1), SB_PIT, PD_CELL, (TSBL, 0))
_CELL_PDOOR = m.things.pop()                            # (the door's thing: placed again after every other thing)
_CELL_PDOOR["y"] -= 2      # (off the mouth's line by 2: mapcheck, which sees no chunk, finds no wall in its radius; the door
                            # is found by its tag)
m.join(*CELL_MOUTH)
m.line(*CELL_MOUTH, dontpegtop=True)    # the copy's wall over the mouth, from the pit: hung from its ceiling, as the wall
assert len([1 for p in m.polys if min(q[0] for q in p) < LCELL[2] and max(q[0] for q in p) > LCELL[0]
            and min(q[1] for q in p) < SB_SHIFT[1] and max(q[1] for q in p) > LCELL[1]]) == 4, "the cell's ground is taken"

if LOOK:
    finish_look()
_line, _problems = bath_checks()
MEASURE.append(_line)
PROBLEMS += _problems
for _n, _name in enumerate(EXPECT):
    m.thing(32 + 32 * _n, 352, MAPSPOT, id=3101 + _n, args=(round(REST[_name] * 100),))
# the dock's numbers for map20.zs (MODE=9): Q held by the stream and with BLUE alone (x 100), the crossings west and
# east (tics, from Q at its brim), the float's move while GREEN alone drains Q (x 100)
m.thing(32, 320, MAPSPOT, id=3151, args=(round(DOCK_NUM["stream"] * 100), round(DOCK_NUM["blue"] * 100),
                                         round(DOCK_NUM["west"] * TIC), round(DOCK_NUM["east"] * TIC),
                                         round(DOCK_NUM["drain"] * 100)))
# the lodgers (PLAN.md, "MAP20 "High Water": the second version, as decided", 2): placed after every other thing, so
# that nothing placed before moves; then their check
for _place, (_x, _y), _wake, _frames, _skill in LODGERS:
    m.thing(_x, _y, LODGER, angle=270, args=(_wake,) + _frames, skill=_skill)
_line, _problems = lodger_checks()
MEASURE.append(_line)
PROBLEMS += _problems
# the cell under the deep end (PLAN.md, "MAP20 "High Water": the second version, as decided", 3): its door's thing, its
# finds and its tenants, placed after every other thing, so that nothing placed before moves (nor the thinning of the
# monsters placed before: Map._skills counts each kind in the order placed); the copy's marker grown to hold it, so
# that they are left-handed; the cell's own marker keeps its lines off the automap until the player stands in it (as
# the secret night room's); then the measure's lines and the check
m.things.append(_CELL_PDOOR)
area("lcell", LCELL, SB_PIT)
for _kind, _x, _y in CELL_FINDS:
    item(_kind, _x, _y)
for _kinds, _skill in ((CELL_TENANTS, None), (CELL_NIGHT, 4)):
    for _kind, _n in _kinds:
        for _ in range(_n):
            _x, _y = spot("lcell", R.get(_kind, 20))
            m.thing(_x, _y, _kind, angle=90, ambush=True, **({"skill": _skill} if _skill else {}))
        COMPANY.setdefault("lcell" if not _skill else "lcell (skill 4)", {})[_kind] = _n
SB_MARKER_BOX = lefthand.grow(m, SB_COPY_BOX, LCELL)
lefthand.hidden(m, LCELL)
_lines, _problems = cell_facts()
MEASURE.extend(_lines)
PROBLEMS += _problems
_line, _problems = cell_checks()
MEASURE.append(_line)
PROBLEMS += _problems
_line, _problems, _ = dry_side_facts()
MEASURE.append(_line)
PROBLEMS += _problems
_lines, _problems = house_facts()
MEASURE.extend(_lines)
PROBLEMS += _problems
_line, _problems = house_seal()
MEASURE.append(_line)
PROBLEMS += _problems
# the cell's numbers for map20.zs (MODE=11): tics from the twin's hanging until the door is free and until the bath is
# at rest, BLUE in 142 with the leaves hanging (x 100), tics from that hanging until the door is held again
m.thing(64, 320, MAPSPOT, id=3152, args=(CELL_NUM["free"], CELL_NUM["rest"], CELL_NUM["both"], CELL_NUM["again"]))
if NOROOM:
    PROBLEMS.append("no room for things in " + ", ".join(sorted(set(NOROOM))))
# the night room's ground (NIGHT_BOX) is its own: nothing else of the level reaches into it
for _i, _p in enumerate(m.polys):
    if _i not in NIGHT_SECTORS and min(q[0] for q in _p) < NIGHT_BOX[2] and max(q[0] for q in _p) > NIGHT_BOX[0] \
            and min(q[1] for q in _p) < NIGHT_BOX[3] and max(q[1] for q in _p) > NIGHT_BOX[1]:
        PROBLEMS.append(f"sector {_i} reaches into the night room's ground {NIGHT_BOX}")
# ... and so is the secret night room's (SNIGHT_BOX), but where it meets the copy's passage
for _i, _p in enumerate(m.polys):
    if _i not in SNIGHT_SECTORS and min(q[0] for q in _p) < SNIGHT_BOX[2] and max(q[0] for q in _p) > SNIGHT_BOX[0] \
            and min(q[1] for q in _p) < SNIGHT_BOX[3] and max(q[1] for q in _p) > SNIGHT_BOX[1]:
        PROBLEMS.append(f"sector {_i} reaches into the secret night room's ground {SNIGHT_BOX}")
if SB_COPY_BOX[3] > SNIGHT_BOX[1] or SB_COPY_BOX[3] != SNIGHT[1]:
    PROBLEMS.append(f"the copy {SB_COPY_BOX} does not end where the secret night room begins ({SNIGHT})")
if PROBLEMS:
    raise SystemExit("MAP20: " + "; ".join(PROBLEMS) + "\n" + "\n".join(MEASURE))

# =================================================================================================
# THE MUSIC BY PLACE (src/zscript/music20.zs; PLAN.md, "MAP20: music by place", 2026-12-02): the level's own slow
# piece on the works' side of the sluice, the fast one beyond it (the way out). The script knows the place by three
# rectangles, MapSpots placed after every other thing (nothing placed before moves), args (x0, y0, x1, y1): 3153 the
# sluice's own sector (neither side), 3154 the tunnel with its inner gate, 3155 the machine hall, the exit door's
# strip and the night room with its frames' recesses. One x is not enough: the outfall (GREEN's far side) and the
# reservoir (BLUE's) lie east of the sluice too. Checked here (the build stops if not): the sectors made from the
# sluice's to the night room's last are the sluice, whole in 3153, and the way out, each whole in 3154 or 3155; no
# other sector reaches into any of the three.
# THE MUSIC BY THE FIGHT (PLAN.md, "MAP20: music by the fight", 2026-12-03): the fast piece begins at the boiler house
# and is held through the fights. The second half, the boiler house and everything reached only through it, is known
# by more rectangles, MapSpots from 3156 on (after the three, the same row): 3156 the boiler house, the yards, the
# lock K, the squeeze stair and terrace, the wheel house with L, U and the spillway; 3157 the coal dock (the gateway,
# the quay, the cut with its notches and its frames' recesses, the alcove). The first half is what is in no box: the
# baths, the pump house, the cooling hall, their passages, the secret parts, the outfall and the reservoir. The
# stairs into the boiler house (from the cooling hall's walkway, from the passage by the cell) are the first half's,
# the boiler house's own floor the second's; 3158 the filter house (2026-12-19; it overlaps 3156). Checked here: each sector whole in a second-half box or in none; no
# second-half box meets 3153..3155; the second half's areas in a box, the first half's in none.
_MUSIC_SPOT = 3153
_MUSIC_BOX = [(5184, 1280, 5216, 1344), (TUNNEL[0], TUNNEL[1], GATE[2], TUNNEL[3]),
              (MH[0], min(MH[1], NIGHT_BOX[1]), NIGHT_BOX[2], max(MH[3], NIGHT_BOX[3]))]
_SECOND_SPOT = _MUSIC_SPOT + len(_MUSIC_BOX)
_SECOND_BOX = [(BH[0], BH[1], LY[2], UY[3]),
               (CUT[0] - ajarmap.DEPTH - ajarmap.STUB, QUAY[1], DOCK_GATE[2], ALCOVE[3]),
               (BH[2], G_BOX[1] - ajarmap.DEPTH - ajarmap.STUB, LY[2], LY[1])]    # the filter house (2026-12-19)
_SECOND_IN = ("bh", "bhw", "catwalk", "ly", "k", "uy", "l", "u", "quay", "cut", "alcove", "house")
_SECOND_OUT = ("cr0", "sb", "p", "ledge", "cr1", "pc", "pcn", "ph", "cwalk", "cwalkw", "cwalke", "cfloor", "pass",
               "cella", "cellb", "lcell")


def _music_checks():
    """The problems of the music by place's three boxes, and those of the second half's."""
    def bbox(p):
        return min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p)

    def within(b, r):
        return r[0] <= b[0] and r[1] <= b[1] and b[2] <= r[2] and b[3] <= r[3]

    def meet(b, r):
        return b[0] < r[2] and r[0] < b[2] and b[1] < r[3] and r[1] < b[3]
    problems, second = [], []
    sluice = [i for i, s in enumerate(m.sectors) if s.get("id") == SLUICE]
    if len(sluice) != 1 or bbox(m.polys[sluice[0]]) != _MUSIC_BOX[0]:
        return [f"the sluice's sector is not one, or not {_MUSIC_BOX[0]}"], []
    way = range(sluice[0] + 1, NIGHT_SECTORS.stop)
    if len(way) < 30:
        problems.append(f"the way out is only sectors {way.start}..{way.stop - 1}")
    for i, p in enumerate(m.polys):
        b = bbox(p)
        inside = [k for k, r in enumerate(_MUSIC_BOX) if within(b, r)]
        meets = [k for k, r in enumerate(_MUSIC_BOX) if meet(b, r)]
        if i == sluice[0]:
            ok = inside == [0] and meets == [0]
        elif i in way:
            ok = len(inside) == 1 and inside[0] in (1, 2) and meets == inside
        else:
            ok = not meets
        if not ok:
            problems.append(f"sector {i} {b}: whole in {inside}, reaches into {meets}")
        inside = [k for k, r in enumerate(_SECOND_BOX) if within(b, r)]
        meets = [k for k, r in enumerate(_SECOND_BOX) if meet(b, r)]
        if meets and not inside:        # (the filter house's box overlaps the first: whole in one of them is enough)
            second.append(f"sector {i} {b}: whole in second-half box {inside}, reaches into {meets}")
    if len(_SECOND_BOX) > 8:
        second.append(f"{len(_SECOND_BOX)} second-half boxes, the script reads 8")
    for k, r in enumerate(_SECOND_BOX):
        for j, q in enumerate(_MUSIC_BOX):
            if meet(r, q):
                second.append(f"second-half box {r} meets {_MUSIC_SPOT + j} {q}")
    for name in _SECOND_IN + _SECOND_OUT:
        if name not in AREAS:
            second.append(f"no area {name!r}")
            continue
        b = AREAS[name][0]
        if name in _SECOND_IN and not any(within(b, r) for r in _SECOND_BOX):
            second.append(f"the second half's {name} {b} is in no second-half box")
        if name in _SECOND_OUT and any(meet(b, r) for r in _SECOND_BOX):
            second.append(f"the first half's {name} {b} reaches into a second-half box")
    return problems, second


_problems, _second = _music_checks()
for _k, _r in enumerate(_MUSIC_BOX + _SECOND_BOX):
    m.thing(96 + 32 * _k, 320, MAPSPOT, id=_MUSIC_SPOT + _k, args=_r)
MEASURE.append(f"  music by place (music20.zs): the sluice {_MUSIC_BOX[0]}, beyond it {_MUSIC_BOX[1]} and {_MUSIC_BOX[2]} "
               f"(MapSpots {_MUSIC_SPOT}..{_MUSIC_SPOT + 2}); the way out's sectors in them and no other: "
               f"{'no: ' + '; '.join(_problems) if _problems else 'yes'}")
MEASURE.append(f"  music by the fight (music20.zs): the second half {', '.join(map(str, _SECOND_BOX))} (MapSpots "
               f"{_SECOND_SPOT}..{_SECOND_SPOT + len(_SECOND_BOX) - 1}); each sector whole in one or in none, none in "
               f"{_MUSIC_SPOT}..{_MUSIC_SPOT + 2}, its {len(_SECOND_IN)} areas in, the first half's {len(_SECOND_OUT)} "
               f"out: {'no: ' + '; '.join(_second) if _second else 'yes'}")
if _problems or _second:
    raise SystemExit("MAP20: the music by place: " + "; ".join(_problems + _second) + "\n" + "\n".join(MEASURE))

# the Pair's company gets an arch-vile (Vadim, 2026-12-16, his image2 from the tunnel with the company dead at its
# mouth: "second ambush, when I go here with pair door, can we add arch-vile?"). One, with the machine hall's company
# (cause 66, near 640, as they), on every skill as the upper yard's; in the hall's north-east corner: as far from the
# tunnel's mouth (x 5600, y 1248..1376) as the hall allows and out of the straight line through it, so that from the
# tunnel a step to the mouth's north side puts its edge between them; 195 from the exit door's nearest corner. With it
# a cell pack and a medikit inside the hall by the mouth's south edge (the budget held at x2: the vile's 700 hp). Placed
# after every other thing, so that no thing's number, line id or proof moves, nor the ambushers' thinning (below)
PAIR_VILE = (6016, 1536)
PAIR_VILE_SUPPLY = [(17, 5624, 1208), (2012, 5624, 1168)]
for _x, _y, _r in [PAIR_VILE + (R.get(VILE, 20),)] + [(x, y, 16) for _, x, y in PAIR_VILE_SUPPLY]:
    assert MH[0] + _r < _x < MH[2] - _r and MH[1] + _r < _y < MH[3] - _r, "the vile's or its supply's spot is out of the hall"
    assert not any(max(abs(_x - tx), abs(_y - ty)) < _r + tr + 8 for tx, ty, tr in TAKEN), f"({_x}, {_y}) is taken"
    TAKEN.append((_x, _y, _r))
assert math.hypot(PAIR_VILE[0] - EX, max(EXIT_MOUTH[0] - PAIR_VILE[1], 0, PAIR_VILE[1] - EXIT_MOUTH[1])) >= 128, \
    "the vile within 128 of the exit door"
assert not TUNNEL[1] <= PAIR_VILE[1] <= TUNNEL[3], "the vile in the line through the tunnel's mouth"
_count = m.ambushers         # (it takes no turn in the thinning's count: the classic package's wing, map_parts, counts its
                            # ambushers on from the level's, and theirs are thinned as before; this one has its own skill)
ajarmap.ambush(m, PAIR_COMPANY, VILE, PAIR_VILE, angle=208, near=640, skill=1, arg=BRASS_S)   # (facing the mouth)
m.ambushers = _count
COMPANY.setdefault("mh (ambush)", {})[VILE] = 1
for _kind, _x, _y in PAIR_VILE_SUPPLY:
    m.thing(_x, _y, _kind)

# the filter house's things (2026-12-19; PLAN.md, "The blank door in MAP20: the filter house"), placed after every other
# thing, so that nothing placed before moves (nor the thinning of the monsters placed before): the BLANK leaning in the
# hall against the tower's side, key 3 on the cell's landing (seen from the yard through the window and the pane), the
# megasphere in the cabinet's closet; the house's company, in keeping with the lower yard's and small: two imps in the
# hall, two more when the intake first fills (W at -24: BLUE in 161, the player at the chamber or on his way in) and two
# when the tank is first drained under the cell's door's 16 (the key free); its own skills and its ambushers outside the
# level's count, as the vile's (the classic package's wing counts on from the level's); a box of shells and a medikit
# in the hall; the test spots and the measure's numbers for map20.zs (MODE=23..26)
FH_BLANK = (G_BOX[0] - 16, 200)
FH_KEY = ((CELL[0] + CELL[2]) // 2, (CELL_LANDING[1] + CELL_LANDING[3]) // 2 + 8)
FH_MEGA = ((CLOSET[0] + CLOSET[2]) // 2, (CLOSET[1] + CLOSET[3]) // 2)
m.thing(*FH_BLANK, ajarmap.DOOR_T, angle=180, args=(0, BLANK, 0, 0))
ajarmap.key(m, EXIT_LOCK, *FH_KEY)
m.thing(*FH_MEGA, 83)
for _x, _y, _r in ((FH_BLANK[0], FH_BLANK[1], 40), (FH_KEY[0], FH_KEY[1], 16)):
    TAKEN.append((_x, _y, _r))
put("house", IMP, 1, angle=90, skill=1)
put("house", IMP, 1, angle=90, skill=2)
_count = m.ambushers
FH_AMBUSH_W, FH_AMBUSH_F = -24, H_KEY
wambush("house", True, TW, FH_AMBUSH_W, IMP, 2, angle=90, after=1)
wambush("house", False, TF, FH_AMBUSH_F, IMP, 2, angle=270, after=2)
m.ambushers = _count
FH_SUPPLY = [(2049, *spot("house", 16)), (2012, *spot("house", 16))]
for _kind, _x, _y in FH_SUPPLY:
    m.thing(_x, _y, _kind)
for _n, _f in HFRAMES.items():                         # 1000 + n: before the house's frame n, facing it
    (_x, _y), _o = _f["mouth"], _f["out"]
    test_spot(1000 + _n, _x - _o[0] * 40, _y - _o[1] * 40, round(math.degrees(math.atan2(_o[1], _o[0]))) % 360)
FH_VIEWS = {2032: (4700, 1120, 260), 2033: (4904, 744, 270), 2034: (4648, 600, 120), 2035: (4700, 160, 180),
            2036: (4990, 200, 0), 2037: (4528, 456, 90), 2038: (4528, 900, 270), 2039: (4960, 608, 0),
            2040: (5990, 1312, 0), 2041: (4800, 120, 270), 2042: (4720, 980, 270)}
for _tid, (_x, _y, _a) in FH_VIEWS.items():
    test_spot(_tid, _x, _y, _a)
# the measure's numbers (MapSpot 3170: the levels at rest x 100, BLUE in 161 W, the key's run F, the cabinet's run G,
# cut at 163 G, the buckets' second round F; 3171: tics from the hanging until the cell's door is free and until the float
# has held its mark, the buckets' first round's F and G x 100)
_hr = H_REST
m.thing(32, 288, MAPSPOT, id=3170, args=(round(_hr["BLUE in 161"][0][0] * 100),
                                         round(_hr["the key: GREEN in 161, BLANK 162-163"][0][1] * 100),
                                         round(_hr["the cabinet: W full, BLUE in 161, BLANK 162-164"][0][2] * 100),
                                         round(_hr["cut at 163: BLUE in 161, BLANK 163-164"][0][2] * 100),
                                         round(HOUSE_NUM["bucket"][0][1] * 100)))
m.thing(64, 288, MAPSPOT, id=3171, args=(round(_hr["the key: GREEN in 161, BLANK 162-163"][1] * TIC),
                                         round(_hr["the cabinet: W full, BLUE in 161, BLANK 162-164"][1] * TIC),
                                         round(_hr["cut at 164, the buckets: BLANK 164-163"][0][1] * 100),
                                         round(_hr["cut at 164, the buckets: BLANK 164-163"][0][2] * 100)))

# --- for a pistol start (PLAN.md, "MAP20: the plasma rifle and box of shells on the walkway, as built"): the cooling
# hall runs dry, its cells open, and he was 8 shells short there in every order, with cells in hand and no gun for them.
# On every skill a plasma rifle and a box of shells on the walkway's west end (floor 104, C's brim 100: dry at every
# level), side by side across the way in from the pump house and seen through it: who walks in between them has both.
# The upper yard's rifle stays. After every other thing, so that nothing placed before moves
for _kind, _x, _y in ((2004, 2336, 680), (2049, 2336, 728)):
    assert all(math.dist((_x, _y), (_t["x"], _t["y"])) >= 48 for _t in m.things if _t["type"] != MAPSPOT), (_kind, _x, _y)
    m.thing(_x, _y, _kind)

if __name__ == "__main__":
    import sys
    if "-m" in sys.argv:
        print("\n".join(MEASURE))
    else:
        sys.stdout.write(m.textmap())
