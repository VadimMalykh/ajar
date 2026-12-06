"""MAP27's eve: every room's own things (PLAN.md, "MAP27: the eve's own things, the board (built 2026-12-06)").

The eve is Refueling Base (Doom II MAP10) sewn in as the Institute in its look 3 (look27.py); this gives its rooms what
an Institute keeps in them, by groups of id's sectors (G1 to G13) and seven memorable things (M1 to M7), each a row of
the board that Vadim takes or refuses. Only dressing: no way, floor, door or lift moves, and nothing stands where a
test walks, where a door leans or within 96 of a hinge doorway, a lift, the ten-year frame or the found door's bay
(check(), run by every build that places anything).

Each row is a function of its own, keyed by id's sector and line numbers of MAP10 (so that a map of 11 to 20 can take
one over later): ROWS. Things are of three kinds (src/zscript/eve27.zs):
  wall   on a wall or flat against it, a wall sprite 1 out of the wall's face (AjarEve27Wall): not solid
  free   a thing standing free, a sprite (AjarEve27): not solid (only what is too low or thin to be in the way)
  solid  a piece of furniture that stands in the way (AjarEve27Solid), its square of side 2 r: against a wall or a
         named set piece in a wide room
Pictures are gfx_eve27.ART's (the Institute's own, maps 11 to 19, reused; drawn new where none fits).

The switch: AJAR_THINGS27 = 0 nothing (the level as it was, file for file), 1 every row, a list of rows ("G1,G4,M2")
those, unset: TABLE (as chosen).

The store (G6's room, HAND's "archive" place) has three ideas (PLAN.md, "MAP27: the store, two other ideas, the board
(built 2026-12-06)"): AJAR_STORE27 = 0 as it was (the archive's stacks SK on the bays' three walls, look27's BOOKS
rule, and G6's things: file for file main's), 1 the fitters' shop, 2 the reading carrels; unset: STORE. It governs the
bays' walls (store_walls(), after look27.apply, whatever AJAR_THINGS27 says: a bay's back wall one whole picture of the
idea, gfx_eve27.STORE_BACKS, its side walls the room's own AR) and G6's things in the hall (g6).

The door's tests (PLAN.md, "MAP27: the door's tests, the board (built 2026-12-06)"): three ways to show that The Chasm's
door goes to another world and not to another time, and a fourth, D, the study: the door in a room of its own where
the Institute examines what lies behind it, by their own switch AJAR_DOORTEST27 (unset or 0: none, the level file for
file as it was; a list of A, A2, B, C, D, D2): DOORTESTS below. Their things are checked with the rows' (check()).
"""
import math
import os
import re

import gfx_eve27 as A

ROWS = ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10", "G11", "G12", "G13",
        "M1", "M2", "M3", "M4", "M5", "M6", "M7")
TABLE = {r: 1 for r in ROWS}            # as chosen (Vadim, 2026-12-06, the board): every row; G6 to be redone
NAMES = {
    "G1": "the start room and its corridors: the porter's lodge",
    "G2": "the tall room: the canteen",
    "G3": "the pool cave: the cistern",
    "G4": "the round hall and its pods: the cloakroom",
    "G5": "the yard: the gallery",
    "G6": "the store: its bays numbered",
    "G7": "the store's east room: the reading room",
    "G8": "the south-east hall and its closets: the trials hall",
    "G9": "the cross hall, its lobby and small room: the museum's way",
    "G10": "the console room: the control room",
    "G11": "the octagon: the waiting hall",
    "G12": "the cellars: the boiler house",
    "G13": "the exit's rooms: the offices",
    "M1": "block 25 as the kitchen hoist",
    "M2": "depth marks on the pool's piers",
    "M3": "the gallery's painted scale",
    "M4": "a bay boarded up: SEALED BY ORDER",
    "M5": "the trials' booths A and B",
    "M6": "the four columns' brass plate",
    "M7": "palms under the octagon's lights",
}
KINDS = {"free": 20300, "wall": 20301, "solid": 20302,       # src/mapinfo.txt
         "flat": 20303, "log": 20304,                        # (the door's tests: a flat sprite on the floor, the log page,
         "lamp": 20305, "glow": 20306}                       # D's work lamps, its glowing jar)
NOTES = []                              # for the build's summary
STORE = 1                               # the store's idea (AJAR_STORE27 unset): Vadim's pick, 2026-12-06
STORE_IDEAS = {0: "as it is: the stacks", 1: "the fitters' shop", 2: "the reading carrels"}


def store():
    """The store's idea: AJAR_STORE27 (0, 1, 2), unset STORE."""
    v = (os.environ.get("AJAR_STORE27") or "").strip()
    if v == "":
        return STORE
    if v not in ("0", "1", "2"):
        raise ValueError(f"AJAR_STORE27={v}: 0 (as it is: the stacks), 1 (the fitters' shop), 2 (the reading carrels)")
    return int(v)


def setting():
    """The rows on, by AJAR_THINGS27 (see the module's text)."""
    v = os.environ.get("AJAR_THINGS27")
    if v is None or v == "":
        return {r for r in ROWS if TABLE[r]}
    v = v.strip()
    if v == "0":
        return set()
    if v == "1":
        return set(ROWS)
    on = {r.strip().upper() for r in v.split(",") if r.strip()}
    bad = on - set(ROWS)
    if bad:
        raise ValueError(f"AJAR_THINGS27: no row {sorted(bad)} (rows: {', '.join(ROWS)})")
    return on


# === placing ======================================================================================================
EVERY = dict(skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True)


class Dress:
    """Things and paint on the eve's house piece p (its coordinates MAP10's + p.dx: given here in MAP10's)."""

    def __init__(self, p):
        self.p = p
        self.placed = []                # dict(row, key, kind, x, y, z, r, angle, why)
        self.painted = []               # (row, line, what)
        self.row = None

    # --- where ---
    def v(self, i):
        x, y = self.p.verts[i]
        return (x - self.p.dx, y - self.p.dy)

    def side_line(self, line, back=False):
        l = self.p.lines[line]
        a, b = self.v(l["v1"]), self.v(l["v2"])
        return (b, a) if back else (a, b)

    def on_line(self, line, at=None, back=False):
        """The point `at` along line's side (from its start as seen from that side; None: its middle, < 0: from its
        end), and the side's normal (into the room)."""
        a, b = self.side_line(line, back)
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        d = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        at = n / 2 if at is None else at + n if at < 0 else at
        assert 0 <= at <= n, (line, at, n)
        return (a[0] + d[0] * at, a[1] + d[1] * at), (d[1], -d[0])

    # --- things ---
    def put(self, key, kind, x, y, z=0, r=0, angle=0, scale=100, why=None, args=None, by=()):
        """by: what of the check's must-stay-clear this thing may stand by, by design (the door's tests: the line and
        its coil at The Chasm's door's foot)."""
        frame = -1 if key is None else A.frame_of(key)
        h = 56
        if key is not None:
            im, _ = A.painted(key)
            h = max(8, round(im.h * scale / 100))
        t = dict(x=float(round(x + self.p.dx, 1)), y=float(round(y + self.p.dy, 1)), type=KINDS[kind],
                 angle=int(round(angle)) % 360, arg0=frame, **EVERY)
        if z:
            t["height"] = float(z)
        if scale != 100:
            t["arg1"] = scale
        if kind == "solid":
            t["arg2"], t["arg3"] = r, h
        for k, v in (args or {}).items():
            t[k] = v
        if self.row and self.row not in ROWS:
            t["arg4"] = 1                   # (a thing of the door's tests: eve27.zs)
        self.p.things.append(t)
        self.placed.append(dict(row=self.row, key=key, kind=kind, x=x, y=y, z=z, r=r, h=h, why=why, by=tuple(by)))

    def wall(self, key, line, at=None, z=None, back=False, out=1, scale=100, kind="wall", args=None, by=()):
        """A picture on line's side (z: its foot over the floor; None: where it was drawn to hang)."""
        (x, y), (nx, ny) = self.on_line(line, at, back)
        if z is None:
            z = A.painted(key)[1]
        self.put(key, kind, x + nx * out, y + ny * out, z, 0, math.degrees(math.atan2(ny, nx)), scale, args=args, by=by)

    def against(self, key, line, at=None, r=16, back=False, kind="solid", scale=100, why=None, by=()):
        """A piece of furniture standing with its back to line's side, its square (side 2 r) 2 out of the face."""
        (x, y), (nx, ny) = self.on_line(line, at, back)
        k = r * (abs(nx) + abs(ny)) + 2       # (an axis-aligned square's reach toward the wall)
        self.put(key, kind, x + nx * k, y + ny * k, 0, r, math.degrees(math.atan2(ny, nx)), scale, why, by=by)

    def stand(self, key, x, y, r=16, kind="solid", angle=270, z=0, scale=100, why=None, by=()):
        self.put(key, kind, x, y, z, r, angle, scale, why, by=by)

    def body(self, key, x, y, z=0, angle=0, why=None):
        """A part of idea 1's workbench (gfx_eve27.BODY: sprite AJES; tools/store27.zs), at (x, y) of MAP10's, its foot
        (a flat one: its middle) z over the floor; a wall or flat part faces `angle`."""
        _, _, kind = A.BODY[A.BODY_OF[key]]
        im = A.body(key)
        t = dict(x=float(round(x + self.p.dx, 1)), y=float(round(y + self.p.dy, 1)), type=A.STORE_EDNUMS[kind],
                 angle=int(round(angle)) % 360, arg0=A.BODY_OF[key], **EVERY)
        if z:
            t["height"] = float(z)
        self.p.things.append(t)
        self.placed.append(dict(row=self.row, key=key, kind=kind, x=x, y=y, z=z, r=0, h=1 if kind == "flat" else im.h,
                                why=why))

    # --- paint ---
    def paint(self, line, part, tex, ox=None, oy=None, back=False):
        """line's side: its `part` (mid, bottom, top) texture `tex`, its offsets in that part's own (the side's
        own offsets taken off, so that ox, oy are where the texture stands)."""
        l = self.p.lines[line]
        k = "sideback" if back else "sidefront"
        sides = [o for o in self.p.lines if o is not None]
        if sum(1 for o in sides if l[k] in (o.get("sidefront"), o.get("sideback"))) > 1:
            self.p.sides.append(dict(self.p.sides[l[k]]))
            l[k] = len(self.p.sides) - 1
        sd = self.p.sides[l[k]]
        q = {"mid": "texturemiddle", "bottom": "texturebottom", "top": "texturetop"}[part]
        sd[q] = tex
        bx, by = sd.get("offsetx", 0), sd.get("offsety", 0)
        if part == "mid" and "sideback" not in l:
            for s in ("offsetx_mid", "offsety_mid"):
                sd.pop(s, None)
            if ox is not None:
                sd["offsetx"] = int(ox)
            if oy is not None:
                sd["offsety"] = int(oy)
        else:
            if ox is not None:
                sd[f"offsetx_{part}"] = int(ox - bx)
            if oy is not None:
                sd[f"offsety_{part}"] = int(oy - by)
        self.painted.append((self.row, line, f"{part} {tex}"))


# === the rows =====================================================================================================
# G1: the start room 134 (the porter's lodge: id's 136 its step, 135 its niche), the corridors 137, 138, 125 to 133
# and 128, and the corridor south 123 (with 124 to the canteen). The ten-year frame's wall (line 78, the frame at x
# -1360..-1296) and a quarter turn round the start (the room's middle) stay clear: everything in the room's north-west.
def g1(d):
    d.wall("keyboard", 598, 32, z=56)                       # the key board behind the desk (the north wall, x -1408..-1344)
    d.against("desk", 598, 32, r=22)                        # the porter's desk, its back to it
    d.wall("plate_lodge", 0, 120, z=100)                    # PORTER on the west wall, over the desk's end
    d.wall("noticeboard", 79, 96, z=48)                     # the corridor south 123 (128 high): a notice board (x -448, y 1696)
    d.against("bench", 79, 96, r=14)                        # a bench under it
    d.wall("firepoint", 80, 64, z=0)                        # a fire point (x -768, y 1984)
    d.wall("warning", 5, 100, z=64)                         # MAP11's DO NOT OPEN ANYTHING (x -704, y 1444)
    d.wall("passes", 6, 64, z=48)                           # MAP18's PASSES MUST BE SHOWN (x -512, y 1408)
    d.wall("safety", 82, 32, z=48)                          # MAP18's SAFETY FIRST (x -448, y 2016)


# G2: the tall room 24 as the canteen (its mouth 46 from the yard, the alcove to corridor 124): tables with their
# benches in two rows clear of block 25's lift (96 round it), the aisle from the mouth 46 free; the serving counter
# with its urn on the east wall, the menu over it; the pans, the rota, the plate.
CANTEEN_TABLES = ((-164, 1500), (-164, 1620), (-164, 2148), (-36, 2148), (92, 2148))


def g2(d):
    for x, y in CANTEEN_TABLES:
        d.stand("tableset", x, y, r=28)
    d.wall("counter", 813, 96, z=0)                          # the counter (x 256, y 2144), the urn at its end
    d.wall("menu", 813, 96, z=100)
    d.wall("pans", 816, 448, z=96)                           # pans on a rail (the north wall, x 192)
    d.wall("rota", 811, 128)                                 # the shift rota (the west wall, y 1600)
    d.wall("plate_canteen", 815, 96, z=120)                  # CANTEEN (the alcove's north, x -256, y 2144)


def m1(d):
    """Block 25 (id's lift, lowered by its four faces 821..824): HOIST stencilled on each face and yellow and black
    edging at its foot (its lower texture, 192 by 240 seen: AJEVHO from its row 16)."""
    for line in (821, 822, 823, 824):
        d.paint(line, "bottom", "AJEVHO", ox=0, oy=16)


# G3: the pool cave as the cistern: the pump set and its pipes on the dry walk 119 (against its south-east wall 556),
# the gauge board; the water as it is (FWATER1: the Institute has no still water of its own, MAP20's is FWATER1)
def g3(d):
    d.against("pump", 556, 300, r=26)
    d.wall("pipes", 556, 150, z=64)
    d.wall("pipes", 556, 410, z=64)
    d.wall("gauges", 556, 220, z=0, scale=80)               # (the walk is 128 high)


PIERS = {"A": range(119, 127), "B": range(127, 135), "C": range(135, 143)}     # id's three piers in the pool 127
WALK_EDGE = (796, 118)                                     # the walk 119's edge to the pool


def m2(d):
    """The pool's three piers (one-sided octagons, 24 a face, in 127: floor -8, ceiling 248): the red line DEPTH_LINE
    over the floor on every face, the scale with its figures on the face toward the walk."""
    for name, lines in PIERS.items():
        pts = [d.on_line(i, 0)[0] for i in lines]
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        # the walk's nearest point
        best = None
        for e in WALK_EDGE:
            a, b = d.side_line(e)
            q = nearest(a, b, (cx, cy))
            dd = math.hypot(q[0] - cx, q[1] - cy)
            if best is None or dd < best[0]:
                best = (dd, q)
        ux, uy = best[1][0] - cx, best[1][1] - cy
        face = max(lines, key=lambda i: d.on_line(i)[1][0] * ux + d.on_line(i)[1][1] * uy)
        for i in lines:
            a, b = d.side_line(i)
            n = math.hypot(b[0] - a[0], b[1] - a[1])
            d.paint(i, "mid", "AJEVD1" if i == face else "AJEVD2", ox=round(32 - n / 2), oy=0)


# G4: the round hall 96 (its middle 47, 95 under the roof-light) and its four pods 98, 110, 113, 115 (arches 111,
# 112, 114, 116) as the cloakroom: a coat rail on each pod's back wall, a short counter at one side of each arch
# (inside, the arch's way 64 clear), benches on the hall's outer wall; the roof-light as one pane in an iron frame
POD_BACKS = ((932, 88), (932, 152), (939, 112), (917, 116), (924, 128))
POD_COUNTERS = ((932, 24), (939, 200), (917, 200), (924, 40))     # a pod's back wall, along it: the counter's end


def g4(d):
    for line, at in POD_BACKS:
        d.wall("coats", line, at, z=52)                     # (a pod is 128 high)
    for line, at in POD_COUNTERS:
        d.against("countershort", line, at, r=15)
    d.against("bench", 37, None, r=14)
    d.against("bench", 26, None, r=14)
    d.wall("plate_cloaks", 553, 128, z=96)                   # CLOAKS on pod 113's outer wall, toward the hall's north
    for s in (95,):
        d.p.sectors[s]["textureceiling"] = "AJEVKR"
    d.painted.append(("G4", None, "sector 95's ceiling AJEVKR"))


# G5: the yard 40, 41, 103, 104, 105 as the gallery: benches at long intervals along its walls, nothing in its middle
def g5(d):
    d.against("bench", 186, 300, r=14)                       # the west wall (x 384, y 204)
    d.against("bench", 868, 240, r=14)                       # the east wall (y 528)
    d.against("bench", 867, 300, r=14)                       # (y 1076)


YARD_EAST = (877, 867, 881, 868, 873)                     # the yard's east wall, x 704, north to south (877, 881 posts)
SCALE_NORTH = 1408                                        # the gallery's north end (y): the scale's 0


def m3(d):
    """The gallery's east wall from its north end (y 1408) to its south (-128), 1536 long: AJEVSC laid by world
    position (column = 1408 - y), a tick every 64, a figure every 128 counting south."""
    for line in YARD_EAST:
        a, b = d.side_line(line)
        assert a[0] == b[0] == 704 and a[1] > b[1], (line, a, b)
        part = "mid" if "sideback" not in d.p.lines[line] else "bottom"
        d.paint(line, part, "AJEVSC", ox=SCALE_NORTH - a[1], oy=0)


# G6: the store 0 and its bays: a number stencilled over each bay's mouth (on the store's side, over the bay's
# lintel), a card index cabinet, the library ladder, a trolley of box files; nothing where door 2 leans (544, 1600)
# or at doorway 1's mouth
BAYS = (312, 313, 314, 316, 317, 318, 324,                # the north row, west to east
        325, 326, 386, 387,                               # the east side, north to south (327: the way east, no bay)
        384, 383, 380,                                    # the south side, east to west
        308, 310, 309,                                    # the west side, south to north
        311, 315, 643, 649, 319, 320, 321, 322, 323, 377, 378, 379, 381, 382, 385)    # the stacks' bays
SEALED = 316                                              # M4: bay 18 (x 1024..1152, y 2112..2176): nothing of play


def g6(d):
    idea = store()
    for n, line in enumerate(BAYS, 1):
        d.wall(f"bay{n}", line, None, z=92)
    BENCHLESS.clear()
    if idea == 0:
        d.against("cardcab", 252, 64, r=20)                   # the card index cabinet (y 1920, x 1024)
        d.wall("cardindex", 244, 64)                          # MAP11's wall of small drawers (y 1920, x 768)
        d.wall("ladder", 264, 40, z=0)                        # the ladder against a stack (y 1664, x 1320)
        d.against("trolley", 363, 64, r=20)                   # a trolley of box files (y 1472, x 1344)
    elif idea == 1:                                           # the fitters' shop
        W = walks()
        for n, line in enumerate(BAYS, 1):                    # a workbench in each bay with a back wall
            if BACKS.get(line) is not None and line != SEALED:
                bench(d, n, BACKS[line], W)
        d.against("trestles", 252, 64, r=24)                  # trestles and a plank (y 1920, x 1024: the cabinet's place)
        d.wall("timberrack", 244, 64, z=0)                    # the timber rack (y 1920, x 768: the drawers' place)
        d.against("partstrolley", 363, 64, r=20)              # the parts trolley (y 1472, x 1344: the trolley's place)
        d.wall("plate_fitters", 252, 64, z=104)               # FITTERS over the trestles
        d.wall("notice_tools", 278, 64)                       # RETURN TOOLS TO THE BOARD (y 1920, x 1344)
    else:                                                     # the reading carrels
        d.against("cardcab", 252, 64, r=20)
        d.wall("cardindex", 244, 64)
        d.wall("plate_records", 252, 64, z=104)               # RECORDS over the card cabinet
        d.wall("notice_silence", 278, 64)                     # SILENCE (y 1920, x 1344)
        for n, line in enumerate(BAYS, 1):                    # a stool in each carrel, before its desk
            back = BACKS.get(line)
            if back is None or line == SEALED:
                continue
            (x, y), (nx, ny) = d.on_line(back, None)
            d.put("stool", "free", x + nx * STOOL_OUT, y + ny * STOOL_OUT, 0, 0, math.degrees(math.atan2(ny, nx)))


# idea 1's workbench: a body of sprites with fixed directions standing against the bay's back wall (gfx_eve27.BODY,
# tools/store27.zs), placed from the back wall's middle M, along it t, out of it into the bay n: the point (u, v) is
# M + u t + v n. The bench is BENCH_W long (u -56..56), BENCH_D deep (v 0..26), its top BENCH_H over the bay's floor;
# its solid part five unseen blocks (AjarEve27Solid, side 26) along it, so that nobody walks through it.
BENCH_THINGS = (    # by variant (the bay's number less 1, mod 3): the vice's end, what stands on the top, what is under it
    dict(vice=44, on=(("mallet", -12, 12), ("timber", 16, 10)), under=(("partsbox", -28), ("offcuts", 22))),
    dict(vice=-44, on=(("plane", 6, 12), ("gluepot", 28, 9)), under=(("partsbox", -26), ("drawers", 24))),
    dict(vice=44, on=(("timber", -22, 12), ("mallet", 18, 10)), under=(("offcuts", -24), ("partsbox", 26))),
)
BLOCKS = (-51, -25.5, 0, 25.5, 51)          # the unseen blocks' middles along the bench (u), each 13 out (v), r 13


BENCHLESS = []                              # (bay, why): bays of idea 1 with a back wall and no bench


def bench(d, n, back, W):
    """Bay n's workbench against its back wall `back`; none (BENCHLESS) where a test's place or walk (walks(), the
    check's) lies within WALK of its solid blocks: there the bay's floor stays as the tests have it."""
    import gfx_eve27 as G
    v = (n - 1) % 3
    (mx, my), (nx, ny) = d.on_line(back, None)
    tx, ty = -ny, nx
    an, at = math.degrees(math.atan2(ny, nx)), math.degrees(math.atan2(ty, tx))

    def P(u, w):
        return mx + tx * u + nx * w, my + ty * u + ny * w
    near = [(a, b) for u in BLOCKS for a, b in W if box_seg(P(u, 13), 13, a, b) < WALK]
    if near:
        BENCHLESS.append((n, f"a test's place {near[0][0]}" + ("" if near[0][0] == near[0][1] else f"-{near[0][1]}")))
        return
    W, D, H = G.BENCH_W, G.BENCH_D, G.BENCH_H
    d.body(f"top{v + 1}", *P(0, D / 2 + 0.5), H, an)     # (a flat sprite's picture runs across its angle)
    d.body("front", *P(0, D + 0.5), 0, an)
    d.body("back", *P(0, 1.5), 0, an)
    for s in (-1, 1):
        d.body("end", *P(s * (W / 2 - 0.5), D / 2 + 0.5), 0, at)
    d.body("shelf", *P(0, D / 2), 5, an)
    k = BENCH_THINGS[v]
    d.body("vice", *P(k["vice"], D - 2), H)
    for key, u, w in k["on"]:
        d.body(key, *P(u, w), H)
    for key, u in k["under"]:
        d.body(key, *P(u, D / 2), 6)
    for u in BLOCKS:
        x, y = P(u, 13)
        d.put(None, "solid", x, y, 0, 13, 0)


# the store's walls by the idea: every side of the archive place that look27 gave the stacks SK becomes the room's own
# wall AR (as laid: SK and AR are both 256 high, by world position), and the back wall of each bay one whole picture
BACKS = {}                     # a bay's mouth line -> its back wall's line (store_walls fills it)
STOOL_OUT = 22                 # a carrel's stool: this far out of the back wall (the desk is painted on it)


def back_wall(p, mouth):
    """The bay of mouth line `mouth` (its back side the bay): its back wall, the one-sided line of the bay 128 long
    parallel to the mouth, or None (a bay that opens through to a closet or the room east: no back wall)."""
    m = p.lines[mouth]
    bay = p.sides[m["sideback"]]["sector"]
    a, b = p.verts[m["v1"]], p.verts[m["v2"]]
    for i, l in enumerate(p.lines):
        if l is None or i == mouth or "sideback" in l or p.sides[l["sidefront"]]["sector"] != bay:
            continue
        c, e = p.verts[l["v1"]], p.verts[l["v2"]]
        cross = (b[0] - a[0]) * (e[1] - c[1]) - (b[1] - a[1]) * (e[0] - c[0])
        if abs(cross) < 1e-6 and round(math.hypot(e[0] - c[0], e[1] - c[1])) == 128:
            return i
    return None


def store_walls(p):
    """The store's bays in the idea's walls (nothing for idea 0: look27's stacks stay)."""
    import look27
    NOTES.clear()
    idea = store()
    BACKS.clear()
    if not idea:
        return None
    archive = {s for kind, secs in look27.PLACES.values() if kind == "archive" for s in secs}
    pics = A.STORE_BACKS[idea]
    stack, wall = look27.T(look27.STACK), look27.T(look27.ROWS["archive"][0])
    backs, open_bays = [], []
    for n, mouth in enumerate(BAYS, 1):
        i = back_wall(p, mouth)
        if i is None:
            open_bays.append(n)
            continue
        BACKS[mouth] = i
        sd = p.sides[p.lines[i]["sidefront"]]
        assert sd["texturemiddle"] == stack, (n, i, sd["texturemiddle"])
        sd["texturemiddle"] = pics[(n - 1) % len(pics)]      # one whole picture: from the line's start, top at the lintel
        sd["offsetx"], sd["offsety"] = 0, 0
        for q in ("offsetx_mid", "offsety_mid"):
            sd.pop(q, None)
        backs.append(n)
    sides = 0
    done = {p.lines[i]["sidefront"] for i in BACKS.values()}
    for l in p.lines:
        if l is None:
            continue
        for k in ("sidefront", "sideback"):
            if k not in l or l[k] in done:
                continue
            sd = p.sides[l[k]]
            if sd["sector"] not in archive:
                continue
            for q in ("texturetop", "texturemiddle", "texturebottom"):
                if sd.get(q) == stack:
                    sd[q] = wall
                    sides += 1
    NOTES.append(f"MAP27 the store: AJAR_STORE27={os.environ.get('AJAR_STORE27', '(unset: STORE)')}, idea {idea} "
                 f"({STORE_IDEAS[idea]}): {len(backs)} bays' back walls {'/'.join(pics)} (bays {backs}); no back wall "
                 f"in bays {open_bays} (they open through); {sides} sides of the stacks {stack} now {wall}")
    return True


def m4(d):
    """Bay 18 boarded across: the boards and SEALED BY ORDER on its mouth (the store's side), and two unseen blocks
    filling the bay behind them (nothing to see or have in it at either time; no test goes in)."""
    (x, y), (nx, ny) = d.on_line(SEALED, None)
    d.put("sealed", "wall", x + nx, y + ny, 2, 0, math.degrees(math.atan2(ny, nx)))
    for bx in (1056, 1120):
        d.put(None, "solid", bx, 2144, 0, 32, 0, why="M4's block: fills bay 18 behind its boards")


# G7: the store's east room 26 (with 27 to 30) as the reading room (72 high): the reading table with its lamp, two
# card cabinets, box files; nothing in the ways from doors 29 and 28
def g7(d):
    d.stand("readtable", 2210, 1472, r=26)                    # the east side, against the wall x 2240
    d.against("cardcab", 1000, 248, r=20)                     # the north wall (x 2200)
    d.against("cardcab", 1002, 40, r=20)                      # the south wall (x 2200)
    d.wall("boxfiles", 996, 120, z=0, scale=55)               # the box files on the middle block's south face
    d.wall("plate_reading", 997, 64, z=36)                    # READING ROOM on its east face


# G8: the south-east hall 62 (and 73, the aisle 84, the steps 90 to 94) as the trials hall: instrument stands along
# the south wall, a bench on the west, the blackboard on the east, the caution notice between the booths; its
# middle empty
def g8(d):
    for x in (1200, 1400, 1600):
        d.stand("instrument", x, -850, r=12)
    d.against("bench", 415, None, r=14)
    d.wall("blackboard", 409, 224, z=64)
    d.wall("tests", 476, 128)
    d.wall("plate_trials", 398, 256, z=120)


BOOTHS = {"A": (88, 477, 480), "B": (86, 478, 484)}       # M5: closet sector, back wall, west wall


def m5(d):
    """The closets 88 and 86 as booths A and B: a large stencilled letter on each back wall, high (seen through the
    arch from the hall), the same instrument on its stand inside each, and the booth's plate."""
    for ch, (sec, back, side) in BOOTHS.items():
        d.wall(f"letter{ch}", back, None, z=120)
        (x, y), _ = d.on_line(back, None)
        d.stand("instrument", x, y - 22, r=10, why=f"booth {ch}'s instrument: at the back, nothing behind it")
        d.wall(f"booth{ch}", side, 60, z=72)


# G9: the cross hall 58, its lobby 60 (61) and the small room 70 (71, 72): benches along the cross hall's west arm,
# a glass display case in the lobby; room 70 keeps id's four green pillars
def g9(d):
    d.against("bench", 448, 420, r=14)                        # x 576, y -1500
    d.against("bench", 448, 160, r=14)                        # y -1760
    d.against("case", 593, 96, r=24)                          # the lobby's south wall (x 160)


def m6(d):
    """Room 70's east wall between the pillars (x 1792, y -1280): FOUR COLUMNS. / FOUND ON THE SITE."""
    d.wall("brassplate", 685, None, z=52)


# G10: the console room 55 (54, 56, 57, 59, 100, 101) as the control room: the switchboard and the chart recorder
# on the west wall, instrument cabinets on the east, a desk on the steps by the console; the lift 59 clear
def g10(d):
    d.wall("switchboard", 500, 300, z=0)
    d.wall("recorder", 500, 180)
    d.wall("cabinet", 504, 64, z=0)
    d.wall("cabinet", 504, 150, z=0)
    d.stand("deskbare", 200, -110, r=16)
    d.wall("plate_control", 501, 96, z=120)


# G11: the octagon 158 (157, 160 to 166) as the waiting hall: a bench on two walls, the floor open
def g11(d):
    d.against("bench", 59, 144, r=14)                         # the north wall (y -256)
    d.against("bench", 45, 96, r=14)                          # the east wall (x -256)


LIT = ((-704, -792), (-448, -992))                         # M7: the octagon's lit squares 157, 163 (their middles)


def m7(d):
    for x, y in LIT:
        d.stand("palm", x, y, r=12, why="a palm in its tub under a lit square (a set piece of a wide room)")


# G12: the cellars 117, 118, 109 and the way 150 to 156 as the boiler house: two boilers, the coal heap, oil drums,
# pipes, the workbench and the boiler house's notices; the cave 167..185 (the found door's) left as it is
def g12(d):
    d.against("boiler", 580, None, r=28)                      # the round cave 109's east wall
    d.against("boiler", 150, None, r=28)                      # its south-east wall
    d.against("coal", 152, None, r=24)                        # its west wall
    d.wall("boilerhouse", 533, None)
    d.wall("goggles", 149, None)
    d.wall("furnace", 532, None)
    d.wall("lathe", 147, None, z=0)
    d.against("drums", 577, None, r=24)                       # 118's north wall
    d.wall("pipes", 564, 128, z=20)                           # the way 117: pipes on its west wall
    d.against("workbench", 569, None, r=28)                   # and the workbench on its east


# G13: the exit's rooms 141 to 148 as the offices: a desk, a coat stand, filing, the output chart, the plate; nothing
# near door 1's lean (-1344, -880), nothing in XB's way or the passage to the night room
def g13(d):
    d.wall("desk", 711, 110, z=0)                             # against the west wall (x -1472, y -1106): the walk from
                                                              # doorway 3's far side north to door 148 passes x -1420
    d.stand("coatstand", -1460, -1200, r=10)
    d.wall("filing", 702, 48)
    d.wall("output", 711, 260)
    d.wall("plate_offices", 702, 150, z=120)


ROW_FN = dict(G1=g1, G2=g2, G3=g3, G4=g4, G5=g5, G6=g6, G7=g7, G8=g8, G9=g9, G10=g10, G11=g11, G12=g12, G13=g13,
              M1=m1, M2=m2, M3=m3, M4=m4, M5=m5, M6=m6, M7=m7)
# each row's sectors (id's), for the check: a row's things stand in its own
ROW_SECTORS = {
    "G1": (134, 135, 136, 137, 138, 125, 126, 127, 128, 129, 130, 131, 132, 133, 123, 124),
    "G2": (24, 46), "M1": (24,),
    "G3": (139, 127, 140, 119, 120, 121, 122), "M2": (127,),
    "G4": (96, 47, 95, 98, 110, 113, 115, 111, 112, 114, 116),
    "G5": (40, 41, 103, 104, 105), "M3": (40, 41, 103, 104, 105),
    "G6": (0,) + (20, 21, 17, 18, 2, 3, 4, 1, 10, 33, 32, 83, 82, 77, 45, 23, 22, 19, 16, 53, 13, 14, 7, 9, 8, 11,
                  50, 36, 51, 38, 39, 35),
    "M4": (0, 18),
    "G7": (26, 27, 28, 29, 30),
    "G8": (62, 73, 84, 90, 91, 92, 93, 94, 86, 87, 88, 89), "M5": (86, 88),
    "G9": (58, 60, 61, 70, 71, 72), "M6": (70,),
    "G10": (54, 55, 56, 57, 59, 100, 101),
    "G11": (157, 158, 160, 161, 162, 163, 164, 165, 166), "M7": (157, 163),
    "G12": (117, 118, 109, 156, 150, 155, 154, 153, 167, 168, 169, 170, 171, 173, 179, 180, 184, 185),
    "G13": (141, 142, 143, 144, 145, 146, 147, 148),
    "DA": (167,), "DC": (134,), "DD": (54, 55, 56, 57),    # the door's tests
}


def dress(p, doors):
    """The eve's house piece p, its things by the switch and the door's tests by theirs (doortests); nothing at all
    when no row and no test is on. Then check()."""
    NOTES.clear()
    on = setting()
    tests = doortest_setting()
    if not on and not tests:
        return None
    d = Dress(p)
    for r in ROWS:
        if r in on:
            d.row = r
            ROW_FN[r](d)
    for part in DOORTESTS:
        if part in tests:
            d.row = "D" + part
            DOORTEST_FN[part](d, tests)
    if tests:
        p.sectors[DOORTEST_SECTOR]["user_doortest27"] = doortest_bits(tests)
    if "D" in tests:                    # (where The Chasm's door leans: for the tests, map27test.zs ChasmLean)
        p.sectors[DOORTEST_SECTOR]["user_doorleanx"], p.sectors[DOORTEST_SECTOR]["user_doorleany"] = STUDY_LEAN[:2]
    check(d, doors)
    if BENCHLESS:
        NOTES.append(f"MAP27 the store: no bench in bays {', '.join(f'{n} ({why})' for n, why in BENCHLESS)}")
    if on:
        mine = [t for t in d.placed if t["row"] in ROWS]
        solid = sum(1 for t in mine if t["kind"] == "solid")
        NOTES.append(f"MAP27 the eve's things: AJAR_THINGS27={os.environ.get('AJAR_THINGS27', '(unset: the table)')}; "
                     f"rows on {', '.join(r for r in ROWS if r in on)}; {len(mine)} things ({solid} solid), "
                     f"{sum(1 for q in d.painted if q[0] in ROWS)} paints; the check: clear")
    if tests:
        mine = [t for t in d.placed if t["row"] not in ROWS]
        NOTES.append(f"MAP27 the door's tests: AJAR_DOORTEST27={os.environ.get('AJAR_DOORTEST27')}; "
                     + "; ".join(f"{k} {sum(1 for t in mine if t['row'] == 'D' + k)} things" for k in DOORTESTS if k in tests)
                     + f" (log {2 if tests & {'A2', 'D2'} else 1 if tests & {'A', 'D'} else '-'}); sector {DOORTEST_SECTOR}'s "
                     f"user_doortest27 {doortest_bits(tests)}"
                     + (f"; The Chasm's door leans in the study at {STUDY_LEAN[:2]} (sector {STUDY_LEAN[3]})" if "D" in tests else "")
                     + "; the check: clear")
    return d


# === The Chasm's door: the Institute's tests of it (PLAN.md, "MAP27: the door's tests, the board (built 2026-12-06)")
# Three things to see on the eve, by the switch AJAR_DOORTEST27 (unset or 0: none, the level file for file as it
# was; else a list of A, A2, B, C: A the test station with log 1, A2 the same with log 2):
#   A  the test station in the cave 167 (on the eve the Institute's cellar), where The Chasm's door leans (map_vacant
#      LEAN 5: (-672, -1600), facing north): against the cave's east wall (line 754, x -512, y -1520..-1664) the test
#      table with its two clocks (solid r 20), over it the log page (USE: its entries in turn, eve27.zs AjarEve27Log),
#      south of it the line reel on its stand, and its line on the floor (a flat sprite) to the door's foot, coiled there
#   B  two gauges clamped on the door itself: nothing placed here; the eve's sector DOORTEST_SECTOR says so
#      (user_doortest27) and hinge.zs shows The Chasm's door on the eve as AJHG (gfx_eve27.gauges) leaning, hung and in
#      the hand
#   C  the time ruler on the start room's west wall (line 0, x -1408), beside the ten-year frame's corner
#   D  the study (D2: with the log's second text): The Chasm's door leans in the console room instead, under two work
#      lamps, A's station beside it (A and D are not built together: one station), the finds' table, the sketches,
#      the expedition's rack (dd below)
DOORTESTS = ("A", "B", "C", "D")
DOORTEST_SECTOR = 134                     # the eve's start room (look27.LOOK_SECTOR's): its user_doortest27, the bits
LOG_TEXTS = 2                             # (eve27.zs AjarEve27Log: version 1, four entries; version 2, one)
STATION_WALL, STATION_AT = 754, 72        # A: the cave's east wall, 72 from its north end: y -1592
REEL = (-540, -1644)                      # A: the reel's foot (the line begins there)
DOOR5_FOOT = (-624, -1590)                # A: where the line ends, coiled: before the leaning door's face, by its east end
RULER_WALL, RULER_AT = 0, 86              # C: the start room's west wall, 86 from its south end: y 2134 (98 from the
                                          # ten-year frame's west end: CLEAR)


def doortest_setting():
    """The door's tests on, by AJAR_DOORTEST27: a set of A, A2, B, C, D, D2 (A2, D2: A, D with the log's second text)."""
    v = (os.environ.get("AJAR_DOORTEST27") or "").strip()
    if v in ("", "0"):
        return set()
    on = {k.strip().upper() for k in v.split(",") if k.strip()}
    bad = on - {"A", "A2", "B", "C", "D", "D2"}
    if bad:
        raise ValueError(f"AJAR_DOORTEST27: no part {sorted(bad)} (parts: A, A2, B, C, D, D2)")
    for k in ("A", "D"):
        if k + "2" in on:
            on.add(k)
    if "A" in on and "D" in on:
        raise ValueError("AJAR_DOORTEST27: A and D together: the station stands in the cave (A) or in the study (D)")
    return on


def doortest_bits(on):
    return ((1 if on & {"A", "D"} else 0) | (2 if on & {"A2", "D2"} else 0) | (4 if "B" in on else 0) | (8 if "C" in on else 0)
            | (16 if "D" in on else 0))


# A's one exception to the check: the cave's east wall (x -512) has id's lift 176 (x -448..-320, y -1600..-1408; lines
# 587, 588) 64 behind it, through solid wall, a room of its own reached from 175 only: within 96 as the crow flies, out
# of every way and every sight of it. The table, the page and the reel may stand by those two lines (and only those).
BEHIND_WALL = ("a lift (line 587)", "a lift (line 588)")


def dt_table(d, line, at, size, parts, blocks, by=()):
    """One of the door's tests' tables as a body, after the store's workbench (bench(): a flat top, an upright front,
    back and two ends, its solid part unseen blocks; but with the eve's own things, AjarEve27...): against line's side
    at `at` along it, size (W along the wall, D deep, H high), parts the pictures (top, front, back, end), blocks the
    unseen blocks' middles along it (u) and their radius. Returns P(u, v): the point u along the wall from the table's
    middle and v out of the wall, for what stands on it."""
    W, D, H = size
    top, front, back, end = parts
    (mx, my), (nx, ny) = d.on_line(line, at)
    tx, ty = -ny, nx
    an, at_ = math.degrees(math.atan2(ny, nx)), math.degrees(math.atan2(ty, tx))

    def P(u, v):
        return mx + tx * u + nx * v, my + ty * u + ny * v
    d.put(top, "flat", *P(0, D / 2 + 0.5), H, 0, an, by=by)     # (a flat sprite's picture runs across its angle)
    d.put(front, "wall", *P(0, D + 0.5), 0, 0, an, by=by)
    d.put(back, "wall", *P(0, 1.5), 0, 0, an, by=by)
    for s in (-1, 1):
        d.put(end, "wall", *P(s * (W / 2 - 0.5), D / 2 + 0.5), 0, 0, at_, by=by)
    us, r = blocks
    for u in us:
        d.put(None, "solid", *P(u, r + 2), 0, r, an, by=by)
    return P


ST_PARTS = ("dt_st_top", "dt_st_front", "dt_st_back", "dt_st_end")
ST_BLOCKS = ((-12, 12), 12)                 # two blocks r 12: the table's 48 by 28 (24 + 2 out)
FT_PARTS = ("dt_ft_top", "dt_ft_front", "dt_ft_back", "dt_ft_end")
FT_BLOCKS = ((-50, -17, 17, 50), 16)        # four blocks r 16: the trestle table's 132 by 32 (2 to 34 out)


def station_table(d, line, at, by=()):
    """A's table with its two clocks standing on it (the right-hand one, as seen from the front, with the strap)."""
    P = dt_table(d, line, at, (A.ST_W, A.ST_D, A.ST_H), ST_PARTS, ST_BLOCKS, by)
    (mx, my), (nx, ny) = d.on_line(line, at)
    an = math.degrees(math.atan2(ny, nx))
    d.put("dt_clock", "free", *P(-11, 13), A.ST_H, 0, an, by=by)
    d.put("dt_clock2", "free", *P(11, 13), A.ST_H, 0, an, by=by)


def da(d, on):
    """A: the test station."""
    station_table(d, STATION_WALL, STATION_AT, by=BEHIND_WALL)
    d.wall("dt_log", STATION_WALL, STATION_AT, z=62, kind="log", args=dict(arg2=2 if "A2" in on else 1), by=BEHIND_WALL)
    d.stand("dt_reel", *REEL, kind="free", angle=180, by=BEHIND_WALL)
    rx, ry = REEL
    tx, ty = DOOR5_FOOT
    n = math.hypot(tx - rx, ty - ry)
    ux, uy = (tx - rx) / n, (ty - ry) / n
    ang = math.degrees(math.atan2(uy, ux))
    L = A.LINE_LEN
    d.put("dt_line", "flat", rx + ux * L / 2, ry + uy * L / 2, 1, 0, ang, by=("door 5's lean",))
    d.put("dt_coil", "flat", rx + ux * L, ry + uy * L, 1, 0, ang, by=("door 5's lean",))


def db(d, on):
    """B: the gauges are The Chasm's door's own picture (hinge.zs, by the sector's bits): nothing to place."""


def dc(d, on):
    """C: the time ruler."""
    d.wall("dt_ruler", RULER_WALL, RULER_AT, z=24)


# D: the study (the console room 55, with 54, 56, 57; id's door 69 its way in, an open arch on the eve). The Chasm's
# door leans here instead of in the cave (STUDY_LEAN: map_vacant.lean(), and through sector DOORTEST_SECTOR's
# user_doorleanx and user_doorleany the tests, map27test.zs ChasmLean): against the west wall (line 500) south of the
# chart recorder, facing the way in, 32 out of the wall; the lift 59 (line 946) 72 south of its end, so that what is
# placed round it keeps to its north and east (CLEAR from the lift).
STUDY_LEAN = (-32, -696, 0, 55)           # x, y, facing (east), sector: MAP10's
STUDY_TABLE_AT = 188                      # A's table, against line 500 (y -580), under the recorder; its page on the
STUDY_PAGE_AT = 150                       # recorder's case (y -618), over the table's south end
STUDY_REEL = (76, -612)                   # the reel; its line to the door's foot by its north end
STUDY_FOOT = (-16, -650)
STUDY_LAMPS = ((96, -556), (150, -590))   # the two work lamps, each turned on the door (north-east of it: south of it
                                          # is the lift's, and in front the way in's sight of the door)
STUDY_CABLE = ((-58, -606), (-20, -654))  # the cable: from under the recorder to the door's foot
FINDS_WALL = 505                          # the finds' trestle table: against the dais's east wall (x 256, sector 56)
FINDS_AT = 104                            # its middle, from the line's start (y -128): y -232 (the south end's card
                                          # still over the dais, north of its edge 511)
SKETCH_STEP = 36                          # the sketches 36 apart, over the finds
RACK_WALL = 499                           # the rack: the arch's south jamb, inside (x 256, y -704..-768)
BY_DOOR = ("door 5's lean",)


def study_lean():
    """The Chasm's door's place on the eve when D is on (MAP10's x, y, facing, sector); None: where it always leans."""
    return STUDY_LEAN if "D" in doortest_setting() else None


def dd(d, on):
    """D: the study."""
    log = 2 if "D2" in on else 1
    lx, ly, _a, _s = STUDY_LEAN
    for x, y in STUDY_LAMPS:
        d.stand("dt_lamp", x, y, r=0, kind="lamp", angle=math.degrees(math.atan2(ly - y, lx - x)))
    (cx0, cy0), (cx1, cy1) = STUDY_CABLE
    d.put("dt_cable", "flat", (cx0 + cx1) / 2, (cy0 + cy1) / 2, 1, 0, math.degrees(math.atan2(cy1 - cy0, cx1 - cx0)),
          scale=round(100 * math.hypot(cx1 - cx0, cy1 - cy0) / 64), by=BY_DOOR)
    # A's station: the table under the recorder, its page on the recorder's case, the reel out in the room
    station_table(d, 500, STUDY_TABLE_AT, by=BY_DOOR)
    d.wall("dt_log", 500, STUDY_PAGE_AT, z=62, out=3, kind="log", args=dict(arg2=log), by=BY_DOOR)
    rx, ry = STUDY_REEL
    tx, ty = STUDY_FOOT
    n = math.hypot(tx - rx, ty - ry)
    ux, uy = (tx - rx) / n, (ty - ry) / n
    ang = math.degrees(math.atan2(uy, ux))
    d.stand("dt_reel", rx, ry, r=0, kind="free", angle=180)
    L = A.LINE_LEN
    d.put("dt_line", "flat", rx + ux * L / 2, ry + uy * L / 2, 1, 0, ang, by=BY_DOOR)
    d.put("dt_coil", "flat", rx + ux * L, ry + uy * L, 1, 0, ang, by=BY_DOOR)
    # the finds' trestle table, a body (its top with the five cards); on it the finds, over it the sketches
    P = dt_table(d, FINDS_WALL, FINDS_AT, (A.FT_W, A.FT_D, A.FT_H), FT_PARTS, FT_BLOCKS)
    for i, key in enumerate(("dt_rock", "dt_jar", "dt_panel", "dt_torch", "dt_skull")):
        scale = dict(dt_panel=60, dt_torch=60, dt_skull=62).get(key, 100)
        # 1 to 5 from the left as seen from the front (the top's cards' order), behind its card
        d.put(key, "glow" if key == "dt_jar" else "free", *P((i - 2) * A.FT_STEP, 11 + (2 if i % 2 else 0)),
              A.FT_H, 0, 180, scale)
    for i in range(4):
        d.wall(f"dt_sketch{i + 1}", FINDS_WALL, FINDS_AT + (i - 1.5) * SKETCH_STEP, z=88, scale=50)
    d.wall("dt_rack", RACK_WALL, None, z=0)


DOORTEST_FN = dict(A=da, B=db, C=dc, D=dd)


# === the check ====================================================================================================
TESTS = "src/zscript/map27test.zs"
HERE = os.path.dirname(os.path.abspath(__file__))
CLEAR = 96                       # from a hinge doorway, a door's lean, a lift, the ten-year frame, the found door's bay
WAY = 64                         # every way stays this wide: a walker this wide goes wherever it went before
FAT_WINDOW, FAT_STEP = 192, 4    # (fat_split: how far round a solid thing it looks, and how finely)
WALK = 32                        # a solid thing's square from a test's walk


def nearest(a, b, q):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n2 = dx * dx + dy * dy
    t = 0 if n2 == 0 else max(0, min(1, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / n2))
    return (a[0] + dx * t, a[1] + dy * t)


def seg_dist(a, b, q):
    n = nearest(a, b, q)
    return math.hypot(n[0] - q[0], n[1] - q[1])


def box_seg(c, r, a, b):
    """The distance from the square (centre c, half side r) to the segment a-b (0: they meet)."""
    best = 1e9
    n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 2))
    for k in range(n + 1):
        q = (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)
        dx, dy = max(abs(q[0] - c[0]) - r, 0), max(abs(q[1] - c[1]) - r, 0)
        best = min(best, math.hypot(dx, dy))
    return best


def fat_split(c, walls, solids):
    """Does the solid things' standing cut a way WAY wide near c? Round c (FAT_WINDOW each way, on a grid of
    FAT_STEP) the places where a walker WAY wide fits, without the things and with them: any part of the first that
    falls in two (more than a sliver each) has lost a way. Returns what was cut, or None."""
    R = WAY / 2 - 0.5
    n = 2 * FAT_WINDOW // FAT_STEP + 1
    x0, y0 = c[0] - FAT_WINDOW, c[1] - FAT_WINDOW
    free = bytearray([1]) * (n * n)

    def mark(arr, bx0, by0, bx1, by1, dist):
        i0, i1 = max(0, int((bx0 - R - x0) // FAT_STEP)), min(n - 1, int((bx1 + R - x0) // FAT_STEP) + 1)
        j0, j1 = max(0, int((by0 - R - y0) // FAT_STEP)), min(n - 1, int((by1 + R - y0) // FAT_STEP) + 1)
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                if arr[j * n + i] and dist((x0 + i * FAT_STEP, y0 + j * FAT_STEP)) < R:
                    arr[j * n + i] = 0

    lo, hi = (x0 - WAY, y0 - WAY), (x0 + 2 * FAT_WINDOW + WAY, y0 + 2 * FAT_WINDOW + WAY)
    for a, b in walls:
        if max(a[0], b[0]) < lo[0] or min(a[0], b[0]) > hi[0] or max(a[1], b[1]) < lo[1] or min(a[1], b[1]) > hi[1]:
            continue
        mark(free, min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]),
             lambda q, a=a, b=b: seg_dist(a, b, q))
    with_things = bytearray(free)
    for o in solids:
        r = o["r"]
        if abs(o["x"] - c[0]) > FAT_WINDOW + r + WAY or abs(o["y"] - c[1]) > FAT_WINDOW + r + WAY:
            continue
        mark(with_things, o["x"] - r, o["y"] - r, o["x"] + r, o["y"] + r,
             lambda q, o=o, r=r: math.hypot(max(abs(q[0] - o["x"]) - r, 0), max(abs(q[1] - o["y"]) - r, 0)))

    def parts(arr, within=None):
        seen = bytearray(n * n)
        out = []
        for k in range(n * n):
            if not arr[k] or seen[k] or (within is not None and within[k] != within_id):
                continue
            stack, part = [k], []
            seen[k] = 1
            while stack:
                m = stack.pop()
                part.append(m)
                i, j = m % n, m // n
                for mm in ((m - 1) if i else -1, (m + 1) if i < n - 1 else -1, (m - n) if j else -1, (m + n) if j < n - 1 else -1):
                    if mm >= 0 and arr[mm] and not seen[mm] and (within is None or within[mm] == within_id):
                        seen[mm] = 1
                        stack.append(mm)
            out.append(part)
        return out

    label = [0] * (n * n)
    for k, part in enumerate(parts(free), 1):
        for m in part:
            label[m] = k
    SLIVER = 48
    for within_id in set(label) - {0}:
        pieces = [q for q in parts(with_things, label) if len(q) >= SLIVER]
        if len(pieces) > 1:
            where = [(round(x0 + (q[0] % n) * FAT_STEP), round(y0 + (q[0] // n) * FAT_STEP)) for q in pieces]
            return f"{len(pieces)} parts, at {where}"
    return None


def walks():
    """The tests' walks on the eve and AFTER in MAP10's coordinates (map27test.zs: Go's and the paths' strings, the
    arches' walks, every E(x, y)), as segments; the Chasm's (GoK, PitFall, the ledges: MAP24's own) left out."""
    out = []
    src = open(os.path.join(HERE, "..", TESTS)).read()
    for ln in src.splitlines():
        if re.search(r"GoK\(|PitFall\(|PoseK\(|string Ledge|LedgeBack\(\)|Ledge\(\)", ln):
            continue
        for s in re.findall(r'"((?:-?\d+,-?\d+;)+-?\d+,-?\d+)"', ln):
            pts = [tuple(int(v) for v in q.split(",")) for q in s.split(";")]
            out += list(zip(pts, pts[1:]))
        for m in re.finditer(r"\bArch\(\"\w+\", (-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", ln):
            x1, y1, x2, y2 = map(int, m.groups())
            out.append(((x1, y1), (x2, y2)))
        for m in re.finditer(r"\bE\((-?\d+), (-?\d+)\)", ln):
            q = (int(m.group(1)), int(m.group(2)))
            out.append((q, q))
    return out


def point_in(d, sec, q):
    """Is q (MAP10's) in sector sec of the piece (by its lines' sides)?"""
    p = d.p
    inside = False
    for l in p.lines:
        if l is None:
            continue
        ss = [p.sides[l[k]]["sector"] for k in ("sidefront", "sideback") if k in l]
        if sec not in ss or ss.count(sec) == 2:
            continue
        a, b = d.v(l["v1"]), d.v(l["v2"])
        if (a[1] > q[1]) != (b[1] > q[1]):
            x = a[0] + (q[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x > q[0]:
                inside = not inside
    return inside


def check(d, doors):
    """Every placed thing in its row's sectors and under its ceiling, CLEAR from what must stay clear, a solid one's square WALK from every
    test's walk and leaving between itself and any wall or solid thing no way, or one WAY wide. Raises on a breach."""
    import map_vacant as V
    p = d.p
    bad = []
    lines = [(i, l) for i, l in enumerate(p.lines) if l is not None]

    def seg(i):
        l = p.lines[i]
        return d.v(l["v1"]), d.v(l["v2"])

    keep = []                                             # (what, a, b): segments to keep CLEAR from
    for n, dr in doors.items():
        for k in ("frame", "far"):
            keep.append((f"hinge doorway {n}'s {k} {dr[k]}", *seg(dr[k])))
    for n, (x, y, *_r) in V.lean().items():
        keep.append((f"door {n}'s lean", (x, y), (x, y)))
    tx, ty, *_r = V.TEN_LEAN
    keep.append(("the ten-year door's lean", (tx, ty), (tx, ty)))
    keep.append(("the ten-year frame", (-1360, 2048), (-1296, 2048)))
    keep.append(("the found door's twin", *seg(V.FOUND_CUT[0])))
    lift_secs = set(V.LIFT_SECTORS) | {V.FOUND_BAY}
    for i, l in lines:
        ss = {p.sides[l[k]]["sector"] for k in ("sidefront", "sideback") if k in l}
        if ss & lift_secs or i in V.LIFTS or i in V.BLOCK25:
            what = "the found door's bay" if V.FOUND_BAY in ss else "a lift"
            keep.append((f"{what} (line {i})", *seg(i)))
    for (x1, y1, x2, y2) in V.PASSAGES + ((V.NIGHT[0], V.NIGHT[1], V.NIGHT[0] + 320, V.NIGHT[1] + 256), V.FOUND_ROOM):
        for t in d.placed:
            if min(x1, x2) - CLEAR <= t["x"] <= max(x1, x2) + CLEAR and min(y1, y2) - CLEAR <= t["y"] <= max(y1, y2) + CLEAR:
                bad.append(f"{t['row']} {t['key']} at ({t['x']:.0f}, {t['y']:.0f}): by the night room, its passage or the found room")
    W = walks()

    def barring(i, l):
        """Is line i a wall to a walker (one-sided, blocking, a step over 24, or under 56 to stand)?"""
        if "sideback" not in l or l.get("blocking"):
            return True
        a, b = p.sectors[p.sides[l["sidefront"]]["sector"]], p.sectors[p.sides[l["sideback"]]["sector"]]
        if a is b:
            return False
        if abs(a["heightfloor"] - b["heightfloor"]) > 24:
            return True
        return min(a["heightceiling"], b["heightceiling"]) - max(a["heightfloor"], b["heightfloor"]) < 56

    walls = [seg(i) for i, l in lines if barring(i, l)]
    solids = [t for t in d.placed if t["kind"] == "solid"]
    for t in d.placed:
        c = (t["x"], t["y"])
        name = f"{t['row']} {t['key'] or 'block'} at ({t['x']:.0f}, {t['y']:.0f})"
        home = [s for s in ROW_SECTORS[t["row"]] if point_in(d, s, c)]
        if not home:
            bad.append(f"{name}: not in its row's sectors")
        else:
            S = p.sectors[home[0]]
            if t["z"] + t["h"] > S["heightceiling"] - S["heightfloor"]:
                bad.append(f"{name}: {t['z'] + t['h']:.0f} high in sector {home[0]}, "
                           f"{S['heightceiling'] - S['heightfloor']} to its ceiling")
        for what, a, b in keep:
            if what in t.get("by", ()):
                continue
            g = box_seg(c, t["r"], a, b)
            if g < CLEAR:
                bad.append(f"{name}: {g:.0f} from {what} (< {CLEAR})")
        if t["kind"] != "solid":
            continue
        for a, b in W:
            g = box_seg(c, t["r"], a, b)
            if g < WALK:
                bad.append(f"{name}: {g:.0f} from a test's walk {a}-{b} (< {WALK})")
        if not t["why"]:
            cut = fat_split(c, walls, solids)
            if cut:
                bad.append(f"{name}: a way 64 wide cut ({cut})")
    if bad:
        raise ValueError("MAP27 the eve's things, the check:\n  " + "\n  ".join(bad))
    return True
