"""MAP28's square on the night of the 13th as MAP22's square THEN (task square-28, 2026-12-13; PLAN.md, "The square with
the bus is one place: the reference, and what each map is brought to" and "MAP28: the square on the night of the 13th
as MAP22's THEN"). The reference is MAP22's square THEN as tools/map_dayreturn.py builds it since task map22-square2
("HOUSES ROUND THE SQUARE THEN, THE BUS A BLOCK", "THE GATE AND THE HIGH STREET"): this file is its port to MAP28, the
same walls and the same rules in MAP22's NOW coordinates, put at MAP28's place by Place (the last part's frame, MAP22 +
(2176, 704), and THEN's 4096: the common frame + (2176, 5824)), by night:

- gate(): the gateway in the square's south side, MAP22 THEN's: two stone piers 144 high under the sky, no lintel, the
  iron gate shut at the passage's far end; MAP29's fence from the street's west front to the west pier; behind it the
  forecourt and the High Street to its cross street, seen and never entered, their fronts to 512 under the sky at
  512, lit as MAP29's street is on the same night (its base light, its lamps and their pools: map_secondfix's
  STREET_LAMPS where MAP22's street has them, HS_LAMPS), the street clock on its post by the gate at 23.45;
- raise_square_sky(), houses(), depot(): the square's open ground to the sky at 512, a closing strip 8 deep along every
  edge with no open ground beyond it, the strips the houses' feet (a soffit at 144) and every edge of a foot on open
  ground the house's front 144..512 (MAP22's HOUSES22: MAP29's south houses, the museum's storeys, MAP09's houses east,
  the bus depot's own range over the lane's north side);
- sky_rule(): MAP22's sky rule (sky_rule22) for this square, asserted at the build.

The fronts are lit at the square's night light whatever the ground before them (the lamps' pools are the ground's: a
pool's light on a front made steps on MAP29's houses; here each front's side has its own light, lightabsolute).
"""
import ajarmap
from udmf import rect, _clockwise

SKY_LOW, SKY_TOP = ajarmap.BUS_H, 512    # the square's sky as first laid (the bus's height); its open air (MAP22's)
RING = 8                                 # a house's foot: the closing strip's depth
SOFFIT = "AJJ1SC"                        # the feet's soffit (MAP22's SOFFIT22 in look 1: the kiosk's and the shelter's)
HOUSE_W, HOUSE_M = "AJ29QW", "AJ29QM"    # MAP29's south houses (MAP08's storeys), the museum's storeys
HOUSES_W, HOUSES_E = "AJ8XS", "AJ9XS"    # the street's fronts: MAP08's houses (west), MAP09's (east)
STORE_FRONT, BLIND, BLIND_SLOT = "AJ8Y3", "AJ29W1", "AJ29W2"    # the department store, its blinds down
EXCH, EXCH_WIN, EXCH_PORCH, EXCH_SIGN = "AJ9Y1", "AJ9YB1", "AJ9YP1", "AJ29S2"     # the telephone exchange
FIRST_AID_FRONT = "AJ29FA"               # MAP29's first-aid post on the forecourt's west wall
DEPOT = "AJBD"                           # the lane's north side: the bus depot's street range (ajarmap.depot_front)
DEPOT_SIGN = (0, 384)                    # its name over the bus gate (MAP22's coordinates)
DEPOT_PHASE = -2176                      # its piers at every 128 of x as MAP30's (MAP22's coordinates)
# MAP22's look 1 walls laid by world position along the wall (look22: the "laid" slots), the depot's bus gate (MAP22's
# in pieces of 64), and the houses' fronts (as map_dayreturn's m.align): the same columns as MAP22's wherever a wall is
# cut. Not the benches' sides: MAP22 lays only its square's by their place (look22's hook), the gate's bench from each
# line's start, and the square's are bodies now (the reference's mend)
ALIGNED = {"AJJ1QF0", "AJJ1MS0", "AJJ1MW0", "AJJ1SS0", "AJJ1KS0", "AJJ1DB1", "AJ22GS",
           HOUSE_W, HOUSE_M, HOUSES_W, HOUSES_E, STORE_FRONT, BLIND, BLIND_SLOT, EXCH, EXCH_WIN}

# THE GATE AND THE HIGH STREET (map_dayreturn's, MAP22's coordinates)
GATE = (48, 176)                         # the gate's x
GATE_PIERS = ((32, 48), (176, 224))      # THEN's piers (the east one runs on to the street's east front)
GATE_Y, GATE_BACK = -640, -656           # the square's south side; the passage's far end, where the gate stands
GATE_STONE = "AJ22GP"                    # the piers' stone THEN
GATE_BARS = "AJ8XG"                      # MAP29's iron gate, 160 high, laid from the ground
HS = dict(WF=-128, EF=224, CW=(-48, 144), FORE_S=-960, END=-1856, CROSS=(-2048, -1856), CROSS_X=(-320, 416))
HS_PAVE = 8
HS_LOOK = dict(asphalt="AJJ1AS", slabs="AJJ1PV", soffit="AJJ1SC", kerb="AJ28DKB", fence="AJJ1QF0",
               seat="AJJ1BE", seat_side="AJJ1BE0")
EXCH_PORCH_BOX = (224, -1616, 256, -1488)
EXCH_DOOR = (-1584, -1520)
GATE_BENCH = dict(seat=(64, -872, 160, -848), back=(56, -880, 168, -872),
                  ends=((56, -872, 64, -848), (160, -872, 168, -848)))      # MAP29's BENCH, facing north to the gate
STREET_CLOCK = (160, -688)               # the street clock on its post (AjarTownStand)
STREET_CLOCK_T = 20222
CLOCK_AT_2345 = 5                        # AjarTownStand args[0] 5: look 1's post, its clock at 23.45 (town.zs)
HS_LAMPS = [(-104, -904), (28, -856), (-104, -1124), (-104, -1584), (200, -1344), (200, -1824)]   # MAP29's STREET_LAMPS
                                         # (map_secondfix, less (2176, 704)) as far as MAP22's street runs
LAMP = 2028

# the houses round the square: their name, the box in which a closing strip is that house's foot (the first box that
# holds it), the front over it (map_dayreturn.HOUSES22)
HOUSES = [("south", (-504, GATE_Y, HS["WF"], -568), HOUSE_W),
          ("museum", (-640, GATE_Y, -440, -40), HOUSE_M),
          ("north", (-640 + RING, 376, 640 - RING, 448), DEPOT),
          ("west", (-640, -40, -600, 448), HOUSE_W),
          ("east", (HS["EF"] - RING, GATE_Y, 640, 448), HOUSES_E)]
SQUARE_BOX = (-640, GATE_BACK, 640, 448)     # the square, its pockets, the strips round the bus, the lane, the street's mouth
BUS_BOX = (-400, 0, 400, ajarmap.BUS_H)      # the bus's footprint


class Place:
    """MAP22's NOW coordinates put at MAP28's square THEN (the last part's frame, then THEN's copy): the ajarmap pieces
    and map_dayreturn's code build here unchanged."""

    def __init__(self, m, dx, dy):
        self.__dict__.update(m=m, dx=dx, dy=dy)

    def P(self, p):
        return (p[0] + self.dx, p[1] + self.dy)

    def sector(self, poly, **k):
        return self.m.sector([self.P(p) for p in poly], **k)

    def line(self, a, b, **k):
        self.m.line(self.P(a), self.P(b), **k)

    def cut(self, *pts):
        self.m.cut(*(self.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        self.m.thing(*self.P((x, y)), type, **k)

    def __getattr__(self, k):
        return getattr(self.m, k)


def pools(spots, base, box, steps=((112, 25), (80, 50), (48, 80))):
    out = []
    for d, up in steps:
        for x, y in spots:
            a, b, c, e = max(x - d, box[0]), max(y - d, box[1]), min(x + d, box[2]), min(y + d, box[3])
            if a < c and b < e:
                out.append(((a, b, c, e), dict(light=min(255, base + up))))
    return out


def high_front(S, x, y1, y2, tex, windows=(), lit=None):
    """A run of a front at x from y1 to y2 in `tex`, the pieces starting at `windows` (y, texture) 64 long in theirs
    (map_dayreturn's); `lit` its own light."""
    k = dict(lit=lit) if lit is not None else {}
    cur = y1
    for y, w in sorted(windows):
        if cur < y:
            S.cut((x, cur), (x, y))
            S.line((x, cur), (x, y), mid=tex, **k)
        S.cut((x, y), (x, y + 64))
        S.line((x, y), (x, y + 64), mid=w, exact=True, **k)
        cur = y + 64
    if cur < y2:
        S.cut((x, cur), (x, y2))
        S.line((x, cur), (x, y2), mid=tex, **k)


def gate(S, light, sky_tag):
    """The gateway THEN (map_dayreturn's, THEN only there) and behind it the forecourt, the High Street and the cross
    street at its end, seen and never entered, by night. Returns the first sector made (the sky tag is given to them by
    the caller's pass)."""
    first = len(S.m.sectors)
    (p1, p2), (q1, q2) = GATE_PIERS
    wf, ef = HS["WF"], HS["EF"]
    street_sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=light)
    S.cut((wf, GATE_Y), (p1, GATE_Y), (GATE[0], GATE_Y), (GATE[1], GATE_Y), (q2, GATE_Y))
    S.sector(rect(wf, GATE_BACK, p1, GATE_Y), floor=0, ftex=HS_LOOK["slabs"], wall=HOUSES_W, **street_sky)
    pier = dict(street_sky, floor=SKY_LOW, ftex="AJTRIMF", wall=GATE_STONE, side=GATE_STONE)
    S.sector(rect(p1, GATE_BACK, p2, GATE_Y), **pier)
    S.sector(rect(q1, GATE_BACK, q2, GATE_Y), **pier)
    S.sector(rect(GATE[0], GATE_BACK, GATE[1], GATE_Y), floor=0, ftex=HS_LOOK["slabs"], wall=HOUSES_W, **street_sky)
    S.cut((q1, GATE_Y), (q1 + 16, GATE_Y))                      # (the east pier's face in MAP22's pieces: 176..192 one
    S.line((q1, GATE_Y), (q1 + 16, GATE_Y), lower=GATE_STONE, blocking=True, exact="lower")    # whatever pool
                                                                # crosses it; first, so that its pieces find it)
    for x1, x2 in GATE_PIERS:                                   # the piers' faces on the square's side
        S.line((x1, GATE_Y), (x2, GATE_Y), lower=GATE_STONE, blocking=True)
    for x in GATE:                                              # their returns to the passage, pegged as the faces
        S.line((x, GATE_BACK), (x, GATE_Y), lower=GATE_STONE)
    S.line((wf, GATE_Y), (p1, GATE_Y), mid=HS_LOOK["fence"], midboth=True, blocking=True, dontpegbottom=True,
           exact=True)
    # the forecourt with the gate's bench, the street (pavements and the carriageway), the cross street
    WF, EF, (CW1, CW2), FORE_S, END = wf, ef, HS["CW"], HS["FORE_S"], HS["END"]
    (XS1, XS2), (CS1, CS2) = HS["CROSS_X"], HS["CROSS"]
    seat = dict(ftex=HS_LOOK["seat"], side=HS_LOOK["seat_side"])
    open_ = dict(ceil=SKY_TOP, ctex="F_SKY1", light=light)
    box = (WF, FORE_S, EF, GATE_BACK)
    bl = dict(seat, light=light + 25)                           # (the bench in one light: no pool's edge across it)
    ajarmap.shaped(S, box, pools(HS_LAMPS, light, box) + [
        (GATE_BENCH["seat"], dict(bl, floor=16)), (GATE_BENCH["back"], dict(bl, floor=44)),
        (GATE_BENCH["ends"][0], dict(bl, floor=28)), (GATE_BENCH["ends"][1], dict(bl, floor=28))],
        floor=0, ftex=HS_LOOK["slabs"], wall=HS_LOOK["fence"], **open_)
    (sx1, sy1, sx2, sy2), (bx1, by1, bx2, by2) = GATE_BENCH["seat"], GATE_BENCH["back"]
    for a, b in (((bx1, by1), (bx2, by1)), ((sx1, sy2), (sx2, sy2)), ((bx1, sy2), (sx1, sy2)), ((sx2, sy2), (bx2, sy2))):
        S.line(a, b, exact="lower")                             # (its sides each one picture as MAP22's, whatever pool's
                                                                # edge on the ground cuts them)
    box = (WF, END, EF, FORE_S)
    ajarmap.shaped(S, box, pools(HS_LAMPS, light, box) + [((CW1, END, CW2, FORE_S), dict(floor=0, ftex=HS_LOOK["asphalt"]))],
                   floor=HS_PAVE, ftex=HS_LOOK["slabs"], side=HS_LOOK["kerb"], wall=HOUSES_W, **open_)
    box = (XS1, CS1, XS2, CS2)
    ajarmap.shaped(S, box, pools(HS_LAMPS, light, box) + [
        ((XS1, CS2 - 32, CW1, CS2), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"])),
        ((CW2, CS2 - 32, XS2, CS2), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"])),
        ((XS1, CS1, XS2, CS1 + 32), dict(floor=HS_PAVE, ftex=HS_LOOK["slabs"]))],
        floor=0, ftex=HS_LOOK["asphalt"], side=HS_LOOK["kerb"], wall=HOUSES_W, **open_)
    S.line((GATE[0], GATE_BACK), (GATE[1], GATE_BACK), mid=GATE_BARS, midboth=True, blocking=True, dontpegbottom=True,
           exact=True)
    # the exchange's porch, its shut door in a reveal, its sign under the porch's edge
    px1, py1, px2, py2 = EXCH_PORCH_BOX
    S.sector(rect(*EXCH_PORCH_BOX), floor=HS_PAVE, ceil=128, light=light - 16, wall=EXCH_PORCH, ftex=HS_LOOK["slabs"],
             ctex=HS_LOOK["soffit"])
    S.line((EF, py1), (EF, py2), upper=EXCH, dontpegtop=True, lit=light)
    S.sector(rect(px2, EXCH_DOOR[0], px2 + 4, EXCH_DOOR[1]), floor=HS_PAVE, ceil=HS_PAVE + 96, light=light - 40,
             wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line((px2, EXCH_DOOR[0]), (px2, EXCH_DOOR[1]), upper=EXCH_PORCH, dontpegtop=True)
    S.line((px2 + 4, EXCH_DOOR[0]), (px2 + 4, EXCH_DOOR[1]), mid="AJHDOR")
    S.cut((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]))
    S.line((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]), mid=EXCH_SIGN, upper=EXCH, dontpegtop=True, lit=light)
    # the fronts, in MAP29's order from the gate south, each at the night's light (no pool's steps on them)
    high_front(S, WF, FORE_S, GATE_Y, HOUSES_W, windows=((-848, FIRST_AID_FRONT),), lit=light)
    high_front(S, WF, END, FORE_S, STORE_FRONT, windows=((-1792, BLIND_SLOT), (-1664, BLIND), (-1536, BLIND),
                                                          (-1152, BLIND_SLOT), (-1024, BLIND)), lit=light)
    high_front(S, EF, -1360, GATE_Y, HOUSES_E, lit=light)
    high_front(S, EF, -1488, -1360, EXCH, windows=((-1472, EXCH_WIN),), lit=light)
    high_front(S, EF, END, -1616, EXCH, windows=((-1792, EXCH_WIN), (-1728, EXCH_WIN)), lit=light)
    for a, z, tex in (((XS1, CS2), (WF, CS2), STORE_FRONT), ((EF, CS2), (XS2, CS2), EXCH),
                      ((XS1, CS1), (XS1, CS2), HOUSES_W), ((XS2, CS1), (XS2, CS2), HOUSES_E),
                      ((XS1, CS1), (XS2, CS1), HOUSES_W)):
        S.line(a, z, mid=tex, lit=light)
    for x, y in HS_LAMPS:
        S.thing(x, y, LAMP)
    S.thing(*STREET_CLOCK, STREET_CLOCK_T, angle=90, args=(CLOCK_AT_2345,))
    return first


# --- the houses round the square (map_dayreturn's HOUSES ROUND THE SQUARE THEN) ---------------------------------------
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


def open_top(m, j):
    s = m.sectors[j]
    return s["ctex"] == "F_SKY1" and s["ceil"] == SKY_TOP


def raise_square_sky(cp):
    """The square's open ground up to SKY_TOP, its closing strips RING deep at SKY_LOW (map_dayreturn's)."""
    m = cp.m
    box = at(SQUARE_BOX, cp)
    low = [i for i, s in enumerate(m.sectors) if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW
           and inside(bbox(m.polys[i]), box)]
    for i in low:
        assert is_rect(m.polys[i]), f"MAP28's square: a sector that is not a rectangle {m.polys[i]}"
        m.sectors[i]["ceil"] = SKY_TOP
    on = {}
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
        for c1, c2 in zip(xs, xs[1:]):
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
    m, box = cp.m, at(SQUARE_BOX, cp)
    return {i: bbox(p) for i, p in enumerate(m.polys) if inside(bbox(p), box)}


def beside(rects, i):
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


def props_at(m, a, b):
    p = m.lineprops.get(frozenset((a, b)))
    if p is not None:
        return p
    for key, val in m.lineprops.items():
        if ajarmap._on(key, a, b):
            return dict(val, whole=tuple(key)) if val.get("exact") else val
    return {}


def front_over(m, a, b, tex, light):
    """The front `tex` from a house's foot (SKY_LOW) to the sky's edge (SKY_TOP) on the line a-b, top-pegged, at its own
    light."""
    for key in m.lineprops:
        if key != frozenset((a, b)) and len(key) == 2 and all(ajarmap._on(frozenset((a, b)), v, v) for v in key):
            raise ValueError(f"MAP28: a house's front {a}-{b}: the line {tuple(key)} lies inside it")
    m.lineprops[frozenset((a, b))] = dict(props_at(m, a, b), upper=tex, dontpegtop=True, lit=light)


def houses(cp, light):
    """The closing strips in the houses' boxes become their feet (a soffit at SKY_LOW), their outer corners closed, and
    every edge of a foot on open ground at SKY_TOP gets the house's front (map_dayreturn.houses22). Returns the feet and
    the fronts."""
    m = cp.m
    rects = square_rects(cp)
    boxes = [(name, at(box, cp), tex) for name, box, tex in HOUSES]
    foot = {}
    for i, b in rects.items():
        s = m.sectors[i]
        if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW:
            for name, box, tex in boxes:
                if inside(b, box):
                    foot[i] = (name, tex)
                    break
    feet = [rects[i] for i in foot]

    def covered(x1, y1, x2, y2):
        return any(g[0] <= x1 and x2 <= g[2] and g[1] <= y1 and y2 <= g[3] for g in feet)

    def inner(q):
        """q lies in the inner angle of two feet whose corner is a foot already (a foot cut 8 by 8 by a pool's edge,
        which MAP22's square has nowhere: its end is no house's corner)."""
        x1, y1, x2, y2 = q
        for dx in (-RING, RING):
            for dy in (-RING, RING):
                if covered(x1 + dx, y1, x2 + dx, y2) and covered(x1, y1 + dy, x2, y2 + dy) and \
                        covered(x1 + dx, y1 + dy, x2 + dx, y2 + dy):
                    return True
        return False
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
                    and q not in [c for c, h in corners] and not inner(q):
                corners.append((q, house))
    for q, house in corners:
        hits = [j for j, b in rects.items() if open_top(m, j) and j not in foot and inside(q, b)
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
        m.sectors[i].update(ceil=SKY_LOW, ctex=SOFFIT, d_house=name)
    fronts = []
    for i, (name, tex) in sorted(foot.items()):
        for side, j, (a, b) in beside(rects, i):
            if open_top(m, j):
                front_over(m, a, b, tex, light)
                fronts.append((a, b, tex))
    return foot, fronts


def depot(cp, fronts, light):
    """The lane's north side, the bus depot's own street range (map_dayreturn.depot22, by night the same pictures by
    day, AJBD?0: night is the light): along the lane the range in bays, its name over the bus gate; over the porch the
    bay standing forward, its front and its two sides."""
    m, t = cp.m, "0"
    runs = {}
    for a, b, tex in fronts:
        if tex != DEPOT:
            continue
        p = m.lineprops.pop(frozenset((a, b)))
        assert set(p) <= {"upper", "dontpegtop", "lit"}, f"MAP28's depot: a front {a}-{b} with more on it: {p}"
        if a[1] == b[1]:
            runs.setdefault(("y", a[1] - cp.dy), []).append(sorted((a[0] - cp.dx, b[0] - cp.dx)))
        else:
            runs.setdefault(("x", a[0] - cp.dx), []).append(sorted((a[1] - cp.dy, b[1] - cp.dy)))
    laid, keys = [], set(m.lineprops)
    phase, sign = DEPOT_PHASE + cp.dx, (DEPOT_SIGN[0] + cp.dx, DEPOT_SIGN[1] + cp.dx)
    for (axis, c), spans in sorted(runs.items()):
        spans.sort()
        merged = [list(spans[0])]
        for u, v in spans[1:]:
            if u == merged[-1][1]:
                merged[-1][1] = v
            else:
                merged.append([u, v])
        for u, v in merged:
            if axis == "y" and c == 448 - RING:
                s = sign if u + cp.dx <= sign[0] and sign[1] <= v + cp.dx else None
                ajarmap.depot_front(m, cp.P((u, c)), cp.P((v, c)), t=t, sign=s, phase=phase)
                laid.append(("range", u, v))
            elif axis == "y" and c == 384 - RING and v - u == 112:
                ajarmap.depot_piece(m, cp.P((u, c)), cp.P((v, c)), "P", t=t)
                laid.append(("porch front", u, v))
            elif axis == "x" and c in (416 - RING, 512 + RING) and v - u == 64:
                ajarmap.depot_piece(m, cp.P((c, u)), cp.P((c, v)), "Q", t=t)
                laid.append(("porch side", u, v))
            else:
                raise AssertionError(f"MAP28's depot: a front of the north side not placed: {axis} {c} {u}..{v}")
    for k in set(m.lineprops) - keys:                   # (the range at the night's light, as the houses)
        m.lineprops[k]["lit"] = light
    return laid


def depot_covers(cp, a, b):
    """The edge a-b of the depot's foot on open ground is covered end to end by the depot's pictures by day,
    top-pegged, each piece naming the whole picture it is a part of (map_dayreturn.depot_covers22)."""
    m = cp.m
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
                f"MAP28's sky rule: the depot's front at {tuple(k)} is not its picture ({v})"
            w = v["whole"]
            span = abs(w[1][0] - w[0][0]) + abs(w[1][1] - w[0][1])
            along = [q[0] - cp.dx for q in w] if horiz else None
            assert span == {"S": 384, "P": 112, "Q": 64}.get(v["upper"][4], 128) and \
                (v["upper"][4] in "PQ" or all((e - DEPOT_PHASE) % ajarmap.DEPOT_BAY == 0 for e in along)), \
                f"MAP28's sky rule: the depot's picture at {tuple(k)} laid off its place ({v})"
            got += min(u2, hi) - max(u1, lo)
    assert got == hi - lo, f"MAP28's sky rule: the depot's front at {a}-{b} not whole ({got})"


def sky_rule(cp):
    """MAP22's sky rule (map_dayreturn.sky_rule22) for MAP28's square: no sky in the square's box lower than SKY_TOP but
    the stubs behind the bus's doors (their ceiling the sky at the door's height) and the blinds down (closed at the
    door's height under the sky); every closing strip a house's foot
    (SKY_LOW under the soffit, at most RING across, inside its house's box), every edge of a foot on open ground with its
    house's front, top-pegged; each house there; the bus a block (its body BUS_H under the sky at SKY_TOP, the door rooms
    under SKY_TOP with a 3D floor's tag for their heads); nothing blocking across the lane or the pockets, the pockets
    whole at the ground's height; between the street's fronts no house over the street's mouth, the returns carrying
    their fronts, the fence from the west front to the west pier, the bars in the gate. Returns (the bus's sectors, the
    feet, the fronts)."""
    m = cp.m
    rects = square_rects(cp)
    lows, feet = 0, []
    for i, b in rects.items():
        s = m.sectors[i]
        if s.get("d_house"):
            box = at({name: box for name, box, tex in HOUSES}[s["d_house"]], cp)
            assert s["ceil"] == SKY_LOW and s["ctex"] == SOFFIT and min(b[2] - b[0], b[3] - b[1]) <= RING \
                and inside(b, box), f"MAP28's sky rule: a house's foot that is not one: {b} {s['ceil']} {s['ctex']}"
            feet.append(i)
            continue
        if inside(b, at(BUS_BOX, cp)):
            if s.get("d_bus_stub"):
                ok = s["ctex"] == "F_SKY1" and s["ceil"] == s["floor"] + ajarmap.DOOR_H
            elif s.get("d_bus") == "body":
                ok = open_top(m, i) and s["floor"] == ajarmap.BUS_H
            else:
                shut = s["ctex"] == "F_SKY1" and s["ceil"] == s["floor"] == 96     # (a blind down: MAP28's, closed)
                ok = s.get("d_bus") == "room" and (open_top(m, i) or shut) and str(s["raw"].get("moreids", "")).split()
            assert ok, f"MAP28's sky rule: the bus is no block at {b}: {s.get('d_bus')} {s['floor']} {s['ceil']} {s['ctex']}"
            lows += 1
            continue
        assert s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP, \
            f"MAP28's sky rule: an open-air sector under a sky at {s['ceil']} where a house should stand: {b}"
    for name, box, tex in HOUSES:
        assert any(m.sectors[i]["d_house"] == name for i in feet), f"MAP28's sky rule: no house on the {name} side"
    n = 0
    for i in feet:
        tex = {name: tex for name, box, tex in HOUSES}[m.sectors[i]["d_house"]]
        for side, j, (a, b) in beside(rects, i):
            if open_top(m, j):
                if tex == DEPOT:
                    depot_covers(cp, a, b)
                    n += 1
                    continue
                p = props_at(m, a, b)
                assert p.get("upper") == tex and p.get("dontpegtop"), \
                    f"MAP28's sky rule: a house's foot {rects[i]} borders open ground at {a}-{b} with no front ({p})"
                n += 1
    lane_y, (px1, px2) = 192 + cp.dy, (-640 + cp.dx, 640 + cp.dx)
    across = [k for k, v in m.lineprops.items() if v.get("blocking") and len(k) == 2
              and all(q[1] == lane_y and px1 <= q[0] <= px2 for q in k)]
    assert not across, f"MAP28's sky rule: something blocking across the lane: {across}"
    for box in ((-640, -48, -400, 192), (400, -48, 640, 192)):
        bx = at(box, cp)
        part = [r for r in rects.values() if inside(r, bx)]
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in part) == (bx[2] - bx[0]) * (bx[3] - bx[1]) and \
            all(m.sectors[i]["floor"] == 0 for i, r in rects.items() if inside(r, bx)), f"MAP28's sky rule: a pocket not whole {box}"
    wf, ef = HS["WF"], HS["EF"]
    box = at((wf, GATE_BACK, ef - RING, GATE_Y + 32), cp)
    for i, p in enumerate(m.polys):
        b = bbox(p)
        if inside(b, box):
            s = m.sectors[i]
            assert open_top(m, i) and not s.get("d_house"), \
                f"MAP28's sky rule: over the street's mouth a house's foot, a soffit or a low sky {b} {s['ceil']} {s['ctex']}"
    for (a, b), tex in ((((wf, GATE_Y), (wf, GATE_Y + RING)), HOUSE_W), (((ef - RING, GATE_Y), (ef, GATE_Y)), HOUSES_E)):
        p = props_at(m, cp.P(a), cp.P(b))
        assert p.get("upper") == tex and p.get("dontpegtop"), f"MAP28's sky rule: no return at {a}-{b} ({p})"
    for (a, b), tex in ((((wf, GATE_Y), (GATE_PIERS[0][0], GATE_Y)), HS_LOOK["fence"]),
                        (((GATE[0], GATE_BACK), (GATE[1], GATE_BACK)), GATE_BARS)):
        p = m.lineprops.get(frozenset((cp.P(a), cp.P(b))), {})
        assert p.get("mid") == tex and p.get("blocking"), f"MAP28's sky rule: no fence or bars at {a}-{b} ({p})"
    return lows, len(feet), n
