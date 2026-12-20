"""Act 2, level 9: "On Paper" (MAP19), the pass office. It wears MAP11's look
(AJAR_INSTITUTE), as MAP16 to MAP18 do. PLAN.md, "MAP19 'On Paper': the first
version, as decided"; the pass, its double, the registers and the pass desks
are the pass lab's (map PASS, tools/map_pass.py, src/zscript/pass.zs).

The rule (the lab's): through any portal of the game's the player lands at the
far side and a white double walks on through the wall behind the frame; from
then on it is at T(player), a turn, a shift and a change of height that change
only at a crossing. A register is signed when the double has stood on its
plate, at its height, for a second. Each register opens a steel door.

The building, its doors, frames, sealed rooms and glass, the fixed paradoxes,
the way out, the fights, the measure and the checks. Every register and every
pass desk goes through register() and pass_desk() below, which record them
(the measure uses them) and put the AjarPassRegister or AjarPassDesk thing
(pass.zs); a register opens its steel doors by their sector tag, register 9
raises the island's footbridge instead. The two laps (the link hall's and the
water tower's flight) are read off the frames' portal lines where those are
made, and the sealed gallery and the sealed stair are built to them. What a
register is called and what it says it opened: AjarPaper in map19.zs. The
smoke runs (PaperTest, map19.zs) find their places by the MapSpots put at the
end of this file (TEST_SPOTS).

Floors (each area at its own height, side by side in plan: no room over room):
the basement -256, the ground 0, the upper floor 256; the water tower's stair
-128, its sealed stair to -512.

Places, south to north (x east, y north; about 8000 x 5600):
  the gatehouse: the pass hall (the start; the brass frames; RED), the
    forecourt (open; RED's far side; the duty room behind glass, frame 101)
  the covered way (one-sided: longer going than coming) to the block
  the block, ground floor: the lobby (the porter's lodge, secret), the
    gallery (121), the archive (the stack behind glass, 102; the reading
    corridor, GREEN's far side), the canteen and kitchen, the link hall (105,
    106; the sealed gallery behind 106; the east strongroom, VIOLET), offices,
    the east lane (open) to the east yard (112, GREEN hung; four stone piers)
  the stair hall (BLUE's far side, 104; the hall with no stair behind glass)
    and the upper floor (the side room, 103; the drawing office, TEAL; the
    hall with no size; 122; the balcony over the pond court)
  the pond court (open; the pond, the island, the kiosk with YELLOW, the
    boathouse behind 113, the boat store bigger inside; ORANGE)
  the basement (BLUE; 123; the plasma rifle)
  the garden (open; the avenue, 109 and 110; the gazebo; 124)
  the tower yard (open; YELLOW's far side; the water tower, 107 and 108, its
    sealed stair; the tower's strongroom, PINK; 111)
  the night room (way_through: VIOLET and PINK's far sides)
The pass desks (DESK1 to DESK7, numbered in that order): the pass hall, the
  lobby, the link vestibule, the garden; the east yard, the pond court, the
  tower yard (2026-12-05: one in each court, by a wall, off its ways)

No PUZZLE: ten doors and nineteen frames are too many states. Instead this
module checks, when it is built, the facts the design rests on (MEASURE): the
stages open in order, each in one piece on foot; every court has a way in
with empty hands and a way out for a door; and the registers, by the rule's
geometry (rectangle arithmetic under quarter turns), among them that no
register is signed by a shift the player carries anyway before it can be
(BEFORE); the build fails if not.
"""
import heapq
import math
import os as _os

import ajarmap
import map_institute1 as I1
import map_clockdept as CD                    # MAP18's one-sided doorway sign (its SIGNPLATES are drawn by gfx.py)
from ajarmap import RED, GREEN, BLUE, YELLOW, VIOLET, PINK, TEAL, ORANGE, far_id, HOME
from map_institute1 import T, dress, tint, over, hang, LOOK
from map_institute1 import ZOMBIE, SERGEANT, IMP, DEMON, SPECTRE, CHAINGUNNER, KNIGHT, REVENANT, CACO
from map_institute1 import BARON, SOUL, MANCUBUS
from udmf import MONSTERS, Map, rect

# --- the laps (the pass lab: a lap is the distance between the two portal lines, the room and both
# recesses). LINK_LAP: how far one lap of the link hall (a Pair in 105 and 106, walked east into 106
# and out of 105) moves the double, east. STAIR_LAP: the same for the water tower's flight (a Pair in
# 107 and 108, walked down into 107 and out of 108): (along, down). Both are read off the frames'
# portal lines below, where those are made.
LINK_LAPS, STAIR_LAPS = 5, 3                 # the laps that sign registers 5 and 6
PLATE = 128                                  # a register's plate: a square this wide (the lab's)
TOL_Z = 16                                   # the double is on the plate if its feet are this near it (pass.zs: MAP19's own,
                                             # AjarPaper.PLATE_TOL; the lab's is 32)
MEANT_Z = 16                                 # ... and the answer meant puts it this near
REG_TOL = {10: 4}                            # ... but these registers' own (Room 13, 2026-12-02: AjarPaper.PlateTol in map19.zs)
RUN = 16.7                                   # the player running, units a tic (the test runs)

m = Map()
# MAP11's helpers draw on the map `m` of their own module: for as long as
# this file runs that is this map (put back at the end), as in MAP12 to MAP18.
_theirs, I1.m = I1.m, m
_cd, CD.m = CD.m, m                           # ... and MAP18's fit() draws on its module's `m`
if LOOK:
    import gfx_institute
    m.align |= gfx_institute.ALIGNED

G, U, B = 0, 256, -256                       # the ground, the upper floor, the basement
TOWER_FOOT = -128                            # the water tower's stair: its head is on the ground
MAPSPOT = 9001
REG_TAG = {n: 1900 + n for n in range(1, 8)}  # each register's steel door (sector tag)
REG_TAG[10] = 1910                           # ... and register 10's, Room 13 (round the corner; 8 and 9 open no steel door)
LODGE_TAG, BRIDGE_TAG = 1908, 1909           # the porter's lodge's door; the island's footbridge (register 9)
BRIDGE_RAIL = BRIDGE_TAG                     # line id: the pond's railing where the footbridge lands (pass.zs
                                             # takes it away when it raises the footbridge)
DESK_T, REGISTER_T = 20132, 20133           # AjarPassDesk, AjarPassRegister (src/zscript/pass.zs)
PLATE_F = dict(ftex="GATE3", light=232)      # a register's plate in the floor (the lab's)
DESK_F = dict(ftex="FLAT23", light=232)      # a pass desk (the lab's)
REG_SPOT, DESK_SPOT = 1950, 1970             # their tids: + the register's number; + the desk's
PROG, VIEW = 3000, 2900                      # MapSpots: the test run's program (map19.zs), the views
FENCE = 48                                   # no monster nearer than this to an odd face or a gate

PALE, MINT, PAPER, DIM, RUST, COLD, STEEL = 0xDCE8DC, 0xC8E0C8, 0xF0E4C8, 0xB0B8C8, 0xE8C8B0, 0xA8C0D8, 0xC8D0E0
GLASS = dict(mid="AJGLAS", midboth=True, blocking=True, blockhitscan=True, blockprojectiles=True)
TALL_GLASS = dict(GLASS, wrapmidtex=True)
RAIL = dict(mid="AJGRIL", midboth=True, blocking=True, dontpegbottom=True)


def P(x, y):
    return (round(x, 3), round(y, 3))


# === the walk: a graph of waypoints over convex areas (MAP18's, with heights that may slope) ========
class Walk:
    """Convex walkable pieces ("areas"), each at one height or sloping
    (stairs: `ramp` = (axis, c0, z0, c1, z1)), and points in them ("nodes"):
    the middle of every opening between two areas (it is in both), a point
    32 in front of every frame and far side. Two nodes of one area are
    joined by a straight line unless it passes through an obstacle grown by
    the player's radius. `link` is a way both ways (a steel door: `tag`, open
    or not); `arc` one way only: a drop, a turnstile, a one-sided doorway's
    face (`portal`: the angle it is walked through, for the tests)."""
    R = 16

    def __init__(self):
        self.areas = {}
        self.nodes = []
        self.links = []
        self.arcs = []
        self.portals = {}            # (node, node): the angle that walks through a portal from the first to the second
        self.sealed = set()          # areas nobody walks in: the rooms behind glass (for the checks)

    def area(self, name, shape, z, obst=(), ramp=None):
        assert name not in self.areas, name
        self.areas[name] = dict(box=tuple(shape), z=z, obst=[tuple(o) for o in obst], ramp=ramp)

    def z_at(self, name, x, y):
        a = self.areas[name]
        if not a["ramp"]:
            return a["z"]
        axis, c0, z0, c1, z1 = a["ramp"]
        c = x if axis == "x" else y
        t = min(1, max(0, (c - c0) / (c1 - c0)))
        return z0 + (z1 - z0) * t

    def node(self, x, y, label, *areas):
        self.nodes.append(dict(x=x, y=y, label=label, areas=set(areas)))
        return len(self.nodes) - 1

    def link(self, i, j, cost, tag=0):
        self.links.append((i, j, cost, tag))

    def arc(self, i, j, cost, portal=None, kind="walk"):
        """One way only, from node i to node j. `kind`: walk, drop,
        turnstile, squeeze, portal (a one-sided doorway's face or a gate)."""
        self.arcs.append((i, j, cost, "portal" if portal is not None else kind))
        if portal is not None:
            self.portals[i, j] = portal

    @staticmethod
    def crosses(p, q, r):
        t0, t1 = 0.0, 1.0
        dx, dy = q[0] - p[0], q[1] - p[1]
        for pp, qq in ((-dx, p[0] - r[0]), (dx, r[2] - p[0]), (-dy, p[1] - r[1]), (dy, r[3] - p[1])):
            if pp == 0:
                if qq <= 0:
                    return False
            else:
                t = qq / pp
                if pp < 0:
                    t0 = max(t0, t)
                else:
                    t1 = min(t1, t)
        return t1 - t0 > 1e-9

    def graph(self):
        """Adjacency: node -> [(node, cost, kind, tag)], kind 'walk', 'door'
        (a steel door: tag), 'drop', 'turnstile', 'squeeze', 'portal'."""
        if hasattr(self, "_adj"):
            return self._adj
        for n in self.nodes:                                  # a node may name an area declared after it
            for a in n["areas"]:
                assert a in self.areas, (n["label"], a)
        for name, a in self.areas.items():                  # the corners round each obstacle
            if name in self.sealed:
                continue
            box = a["box"]
            for r in a["obst"]:
                g = self.R + 8
                for x, y in ((r[0] - g, r[1] - g), (r[0] - g, r[3] + g), (r[2] + g, r[1] - g), (r[2] + g, r[3] + g)):
                    free = all(not (o[0] - self.R < x < o[2] + self.R and o[1] - self.R < y < o[3] + self.R) for o in a["obst"])
                    if box[0] + self.R < x < box[2] - self.R and box[1] + self.R < y < box[3] - self.R and free:
                        self.node(x, y, f"{name} corner", name)
        adj = {i: [] for i in range(len(self.nodes))}
        members = {}
        for i, n in enumerate(self.nodes):
            for a in n["areas"]:
                members.setdefault(a, []).append(i)
        for name, idx in members.items():
            boxes = [(r[0] - self.R, r[1] - self.R, r[2] + self.R, r[3] + self.R) for r in self.areas[name]["obst"]]
            for k, i in enumerate(idx):
                for j in idx[k + 1:]:
                    p, q = self.nodes[i], self.nodes[j]
                    p, q = (p["x"], p["y"]), (q["x"], q["y"])
                    if any(self.crosses(p, q, b) for b in boxes):
                        continue
                    d = math.hypot(q[0] - p[0], q[1] - p[1])
                    adj[i].append((j, d, "walk", 0))
                    adj[j].append((i, d, "walk", 0))
        for i, j, c, tag in self.links:
            kind = "door" if tag else "walk"
            adj[i].append((j, c, kind, tag))
            adj[j].append((i, c, kind, tag))
        for i, j, c, kind in self.arcs:
            adj[i].append((j, c, kind, 0))
        radj = {i: [] for i in adj}
        for i, out in adj.items():
            for j, c, kind, tag in out:
                radj[j].append((i, c, kind, tag))
        self._adj, self._radj = adj, radj
        return adj

    def dijkstra(self, src, opened=None, reverse=False, portals=True):
        """Shortest ways from src (to src: `reverse`). `opened`: the steel
        doors' tags that are open (None: all of them); `portals`: whether the
        building's own portals may be walked through."""
        adj = self._radj if reverse else self.graph()
        dist, prev = {src: 0.0}, {src: None}
        todo = [(0.0, src)]
        while todo:
            d, i = heapq.heappop(todo)
            if d > dist[i]:
                continue
            for j, c, kind, tag in adj[i]:
                if kind == "door" and opened is not None and tag not in opened:
                    continue
                if kind == "portal" and not portals:
                    continue
                if d + c < dist.get(j, 1e18):
                    dist[j] = d + c
                    prev[j] = i
                    heapq.heappush(todo, (d + c, j))
        return dist, prev

    @staticmethod
    def path(prev, j):
        out = []
        while j is not None:
            out.append(j)
            j = prev[j]
        return out[::-1]


W = Walk()
FRAMES = {}         # line id -> the frame's portal end (see port())
FARS = {}           # colour -> the far side's portal end
PORTS = {}          # name -> a portal end: dict(c, inn, z, node, name)
CROSS = []          # the building's own crossings: (name, from end, to end)
REGISTERS = {}      # n -> dict(name, box, z, opens, centre)
DESKS = []          # (x1, y1, x2, y2): the pass desks
DESK_AREA = []      # ... and the walk area each stands in
ODD_LINES = []      # (a, b): every odd face and gate
SIGNPLATES = CD.SIGNPLATES                    # MAP18's dict: the pictograms are drawn under MAP18's names (AJIY3nn)
SIGNS = I1.SIGNS                              # MAP11's: the words over ways and on plates (AJIS3nn)


def angle_of(v):
    return round(math.degrees(math.atan2(v[1], v[0]))) % 360


def front(a, b, out, d=32):
    return ((a[0] + b[0]) / 2 - out[0] * d, (a[1] + b[1]) / 2 - out[1] * d)


def port(name, a, b, out, z, node, depth=ajarmap.DEPTH, inn=None):
    """A portal end: its line is a-b moved `depth` along `out`; what crosses
    it going in moves along `inn` (default `out`) and comes out of another
    end going against that end's `inn`."""
    c = ((a[0] + b[0]) / 2 + out[0] * depth, (a[1] + b[1]) / 2 + out[1] * depth)
    PORTS[name] = dict(c=c, inn=tuple(inn or out), z=z, node=node, name=name)
    return PORTS[name]


# === the rule's geometry: what a crossing does to where the double is =====================================
def rot(k, v):
    x, y = v
    return ((x, y), (-y, x), (-x, -y), (y, -x))[k % 4]


class Tf:
    """p -> rot(k, p) + t and z -> z + dz: what a crossing does to where
    things are (quarter turns only: every portal here is square to x or y)."""
    def __init__(self, k=0, t=(0, 0), dz=0):
        self.k, self.t, self.dz = k % 4, t, dz

    def __call__(self, p):
        q = rot(self.k, p)
        return (q[0] + self.t[0], q[1] + self.t[1])

    def __matmul__(self, o):                                  # self after o
        q = rot(self.k, o.t)
        return Tf(self.k + o.k, (q[0] + self.t[0], q[1] + self.t[1]), self.dz + o.dz)

    def inv(self):
        q = rot(-self.k, self.t)
        return Tf(-self.k, (-q[0], -q[1]), -self.dz)

    def box(self, r):
        a, b = self((r[0], r[1])), self((r[2], r[3]))
        return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))


def ends(e):
    """A portal end's line as udmf writes it (v1, v2): the front side is the
    sector declared first (the recess; the room beyond an odd face; the
    plain room at a mouth) and polygons are clockwise, so the front is on
    the right of v1 -> v2; `inn` points from the front to the back."""
    d = (e["inn"][1] * 32, -e["inn"][0] * 32)
    c = e["c"]
    return (c[0] - d[0], c[1] - d[1]), (c[0] + d[0], c[1] + d[1])


def quarter(v):
    return round(math.degrees(math.atan2(v[1], v[0])) / 90) % 4


def crossing(S, D):
    """In through the portal end S, out of D: the engine's rule for a line
    portal (Line_SetPortal type 1): a point p at S's line comes out at
    D.v2 + R(p - S.v1), R the turn that lays S's line on D's reversed; the
    height by the two floors (the portals are aligned to the floor)."""
    s1, s2 = ends(S)
    d1, d2 = ends(D)
    k = quarter((d1[0] - d2[0], d1[1] - d2[1])) - quarter((s2[0] - s1[0], s2[1] - s1[1]))
    q = rot(k, s1)
    return Tf(k, (d2[0] - q[0], d2[1] - q[1]), D["z"] - S["z"])


# === the look: each area its own walls, floor, ceiling and light =====================================
def look(wall, ftex, ctex, light, ceil, color=None):
    return dict(ceil=ceil, light=light, color=tint(color), **dress(wall=wall, ftex=ftex, ctex=ctex))


SKY = "F_SKY1"


def sky(wall, ftex, light, ceil):
    d = look(wall, ftex, "KC", light, ceil)
    d["ctex"] = SKY
    return d


fit = CD.fit                                  # MAP18's rooms with furniture and holes (they draw on `m`: see below)
grid = CD.grid
RUNNER = CD.RUNNER


def block(height, top="BT", side=None):
    """A bench, a desk, a table, `height` over the floor of the room it is
    put in (MAP18's block(): fit() adds the room's floor)."""
    d = I1.box(height, top, side)
    d["up"] = d.pop("floor")
    return d


def solid(part, top):                        # to the ceiling: a pillar, a stack, a tank
    return dict(floor=top, **dress(side=part))


def room(box, z, look_, features=(), holes=(), obst=(), name=None, sealed=False):
    """A rectangular room: its sectors (fit) and, with `name`, its walk area
    (obstacles: every feature whose floor is more than a step over the
    room's, and the given `obst`)."""
    fit(box, list(features), holes=list(holes), floor=z, **look_)
    if name:
        ob = [r for r, d in features if d.get("up", 0) > 24 or d.get("floor", z) > z + 24] + list(obst)
        W.area(name, box, z, obst=ob)
        if sealed:
            W.sealed.add(name)


def gap(a, b, out, z, near, far_part, A, B_, thick=64, color=None):
    """An open way `thick` through a wall from the area A to the area B_; a-b
    its mouth on A's side. The walk's node is its middle."""
    ajarmap.opening(m, a, b, out, z, thick=thick, color=tint(color))
    over(a, b, near)
    over(*I1._far(a, b, out, thick), far_part)
    c = ((a[0] + b[0]) / 2 + out[0] * thick / 2, (a[1] + b[1]) / 2 + out[1] * thick / 2)
    i = W.node(c[0], c[1], f"{A}/{B_}", A, B_)
    return i


def joint(a, b, A, B_):
    """Two areas side by side along the wall piece a-b, open between them."""
    return W.node((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, f"{A}/{B_}", A, B_)


def frame(a, b, out, n, z, area, color=None):
    ajarmap.recess(m, a, b, out, z, n, far_id(RED), color=tint(color))
    f = front(a, b, out)
    node = W.node(f[0], f[1], f"frame {n}", area)
    FRAMES[n] = port(f"frame {n}", a, b, out, z, node)
    FRAMES[n]["mouth"] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return FRAMES[n]


def far(a, b, out, colour, z, area, color=None):
    ajarmap.recess(m, a, b, out, z, far_id(colour), 101, far_colour=colour, color=tint(color))
    f = front(a, b, out)
    node = W.node(f[0], f[1], f"far side {ajarmap.NAMES[colour]}", area) if area else None
    FARS[colour] = port(f"far {ajarmap.NAMES[colour]}", a, b, out, z, node)
    FARS[colour]["mouth"] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return FARS[colour]


def fixed(n, a1, a2, a_out, a_z, A, b1, b2, b_out, b_z, B_, trim=None):
    """Fixed doorway n (ajarmap.doorway): a crossing each way."""
    ajarmap.doorway(m, n, a1, a2, a_out, a_z, b1, b2, b_out, b_z, trim=trim)
    fa, fb = front(a1, a2, a_out), front(b1, b2, b_out)
    i, j = W.node(fa[0], fa[1], f"doorway {n}a", A), W.node(fb[0], fb[1], f"doorway {n}b", B_)
    pa = port(f"doorway {n}a", a1, a2, a_out, a_z, i)
    pb = port(f"doorway {n}b", b1, b2, b_out, b_z, j)
    W.arc(i, j, 32, portal=angle_of(a_out))
    W.arc(j, i, 32, portal=angle_of(b_out))
    CROSS.append((f"fixed doorway {n} ({A} to {B_})", pa, pb))
    CROSS.append((f"fixed doorway {n} ({B_} to {A})", pb, pa))
    return i, j


def glass(box, lines, sill=16, top=144, z=0):
    """A pane through a wall: the sector `box` (sill to top over `z`), glass
    on each of `lines`."""
    m.sector(rect(*box), floor=z + sill, ceil=z + top, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    for p, q in lines:
        m.line(p, q, **GLASS)


def pane_x(x1, x2, y1, y2, z=0, sill=16, top=144):
    """A pane in a wall running east-west (x1..x2), y1..y2 its thickness."""
    glass((x1, y1, x2, y2), [((x1, y1), (x2, y1)), ((x1, y2), (x2, y2))], sill, top, z)


def pane_y(y1, y2, x1, x2, z=0, sill=16, top=144):
    """A pane in a wall running north-south (y1..y2), x1..x2 its thickness."""
    glass((x1, y1, x2, y2), [((x1, y1), (x1, y2)), ((x2, y1), (x2, y2))], sill, top, z)


STEEL_DOORS = []    # (node a, node b, tag)


def steel_door(a, b, out, z, tag, A, B_, thick=64, near=None, far_part=None):
    """A register's steel door (ajarmap.steel), opened by its register (phase
    2) or by the test script (Door_Open on `tag`): a walk link that needs it."""
    ajarmap.steel(m, a, b, out, z, tag, thick=thick)
    if near:
        over(a, b, near)
    if far_part:
        over(*I1._far(a, b, out, thick), far_part)
    pa = (((a[0] + b[0]) / 2 - out[0] * 24), ((a[1] + b[1]) / 2 - out[1] * 24))
    pb = (((a[0] + b[0]) / 2 + out[0] * (thick + 24)), ((a[1] + b[1]) / 2 + out[1] * (thick + 24)))
    i, j = W.node(*pa, f"steel {tag} ({A})", A), W.node(*pb, f"steel {tag} ({B_})", B_)
    W.link(i, j, thick + 48, tag=tag)
    STEEL_DOORS.append((i, j, tag))
    return i, j


def squeeze(a, b, out, z, A, B_, near=None, far_part=None, thick=64):
    """A hole too small for a door (ajarmap.squeeze, 48 wide): empty hands
    only, both ways."""
    ajarmap.squeeze(m, a, b, out, z, thick=thick)
    if near:
        over(a, b, near)
    if far_part:
        over(*I1._far(a, b, out, thick), far_part)
    pa = ((a[0] + b[0]) / 2 - out[0] * 24, (a[1] + b[1]) / 2 - out[1] * 24)
    pb = ((a[0] + b[0]) / 2 + out[0] * (thick + 24), (a[1] + b[1]) / 2 + out[1] * (thick + 24))
    i, j = W.node(*pa, f"squeeze ({A})", A), W.node(*pb, f"squeeze ({B_})", B_)
    W.arc(i, j, thick + 48, kind="squeeze")
    W.arc(j, i, thick + 48, kind="squeeze")
    return i, j


def turnstile(a, b, out, z, A, B_, near=None, far_part=None, thick=64):
    """A way out only, wide enough for a door: a-b (64 wide) its mouth on
    A's side, `out` towards B_. Two steps up (16, then 40) and a drop of 40
    on B_'s side: nobody climbs back (nojump; a step is 24 at most)."""
    h = thick // 2
    c, d = (a[0] + out[0] * h, a[1] + out[1] * h), (b[0] + out[0] * h, b[1] + out[1] * h)
    e, f = (a[0] + out[0] * thick, a[1] + out[1] * thick), (b[0] + out[0] * thick, b[1] + out[1] * thick)
    trim = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector([a, b, d, c], floor=z + 16, ceil=z + 128, light=170, **trim)
    m.sector([c, d, f, e], floor=z + 40, ceil=z + 128, light=170, **trim)
    if near:
        over(a, b, near)
    if far_part:
        over(e, f, far_part)
    pa = ((a[0] + b[0]) / 2 - out[0] * 24, (a[1] + b[1]) / 2 - out[1] * 24)
    pb = ((a[0] + b[0]) / 2 + out[0] * (thick + 32), (a[1] + b[1]) / 2 + out[1] * (thick + 32))
    i, j = W.node(*pa, f"turnstile ({A})", A), W.node(*pb, f"turnstile ({B_})", B_)
    W.arc(i, j, thick + 56, kind="turnstile")
    return i, j


def fence(*points):
    """A blockmonsters line along `points` (a polyline on sector edges)."""
    for p, q in zip(points, points[1:]):
        m.line(p, q, blockmonsters=True)


def gate(m1, m2, out, z, line_id, target, part, area, name):
    """The far end of a one-sided doorway's odd face (MAP18's gate()): a
    16-deep recess with a portal at its back, fixed from the start; what
    walks in here comes out of `target`."""
    D, S = ajarmap.DEPTH, ajarmap.STUB
    b1, b2 = (m1[0] + out[0] * D, m1[1] + out[1] * D), (m2[0] + out[0] * D, m2[1] + out[1] * D)
    c1, c2 = (b1[0] + out[0] * S, b1[1] + out[1] * S), (b2[0] + out[0] * S, b2[1] + out[1] * S)
    trim = dict(wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector([m1, m2, b2, b1], floor=z, ceil=z + ajarmap.DOOR_H, light=176, **trim)
    m.sector([b1, b2, c2, c1], floor=z, ceil=z + ajarmap.DOOR_H, light=96, **trim)
    m.line(b1, b2, id=line_id, special=156, args=(target, 0, 1, 1))
    over(m1, m2, part)
    ODD_LINES.append((b1, b2))
    f = front(m1, m2, out, 8)
    node = W.node(f[0], f[1], name, area)
    return port(name, m1, m2, out, z, node)


def oneway(a, b, out, z, line_id, target, near, far_part, area_face, area_mouth, name, *, thick=16, mouth_id=0):
    """A one-sided doorway (ajarmap.oneside, blind): a-b its plain mouth in
    the wall `near`; its odd face `thick` further `out`, in the wall
    `far_part` of the room it faces. Returns its two portal ends (the odd
    face, walked into against `out`; the mouth, as a target)."""
    ajarmap.oneside(m, a, b, out, z, line_id, target, thick=thick, mouth_id=mouth_id, blind=True)
    c, d = I1._far(a, b, out, thick)
    over(a, b, near)
    over(c, d, far_part)
    ODD_LINES.append((c, d))
    fo = ((c[0] + d[0]) / 2 + out[0] * 32, (c[1] + d[1]) / 2 + out[1] * 32)
    fm = ((a[0] + b[0]) / 2 - out[0] * 8, (a[1] + b[1]) / 2 - out[1] * 8)
    face = port(f"{name}'s odd face", a, b, out, z, W.node(*fo, f"{name}'s odd face", area_face), depth=thick,
                inn=(-out[0], -out[1]))
    mouth = port(f"{name}'s mouth", a, b, out, z, W.node(*fm, f"{name}'s mouth", area_mouth), depth=0)
    W.arc(mouth["node"], face["node"], thick + 16)            # from the plain side: a plain walk
    return face, mouth


def os_sign(a, b, look_out, part, ceil):
    """MAP18's sign of an odd face (map_clockdept.sign): the pictogram of a
    way that does not lead back, on the wall piece a-b (64 long) beside it."""
    if not LOOK:
        return
    h = gfx_institute.HEIGHT.get(part, 256)
    reps = -(-ceil // h)
    key = (LOOK, part, I1._shift(a, b, look_out), ceil - CD.SIGN_TOP, reps)
    m.cut(a, b)
    m.line(a, b, mid=SIGNPLATES.setdefault(key, f"AJIY{LOOK}{len(SIGNPLATES):02d}"), exact=True)


PLAQUES = []        # (a, b, words): for the views and the write-up
# Room 13's two plaques (2026-12-02) are named apart from MAP11's SIGNS: a name there is its place in that dict, and
# MAP21 (map_longrun), built after this map, numbers its own signs on after it; two more here would rename all of
# MAP21's. gfx.py draws these as it draws SIGNS (gfx_institute.sign).
OWN_SIGNS = {}


def plaque(a, b, look_out, part, words, z=0, niche=8, high=128, top=84, own=False):
    """A sign with `words` on the wall piece a-b (64, 128 or 192 long) of a
    room whose wall is `part`, seen looking `look_out`: a niche `niche` deep
    and `high` high in the wall, its back wall the room's wall with a plate
    on it (gfx_institute.sign, MAP11's names over ways), the plate's top
    `top` over the floor. The wall goes on over the niche. `own`: its
    picture is one of OWN_SIGNS (AJIZ...), not of MAP11's SIGNS."""
    PLAQUES.append((a, b, words))
    if not LOOK:
        return
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    assert len(words) * 6 + 5 <= w, (words, w)
    c, d = (a[0] + look_out[0] * niche, a[1] + look_out[1] * niche), (b[0] + look_out[0] * niche, b[1] + look_out[1] * niche)
    m.sector([a, b, d, c], floor=z, ceil=z + high, light=200, **dress(wall=part, ftex="FC", ctex="KC"))
    over(a, b, part)
    h = gfx_institute.HEIGHT.get(part, 256)
    y = high - top                                            # the plate's top row (the wall hung from the niche's top)
    oh = h - 15 - y
    assert 0 <= y <= h - 11 and top + h > high, (words, y)
    key = (LOOK, part, words, I1._shift(c, d, look_out), w, oh)
    if own:
        m.line(c, d, mid=OWN_SIGNS.setdefault(key, f"AJIZ{LOOK}{len(OWN_SIGNS):02d}"), exact=True)
    else:
        m.line(c, d, mid=SIGNS.setdefault(key, f"AJIS{LOOK}{len(SIGNS):02d}"), exact=True)


def register(n, name, box, z, opens, bridge=0):
    """A register (AjarPassRegister): its plate `box` at height z (the room
    draws it: plate() among its features); signed, it opens
    the steel doors tagged `opens`, and with `bridge` raises the footbridge
    of that tag (pass.zs)."""
    c = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
    assert box[2] - box[0] == PLATE and box[3] - box[1] == PLATE, (n, box)
    REGISTERS[n] = dict(name=name, box=box, z=z, opens=opens, centre=c, bridge=bridge)
    m.thing(c[0], c[1], REGISTER_T, id=REG_SPOT + n, args=(PLATE // 2, PLATE // 2, opens, n, bridge))


def plate_box(c):
    return (c[0] - PLATE // 2, c[1] - PLATE // 2, c[0] + PLATE // 2, c[1] + PLATE // 2)


def plate(c, **more):
    """A register's plate as a room's feature: plate_box(c) and PLATE_F, the
    flat's tiles laid from the plate's own corner (a flat is laid from the
    map's origin, and a plate stands where its frame's axis puts it, on no
    grid: uncorrected, the pattern is cut off at the plate's edges)."""
    box = plate_box(c)
    return (box, dict(PLATE_F, raw=dict(xpanningfloor=float(-box[0] % 64), ypanningfloor=float(box[3] % 64)), **more))


def pass_desk(box, area):
    """A pass desk (AjarPassDesk) on the floor `box` of the walk area `area`
    (the room draws it: DESK_F among its features): the player on it has his
    pass stamped, T reset. Numbered in the order made (the tests name them)."""
    DESKS.append(box)
    DESK_AREA.append(area)
    m.thing((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, DESK_T, id=DESK_SPOT + len(DESKS),
            args=((box[2] - box[0]) // 2, (box[3] - box[1]) // 2))


def things(kind, *spots, angle=0):
    for x, y in spots:
        m.thing(x, y, kind, angle=angle)


# =================================================================================================
# THE GATEHOUSE (stage 1): the pass hall, the forecourt, the duty room; the night room apart
# =================================================================================================
ENTR = look("LB", "FL", "KL", 210, 256, PALE)
PH = (512, 256, 1280, 768)
ph_pillars = [(640, 352, 704, 416), (1088, 352, 1152, 416), (640, 608, 704, 672), (1088, 608, 1152, 672)]
DESK1 = (960, 672, 1088, 736)
room(PH, G, ENTR, grid(PH, 2, 2, 236, 96) + [(r, solid("PI", 256)) for r in ph_pillars] + [(DESK1, DESK_F)], name="passhall")
hang((832, 256), (960, 256), "ST")                                          # the street doors, behind the start
hang((640, 768), (768, 768), "NB")                                          # notices
START = W.node(896, 352, "the start", "passhall")
# the way out: two brass frames across the hall, VIOLET and PINK's far sides in the night room
ajarmap.brass_pair(m, (512, 480), (512, 544), (1280, 480), (1280, 544), G, VIOLET, PINK)
for name_, a, b, out in (("brass west", (512, 480), (512, 544), (-1, 0)), ("brass east", (1280, 480), (1280, 544), (1, 0))):
    f = front(a, b, out)
    FRAMES[190 if out[0] < 0 else 191] = port(name_, a, b, out, G, W.node(f[0], f[1], name_, "passhall"))
NR = (64, 288)                                                              # the night room: (x, y) of its south-west corner
NIGHT = 128                                                                 # its floor (every standable floor is a multiple of 128 but the
                                                                            # link hall's: see LINK_Z)
ajarmap.way_through(m, NR[0], NR[1], VIOLET, PINK, floor=NIGHT)
W.area("nightroom", (NR[0], NR[1], NR[0] + 320, NR[1] + 256), NIGHT)
for colour, x, out in ((VIOLET, NR[0], (-1, 0)), (PINK, NR[0] + 320, (1, 0))):
    a, b = (x, NR[1] + 96), (x, NR[1] + 160)
    f = front(a, b, out)
    FARS[colour] = port(f"far {ajarmap.NAMES[colour]}", a, b, out, NIGHT, W.node(f[0], f[1], f"far side {ajarmap.NAMES[colour]}", "nightroom"))
# its way out on foot: a hole in its north wall, a drop into a passage to the pass hall
m.sector(rect(192, 544, 256, 560), floor=NIGHT, ceil=NIGHT + 96, light=150, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
room((192, 560, 448, 704), G, look("PU", "FP", "KP", 150, 128, COLD), name="nightway")
W.arc(W.node(224, 528, "the night room's hole", "nightroom"), W.node(224, 584, "the drop", "nightway"), 56, kind="drop")
gap((512, 640), (512, 704), (-1, 0), G, "LB", "PU", "passhall", "nightway")
pass_desk(DESK1, "passhall")

# --- the forecourt: open; RED's far side straight across from the duty room's frame 101 -------------
FC = (704, 832, 1280, 2048)
OPEN = sky("LB", "FL", 224, 320)
# the duty room stands 64 up, and so do frame 101 and its door, on a dais along the forecourt's west
# wall (two steps): RED in 102 would otherwise put the double on register 2 from the duty room's floor
# (it is at RED's far side's height there; at 64 it is not, by more than the register's 32)
DUTY_Z = 64
DAIS = (704, 1312, 784, 1664)
room(FC, G, OPEN, [((768, 896, 1216, 1984), dict(ftex=T("FC") if LOOK else "AJFLOOR")),
                   (DAIS, dict(floor=DUTY_Z, **dress(side="SR", ftex="GT"))),
                   ((784, 1312, 816, 1664), dict(floor=40, **dress(side="SR", ftex="GT"))),
                   ((816, 1312, 848, 1664), dict(floor=16, **dress(side="SR", ftex="GT")))],
     name="forecourt", obst=[(704, 1312, 848, 1664)])
W.area("dais", DAIS, DUTY_Z)
W.link(W.node(800, 1456, "the dais's steps", "dais"), W.node(864, 1456, "the dais's steps", "forecourt"), 64)
PH_N = gap((832, 768), (960, 768), (0, 1), G, "LB", "LB", "passhall", "forecourt")
frame((704, 1376), (704, 1440), (-1, 0), 101, DUTY_Z, "dais")
far((1280, 1376), (1280, 1440), (1, 0), RED, G, "forecourt")
# the duty room, sealed: glass either side of 101, its own steel door (register 1's), the chaingun
DR = (256, 1152, 624, 1664)
REG1_C = (DR[2] - 128, 1408)                                                # 128 in from the duty room's glass wall, on 101's axis
room(DR, DUTY_Z, look("CK", "FC", "KC", 176, DUTY_Z + 160, PAPER), [((256, 1152, 320, 1664), block(48, "UT", "US")), plate(REG1_C)], name="dutyroom",
     sealed=True)
pane_y(1216, 1344, 624, 704, sill=48, top=208)
pane_y(1472, 1568, 624, 704, sill=48, top=208)
steel_door((704, 1600), (704, 1664), (-1, 0), DUTY_Z, REG_TAG[1], "dais", "dutyroom", thick=80)
register(1, "the duty room", plate_box(REG1_C), DUTY_Z, REG_TAG[1])
plaque((704, 1728), (704, 1856), (-1, 0), "LB", "REGISTER 1 DUTY ROOM")
# the barrier: register 1's steel door in the forecourt's north wall, to the covered way

# =================================================================================================
# THE COVERED WAY (stage 2's way in): longer going than coming
# =================================================================================================
# A real corridor from the barrier north to the lobby. Going north its
# one-sided doorway's odd face (facing south) sends the player into X, a plain
# straight corridor 768 long elsewhere with the same heading, whose far end
# puts them out of the doorway's plain mouth heading north. Coming south is a
# plain walk. The double goes straight up the real corridor (the porter's lodge).
ODD_CW, X_IN, X_OUT, MOUTH_CW = 1871, 1873, 1874, 1872
CWL = look("CO", "FC", "KC", 170, 192, MINT)
CW_X = (896, 1088)
CW_ODD_Y, CW_MOUTH_Y = 2224, 2240
for box in ((896, 2112, 1088, 2176), (896, 2176, 1088, CW_ODD_Y), (896, CW_MOUTH_Y, 1088, 2272), (896, 2272, 1088, 2560)):
    m.sector(rect(*box), **dict(CWL, floor=G))
W.area("cwsouth", (896, 2112, 1088, CW_ODD_Y), G)
W.area("cwnorth", (896, CW_MOUTH_Y, 1088, 2560), G)
steel_door((960, 2048), (1024, 2048), (0, 1), G, REG_TAG[1], "forecourt", "cwsouth", thick=64)
CW_FACE, CW_MOUTH = oneway((960, CW_MOUTH_Y), (1024, CW_MOUTH_Y), (0, -1), G, ODD_CW, X_IN, "CO", "CO", "cwsouth",
                           "cwnorth", "the covered way", mouth_id=MOUTH_CW)
fence((896, 2176), (1088, 2176))             # 48 from the odd face
fence((896, 2272), (1088, 2272))             # 48 from it on the mouth's side
for a, b in (((896, CW_ODD_Y), (960, CW_ODD_Y)), ((1024, CW_ODD_Y), (1088, CW_ODD_Y))):
    os_sign(a, b, (0, 1), "CO", 192)
# X: the stretch, in free ground between the forecourt and the garden, heading north
XL = look("CO", "FC", "KC", 150, 192, MINT)
XB = (1408, 1216, 1504, 1984)
for box in ((1408, 1216, 1504, 1264), (1408, 1264, 1504, 1936), (1408, 1936, 1504, 1984)):
    fit(box, [((box[0], 1568, box[2], 1632), dict(light=196))] if box[1] == 1264 else [], **dict(XL, floor=G))
W.area("stretch", XB, G)
X_IN_P = gate((1424, 1216), (1488, 1216), (0, -1), G, X_IN, ODD_CW, "CO", "stretch", "the stretch's way in")
X_OUT_P = gate((1424, 1984), (1488, 1984), (0, 1), G, X_OUT, MOUTH_CW, "CO", "stretch", "the stretch's way out")
fence((1408, 1264), (1504, 1264))
fence((1408, 1936), (1504, 1936))
W.arc(CW_FACE["node"], X_IN_P["node"], 32, portal=90)        # north into the odd face: into the stretch
W.arc(X_IN_P["node"], CW_FACE["node"], 32, portal=270)       # back out of its way in: out of the odd face, south
W.arc(X_OUT_P["node"], CW_MOUTH["node"], 32, portal=90)      # out of its way out: out of the mouth, north
CROSS.append(("the covered way's odd face (into the stretch)", CW_FACE, X_IN_P))
CROSS.append(("the stretch's way in (out of the odd face)", X_IN_P, CW_FACE))
CROSS.append(("the stretch's way out (out of the mouth)", X_OUT_P, CW_MOUTH))
CW_SOUTH = W.node(992, 2140, "the covered way, south (tests)", "cwsouth")
CW_NORTH = W.node(992, 2300, "the covered way, north (tests)", "cwnorth")

# =================================================================================================
# THE BLOCK, GROUND FLOOR (stage 2)
# =================================================================================================
# --- the lobby, the porter's lodge (secret) -------------------------------------------------------
LO = (640, 2560, 1408, 3200)
LODGE = (896, 2976, 1088, 3168)
lo_pillars = [(768, 2816, 832, 2880), (1216, 2816, 1280, 2880)]
DESK2 = (1152, 2592, 1280, 2656)
room(LO, G, look("LB", "FL", "KL", 205, 256, PALE), grid(LO, 2, 2, 230, 96) + [(r, solid("PI", 256)) for r in lo_pillars] + [(DESK2, DESK_F)],
     holes=[LODGE], name="lobby", obst=[LODGE])
joint((896, 2560), (1088, 2560), "cwnorth", "lobby")
LODGE_IN = (912, 2992, 1072, 3152)
# the lodge's plate: where the double stands when the player has just come out of the covered way
# (48 north of its mouth): the odd face and the stretch's way out shift it north by the stretch's length
CW_OUT_AT = (992, CW_MOUTH_Y + 48)
REG8_C = crossing(CW_FACE, X_IN_P).inv()(crossing(X_OUT_P, CW_MOUTH).inv()(CW_OUT_AT))
room(LODGE_IN, G, look("CK", "FC", "KC", 190, 128, PAPER), [plate(REG8_C, special=1024)], name="lodge",
     sealed=True)
register(8, "the porter's lodge", plate_box(REG8_C), G, LODGE_TAG)
for box in ((896, 2976, 1088, 2992), (896, 2992, 912, 3152), (1072, 2992, 1088, 3152), (896, 3152, 960, 3168), (1024, 3152, 1088, 3168)):
    m.sector(rect(*box), floor=G, ceil=128, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for p, q in (((896, 2976), (1088, 2976)), ((896, 2976), (896, 3168)), ((1088, 2976), (1088, 3168)), ((896, 3168), (960, 3168)),
             ((1024, 3168), (1088, 3168)), ((912, 2992), (1072, 2992)), ((912, 2992), (912, 3152)), ((1072, 2992), (1072, 3152)),
             ((912, 3152), (960, 3152)), ((1024, 3152), (1072, 3152))):
    m.line(p, q, **GLASS)
ajarmap.steel(m, (960, 3168), (1024, 3168), (0, -1), G, LODGE_TAG, thick=16)
pass_desk(DESK2, "lobby")

# --- the gallery (the spine) ------------------------------------------------------------------------
GA = (640, 3200, 2944, 3392)
room(GA, G, look("CO", "FC", "KC", 190, 256, MINT), [((x, 3200, x + 64, 3392), dict(light=225)) for x in range(768, 2944, 384)],
     name="gallery")
joint((640, 3200), (896, 3200), "lobby", "gallery")
joint((1088, 3200), (1408, 3200), "lobby", "gallery")
frame((640, 3264), (640, 3328), (-1, 0), 121, G, "gallery")

# --- the archive: the vestibule, the stack (sealed), the reading corridor ---------------------------
VE = (1472, 2560, 1728, 2816)
# frame 102 and the stack behind it stand STACK_Z up, the frame on a low dais along the vestibule's east wall (one
# step, as frame 101 on the duty room's): GREEN in 102 carries that change of height, and with this level's
# registers' tolerance of 16 (TOL_Z) it puts the double on no plate from where the player goes on with it hung
# (2026-11-24: at the same height, the upper corridor beyond the grand stair's head put it on register 4's plate
# and signed it by accident, and two patches upstairs on register 3's). Under the lab's 32 only 97 and more up or
# down separated it, and there the stack's floor edge or the corridor's hid the double; 23 is the clean height
# nearest 32 (24 to 40: RED in 102 into its far side signed register 2 from the duty room's floor at 64; 16 and
# under: the leaks upstairs again). The answer meant is the same: the player in the reading corridor at 0, the
# double in the stack at STACK_Z, seen whole through the glass.
STACK_Z = 23
VDAIS = (1632, 2624, 1728, 2752)
V_RISES = -(-STACK_Z // 24)                                                 # steps of 24 at most, the dais the last
V_STEP = 24
V_FOOT = VDAIS[0] - (V_RISES - 1) * V_STEP
v_steps = [((V_FOOT + i * V_STEP, VDAIS[1], V_FOOT + (i + 1) * V_STEP, VDAIS[3]),
            dict(floor=round(STACK_Z * (i + 1) / V_RISES), **dress(side="SR", ftex="GT"))) for i in range(V_RISES - 1)]
room(VE, G, look("AR", "FR", "KA", 170, 256, DIM), [(VDAIS, dict(floor=STACK_Z, **dress(side="SR", ftex="GT")))] + v_steps,
     name="vestibule", obst=[(V_FOOT, VDAIS[1], VDAIS[2], VDAIS[3])])
W.area("vdais", VDAIS, STACK_Z)
W.link(W.node(VDAIS[0] + 16, 2688, "the vestibule's steps", "vdais"), W.node(V_FOOT - 24, 2688, "the vestibule's steps", "vestibule"),
       VDAIS[0] - V_FOOT + 40)
gap((1408, 2624), (1408, 2752), (1, 0), G, "LB", "AR", "lobby", "vestibule")
frame((1728, 2656), (1728, 2720), (1, 0), 102, STACK_Z, "vdais")
for a, b in (((1536, 2560), (1664, 2560)),):
    hang(a, b, "CI")
ST = (1808, 2560, 2816, 2816)
st_shelves = [((x, 2560, x + 192, 2608), solid("SK", STACK_Z + 192)) for x in range(1856, 2752, 256)]
REG2_C = (1728 + 864, 2688)                                                 # 864 in from the stack's west wall, on 102's axis
room(ST, STACK_Z, look("AR", "FR", "KA", 200, STACK_Z + 192, DIM), grid(ST, 4, 1, 224, 96) + st_shelves + [plate(REG2_C)], name="stack",
     sealed=True)
pane_x(1808, 2816, 2816, 2832, sill=STACK_Z, top=144)                       # from the stack's floor: the double seen whole
RC = (1760, 2832, 3008, 2992)
# a reading desk against the north wall at the east end (where a Pair in 106 and 109 would put the
# double on register 5)
room(RC, G, look("AR", "FR", "KA", 180, 192, DIM), grid(RC, 5, 1, 210, 64) + [((2688, 2880, 2816, 2992), block(48, "DT", "DS"))],
     name="reading")
far((1760, 2880), (1760, 2944), (-1, 0), GREEN, G, "reading")
register(2, "the stack", plate_box(REG2_C), STACK_Z, REG_TAG[2])
RP = (2816, 2992, 2944, 3200)
room(RP, G, look("CO", "FC", "KC", 180, 192, MINT), name="readingway")
joint((2816, 2992), (2944, 2992), "reading", "readingway")
joint((2816, 3200), (2944, 3200), "readingway", "gallery")
plaque((1472, 2816), (1600, 2816), (0, 1), "AR", "REGISTER 2 THE STACK")

# --- the canteen, the kitchen; the garden door (register 4's) ----------------------------------------
CA = (3072, 2560, 3840, 3136)
tables = [((x, y, x + 128, y + 64), block(32, "TT", "TS")) for x in (3200, 3456) for y in (2688, 2880)]
room(CA, G, look("CA", "FN", "KC", 200, 256, PAPER), grid(CA, 3, 2, 236, 96) + tables, name="canteen")
gap((3008, 2880), (3008, 2944), (1, 0), G, "AR", "CA", "reading", "canteen")
hang((3584, 3136), (3712, 3136), "MN")
KI = (3904, 2560, 4416, 3136)
# the range across the kitchen's middle: also where GREEN in 106 would put the double on register 5
ovens = [((4096, 2816, 4288, 3008), solid("TK", 64))]
room(KI, G, look("LA", "FA", "KA", 190, 256, RUST), grid(KI, 2, 2, 224) + ovens, name="kitchen")
gap((3840, 2752), (3840, 2880), (1, 0), G, "CA", "LA", "canteen", "kitchen")
GS = (3392, 2176, 3520, 2496)
room(GS, G, sky("PU", "FP", 200, 320), name="gardensteps")
steel_door((3424, 2560), (3488, 2560), (0, -1), G, REG_TAG[4], "canteen", "gardensteps", thick=64)

# --- the link hall; the sealed gallery behind 106; the east strongroom (VIOLET) ----------------------
LH = (3072, 3200, 3584, 3392)
# the link hall and the gallery sealed behind it stand 64 up (LINK_Z): every other floor the player
# stands on is a multiple of 128, so no crossing but one by 105 or 106 can put the double on register
# 5's plate at its height (within the register's 32)
LINK_Z = 64
# round the corner (2026-12-02; PLAN.md, "MAP19: round the corner, Room 13 and the decoy, as decided"): frame 125 in the
# hall's south wall on its middle, in a pier 32 deep into the hall. The wall to the canteen is 64 thick, and the
# frame's recess (16) and the stub behind its portal line (48) need 64 clear of the canteen: the mouth at y 3232, the
# portal line at 3216. A leaf of the TEAL Pair hung here instead of in 105 turns the player a quarter against the double
PIER125 = (3264, 3200, 3392, 3232)
room(LH, LINK_Z, look("LB", "FL", "KL", 210, LINK_Z + 192, PALE), holes=[PIER125], name="link", obst=[PIER125])
frame((3072, 3264), (3072, 3328), (-1, 0), 105, LINK_Z, "link")
frame((3584, 3264), (3584, 3328), (1, 0), 106, LINK_Z, "link")
# its recess is a sill one step (8) over the hall's floor, and Room 13 one step under it (R13_Z): a crossing through
# 125 changes height by 8, every other one by a multiple of 64, so no floor of the level but Room 13's own is within
# register 10's tolerance (4) of a height a crossing not through 125 needs (the search, PLAN.md: on the building's own
# heights, every floor on the 16 grid and every frame at a multiple of 64, every place for the plate had answers of one
# crossing on the grand stair)
F125_Z = LINK_Z + 8
R13_Z = LINK_Z - 8
frame((3296, 3232), (3360, 3232), (0, -1), 125, F125_Z, "link")
assert FRAMES[125]["c"] == (3328, 3216) and FRAMES[125]["inn"] == (0, -1), FRAMES[125]
pane_y(3208, 3256, 3584, 3712, z=LINK_Z)
pane_y(3336, 3384, 3584, 3712, z=LINK_Z)
LINK_MID = ((LH[0] + LH[2]) / 2, (LH[1] + LH[3]) / 2)
# a lap is the distance between the two portal lines (the pass lab): the hall and both recesses
LINK_LAP = FRAMES[106]["c"][0] - FRAMES[105]["c"][0]
assert LINK_LAP == LH[2] - LH[0] + 2 * ajarmap.DEPTH and FRAMES[106]["z"] == FRAMES[105]["z"], LINK_LAP
LV = (2880, 3456, 3712, 3712)
DESK3 = (3392, 3504, 3520, 3568)
room(LV, G, look("LB", "FL", "KL", 190, 256, PALE), [(DESK3, DESK_F)], name="linkvest")
gap((2880, 3392), (2944, 3392), (0, 1), G, "CO", "LB", "gallery", "linkvest")
# its side door: two steps down to the vestibule, under one lintel a door's height over the hall's floor. (A lintel
# that came down with the steps let the player in and never out: a step is left only when the whole of the player
# is off the floor above, and by then they stood under the second step's lintel, 48 over the hall's floor.)
for y1, z in ((3392, 40), (3424, 16)):
    m.sector(rect(3296, y1, 3360, y1 + 32), floor=z, ceil=LINK_Z + ajarmap.DOOR_H, light=170, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
over((3296, 3392), (3360, 3392), "LB")
over((3296, 3456), (3360, 3456), "LB")
W.link(W.node(3328, 3376, "the link hall's side door", "link"), W.node(3328, 3472, "the link hall's side door", "linkvest"), 96)
pass_desk(DESK3, "linkvest")
plaque((3392, 3392), (3520, 3392), (0, 1), "LB", "REGISTER 5 GALLERY", z=LINK_Z)
SG = (3712, 3200, 6400, 3392)
REG5_C = (LINK_MID[0] + LINK_LAPS * LINK_LAP, LINK_MID[1])
room(SG, LINK_Z, look("CO", "FC", "KC", 220, LINK_Z + 192, MINT), [((x, 3200, x + 64, 3392), dict(light=250)) for x in range(3840, 6400, 320)] + [plate(REG5_C)],
     name="sealedgallery", sealed=True)
register(5, "down the bricked-up gallery", plate_box(REG5_C), LINK_Z, REG_TAG[5])
SR5 = (6464, 3136, 6848, 3392)
room(SR5, G, look("LA", "FA", "KA", 160, 192, RUST), name="strongroom5", sealed=True)

# --- the east lane (open) and the east yard (GREEN hung in 112) -------------------------------------
EL = (3776, 3456, 6848, 3648)
room(EL, G, sky("PU", "FP", 200, 320), name="lane")
gap((3712, 3520), (3712, 3584), (1, 0), G, "LB", "PU", "linkvest", "lane")
for x in (4224, 4864, 5504, 5984):                                          # windows into the sealed gallery
    pane_x(x, x + 128, 3392, 3456, sill=48, top=208)
pane_x(5792, 5920, 3392, 3456, sill=48, top=208)                            # ... and one looking down the branch to Room 13
EY =(6912, 2752, 7872, 3712)
# four stone piers, 64 square and 96 high, at the corners of the yard's inner square: cover from VIOLET's
# ambush (its cyberdemon's head shows over them; 2026-11-24). Off the axis between the strongroom's door
# and 112, 192 from every wall; obstacles of the walk, so spot() keeps things off them
EY_IN_SQ = (7104, 2944, 7680, 3520)
STONE_PIER = dict(up=96, **dress(side="LB", ftex="FP"))     # (the pond court's piers are the same; `PIER` is the stair hall's)
EY_PIERS = [(x, y, x + 64, y + 64) for x in (EY_IN_SQ[0], EY_IN_SQ[2] - 64) for y in (EY_IN_SQ[1], EY_IN_SQ[3] - 64)]
# its pass desk (2026-12-05; DESK5, made after DESK4): by the middle of the south wall, off the ways in and out
# (the squeeze and the turnstile in the west wall's north end) and off the axis between the strongroom's door and 112
DESK5 = (7328, 2784, 7456, 2848)
room(EY, G, sky("LB", "FC", 224, 320), [(EY_IN_SQ, dict(ftex=T("FL") if LOOK else "AJFLOOR"))] + [(p, STONE_PIER) for p in EY_PIERS]
     + [(DESK5, DESK_F)], name="eastyard")
steel_door((6912, 3200), (6912, 3264), (-1, 0), G, REG_TAG[5], "eastyard", "strongroom5", thick=64)
pane_y(3296, 3360, 6848, 6912, sill=32, top=128)
frame((7872, 3200), (7872, 3264), (1, 0), 112, G, "eastyard")
EY_IN = squeeze((6848, 3472), (6848, 3520), (1, 0), G, "lane", "eastyard")
EY_OUT = turnstile((6912, 3632), (6912, 3568), (-1, 0), G, "eastyard", "lane")

# --- offices off the gallery; the basement's stair room (register 3's door); the stair hall ----------
W1 = (1216, 3456, 1664, 4032)
desks_w1 = [((1280, 3584, 1408, 3648), block(40, "DT", "DS")), ((1472, 3840, 1600, 3904), block(40, "DT", "DS"))]
room(W1, G, look("AR", "FR", "KA", 162, 256, DIM), grid(W1, 1, 2, 200, 96) + desks_w1, name="officew1")
gap((1408, 3392), (1472, 3392), (0, 1), G, "CO", "AR", "gallery", "officew1")
W2 = (2368, 3456, 2816, 3968)
desks_w2 = [((2432, 3584, 2560, 3648), block(40, "DT", "DS")), ((2624, 3776, 2752, 3840), block(40, "DT", "DS"))]
room(W2, G, look("AR", "FR", "KA", 170, 256, DIM), grid(W2, 1, 2, 200, 96) + desks_w2, name="officew2")
gap((2560, 3392), (2624, 3392), (0, 1), G, "CO", "AR", "gallery", "officew2")
BSR = (640, 3456, 1152, 3840)
room(BSR, G, look("PU", "FP", "KP", 160, 192, COLD), name="basementstair")
steel_door((864, 3392), (928, 3392), (0, 1), G, REG_TAG[3], "gallery", "basementstair", thick=64)

# --- the stair hall: BLUE's far side in a pier at the grand stair's foot; 104 beside it ----------------
STAIRS = look("LB", "FE", "KE", 190, 448, STEEL)
SH = (1728, 3456, 2304, 3904)
PIER = (1824, 3856, 1952, 3936)
room(SH, G, STAIRS, grid(SH, 2, 1, 220, 96), holes=[PIER], name="stairhall", obst=[PIER])
# The way up is west of the pier, 96 wide, from the hall's own west wall (the flight and its landing
# are as wide: 1728..1984). Until 2026-11-24 the flight was 1792..1984 and the way two slots of 32
# either side of the pier: a player is 32 wide, so only the test, set down on the axis, got through.
m.sector(rect(1728, 3904, 1824, 3936), floor=G, **{k: v for k, v in STAIRS.items()})
steel_door((2112, 3392), (2176, 3392), (0, 1), G, REG_TAG[2], "gallery", "stairhall", thick=64)
far((1856, 3936), (1920, 3936), (0, -1), BLUE, G, None)                     # its front is the flight's first step
frame((2112, 3904), (2176, 3904), (0, 1), 104, G, "stairhall")
ajarmap.stairs(m, (1728, 3936), (1984, 3936), (0, 1), G, U, steps=16, depth=32, ceil=448, light=190,
               color=tint(STEEL), **dress(wall="LB", ftex="FE", ctex="KE"))
W.area("flight", (1728, 3904, 1984, 4448), G, ramp=("y", 3936, G, 4448, U))
W.node(1776, 3920, "the stair's foot", "stairhall", "flight")
FARS[BLUE]["node"] = W.node(1888, 3968, "far side BLUE", "flight")
TL = (1728, 4448, 1984, 4640)
room(TL, U, STAIRS, name="toplanding")
joint((1728, 4448), (1984, 4448), "flight", "toplanding")
# beside it, behind glass for its whole length: the hall with no stair, sealed; a gallery at 256 at
# its far end, where the stair's head would be
NSH = (2048, 3984, 2240, 4576)
REG4_C = ((TL[0] + TL[2]) / 2 + 256, (4448 + 4576) / 2)                    # on the gallery: the top landing, as the double sees it
room(NSH, G, STAIRS, [((2048, 4448, 2240, 4576), dict(floor=U, **dress(side="GF", ftex="GT"))), plate(REG4_C, floor=U)],
     name="nostair", sealed=True)
glass((1984, 3968, 2048, 4576), [((1984, 3968), (1984, 4576)), ((2048, 3984), (2048, 4576))], sill=0, top=448)
for p, q in (((1984, 3968), (1984, 4576)), ((2048, 3984), (2048, 4576))):
    m.line(p, q, **TALL_GLASS)
register(4, "the hall with no stair", plate_box(REG4_C), U, REG_TAG[4])
plaque((1728, 3584), (1728, 3712), (-1, 0), "LB", "REGISTER 4 NO STAIR")

# =================================================================================================
# THE UPPER FLOOR (stage 3)
# =================================================================================================
UC = (1600, 4640, 4864, 4832)
room(UC, U, look("CO", "FC", "KC", 176, U + 192, MINT), [((x, 4640, x + 64, 4832), dict(light=210)) for x in range(1728, 4864, 512)],
     name="upper")
joint((1728, 4640), (1984, 4640), "toplanding", "upper")
# the side room, sealed: 103 in the corridor's north wall; the room runs off to the right (east)
frame((3968, 4832), (4032, 4832), (0, 1), 103, U, "upper")
SR3 = (4064, 4848, 4736, 5120)
REG3_C = (FRAMES[103]["mouth"][0] + 560, FRAMES[103]["mouth"][1] + 96)      # 96 ahead and 560 to the right of the frame
# (its bench starts at the west wall: 32 from it was a nook a player could get into and not out of; sealed or
# not, nothing he might walk into is under 48)
room(SR3, U, look("CK", "FC", "KC", 184, U + 160, PAPER), [((4064, 5056, 4672, 5120), block(48, "UT", "US")), plate(REG3_C)], name="sideroom",
     sealed=True)
pane_x(4352, 4480, 4832, 4848, z=U)
register(3, "the side room", plate_box(REG3_C), U, REG_TAG[3])
plaque((3776, 4832), (3904, 4832), (0, 1), "CO", "REGISTER 3 SIDE ROOM", z=U)
# the hall with no size: its four walls are the gazebo's four faces in the garden
NS = (2432, 4160, 2816, 4544)
# (2026-12-02) a cabinet in its north-east corner, 64 from the east face's doorway: a Pair in 107 and 125, into 107,
# would put the double on register 10's plate with the player standing there
NS_CAB = (2752, 4448, 2816, 4544)
room(NS, U, look("EX", "FE", "KE", 196, U + 192, STEEL), [((2560, 4288, 2688, 4416), dict(light=230)), (NS_CAB, block(48, "DT", "DS"))], name="nosize")
# its door is register 4's, as the garden's: through its walls it is the garden (the gazebo), and the
# garden is the stage register 4 opens (a departure: the design's door here is a plain one)
steel_door((2464, 4640), (2528, 4640), (0, -1), U, REG_TAG[4], "upper", "nosize", thick=96, near="CO", far_part="EX")
# the drawing office: both TEAL leaves; 122. The counter stands in line with the benches, 160 clear of the
# way in and 64 from each bench: a player is 32 wide, and nothing he might walk into is under 48 (it stood 32
# from the north wall, straight across the way in, and nobody got in: 2026-11-24)
DO = (2944, 4096, 3712, 4512)
do_benches = [((3008, 4224, 3136, 4352), block(48)), ((3520, 4224, 3648, 4352), block(48)), ((3200, 4288, 3456, 4352), block(48, "UT", "US"))]
room(DO, U, look("LA", "FA", "KA", 188, U + 192, RUST), grid(DO, 2, 1, 224, 96) + do_benches, name="drawing")
gap((3264, 4640), (3392, 4640), (0, -1), U, "CO", "LA", "upper", "drawing", thick=128)
frame((3264, 4096), (3328, 4096), (0, -1), 122, U, "drawing")
# offices north of the corridor; the upper store (the rocket launcher)
N_OFF = [(1664, 2304), (2368, 3072), (3136, 3904)]
# (2026-12-02) and a cabinet in the middle one's north-east corner, 80 from its desk: a Pair in 107 and 125, into 107,
# would put the double on register 5's plate with the player standing there
OF1_CAB = (2960, 5456, 3072, 5568)
for k, (x1, x2) in enumerate(N_OFF):
    desks = [((x1 + 64, 5056, x1 + 192, 5120), block(40, "DT", "DS")), ((x2 - 192, 5312, x2 - 64, 5376), block(40, "DT", "DS"))]
    if k == 1:
        assert OF1_CAB[2] == x2 and OF1_CAB[1] - 5376 >= 64
        desks.append((OF1_CAB, block(48, "DT", "DS")))
    room((x1, 4896, x2, 5568), U, look("AR", "FR", "KA", 150 + 12 * k, U + 192, DIM), grid((x1, 4896, x2, 5568), 1, 2, 200, 96) + desks,
         name=f"office{k}")
    cx = (x1 + x2) // 2 // 64 * 64
    gap((cx, 4832), (cx + 64, 4832), (0, 1), U, "CO", "AR", "upper", f"office{k}")
USTORE = (3968, 5184, 4800, 5568)
us_shelves = [((x, 5248, x + 64, 5504), solid("SK", U + 192)) for x in (4160, 4416, 4672)]
room(USTORE, U, look("AR", "FR", "KA", 156, U + 192, DIM), us_shelves, name="upperstore")
gap((3904, 5312), (3904, 5376), (1, 0), U, "AR", "AR", "office2", "upperstore")
# the balcony at the corridor's east end, over the pond court: a drop of 256, one way. Its door is register 4's
# (2026-11-24; it was an open gap 128 wide, and the pond court, register 7, the tower yard and register 6 came
# straight after register 2: the way out passed registers 3 and 4, the basement, BLUE and the garden by)
BAL_DOOR = steel_door((4864, 4704), (4864, 4768), (1, 0), U, REG_TAG[4], "upper", "balcony", thick=64)

# =================================================================================================
# THE POND COURT (open; in by the balcony only, out by a turnstile into the east lane)
# =================================================================================================
PC = (4928, 3712, 6848, 5568)
BAL = (4928, 4640, 5056, 4832)
POND = (5568, 4224, 6400, 5248)
ISLAND = (5824, 4736, 6144, 5056)
LSTORE = (5888, 3904, 6080, 4096)            # the little boat store, on the pond's bank
LS_FENCE = (5904, 3856, 6064, 3904)
KIOSK = (5120, 5120, 5376, 5376)
PCL = sky("LB", "FC", 220, 512)
# seven stone piers as the east yard's (64 square, 96 high): cover from YELLOW's ambush and its two arch-viles
# (2026-11-25), two on the west bank, two on the north, two on the east either side of 113's axis, one on the
# south; every way between them and the walls, the railing, the kiosk and the boat store 128 or more
PC_PIERS = [(5312, 4416, 5376, 4480), (5312, 4800, 5376, 4864), (5440, 3936, 5504, 4000), (6464, 3936, 6528, 4000),
            (6592, 4288, 6656, 4352), (6592, 4864, 6656, 4928), (5952, 5376, 6016, 5440)]
# its pass desk (2026-12-05; DESK6): on the inner floor by the south wall, west of the boat store, 32 inside the inner
# floor's edge; clear of ORANGE's leaf, the arch-vile's hold and the pier beside it, off the drop's and the turnstile's way
DESK6 = (5568, 3808, 5696, 3872)
room(PC, G, PCL, [((4992, 3776, 6784, 5504), dict(ftex=T("FL") if LOOK else "AJFLOOR"))] + [(p, STONE_PIER) for p in PC_PIERS]
     + [(BAL, dict(floor=U, **dress(side="GF", ftex="GT"))), (LS_FENCE, dict(id=0)), (DESK6, DESK_F)],
     holes=[POND, LSTORE, KIOSK], name="pond", obst=[POND, LSTORE, KIOSK, BAL])
W.area("balcony", BAL, U)
BAL_EDGE = W.node(5040, 4736, "the balcony's edge", "balcony")
W.arc(BAL_EDGE, W.node(5088, 4736, "under the balcony", "pond"), 48, kind="drop")
# the pond: 24 under the court, water, a railing round it; the island and its pavilion (secret)
WATER = dict(ceil=512, light=200, wall=T("LB") if LOOK else "AJWALL", ftex="FWATER1", ctex=SKY)
fit(POND, [((5952, POND[1], 6016, ISLAND[1]), dict(id=BRIDGE_TAG))], holes=[ISLAND], floor=-24, **WATER)
# (the strip 5952..6016 from the bank to the island is the footbridge, down in the water: phase 2 raises it)
for p, q in (((POND[0], POND[1]), (POND[0], POND[3])), ((POND[0], POND[3]), (POND[2], POND[3])), ((POND[2], POND[3]), (POND[2], POND[1])),
             ((POND[2], POND[1]), (6016, POND[1])), ((5952, POND[1]), (POND[0], POND[1])),
             ((ISLAND[0], ISLAND[1]), (ISLAND[0], ISLAND[3])), ((ISLAND[0], ISLAND[3]), (ISLAND[2], ISLAND[3])),
             ((ISLAND[2], ISLAND[3]), (ISLAND[2], ISLAND[1])), ((ISLAND[2], ISLAND[1]), (6016, ISLAND[1])),
             ((5952, ISLAND[1]), (ISLAND[0], ISLAND[1]))):
    m.line(p, q, **RAIL)
m.line((5952, POND[1]), (6016, POND[1]), id=BRIDGE_RAIL, **RAIL)            # where the footbridge lands: unrailed when it is up
# the boat store, bigger inside (MAP18's hut): its door from the court shows and leads into the big
# store in free ground (between the garden and the block), heading east; the big store's door leads
# back out of the little one's. The inside of the little store is reached by a plain door in its side.
ODD_B, BIG_GATE, MOUTH_B = 1875, 1876, 1877
fit((5904, 3920, 6064, 4080), [((5904, 3920, 6064, 3952), dict(id=0))], floor=G, **look("CK", "FC", "KC", 150, 128, PAPER))
W.area("littlestore", (5904, 3920, 6064, 4080), G)
BOAT_FACE, BOAT_MOUTH = oneway((5952, 3920), (6016, 3920), (0, -1), G, ODD_B, BIG_GATE, "CK", "LB", "pond", "littlestore",
                               "the boat store", mouth_id=MOUTH_B)
fence((5904, 3904), (5904, 3856), (6064, 3856), (6064, 3904))
fence((5904, 3952), (6064, 3952))
for a, b in (((5888, 3904), (5952, 3904)), ((6016, 3904), (6080, 3904))):
    os_sign(a, b, (0, 1), "LB", 512)
ajarmap.opening(m, (6064, 4000), (6064, 4064), (1, 0), G)                   # its side: a plain way in
over((6064, 4000), (6064, 4064), "CK")
over((6080, 4000), (6080, 4064), "LB")
W.link(W.node(6048, 4032, "the boat store's side door", "littlestore"), W.node(6112, 4032, "the boat store's side door", "pond"), 64)
BIG = (4032, 2240, 5056, 2496)
for box in ((4032, 2240, 4080, 2496), (4080, 2240, 5056, 2496)):
    fit(box, grid(box, 3, 1, 190, 96) if box[0] == 4080 else [], floor=G, **look("AR", "FR", "KA", 156, 192, DIM))
W.area("bigstore", BIG, G)
BIG_P = gate((4032, 2400), (4032, 2336), (-1, 0), G, BIG_GATE, ODD_B, "AR", "bigstore", "the big store's door")
fence((4080, 2240), (4080, 2496))
W.arc(BOAT_FACE["node"], BIG_P["node"], 32, portal=90)       # into the little store's door: into the big store
W.arc(BIG_P["node"], BOAT_FACE["node"], 32, portal=180)      # the big store's door: out of the little store's, south
CROSS.append(("the boat store's door (into the big store)", BOAT_FACE, BIG_P))
CROSS.append(("the big store's door (out of the boat store's)", BIG_P, BOAT_FACE))
BIG_END = (BIG[2] - 48, (BIG[1] + BIG[3]) / 2)
# the island (secret), its pavilion's posts, its plate: where the double walks out of the little store's
# back wall and over the water with the player at the big store's far end
REG9_C = crossing(BOAT_FACE, BIG_P).inv()(BIG_END)
# (48 in from the railed edge: at 32 they left four nooks a player is just as wide as; nothing under 48)
posts = [(ISLAND[0] + 48, ISLAND[1] + 48), (ISLAND[2] - 64, ISLAND[1] + 48), (ISLAND[0] + 48, ISLAND[3] - 64), (ISLAND[2] - 64, ISLAND[3] - 64)]
fit(ISLAND, [((x, y, x + 16, y + 16), solid("PI", 160)) for x, y in posts] + [plate(REG9_C, special=1024)],
    floor=G, **PCL)
W.area("island", ISLAND, G)
W.link(W.node(5984, POND[1] - 24, "the footbridge, the bank", "pond"), W.node(5984, ISLAND[1] + 24, "the footbridge, the island", "island"),
       ISLAND[1] - POND[1] + 48, tag=BRIDGE_TAG)                            # up once register 9 is signed
register(9, "the island", plate_box(REG9_C), G, 0, bridge=BRIDGE_TAG)
# the kiosk, sealed behind steel (register 7's), YELLOW in it, glass to see it
fit((5136, 5136, 5360, 5360), floor=G, **look("CK", "FC", "KC", 190, 128, PAPER))
W.area("kiosk", (5136, 5136, 5360, 5360), G)
W.sealed.add("kiosk")
for box in ((5120, 5120, 5216, 5136), (5280, 5120, 5376, 5136), (5120, 5136, 5136, 5376), (5360, 5136, 5376, 5376), (5136, 5360, 5360, 5376)):
    m.sector(rect(*box), floor=G + 16, ceil=G + 112, light=200, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
for p, q in (((5120, 5120), (5216, 5120)), ((5280, 5120), (5376, 5120)), ((5120, 5120), (5120, 5376)), ((5376, 5120), (5376, 5376)),
             ((5120, 5376), (5376, 5376)), ((5136, 5136), (5216, 5136)), ((5280, 5136), (5360, 5136)), ((5136, 5136), (5136, 5360)),
             ((5360, 5136), (5360, 5360)), ((5136, 5360), (5360, 5360))):
    m.line(p, q, **GLASS)
steel_door((5216, 5120), (5280, 5120), (0, 1), G, REG_TAG[7], "pond", "kiosk", thick=16)
# 113 in the court's east wall; the boathouse behind it, sealed, glass either side
# (2026-11-24: 113, the boathouse, its glass and its plaque 64 further north than first built: the covered way
# walked north (a shift of 784 north) put the double on the plate's south edge with the player against the east
# yard's north wall, at the same height (no tolerance helps); now no place in the east yard does)
BH_DY = 64
frame((6848, 4512 + BH_DY), (6848, 4576 + BH_DY), (1, 0), 113, G, "pond")
BH = (6928, 4416 + BH_DY, 7952, 4672 + BH_DY)
REG7_C = (6848 + 864, 4544 + BH_DY)                                         # 864 in from the court's wall, on 113's axis
room(BH, G, look("PU", "FP", "KP", 170, 192, COLD), [((x, BH[1], x + 64, BH[3]), dict(light=220)) for x in range(7040, 7952, 256)] + [plate(REG7_C)],
     name="boathouse", sealed=True)
pane_y(4432 + BH_DY, 4496 + BH_DY, 6848, 6928)
pane_y(4592 + BH_DY, 4656 + BH_DY, 6848, 6928)
register(7, "the boathouse", plate_box(REG7_C), G, REG_TAG[7])
PC_OUT = turnstile((6016, 3712), (6080, 3712), (0, -1), G, "pond", "lane")

# =================================================================================================
# THE BASEMENT (stage 4): by register 3's door and a stair down
# =================================================================================================
BASE = look("PU", "FP", "KP", 152, B + 192, COLD)
ajarmap.stairs(m, (832, 3840), (1024, 3840), (0, 1), G, B, steps=16, depth=32, ceil=160, light=152, color=tint(COLD),
               **dress(wall="PU", ftex="FP", ctex="KP"))
W.area("basestairs", (832, 3840, 1024, 4352), G, ramp=("y", 3840, G, 4352, B))
joint((832, 3840), (1024, 3840), "basementstair", "basestairs")
BL = (768, 4352, 1088, 4608)
room(BL, B, BASE, name="blanding")
joint((832, 4352), (1024, 4352), "basestairs", "blanding")
BST = (0, 4352, 704, 5056)
b_shelves = [((x, 4480, x + 48, 4928), solid("SK", B + 192)) for x in (128, 320, 512)]
room(BST, B, look("AR", "FR", "KA", 144, B + 192, DIM), grid(BST, 2, 3, 180) + b_shelves, name="stores")
gap((768, 4416), (768, 4544), (-1, 0), B, "PU", "AR", "blanding", "stores")
BB = (1152, 4352, 1536, 5056)
boilers = [((1216, 4544, 1344, 4672), solid("TK", B + 224)), ((1344, 4800, 1472, 4928), solid("TK", B + 224))]
room(BB, B, look("PU", "FP", "KQ", 144, B + 224, COLD), grid(BB, 2, 2, 176) + boilers, name="boiler")
gap((1088, 4416), (1088, 4544), (1, 0), B, "PU", "PU", "blanding", "boiler")
BNP = (832, 4608, 1024, 5120)
room(BNP, B, BASE, name="bpassage")
joint((832, 4608), (1024, 4608), "blanding", "bpassage")
LC = (0, 5120, 1536, 5376)
lc_tanks = [((384, 5184, 448, 5248), solid("TK", B + 160)), ((1088, 5248, 1152, 5312), solid("TK", B + 160))]
room(LC, B, look("PU", "FP", "KP", 140, B + 160, COLD), grid(LC, 4, 1, 176) + lc_tanks, name="cellar")
joint((832, 5120), (1024, 5120), "bpassage", "cellar")
frame((640, 5376), (704, 5376), (0, 1), 123, B, "cellar")

# =================================================================================================
# THE GARDEN (stage 4's door; open): lawns, paths, hedges; the avenue; the gazebo
# =================================================================================================
GD = (1536, 64, 5696, 2176)
GRASS = dict(sky("LB", "FL", 232, 320), ftex="GRASS1")
ARCH_S, ARCH_N = (2624, 384, 2880, 512), (2624, 1792, 2880, 1920)
GAZEBO = (4224, 960, 4416, 1152)
HEDGE = dict(floor=64, ftex="GRASS2", **dress(side="PS"))
hedges = [(1664, 320, 2368, 384), (3008, 320, 3904, 384), (1664, 1856, 2368, 1920), (3008, 1856, 3904, 1920),
          (4672, 448, 5504, 512), (4672, 1664, 5504, 1728), (1664, 704, 1728, 1536), (5568, 704, 5632, 1280),
          (3328, 896, 3392, 1344), (4864, 896, 5248, 960), (4864, 1216, 5248, 1280),
          # beds where single crossings would put the double on register 5 (BLUE in 105; Pairs of 106 with
          # 104 and with 111); the third runs on to meet the hedge east of it (a gap of 32 between them was a
          # slot a player is just as wide as: nothing he might walk into is under 48)
          (1792, 832, 1984, 1024), (2048, 1376, 2240, 1568), (4640, 1152, 4864, 1344),
          # (2026-12-02) and where frame 125 made more (Pairs of 125 with 108 and with 110): across the south hedge, and
          # on the lawn west of Room 13's dais (96 from its face, 112 from the hedge south of it)
          (3600, 288, 3696, 416), (5424, 1840, 5520, 1936)]
paths = [(2688, 64, 2816, 2176), (1536, 1024, 5696, 1088), (3392, 1088, 3520, 2176)]
DESK4 = (3584, 2080, 3712, 2144)
# Room 13's dais (2026-12-02), along the garden's east wall at its north end: at the room's floor (R13_Z), two steps
# (16 and 36) up to it in front of the door only; on it Room 13's steel door, its window and its plaque. South of the
# steps its face is a wall (a Pair in 125 and 110, into 125, would put the double on register 5's plate with the
# player on the lawn there: steps there made it the way up, a bed takes it where it is lawn, G13_BED)
G13_DAIS = (5616, 1856, 5696, 2176)
G13_STEPS = [((5584, 2016, 5616, 2176), 36), ((5552, 2016, 5584, 2176), 16)]
G13_BED = (5424, 1840, 5520, 1936)
room(GD, G, GRASS, [(p, dict(ftex=T("FC") if LOOK else "AJFLOOR")) for p in paths] + [(h, HEDGE) for h in hedges] + [(DESK4, DESK_F)]
     + [(G13_DAIS, dict(floor=R13_Z, **dress(side="SR", ftex="GT")))]
     + [(r, dict(floor=z, **dress(side="SR", ftex="GT"))) for r, z in G13_STEPS],
     holes=[ARCH_S, ARCH_N, GAZEBO], name="garden", obst=[ARCH_S, ARCH_N, GAZEBO, (5552, 2016, 5696, 2176), (5616, 1856, 5696, 2016)])
assert G13_BED in hedges
W.area("gdais", G13_DAIS, R13_Z)
W.link(W.node(G13_DAIS[0] + 16, 2096, "Room 13's dais's steps", "gdais"), W.node(5552 - 24, 2096, "Room 13's dais's steps", "garden"), 104)
joint((3392, 2176), (3520, 2176), "gardensteps", "garden")
frame((2720, 512), (2784, 512), (0, -1), 109, G, "garden")                  # the avenue: its south arch, facing north
frame((2784, 1792), (2720, 1792), (0, 1), 110, G, "garden")                 # ... its north arch, facing south: 1280 apart
frame((2240, 2176), (2304, 2176), (0, 1), 124, G, "garden")                 # in the block's garden wall
pass_desk(DESK4, "garden")
pass_desk(DESK5, "eastyard")                  # (the courts' three after the first four: desks 1 to 4 keep their numbers)
pass_desk(DESK6, "pond")
# the gazebo: MAP18's clock tower: each face the far end of a fixed doorway whose near end is a wall
# of the hall with no size, upstairs
cx, cy = (NS[0] + NS[2]) // 2, (NS[1] + NS[3]) // 2
bx, by = (GAZEBO[0] + GAZEBO[2]) // 2, (GAZEBO[1] + GAZEBO[3]) // 2
for n, (dx, dy) in zip((1, 2, 3, 4), ((0, 1), (1, 0), (0, -1), (-1, 0))):
    hx, hy = cx + dx * 192, cy + dy * 192
    tx, ty = bx + dx * 96, by + dy * 96
    a1, a2 = (P(hx - dy * 32, hy - dx * 32), P(hx + dy * 32, hy + dx * 32))
    b1, b2 = (P(tx - dy * 32, ty - dx * 32), P(tx + dy * 32, ty + dx * 32))
    fixed(n, a1, a2, (dx, dy), U, "nosize", b1, b2, (-dx, -dy), G, "garden")
# the tower yard's two ways from the garden: a squeeze in, a turnstile out
TY_IN = squeeze((5696, 1408), (5696, 1456), (1, 0), G, "garden", "toweryard")

# =================================================================================================
# THE TOWER YARD (open; in with a door by YELLOW only, with empty hands by the squeeze)
# =================================================================================================
TY = (5760, 64, 7168, 1728)
TW = (6208, 368, 6528, 1728)                 # the water tower; its sealed stair goes on north beyond the yard
TS = (6656, 1152, 7040, 1536)                # the tower's strongroom (PINK)
# its pass desk (2026-12-05; DESK7): on the south strip west of YELLOW's far side, 32 inside the strip's edge, off
# the squeeze's and the turnstile's way and off the far side's axis
DESK7 = (6016, 160, 6144, 224)
room(TY, G, sky("PU", "FP", 210, 320), [((5824, 128, 7104, 320), dict(ftex=T("FL") if LOOK else "AJFLOOR")), (DESK7, DESK_F)],
     holes=[TW, TS], name="toweryard", obst=[TW, TS])
TY_OUT = turnstile((5760, 704), (5760, 640), (-1, 0), G, "toweryard", "garden")
pass_desk(DESK7, "toweryard")
far((6784, 64), (6848, 64), (0, -1), YELLOW, G, "toweryard")
frame((7168, 1216), (7168, 1280), (1, 0), 111, G, "toweryard")
# the tower: the head landing (ground), one flight of 8 steps down 128, the foot landing; 108 at the
# head facing down the flight, 107 at the foot facing up it (MAP18's stair hall)
TOWER = look("PU", "FP", "KP", 170, 192, COLD)
HL = (6272, 448, 6464, 576)
room(HL, G, TOWER, name="towerhead")
ajarmap.opening(m, (6208, 480), (6208, 544), (1, 0), G, thick=64)
over((6208, 480), (6208, 544), "PU")
over((6272, 480), (6272, 544), "PU")
W.link(W.node(6176, 512, "the tower's door, outside", "toweryard"), W.node(6296, 512, "the tower's door, inside", "towerhead"), 120)
ajarmap.stairs(m, (6272, 576), (6464, 576), (0, 1), G, TOWER_FOOT, steps=8, depth=32, ceil=192, light=170, color=tint(COLD),
               **dress(wall="PU", ftex="FP", ctex="KP"))
W.area("towerflight", (6272, 576, 6464, 832), G, ramp=("y", 576, G, 832, TOWER_FOOT))
joint((6272, 576), (6464, 576), "towerhead", "towerflight")
FOOT = (6272, 832, 6464, 960)
room(FOOT, TOWER_FOOT, dict(TOWER, ceil=TOWER_FOOT + 256), name="towerfoot")
joint((6272, 832), (6464, 832), "towerflight", "towerfoot")
frame((6336, 448), (6400, 448), (0, -1), 108, G, "towerhead")
frame((6336, 960), (6400, 960), (0, 1), 107, TOWER_FOOT, "towerfoot")
FOOT_MID = ((FOOT[0] + FOOT[2]) / 2, (FOOT[1] + FOOT[3]) / 2)
# a lap of the flight: from 108's line to 107's (the head's landing, the flight, the foot's landing, two
# recesses) and the flight's fall (the pass lab: 544 along, 128 down)
FLIGHT = 576, 832                                                           # the real flight: y from, to
STAIR_LAP = (FRAMES[107]["c"][1] - FRAMES[108]["c"][1], FRAMES[108]["z"] - FRAMES[107]["z"])
assert STAIR_LAP == ((HL[3] - HL[1]) + (FLIGHT[1] - FLIGHT[0]) + (FOOT[3] - FOOT[1]) + 2 * ajarmap.DEPTH, G - TOWER_FOOT), STAIR_LAP
# behind the foot's wall the stair goes on down, sealed, built to the lap (the pass lab): its flight k
# is the real one moved k laps along and down, and each landing between two flights is the head's
# landing, the foot's and the two recesses (288), so that the double walks on its steps. Three more
# flights, lit; glass beside 107 to see down it.
for x1, x2 in ((6272, 6320), (6416, 6464)):
    glass((x1, 960, x2, 1040), [((x1, 960), (x2, 960)), ((x1, 1040), (x2, 1040))], sill=16, top=144, z=TOWER_FOOT)
SEAL = look("PU", "FP", "KP", 200, 0, COLD)
ALONG, DOWN = STAIR_LAP
m.sector(rect(6272, 1040, 6464, 1120), floor=TOWER_FOOT, ceil=TOWER_FOOT + 192, **{k: v for k, v in SEAL.items() if k != "ceil"})
W.area("sealedstair0", (6272, 1040, 6464, 1120), TOWER_FOOT)
SEAL_LANDING = ALONG - (FLIGHT[1] - FLIGHT[0])
assert SEAL_LANDING == (HL[3] - HL[1]) + (FOOT[3] - FOOT[1]) + 2 * ajarmap.DEPTH == 288 and 832 + SEAL_LANDING == 1120
for k in (1, 2, 3):
    top = -DOWN * k                                                         # the flight's top: k laps down
    ajarmap.stairs(m, (6272, FLIGHT[0] + ALONG * k), (6464, FLIGHT[0] + ALONG * k), (0, 1), top, TOWER_FOOT, steps=8, depth=32,
                   ceil=top + 192, light=200, color=tint(COLD), **dress(wall="PU", ftex="FP", ctex="KP"))
    y1 = FLIGHT[1] + ALONG * k
    y2 = y1 + SEAL_LANDING                                                  # (the last one: as long, the plate on it)
    fit((6272, y1, 6464, y2), [plate((FOOT_MID[0], FOOT_MID[1] + STAIR_LAPS * ALONG))] if k == STAIR_LAPS else [],
        floor=top + TOWER_FOOT, **dict(SEAL, ceil=top + TOWER_FOOT + 192))
    W.area(f"sealedflight{k}", (6272, FLIGHT[0] + ALONG * k, 6464, FLIGHT[1] + ALONG * k), top,
           ramp=("y", FLIGHT[0] + ALONG * k, top, FLIGHT[1] + ALONG * k, top + TOWER_FOOT))
    W.area(f"sealedstair{k}", (6272, y1, 6464, y2), top + TOWER_FOOT)
for name_ in [a for a in W.areas if a.startswith("sealed")]:
    W.sealed.add(name_)
REG6_C = (FOOT_MID[0], FOOT_MID[1] + STAIR_LAPS * ALONG)
register(6, "down the bricked-up stair", plate_box(REG6_C), TOWER_FOOT - STAIR_LAPS * DOWN, REG_TAG[6])
# the tower's strongroom (PINK), its steel door on register 6's tag, a window
TS_IN = (6672, 1168, 7024, 1520)
room(TS_IN, G, look("LA", "FA", "KA", 160, 192, RUST), name="strongroom6", sealed=True)
for box in ((6656, 1152, 7040, 1168), (6656, 1520, 7040, 1536), (7024, 1168, 7040, 1520), (6656, 1168, 6672, 1280),
            (6656, 1344, 6672, 1392), (6656, 1456, 6672, 1520)):
    # solid, as high as the room (a wall of no height round its steel door would keep it shut: Door_Open
    # stops at the lowest ceiling beside it)
    m.sector(rect(*box), floor=192, ceil=192, light=160, wall=T("LA") if LOOK else "AJWALL", ftex="AJTRIMF", ctex="AJTRIMF")
steel_door((6656, 1280), (6656, 1344), (1, 0), G, REG_TAG[6], "toweryard", "strongroom6", thick=16)
pane_y(1392, 1456, 6656, 6672, sill=32, top=128)

# =================================================================================================
# ROUND THE CORNER: the sealed branch and Room 13 (register 10; 2026-12-02)
# =================================================================================================
# PLAN.md, "MAP19: round the corner, Room 13 and the decoy, as decided". A lap of the link hall's pump (the TEAL Pair
# in 105 and 106, walked east) moves the double one lap the way it takes the player's east to be. Four laps; the leaf
# in 105 hung in 125 and east into 106 once more (out of 125 facing north: a quarter turn, the double walks on east and
# stands on the sealed gallery's axis, its south the player's east); the leaf back in 105 and two laps east: the double
# goes two laps south, down the sealed branch into Room 13, onto register 10's plate. Worked out from the three
# frames' lines, as registers 5 and 6 are; the branch and the room are built to it.
LAP = crossing(FRAMES[106], FRAMES[105])                                    # east into 106, out of 105
TURN = crossing(FRAMES[106], FRAMES[125])                                   # east into 106, out of 125 facing north
TURN_K, TURN_M = 4, 2                                                       # laps before and after the turn


def laps(n):
    r = Tf()
    for _ in range(abs(n)):
        r = r @ (LAP if n > 0 else LAP.inv())
    return r


def turned(k, mm):
    """T after k laps east, the turn, mm laps east (T becomes T o M^-1 at each crossing: pass.zs)."""
    return laps(-k) @ TURN.inv() @ laps(-mm)


# where the player stands for the answer meant (H): 64 west of the hall's middle. The plate is T(H). Of 115 places for
# the plate (16 apart, 32 either way across the branch and 176 along it) this is the nearest to the room's middle with
# no answer of one crossing where the player must pass and none by accident (the search, PLAN.md: the places nearer
# have answers in the hall with no size's doorway, on the upper corridor or on the dais). The one answer it leaves is
# taken with a cabinet in the hall with no size (below)
REG10_H = (LINK_MID[0] - 64, LINK_MID[1])
REG10_C = turned(TURN_K, TURN_M)(REG10_H)
CORNER = turned(TURN_K, 0)(LINK_MID)                                        # where the double stands after the turn
REG10_C, CORNER = tuple(int(v) for v in REG10_C), tuple(int(v) for v in CORNER)      # (whole numbers: it was worked out in floats)
assert (LAP.k, LAP.t, TURN.k) == (0, (-LINK_LAP, 0), 1), (LAP.t, TURN.k, TURN.t)
assert REG10_C == (5856, 2272) and CORNER == (5856, (SG[1] + SG[3]) / 2), (REG10_C, CORNER)
# H on the hall's floor, 32 or more from its walls and the pier (the player stands on it, the pier's sill not under him)
assert (LH[0] + 32 + Walk.R <= REG10_H[0] <= LH[2] - 32 - Walk.R and LH[1] + 32 + Walk.R <= REG10_H[1] <= LH[3] - 32 - Walk.R
        and (REG10_H[1] - Walk.R) - PIER125[3] >= 32), REG10_H
# heights: out of 125 the player stands on its sill (8 up) with the double level in the gallery; stepped down into the
# hall, the double is 8 under the gallery's floor, on the branch's and the plate's
assert TURN.dz == F125_Z - LINK_Z == 8 and turned(TURN_K, TURN_M).dz == R13_Z - LINK_Z == -8, (TURN.dz, turned(TURN_K, TURN_M).dz)
BRANCH = (REG10_C[0] - 96, 2368, REG10_C[0] + 96, SG[1])                    # 192 wide, from the sealed gallery south
ROOM13 = (BRANCH[0], 1856, 6080, BRANCH[1])
G13_WALL = (GD[2], 1856, BRANCH[0], 2176)                                   # the garden's east wall there: the door, the window
# the ground is free: no sector made so far (all of the level's rooms are) comes into the branch, the room or that
# wall, and no walk area does
for new in (BRANCH, ROOM13, G13_WALL):
    for i, poly in enumerate(m.polys):
        bx1, by1 = min(p[0] for p in poly), min(p[1] for p in poly)
        bx2, by2 = max(p[0] for p in poly), max(p[1] for p in poly)
        assert min(bx2, new[2]) <= max(bx1, new[0]) or min(by2, new[3]) <= max(by1, new[1]), ("not free", new, i, poly)
    for name_, a in W.areas.items():
        b = a["box"]
        assert min(b[2], new[2]) <= max(b[0], new[0]) or min(b[3], new[3]) <= max(b[1], new[1]), ("not free", new, name_, b)
# the branch: sealed, at the link hall's height, as the sealed gallery looks; open to the gallery; glass floor to
# ceiling where it meets Room 13 (the player in the room looks up it and cannot walk into it: the double is paper)
room(BRANCH, R13_Z, look("CO", "FC", "KC", 220, LINK_Z + 192, MINT), [((BRANCH[0], y, BRANCH[2], y + 64), dict(light=250)) for y in (2560, 2880)],
     name="branch", sealed=True)
R13_LOOK = look("EX", "FE", "KE", 208, LINK_Z + 192, PAPER)
# the megasphere's stand, the room's secret (as the lodge's plate and the island's), east of the plate, 48 from the wall
# and from the plate
R13_STAND = (5968, 2096, 6032, 2160)
# a cabinet in its south-east corner: a Pair in 110 and 109, into 110, would put the double on register 5's plate
# with the player standing there (64 from the stand)
R13_CAB = (6000, 1856, 6080, 2032)
room(ROOM13, R13_Z, R13_LOOK, grid(ROOM13, 1, 2, 224) + [plate(REG10_C), (R13_STAND, dict(up=16, special=1024, light=240, **dress(side="SR", ftex="GT"))),
                                                          (R13_CAB, block(48, "DT", "DS"))],
     name="room13")
# the plate's box 32 or more from the room's walls, the glass, the stand and the cabinet
_pb = plate_box(REG10_C)
assert (_pb[0] - ROOM13[0] >= 32 and ROOM13[2] - _pb[2] >= 32 and _pb[1] - ROOM13[1] >= 32 and BRANCH[1] - _pb[3] >= 32
        and R13_STAND[0] - _pb[2] >= 32 and R13_STAND[1] - R13_CAB[3] >= 64), _pb
m.line((BRANCH[0], BRANCH[1]), (BRANCH[2], BRANCH[1]), **TALL_GLASS)
register(10, "Room 13", plate_box(REG10_C), R13_Z, REG_TAG[10])
# its steel door through the garden's east wall, from the dais; a window beside it, seen from the dais (the
# megasphere, the plate and its lamp, the branch going off north); the plaque between them
R13_DOOR = steel_door((GD[2], 2080), (GD[2], 2144), (1, 0), R13_Z, REG_TAG[10], "gdais", "room13", thick=BRANCH[0] - GD[2])   # (not dressed over: shut, its face is its upper)
pane_y(1872, 1984, GD[2], BRANCH[0], z=R13_Z, sill=16, top=144)
over((GD[2], 1872), (GD[2], 1984), "LB")                                    # (the garden's wall and the room's over and under it)
over((BRANCH[0], 1872), (BRANCH[0], 1984), "EX")

# =================================================================================================
# DOORS, THINGS, COMPANY
# =================================================================================================
m.thing(768, -352, 1, angle=90)                                             # the start: the visitors' waiting room, facing its
                                                                            # shut BROWN face (the prologue: LODGE below; until
                                                                            # 2026-12-20 the pass hall at START, facing north)
ajarmap.door(m, RED, 1150, 320, angle=90)                                   # RED leans in the pass hall
ajarmap.door(m, GREEN, 7840, 3232, frame=112)                               # GREEN hangs in the east yard's 112
ajarmap.door(m, BLUE, 128, 5248, angle=0)                                   # BLUE: the long cellar's far end
ajarmap.door(m, YELLOW, 5248, 5280, angle=270)                              # YELLOW: in the kiosk
ajarmap.door(m, VIOLET, 6656, 3264, angle=0)                                # VIOLET: the east strongroom
ajarmap.door(m, PINK, 6848, 1344, angle=180)                                # PINK: the tower's strongroom
ajarmap.pair(m, TEAL, (3072, 4448, 270), (3584, 4448, 270))                 # both TEAL leaves: the drawing office
ajarmap.pair(m, ORANGE, (5184, 3840, 90), (6656, 5440, 180))                # both ORANGE leaves: the pond court

# --- signs: at the pass desks and the turnstiles; by register 6's tower and register 7's frame --------
plaque((1024, 768), (1152, 768), (0, 1), "LB", "PASSES STAMPED")
plaque((1152, 2560), (1280, 2560), (0, -1), "LB", "PASSES STAMPED")
plaque((3392, 3712), (3520, 3712), (0, 1), "LB", "PASSES STAMPED")
plaque((3584, 2176), (3712, 2176), (0, 1), "LB", "PASSES STAMPED")
plaque((6976, 3712), (7104, 3712), (0, 1), "LB", "WAY OUT ONLY")
plaque((6144, 3712), (6272, 3712), (0, -1), "LB", "WAY OUT ONLY")
plaque((5760, 768), (5760, 896), (-1, 0), "PU", "WAY OUT ONLY")
plaque((6208, 576), (6208, 704), (1, 0), "PU", "REGISTER 6 THE STAIR")
plaque((6848, 4672 + BH_DY), (6848, 4800 + BH_DY), (1, 0), "LB", "REGISTER 7 BOATHOUSE")
plaque((4736, 4832), (4864, 4832), (0, 1), "CO", "REGISTER 4 BALCONY", z=U)   # beside the balcony's door (the last: it adds a picture)
# Room 13's (2026-12-02; their pictures are OWN_SIGNS, see plaque()): beside frame 125 in the link hall, and on the
# garden's wall between the room's window and its door, over the dais
plaque((3424, 3200), (3552, 3200), (0, -1), "LB", "REGISTER 10 ROOM 13", z=LINK_Z, own=True)    # (32 clear of the pier: seen whole from the hall)
plaque((GD[2], 2000), (GD[2], 2064), (1, 0), "LB", "ROOM 13", z=R13_Z, own=True)
# the courts' pass desks' (2026-12-05), each on the wall beside its desk. The pond court's is the first four's picture
# (the same wall, the same place in its 64); the east yard's (32 along in its 64) and the tower yard's (its wall PU) are
# new pictures, so OWN_SIGNS, after Room 13's: no picture of MAP11's SIGNS or MAP21's is renamed
plaque((7328, 2752), (7456, 2752), (0, -1), "LB", "PASSES STAMPED", own=True)
plaque((5568, 3712), (5696, 3712), (0, -1), "LB", "PASSES STAMPED")
plaque((6016, 64), (6144, 64), (0, -1), "PU", "PASSES STAMPED", own=True)

# --- weapons in MAP18's order (shotgun, chaingun, super shotgun, rocket launcher, plasma), the rest ----
NOROOM = []
TAKEN = [(896, 352, 16)]                     # (x, y, radius): what stands where, for the placer below


def item(kind, x, y):
    m.thing(x, y, kind)
    TAKEN.append((x, y, 16))


def halton(i, b):
    f, r = 1.0, 0.0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


AVOID = [n for n in W.nodes if any(w in n["label"] for w in ("frame", "far side", "steel", "squeeze", "turnstile", "doorway",
                                                             "odd face", "mouth", "way in", "way out", "door", "drop", "steps",
                                                             "brass", "hole"))]


def spot(area, r=20, k0=0, within=None, gap=40):
    """A free place for a thing of radius r in `area`: 48 off its walls,
    clear of its furniture, of every other thing (by `gap` between them), of
    the doorways and frames' fronts, 128 or more from any odd face or gate,
    not near the start (a Halton sequence over the area: the same every
    build). `within`: only in that part of the area (a box). A smaller `gap`
    still keeps two bodies' square boxes apart while it is over 0.42 of
    their radii's sum (20 for two of radius 20): VIOLET's wave in the
    narrow lane needs it (2026-11-24; with 40 only 2 of its 8 had room)."""
    a = W.areas[area]
    b, obs = a["box"], a["obst"]
    if within:
        b = (max(b[0], within[0]), max(b[1], within[1]), min(b[2], within[2]), min(b[3], within[3]))
    for k in range(k0 + 1, k0 + 5000):
        x = round((b[0] + 40 + r + halton(k, 2) * (b[2] - b[0] - 80 - 2 * r)) / 8) * 8
        y = round((b[1] + 40 + r + halton(k, 3) * (b[3] - b[1] - 80 - 2 * r)) / 8) * 8
        if any(o[0] - r - 24 < x < o[2] + r + 24 and o[1] - r - 24 < y < o[3] + r + 24 for o in obs):
            continue
        if any(math.hypot(x - tx, y - ty) < r + tr + gap for tx, ty, tr in TAKEN):
            continue
        if any(math.hypot(x - n["x"], y - n["y"]) < 96 for n in AVOID):
            continue
        if any(seg_dist((x, y), a_, b_) < 128 + r for a_, b_ in ODD_LINES):
            continue
        if math.hypot(x - 896, y - 352) < 320:
            continue
        TAKEN.append((x, y, r))
        return x, y
    NOROOM.append(area)
    return b[0] + 64, b[1] + 64


def seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(a[0] + t * dx - p[0], a[1] + t * dy - p[1])


def scatter(area, kind, n, r=16, within=None):
    for _ in range(n):
        item(kind, *spot(area, r, within=within))


def hold(area, x, y, r):
    """A fixed place for a thing of radius r in `area`, kept from spot() from
    now on: it must be as clear as spot() would have it."""
    b, obs = W.areas[area]["box"], W.areas[area]["obst"]
    assert b[0] + 48 + r <= x <= b[2] - 48 - r and b[1] + 48 + r <= y <= b[3] - 48 - r, (area, x, y)
    assert not any(o[0] - r - 24 < x < o[2] + r + 24 and o[1] - r - 24 < y < o[3] + r + 24 for o in obs), (area, x, y)
    assert not any(math.hypot(x - tx, y - ty) < r + tr + 40 for tx, ty, tr in TAKEN), (area, x, y)
    assert not any(math.hypot(x - n["x"], y - n["y"]) < 96 for n in AVOID), (area, x, y)
    assert not any(seg_dist((x, y), a_, b_) < 128 + r for a_, b_ in ODD_LINES), (area, x, y)
    TAKEN.append((x, y, r))
    return x, y


item(2001, 896, 448)                                                        # shotgun: the pass hall, ahead of the start
item(2008, 832, 448)
item(2008, 960, 448)
item(2002, 448, 1248)                                                       # chaingun: the duty room (register 1)
item(2048, 512, 1568)
item(82, 3456, 2624)                                                        # super shotgun: the canteen
item(2049, 3328, 2624)
item(2003, 4288, 5376)                                                      # rocket launcher: the upper store
item(2046, 4544, 5376)
item(2004, 1408, 5248)                                                      # plasma rifle: the long cellar's east end
item(17, 1408, 5184)
item(2013, 960, 3040)                                                       # a soul sphere in the porter's lodge (secret)
item(83, 6048, 4800)                                                        # a megasphere on the island (secret)
item(2018, 7392, 3104)                                                      # green armour: the east yard
item(2019, 4320, 1408)                                                      # blue armour: the garden, by the gazebo
item(8, 1408, 3600)                                                         # a backpack: the first office
item(2013, 6848, 1440)                                                      # a soul sphere: the tower's strongroom (register 6)
# the east strongroom, against VIOLET's ambush (2026-11-24): along its west wall a rocket launcher between two boxes
# of rockets, along its north wall a cell pack, a box of shells and a soul sphere (VIOLET at 6656, 3264; the door
# in the east wall at 3200..3264)
for kind, x, y in ((2046, 6512, 3184), (2003, 6512, 3264), (2046, 6512, 3344), (17, 6592, 3344), (2049, 6672, 3344),
                   (2013, 6752, 3344)):
    item(kind, x, y)
# VIOLET's ambush's fixed places (below), kept from everything else: the cyberdemon in the yard's middle on the
# strongroom door's axis, seen through the doorway; the arch-vile in the yard's north-east corner
CYBER, VILE = 16, 64
CYBER_AT = hold("eastyard", 7456, 3232, 40)
VILE_AT = hold("eastyard", 7744, 3584, 20)
# the kiosk, against YELLOW's ambush (2026-11-25): along its west inside wall a box of rockets, a cell pack and a box
# of shells, along its east one a soul sphere and two medikits (YELLOW at 5248, 5280; the door in the north side)
for kind, x, y in ((2046, 5168, 5184), (17, 5168, 5248), (2049, 5168, 5312), (2013, 5328, 5184), (2012, 5328, 5248),
                   (2012, 5328, 5312)):
    item(kind, x, y)
# YELLOW's ambush's two arch-viles (below), kept from everything else: one on each way round the pond, both over
# 1200 from the kiosk, whose glass lets their sight through but no shots (an arch-vile's reach is 896)
# Room 13 (register 10, 2026-12-02): a megasphere on its stand (the secret) and two cell packs, beyond the plate as seen
# from the garden's window and door
for kind, x, y in ((83, (R13_STAND[0] + R13_STAND[2]) / 2, (R13_STAND[1] + R13_STAND[3]) / 2), (17, 6024, 2192), (17, 6024, 2288)):
    item(kind, x, y)
VILE_N_AT = hold("pond", 5696, 3904, 20)                                    # the north bank, west of the boat store
VILE_E_AT = hold("pond", 6624, 5216, 20)                                    # the south-east corner, the east bank's foot
AMMO = [("passhall", 2011, 2), ("forecourt", 2008, 3), ("forecourt", 2007, 2), ("lobby", 2007, 2),
        ("gallery", 2049, 1), ("gallery", 2048, 1), ("gallery", 2012, 1), ("lobby", 2008, 2), 
        ("canteen", 2049, 1), ("canteen", 2012, 1), ("kitchen", 2048, 1), ("kitchen", 2011, 2), ("officew1", 2049, 1),
        ("officew2", 2048, 1), ("lane", 2049, 1), ("eastyard", 2049, 1), ("eastyard", 2048, 1), ("linkvest", 2012, 1),
        ("stairhall", 2049, 1), ("upper", 2049, 1), ("upper", 2046, 1), ("upper", 2012, 2), ("drawing", 2046, 1),
        ("drawing", 2049, 1), ("nosize", 2012, 1), ("office1", 2046, 1), ("office2", 2048, 1),
        ("upperstore", 2046, 2), ("pond", 2049, 1), ("pond", 2046, 2), ("pond", 2012, 2), ("bigstore", 2049, 1),
        ("bigstore", 2012, 1), ("blanding", 2049, 1), ("stores", 2049, 1), ("stores", 17, 1), ("stores", 2012, 2),
        ("boiler", 17, 1), ("blanding", 2046, 1), ("cellar", 17, 2), ("cellar", 2012, 3), ("cellar", 2047, 2),
        ("garden", 2049, 2), ("garden", 2046, 3), ("garden", 17, 2), ("garden", 2012, 5), ("garden", 2048, 2),
        ("toweryard", 2046, 2), ("toweryard", 2012, 2), ("toweryard", 2047, 1)]
for area, kind, n in AMMO:
    scatter(area, kind, n)

# --- monsters, area by area (none in a sealed room, none within 128 of an odd face or a gate) --------
COMPANY = {
    "passhall": [ZOMBIE] * 3 + [SERGEANT] * 2,
    "forecourt": [ZOMBIE] * 3 + [IMP] * 4 + [SERGEANT] * 2 + [DEMON],
    "lobby": [ZOMBIE] * 2 + [IMP] * 3 + [SERGEANT] * 2 + [CHAINGUNNER],
    "gallery": [IMP] * 5 + [ZOMBIE] * 3 + [SERGEANT] * 2 + [CHAINGUNNER] * 2 + [SPECTRE, DEMON],
    "vestibule": [IMP],
    "reading": [IMP] * 2 + [SPECTRE],
    "readingway": [ZOMBIE],
    "canteen": [IMP] * 4 + [SERGEANT] * 2 + [ZOMBIE] * 2 + [DEMON] * 2 + [CHAINGUNNER],
    "kitchen": [IMP] * 2 + [DEMON, SPECTRE],
    "link": [IMP] * 2 + [KNIGHT],
    "linkvest": [ZOMBIE] * 2 + [IMP] * 2,
    "lane": [IMP] * 4 + [SERGEANT] * 2 + [CHAINGUNNER],
    "eastyard": [IMP] * 3 + [SERGEANT] * 2 + [KNIGHT, REVENANT],
    "officew1": [IMP] * 2 + [SERGEANT],
    "officew2": [IMP] * 2 + [CHAINGUNNER],
    "basementstair": [ZOMBIE] * 2,
    "stairhall": [IMP] * 2 + [SERGEANT],
    "upper": [ZOMBIE] * 2 + [IMP] * 4 + [SPECTRE],
    "nosize": [IMP] * 2 + [KNIGHT],
    "drawing": [IMP] * 3 + [SERGEANT, REVENANT],
    "office0": [IMP] * 2 + [SERGEANT],
    "office1": [IMP] * 2 + [KNIGHT],
    "office2": [IMP] * 2 + [CHAINGUNNER],
    "upperstore": [IMP] * 2 + [REVENANT, SPECTRE],
    "pond": [IMP] * 4 + [SERGEANT] * 3 + [CACO] * 3 + [KNIGHT] * 2 + [REVENANT] * 2 + [DEMON] * 2,
    "bigstore": [IMP] * 2 + [SERGEANT],
    "blanding": [IMP] * 2,
    "stores": [IMP] * 4 + [SERGEANT] * 2 + [KNIGHT, CACO],
    "boiler": [IMP] * 2 + [REVENANT, MANCUBUS],
    "bpassage": [ZOMBIE] * 3,
    "cellar": [IMP] * 4 + [SPECTRE] * 2 + [CHAINGUNNER] * 2 + [KNIGHT] + [REVENANT] * 2,
    "garden": [IMP] * 7 + [SERGEANT] * 4 + [CHAINGUNNER] * 2 + [DEMON] * 4 + [SPECTRE] * 5 + [CACO] * 3 + [KNIGHT] * 3
              + [REVENANT] * 3 + [CHAINGUNNER] * 2 + [MANCUBUS, BARON],
    "toweryard": [IMP] * 4 + [SERGEANT] * 2 + [CACO, REVENANT],
}
RADIUS = {DEMON: 30, SPECTRE: 30, CACO: 31, MANCUBUS: 48, KNIGHT: 24, BARON: 24, CYBER: 40}
# set by hand where the room is small for its frames (2026-12-02: with the link hall's third frame, 125, its pier and
# the side door, the places spot() allows are two patches either side of the middle; the placer put a thing in the
# middle of the west one and found no room for the third). Closer together than spot()'s 40: 20 between bodies, their
# square boxes apart; each place one spot() allows
COMPANY_AT = {"link": [(3208, 3272), (3240, 3328), (3448, 3312)]}


def placed(area, r, x, y, gap=20):
    a = W.areas[area]
    assert not any(o[0] - r - 24 < x < o[2] + r + 24 and o[1] - r - 24 < y < o[3] + r + 24 for o in a["obst"]), (area, x, y)
    assert not any(math.hypot(x - tx, y - ty) < r + tr + gap or max(abs(x - tx), abs(y - ty)) < r + tr for tx, ty, tr in TAKEN), (area, x, y)
    assert not any(math.hypot(x - n["x"], y - n["y"]) < 96 for n in AVOID), (area, x, y)
    assert not any(seg_dist((x, y), a_, b_) < 128 + r for a_, b_ in ODD_LINES), (area, x, y)
    TAKEN.append((x, y, r))
    return x, y


for area, kinds in COMPANY.items():
    a = W.areas[area]["box"]
    for i, kind in enumerate(kinds):
        if area in COMPANY_AT:
            x, y = placed(area, RADIUS.get(kind, 20), *COMPANY_AT[area][i])
        else:
            x, y = spot(area, RADIUS.get(kind, 20))
        m.thing(x, y, kind, angle=round(math.degrees(math.atan2((a[1] + a[3]) / 2 - y, (a[0] + a[2]) / 2 - x)) / 45) * 45 % 360)

# --- supplies for VIOLET's ambush (2026-11-24; the strongroom's are above): scattered in the yard and in the
# lane's east end, where its second wave comes
LANE_EAST = (6080, EL[1], 6784, EL[3])
for kind, n in ((2046, 1), (17, 1), (2049, 1), (2012, 2)):
    scatter("eastyard", kind, n)
for kind in (2049, 2048, 2012):
    scatter("lane", kind, 1, within=LANE_EAST)
# --- supplies for YELLOW's ambush (2026-11-25; the kiosk's are above): scattered in the pond court
for kind, n in ((2046, 2), (17, 2), (2049, 2), (2048, 1), (2012, 4)):
    scatter("pond", kind, n)


# --- ambushes: on the first take of each door, and when a register is signed (cause 50 + its number) --
def ambush(cause, kind, area, n, within=None, gap=40, **k):
    ajarmap.ambush(m, cause, kind, *[spot(area, RADIUS.get(kind, 20), within=within, gap=gap) for _ in range(n)], **k)


ambush(10 + RED, ZOMBIE, "forecourt", 3, angle=270)                       # RED, at the start: the forecourt wakes
ambush(10 + RED, IMP, "forecourt", 2, angle=270, after=3)
ambush(10 + GREEN, IMP, "reading", 2, angle=180, near=900)                  # GREEN: the reading corridor, the canteen
ambush(10 + GREEN, DEMON, "canteen", 2, angle=180, after=3)
ambush(10 + BLUE, KNIGHT, "stores", 2, angle=0)                             # BLUE: the basement
ambush(10 + BLUE, REVENANT, "boiler", 1, angle=180, after=3)
# YELLOW: the pond court, 25 strong (Vadim, 2026-11-25: "ambush when yellow door taken could be bigger, couple
# arch-vhiles and more monsters"). A first wave at once in the court and round the kiosk, then the court, the east
# and north banks, the first arch-vile on the north bank (6 s), the second at the east bank's foot and two spectres
# on the south bank (10 s). The arch-viles from "Short stay" up, the rest thinned as ambushers are; 25 where there
# were 5 (20 more, a multiple of four) keeps the thinning of the ambushers after these as it was. The arch-viles
# raise what fell in the court: its 16 placed monsters and the earlier ambushes'. Cover: the seven piers
PC_KIOSK_SIDE = (4928, 4480, 5568, 5568)
PC_EAST_BANK, PC_NORTH_BANK, PC_SOUTH_BANK = (6400, 3712, 6848, 5568), (4928, 3712, 6848, 4224), (5568, 5248, 6848, 5568)
ambush(10 + YELLOW, CACO, "pond", 2, angle=270)
ambush(10 + YELLOW, KNIGHT, "pond", 2, within=PC_KIOSK_SIDE, angle=270)
ambush(10 + YELLOW, IMP, "pond", 4, within=PC_KIOSK_SIDE, angle=270)
ambush(10 + YELLOW, SERGEANT, "pond", 3, angle=270, after=2)
ambush(10 + YELLOW, CHAINGUNNER, "pond", 2, angle=270, after=2)
ambush(10 + YELLOW, REVENANT, "pond", 2, within=PC_EAST_BANK, angle=180, after=4)
ambush(10 + YELLOW, MANCUBUS, "pond", 1, within=PC_EAST_BANK, angle=180, after=4)
ambush(10 + YELLOW, DEMON, "pond", 3, within=PC_NORTH_BANK, angle=270, after=4)
ajarmap.ambush(m, 10 + YELLOW, VILE, VILE_N_AT, angle=225, after=6, skill=2)
ambush(10 + YELLOW, CACO, "pond", 2, angle=270, after=6)
ajarmap.ambush(m, 10 + YELLOW, VILE, VILE_E_AT, angle=180, after=10, skill=2)
ambush(10 + YELLOW, SPECTRE, "pond", 2, within=PC_SOUTH_BANK, angle=180, after=10)
# VIOLET: the east yard and the lane's east end, 21 strong (Vadim, 2026-11-24: "bigger ambush ... arch-vile and
# cyberdemon"). The cyberdemon (80 wide: no way out of the yard is) is seen through the strongroom's doorway;
# it and the arch-vile from "Short stay" up, the rest thinned as ambushers are. 21 in all keeps the thinning of
# the ambushers after these as it was with 5 (ajarmap.ambush: every one takes its turn in the count)
ajarmap.ambush(m, 10 + VIOLET, CYBER, CYBER_AT, angle=180, skill=2)
ambush(10 + VIOLET, KNIGHT, "eastyard", 2, angle=180)
ambush(10 + VIOLET, IMP, "eastyard", 4, angle=180)
ambush(10 + VIOLET, IMP, "lane", 4, within=LANE_EAST, gap=20, angle=0, after=3)
ambush(10 + VIOLET, CHAINGUNNER, "lane", 2, within=LANE_EAST, gap=20, angle=0, after=3)
ambush(10 + VIOLET, REVENANT, "lane", 2, within=LANE_EAST, gap=20, angle=0, after=3)
ambush(10 + VIOLET, DEMON, "eastyard", 3, angle=180, after=5)
ambush(10 + VIOLET, CACO, "eastyard", 2, angle=180, after=5)
ajarmap.ambush(m, 10 + VIOLET, VILE, VILE_AT, angle=225, after=9, skill=2)
ambush(10 + PINK, REVENANT, "toweryard", 2, angle=180)                      # PINK: the tower yard, the garden
ambush(10 + PINK, MANCUBUS, "garden", 1, angle=0, after=4)
ambush(10 + TEAL, SERGEANT, "upper", 3, angle=180)                          # TEAL: the upper corridor, the drawing office
ambush(10 + TEAL, SPECTRE, "drawing", 2, angle=90, after=2)
ambush(10 + ORANGE, SOUL, "pond", 3, angle=90)                              # ORANGE: the pond court
ambush(10 + ORANGE, IMP, "pond", 2, angle=90, after=3)
ambush(50 + 1, SERGEANT, "forecourt", 2, angle=90)                         # the duty room signed: the forecourt, the lobby
ambush(50 + 1, IMP, "lobby", 2, angle=270, after=2, near=900)
ambush(50 + 2, IMP, "stairhall", 3, angle=270, near=800)                    # the stack signed: the stair hall
ambush(50 + 3, ZOMBIE, "gallery", 3, angle=0, near=900)                     # the side room signed: the gallery
ambush(50 + 4, DEMON, "garden", 3, angle=90, near=1200)                     # the hall with no stair signed: the garden
ambush(50 + 5, KNIGHT, "eastyard", 1, angle=180, near=1000)                 # the gallery signed: the east yard, the link
ambush(50 + 5, IMP, "linkvest", 2, angle=90, after=2)
ambush(50 + 6, REVENANT, "toweryard", 1, angle=180)                         # the stair signed: the tower yard
ambush(50 + 6, IMP, "toweryard", 2, angle=180, after=2)
ambush(50 + 7, CACO, "pond", 1, angle=180)                                  # the boathouse signed: the pond court
ambush(50 + 7, SERGEANT, "pond", 2, angle=180, after=2)
# Room 13 signed (cause 60, 2026-12-02): six in the garden's north-east, two revenants and four imps a moment later,
# waiting to see the player there (he comes to the room's door over the dais); last of the ambushers, so that the
# thinning of every one before them is as it was (on "Resident" all six; fewer below, as every register's company)
G_NE = (4672, 1344, 5552, 2176)
ambush(50 + 10, REVENANT, "garden", 2, within=G_NE, angle=225, near=1200)
ambush(50 + 10, IMP, "garden", 4, within=G_NE, angle=225, after=2, near=1200)



# =================================================================================================
# THE MEASURE: THE REGISTERS BY THE RULE'S GEOMETRY, THE STAGES, THE COURTS (checked when built)
# =================================================================================================
STEP_DEPTH = 32                              # every flight here (ajarmap.stairs(depth=32))


def step_floor(ramp, c):
    """The floor of a flight at c along it, as ajarmap.stairs builds it: step i (from c0) at z0 + (z1 - z0) (i + 1) // n."""
    axis, c0, z0, c1, z1 = ramp
    n = round(abs(c1 - c0) / STEP_DEPTH)
    assert c0 < c1 and n * STEP_DEPTH == c1 - c0, ramp
    if c < c0:
        return z0
    if c >= c1:
        return z1
    return z0 + (z1 - z0) * (int((c - c0) // STEP_DEPTH) + 1) // n


_BANDS = {}


def step_bands(ramp, lo, hi, z, tol):
    """Where along a flight (centres, lo..hi) the player stands with his feet within tol of z: on the highest
    floor his body (32 across) is over (the engine's rule), the steps as built. Each band is widened by 1 (the
    centres are tried a unit apart)."""
    key = (ramp, lo, hi, z, tol)
    if key not in _BANDS:
        out, cur = [], None
        for c in range(int(math.floor(lo)), int(math.ceil(hi)) + 1):
            h = max(step_floor(ramp, c - Walk.R + 0.001), step_floor(ramp, c), step_floor(ramp, c + Walk.R - 0.001))
            ok = abs(h - z) <= tol
            if ok and cur is None:
                cur = c
            if not ok and cur is not None:
                out.append((cur - 1, c))
                cur = None
        if cur is not None:
            out.append((cur - 1, int(math.ceil(hi)) + 1))
        _BANDS[key] = out
    return _BANDS[key]


def standable(area, r, z, tol=TOL_Z, off=()):
    """Whether the player can stand somewhere in the rectangle r of `area`
    with his feet within `tol` of z: the area less his radius, less its
    obstacles grown by it. A flight of steps by its steps as built and the
    player on the highest floor under him (2026-12-02; until then taken as a
    slope, which missed places: Room 13's search, PLAN.md). `off`: boxes
    his centre may not be in, edges and all (the pass desks: AjarPassDesk)."""
    a = W.areas[area]
    b, g = a["box"], Walk.R
    x1, y1, x2, y2 = max(r[0], b[0] + g), max(r[1], b[1] + g), min(r[2], b[2] - g), min(r[3], b[3] - g)
    if x1 > x2 or y1 > y2:
        return False
    if a["ramp"]:
        axis = a["ramp"][0]
        assert axis == "y", a["ramp"]
        return any(_free(a, (x1, max(y1, lo), x2, min(y2, hi)), off) for lo, hi in step_bands(a["ramp"], b[1], b[3], z, tol))
    if abs(a["z"] - z) > tol:
        return False
    return _free(a, (x1, y1, x2, y2), off)


def _free(a, r, off=()):
    """Whether some of the rectangle r is clear of the area's obstacles grown by the player's radius (and of the
    boxes `off`, edges and all: grown by half a unit, as the centres tried are strictly inside or not)."""
    x1, y1, x2, y2 = r
    if x1 > x2 or y1 > y2:
        return False
    g = Walk.R
    obs = [(o[0] - g, o[1] - g, o[2] + g, o[3] + g) for o in a["obst"]] + [(o[0] - .5, o[1] - .5, o[2] + .5, o[3] + .5) for o in off]
    xs = sorted({x1, x2} | {v for o in obs for v in (o[0], o[2]) if x1 < v < x2})
    ys = sorted({y1, y2} | {v for o in obs for v in (o[1], o[3]) if y1 < v < y2})
    for xa, xb in list(zip(xs, xs[1:])) or [(x1, x2)]:
        for ya, yb in list(zip(ys, ys[1:])) or [(y1, y2)]:
            cx, cy = (xa + xb) / 2, (ya + yb) / 2
            if not any(o[0] < cx < o[2] and o[1] < cy < o[3] for o in obs):
                return True
    return False


_REACH = {}


def reach(node, opened):
    """The areas and nodes the player gets to on foot from `node`, through no
    portal (drops, turnstiles and squeezes taken), with the steel doors
    `opened` open."""
    key = (node, frozenset(opened))
    if key not in _REACH:
        dist, _ = W.dijkstra(node, opened=opened, portals=False)
        _REACH[key] = ({a for i in dist for a in W.nodes[i]["areas"]}, set(dist))
    return _REACH[key]


PLAIN = (RED, GREEN, BLUE, YELLOW, VIOLET, PINK)
NAME = {**ajarmap.NAMES, TEAL: "TEAL", ORANGE: "ORANGE"}


def crossings():
    """Every crossing one move can make: each plain door in each frame, in
    through the frame or in through its far side; a Pair in each ordered
    pair of frames; the building's own portals."""
    out = []
    for c in PLAIN:
        for f in sorted(FRAMES):
            out.append((f"{NAME[c]} in {f}, into {f}", FRAMES[f], FARS[c], ("door", c, f, "in")))
            out.append((f"{NAME[c]} in {f}, into its far side", FARS[c], FRAMES[f], ("door", c, f, "back")))
    for f in sorted(FRAMES):
        for g in sorted(FRAMES):
            if f != g:
                out.append((f"a Pair in {f} and {g}, into {f}", FRAMES[f], FRAMES[g], ("pair", f, g)))
    for name, S, D in CROSS:
        out.append((name, S, D, ("own", name)))
    return [(n, S, D, crossing(S, D), key) for n, S, D, key in out]


def stage_sets():
    """The stages, as the steel doors open in order, and what each adds."""
    return [("the gatehouse", set()), ("the block's ground floor", {REG_TAG[1]}),
            ("the stair hall and the upper floor", {REG_TAG[1], REG_TAG[2]}),
            ("the basement", {REG_TAG[1], REG_TAG[2], REG_TAG[3]}),
            ("the garden, the balcony and the grounds", {REG_TAG[1], REG_TAG[2], REG_TAG[3], REG_TAG[4]})]


STAGE_AREAS = [
    {"passhall", "forecourt", "dais", "nightway"},
    {"dutyroom", "cwsouth", "cwnorth", "stretch", "lobby", "gallery", "vestibule", "vdais", "reading", "readingway", "canteen",
     "kitchen", "link", "linkvest", "lane", "eastyard", "officew1", "officew2"},
    {"stairhall", "flight", "toplanding", "upper", "drawing", "office0", "office1", "office2", "upperstore"},
    {"basementstair", "basestairs", "blanding", "stores", "boiler", "bpassage", "cellar"},
    {"gardensteps", "garden", "nosize", "toweryard", "towerhead", "towerflight", "towerfoot", "balcony", "pond", "littlestore",
     "bigstore", "gdais"},
]
# the chain: the steel doors that can be open before register n is signed (the lodge's and the footbridge's
# are taken as open, as everywhere in the measure). 1 -> 2 -> 3 -> 4 -> the pond court -> 7 -> the tower yard
# -> 6; 5 is free once the upper floor is open (TEAL is there)
# 10 (Room 13, 2026-12-02) can be signed once TEAL is at hand (after 2): its door is open before 3, 4, 7, 5 and 6 can
# be; and before 10 every other
BEFORE = {1: (), 2: (1,), 3: (1, 2, 5, 10), 4: (1, 2, 3, 5, 10), 7: (1, 2, 3, 4, 5, 10), 5: (1, 2, 3, 4, 6, 7, 10),
          6: (1, 2, 3, 4, 5, 7, 10), 10: (1, 2, 3, 4, 5, 6, 7)}
# the answers meant that a player carries on with anyway: (register, the door, the frame)
MEANT_HUNG = ((1, RED, 101), (2, GREEN, 102), (3, RED, 103), (4, BLUE, 104), (7, GREEN, 113))
COURTS = {"eastyard": "the east yard", "pond": "the pond court", "toweryard": "the tower yard"}
APART = {"nightroom": "the night room (the way out: by the chain only)", "island": "the island (by its footbridge: register 9)",
         "strongroom5": "the east strongroom (register 5)", "strongroom6": "the tower's strongroom (register 6)",
         "kiosk": "the kiosk (register 7)", "room13": "Room 13 (register 10)"}


def seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(a[0] + t * dx - p[0], a[1] + t * dy - p[1])


def stubs_alone():
    """Every portal's stub (the dark space behind its line) touches no sector
    but its own recess: one that did would be a hole in a wall."""
    bad = []
    edges = {}
    for i, poly in enumerate(m.polys):
        for a, b in zip(poly, poly[1:] + poly[:1]):
            edges.setdefault((a[0] == b[0], a[0] if a[0] == b[0] else a[1]), []).append(
                (min(a[1], b[1]) if a[0] == b[0] else min(a[0], b[0]), max(a[1], b[1]) if a[0] == b[0] else max(a[0], b[0]), i))
    ports = [e for e in PORTS.values() if e["name"].startswith(("frame", "far", "brass", "doorway", "the stretch", "the big"))]
    for e in ports:
        (x1, y1), (x2, y2) = ends(e)
        s = ajarmap.STUB
        q = [(x1, y1), (x2, y2), (x2 + e["inn"][0] * s, y2 + e["inn"][1] * s), (x1 + e["inn"][0] * s, y1 + e["inn"][1] * s)]
        own = [i for i, poly in enumerate(m.polys) if sorted(poly) == sorted(q)]
        if len(own) != 1:
            bad.append(f"{e['name']}: no stub found")
            continue
        for a, b in list(zip(q, q[1:] + q[:1]))[1:]:                    # its three walls (the first edge is its line)
            vert = a[0] == b[0]
            key = (vert, a[0] if vert else a[1])
            lo, hi = sorted((a[1], b[1]) if vert else (a[0], b[0]))
            for l2, h2, i in edges.get(key, ()):
                if i != own[0] and min(hi, h2) - max(lo, l2) > 0:
                    bad.append(f"{e['name']}'s stub touches sector {i} at {a}-{b}")
    return bad


DESK_NAME = {"passhall": "the pass hall", "lobby": "the lobby", "linkvest": "the link vestibule", "garden": "the garden",
             "eastyard": "the east yard", "pond": "the pond court", "toweryard": "the tower yard"}


def desks_in(area):
    """The pass desks on the floor of `area`."""
    b = W.areas[area]["box"]
    return [d for d in DESKS if d[0] < b[2] and b[0] < d[2] and d[1] < b[3] and b[1] < d[3]]


def on_desk(p):
    return [k for k, d in enumerate(DESKS, 1) if d[0] <= p[0] <= d[2] and d[1] <= p[1] <= d[3]]


def walk_from(seeds, opened):
    """W's walk (W.dijkstra) from several nodes at once, each at its own distance."""
    adj = W.graph()
    dist = dict(seeds)
    todo = [(d, i) for i, d in seeds.items()]
    heapq.heapify(todo)
    while todo:
        d, i = heapq.heappop(todo)
        if d > dist[i]:
            continue
        for j, c, kind, tag in adj[i]:
            if kind == "door" and tag not in opened:
                continue
            if d + c < dist.get(j, 1e18):
                dist[j] = d + c
                heapq.heappush(todo, (d + c, j))
    return dist


def in_sight(area, p, q):
    """Whether the player walks straight from p to q in `area` (no obstacle grown by his radius between)."""
    g = Walk.R
    return not any(Walk.crosses(p, q, (o[0] - g, o[1] - g, o[2] + g, o[3] + g)) for o in W.areas[area]["obst"])


def seeds_at(area, p):
    """The walk's nodes of `area` the player at p walks straight to, and how far."""
    return {i: math.hypot(n["x"] - p[0], n["y"] - p[1]) for i, n in enumerate(W.nodes)
            if area in n["areas"] and in_sight(area, p, (n["x"], n["y"]))}


def to_desk(dist, k):
    """The walk to desk k (1..): to a node of its area, then straight to the nearest point of its box (the player's
    centre on its edge is on it); None if it is not reached."""
    box, area = DESKS[k - 1], DESK_AREA[k - 1]
    best = None
    for i, d in dist.items():
        n = W.nodes[i]
        if area not in n["areas"]:
            continue
        q = (min(max(n["x"], box[0]), box[2]), min(max(n["y"], box[1]), box[3]))
        if in_sight(area, (n["x"], n["y"]), q):
            v = d + math.hypot(q[0] - n["x"], q[1] - n["y"])
            best = v if best is None else min(best, v)
    return best


def desks_measured(meant, has, all_open, n_carried, bad):
    """The pass desks (2026-12-05: seven, one in each court too; PLAN.md, Owed, MAP19 B). A desk puts the double
    back on the player whenever his centre is on it, its edges and all (AjarPassDesk): no answer may need him to
    stand there; each desk is reached on foot from its place's way in; and what the courts' three shorten."""
    lines = []
    # --- no desk takes an answer's standing place: every answer of one crossing, the meant ones at MEANT_Z, and the
    # places the tests stand in (ANSWERS: 5, 6 and 10 by their laps, 8 by the covered way)
    checked, touched, lost = 0, [], []
    for n, r in sorted(REGISTERS.items()):
        tol = REG_TOL.get(n, TOL_Z)
        for name, key, where, M in r["one"]:
            checked += 1
            Q, zt = M.box(r["box"]), r["z"] + M.dz
            g = Walk.R
            on = []
            for a in where:
                b = W.areas[a]["box"]
                x1, y1, x2, y2 = max(Q[0], b[0] + g), max(Q[1], b[1] + g), min(Q[2], b[2] - g), min(Q[3], b[3] - g)
                on += [a for d in desks_in(a) if x1 <= d[2] and d[0] <= x2 and y1 <= d[3] and d[1] <= y2]
            if on:
                touched.append(f"register {n}: {name} (in {', '.join(sorted(set(on)))})")
            if not any(standable(a, Q, zt, tol, off=desks_in(a)) for a in where):
                lost.append(f"register {n}: {name} (standing in {', '.join(where)})")
    for n, name, area in meant:
        M, r = has(n, name, area), REGISTERS[n]
        if M and not standable(area, M.box(r["box"]), r["z"] + M.dz, MEANT_Z, off=desks_in(area)):
            lost.append(f"register {n}, the answer meant: {name} (standing in {area}, within {MEANT_Z})")
    for n, (name, at) in sorted(ANSWERS.items()):
        if on_desk(at):
            lost.append(f"register {n}: {name}, the player at {at} is on desk {on_desk(at)}")
    if lost:
        bad.append("a pass desk takes an answer's standing place: " + "; ".join(lost))
    lines.append(f"    the pass desks and the answers: {checked} answers of one crossing, the {len(meant)} meant (within "
                 f"{MEANT_Z}) and the {len(ANSWERS)} places the tests stand in, each with the {len(DESKS)} desks taken "
                 f"from where the player may stand (his centre on one, edges and all): {len(lost) or 'none'} lost room; "
                 f"{len(touched) or 'none'} {'touches' if len(touched) == 1 else 'touch'} a desk and keep{'s' if len(touched) == 1 else ''} "
                 f"room off it (the {n_carried} shifts carried anyway: a desk only takes room from them, not measured again)"
                 + "".join(f"\n        lost: {x}" for x in lost)
                 + "".join(f"\n        touches: {x}" for x in touched))
    # --- each desk in its area, the player can stand on it, reached on foot from its place's way in (a court's: its
    # squeeze or its drop; a room's: the start), every steel door open
    ways_in = {}
    for i, j, c, kind in W.arcs:
        for a in W.nodes[j]["areas"]:
            if a not in W.nodes[i]["areas"] and kind in ("squeeze", "drop"):
                ways_in.setdefault(a, []).append((j, kind))
    reached = []
    for k, (box, area) in enumerate(zip(DESKS, DESK_AREA), 1):
        a = W.areas[area]
        b = a["box"]
        if not (b[0] <= box[0] and box[2] <= b[2] and b[1] <= box[1] and box[3] <= b[3]) or not standable(area, box, a["z"]):
            bad.append(f"desk {k} is not on the floor of {area}: {box}")
        froms = ways_in.get(area, []) if area in COURTS else [(START, "the start")]
        if not froms:
            bad.append(f"desk {k} ({area}): no way in to reach it from")
        for node, kind in froms:
            d = to_desk(W.dijkstra(node, opened=all_open)[0], k)
            if d is None:
                bad.append(f"desk {k} ({area}) is not reached on foot from {kind}")
            else:
                reached.append(f"desk {k} ({DESK_NAME.get(area, area)}) {d:.0f} from {'its ' + kind if node != START else kind}")
    lines.append("    the pass desks reached on foot (to the desk's edge; every steel door open): " + ", ".join(reached))
    # --- off the courts' ways: no shortest walk between two of a court's ways (its ways in and out, frames, far sides,
    # doors: the walk's nodes but the corners round obstacles) goes over its desk (figures, not a fact the build needs)
    for area, cname in COURTS.items():
        ways = [i for i, n in enumerate(W.nodes) if area in n["areas"] and not n["label"].endswith("corner")]
        over_, pairs = [], 0
        for u in ways:
            _, prev = W.dijkstra(u, opened=all_open)
            for v in ways:
                if v == u or v not in prev:
                    continue
                pairs += 1
                path = W.path(prev, v)
                for p, q in zip(path, path[1:]):
                    P_, Q_ = W.nodes[p], W.nodes[q]
                    if area in P_["areas"] and area in Q_["areas"] and any(
                            Walk.crosses((P_["x"], P_["y"]), (Q_["x"], Q_["y"]), d) for d in desks_in(area)):
                        over_.append(f"{W.nodes[u]['label']} to {W.nodes[v]['label']}")
                        break
        lines.append(f"    {cname}: the shortest walks between its {len(ways)} ways ({pairs}): "
                     + (f"{len(over_)} over its desk: {'; '.join(over_)}" if over_ else "none over its desk"))
    # --- what the courts' desks shorten: the walk to the nearest desk from each court's way in and from its middle
    # (the free place nearest the middle of its box), with the first four desks and with all seven
    for area, cname in COURTS.items():
        a = W.areas[area]
        b = a["box"]
        mid = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        cands = sorted(((x, y) for x in range(int(b[0]), int(b[2]) + 1, 16) for y in range(int(b[1]), int(b[3]) + 1, 16)),
                       key=lambda p: (math.hypot(p[0] - mid[0], p[1] - mid[1]), p))
        free = next(p for p in cands if standable(area, (*p, *p), a["z"]) and seeds_at(area, p))
        out = []
        for what, seeds in [(f"its {kind}", {node: 0.0}) for node, kind in ways_in.get(area, [])] + [
                (f"its middle ({free[0]}, {free[1]})", seeds_at(area, free))]:
            dist = walk_from(seeds, all_open)
            best = {}
            for n_ in (4, len(DESKS)):
                ds = [(to_desk(dist, k), k) for k in range(1, n_ + 1)]
                ds = [x for x in ds if x[0] is not None]
                best[n_] = min(ds) if ds else (None, None)
            (d4, k4), (d7, k7) = best[4], best[len(DESKS)]
            out.append(f"from {what}: {d4:.0f} to desk {k4} ({DESK_NAME[DESK_AREA[k4 - 1]]}) with four, {d7:.0f} to desk {k7} "
                       f"with seven ({d4 - d7:.0f} shorter)")
        lines.append(f"    {cname}, the nearest desk (on foot, every steel door open): " + "; ".join(out))
    return lines


def measure():
    lines, bad = [], []
    adj = W.graph()
    X = crossings()
    lines.append(f"MAP19: {len(m.polys)} sectors, {len(W.areas)} walk areas, {len(W.nodes)} nodes, {len(FRAMES)} frames, "
                 f"{len(FARS)} far sides, {len(CROSS)} crossings of the building's own; {len(X)} crossings measured")
    # --- the stages: each one piece on foot (the building's own portals walked), opened in order -------
    seen_before = set()
    for (name, opened), want in zip(stage_sets(), STAGE_AREAS):
        dist, _ = W.dijkstra(START, opened=opened)
        got = {a for i in dist for a in W.nodes[i]["areas"]} - set(APART)
        new = got - seen_before
        want_all = seen_before | want
        if got != want_all:
            bad.append(f"stage '{name}': on foot it reaches {sorted(got - want_all)} too and not {sorted(want_all - got)}")
        back, _ = W.dijkstra(START, opened=opened, reverse=True)
        stuck = sorted({W.nodes[i]["label"] for i in dist if i not in back})
        if stuck:
            bad.append(f"stage '{name}': no way back on foot from {stuck[:6]}")
        lines.append(f"    stage '{name}' (steel open: {sorted(t - 1900 for t in opened) or 'none'}): {len(new)} areas more, "
                     f"one piece on foot")
        seen_before = got
    all_open = set(REG_TAG.values()) | {LODGE_TAG, BRIDGE_TAG}
    dist, _ = W.dijkstra(START, opened=all_open)
    got = {a for i in dist for a in W.nodes[i]["areas"]}
    lost = sorted(set(W.areas) - got - W.sealed - set(APART))
    if lost:
        bad.append(f"areas nobody reaches on foot: {lost}")
    # every node too, not only every area: an area counts as reached as soon as a node it shares with another
    # area is (a gap's middle), and so the drawing office passed while its counter shut the way in (2026-11-24)
    apart = W.sealed | set(APART)
    unreached = [n for i, n in enumerate(W.nodes) if i not in dist and not n["areas"] & apart]
    if unreached:
        bad.append("nodes nobody reaches on foot: "
                   + ", ".join(f"{n['label']} ({'/'.join(sorted(n['areas']))}) at ({n['x']:g}, {n['y']:g})" for n in unreached))
    # --- the courts: in with empty hands, out with a door in hand ----------------------------------------
    for area, name in COURTS.items():
        ins = [kind for i, j, c, kind in W.arcs if area in W.nodes[j]["areas"] and area not in W.nodes[i]["areas"]]
        outs = [kind for i, j, c, kind in W.arcs if area in W.nodes[i]["areas"] and area not in W.nodes[j]["areas"]]
        if not set(ins) & {"squeeze", "drop"} or "turnstile" not in outs:
            bad.append(f"{name}: in {ins}, out {outs}")
        lines.append(f"    {name}: in by {', '.join(sorted(set(ins)))}; out by {', '.join(sorted(set(outs) - {'squeeze'}))}")
    # --- odd faces: no frame or far side within 112 ---------------------------------------------------
    near = min((seg_dist(e["mouth"], a, b), e["name"]) for e in list(FRAMES.values()) + list(FARS.values()) if "mouth" in e
               for a, b in ODD_LINES)
    if near[0] < 112:
        bad.append(f"{near[1]} is {near[0]:.0f} from a one-sided doorway's face or gate")
    bad += stubs_alone()
    if NOROOM:
        bad.append(f"no room for things in {sorted(set(NOROOM))}")
    # --- the registers -----------------------------------------------------------------------------------
    ANSWERS.clear()
    for n, r in sorted(REGISTERS.items()):
        P, z, tol = r["box"], r["z"], REG_TOL.get(n, TOL_Z)
        opened = all_open - {r["opens"], r["bridge"]}
        one, at16 = [], 0
        for name, S, D, M, key in X:
            areas, _ = reach(D["node"], opened)
            Q, zt = M.box(P), z + M.dz
            where = [a for a in sorted(areas) if standable(a, Q, zt, tol)]
            if where:
                one.append((name, key, where, M))
            if tol != TOL_Z and any(standable(a, Q, zt) for a in areas):
                at16 += 1
        r["one"] = one
        lines.append(f"    register {n} ({r['name']}): {len(one)} answers of one crossing"
                     + (f" at its tolerance of {tol} ({at16} it would have at {TOL_Z})" if tol != TOL_Z else "")
                     + "".join(f"\n        {name} (standing in {', '.join(w)})" for name, key, w, M in one))
    # --- no register signed by accident (2026-11-24: register 4 was, by GREEN in 102 kept on the upper floor):
    # a shift the player carries anyway, the meant hanging of another register (both ways) or a passage of the
    # building's own as it is really walked, must not put the double on a plate while that register can still
    # be unsigned (both the crossing's near side and the standing place reached with the doors of BEFORE)
    carried = []
    for k, colour, f in MEANT_HUNG:
        carried.append((f"{NAME[colour]} in {f}, into {f}", FRAMES[f], FARS[colour], crossing(FRAMES[f], FARS[colour]), k))
        carried.append((f"{NAME[colour]} in {f}, into its far side", FARS[colour], FRAMES[f], crossing(FARS[colour], FRAMES[f]), k))
    carried.append(("the covered way going north (the odd face, the stretch, its way out)", CW_FACE, CW_MOUTH,
                    crossing(X_OUT_P, CW_MOUTH) @ crossing(CW_FACE, X_IN_P), 0))
    carried.append(("the covered way's odd face (into the stretch, standing in it)", CW_FACE, X_IN_P, crossing(CW_FACE, X_IN_P), 0))
    carried += [(name, S, D, crossing(S, D), 0) for name, S, D in CROSS
                if name.startswith("fixed doorway") or name.startswith("the boat store's door")]
    accidental = []
    for n in sorted(BEFORE):
        r = REGISTERS[n]
        opened = {REG_TAG[k] for k in BEFORE[n]} | {LODGE_TAG, BRIDGE_TAG}
        near_, _ = W.dijkstra(START, opened=opened)
        found = []
        for name, S, D, M, owner in carried:
            if owner == n or S["node"] not in near_:
                continue
            areas, _ = reach(D["node"], opened)
            where = [a for a in sorted(areas) if standable(a, M.box(r["box"]), r["z"] + M.dz, REG_TOL.get(n, TOL_Z))]
            if where:
                found.append(f"{name} (standing in {', '.join(where)})")
        accidental.append((n, found))
        if found:
            bad.append(f"register {n} is signed by accident (steel open before it: {list(BEFORE[n]) or 'none'}): {found}")
    lines.append(f"    accidental answers ({len(carried)} shifts carried anyway: the answers meant of the others, both ways; the "
                 f"covered way north, whole and into the stretch; the boat store's door; the gazebo's eight): "
                 + ", ".join(f"register {n} {len(f) or 'none'}" for n, f in accidental)
                 + "".join(f"\n        register {n}: {x}" for n, f in accidental for x in f))
    # what each register was meant for (PLAN.md), and what it must not be
    def has(n, name, area=None):
        for nm, key, where, M in REGISTERS[n]["one"]:
            if nm == name and (area is None or area in where):
                return M
        return None

    meant = [(1, "RED in 101, into 101", "forecourt"), (2, "GREEN in 102, into 102", "reading"),
             (3, "RED in 103, into 103", "forecourt"), (4, "BLUE in 104, into 104", "toplanding"),
             (7, "GREEN in 113, into 113", "reading"), (9, "the boat store's door (into the big store)", "bigstore")]
    for n, name, area in meant:
        M = has(n, name, area)
        if M and not standable(area, M.box(REGISTERS[n]["box"]), REGISTERS[n]["z"] + M.dz, MEANT_Z):
            M = None
        if not M:
            bad.append(f"register {n}: the answer meant ({name}, standing in {area}) does not put the double on its plate")
        else:
            ANSWERS[n] = (name, M(REGISTERS[n]["centre"]))
    for n, colour in ((2, RED), (3, GREEN)):
        no = [nm for nm, key, w, M in REGISTERS[n]["one"] if key[:3] == ("door", colour, 100 + n)]
        if no:
            bad.append(f"register {n} is answered by {NAME[colour]} in {100 + n}: {no}")
    for n in (5, 6, 10):
        if REGISTERS[n]["one"]:
            bad.append(f"register {n} has answers of one crossing: {[nm for nm, *_ in REGISTERS[n]['one']]}")
    # the porter's lodge: just out of the covered way (its odd face, then the stretch's way out)
    M = crossing(X_OUT_P, CW_MOUTH) @ crossing(CW_FACE, X_IN_P)
    at = M(REGISTERS[8]["centre"])
    if not (abs(at[0] - CW_OUT_AT[0]) < 1 and abs(at[1] - CW_OUT_AT[1]) < 1 and standable("cwnorth", (*at, *at), G)):
        bad.append(f"the porter's lodge's plate is not where the covered way puts the double: {at}")
    ANSWERS[8] = ("the covered way, going north", at)
    # --- the laps -------------------------------------------------------------------------------------
    for n, (S, D), ks, mid, k0 in ((5, (FRAMES[106], FRAMES[105]), (4, 5, 6), LINK_MID, LINK_LAPS),
                                   (6, (FRAMES[107], FRAMES[108]), (2, 3, 4), FOOT_MID, STAIR_LAPS)):
        L, Mk, r = crossing(S, D), Tf(), REGISTERS[n]
        opened = all_open - {r["opens"], r["bridge"]}
        areas, _ = reach(D["node"], opened)
        out = []
        for k in range(1, max(ks) + 1):
            Mk = L @ Mk
            if k in ks:
                where = [a for a in sorted(areas) if standable(a, Mk.box(r["box"]), r["z"] + Mk.dz)]
                out.append(f"{k} laps: {', '.join(where) or 'nowhere'}")
                if k == k0:
                    at = Mk(r["centre"])
                    ANSWERS[n] = (f"a Pair in {S['name'][6:]} and {D['name'][6:]}, {k} laps", at)
                    if abs(at[0] - mid[0]) > 1 or abs(at[1] - mid[1]) > 1 or abs(r["z"] + Mk.dz - W.z_at(
                            "link" if n == 5 else "towerfoot", *mid)) > MEANT_Z:
                        bad.append(f"register {n}: {k} laps put the double on its plate with the player at {at}, not {mid}")
        lines.append(f"    register {n}, the laps (the player standing anywhere he can walk to from the frame he comes "
                     f"out of): {'; '.join(out)}")
    # --- round the corner (register 10, 2026-12-02): k laps, the turn (into 106, out of 125), mm laps. The answer
    # meant (4, the turn, 2) puts the double on the plate's middle with the player on the hall's middle; a lap more or
    # less before or after the turn puts it on the plate from nowhere the player can stand (anywhere he walks to from
    # 105, which he comes out of, every steel door but 1910 open; the plate's whole box, at its height)
    r = REGISTERS[10]
    areas, _ = reach(FRAMES[105]["node"], all_open - {r["opens"]})
    out = []
    for k, mm in ((TURN_K, TURN_M), (TURN_K, TURN_M - 1), (TURN_K, TURN_M + 1), (TURN_K - 1, TURN_M), (TURN_K + 1, TURN_M)):
        Mk = turned(k, mm)
        Q, zq = Mk.inv().box(r["box"]), r["z"] - Mk.dz
        where = [a for a in sorted(areas) if standable(a, Q, zq, REG_TOL[10])]
        out.append(f"({k}, {mm}): {', '.join(where) or 'nowhere'}")
        if (k, mm) == (TURN_K, TURN_M):
            at = Mk.inv()(r["centre"])
            ANSWERS[10] = (f"{k} laps, the turn (106 to 125), {mm} laps", at)
            if (abs(at[0] - REG10_H[0]) > 1e-9 or abs(at[1] - REG10_H[1]) > 1e-9 or abs(zq - LINK_Z) > REG_TOL[10]
                    or not standable("link", (*at, *at), zq, REG_TOL[10])):
                bad.append(f"register 10: {k} laps, the turn and {mm} laps put the double on its plate with the player at {at}, "
                           f"not on the link hall's floor at {REG10_H}")
        elif where:
            bad.append(f"register 10: {k} laps, the turn and {mm} laps put the double on its plate (standing in {where})")
    lines.append(f"    register 10, round the corner (k laps, the turn, mm laps; the player standing anywhere he can walk "
                 f"to from 105): {'; '.join(out)}")
    # --- two crossings in a row (the plate's middle only) --------------------------------------------------
    grid_ = {}
    for a, d in W.areas.items():
        b = d["box"]
        for gx in range(int(b[0]) // 512, int(b[2]) // 512 + 1):
            for gy in range(int(b[1]) // 512, int(b[3]) // 512 + 1):
                grid_.setdefault((gx, gy), []).append(a)
    by_s = {}
    for c in X:
        by_s.setdefault(c[1]["node"], []).append(c)
    for n, r in sorted(REGISTERS.items()):
        opened = all_open - {r["opens"], r["bridge"]}
        count = 0
        for name1, S1, D1, M1, k1 in X:
            q1, z1 = M1(r["centre"]), r["z"] + M1.dz
            _, nodes1 = reach(D1["node"], opened)
            for s_node in nodes1 & by_s.keys():
                for name2, S2, D2, M2, k2 in by_s[s_node]:
                    q2 = M2(q1)
                    areas2 = None
                    for a in grid_.get((int(q2[0] // 512), int(q2[1] // 512)), ()):
                        if areas2 is None:
                            areas2 = reach(D2["node"], opened)[0]
                        if a in areas2 and standable(a, (*q2, *q2), z1 + M2.dz, REG_TOL.get(n, TOL_Z)):
                            count += 1
                            break
        r["two"] = count
    lines.append("    two crossings in a row that put the double on the plate's middle: "
                 + ", ".join(f"register {n} {r['two']}" for n, r in sorted(REGISTERS.items())))
    lines += desks_measured(meant, has, all_open, len(carried), bad)
    lines.append("    (not modelled: doors carried while walking (every steel door but the register's own is taken as "
                 "open), whether the door asked for can be at hand, things in the way, the double's own size, the "
                 "time it must stand; a stair is taken by its steps, the player on the highest floor under him)")
    return lines, bad


def script_names():
    """The registers' names as map19.zs has them (AjarPaper.RegisterName): they have to be these."""
    import re
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "zscript", "map19.zs")
    with open(path) as f:
        block = re.search(r"names\[\] = \{(.*?)\};", f.read(), re.S).group(1)
    return re.findall(r'"([^"]*)"', block)


ANSWERS = {}
assert LODGE_IN[0] <= REG8_C[0] - 64 and REG8_C[0] + 64 <= LODGE_IN[2] and LODGE_IN[1] <= REG8_C[1] - 64 <= REG8_C[1] + 64 <= LODGE_IN[3], REG8_C
assert ISLAND[0] <= REG9_C[0] - 64 and REG9_C[0] + 64 <= ISLAND[2] and ISLAND[1] <= REG9_C[1] - 64 <= REG9_C[1] + 64 <= ISLAND[3], REG9_C

import time as _time
_t0 = _time.time()
MEASURE, PROBLEMS = measure()
MEASURE[0] += f" ({_time.time() - _t0:.1f} s)"
_names = script_names()
with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "zscript", "map19.zs")) as _f:
    _zs = _f.read()
for _what, _want in (("PLATE_TOL", TOL_Z), ("ROOM13_TOL", REG_TOL[10])):
    if f"const {_what} = {_want};" not in _zs:
        PROBLEMS.append(f"map19.zs's {_what} is not {_want} (map_paper.py)")
for _n, _r in sorted(REGISTERS.items()):
    if _n >= len(_names) or _names[_n] != _r["name"]:
        PROBLEMS.append(f"register {_n} is \"{_r['name']}\" here and \"{_names[_n] if _n < len(_names) else ''}\" in map19.zs")
if PROBLEMS:
    raise SystemExit("MAP19: " + "; ".join(PROBLEMS) + "\n" + "\n".join(MEASURE))

# =================================================================================================
# THE GATE LODGE: the prologue (PLAN.md, "You are the far side"; src/zscript/lodge19.zs; the model tools/puzzle19pro.py)
# =================================================================================================
# New ground south of the pass hall (nothing was built at y < 256 for x < 1536), all of it at LZ, 48 over the hall's
# floor; of the hall only two stretches of its south wall change, the cell's glass (x 640..832) and the booth's open
# front (976..1232), either side of the street doors' picture (832..960), which stays. Nothing here is a walk area of
# the measure (it walks from START as before), no frame or far side of it is in FRAMES or FARS, nothing here draws on
# the level's randomness: the level from the hall on is the level as it was.
#   The visitors' waiting room (WR), sealed and touching nothing, south of y = -128: BROWN's far side in its north wall,
#     a bench, the lobby's clock (MAP29's, Map29Clock), the notice VISITORS: WAIT FOR THE PORTER; the start.
#   The glass cell (CELL) with frame I (INSPECTION) in its south wall: glass to the hall and to the staff side, both
#     stopping monsters' sight (blocksight) and, with the booth's lip, sound (two blocksound lines on every way out).
#   The staff side (STAFF, the porter's walk: the lane along the cell's glass, the staff room with its desk; the gap
#     under the cell and the strip, empty) behind staff rails (blockplayers). The porter's posts are where he sees it
#     as soon as a doorway opens (Vadim's word through Claude on Fable, 2026-12-20: "he has to see at once who hung
#     it"): at I in the lane behind the cell's rail, straight ahead of frame I (in view from the waiting room through
#     the leaf, and in full view in the cell); at II in the pen at the booth's lip, straight ahead of frame II (in view
#     through the leaf from the room, and from the hall's floor looking up into the booth).
#   The issue booth (BOOTH) with frame II (ISSUE), the porter's own, in its south wall, open to the hall over a lip 48
#     high: the one-way drop (nojump; a step is 24).
# His renderer (GLES) draws through an open door every subsector with a corner in front of the far end's portal line:
# so no sector here straddles the line of frame I (y 96) or frame II (y -48) or BROWN's far side (y -176): the staff
# side and the booth are cut in two at y 96 (tools/portalcheck.py).
LZ = 48
LODGE_LOOK = look("CK", "FC", "KC", 184, LZ + 160, PAPER)       # the gatehouse's rooms (the duty room's walls, 160 high)
FRAME_I, FRAME_II = 126, 127                                     # frame I, inspection; frame II, issue (the porter's own)
BROWN = ajarmap.BROWN                                            # the leaf, 22 (ajar.zs AjarDoor.BROWN; gfx.py BROWN)
GATE_PORTER_T, LODGE_LAMP_T, LODGE_KNOCK_T = 20680, 20681, 20682  # lodge19.zs: AjarGatePorter, AjarLodgeLamp, AjarLodgeKnocker
CLOCK_T = 20570                                                  # MAP29's clock on a wall (map29.zs Map29Clock): the lobby's
LODGE_SPOT = 1980                                                # MapSpots + k (lodge19.zs AjarLodge.SPOT): 1 the post at I,
                                                                 # 2 the desk, 3 the post at II, 4 the staff door, 5 START,
                                                                 # 6 the lane's end, 7 the staff room's west side
KNOCK_LINE = 1989                                                # BROWN's far side's mouth (USE: the knock); the knocker's tid
WR = (640, -448, 896, -192)
CELL = (640, 128, 832, 192)                                      # his part of the cell (64 deep, and the alcove)
LANE = (640, 192, 832, 240)                                      # the porter's, behind the rail (y 192): the post at I
LANE_E = (832, 192, 848, 240)                                    # the lane's way into the staff room (the side pane ends)
ALCOVE = (640, 112, 768, 128)                                    # frame I's alcove, 96 high: INSPECTION over it, 128 wide
GAP = (784, 96, 848, 128)                                        # under the cell, behind its rail (y 128): empty
STRIP = (784, 0, 848, 96)
STAFF_S, STAFF_N = (848, -32, 960, 96), (848, 96, 960, 240)
BOOTH_S, BOOTH_N, BOOTH_NE = (960, -32, 1280, 96), (960, 96, 1280, 192), (1048, 192, 1280, 240)
PEN = (960, 192, 1048, 240)                                      # the porter's, behind rails: the post at II
LIP_W, LIP = (976, 240, 1048, 256), (1048, 240, 1232, 256)       # the lip; its west end the pen's
LODGE_DESK = (896, 128, 952, 176)                                # the porter's desk, where it stamps on its way
WR_BENCH, WR_BACK = (704, -440, 832, -400), (704, -448, 832, -440)      # 64 clear either end (a 32 gap is a slot)
for box in (CELL, LANE, LANE_E, GAP, STRIP, STAFF_S, BOOTH_S, BOOTH_N, BOOTH_NE, PEN, LIP_W, LIP):
    room(box, LZ, LODGE_LOOK)
room(STAFF_N, LZ, LODGE_LOOK, [(LODGE_DESK, block(40, "DT", "DS"))])
m.sector(rect(*ALCOVE), floor=LZ, ceil=LZ + ajarmap.DOOR_H, light=184, **dress(wall="CK", ftex="FC", ctex="KC"))
room(WR, LZ, look("CK", "FC", "KC", 168, LZ + 160, PAPER),
     [(WR_BACK, dict(up=60, ftex="AJ9BU", side="AJ9BB")), (WR_BENCH, dict(up=20, ftex="AJ9BT", side="AJ9BS"))])
# the glass: to the hall (its sill 16, its head 128 over the lodge's floor) and to the staff side
pane_x(640, 832, 240, 256, z=LZ, sill=16, top=128)
pane_y(128, 192, 832, 848, z=LZ, sill=16, top=128)
for a, b in (((640, 240), (832, 240)), ((640, 256), (832, 256)), ((832, 128), (832, 192)), ((848, 128), (848, 192))):
    m.line(a, b, blocksight=True, blocksound=True)
over((640, 256), (832, 256), "LB")
over((640, 240), (832, 240), "CK")
# the booth's lip: open to the hall; monsters kept off it, sound kept in by its two lines
for x1, x2 in ((976, 1048), (1048, 1232)):
    m.line((x1, 256), (x2, 256), blockmonsters=True, blocksound=True)
    m.line((x1, 240), (x2, 240), blocksound=True)
    over((x1, 256), (x2, 256), "LB")
# the staff rails: the cell's south wall over the gap (x 784..832; 832..848 is the side pane's end), the lane's (y 192),
# the booth's west (to y 192), the pen's (y 192 and x 1048, through the lip)
m.cut((784, 128), (832, 128))
for a, b in (((784, 128), (832, 128)), ((640, 192), (832, 192)), ((960, -32), (960, 96)), ((960, 96), (960, 192)),
             ((960, 192), (1048, 192)), ((1048, 192), (1048, 240)), ((1048, 240), (1048, 256))):
    m.line(a, b, mid="AJRAIL", midboth=True, blockplayers=True, dontpegbottom=True)
# the frames: I faces north into the cell, II north into the booth; BROWN's far side south into the waiting room
ajarmap.recess(m, (672, 112), (736, 112), (0, -1), LZ, FRAME_I, far_id(RED))
ajarmap.recess(m, (992, -32), (1056, -32), (0, -1), LZ, FRAME_II, far_id(RED))
ajarmap.recess(m, (736, -192), (800, -192), (0, 1), LZ, far_id(BROWN), 101, far_colour=BROWN)
m.line((736, -192), (800, -192), id=KNOCK_LINE, special=130, args=(KNOCK_LINE,), playeruse=True, repeatspecial=True)
m.thing(768, -224, LODGE_KNOCK_T, id=KNOCK_LINE, angle=90)
# INSPECTION over frame I's alcove, ISSUE over frame II; the notice on the waiting room's east wall (MAP19's own signs:
# OWN_SIGNS, after Room 13's two, so that no other sign's name moves)
def own_named(a, b, out, part, words, oh=96):
    if LOOK:
        w = abs(a[0] - b[0]) + abs(a[1] - b[1])
        assert len(words) * 6 + 5 <= w, (words, w)
        key = (LOOK, part, words, I1._shift(a, b, out), w, oh)
        m.line(a, b, upper=OWN_SIGNS.setdefault(key, f"AJIZ{LOOK}{len(OWN_SIGNS):02d}"), dontpegtop=True, exact=True)
    PLAQUES.append((a, b, words))


own_named((640, 128), (768, 128), (0, -1), "CK", "INSPECTION")
own_named((992, -32), (1056, -32), (0, -1), "CK", "ISSUE")
plaque((896, -224), (896, -416), (1, 0), "CK", "VISITORS: WAIT FOR THE PORTER", z=LZ, own=True)
# the staff door in the staff side's south wall, which another porter comes out of (a picture: nothing is behind it)
if LOOK:
    m.cut((864, -32), (928, -32))
    m.line((864, -32), (928, -32), mid="AJ9SD", exact=True)
# the porter (args: the colour on its back, 0, its own frame), its leaf on its back; the lamp over the cell's glass;
# the clock on the waiting room's west wall
m.thing(704, 216, GATE_PORTER_T, angle=270, args=(BROWN, 0, FRAME_II))
ajarmap.door(m, BROWN, 704, 216, angle=270)
m.thing(736, 228, LODGE_LAMP_T, angle=270, height=110)
m.thing(642, -320, CLOCK_T, angle=0, height=72, args=(1, 100))
for k, (x, y, a) in enumerate(((704, 216, 270), (924, 200, 270), (1016, 216, 270), (888, -8, 90), (896, 352, 90),
                               (864, 216, 0), (870, 60, 90)), 1):
    m.thing(x, y, MAPSPOT, id=LODGE_SPOT + k, angle=a)

# --- the smoke runs' places (PaperTest, map19.zs): MapSpots, each turned the way in ------------------------
# PROG + n: where the player stands for register n's answer meant (ANSWERS; 5 and 6: after the laps);
# 3100 + (n - 100): 32 in front of frame n; 3200 + colour: of that far side; 3301..: of the building's own
# portals; 3401..: the courts' squeezes, turnstiles and the balcony
TEST_SPOTS = {}


def test_spot(tid, x, y, angle=0):
    TEST_SPOTS[tid] = (x, y, angle)
    m.thing(x, y, MAPSPOT, id=tid, angle=angle)


for n, (name_, at) in sorted(ANSWERS.items()):
    test_spot(PROG + n, at[0], at[1])
for n, e in sorted(FRAMES.items()):
    test_spot(3000 + n, W.nodes[e["node"]]["x"], W.nodes[e["node"]]["y"], angle_of(e["inn"]))
for c, e in sorted(FARS.items()):
    test_spot(3200 + c, W.nodes[e["node"]]["x"], W.nodes[e["node"]]["y"], angle_of(e["inn"]))
OWN = ["the covered way's odd face", "the covered way's mouth", "the stretch's way in", "the stretch's way out",
       "the boat store's odd face", "the boat store's mouth", "the big store's door"]
for k, name_ in enumerate(OWN):
    e = PORTS[name_]
    test_spot(3301 + k, W.nodes[e["node"]]["x"], W.nodes[e["node"]]["y"], angle_of(e["inn"]))
for n in (1, 2, 3, 4):
    for k, side in ((10, "a"), (20, "b")):
        e = PORTS[f"doorway {n}{side}"]
        test_spot(3300 + k + n, W.nodes[e["node"]]["x"], W.nodes[e["node"]]["y"], angle_of(e["inn"]))
for k, (i, angle) in enumerate(((EY_IN[0], 0), (EY_OUT[0], 180), (TY_IN[0], 0), (TY_OUT[0], 180), (PC_OUT[0], 270),
                                (BAL_DOOR[0], 0), (EY_OUT[1], 0), (TY_OUT[1], 0))):
    test_spot(3401 + k, W.nodes[i]["x"] - (8 if k == 5 else 0), W.nodes[i]["y"], angle)    # (3406: 32 before the balcony's door)

I1.m, CD.m = _theirs, _cd

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
