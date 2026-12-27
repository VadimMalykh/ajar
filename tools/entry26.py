"""MAP26's start: Doom II's first hall with the lying frame in its floor, and the passage from it into Underhalls (PLAN.md,
"MAP26: the start in Entryway's hall, the lying frame"). tools/map_anydoor.py's level() calls build() last of all; in
build/ajar-classic.pk3 only, as the whole level: id's geometry and pictures from the player's own doom2.wad.

The hall: Entryway (MAP01), piece 7, moved by E_D: the hall with its chevron stair and the start ledge (sectors 0, 2..7)
and the green corridor (52) to its far end, line 302. Everything else of the map walled as classic.Piece.trim walls it
(line 1 behind the start and passage 9 beside the ledge among it); of id's things the start and the monsters: he stands
on the ledge (56) at id's place, facing north, and drops 48 into the hall; no way back up to the ledge.

The lying frame is MAP26's SECRET (his word of 2026-12-22; PLAN.md, "MAP26: the turned hall on another wall"). The hole FF
in the hall's floor between the east pillar and the stair, its foot to the EAST wall (line 12, a wall with no opening in
it); T, the hall turned so that this wall is its floor (it runs 5 to 1 off the north: T's floor rises 1 in 6 toward U's
north), with the standing frame in its wall and the copy of the hall behind that frame; the pit under the hole, moved by
DPIT (tools/onside_slope.py, lying_frame with yaw 90: T's x is the level's -y + T_DX). T, the pit, their control sectors
and the floor portal's anchors lie on empty map far west and south of everything, off the automap.
The green corridor is open in the copies too (line 302 is not seen from the hall, nor from its copies: there it is the
wall). Line 21, the hall's mouth of it, stands in T's side wall, 160 and more over T's floor: out of anyone's reach.

The hatch over the hole (AjarSideHatch, src/zscript/onside.zs): a steel rim RIM_W wide flush in the floor, in it the leaf,
a solid 3D floor in the hall's own flat laid out of step, a ring pull at its west end (the picture HATCH_PIC). USE at its
edge from outside (the rim's and the hole's lines) folds it open for good: the 3D floor goes, the leaf lies folded double
beside the hole on the pillar's side (LEAF, a sector raised by LEAF_H). T and the pit are built with it lying there: T is
only ever entered with the hatch open.

The niche, 65 by 64 high in the same east wall at its north end, 28 deep, a megasphere in it: its sill is 80 and more over
every step. Its twin lies in T in the niche's tray, beside his way from the frame (src/zscript/onside.zs, PlaceShelf kind 3).

The monsters: id's own of the hall and the corridor, at id's places by id's skills. In T each is seen at its turned place
as a picture that follows it, as in MAP22's lobby (src/zscript/onsidelobby.zs, AjarSideLobby: LOBBY_T here).

The passage: from line 302 (its floor 56, its ceiling 128) north, east down seven steps of 8, and south round frame
101's recess into Underhalls' room 7 by an opening 64 wide in its west wall (line 6). The green corridor's own look to
the foot of the stair, room 7's from there. No monster crosses line 302 nor the opening (blockmonsters): the copies of
the hall show none.
"""
import math

import classic
import onside_slope
from classic import Piece
from udmf import Map

E_N = 7                             # the piece's number: its tags 70000 on
E_D = (640, -64)                    # Entryway's coordinates to the level's
KEEP = (0, 2, 3, 4, 5, 6, 7, 52)
HALL, FLOOR = 0, 8                  # the hall's floor sector: the lying frame lies in it
START = 0                           # id's thing 0, (-96, 784) facing north
# (Entryway's own coordinates)
EAST = 12                           # the hall's east wall, (192, 1280) to (256, 960): T's floor
FF = (52, 1072, 205.6, 1136)        # the hole: its foot (east) 15.2 to 28 from the wall, 48 north of the pillar, clear of
                                    # the stair (line 35: x 52 at y 1153)
RIM_W = 4                           # the hatch's steel rim round it (as tools/sidetrace.py's)
LEAF, LEAF_H = (52, 1034, 205.6, 1066), 4       # the leaf folded open, on the floor between the hole and the pillar
LEAF_TOP = "FLAT23"                 # ... its underside
X0 = 256                            # T's z 0 (the wall's foot at its south end)
U_BOX = (-384, 704, 256, 1280)
NICHE = ((206, 1210), (193, 1275), (221, 1275), (234, 1210))        # its opening in line 12 the first two
NICHE_Z = (136, 200)
SHELF = (203, 1262)                 # the megasphere: 7 into the niche (seen from the start past the pillar)
MEGA, MEGA_UP = 25, 19.5            # MEGAA0, 25 wide and high, its middle this over its foot (it hovers): in T it lies in the tray
END = 302                           # the green corridor's far end, x 320..384 at y 1664
K = 1.2
TURN_T = 20900                      # AjarSideTurn (src/zscript/onside.zs)
LOBBY_T = 20904                     # AjarSideLobby (src/zscript/onsidelobby.zs)
HATCH_T = 20905                     # AjarSideHatch (src/zscript/onside.zs)
COMPANY = (-384, 704, 512, 1664)    # whose monsters and dropped things are seen in T: the hall and the green corridor
CORRIDOR = 52
# (the level's)
CUT_Y, CUT_LINES = 1504, ((296, 32), (127, 96))     # frame 101's line; the corridor's two end walls, how far along each
T_DX, T_OY = -192, 1024             # T: x is U's -y + T_DX, U's z 0 at this y
DPIT = (-5120, 0)                   # the pit: under the hole moved by this
CONTROL, TAGS = (-4096, -4600), 7000        # the 3D floors' control sectors, 96 apart eastward
ANCHOR, PORTAL_TAG = (-8192, -4600), 7900   # the floor portal's anchor (its reference at ANCHOR + DPIT)
PICS = "AJSF"                       # the baked pictures' names
HATCH_PIC = "AJSFHTCH"
HATCH_AT = (-4096, -4400)           # the hatch's control sector
HATCH_TAG, LEAF_TAG, HATCH_CTAG, HATCH_TID = 7910, 7911, 7912, 7913
# the passage: the level's coordinates
WEST7, OPENING = 6, (1576, 1640)    # Underhalls' room 7's west wall (x 1456, y 1512..1640) and the opening in it
STEPS_X, TREAD = 1088, 32           # the first step down's edge, the treads (id's in the hall: 32)
LAST = 1280                         # the foot of the stair: from here on room 7's look, 72 high


class Chunk:
    """A copy as a piece of the level (map_sidee.Chunk): off the automap, its walls lit evenly, the hall's music."""

    def __init__(self, info, name):
        self.verts, self.lines, self.sides, self.sectors = info["records"]
        self.things, self.seams = [], []
        self.name, self.dx, self.dy, self.number = name, 0, 0, 0
        self.keep, self.exits, self.untranslated, self.notes = set(), [], {}, []
        self._box = info["box"]
        for ld in self.lines:
            ld["dontdraw"] = True
        for sd in self.sides:
            sd["nofakecontrast"] = True
        for s in self.sectors:
            s.update(hidden=True, user_music=classic.MUSIC["MAP01"], user_piece=E_N)

    def bounds(self):
        return self._box

    def sector_at(self, p):
        return None                 # (the level's own checks look at the places on foot)


def lv(x, y, d=E_D):
    """Entryway's coordinates to the level's; `d`: where another level has the hall (MAP25: hall25)."""
    return (x + d[0], y + d[1])


def lvbox(b, d=E_D):
    return lv(b[0], b[1], d) + lv(b[2], b[3], d)


def east(y):
    """The east wall's x at y (Entryway's)."""
    return 192 + (1280 - y) / 5


def niche(m, d=E_D, raw=None):
    """The niche's sector, its west edge the seam's. Its walls the metal of id's jambs at the corridor's mouth (lines 355,
    358), lit as the stair's top is."""
    return m.sector([lv(*q, d) for q in NICHE], floor=NICHE_Z[0], ceil=NICHE_Z[1],
                    light=208, wall="SUPPORT2", ftex="FLOOR0_1", ctex="FLOOR4_1",
                    raw=raw or dict(user_music=classic.MUSIC["MAP01"], user_piece=E_N))


def niche_wall(p):
    """The niche's opening cut in line 12 of the piece p, wherever p lies: a seam to niche()'s sector."""
    d = (p.dx, p.dy)
    b, a = lv(*NICHE[0], d), lv(*NICHE[1], d)           # line 12 runs north to south: its cuts, on whole numbers
    v = p.verts[p.lines[EAST]["v1"]]
    k = p.split(EAST, *(math.hypot(q[0] - v[0], q[1] - v[1]) for q in (a, b)))[1]
    for i in (k, k + 1):                                # (UDMF's own offset is a whole number)
        sd = p.sides[p.lines[i]["sidefront"]]
        sd["offsetx"] = round(sd["offsetx"])
    for w, q in ((p.lines[k]["v1"], a), (p.lines[k]["v2"], b)):
        assert math.hypot(p.verts[w][0] - q[0], p.verts[w][1] - q[1]) < 1e-6, (p.verts[w], q)
        p.verts[w] = (float(q[0]), float(q[1]))
    p.seam(k, a, b)


def hall(wadf, xl):
    p = Piece(wadf, xl, "MAP01", E_N, *E_D, start=True)
    p.trim(sectors=KEEP)
    assert p.things[START]["type"] == 1 and (p.things[START]["x"], p.things[START]["y"]) == lv(-96, 784), p.things[START]
    for i, t in enumerate(p.things):
        if t is not None and i != START and t["type"] not in classic.MONSTER_TYPES:
            p.remove_thing(i)
    niche_wall(p)
    return p


def frame(p, floor, tag=0, shut=False):
    """The hatch's rim, the hole in it (its floor at `floor`) and the leaf folded open beside it, into the hall p. `shut`:
    as the level has it at the load: the leaf's place flat floor, the hole tagged for the hatch's 3D floor, the lines at
    its edge used by hand."""
    n = len(p.lines)
    x1, y1, x2, y2 = FF
    ring = onside_slope.cut_hole(p, HALL, (x1 - RIM_W, y1 - RIM_W, x2 + RIM_W, y2 + RIM_W), FLOOR)
    hole = onside_slope.cut_hole(p, ring, FF, floor, tag)
    edges = p.lines[n:]
    leaf = onside_slope.cut_hole(p, HALL, LEAF, FLOOR if shut else FLOOR + LEAF_H, LEAF_TAG if shut else 0)
    p.sectors[leaf]["texturefloor"] = p.sectors[HALL]["texturefloor"] if shut else LEAF_TOP
    if shut:
        p.sectors[hole]["moreids"] = str(HATCH_TAG)
        for l in edges:
            l.update(special=130, arg0=HATCH_TID, playeruse=True, repeatspecial=True)
        for l in p.lines[n:]:
            l["dontdraw"] = True                        # (a secret: not on the automap)


def hatch_pic(pics):
    """The leaf from above, 154 by 64: the hall's flat out of step with the floor round it, the fold along its middle, a
    ring pull let into its west end on the half that is lifted (north of the fold: it folds onto the south half)."""
    w, h = 154, 64
    fw, fh, px = pics.get("FLOOR0_1")
    out = [px[((j + 29) % fh) * fw + (i + 37) % fw] for j in range(h) for i in range(w)]

    def tone(i, j, f):
        c = out[j * w + i]
        out[j * w + i] = tuple(min(255, int(v * f)) for v in c[:3]) + (255,)
    for i in range(w):
        tone(i, 31, 0.55)
        tone(i, 32, 1.25)
    cx, cy = 15.5, 15.5
    for j in range(5, 27):
        for i in range(5, 27):
            d = math.hypot(i - cx, j - cy)
            if d < 9.5:
                tone(i, j, 0.5)
            if 5.2 <= d < 7.8:                          # the ring, lit from the north-west
                s = 0.75 + 0.45 * ((cx - i) + (cy - j)) / (d * 1.4142)
                out[j * w + i] = tuple(int(v * s) for v in (168, 172, 182)) + (255,)
    for j in range(8, 11):                              # its hinge
        for i in range(13, 19):
            out[j * w + i] = (96, 100, 110, 255) if j < 10 else (52, 54, 60, 255)
    return w, h, out


def hatch(m):
    """The hatch's control sector (a solid 3D floor in the hole, its top the leaf flush with the hall's floor) and its thing."""
    x, y = HATCH_AT
    wx, _, _, wy = lvbox(FF)
    m.sector([(x, y), (x, y + 64), (x + 64, y + 64), (x + 64, y)], floor=FLOOR - LEAF_H, ceil=FLOOR, light=128, wall="FLAT1",
             ftex=LEAF_TOP, ctex=HATCH_PIC, raw=dict(id=HATCH_CTAG, xpanningceiling=float(-wx % 154), ypanningceiling=float(wy % 64)))
    m.line((x, y), (x, y + 64), special=160, args=(HATCH_TAG, 1, 1, 255, 0))
    b = lvbox(FF)
    m.thing((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, HATCH_T, id=HATCH_TID, user_x1=float(b[0]), user_y1=float(b[1]),
            user_x2=float(b[2]), user_y2=float(b[3]), user_ctag=HATCH_CTAG, user_leaftag=LEAF_TAG, user_leafh=LEAF_H, d_place="A")
    hatch_job()


def hatch_job():
    """The leaf's picture asked for, once (MAP25 and MAP26 both show it: one classic package)."""
    if not any(j[0] == HATCH_PIC for j in onside_slope.JOBS):
        onside_slope.JOBS.append((HATCH_PIC, "made", hatch_pic))


# MAP25 AFTER shows this hall at this same time, before him who starts here (PLAN.md, "MAP25: Entryway's hall AFTER with
# MAP26's hatch and niche"): the hatch shut and the niche with its megasphere, to be seen only. The leaf is there a flat
# piece of the floor: no hole, no 3D floor, no special, no secret. tools/classic.py calls hall25() while the piece is made
# and niche25() when MAP25's own map is there.
MEGA_SEEN = 20907                   # AjarSideShelfMegaSeen (src/zscript/onside.zs): the megasphere's look, no pick-up


def hall25(p):
    """The shut hatch in its rim, flat in the hall's floor, and the niche's opening, into the piece p (Entryway AFTER)."""
    d = (p.dx, p.dy)
    x1, y1, x2, y2 = FF
    n = len(p.lines)
    ring = onside_slope.cut_hole(p, HALL, (x1 - RIM_W, y1 - RIM_W, x2 + RIM_W, y2 + RIM_W), FLOOR)
    leaf = onside_slope.cut_hole(p, ring, FF, FLOOR)
    wx, _, _, wy = lvbox(FF, d)
    p.sectors[leaf].update(texturefloor=HATCH_PIC, xpanningfloor=float(-wx % 154), ypanningfloor=float(wy % 64))
    for l in p.lines[n:]:
        l["dontdraw"] = True                            # (MAP26's secret: not on the automap here either)
    hatch_job()
    niche_wall(p)


def niche25(p, m):
    """The niche into MAP25's own map m, last of all: in the hall's own air and music, whatever the look gave the piece p
    (look25_after.piece_sky). Its walls evenly lit, as MAP26's."""
    d = (p.dx, p.dy)
    k = niche(m, d, {a: v for a, v in p.sectors[HALL].items() if a.startswith(("color_", "user_"))})
    m.thing(*lv(*SHELF, d), MEGA_SEEN)
    hook = m.line_hook

    def lit(ld, sides, a, b, si, other, given):
        if hook:
            hook(ld, sides, a, b, si, other, given)
        for key, sec in (("sidefront", si), ("sideback", other)):
            if key in ld and sec == k:
                sides[ld[key]]["nofakecontrast"] = True
    m.line_hook = lit


def source(wadf, xl, hole):
    """The place the copies are made of: the hall, the green corridor, the niche; the hole cut to `hole` (None: none)."""
    p = hall(wadf, xl)
    if hole is not None:
        frame(p, hole)
    m = Map()
    niche(m)
    return classic.records([p], m)[:4]


def passage(m):
    """From line 302 to the opening in room 7's west wall: 64 wide or more all along (at its narrowest, between the
    corner before frame 101's recess and the opening's north jamb, 65)."""
    x1, y1 = lv(320, 1664)
    x2 = x1 + 64
    green = dict(wall="TEKGREN2", side="STEP2", ftex="FLOOR3_3", ctex="GRNLITE1",
                 raw=dict(user_music=classic.MUSIC["MAP01"], user_piece=E_N))
    stone = dict(wall="STONE4", ftex="FLAT5_5", ctex="FLAT5_4", light=144,
                 raw=dict(user_music=classic.MUSIC["MAP01"], user_piece=E_N, xpanningfloor=16.0, ypanningfloor=48.0,
                          xpanningceiling=16.0, ypanningceiling=48.0))      # (room 7's flats lie so)
    ya, yb = 1632, 1696
    m.sector([(x1, y1), (x1, yb), (x2, yb), (x2, ya), (x2, y1)], floor=56, ceil=128, light=224, **green)
    m.sector([(x2, ya), (x2, yb), (STEPS_X, yb), (STEPS_X, ya)], floor=56, ceil=128, light=224, **green)
    n = (LAST - STEPS_X) // TREAD
    assert STEPS_X + n * TREAD == LAST and 56 - 8 * (n + 1) == 0
    for k in range(n):
        a = STEPS_X + TREAD * k
        m.sector([(a, ya), (a, yb), (a + TREAD, yb), (a + TREAD, ya)], floor=48 - 8 * k, ceil=128, light=216 - 11 * k, **green)
    m.line((LAST, ya), (LAST, yb), upper="STONE4")
    w = 1456
    m.sector([(LAST, ya), (LAST, yb), (1392, yb), (w, yb), (w, OPENING[1]), (w, OPENING[0]), (1414, OPENING[0]), (1414, 1590),
              (1392, 1590), (1392, ya)], floor=0, ceil=72, **stone)
    return (x2, ya), (x2, yb)


def cut_corridor(p):
    """The green corridor cut in two along frame 101's line (CUT_Y; no difference to be seen): with his renderer a sector
    that reaches from behind a frame to before it can be drawn into the view out of that frame (tools/portalcheck.py)."""
    y0 = CUT_Y
    ends = []
    for i, a in CUT_LINES:
        l = p.lines[i]
        v = p.verts[l["v1"]]
        w = p.verts[l["v2"]]
        assert v[0] == w[0] and min(v[1], w[1]) < y0 < max(v[1], w[1]) and abs(y0 - v[1]) == a, (i, v, w)
        p.split(i, a)
        ends.append((v[0], y0))
    n = len(p.sectors)
    p.sectors.append(dict(p.sectors[CORRIDOR]))
    p.sectors[n].pop("id", None)
    for l in p.lines:
        for k in ("sidefront", "sideback"):
            if l is not None and k in l and p.sides[l[k]]["sector"] == CORRIDOR:
                if (p.verts[l["v1"]][1] + p.verts[l["v2"]][1]) / 2 > y0:
                    assert min(p.verts[l["v1"]][1], p.verts[l["v2"]][1]) >= y0
                    p.sides[l[k]]["sector"] = n
    a, b = sorted(ends)                         # west to east: its right, the front, is the south
    p.sides += [dict(sector=CORRIDOR), dict(sector=n)]
    p.lines.append(dict(v1=p.vertex(a), v2=p.vertex(b), sidefront=len(p.sides) - 2, sideback=len(p.sides) - 1, twosided=True,
                        dontdraw=True))
    p.notes.append(f"sector {CORRIDOR} cut in two along y {y0}")


def segments(p):
    return [(p.verts[l["v1"]], p.verts[l["v2"]]) for l in p.lines if l is not None]


def _near(a, b, c, d):
    """The distance between the segments a-b and c-d (0 when they cross)."""
    import math

    def pt(p, q, r):
        dx, dy = r[0] - q[0], r[1] - q[1]
        t = max(0, min(1, ((p[0] - q[0]) * dx + (p[1] - q[1]) * dy) / (dx * dx + dy * dy)))
        return math.hypot(p[0] - q[0] - t * dx, p[1] - q[1] - t * dy)

    def cr(o, u, v):
        return (u[0] - o[0]) * (v[1] - o[1]) - (u[1] - o[1]) * (v[0] - o[0])
    if (cr(a, b, c) > 0) != (cr(a, b, d) > 0) and (cr(c, d, a) > 0) != (cr(c, d, b) > 0):
        return 0.0
    return min(pt(a, c, d), pt(b, c, d), pt(c, a, b), pt(d, a, b))


def apart(what, segs, others, gap, but=frozenset()):
    """Every line of `segs` at least `gap` from every one of `others` (void between), but for those that touch at the
    points `but` (a seam's two ends)."""
    for a, b in segs:
        for c, d in others:
            if min(a[0], b[0]) - gap > max(c[0], d[0]) or min(c[0], d[0]) - gap > max(a[0], b[0]) \
                    or min(a[1], b[1]) - gap > max(c[1], d[1]) or min(c[1], d[1]) - gap > max(a[1], b[1]):
                continue
            if {tuple(a), tuple(b), tuple(c), tuple(d)} & but:
                continue
            assert _near(a, b, c, d) >= gap - 1e-6, f"MAP26's start, {what}: {a}-{b} within {gap} of {c}-{d}"


def open_west(under):
    """The opening in Underhalls' room 7's west wall (line 6), for the passage; no monster of Underhalls crosses it."""
    a = under.verts[under.lines[WEST7]["v1"]]
    assert a == (1456, 1512), a
    k = under.split(WEST7, OPENING[0] - a[1])[1]
    under.seam(k, (1456, OPENING[0]), (1456, OPENING[1]))
    under.lines[k]["blockmonsters"] = True
    return k


def build(wadf, xl, m, pieces):
    """The hall and its two copies as pieces (to go after `pieces`), the niche, the passage, the portal's anchors and the
    AjarSideTurn into the own map m; the opening into Underhalls (of `pieces`) cut."""
    before = [s for p in pieces for s in segments(p)] + [(a, b) for poly in m.polys for a, b in zip(poly, poly[1:] + poly[:1])]
    under = next(p for p in pieces if p.name == "MAP02")
    ff = lvbox(FF)
    with onside_slope.names(PICS):
        fr = onside_slope.lying_frame(lambda hole: source(wadf, xl, hole), ff=ff, floor=FLOOR, y0=X0 + E_D[0], dx=T_DX,
                                      oy=T_OY, k=K, dpit=DPIT, control=CONTROL, tags=TAGS, name="MAP26's hall",
                                      yaw=90)
    T, pit = fr["T"], fr["pit"]
    assert TAGS + T["controls"] < PORTAL_TAG, T["controls"]
    # the real hall
    p = hall(wadf, xl)
    frame(p, fr["ffloor"], PORTAL_TAG, shut=True)
    cut_corridor(p)
    l = p.lines[END]
    ends302 = {tuple(p.verts[l["v1"]]), tuple(p.verts[l["v2"]])}
    p.seam(END, p.verts[l["v1"]], p.verts[l["v2"]])
    l["blockmonsters"] = True
    for sd in p.sides:                          # lit evenly, as its copies are (their pictures carry the room's light only)
        if sd is not None:
            sd["nofakecontrast"] = True
    first = len(m.polys)
    niche(m)
    n_even = len(m.polys)
    passage(m)
    open_west(under)
    onside_slope.anchors(m, ANCHOR, DPIT, PORTAL_TAG)
    hatch(m)
    for s in m.sectors[-3:]:
        s["raw"] = dict(s["raw"], hidden=True)
    for poly in m.polys[-3:]:
        for a, b in zip(poly, poly[1:] + poly[:1]):
            m.line(a, b, dontdraw=True)
    hook = m.line_hook
    even = set(range(first, n_even))

    def lit(ld, sides, a, b, si, other, given):
        if hook:
            hook(ld, sides, a, b, si, other, given)
        for k in ("sidefront", "sideback"):
            if k in ld and sides[ld[k]]["sector"] in even:
                sides[ld[k]]["nofakecontrast"] = True
    m.line_hook = lit
    # the turn: its numbers in the level's coordinates, the shelf's and the frame's in the local frame ((x, y) -> (-y, x))
    ub = lvbox(U_BOX)
    sx, sy = lv(*SHELF)
    depth = (NICHE[3][0] - NICHE[0][0]) / K
    foot = (X0 - east(SHELF[1])) / K                    # T's floor beside the tray's middle
    box = T["box"]
    y0 = X0 + E_D[0]
    m.thing(-sy + T_DX, T_OY + 300, TURN_T, user_oy=T_OY, user_dx=T_DX, user_k=K, user_y0=y0, user_ux1=ub[0],
            user_uy1=ub[1], user_ux2=ub[2], user_uy2=ub[3], user_tx1=float(-ub[3] + T_DX), user_tx2=float(-ub[1] + T_DX),
            user_ty2=float(box[3]), user_nowaya=1, user_shelfx=float(-sy), user_shelfy=float(sx),
            user_shelfz=float(NICHE_Z[0]), user_shelfkind=3, user_shelftx=float(-sy + T_DX),
            user_shelfty=float(T_OY + K * (NICHE_Z[0] + MEGA_UP)),
            user_shelftz=float(max((X0 - SHELF[0]) / K, foot - depth + MEGA / 2)), user_shelffz=float(foot), d_place="A",
            **fr["user"])
    # who and what is seen in T as it is in U
    cb = lvbox(COMPANY)
    m.thing(-sy + T_DX + 64, T_OY + 300, LOBBY_T, user_ux1=float(cb[0]), user_uy1=float(cb[1]), user_ux2=float(cb[2]),
            user_uy2=float(cb[3]), user_dx=float(T_DX), user_oy=float(T_OY), user_y0=float(y0), user_k=float(K), user_yaw=90,
            user_piece=E_N, user_tx1=float(box[0]), user_ty1=float(box[1]), user_tx2=float(box[2]), user_ty2=float(box[3]), d_place="A")
    # --- everything apart ---------------------------------------------------------------------------------------------
    edges = [[(a, b) for a, b in zip(q, q[1:] + q[:1])] for q in m.polys]
    own_niche = [e for q in edges[first:n_even] for e in q]
    own_passage = [e for q in edges[n_even:-3] for e in q]
    west = {(1456, y) for y in (1512,) + OPENING}
    hall_segs = segments(p)
    apart("the hall and the rest of the level", hall_segs + own_niche, before, 16)
    apart("the passage and the rest of the level", own_passage, before, 6, but=west)
    apart("the passage and the hall", own_passage, hall_segs, 16, but=ends302)
    apart("the niche and the hall", own_niche, hall_segs, 16, but={lv(*NICHE[0]), lv(*NICHE[1]), lv(192, 1280)})
    for q in pieces:
        for poly in [[e[0] for e in hall_segs]] + m.polys[first:-3]:
            c = (sum(v[0] for v in poly) / len(poly), sum(v[1] for v in poly) / len(poly))
            assert q.sector_at(c) is None, f"MAP26's start: {c} lies in {q.name}"
    # the copies, their controls and the anchors: boxes apart from each other and from every place on foot
    c = T["controls"]
    boxes = dict(T=T["box"], pit=pit["box"], controls=(CONTROL[0], CONTROL[1], CONTROL[0] + 96 * c, CONTROL[1] + 64),
                 hatch=HATCH_AT + (HATCH_AT[0] + 64, HATCH_AT[1] + 64), anchor=ANCHOR + (ANCHOR[0] + 64, ANCHOR[1] + 64),
                 reference=(ANCHOR[0] + DPIT[0], ANCHOR[1] + DPIT[1], ANCHOR[0] + DPIT[0] + 64, ANCHOR[1] + DPIT[1] + 64))
    allv = [v for s in before + hall_segs + own_passage for v in s]
    boxes["level"] = (min(v[0] for v in allv), min(v[1] for v in allv), max(v[0] for v in allv), max(v[1] for v in allv))
    names = list(boxes)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            r, s = boxes[a], boxes[b]
            assert r[2] + 64 <= s[0] or s[2] + 64 <= r[0] or r[3] + 64 <= s[1] or s[3] + 64 <= r[1], (a, r, b, s)
    tags = {s.get("id") for q in pieces + [p] for s in q.sectors if s is not None} | {s["id"] for s in m.sectors}
    assert not tags & set(range(TAGS, PORTAL_TAG)), "MAP26's start: a tag of the copies in use"
    m.start_line = (f"    MAP26's start: Entryway's hall at {E_D}, the hole {tuple(ff)}; T {tuple(T['box'])}: {T['cells']} cells, "
                    f"{T['planes']} planes, {T['controls']} control sectors, {T['sides']} sides' pictures; the pit "
                    f"{tuple(pit['box'])}: {pit['sectors']} sectors, {pit['planes']} planes, {pit['sides']} sides' pictures")
    return [p, Chunk(T, "Entryway's hall turned"), Chunk(pit, "Entryway's hall under the frame")]
