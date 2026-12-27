"""Act 1, level 7: "Small Hours" (MAP07).

An observatory on a hill, at night. One new sight and no new rule: wherever a
door's far side is, an empty frame stands beside it, with something between
the two that cannot be walked: the bars of the gate, the height of a balcony,
a ravine. A door hung beside its own far side is a step across.

The way out is that step with nothing to cross (ajarmap.way_round). The night
room is off the dome's gallery. In its west wall a ready-made pair of
openings turns you round; in its east wall are BLUE's far side and an empty
frame. BLUE hung there turns you round at that end too, and the room repeats
with you in it.

The beginning is quiet: the road, the gate, the forecourt, the hall and the
yard are empty. The library and the dome are not, and both can be taken from
above: GREEN's far side is on the stacks over the library, and the dome's
gallery is reached over the roof (or through YELLOW). Hung in the hall's
frame, GREEN puts you over the library before anything in it has seen you.

The catch. BLUE leans in the transit house on the knoll, beyond the ravine,
behind two locks. VIOLET, whose far side is the knoll, leans on the hillside,
and the hillside is reached only by a stile no door fits through or by a
drop off the roof: so VIOLET hangs in the hillside's one frame, the one that
stands across the ravine from its own far side. BLUE comes down off the knoll
to that same frame and no further. What has to hang there instead is YELLOW,
which leads up to the gallery, and YELLOW gets to the hillside only over the
knoll: through VIOLET, hung somewhere else by then.

Places. The road (start), the gate, the forecourt, the hall, the library
under its stacks, the dome under its gallery, the west yard and the lane are
one place to walk about in. The dome is eight-sided, with the telescope on
its pier; so is the planetarium. It is night indoors too: each lamp and
glass case has its pool of light (AJAR_DIM). North of the building the hill
is open: the wood is below it, and the country beyond. Up: the stacks (GREEN's far side; key 1), the
gallery (YELLOW's; key 2), the roof between the lane and the dome, the night
room. North: the hillside (VIOLET, a frame), the ravine, the knoll (VIOLET's
far side) and the transit house (keys 3 and 4: BLUE). West wing (key 1): the
workshop, the instrument room (YELLOW), the clock room (key 4). East wing
(key 2): the lecture room, the planetarium, the orrery, and steps down to the
cellar (key 3).

Secrets: the armoury, PINK's far side (PINK and a frame are in the lens
store behind the instrument room, a squeeze, and the armoury is beyond its
bars); the cave in the ravine (the transit house's lever, or a Stray door);
the shed in the lane (shoot its bell through the bars); an alcove past the
cistern.
"""
import math
import os

import ajarmap
from ajarmap import RED, BLUE, GREEN, YELLOW, VIOLET, PINK, far_id
from udmf import Map, rect

m = Map()


def recess(*a, **k):
    return ajarmap.recess(m, *a, **k)


UP, PIT, CELLAR = 160, -128, -128
WARM, GOLD, SKY, LEAF, PLUM, ROSE = 0xFFD8CC, 0xFFE890, 0xA8C0FF, 0xD4F4D0, 0xD0A0FF, 0xFFC0DC
OPEN = dict(ceil=512, ctex="F_SKY1", wall="AJBRICK")
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True, floorpeg=True)
SEAT = dict(ftex="AJSOFA", side="AJSOFA", floor=16)
CASE = dict(ftex="AJSTEEL", side="AJWOOD", floor=40)  # a display case, a plinth, a bench of instruments
WOOD = dict(ftex="AJWOOD", side="AJWOOD")
PATH = dict(ftex="AJARCHF")
GATE, NIGHT_BOLT, BOILER, CAVE, ARMOURY, SHED = 401, 402, 403, 404, 405, 406
NX, NY = -160, 1712                                   # the night room's south-west corner
NIGHT = 150                                           # light under the sky

# Small hours: indoors is dim, with a pool of light at every lamp, glass case
# and exhibit. AJAR_DIM=0 is evenly bright, as the level was first lit.
DIM = (os.environ.get("AJAR_DIM") or "1") != "0"
TECHLAMP, CANDELABRA, TORCH_R = 86, 35, 46
LAMPS = {                                             # what lights the rooms, and where
    TECHLAMP: [(-232, 552), (232, 888),                                              # the hall
               (-232, 1080), (232, 1080), (-176, 1456), (176, 1456),                 # the dome's floor
               (-424, 2984), (-88, 3080),                                            # the transit house
               (-1608, 664), (-1208, 1000), (-1608, 1064), (-1208, 1400), (-1608, 600), (-1208, 264),   # west wing
               (360, 552), (760, 824), (824, 1016), (1224, 1352)],                   # east wing
    CANDELABRA: [(872, 600), (1176, 600), (872, 904), (1176, 904),                   # the planetarium
                 (-256, 1536), (256, 1536),                                          # the gallery's corners
                 (-968, 872)],                                                       # the stacks
    TORCH_R: [(-776, 616), (-296, 552)],                                             # the library
}


def lux(bright, dim):
    return dim if DIM else bright


# The observatory's look (gfx_observatory.py): 3, Star Palace (fluted concrete,
# bronze, midnight blue and gold), is the user's choice for the whole of it.
# AJAR_OBSERVATORY=1 and 2 are the candidates that lost (Royal: brick and
# Portland stone, oak, brass; Mountain: granite, riveted iron, limewash, pine);
# AJAR_OBSERVATORY=0 is the level in the plain textures it was first built in.
# A look changes textures only: no floor, wall or railing moves. Rooms are not
# tinted in a look.
LOOK = (os.environ.get("AJAR_OBSERVATORY") or "3").replace("0", "")
FACES = {}                  # the door faces this build needs, and their textures: gfx_observatory.make draws them


def T(tag, pic=""):
    return f"AJ7{tag}{LOOK}{pic}"


if LOOK:
    import gfx_observatory
    m.align = gfx_observatory.aligned(LOOK)
    WARM = GOLD = SKY = LEAF = PLUM = ROSE = None
    FRONT, LOWW, PORCH, HOLE = T("Y"), T("A"), T("CP"), "AJTRIM"
    OPEN = dict(ceil=512, ctex="F_SKY1", wall=T("G"))                     # the grounds (their walls: grounds(), piers(); no line shows this one)
    BUILT = dict(ceil=512, ctex="F_SKY1", wall=FRONT)                     # between the building's own walls
    WILD = dict(ceil=512, ctex="F_SKY1", wall="AJ7XN", side="AJ7XR")      # the hill
    ROOFO = dict(ceil=512, ctex="F_SKY1", wall=T("YU"), side=T("YS"))
    RAIL = dict(RAIL, mid=T("RL"))
    SEAT = dict(ftex=T("BN"), side=T("BN"), floor=16)
    GSEAT = dict(ftex="AJ6XP", side="AJ6XP", floor=16)                    # a stone seat out of doors
    CASE = dict(ftex=T("VT"), side=T("V"), floor=40)
    CRATE = WOOD
    WOOD = dict(ftex=T("WD"), side=T("WD"))
    PLINTH = dict(ftex=T("WD"), side=T("WD"), floor=32)                   # what an exhibit stands on
    PLANET = dict(wall=T("EP"), ftex=T("FE"), ctex=T("CS"))               # the planetarium
    STARS, SHELL = T("ES"), T("DS")                                       # between the steps of its dome; of the telescope's
    BOOKS = dict(ftex=T("WD"), side=T("LB"))
    PATH, RUN = dict(ftex=T("FO")), dict(ftex=T("P"))
    STONE, PAVE, ROCKF = "AJ6XP", T("FT"), "AJ7XR"
    HALL = dict(wall=T("H"), ftex=T("F"), ctex=T("CH"))
    LIB = dict(wall=T("L"), ftex=T("FL"), ctex=T("CL"))
    STACKS = dict(wall=T("LS"), ftex=T("FA"), side=T("LG"), ctex=T("CL"))
    DOME = dict(wall=T("D"), ftex=T("FD"), ctex=T("CD"))
    GAL = dict(floor=UP, ftex=T("FA"), side=T("DV"))
    PIER = dict(floor=256, ftex="AJSTEEL", side=T("DP"))
    ROOFF, SKYLIGHT = T("FR"), dict(floor=UP + 40, ftex=T("FS"), side=T("FS"), light=255)
    TRANSIT = dict(wall=T("T"), ftex=T("FI"), ctex=T("CW"))
    STEPS = dict(wall=T("S"), ftex="AJ6XP", side="AJ6XP", ctex=T("CP"))
    BOILERW, SHEDW, CAVEW, CELLW, LENSW, ARMW = "AJ6XB", "AJ6XS", "AJ6XG", "AJ6XC", "AJ7XL", "AJ7XA"

    def wing(tag):
        return dict(wall=T(tag), ftex=T("FW"), ctex=T("CW"))
else:
    FRONT = LOWW = None
    PORCH, HOLE = "AJBOARD", "AJBRICK"
    BUILT = WILD = ROOFO = OPEN
    GSEAT, CRATE, BOOKS, RUN = SEAT, WOOD, WOOD, PATH
    PLINTH = dict(WOOD, floor=32)
    PLANET = dict(wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
    STARS, SHELL = "AJXW2", "AJBRICK"
    STONE, PAVE, ROCKF = "AJTRIM", "AJARCHF", "AJPIT"
    HALL = LIB = DOME = dict(wall="AJBRICK", ftex="AJFLOOR")
    STACKS = dict(wall="AJBRICK", ftex="AJBOARD", side="AJWOOD")
    GAL = dict(floor=UP, ftex="AJSTEEL", side="AJSTEEL")
    PIER = dict(floor=256, ftex="AJSTEEL", side="AJSTEEL")
    ROOFF, SKYLIGHT = "AJSTEEL", dict(floor=UP + 40, ftex="AJSTEEL", side="AJSTEEL")
    TRANSIT = {}
    STEPS = dict(wall="AJBRICK", ftex="AJBOARD")
    BOILERW = SHEDW = CAVEW = LENSW = ARMW = "AJSAFE"
    CELLW = "AJBRICK"

    def wing(tag):
        return {}


def low(floor=0):
    """A porch: doors and frames in tall rooms and under the sky stand under one."""
    return dict(dict(ceil=floor + 128, ctex=PORCH), **(dict(wall=LOWW) if LOOK else {}))


def over(a, b, tex, **k):
    """In a look: the wall over the opening a-b (under a lower ceiling) carries
    on as `tex`, in line with the wall beside it."""
    if LOOK and tex:
        m.line(a, b, upper=tex, dontpegtop=True, **k)


def pools(box, base):
    """Small hours: the light round each lamp in the room `box`, falling off in three steps."""
    spots = [p for kind in LAMPS.values() for p in kind if box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]]
    return [((x - d, y - d, x + d, y + d), dict(light=min(255, base + up)))
            for d, up in ((112, 25), (80, 50), (48, 80)) for x, y in spots] if DIM else []


def glowing(features, base):
    """Small hours: a glass case or an exhibit is lit, and lights the floor round it."""
    def lit(change):
        return DIM and (change is CASE or change is PLINTH or change is PIER)
    return ([((r[0] - 32, r[1] - 32, r[2] + 32, r[3] + 32), dict(light=min(255, base + 40)))
             for r, change in features if lit(change)]
            + [(r, dict(change, light=min(255, base + 85)) if lit(change) else change) for r, change in features])


def fit(box, features, above=None, outline=None, **base):
    """ajarmap.shaped: a room `box` (or the polygon `outline` inside it) with
    furniture, and at night its pools of light. In a look the walls over the
    open sides of its porches (low()) carry on as `above` (default: the
    room's own wall)."""
    ajarmap.shaped(m, box, pools(box, base["light"]) + glowing(features, base["light"]), outline, **base)
    for shape, change in features:
        if change.get("ctex") != PORCH or isinstance(shape[0], tuple):
            continue
        x1, y1, x2, y2 = shape
        for a, b, on_wall in (((x1, y1), (x2, y1), y1 == box[1]), ((x2, y1), (x2, y2), x2 == box[2]),
                              ((x2, y2), (x1, y2), y2 == box[3]), ((x1, y2), (x1, y1), x1 == box[0])):
            if not on_wall:
                over(a, b, above or base.get("wall"))


def rail(*runs, **k):
    for a, b in runs:
        m.cut(a, b)
        m.line(a, b, **dict(RAIL, **k))


def edges(poly):
    return list(zip(poly, poly[1:] + poly[:1]))


def slant(a, b, whole=None, **k):
    """Properties for the slanting wall a-b, part of the wall `whole` (default:
    all of it). In a look its textures are stretched to a whole number of 64s
    over `whole`, so that they meet the walls at its two ends as they meet
    each other."""
    w = whole or (a, b)
    length = math.dist(*w)
    m.line(a, b, **dict(k, **(dict(fit=(w[0], max(1, round(length / 64)) * 64 / length)) if LOOK else {})))


def windows(fixed, starts, axis="x"):
    """In a look: 64-long pieces of the building's front with windows, lit and
    dark by turns. Each starts at a multiple of 64. Declared before front()."""
    for i, s in enumerate(starts if LOOK else ()):
        a, b = ((s, fixed), (s + 64, fixed)) if axis == "x" else ((fixed, s), (fixed, s + 64))
        m.cut(a, b)
        m.line(a, b, mid=T("Y" + "AB"[i % 2]))


def front(*runs, tex=None):
    """In a look: these pieces of a place's wall are the building's (or `tex`)."""
    for a, b in runs if LOOK else ():
        m.line(a, b, mid=tex or FRONT)


def pictures(tag, fixed, starts, axis="x"):
    """In a look: 64-long pieces of a room's wall with something hung on them."""
    for i, s in enumerate(starts if LOOK else ()):
        a, b = ((s, fixed), (s + 64, fixed)) if axis == "x" else ((fixed, s), (fixed, s + 64))
        m.cut(a, b)
        m.line(a, b, mid=T(tag, "12"[i % 2]))


def _face(kind, tag, a, out, keys=""):
    """The face of a door whose mouth starts at `a` in the wall `tag`, seen by
    someone the door goes `out` from: the wall carries on over the leaf."""
    lo = a[0] if out[0] == 0 else a[1]
    s = lo % 64 if out in ((0, 1), (-1, 0)) else -lo % 64
    return FACES.setdefault((LOOK, kind, tag, s, keys), f"AJ7{kind}{LOOK}{len(FACES):02d}")


def _doors(kind, a, b, out, near, far, thick, keys=""):
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    lo = (min(a[0], b[0]), min(a[1], b[1]))
    if LOOK and near:
        m.line(a, b, upper=_face(kind, near, lo, out, keys))
    if LOOK and far:
        m.line(c, d, upper=_face(kind, far, lo, (-out[0], -out[1]), keys))


def door(a, b, out, floor, near, far, **k):
    """A room door. In a look each side has its own face: `near` and `far` are
    the walls it stands in (tags of gfx_observatory's, "XC" for AJ6XC)."""
    ajarmap.roomdoor(m, a, b, out, floor, **k)
    _doors("D", a, b, out, near, far, k.get("thick", 16), k.get("keys", ""))


def bolted(a, b, out, floor, tag, near, far, **k):
    """A bolted door; `near`, `far` as door()'s, None for a side that stays as it is."""
    ajarmap.bolted(m, a, b, out, floor, tag, **k)
    _doors("Z", a, b, out, near, far, k.get("thick", 16))


def _wall(tag):
    return tag and (tag if tag.startswith("AJ") else T(tag))


def opening(a, b, out, floor, near, far, thick=16):
    """An open way between two rooms; in a look their walls carry on over it."""
    ajarmap.opening(m, a, b, out, floor, thick=thick)
    over(a, b, _wall(near))
    over((a[0] + out[0] * thick, a[1] + out[1] * thick), (b[0] + out[0] * thick, b[1] + out[1] * thick), _wall(far))


def squeeze(a, b, out, floor, near, far):
    ajarmap.squeeze(m, a, b, out, floor)
    over(a, b, _wall(near))
    over((a[0] + out[0] * 16, a[1] + out[1] * 16), (b[0] + out[0] * 16, b[1] + out[1] * 16), _wall(far))


def bars(a, b, out, floor, near=None, far=None, thick=16, by=()):
    """A barred opening in a wall: to look and shoot through. In a look, `near`
    and `far` are the walls it is cut through on either side. `by`: the doors
    beside it in the same wall, each (a point of its mouth, out): the sector is
    cut behind each one's portal line (ajarmap.cut_behind)."""
    c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
    d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
    i = m.sector([a, b, d, c], floor=floor + 32, ceil=floor + 96, light=170, wall=HOLE,
                 ftex="AJTRIMF", ctex="AJTRIMF")
    for mouth, way in by:
        i = ajarmap.cut_behind(m, i, mouth, way)
    m.line(a, b, mid="AJWIN", midboth=True, blocking=True)
    if LOOK:
        m.line(a, b, upper=_wall(near), lower=_wall(near), dontpegtop=True, dontpegbottom=True)
        m.line(c, d, upper=_wall(far), lower=_wall(far), dontpegtop=True, dontpegbottom=True)


def hall(box, cases, tag, plinths=(), **k):
    """A room of a wing: 160 high, with benches of instruments."""
    fit(box, [(c, CASE) for c in cases] + [(c, PLINTH) for c in plinths],
        **dict(dict(ceil=160, light=lux(175, 125)), **dict(k, **wing(tag))))


# === the garden wall between the lane and the court (2026-12-26) =====================
# Vadim, 2026-12-26, on MAP28's look board: MAP28's garden wall is right, MAP07 changes (the hill is one place, shown by
# both maps on the night of the 13th). The court's west side was the building's front, 512 high, and so was the lane
# behind it; now the wall between them is MAP28's (map_return_hill.garden: AJ28HGW, WALL_H high, the wood's treetops
# AJ7XT over it), and the lane's stretch beside the court, y 1696..2000, is as low on its other sides: garden_lane() its
# west side with the shed, garden_wall() the wall itself with the stile, garden_north() its north end. All of it stands
# under the hill's sky at 512, so what has a roof there has it as a 3D floor (roofed(): Sector_Set3dFloor, solid, as
# map_return_hill.slabs()): a lower ceiling would draw a column of wall from it up to the sky.
WALL_H = 152
STILE_SLAB, PORCH_SLAB, SHED_SLAB, BARS_OUT, BARS_IN, SHED_LEAF = 411, 412, 413, 414, 415, 416   # sector tags
GWALL, GTREES = "AJ28HGW", "AJ7XT"
UNDER_SKY = dict(ceil=512, ctex="F_SKY1")
WALL_TOP = dict(UNDER_SKY, floor=WALL_H, ftex="AJ7XK", light=NIGHT, side=GWALL, wall=FRONT or "AJBRICK")   # (its wall: the
#                                                    building's end where the tall fronts stop, y 1696)
BEHIND = dict(floor=WALL_H, ceil=WALL_H, ctex="F_SKY1", ftex="AJ7XK", light=NIGHT, wall="AJ7XR", side="AJ7XR")   # what
#                                                    closes a wall's top: under the sky, shut, nothing drawn
UNSEEN = dict(blockeverything=True, sideuser={"nodecals": True})   # along the middle of the wall's top: nobody sees, shoots
#                                                    or flies over the wall (the stile's hole is as it was)


def roofed(k, tag, lo, hi, light, side, bottom, top, flags=0, alpha=255, **own):
    """A 3D floor `lo`..`hi` in the sectors tagged `tag`: its control sector, the `k`th in a row behind the shed.
    `alpha` 0: solid, and not drawn."""
    x, y = -1248 - 64 * k, 1968
    m.sector(rect(x, y, x + 32, y + 24), floor=lo, ceil=hi, light=light, wall=side, ftex=bottom, ctex=top, **own)
    m.line((x, y), (x, y + 24), special=160, args=(tag, 1, flags, alpha), dontdraw=True)
    for p, q in (((x, y + 24), (x + 32, y + 24)), ((x + 32, y + 24), (x + 32, y)), ((x + 32, y), (x, y))):
        m.line(p, q, dontdraw=True)
    return (x, y), (x, y + 24)


def crest(a, b, raised=0, **k):
    """The treetops along the middle of the wall from a to b (axis-parallel), standing `raised` over the line's own floors:
    in pieces of 32 as MAP28's are over the court's wall (its court's steps cut them), so the wood's low edge and no tall
    firs: those stood over the court's own treetops, seen from its steps, where MAP28 has the sky."""
    i = 0 if a[1] == b[1] else 1
    at = lambda v: (v, a[1]) if i == 0 else (a[0], v)
    v = a[i]
    while v < b[i]:
        w = min(b[i], v - v % 32 + 32)
        m.cut(at(v), at(w))
        m.line(at(v), at(w), mid=GTREES, dontpegbottom=True, midraise=raised, headcol=v % 32, **k)
        v = w


def garden_lane():
    """The lane's west side beside the court: the garden wall, 16 thick (x -1184..-1168), treetops along the middle of it,
    and in it the shed: its porch (the lane's sector, roofed 128..WALL_H), its door, its bars, its room behind (roofed
    112..WALL_H), all where they were. The door is a leaf of its own (SHED_LEAF, 0..128, its faces those of the bolted
    door that stood here: flag 16, the lines' upper textures); its control sector is tagged SHED, and the bell and the
    bolt raise its floor to 108, where the door stopped."""
    x, mid, x2 = -1168, -1176, -1184
    # the shed's room (secret), first: a line is used from its front, and the bolt is on this side of the door
    m.sector(rect(-1440, 1744, x2, 1936), **UNDER_SKY, light=170, color=ROSE, wall=SHEDW, special=1024, id=SHED_SLAB)

    def lay(y1, y2, props, raised):
        m.sector(rect(mid, y1, x, y2), **props[0])
        m.sector(rect(x2, y1, mid, y2), **props[-1])
        crest((mid, y1), (mid, y2), raised, upper="-", lower="-")

    for y1, y2 in ((1696, 1728), (1728, 1744), (1744, 1760), (1824, 1856), (1920, 1936), (1936, 1952), (1952, 2000)):
        lay(y1, y2, [WALL_TOP], 0)
        if 1728 <= y1 < 1952:                                    # under the porch: its wall, laid from the porch's roof
            m.line((x, y1), (x, y2), lower=LOWW, sideuser={"offsety_bottom": 128.0 - WALL_H})
        if 1744 <= y1 < 1936:
            m.line((x2, y1), (x2, y2), lower=SHEDW, sideuser={"offsety_bottom": 112.0 - WALL_H})
    # the door
    lay(1760, 1824, [dict(UNDER_SKY, floor=0, light=160, wall="AJTRIM", ftex="AJTRIMF", id=SHED_LEAF,
                          raw=dict(moreids=str(PORCH_SLAB)))], WALL_H)
    for a, b, k in (((x, 1760), (x, 1824), {}),
                    ((x2, 1760), (x2, 1824), dict(special=37, args=(SHED, 32, 108), playeruse=True))):
        m.line(a, b, exact=True, sideuser={"offsety_mid": 128.0}, **k)
    for y in (1760, 1824):
        m.line((x2, y), (x, y), lower="AJTRIM", sideuser={"offsety_bottom": -float(WALL_H % 64)})    # (laid from the floor)
    _doors("Z", (x, 1760), (x, 1824), (-1, 0), "A", "XS", 16)
    # the bars: two sectors, their lintels in the picture of the wall on either side
    hole = dict(UNDER_SKY, floor=32, light=170, wall=HOLE, ftex="AJTRIMF")
    lay(1856, 1920, [dict(hole, id=BARS_OUT), dict(hole, id=BARS_IN)], WALL_H - 32)
    m.line((x, 1856), (x, 1920), mid="AJWIN", midboth=True, blocking=True, dontpegbottom=True, lower=LOWW,
           sideuser={"offsety_bottom": 128.0 - 512})
    m.line((x2, 1856), (x2, 1920), dontpegbottom=True, lower=SHEDW, sideuser={"offsety_bottom": 112.0 - 512})
    for y in (1856, 1920):
        m.line((x2, y), (x, y), lower=HOLE, sideuser={"offsety_bottom": 96.0 - WALL_H})
    # the room's walls, its bell in the far one
    for box in ((-1456, 1728, -1440, 1952), (-1440, 1728, x2, 1744), (-1440, 1936, x2, 1952)):
        m.sector(rect(*box), **BEHIND)
    down = {"offsety_bottom": 112.0 - WALL_H}
    m.cut((-1440, 1856), (-1440, 1920))
    for a, b in (((-1440, 1744), (-1440, 1856)), ((-1440, 1920), (-1440, 1936)), ((-1440, 1744), (x2, 1744)),
                 ((-1440, 1936), (x2, 1936))):
        m.line(a, b, lower=SHEDW, sideuser=down, blocking=True)
    m.line((-1440, 1856), (-1440, 1920), special=37, args=(SHED, 32, 108), impact=True, lower="AJTARG6" if LOOK else "AJTARG",
           exact="lower", sideuser=down, blocking=True)
    # what closes the wall's top north and south of the shed
    m.sector(rect(-1200, 1696, x2, 1728), **BEHIND)
    m.sector(rect(-1200, 1952, x2, 2016), **BEHIND)
    # the roofs (the leaf's control sector the nearest: its sound comes from there)
    door = dict(id=SHED, raw=dict(soundsequence="DoorOpenNormal"))
    roofed(0, SHED_LEAF, 0, 128, NIGHT, bolt_look(), "AJTRIMF", "AJTRIMF", 16, **door)
    roofed(1, PORCH_SLAB, 128, WALL_H, NIGHT, GWALL, PORCH, ROOFF)
    roofed(2, SHED_SLAB, 112, WALL_H, 170, SHEDW, "AJCEIL", ROOFF)
    m.line(*roofed(3, BARS_OUT, 96, WALL_H, 170, LOWW or "AJBRICK", "AJTRIMF", ROOFF), sideuser={"offsety_mid": 128.0 - WALL_H,
                                                                                                "offsetx_mid": 0.0})
    m.line(*roofed(4, BARS_IN, 96, WALL_H, 170, SHEDW, "AJTRIMF", ROOFF), sideuser={"offsety_mid": 112.0 - WALL_H,
                                                                                    "offsetx_mid": 0.0})


def bolt_look():
    return ajarmap.bolt_face(64)


def garden_wall():
    """The wall between the lane and the court (x -1008..-992, y 1696..2000), both its faces the garden wall's, the wood's
    treetops along the court's side as MAP28 has them (in the same pieces). The stile in it is ajarmap.squeeze()'s hole
    where it was (48 wide, 64 high, 16 deep, line id SQUEEZE on the lane's side), so that nobody sees more through it: the
    doorway MAP28 has shut, 64 wide (y 1792..1856), its door in two leaves, the upper shut and the lower open (AJ28HSO,
    tools/gfx_return_hill.py stile_door), flush with the wall (MAP28's stands in a recess): the upper leaf and the wall
    over it are a 3D floor, 64..WALL_H. A bush in the corner by the building (AJ28HTB): over the wall there the roof's
    corner, by its medikit, looked down on the lane, whose company could not see him (UNSEEN)."""
    x, mid, x2 = -1008, -1000, -992
    trees = dict(mid=GTREES, dontpegbottom=True)
    laid = {"offsety_bottom": float(WALL_H - 512)}                   # (lower-unpegged: the wall from its own top, as MAP28's)
    for y1, y2 in ((1696, 1792), (1792, 1800), (1848, 1856), (1856, 2000)):
        m.sector(rect(mid, y1, x2, y2), **WALL_TOP)                  # (the court's half first: its side has the bush)
        m.sector(rect(x, y1, mid, y2), **WALL_TOP)
        m.line((mid, y1), (mid, y2), **UNSEEN)
        post = dict(lower="AJ28HSO", lowerx=y1 - 1792, headcol=(y1 - 1792) % 32) if y2 - y1 == 8 else {}
        m.line((x2, y1), (x2, y2), blocking=True, sideuser=laid, **trees, **post)
        if post:                                                     # a doorpost, and from the lane
            m.line((x, y1), (x, y2), lower="AJ28HSO", lowerx=1856 - y2)
    m.cut((mid, 1760))
    m.line((mid, 1696), (mid, 1760), mid="AJ28HTB", dontpegbottom=True, **UNSEEN)
    m.line((mid, 1760), (mid, 1792), **UNSEEN)
    hole = dict(UNDER_SKY, floor=0, light=NIGHT, wall="AJTRIM", ftex="AJTRIMF", id=STILE_SLAB)
    for x1 in (mid, x):
        m.sector(rect(x1, 1800, x1 + 8, 1848), **hole)
        for y in (1800, 1848):                                       # (the trees over the leaf stand 8 behind the wall's: a
            m.line((x1, y), (x1 + 8, y), lower="AJTRIM",             # piece joins them, or the roof looks in between)
                   **(dict(trees, midboth=True, headcol=y % 32) if x1 == mid else {}))
    # (no decals on the leaf: they would be hung in the air over it too)
    m.line((x, 1800), (x, 1848), id=ajarmap.SQUEEZE, blockmonsters=True, headcol=8, sideuser={"nodecals": True})
    m.line((x2, 1800), (x2, 1848), headcol=8, sideuser={"nodecals": True})
    m.cut((mid, 1824))                                               # its treetops, over the leaf: its own faces' lines
    for y1, col in ((1800, 8), (1824, 0)):                           # have the leaf's picture to lay
        m.line((mid, y1), (mid, y1 + 24), midraise=WALL_H, headcol=col, **trees)
    roofed(5, STILE_SLAB, 64, WALL_H, 110, "AJ28HSO", "AJTRIMF", ROOFF)
    # over the leaf the hole's sectors are open air: closed unseen to the sky (UNSEEN's line cannot run through the hole),
    # for the hill's cacodemon and lost souls and the roof's two cacodemons, who fly
    roofed(6, STILE_SLAB, WALL_H, 512, NIGHT, "-", "AJTRIMF", "AJTRIMF", 1, 0)


def garden_north():
    """The lane's north end: the same wall, 16 thick (y 2000..2016), the hill's west horizon ending on it as MAP28's ends
    on its garden wall. The treetops over it twice: along its middle, seen from the lane, and along its north face with
    their thinning end, seen from the hillside (MAP28's lines). Called after the horizon, so that this side is the wood's.
    West of x -1104 the horizon's far strip, whose sky is at 32, must not touch it: that sky is drawn over what is behind
    it only where the strip ends on nothing (else the lane is seen from the hillside past the wall's end)."""
    y, mid, y2 = 2000, 2008, 2016
    trees = dict(mid=GTREES, dontpegbottom=True, blocking=True, sideuser={"offsety_bottom": float(WALL_H - 512)})
    m.sector(rect(-1184, y, -1008, mid), **WALL_TOP)
    m.sector(rect(-1008, y, -992, y2), **WALL_TOP)
    m.sector(rect(-1104, mid, -1008, y2), **WALL_TOP)
    m.sector([(-1184, mid), (-1184, y2 - 1), (-1136, y2 - 1), (-1104, y2), (-1104, mid)], **BEHIND)
    crest((-1184, mid), (-1008, mid), **UNSEEN)
    m.line((-1008, y), (-1008, y2), **UNSEEN)
    m.line((-1008, y), (-1000, y), **UNSEEN)                          # (joins it to garden_wall()'s)
    m.line((-992, y), (-992, y2), **trees)
    m.cut((-1072, y2))
    m.line((-1072, y2), (-992, y2), **trees)
    m.line((-1104, y2), (-1072, y2), **dict(trees, mid="AJ28HTW"))


# the garden walls round the grounds (2026-12-27; Vadim's picture from the forecourt: the painted firs over the wall, 360
# high with a band of haze at their top, read as a flat green upper wall): the road's, the gate passage's, the forecourt's
# and the west yard's are the court's, WALL_H high, the wood's low edge on them, the sky over it. Each stretch runs from
# one porch or front of the building to the next, the outside on its right hand (ajarmap.beyond)
GROUNDS = [
    [(-64, -320), (-384, -320), (-384, -832), (384, -832), (384, -320), (256, -320)],        # the road, round to the gate
    [(-128, -192), (-128, -256), (-64, -256)],                                               # the passage, by the gate
    [(128, -256), (128, 0), (448, 0), (448, 512)],                                           # its east side, the forecourt's
    [(-448, 192), (-448, 0), (-128, 0), (-128, -64)],                                        # the forecourt's west half
    [(-448, 512), (-448, 320)],
    [(-1168, 448), (-1168, 64), (-1072, 64)],                                                # the yard, to the boiler house
    [(-944, 64), (-464, 64), (-464, 192)],
    [(-464, 320), (-464, 448)],
]
G_CREST, G_TOP, G_SHUT = 3, 6, 7
# What stands in those walls with a door, a frame or an arch in it is a gate pier, PIER_H high (2026-12-27: a porch with a
# lower ceiling drew the building's front from its roof up to the sky, a tower 512 high on a wall of 152): the wall over the
# door, 1 before the garden wall's plane, ends in the front's own crown (AJ7Y3's top 42: parapet, chevrons), the sky over
# it; the porch's roof is a slab 128..WALL_H hung on it, in the garden wall's coping. The gate's two, frame 101's and the
# lintel over the bars between them make one gatehouse. From 224 on the building's front (512, at y 512) shows over it from
# nowhere on the road. (the porch, which side of it is the wall: the way out through that wall)
PIER_H, PIER_SLAB, LINTEL = 224, 417, 418
PIERS = [((-64, -384, 64, -320), (0, 1)), ((128, -384, 256, -320), (0, 1)),                  # the road: the gate, frame 101
         ((-64, -256, 64, -192), (0, -1)), ((-128, -192, -64, -64), (-1, 0)),                # the passage: the gate, RED's
         ((-448, 192, -384, 320), (-1, 0)), ((-528, 192, -464, 320), (1, 0)),                # the arch, from both its sides
         ((-1072, 64, -944, 128), (0, -1))]                                                  # the boiler house
PIER_TOP = dict(BEHIND, floor=PIER_H, ceil=PIER_H, side=FRONT or "AJBRICK", wall=FRONT or "AJBRICK")   # a pier's body: shut


def pier(box):
    """The porch `box` of PIERS for fit(): its place under the open sky (whose ceiling is at PIER_H: nothing is drawn from
    it up to the sky), and along the wall, 1 deep, the old porch under the wall over the door. 1 is left at either end of
    that, or its ends would stand up to the sky: piers() backs it."""
    x1, y1, x2, y2 = box
    ox, oy = dict(PIERS)[box]
    at = {(0, 1): (x1 + 1, y2 - 1, x2 - 1, y2), (0, -1): (x1 + 1, y1, x2 - 1, y1 + 1),
          (1, 0): (x2 - 1, y1 + 1, x2, y2 - 1), (-1, 0): (x1, y1 + 1, x1 + 1, y2 - 1)}[ox, oy]
    return [(box, dict(ceil=PIER_H, ctex="F_SKY1", wall=LOWW or "AJBRICK", id=PIER_SLAB)), (at, dict(low(), id=0))]


def piers():
    """What the porches of PIERS need besides: the wall at the two ends of each (1 wide, half a square behind it), the slabs, and over the bars
    beside the gate the lintel, 96..PIER_H, in the front's picture."""
    for (x1, y1, x2, y2), (ox, oy) in PIERS:
        for v in ((x1, x2 - 1) if oy else (y1, y2 - 1)):
            w = (y2 if oy > 0 else y1) if oy else (x2 if ox > 0 else x1)
            a, b = ((v, w), (v + 1, w)) if oy else ((w, v), (w, v + 1))
            end, near = (b, a) if v % 2 else (a, b)                       # (the porch's corner, a multiple of 16; the way in)
            m.sector([end, near, (near[0] + ox, near[1] + oy)], floor=128, ceil=128, light=NIGHT, ftex="AJTRIMF", ctex="AJTRIMF", wall=LOWW or "AJBRICK")
            plate = LOOK and a == (255, -320)                         # (the last of the plate beside frame 101)
            step = tuple(p - q for p, q in zip(near, (ox, oy)))          # (the wall's side there, 1 deep: no lighter or darker)
            m.line(near, step, sideuser={"nofakecontrast": True, "light": -8 if oy else 8})
            m.line(a, b, upper=FRONT, dontpegtop=True, **dict(lower="AJSITE7A", lowerx=31) if plate else dict(lower=LOWW))
    roofed(7, PIER_SLAB, 128, WALL_H, NIGHT, GWALL, PORCH, ROOFF)
    # (the air between that roof and the pier's top, closed unseen as over the stile: nobody hovers there, or is seen there)
    roofed(9, PIER_SLAB, WALL_H, PIER_H, NIGHT, "-", "AJTRIMF", "AJTRIMF", 1, 0)
    roofed(8, LINTEL, 96, PIER_H, 170, FRONT or "AJBRICK", "AJTRIMF", ROOFF)


# On both sides of the passage the ground behind the wall is open, as high as the wall, and shut farther out: the gate's
# and RED's piers are seen from the forecourt over the passage's corners, and a wall shut at its back cut them off there in
# mid-air. (first point, second point) of the stretches that are open behind; the ground, a rectangle each, and what shuts
# it. RED's recess is left out of it, 8 round it, and the pier before it, 7 deep: G_PIER is their sides, PIER_H high, what
# the forecourt sees over its wall
G_OPEN = {((-128, -192), (-128, -256)), ((128, -256), (128, 0)), ((128, 0), (448, 0)), ((-448, 0), (-128, 0)), ((-128, 0), (-128, -64))}
G_GROUND = [(-455, -263, -200, -7), (-200, -88, -135, -7), (-200, -263, -135, -168), (135, -254, 455, -7)]
G_EDGE = [(-456, -264, -135, -263), (-456, -263, -455, -7), (135, -255, 456, -254), (455, -254, 456, -7)]
G_PIER = [(-135, -88, -134, -64), (-200, -89, -134, -88), (-200, -167, -199, -89), (-200, -168, -134, -167), (-135, -192, -134, -168)]


def grounds():
    """GROUNDS, called when everything they touch is laid. Behind each face a strip of the wall's top, G_TOP deep, the
    treetops along the middle of it (crest()), and behind that one closed under the sky (BEHIND), 1 deep, its outer edge
    a one-sided wall; the last 1 of either end is shut so too (left open, what ends it stood up as a post 6 wide, 512 high,
    alone among the stars): against the building as high as the wall, against a pier as high as the pier, whose side it is. So a yard sees its own wall, the trees and the sky, and nothing of what is behind: nobody sees,
    shoots or flies over, and no lamp shines through. In all 7, not the court's 32: between the forecourt and the yard
    there are 16, each has its own wall in them and 2 are left between; and nobody stands high enough here to look down on
    the top."""
    posts = {p for (x1, y1, x2, y2), (ox, oy) in PIERS for p in ((x1, y1), (x1, y2), (x2, y1), (x2, y2))} | {(128, -256)}
    for path in GROUNDS:
        def inward(p, q):                                                # 1 from p towards q
            return tuple(u + (v > u) - (v < u) for u, v in zip(p, q))

        run = [inward(path[0], path[1])] + path[1:-1] + [inward(path[-1], path[-2])]
        first = len(m.sectors)
        caps, lines = ajarmap.beyond(m, run, [(G_CREST, WALL_TOP), (G_TOP, WALL_TOP), (G_SHUT, BEHIND)])
        runs = list(zip(path, path[1:]))
        for k, ab in enumerate(runs):
            if ab in G_OPEN:
                m.sectors[first + 2 * len(runs) + k].update(ceil=512, wall=WALL_TOP["wall"], side=GWALL)
        for cap, p, q, ab in ((caps[0], path[0], run[0], runs[0]), (caps[1], path[-1], run[-1], runs[-1])):   # its two
            (_, c), n = cap[-1], (p[0] - q[0], p[1] - q[1])              # ends, shut as its back is (or a pier's side)
            if p not in posts:
                m.sector([q, p, (c[0] + n[0], c[1] + n[1]), c], **BEHIND)
                continue
            d = tuple((v > u) - (v < u) for u, v in zip(q, c))           # (the wall's own face runs on to the porch: the
            q1, p1 = (q[0] + d[0], q[1] + d[1]), (p[0] + d[0], p[1] + d[1])   # pier's side stands 1 behind it, and closes
            m.sector([q, p, p1, q1], **WALL_TOP)                         # that 1 by a corner cut off behind the porch)
            m.sector([q1, p1, (c[0] + n[0], c[1] + n[1]), c], **PIER_TOP)
            if p == (128, -256):                                         # (beside the lintel this is a step of 1 in its face)
                m.line(q1, p1, sideuser={"nofakecontrast": True, "light": -8})
            m.sector([p, (p1[0] + n[0], p1[1] + n[1]), p1], **PIER_TOP)
        for a, b in lines[0]:
            crest(min(a, b), max(a, b), **UNSEEN)
        for p, (a, _) in zip(run[1:-1], lines[0][1:]):                   # nor past the edge of a corner that stands out
            m.line(p, a, **UNSEEN)
        corners = {v for p in m.polys for v in p} | m.cuts
        for a, b in runs:                                                # the faces, piece by piece as the furniture cuts
            i = 0 if a[1] == b[1] else 1                                 # them, their picture laid by its place in the world
            at = sorted(v for v in corners if v[1 - i] == a[1 - i] and min(a[i], b[i]) <= v[i] <= max(a[i], b[i]))
            for p, q in zip(at, at[1:]):                                 # (from the yard it runs against the path)
                u = (p[i] if b[i] < a[i] else -q[i]) % 64
                plate = LOOK and p[1] == q[1] == -320 and 256 <= p[0] and q[0] <= 288   # the gate's plate: its half on this
                m.line(p, q, blocking=True, lower="AJSITE7B" if plate else GWALL, lowerx=p[0] - 224 if plate else u)   # wall
    for r in G_GROUND:
        m.sector(rect(*r), **WALL_TOP)
    for r in G_EDGE:
        m.sector(rect(*r), **BEHIND)
    for r in G_PIER:
        m.sector(rect(*r), **PIER_TOP)
    piers()


# === the way in: nobody about ====================================================
# the road: start here. The gate is bolted on the inside; beside it, bars to
# look through and an empty frame
fit((-384, -832, 384, -320), [
    ((-64, -832, 64, -320), PATH),
    *pier((-64, -384, 64, -320)),                                          # before the gate
    *pier((128, -384, 256, -320)),                                         # before the frame
    ((-320, -640, -256, -448), GSEAT),                                       # a bench for those who wait
], above=FRONT, floor=0, light=NIGHT, ftex="AJGRASS", **OPEN)
recess((160, -320), (224, -320), (0, 1), 0, 101, 201, plate=True)            # the frame by the gate
if LOOK:
    # right of it the trials room's plate of the observatory, over the edge of the porch: a piece of each of the two walls
    m.cut((288, -320))
    ajarmap.site_plate(m, (224, -320), (256, -320), "7A", ((224, -320), (288, -320)))
    # (7B, the garden wall's: grounds())
# the gate passage: RED's far side, three steps from that frame
fit((-128, -256, 128, 0), [
    ((-64, -256, 64, 0), PATH),
    *pier((-64, -256, 64, -192)),
    *pier((-128, -192, -64, -64)),
], above=FRONT, floor=0, light=NIGHT, ftex="AJGRASS", **OPEN)
recess((-128, -160), (-128, -96), (-1, 0), 0, far_id(RED), 101, far_colour=RED)
m.line((-128, -160), (-128, -96), special=11, args=(GATE, 32), playercross=True)   # coming in draws the bolt
# the forecourt
fit((-448, 0, 448, 512), [
    ((-64, 0, 64, 512), PATH),
    ((-96, 448, 96, 512), low()),                                            # before the front door
    *pier((-448, 192, -384, 320)),                                         # before the arch to the yard
    ((-32, 224, 32, 288), dict(floor=40, ftex="AJSTEEL", side=STONE)),       # the sundial
    ((-288, 96, -160, 128), GSEAT), ((160, 96, 288, 128), GSEAT),
    ((-288, 384, -160, 416), GSEAT), ((160, 384, 288, 416), GSEAT),
], above=FRONT, floor=0, light=NIGHT, ftex="AJGRASS", **OPEN)
windows(512, (-384, -256, 192, 320))                                         # the building's front
front(((-448, 512), (-96, 512)), ((96, 512), (448, 512)))
bolted((-32, -320), (32, -320), (0, 1), 0, GATE, "A", "A", thick=64, line_id=311)
bars((64, -320), (128, -320), (0, 1), 0, "Y", "Y", thick=64,
     by=[((160, -320), (0, 1))])                                             # (frame 101 beside it)
for half in m.sectors[-2:]:                                                  # its lintel is a slab under the sky: piers()
    half.update(ceil=PIER_H, ctex="F_SKY1", id=LINTEL)
for y in (-320, -256):                                                       # (the wall under them is laid from the sky at
    m.line((64, y), (128, y), sideuser={"offsety_bottom": 512.0 - PIER_H})   # 512, as the front is, its base on the ground)

# the hall: GREEN, a frame, and three doors
fit((-256, 528, 256, 912), [
    ((-64, 528, 64, 912), RUN),
    ((-224, 560, -160, 624), SEAT), ((-224, 816, -160, 880), SEAT),
    ((160, 816, 224, 880), PLINTH),                                          # a globe on its stand
], floor=0, ceil=256, light=lux(185, 140), **HALL)
pictures("H", 528, (-192, 128))
pictures("H", 912, (128, -192))
door((-32, 512), (32, 512), (0, 1), 0, "A", "H")
recess((256, 560), (256, 624), (1, 0), 0, 105, 201, plate=True)              # the hall's frame

# the west yard, and the lane north out of it
fit((-1168, 64, -464, 448), [
    *pier((-528, 192, -464, 320)),
    *pier((-1072, 64, -944, 128)),                                         # before the boiler house
    ((-848, 224, -784, 288), dict(floor=32, ftex="AJWATER", side=STONE)),    # the well
    ((-656, 96, -592, 224), GSEAT),
], above=FRONT, floor=0, light=NIGHT, ftex="AJGRASS", **OPEN)
windows(448, (-1008, -768, -592))                                            # the library's back
front(((-1008, 448), (-464, 448)))
opening((-448, 224), (-448, 288), (-1, 0), 0, "A", "A")
fit((-1168, 448, -1008, 2000), [
    ((-1168, 768, -1104, 896), low()),                                       # before the west wing's door
    ((-1168, 1728, -1104, 1952), dict(id=PORCH_SLAB)),                       # before the shed: garden_lane()'s porch
    ((-1072, 1152, -1008, 1280), dict(CRATE, floor=48)),                     # crates
    ((-1168, 1408, -1104, 1472), dict(CRATE, floor=48)),
    # where the low stretch begins the building goes over the lane, from the garden wall's height up: seen from the court
    # its north face closes the lane's gap between the roof's wall and the west wing, as MAP28's building does there
    # (lift: its walls laid from the sky, as the lane's)
    ((-1168, 1632, -1008, 1696), dict(ceil=WALL_H, ctex=PORCH, lift=WALL_H - 512)),
], floor=0, light=NIGHT, ftex=PAVE, **BUILT)
windows(-1168, (960, 1088, 1216, 1536), "y")                                 # the west wing
# the boiler house: bolted inside, and one of the places a Stray door opens onto.
# A Stray door is luck (Vadim, 2026-11-18: all of the kills and items have to be
# within reach): a lever in the cellar's alcove draws the bolt too
m.sector(rect(-1168, -16, -848, 48), ceil=128, light=120, wall=BOILERW, ftex="AJPIT")
m.sector(rect(-1168, -208, -848, -16), ceil=128, light=120, wall=BOILERW, ftex="AJPIT")
bolted((-1040, 64), (-976, 64), (0, -1), 0, BOILER, "A", "XB", line_id=305)
ajarmap.unbolt(m, (-1168, -16), (-848, -16), BOILER)
ajarmap.stray_place(m, 0, (-1040, -208), (-976, -208), (0, -1), 0)
grounds()
# the shed in the lane (secret), seen through bars: shoot its bell. It and the lane's side north of y 1696
garden_lane()

# === the library, under its stacks ===============================================
fit((-800, 528, -272, 912), [
    ((-336, 656, -272, 784), low()),                                         # before the hall's door
    ((-784, 528, -656, 592), low()),                                         # before the frame
    ((-640, 656, -448, 720), dict(WOOD, floor=32)), ((-640, 784, -448, 848), dict(WOOD, floor=32)),   # tables
    ((-432, 528, -368, 592), dict(BOOKS, floor=112)), ((-432, 848, -368, 912), dict(BOOKS, floor=112)),
], floor=0, ceil=320, light=lux(170, 120), color=WARM, **LIB)
door((-256, 688), (-256, 752), (-1, 0), 0, "H", "A")
recess((-752, 528), (-688, 528), (0, -1), 0, 102, 201, color=WARM, plate=True)  # the frame under the stacks
fit((-992, 528, -800, 912), [
    ((-992, 624, -960, 848), dict(BOOKS, floor=UP + 72)),                    # shelves
], floor=UP, ceil=320, light=lux(180, 120), color=WARM, **STACKS)
rail(((-800, 528), (-800, 688)), ((-800, 752), (-800, 912)))                 # a gap over the library
recess((-928, 528), (-864, 528), (0, -1), UP, far_id(GREEN), 101, far_colour=GREEN, color=WARM)

# === the dome, under its gallery =================================================
# Eight-sided: a square 768 with 192 cut off each corner. The gallery runs
# round the west, north and east of it, 160 up. Two low bays open out of the
# slanting walls, where the corners were: the frame's on the floor, and over
# on the gallery YELLOW's far side. The middle of the roof is stepped up, and
# the slit runs through it from wall to wall.
DOME_BOX = (-384, 928, 384, 1696)
ROUND = ajarmap.octagon(*DOME_BOX, 192)
LANTERN = ajarmap.octagon(-240, 1072, 240, 1552, 144)
DARK = lux(175, 120)
fit(DOME_BOX, [
    (LANTERN, dict(ceil=512)),
    ((-32, 928, 32, 1696), dict(ctex="F_SKY1")),                             # the slit, open to the stars
    ((-96, 928, 96, 992), low()),                                            # before the hall's door
    ((-384, 1056, -256, 1440), GAL), ((256, 1056, 384, 1440), GAL), ((-128, 1568, 128, 1696), GAL),
    ([(-384, 1440), (-256, 1440), (-128, 1568), (-128, 1696), (-384, 1696)], GAL),
    ([(384, 1440), (256, 1440), (128, 1568), (128, 1696), (384, 1696)], GAL),
    ((-384, 1216, -320, 1344), dict(GAL, **low(UP))),                        # before the roof's door
    ((-96, 1632, 96, 1696), dict(GAL, **low(UP))),                           # before the night room's
    ((-64, 1248, 64, 1376), PIER),                                           # the pier of the telescope
    ((-160, 1088, -96, 1152), CASE), ((96, 1088, 160, 1152), CASE),
], outline=ROUND, floor=0, ceil=448, light=DARK, color=SKY, **DOME)
for a, b in edges(LANTERN):                                                  # the step in the roof
    slant(a, b, upper=SHELL) if a[0] != b[0] and a[1] != b[1] else m.line(a, b, upper=SHELL)
SE, NE = ((192, 928), (384, 1120)), ((192, 1696), (384, 1504))               # the slanting walls with a bay in them
slant((-384, 1120), (-192, 928))
slant((-384, 1504), (-192, 1696))
m.sector([(192, 928), (288, 1024), (352, 1024), (352, 928)], floor=0, light=DARK, color=SKY,
         **dict(DOME, **low()))                                              # the frame's bay
slant((192, 928), (288, 1024), SE, **(dict(upper=T("D"), dontpegtop=True) if LOOK else {}))
slant((288, 1024), (384, 1120), SE)
m.sector([(192, 1696), (352, 1696), (352, 1600), (288, 1600)], light=DARK, color=SKY,
         **dict(DOME, **dict(GAL, **low(UP))))                               # the bay of YELLOW's far side
slant((192, 1696), (288, 1600), NE, **(dict(upper=T("D"), dontpegtop=True) if LOOK else {}))
slant((288, 1600), (384, 1504), NE)
door((-32, 912), (32, 912), (0, 1), 0, "H", "A")
recess((288, 928), (352, 928), (0, -1), 0, 103, 201, color=SKY, plate=True)  # the frame under the gallery
recess((256, 1696), (320, 1696), (0, 1), UP, far_id(YELLOW), 101, far_colour=YELLOW, color=SKY)
rail(((-320, 1056), (-256, 1056)), ((256, 1056), (320, 1056)),
     ((-256, 1056), (-256, 1344)), ((-256, 1408), (-256, 1440)),             # a gap on the west side
     ((256, 1056), (256, 1344)), ((256, 1408), (256, 1440)),                 # and on the east
     ((-128, 1568), (64, 1568)))                                             # and on the north
for a, b in (((-256, 1440), (-128, 1568)), ((256, 1440), (128, 1568))):      # the gallery's slanting fronts
    rail((a, b), **(dict(fit=(a, 192 / math.dist(a, b))) if LOOK else {}))
# the night room off the gallery: bolted inside
ajarmap.way_round(m, NX, NY, BLUE, floor=UP)
bolted((-32, 1696), (32, 1696), (0, 1), UP, NIGHT_BOLT, "A", None, line_id=304)
ajarmap.unbolt(m, (NX, NY + 32), (NX + 320, NY + 32), NIGHT_BOLT)

# === the roof, between the lane and the dome ======================================
fit((-992, 928, -400, 1696), [
    ((-464, 1216, -400, 1344), low(UP)),                                     # before the gallery's door
    ((-832, 1088, -704, 1216), SKYLIGHT),                                    # skylights
    ((-832, 1408, -704, 1536), SKYLIGHT),
], above=LOOK and T("YD"), floor=UP, light=NIGHT + 10, ftex=ROOFF, **ROOFO)
for corner in ([(-400, 1120), (-208, 928), (-400, 928)], [(-400, 1504), (-208, 1696), (-400, 1696)]):
    m.sector(corner, floor=UP, light=NIGHT + 10, ftex=ROOFF, **ROOFO)        # the roof runs in where the dome's corners were
    slant(corner[0], corner[1], **(dict(mid=T("YD")) if LOOK else {}))
front(((-400, 1120), (-400, 1216)), ((-400, 1344), (-400, 1504)), tex=T("YD"))    # the dome
door((-384, 1248), (-384, 1312), (-1, 0), UP, "A", "A", line_id=306)

# === the hillside, the ravine, the knoll ==========================================
# under the roof's north edge: steps up to it, and at their head a gap by a
# gatepost that no door fits through. With a door the way is down: off the roof
ajarmap.fitted(m, (-992, 1696, -400, 2000), [
    ((-464, 1952 - 32 * i, -400, 1984 - 32 * i), dict(floor=20 * (i + 1), ftex=PAVE, side=STONE))
    for i in range(8)] + [
    ((-464, 1696, -400, 1728), dict(floor=UP, ftex="AJTRIMF", side=STONE)),
    ((-416, 1696, -400, 1728), dict(floor=UP + 56, ftex="AJTRIMF", side=STONE)),
], floor=0, light=NIGHT, ftex="AJGRASS", **BUILT)
m.line((-464, 1696), (-416, 1696), id=ajarmap.SQUEEZE, blockmonsters=True)
rail(((-992, 1696), (-704, 1696)), ((-640, 1696), (-464, 1696)))             # a gap to jump down by
garden_wall()                                                                # the stile in it, from the lane
# the slope down to the ravine; the stump of the bridge tower has the frame
HILL = dict(floor=0, light=NIGHT, ftex="AJGRASS", **WILD)
ajarmap.fitted(m, (-992, 2000, -96, 2400), [((-672, 2128, -608, 2192), dict(floor=48, side=STONE)),
                                           ((-352, 2256, -288, 2320), dict(floor=48, side=STONE))], **HILL)
ajarmap.fitted(m, (-96, 2000, 32, 2272), [], **HILL)
fit((32, 2000, 800, 2400), [((32, 2272, 96, 2400), low()),
                            ((416, 2128, 480, 2192), dict(floor=48, side=STONE))], above=FRONT, **HILL)
over((32, 2400), (96, 2400), FRONT)                                          # the tower stump, from the ravine
windows(2000, (-256, 128, 256, 576))                                         # the back of the building
front(((-400, 2000), (-96, 2000)), ((-96, 2000), (32, 2000)), ((32, 2000), (800, 2000)))
front(((-96, 2272), (-96, 2400)), ((-96, 2272), (32, 2272)), ((-96, 2400), (32, 2400)))   # the tower's stump
recess((32, 2304), (32, 2368), (-1, 0), 0, 104, 201, plate=True)             # the hillside's frame
# the ravine: steps out of it at the west end, a cave at the foot of the far bank
# Its far bank, either side of the knoll, is MAP28's since 2026-12-26 (map_return_hill.far_bank): open ground at 48 under
# the sky, the wood's tops on it, the building's front along its whole north edge. The cave is under its west part:
# roofed by 3D floors, as MAP28's (cave()). (Before, the sky came down to 48 along the bank's foot and hid all that.)


def bridge_wreck():
    """What is left of the footbridge that MAP28 blows up (Vadim, 2026-12-16: "should we add here leftovers of the
    bridge, that we demolish later?"): MAP28 NOW's wreck as it lies after the blast, at the same coordinates and in
    the same pictures (map_return_hill.wreck_landed: three lengths of the deck, the south one
    tilted from -98 to -110, the others at -120 and -112, the gaps between
    them to the rock, snapped joists, two parapets lying beside it, three trestle posts snapped and standing, one
    lying aslant). Nothing of it is a way: its highest walked piece is 110 under either bank, its posts (8 by 8, 44 to
    56 high) are climbed by nobody. Unlit, unsaid. (Imported here, not at the top: map_return_hill imports this
    module.)"""
    import map_return_hill
    return map_return_hill.wreck_landed()


# The way up out of the east half (Vadim's note of 2026-12-18, at the east end: "this far side is looking solid as in
# map28 there was some way-out there"): MAP28 NOW's worn path as it is there, at the same coordinates and in the same
# pictures (map_return_hill.east_path(): sixteen ragged rises of 8 eastward up to the hillside, x 544..800, from the
# bank's wall at y 2400 to 2464..2520, earth treads and worn rock; four boulders against the far bank, x 520..800,
# with weeds round their feet; the steps laid by hand in STEPS_BOX, east_path_laid()), under the ravine's night
# light. A second way between the ravine and the hillside, which PUZZLE counts as one place. With it (his second word,
# "looks strange why it's just solid wall there even though later we have hole there") what is left of MAP28 THEN's low
# road's mouth in the end wall north of the path's top step, packed with the fall, and a low heap before it
# (map_return_hill.NOW_PORTAL, MOUTH_HEAP: the bank came down over the mouth, the path goes up over the slide).
def east_path(first=None):
    """The path's features for the ravine's fit; with `first` (the fit's first sector), its steps laid in the hole."""
    import map_return_hill
    if first is None:
        return map_return_hill.east_path()
    map_return_hill.east_path_laid(m, RAVINE_FLOOR, first)


RAVINE_FLOOR = dict(floor=PIT, light=NIGHT - 20, ftex=ROCKF, **WILD)
RAVINE_FIRST = len(m.sectors)
fit((-992, 2400, 800, 2592), [
    ((-768 - 32 * i, 2400, -736 - 32 * i, 2464), dict(floor=PIT + 16 * (i + 1), ftex=PAVE, side=STONE))
    for i in range(8)] + [
    ((-848, 2528, -720, 2592), dict(id=2922)),                               # the cave's porch (map_return_hill.PORCH_SLAB)
    ((200, 2464, 328, 2528), dict(ftex="AJWATER")),
] + bridge_wreck() + east_path(), above=LOOK and "AJ7XR", **RAVINE_FLOOR)
east_path(RAVINE_FIRST)


def cave():
    """The cave under the far bank's west part (secret), and the bank on both sides of the knoll, as MAP28 THEN has them
    (map_return_hill: far_bank(), cave_door(), slabs()). The bank's top is open ground, so the cave, its porch and its
    door are open to the sky by their sectors and roofed by 3D floors; the door's leaf is one too, its control sector
    tagged CAVE. A bolted door as ajarmap.bolted's: drawn for good by the lever in the transit house, by crossing the
    cave (a Stray door's arrival) or by USE from inside, but what moves is the leaf's underside: DRAWN, the control
    sector's floor from -128 up to -32, heard as a door. The Stray place in its west wall (MAP28 has none) is roofed the
    same way; behind its portal line the sky is no higher than the bank, or the open door would stand up out of it."""
    import map_return_hill as hill
    light = dict(knoll=NIGHT, ravine=NIGHT - 20, cave=140)
    then = hill.THEN
    room = dict(floor=PIT, ceil=512, ctex="F_SKY1", light=NIGHT, wall=CAVEW, ftex=ROCKF, id=hill.CAVE_SLAB[then])
    m.sector(rect(*hill.CAVE1), **room)
    m.sector(rect(*hill.CAVE2), special=1024, **room)
    hill.cave_door(m, light, hill.LEAF[then], hill.PORCH_SLAB[then])
    m.line((-816, 2608), (-752, 2608), playeruse=True, id=307, **DRAWN)
    m.line((-896, 2672), (-672, 2672), playercross=True, **DRAWN)
    # the control sectors: behind the front, where nobody comes, nearer to the lever than the door is (the leaf is heard
    # from its control sector)
    cx, cy = -816, 3008
    hill.slabs(m, then, light, at=(cx, cy), cause=CAVE, moved=dict(soundsequence="DoorOpenNormal"))
    # the Stray place: a recess 16 deep and the stub behind its portal line
    first = len(m.sectors)
    x1, x2, y1, y2, top = -912, -896, 2704, 2768, hill.WOOD_F
    ajarmap.stray_place(m, 1, (x2, y1), (x2, y2), (-1, 0), PIT, color=ROSE)
    trim, flat = m.sectors[first]["wall"], m.sectors[first]["ftex"]
    m.sectors[first].update(ceil=512, ctex="F_SKY1", light=NIGHT, id=STRAY_SLAB)
    m.sectors[first + 1].update(ceil=top, ctex="F_SKY1", light=NIGHT, id=STRAY_SLAB)
    m.line((x1, y1), (x1, y2), dontpegbottom=True, upper="-", lower="-")     # its face stands on the floor
    # the bank's trees go on over it, on the lines they stand on in MAP28: along its mouth, raised from the cave's floor to
    # the bank's top, and along its south side, in one picture (`whole`) from the grid's x -992. None stands on a line
    # against the stub (no sky over it): a strip of the bank 1 wide lies between, the stub's corner cut for it
    trees = dict(mid="AJ7XT", midboth=True, dontpegbottom=True)
    m.line((x2, y1), (x2, y2), midraise=top - PIT, **trees)
    x0 = x1 - ajarmap.STUB
    m.polys[first + 1] = [(x0, y1 + 1), (x0, y2), (x1, y2), (x1, y1), (x1 - 1, y1 + 1)]
    m.sector([(x0, y1), (x0, y1 + 1), (x1 - 1, y1 + 1), (x1, y1)], floor=top, ceil=512, ctex="F_SKY1", ftex="AJ7XK",
             light=NIGHT, wall=BACK, side="AJ7XR")
    row = dict(trees, whole=((-992, y1), (x2, y1)))
    m.line((-992, y1), (x0, y1), **row)
    m.line((x0, y1), (x1, y1), **row)
    for y, more in ((y1, row), (y2, {})):                                    # its reveals, from its roof down
        m.line((x1, y), (x2, y), lower=trim, sideuser={"offsety_bottom": float(PIT + 96 - top)}, **more)
    cy += 3 * 96
    m.sector(rect(cx, cy, cx + 64, cy + 64), floor=PIT + 96, ceil=top, light=176, wall=CAVEW, ftex=flat, ctex="AJ7XK")
    m.line((cx, cy), (cx, cy + 64), special=160, args=(STRAY_SLAB, 1, 0, 255), dontdraw=True)
    for p, q in (((cx, cy + 64), (cx + 64, cy + 64)), ((cx + 64, cy + 64), (cx + 64, cy)), ((cx + 64, cy), (cx, cy))):
        m.line(p, q, dontdraw=True)
    # the banks, west and east of the knoll
    hill.far_bank(m, light, BACK, hill.WOOD_XS, hill.WOOD_YS, hill.CAVE_DOOR, hole=(x0, y1, x2, y2))
    hill.far_bank(m, light, BACK, hill.WOOD_E_XS, hill.WOOD_YS)


BACK = FRONT or "AJBRICK"
STRAY_SLAB = 2930                                                            # the Stray place's roof (map_return_hill's tags
#                                                                              beside it: 2920 the cave's, 2922, 2925 the leaf)
DRAWN = dict(special=37, args=(CAVE, 32, 32, 1))                             # Floor_MoveToValue: the leaf up to -32
cave()


# Where the hill ends the wood is below it: a bank of rock to stop at, the
# tops of the trees over it, and beyond them the country under the stars.
def horizon(path, first, last, **ends):
    """`path` as ajarmap.beyond's. `first` and `last` are the walls the bank and
    the wood end against (the building's). None: nothing stands there, the end
    is open. A wall there would rise to the sky's 512 with nothing beside it (a
    slab of firs 608 high alone among the stars, seen from the hill: Vadim,
    2026-11-25). So over the last 32 of an open end the sky comes down as it
    does along the wood's far side: to 48 over the bank, to
    32 over the wood, and what closes the end is 16 of rock and the country."""
    sky = dict(ceil=512, ctex="F_SKY1", light=NIGHT, wall="AJ7XN")
    steps = [
        (16, dict(sky, floor=32, ftex="AJ7XR", side="AJ7XR")),
        (112, dict(sky, floor=-96, ftex="AJ7XK")),
        (144, dict(sky, floor=-96, ceil=32, ftex="AJ7XK", wall="AJ7XH")),
    ]
    low = [(16, dict(steps[0][1], ceil=48, wall="AJ7XR")), (112, steps[2][1]), (144, steps[2][1])]

    def toward(p, q, d):
        return (p[0] + d * ((q[0] > p[0]) - (q[0] < p[0])), p[1] + d * ((q[1] > p[1]) - (q[1] < p[1])))

    # an open end: the strips stop 32 short (cut as the end is, square or mitred), and the last 32 is theirs, low
    mid = list(path)
    if first is None:
        mid[0] = toward(path[0], path[1], 32)
    if last is None:
        mid[-1] = toward(path[-1], path[-2], 32)
    caps, lines = ajarmap.beyond(m, mid, steps, **ends)
    edge = list(lines[0])
    for cap, at, to, tex in ((caps[0], mid[0], path[0], first), (caps[1], mid[-1], path[-1], last)):
        if tex is None:
            v = (to[0] - at[0], to[1] - at[1])
            for (a, b), (_, props) in zip(cap, low):
                a2, b2 = (a[0] + v[0], a[1] + v[1]), (b[0] + v[0], b[1] + v[1])
                m.sector([a, a2, b2, b], **props)
            edge.append((cap[0][1], (cap[0][1][0] + v[0], cap[0][1][1] + v[1])))
    for a, b in zip(path, path[1:]):
        m.line(a, b, blocking=True)                                          # nothing walks or flies off the hill
    for a, b in edge:
        m.line(a, b, mid="AJ7XT", midboth=True, dontpegbottom=True)
    for cap, tex in zip(caps, (first, last)):
        for a, b in cap[:2]:
            if tex:
                m.line(a, b, mid=tex)


horizon([(800, 2000), (800, 2944)], BACK, BACK)                              # east of the hill and of the far bank
# West of the hill the strips stop 16 short of the building's line: the lane
# is behind it there, and the garden wall at its north end is those 16.
horizon([(-992, 2944), (-992, 2016)], BACK, "")                              # west of the hill and of the far bank (it ends on
garden_north()                                                               # the building's front and on that wall)


def night_front():
    """The front along the hill's north edge never darker than 160 (map_return_hill.FRONT_NIGHT), as MAP28 THEN's."""
    import map_return_hill
    map_return_hill.night_front(m, 2944)


KNOLL_LAMPS = [(-340, 2912), (-170, 2912), (110, 2912), (274, 2912)]


def knoll_pools():
    """The pools of light round the knoll's four lamps, on its grass and up the front, as light as MAP28 THEN's there (its
    base 120 and fit()'s steps; the outermost, 145, is under this map's own 150)."""
    import map_return_hill as hill
    base = hill.LIGHT[hill.THEN]["knoll"]
    return [((x - d, y - d, x + d, y + d), dict(light=base + up)) for d, up in ((80, 50), (48, 80))
            for x, y in KNOLL_LAMPS] if DIM else []


BLIND_LIT = 208                                                              # the two blinds, a lamp behind them
# the knoll: VIOLET's far side looks back across the ravine at the frame
fit((-480, 2592, 416, 2944), knoll_pools() + [
    ((128, 2880, 256, 2944), low()),
    ((-320, 2880, -192, 2944), low()),
    ((-416, 2720, -352, 2784), dict(floor=48, side=STONE)),
], above=FRONT, floor=0, light=NIGHT, ftex="AJGRASS", **WILD)
# the building's front on the knoll is MAP28 THEN's (2026-12-26): the wood's green between its pale piers, two lit windows
# painted, two barred ones by the house's door; those are the house's own there, here a blind is drawn behind their bars:
# the astronomer and his company wait inside and are not to be seen, or shot, from the garden
for s in (0, 320) if LOOK else ():
    m.cut((s, 2944), (s + 64, 2944))
    m.line((s, 2944), (s + 64, 2944), mid=T("YA"))
for s in (-416, -160):
    bars((s, 2944), (s + 64, 2944), (0, 1), 0, FRONT, thick=8)
    m.line((s, 2952), (s + 64, 2952), mid=T("BL") if LOOK else "AJBOARD", lit=BLIND_LIT)
    whole = m.lineprops[frozenset(((s, 2944), (s + 64, 2944)))]
    xs = [s] + sorted({x + d for x, _ in KNOLL_LAMPS for d in (-80, -48, 48, 80) if s < x + d < s + 64}) + [s + 64]
    for p, q in zip(xs, xs[1:]) if DIM and len(xs) > 2 else ():              # the bars one picture, where a pool ends in it
        m.line((p, 2944), (q, 2944), **whole, sideuser={"offsetx_mid": float(p - s)})
recess((160, 2944), (224, 2944), (0, 1), 0, far_id(VIOLET), 101, far_colour=VIOLET)
night_front()
# the transit house: two locks. BLUE, and the lever of the cave
fit((-448, 2960, -64, 3280), [
    ((-288, 3088, -224, 3152), CASE),                                        # the transit instrument
    ((-128, 3216, -64, 3280), SEAT),
], floor=0, ceil=160, light=lux(170, 125), color=PLUM, **TRANSIT)
pictures("T", 3280, (-384, -256))
door((-288, 2944), (-224, 2944), (0, 1), 0, "A", "T", keys="34", line_id=303)
m.cut((-448, 3088), (-448, 3152))
m.line((-448, 3088), (-448, 3152), playeruse=True, **DRAWN, mid=f"AJ7LV{LOOK}" if LOOK else "AJLEVR", exact=True,
       id=308)

# === the west wing: one lock, off the lane =========================================
hall((-1632, 640, -1184, 1024), [((-1504, 768, -1376, 832)), ((-1312, 928, -1248, 992))], "WK", color=GOLD)   # workshop
hall((-1632, 1040, -1184, 1424), [((-1568, 1168, -1504, 1296)), ((-1312, 1168, -1248, 1296))], "WI")          # instruments
hall((-1632, 240, -1184, 624), [((-1440, 368, -1376, 496))], "WC", color=LEAF)                                # clocks
pictures("WK", -1632, (704, 896), "y")
pictures("WK", 640, (-1600, -1280))
pictures("WI", -1184, (1088, 1216, 1344), "y")
pictures("WI", 1040, (-1600, -1280))
pictures("WC", -1632, (256, 384, 512), "y")
pictures("WC", 240, (-1600, -1472, -1344, -1280))
pictures("WC", -1184, (320, 448), "y")
door((-1168, 800), (-1168, 864), (-1, 0), 0, "A", "WK", keys="1", line_id=301)
opening((-1440, 1024), (-1376, 1024), (0, 1), 0, "WK", "WI")
opening((-1440, 640), (-1376, 640), (0, -1), 0, "WK", "WC")
# the lens store: a hole no door fits through, PINK, and a frame. Beyond its
# bars the armoury (secret): PINK's far side. The armoury's own door into the
# instrument room is bolted inside
m.sector(rect(-1632, 1440, -1424, 1648), ceil=112, light=150, color=ROSE, wall=LENSW)
squeeze((-1560, 1424), (-1512, 1424), (0, 1), 0, "WI", LENSW)
m.sector(rect(-1408, 1440, -1184, 1504), ceil=112, light=150, color=ROSE, wall=ARMW)
m.sector(rect(-1408, 1504, -1184, 1648), ceil=112, light=150, color=ROSE, wall=ARMW, special=1024)
bars((-1424, 1528), (-1424, 1592), (1, 0), 0, LENSW, ARMW)
recess((-1560, 1648), (-1496, 1648), (0, 1), 0, 107, 201, color=ROSE, plate=True)
recess((-1328, 1648), (-1264, 1648), (0, 1), 0, far_id(PINK), 101, far_colour=PINK, color=ROSE)
bolted((-1320, 1424), (-1256, 1424), (0, 1), 0, ARMOURY, "WI", "XA")
ajarmap.unbolt(m, (-1408, 1504), (-1184, 1504), ARMOURY)

# === the east wing: one lock, off the hall =========================================
hall((336, 528, 784, 848), [((432, 624, 688, 656)), ((432, 720, 688, 752))], "EL", color=GOLD)          # lecture room
pictures("EL", 848, (448, 576))
pictures("EL", 528, (384, 512, 640))
# the planetarium: eight-sided, under a dome in three steps, the projector in the middle
SKYBOX = (800, 528, 1248, 976)
SKYROOM = ajarmap.octagon(*SKYBOX, 96)
STEPS3 = [(ajarmap.octagon(864, 592, 1184, 912, 72), 208), (ajarmap.octagon(912, 640, 1136, 864, 56), 232),
          (ajarmap.octagon(960, 688, 1088, 816, 32), 248)]
fit(SKYBOX, [(ring, dict(ceil=h)) for ring, h in STEPS3] + [((992, 720, 1056, 784), PLINTH)],
    outline=SKYROOM, floor=0, ceil=176, light=lux(120, 100), **PLANET)
for ring, _ in STEPS3:
    for a, b in edges(ring):
        slant(a, b, upper=STARS) if a[0] != b[0] and a[1] != b[1] else m.line(a, b, upper=STARS)
for a, b in edges(SKYROOM):
    if a[0] != b[0] and a[1] != b[1]:
        slant(a, b)
hall((800, 992, 1248, 1376), [((864, 1120, 928, 1184)), ((1120, 1120, 1184, 1184))], "EO",
     plinths=[(992, 1056, 1056, 1120)], color=PLUM)                                                    # orrery
pictures("EO", 800, (1024, 1216), "y")
pictures("EO", 1248, (1024, 1216), "y")
pictures("EO", 1376, (832, 1152))
door((256, 688), (256, 752), (1, 0), 0, "H", "EL", keys="2", thick=80, line_id=302)
opening((784, 656), (784, 720), (1, 0), 0, "EL", LOOK and "EP")
opening((992, 976), (1056, 976), (0, 1), 0, LOOK and "EP", "EO")
over((992, 1376), (1056, 1376), LOOK and T("EO"))                            # the head of the cellar steps
# steps down to the cellar: the cistern, and past it a hole into an alcove (secret)
ajarmap.stairs(m, (992, 1376), (1056, 1376), (0, 1), 0, CELLAR, light=150, **STEPS)
CELL = dict(floor=CELLAR, ceil=0, light=140, wall=CELLW, ftex="AJPIT")
ajarmap.fitted(m, (800, 1632, 1376, 1968), [
    ((1120, 1728, 1312, 1904), dict(floor=CELLAR - 16, ftex="AJWATER")),
    ((848, 1840, 960, 1920), dict(CRATE, floor=CELLAR + 48)),     # a crate, 48 clear of the walls: a Stray door leans behind it
], **CELL)
m.sector(rect(1392, 1760, 1536, 1888), floor=CELLAR, ceil=CELLAR + 96, light=120, wall=CAVEW, ftex="AJPIT",
         special=1024)
squeeze((1376, 1800), (1376, 1848), (1, 0), CELLAR, CELLW, CAVEW)
m.cut((1424, 1888), (1488, 1888))                                            # in the alcove, beside the hole: the boiler house's lever
m.line((1424, 1888), (1488, 1888), special=11, args=(BOILER, 32), playeruse=True, mid="AJ6LVG" if LOOK else "AJLEVR",
       exact=True)

# --- doors and keys ----------------------------------------------------------
m.thing(0, -768, 1, angle=90)                                             # player start, on the road
ajarmap.door(m, RED, 320, -340, angle=270)                                # leaning by the gate
ajarmap.door(m, GREEN, 236, 800, angle=180)                               # leaning in the hall
ajarmap.door(m, YELLOW, -1612, 1380, angle=0)                             # leaning in the instrument room
ajarmap.door(m, VIOLET, 300, 2020, angle=90)                              # leaning on the hillside
ajarmap.door(m, BLUE, -428, 3240, angle=0)                                # leaning in the transit house
ajarmap.door(m, PINK, -1612, 1620, angle=0)                               # leaning in the lens store
ajarmap.stray(m, -1028, 1600, angle=180)                                  # Stray doors: in the lane
ajarmap.stray(m, -960, 960, angle=0)                                      # on the roof
ajarmap.stray(m, -820, 880, angle=180)                                    # on the stacks
ajarmap.stray(m, 820, 1940, angle=0)                                      # in the cellar
ajarmap.stray(m, -84, 3000, angle=180)                                    # in the transit house
ajarmap.key(m, 1, -896, 880)                                              # north end of the stacks
ajarmap.key(m, 2, 320, 1100)                                              # south end of the east gallery
ajarmap.key(m, 3, 1340, 1660)                                             # the cellar
ajarmap.key(m, 4, -1600, 280)                                             # the clock room

ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, LODGER = 3004, 9, 3001, 3002, 58, 20005
CHAINGUNNER, KNIGHT, BARON, REVENANT, SOUL, CACO, MANCUBUS, ARACHNO, PAIN = 65, 69, 3003, 66, 3006, 3005, 67, 68, 71
SHOTGUN, SUPER, CHAINGUN, LAUNCHER, PLASMA, SHELLS, SHELLBOX, CLIP, AMMOBOX, ROCKETS, ROCKETBOX, CELLS = (
    2001, 82, 2002, 2003, 2004, 2008, 2049, 2007, 2048, 2010, 2046, 17)
STIM, MEDIKIT, BONUS, HELMET, ARMOR, MEGA, SPHERE, BERSERK = 2011, 2012, 2014, 2015, 2018, 2019, 2013, 2023
CANDLE, LAMP = 34, 2028
TORCH_G, TORCH_B = 45, 55
POOL, BARREL = 24, 2035
BACKPACK = 8


def things(kind, *spots, angle=0, **k):
    for x, y in spots:
        m.thing(x, y, kind, angle=angle, **k)


# the road, the passage, the forecourt, the hall, the yard: lamps and nobody
things(LAMP, (-96, -352), (280, -416), (-96, -32), (96, -32), (-96, 480), (96, 480), (-500, 416), (-1136, 416))
for kind, spots in LAMPS.items():                                         # indoors: every lamp, and its pool of light
    things(kind, *spots)
things(20024, (192, 848), angle=200)                                      # the hall's globe
things(20021, (0, 1312), angle=90)                                        # the telescope, pointing out of the slit
things(20022, (1024, 752), angle=225)                                     # the planetarium's projector
things(20023, (1024, 1088), angle=270)                                    # the orrery
things(SHOTGUN, (0, 720))                                                 # for anyone who came without one
things(SHELLS, (-40, 760), (40, 760))
things(BACKPACK, (0, 820))
things(BERSERK, (-200, 720))                                              # by the library's door: it is full of teeth
things(STIM, (200, 720), (-500, 100))
things(BONUS, (-200, -700), (-200, -560), (0, 96), (0, 160))
# the lane: the first of them, round the corner
things(ZOMBIE, (-1090, 1000), (-1130, 1100), (-1060, 1340), (-1090, 1560), angle=270)
things(IMP, (-1140, 1240), (-1060, 1500), (-1090, 1900), angle=270)
things(SERGEANT, (-1050, 1700), (-1130, 1660), angle=270)
things(LAMP, (-1030, 480), (-1030, 1000), (-1030, 1960))
things(CLIP, (-1040, 700), (-1040, 740))
things(STIM, (-1140, 1980))
things(MEDIKIT, (-1140, 1320))
# the boiler house: do not open this door
things(MANCUBUS, (-1000, -120), angle=90)
things(KNIGHT, (-1120, -150), (-890, -150), angle=90)
things(SPHERE, (-1140, 20))
things(ROCKETBOX, (-880, 20), (-920, 20))
# the shed
things(PLASMA, (-1300, 1840))
things(CELLS, (-1400, 1780), (-1400, 1820))
things(MEGA, (-1220, 1900))
# the library: readers. From the stacks they are all below you
# A demon waits just inside the hall's door
things(IMP, (-700, 640), (-400, 690), (-700, 880), (-560, 752), (-380, 810), (-330, 600), angle=0)
things(DEMON, (-600, 610), (-500, 880), (-740, 760), (-320, 740), angle=0)
things(SERGEANT, (-670, 760), (-420, 620), (-570, 880), angle=0)
things(SPECTRE, (-760, 700), (-320, 880), angle=0)
things(KNIGHT, (-720, 820), angle=0)
things(CACO, (-510, 620), angle=0, ambush=True)
things(SHELLS, (-544, 704), (-544, 800))                                    # at the tables' edges: within reach
things(MEDIKIT, (-300, 890))
# the stacks: key 1, a chaingun, a rocket launcher for the readers below, and
# a quiet reader or two
things(ZOMBIE, (-900, 700), (-850, 600), angle=0)
things(CHAINGUN, (-900, 800))
things(LAUNCHER, (-850, 760))
things(ROCKETBOX, (-850, 680))
things(AMMOBOX, (-940, 890))
things(SHELLBOX, (-830, 560))
things(STIM, (-960, 590))
# the dome: the night's observers, round the telescope
things(BARON, (-170, 1396), (170, 1396), angle=270)
things(KNIGHT, (0, 1160), angle=270)
things(REVENANT, (-120, 1520), (120, 1520), angle=270)
things(IMP, (-240, 1030), (240, 1030), (-200, 1020), (200, 1040), (-150, 1320), (150, 1320), angle=270)
things(DEMON, (-220, 1150), (220, 1150), angle=270)
things(MANCUBUS, (0, 1500), angle=270, ambush=True)
things(SHELLBOX, (-160, 1480))
things(MEDIKIT, (160, 1480), (-160, 950))
things(ROCKETS, (-40, 1410), (40, 1410))
# the gallery: key 2, cells, and those who watch from above
things(CHAINGUNNER, (-320, 1500), (320, 1500), angle=270)
things(IMP, (-320, 1120), (-100, 1630), (140, 1610), angle=270)
things(SERGEANT, (320, 1230), angle=270)
things(REVENANT, (60, 1600), angle=270)
things(PLASMA, (-200, 1640))
things(CELLS, (-220, 1620), (-280, 1560), (328, 1650))
things(ROCKETBOX, (64, 1664))
things(STIM, (-340, 1500), (350, 1400))
things(MEDIKIT, (-340, 1160))
# the night room: someone has been waiting
things(REVENANT, (NX + 160, NY + 128), angle=270)
things(KNIGHT, (NX + 224, NY + 224), angle=270)
# the roof
things(IMP, (-940, 1040), (-600, 980), (-940, 1300), (-560, 1620), angle=0)
things(SERGEANT, (-640, 1300), (-900, 1620), angle=0)
things(CHAINGUNNER, (-520, 1100), (-940, 1500), angle=0)
things(CACO, (-640, 1100), (-620, 1500), angle=0, ambush=True)
things(REVENANT, (-560, 1400), angle=0)
things(SUPER, (-768, 1310))
things(SHELLS, (-768, 1270), (-768, 1350))
things(MEDIKIT, (-960, 1660), (-960, 1180))
things(ARMOR, (-430, 960))
# the hillside
things(IMP, (-900, 1800), (-700, 1900), (-560, 2100), (-200, 2100), (500, 2060), angle=270)
things(DEMON, (-800, 2200), (-460, 2300), (200, 2200), (600, 2300), angle=270)
things(SPECTRE, (-900, 2320), (700, 2100), angle=270)
things(KNIGHT, (300, 2240), angle=270)
things(SOUL, (-600, 2000), (100, 2100), (560, 2200), angle=270)
things(SERGEANT, (-760, 2060), (520, 2330), angle=270)
things(CHAINGUNNER, (740, 2240), angle=180)
things(CACO, (0, 2140), angle=270, ambush=True)
things(LAMP, (60, 2250), (-560, 1730))
things(SHELLS, (-760, 1760), (-500, 2060))
things(SHELLBOX, (-940, 1740))
things(STIM, (700, 2360), (-960, 2040))
things(MEDIKIT, (-900, 2380), (300, 2380))
things(ROCKETS, (-640, 2224))
# the ravine and its cave
things(SPECTRE, (-400, 2500), (0, 2520), (656, 2532), angle=180)     # (the third at (700, 2500) until 2026-12-18: on the east path's edge)
things(DEMON, (-600, 2540), (400, 2460), angle=180)
things(IMP, (-900, 2520), (160, 2496), angle=0)                             # (the second at (100, 2560) until 2026-12-16: a post of the bridge's wreck stands there now)
things(MEDIKIT, (712, 2536))                                                # (at (760, 2560) until 2026-12-18: a boulder lies there now)
things(SHELLBOX, (-960, 2560))
things(SPHERE, (-720, 2760))
things(CELLS, (-700, 2640), (-740, 2640))
things(SPECTRE, (-800, 2740), angle=270, ambush=True)                       # (hears nothing: the cave's sector is open to the sky now)
things(CANDLE, (-872, 2632), (-696, 2632))
# the knoll: the house's garden
things(REVENANT, (-100, 2700), (300, 2760), angle=270)
things(IMP, (-300, 2660), (60, 2860), (360, 2640), angle=270)
things(KNIGHT, (-150, 2840), angle=270)
things(CHAINGUNNER, (380, 2800), angle=270)
things(LAMP, *KNOLL_LAMPS)
things(MEDIKIT, (-440, 2900), (0, 2620))
things(SHELLBOX, (-440, 2860))
things(ROCKETBOX, (380, 2900))
# the transit house: the astronomer, working late, and deaf to the garden
things(BARON, (-160, 3120), angle=270, ambush=True)
things(KNIGHT, (-380, 3040), angle=270, ambush=True)
things(MEDIKIT, (-200, 3250))
things(CELLS, (-340, 3250))
# the west wing: the workshop, the instruments, the clocks
things(ZOMBIE, (-1300, 700), (-1560, 700), (-1300, 1100), angle=0)
things(IMP, (-1560, 960), (-1240, 860), (-1560, 1100), (-1260, 1350), (-1560, 560), (-1240, 300), angle=0)
things(SERGEANT, (-1440, 900), (-1400, 1340), (-1300, 560), angle=0)
things(DEMON, (-1440, 700), (-1400, 1100), (-1500, 420), angle=0)
things(CHAINGUNNER, (-1600, 1380), (-1240, 580), angle=0)
things(REVENANT, (-1500, 300), angle=0)
things(PAIN, (-1400, 1220), angle=0)
things(SHELLS, (-1220, 680), (-1600, 1000))
things(MEDIKIT, (-1210, 1064), (-1600, 600))
things(STIM, (-1600, 680), (-1220, 1300))
things(AMMOBOX, (-1220, 270))
# the lens store and the armoury
things(CANDLE, (-1608, 1464), (-1448, 1464))
things(HELMET, (-1460, 1620))
things(LAUNCHER, (-1296, 1560))
things(ROCKETBOX, (-1380, 1620), (-1210, 1620))
things(MEGA, (-1380, 1470))
things(AMMOBOX, (-1210, 1470))
# the east wing: the lecture room, the planetarium, the orrery
things(ZOMBIE, (400, 580), (720, 580), (400, 800), angle=180)
things(IMP, (560, 580), (720, 800), (910, 650), (1130, 650), (910, 860), (1180, 1040), (860, 1320), angle=180)
things(SERGEANT, (560, 690), (1130, 860), (1180, 1320), angle=180)
things(DEMON, (720, 690), (1020, 900), (1100, 1310), angle=180)
things(SPECTRE, (900, 760), (1150, 760), angle=180)
things(CHAINGUNNER, (1200, 690), (880, 1070), angle=180)
things(ARACHNO, (1024, 620), angle=270)
things(CACO, (1024, 1220), angle=270, ambush=True)
things(REVENANT, (1210, 1250), angle=180)
things(SHELLBOX, (760, 552))
things(AMMOBOX, (400, 552))
things(MEDIKIT, (1224, 1016), (360, 824), (1224, 1180))
things(STIM, (824, 1352), (1224, 760))
things(ROCKETS, (1024, 1340), (1064, 1340))
# the cellar and its alcove
things(SPECTRE, (890, 1730), (1000, 1900), (1340, 1880), angle=90)
things(DEMON, (1000, 1790), (1100, 1670), (1340, 1700), angle=90)
things(IMP, (880, 1890), (1216, 1800), (1200, 1680), angle=90)
things(SOUL, (1100, 1940), (1250, 1940), angle=90)
things(LODGER, (1024, 1700), args=(300,))
things(TORCH_G, (824, 1656), (1352, 1944))
things(MEDIKIT, (830, 1790))
things(ARMOR, (1500, 1824))
things(SHELLBOX, (1500, 1780))
things(CELLS, (1500, 1868))
things(CANDLE, (1416, 1784), (1416, 1864))

# --- ambushes: what taking a key brings (ajarmap.ambush) ----------------------
# key 3, in the cellar: out of the dark
ajarmap.ambush(m, 3, SPECTRE, (1000, 1700), (880, 1770), angle=0)
ajarmap.ambush(m, 3, DEMON, (1060, 1930), angle=0)
# key 4, in the clock room: the clocks strike, one after another, and each
# brings somebody worse (Vadim, 2026-11-17: no two ambushes alike)
ajarmap.ambush(m, 4, IMP, (-1300, 300), angle=180)
ajarmap.ambush(m, 4, SERGEANT, (-1340, 590), angle=180, after=2)
ajarmap.ambush(m, 4, CHAINGUNNER, (-1500, 560), angle=180, after=4)
ajarmap.ambush(m, 4, REVENANT, (-1250, 430), angle=180, after=6)

# The same level as a graph, for tools/solve.py. Keep in step with the above.
# "grounds" is the gate passage, the forecourt, the hall, the library, the
# dome, the yard, the lane, and also the boiler house and the shed, which
# open from inside. "gallery" is the dome's gallery and the roof; "hillside"
# is the ravine and its cave too; "east" the east wing and the cellar; "west"
# the west wing. a is the gate's bolt, b the night room's. The lens store,
# the armoury and PINK are left out: PINK never leaves, and nothing else
# needs it.
PUZZLE = dict(
    start="road", goal="exit", names=ajarmap.NAMES, complete=True, home_frame=ajarmap.HOME,
    walk=[("road", "grounds", "a"), ("grounds", "road", "a"),
          ("stacks", "grounds"), ("gallery", "grounds"), ("gallery", "hillside"),
          ("hillside", "gallery", "", "squeeze"),                               # the steps and the gatepost
          ("gallery", "night", "b"), ("night", "gallery", "b"),
          ("grounds", "hillside", "", "squeeze"), ("hillside", "grounds", "", "squeeze"),   # the stile
          ("knoll", "hillside"),
          ("knoll", "house", "34"), ("house", "knoll", "34"),
          ("grounds", "west", "1"), ("west", "grounds", "1"),
          ("grounds", "east", "2"), ("east", "grounds", "2")],
    keys={"1": "stacks", "2": "gallery", "3": "east", "4": "west", "a": "grounds", "b": "night"},
    auto="ab",
    frames={101: "road", 102: "grounds", 103: "grounds", 105: "grounds", 104: "hillside",
            ajarmap.HOME: "night"},
    doors={
        RED: dict(home="grounds", lean="road"),
        GREEN: dict(home="stacks", lean="grounds"),
        YELLOW: dict(home="gallery", lean="west"),
        VIOLET: dict(home="knoll", lean="hillside"),
        BLUE: dict(home="night", lean="house"),
    },
    pool=["grounds", "hillside"],          # the boiler house; the cave
)

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
