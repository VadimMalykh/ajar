"""The three back rooms of the town's line (PLAN.md, "MAP29: the fourth version as agreed" and "His answers
(2026-12-13)"): X1, X2 and X3, their ways out and the chain X3 -> X2 -> X1, one description for the two maps that
have them.

  MAP30 (tools/map_asyouwere.py) lays them where they stand on its ground, at each of its times (rooms()).
  MAP29 (tools/map_secondfix.py, the fourth version) lays X1 where MAP30 has it, and X2 and X3 with the chain between
  them as one body in the void south-east of the market (BODY_OFF), joined to the street and to X1 by fixed doorways
  (joint()): what the player sees and walks is MAP30's, the body only stands elsewhere.

Points are MAP30's NOW coordinates, which are MAP29's own (tools/map_asyouwere.py's head). A drawer `cp` is anything with
sector(poly, **k) and room(box, **k): MAP30's ajarthen copies, or MAP29's map shifted (Shifted).

The rooms are night rooms (ajarmap.way_home's plan and look): the door's far side in one end, a brass frame for that
door only in the other (only=5); X1 and X2 along x (far side west, frame east), X3 along y (far side south, frame
north). X3 drops into X2 by its chain (x 2784..2848 at 144, 48 down at X2's south wall), X2 into X1 by its own (x
2656..2720 at 96, 48 down at X1's south wall); X1 drops out into the hall (an opening x 2496..2560 at 48 in its south
wall, the hall at 0), X2 out at the exchange's front (its passage at 96, 88 over the pavement), X3 at the houses' front
(at 144, 136 over it).
"""
import ajarmap
from udmf import rect

X1, X2, X3 = 4, 5, 6                    # MAP30's regions AFTER (leak.zs): the sources 4, 5, 6
ROOM = {X1: (2480, -256, 2800, 0), X2: (2528, -1008, 2848, -752), X3: (2592, -1776, 2848, -1456)}
ALONG = {X1: "x", X2: "x", X3: "y"}     # its ends: west and east (x) or south and north (y)
FLOOR = {X1: 48, X2: 96, X3: 144}
COLOUR = {X1: ajarmap.BLUE, X2: ajarmap.YELLOW, X3: ajarmap.PINK}
HOME = {X1: 108, X2: 109, X3: 110}      # the brass frames, each for its room's door only
HALL = (2400, -368, 2560, -272)         # the hall from the street that X1 drops into (floor 0, ceiling 128)
X1_OUT = (2496, -272, 2560, -256)       # X1's way out: an opening in its south wall at its floor, into the hall
X2_OUT = (2400, -1008, 2528, -944)      # X2's: a passage at its floor to the exchange's front
X3_OUT = (2400, -1648, 2592, -1584)     # X3's: to the houses' front
CHAIN = {X2: (2656, -752, 2720, -256), X3: (2784, -1456, 2848, -1008)}  # the passage from the room into the next one
WAY_H = 96                              # the ways' height over their floor
ROOM_H = 160                            # the rooms' height
NIGHT = dict(wall="AJXW2", ftex="AJXG2", ctex="AJXC2", rug="AJXR2")    # a night room (ajarmap.way_home)
WAY = {k: v for k, v in NIGHT.items() if k != "rug"}                    # ... and a way out of one


def cells(cp, x, *, light, box=None):
    """Room x's floor and ceiling: way_home's nine cells, the runner from end to end (its light raised 30), `light`
    the rest. `box`: elsewhere than ROOM[x] (MAP29's body: the same room shifted is drawn by a Shifted drawer, not
    this)."""
    f = FLOOR[x]
    x1, y1, x2, y2 = box or ROOM[x]
    if ALONG[x] == "x":
        ajarmap.room(cp, [x1, x2], [y1, y1 + 96, y1 + 160, y2], lambda i, j: j == 1, ceil=f + ROOM_H, light=light,
                     floor=f, **NIGHT)
    else:
        ajarmap.room(cp, [x1, x1 + 96, x1 + 160, x2], [y1, y2], lambda i, j: i == 1, ceil=f + ROOM_H, light=light,
                     floor=f, **NIGHT)


def ends(x):
    """Room x's two ends: ((a, b) of the far side's mouth, (a, b) of the brass frame's, `out` of the far side: into its
    wall)."""
    x1, y1, x2, y2 = ROOM[x]
    if ALONG[x] == "x":
        return ((x1, y1 + 96), (x1, y1 + 160)), ((x2, y1 + 96), (x2, y1 + 160)), (-1, 0)
    return ((x1 + 96, y1), (x1 + 160, y1)), ((x1 + 96, y2), (x1 + 160, y2)), (0, -1)


def way(cp, box, x, *, light):
    """A way out of room x (its ways out, its chain): a passage `box` at the room's floor, WAY_H high, in the way's
    look."""
    cp.room(box, floor=FLOOR[x], ceil=FLOOR[x] + WAY_H, light=light, **WAY)


class Shifted:
    """The map `m` as a body drawn elsewhere sees it: points given in MAP30's coordinates, laid at (+dx, +dy) (as
    map_secondfix's _Now for NOW's square). The sectors it makes are noted (`made`), so that the map can hide their
    lines from the automap."""

    def __init__(self, m, dx, dy):
        self.m, self.dx, self.dy = m, dx, dy
        self.made = []

    def P(self, p):
        return (p[0] + self.dx, p[1] + self.dy)

    def sector(self, poly, **k):
        i = self.m.sector([self.P(p) for p in poly], **k)
        self.made.append(i)
        return i

    def room(self, box, **k):
        return self.sector(rect(*box), **k)

    def line(self, a, b, **k):
        self.m.line(self.P(a), self.P(b), **k)

    def cut(self, *pts):
        self.m.cut(*(self.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        self.m.thing(*self.P((x, y)), type, **k)

    def __getattr__(self, k):
        return getattr(self.m, k)


STUB_LOOK = dict(light=96, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")


def joint(m, n, a, a_out, b, b_out, *, floor, height=WAY_H, stub_a=80, stub_b=48, look=STUB_LOOK, a_sector=None,
          b_sector=None):
    """A fixed doorway (ajarmap.doorway's: line ids 150 + n and 250 + n, a leafless door fixed in it at load, so that
    monsters, shots and sight take it as any hung door) that is no opening in a wall but a passage's own cross-section:
    the passage on each side is the caller's and ends at the portal line, and the doorway shows nothing of itself
    (no recess, no trim, no mouth to USE), so that the two pieces read as one passage. `a` and `b` are the portal
    lines' ends ((x, y), (x, y)), each `out` points from its passage into its stub (the space a crossing thing's box
    needs past the line: deeper than a thing's radius and a step of its walk; ajarmap.STUB, DOOR4_STUB). A is the
    frame end: the frame thing and the fixed door stand in its passage. Both passages are at `floor` (the portal
    aligns floors: what crosses keeps its height over the floor). `a_sector`, `b_sector`: more for a stub's sector (a
    stub under a roof: its sky and the tag of the roof's slab); a stub's depth None: the caller makes that stub (and
    then the line's front is the side of the sector made first). Returns the two stubs' sector indices."""
    def stub(p, out, d, more):
        if d is None:                   # the caller's own (MAP29's under the roof: two pieces, two slabs)
            return None
        p1, p2 = p
        k = dict(dict(floor=floor, ceil=floor + height, **look), **(more or {}))
        return m.sector([p1, p2, (p2[0] + out[0] * d, p2[1] + out[1] * d), (p1[0] + out[0] * d, p1[1] + out[1] * d)],
                        **k)
    sa, sb = stub(a, a_out, stub_a, a_sector), stub(b, b_out, stub_b, b_sector)
    m.line(*a, id=150 + n, special=156, args=(250 + n, 0, 1, 1), **({} if sa is None else dict(back=sa)))
    m.line(*b, id=250 + n, special=156, args=(150 + n, 0, 1, 1), **({} if sb is None else dict(back=sb)))
    mid = ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)
    m.thing(mid[0] - a_out[0] * 8, mid[1] - a_out[1] * 8, ajarmap.FRAME_T, id=150 + n, height=0,
            args=(150 + n, 0, 0, 0, 0))
    m.thing(mid[0] - a_out[0] * 24, mid[1] - a_out[1] * 24, ajarmap.DOOR_T, args=(250 + n, 0, 150 + n, 1))
    return sa, sb
