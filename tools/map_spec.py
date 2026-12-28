"""The specimen lab (map SPEC, "Ajar: the specimen lab"): MAP=SPEC ./run.sh

A rules lab for MAP34's room "the specimen" (PLAN.md, "MAP34: Vadim's choice of 2026-12-08", "The specimen lab (map
SPEC): what it has to show"; as built: "The specimen lab (built 2026-12-08)"). One room of goes in two times (a
paradox room: an AjarPdoxRoom, tools/map_pdox.py's rules), the fist only, plain colours, no look. The rules are
src/zscript/spec.zs, the tests src/zscript/spectest.zs (MAP=SPEC MODE=n tools/smoke.sh). THEN is NOW + (0, 4096).

NOW, from south to north:
  H     the hall, x 0..768, y 0..896, ceiling 192. The player starts at its south-west end, in the shadow of the
        pillar P2; two pillars 64 square (P1 by W1's bait spot, P2 west of the cell's mouth: its shadow hides the
        start and most of H's west side). Time door 1 in its west wall (out of the creature's sight), the box behind
        it. The bait spots before W1 and W2 are marked on the floor (a patch of boards 64 square).
  CELL  a neck 96 wide and 96 long in H's north wall (x 336..432, y 896..992), the only way on to F. In it the
        creature (AjarSpecimen: Doom's cyberdemon, its rockets pass through earlier selves). Its two mouths
        (line id CELL_LINES) block monsters always and the player while it lives (spec.zs).
  F     the far hall, x 128..640, y 992..1632. Its time door in its west wall.
  W2    a blast shutter 192 wide in F's north wall (x 288..480); behind it the way on and the exit line.
  W1    a blast shutter 192 wide in H's east wall (y 192..384); behind it K NOW (x 784..1040, y 160..416) with the
        fixed clocked doorway in its east wall (frame 101, 121 THEN) and a time door in its north wall.
THEN: K only (K THEN), with the creature's tank (a glass case, the creature standing in it, small) and the tank's
feed valve, a lever on K's south wall: the cause's (AjarSpecValve, tid CAUSE: 0 fed, 1 starved). A time door
in its north wall.

The room is made by spec_room() (2026-12-09), which MAP34's generator calls too (tools/map_borrowed.py: room of goes 4,
moved and lowered, come into by a drop through H's south wall), as PDOX's and RIG's rooms are; the lab around it is the
start and, behind W2, the way on to the exit. The asserts (sight, the covered way, the search) are the room's, in its own
coordinates, and hold wherever it stands; asserts() adds those of a room come into elsewhere (the landing, the way in).
"""
import math

import ajartime
from ajarthen import Times, CLOCK_ONLY, CLOCK_TRIM
from udmf import Map, rect

m = Map()
OFF = 4096
HALL, CELL_C, FAR, KNOW, KTHEN, BOX, OUT = 0xD4D8DC, 0xB8B0A8, 0xDCE4D4, 0xD8D4DC, 0xF0E2C4, 0xFFE8C0, 0xE0F0D8

# editor numbers (src/mapinfo.txt; 20420..20429 are this lab's)
SPECIMEN_T, CELL_T, BLAST_T, VALVE_T, SPHERE_T = 20420, 20421, 20422, 20423, 20424
PDOX_ROOM_T = 20261                 # AjarPdoxRoom (pdox.zs): the room keeps the paradox lab's rules
K = 1                               # the room of goes' fight number
CAUSE = 41                          # the valve's cause (its tid)
CREATURE = 42                       # the creature's tid
CELL_LINES = 4201                   # the cell's two mouths (line id)
W1_TAG, W2_TAG = 4211, 4212         # the blast shutters' sector tags
FRAME = 101                         # the fixed clocked doorway (121 THEN)

H = (0, 0, 768, 896)
P1 = (656, 556, 720, 620)           # the pillar by W1's bait spot: it hides HIDE1
P2 = (272, 752, 336, 816)           # the pillar west of the cell's mouth: it hides START (see covered_way)
CELL = (336, 896, 432, 992)
F = (128, 992, 640, 1632)
KN = (784, 160, 1040, 416)
KT = (784, OFF + 160, 1040, OFF + 416)
TANK = (880, OFF + 256, 944, OFF + 320)         # the glass case THEN (the valve's room)
W1 = ((768, 192), (768, 384))       # its face on H's side
W2 = ((288, 1632), (480, 1632))     # its face on F's side
HOME = (384, 944)                   # where the creature stands, facing south (270)
START = (88, 64)
OPEN_TO_HIDE1 = 250                 # the most of the way from START to HIDE1 that may lie in the creature's sight
HIDE1 = (728, 516)                  # behind P1, out of the creature's sight: where the bait steps aside to
DOOR1 = ((0, 704), (0, 768))        # H's time door (the box's door opens onto it)
SPHERE = (96, 800)                  # the megasphere that lies there again in every go (by the box's way out)
VALVE = ((1008, 160), (944, 160))               # on K's south wall (NOW's coordinates: live THEN, dead NOW)
LIMBO = (-960, -960, -832, -832)    # where the starved creature is kept aside (out of every zone, sealed)


def mid(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def toward(p, q, d):
    """The point d from p towards q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + dx / n * d, p[1] + dy / n * d)


BAIT1 = tuple(round(v) for v in toward(mid(*W1), HOME, 200))   # 200 before W1's middle, on the line from the creature
BAIT2 = tuple(round(v) for v in toward(mid(*W2), HOME, 200))
SPOT = "AJBOARD"                    # the bait spots' floor: a patch 64 square of boards, centred on the spot
PATCH1, PATCH2 = ((b[0] - 32, b[1] - 32, b[0] + 32, b[1] + 32) for b in (BAIT1, BAIT2))


def tiles(box, holes):
    """The rectangle `box` cut into rectangles round the `holes` (pillars)."""
    xs = sorted({box[0], box[2]} | {v for h in holes for v in (h[0], h[2])})
    ys = sorted({box[1], box[3]} | {v for h in holes for v in (h[1], h[3])})
    out = []
    for y1, y2 in zip(ys, ys[1:]):
        row = []
        for x1, x2 in zip(xs, xs[1:]):
            if any(h[0] <= x1 and x2 <= h[2] and h[1] <= y1 and y2 <= h[3] for h in holes):
                if row:
                    out.append((row[0][0], y1, row[-1][1], y2))
                row = []
                continue
            row.append((x1, x2))
        if row:
            out.append((row[0][0], y1, row[-1][1], y2))
    return out


H_TILES = tiles(H, [P1, P2, PATCH1])           # the room's floors in its own coordinates (the sight asserts')
F_TILES = tiles(F, [PATCH2])


def spec_room(m, t, k=K, *, at=(0, 0), z=0, frame=FRAME, n=0, zone_y=-16, start=None, landing=START, drop=None,
              limbo=LIMBO, keep_arms=False, beyond=None, look=None, name="the specimen lab"):
    """The specimen as room of goes `k` with H's south-west corner at `at` and its floors at `z` (the lab: (0, 0), 0);
    THEN (K THEN) is t's copy. Builds H, the cell and the creature, F, the blast shutters W1 and W2, K at both times
    with the tank and the valve, the time doors, the box (west of H), the zones and the place where the starved
    creature is kept aside (`limbo`, a box in the room's coordinates, out of every zone). The ids are the lab's
    (CAUSE, CREATURE, CELL_LINES, W1_TAG, W2_TAG); `frame` the fixed clocked doorway's line id (+ THEN_ID THEN),
    `n` its clocked door's number. `zone_y`: where the hall's zone begins in the room's y (the lab -16; a room come
    into by a drop through H's south wall 16, the body wholly over it). `start`: the player's start (the lab's).
    `landing`: the place the player first stands on (the lab: the start; MAP34: below the drop), asserted out of the
    creature's sight; `drop`: (x1, x2) of a way in through H's south wall, asserted out of its sight. `keep_arms`:
    the level keeps the player's arms itself, the cell takes nothing (AjarSpecCell user_keeparms). `beyond(m)`: the
    caller's way on behind W2 (its floor at W2's, from y 1648 of the room). Returns {"zones", "then", "regions",
    "w2" (W2's face on F's side), "home" (the creature's), "landing"}. Asserts the room's rules (asserts())."""
    X, Y = at
    OFF = t.off[1]

    def P(x, y):
        return (X + x, Y + y)

    def B(x1, y1, x2, y2):
        return (X + x1, Y + y1, X + x2, Y + y2)

    def T(x, y):                                # a point THEN
        return (X + x, Y + y + OFF)

    # === NOW: the hall, the cell, the far hall ====================================
    first = len(m.polys)
    for b in H_TILES:
        m.sector(rect(*B(*b)), floor=z, ceil=z + 192, light=190, color=HALL)
    for b, colour in ((PATCH1, HALL), (PATCH2, FAR)):      # the bait spots marked on the floor
        m.sector(rect(*B(*b)), floor=z, ceil=z + 192, light=190, color=colour, ftex=SPOT)
    m.sector(rect(*B(*CELL)), floor=z, ceil=z + 192, light=150, color=CELL_C, wall="AJBOLT")
    for y in (CELL[1], CELL[3]):        # the mouths: monsters never, the player while it lives (spec.zs)
        m.line(P(CELL[0], y), P(CELL[2], y), id=CELL_LINES, blockmonsters=True, blockplayers=True)
    for b in F_TILES:
        m.sector(rect(*B(*b)), floor=z, ceil=z + 192, light=190, color=FAR)
    if start:
        m.thing(*P(*start), 1, angle=90)
    m.thing(*P(*HOME), SPECIMEN_T, angle=270, id=CREATURE)
    keeper = dict(args=(CAUSE, CELL_LINES, CREATURE, k))
    lim = ((limbo[0] + limbo[2]) // 2 + X, (limbo[1] + limbo[3]) // 2 + Y)
    if keep_arms:
        keeper["user_keeparms"] = 1
    if (lim[0], lim[1]) != (-896, -896):        # (spec.zs: AjarSpecCell.LIMBO_X, LIMBO_Y, the lab's)
        keeper.update(user_limbox=lim[0], user_limboy=lim[1])
    m.thing(*P(*mid((CELL[0], CELL[1]), (CELL[2], CELL[3]))), CELL_T, **keeper)
    m.thing(*P(*SPHERE), SPHERE_T)
    m.sector(rect(*B(*limbo)), floor=0, ceil=128, light=0, color=0x000000)     # kept aside: no line out of it (its
    #   heights the lab's whatever `z`: spec.zs puts the creature there at z 0)

    def blast(a, b, out, tag):
        """A blast shutter (spec.zs, AjarBlast): ajartime.shutter's sector and thing, its thing the lab's own, with the
        cause's tid (user_cause): opened by a rocket of the creature's, open only while the cause stands at fed."""
        si = ajartime.shutter(m, P(*a), P(*b), out, z, tag, high=96)
        assert m.things[-1]["type"] == ajartime.SHUTTER_T
        m.things[-1]["type"] = BLAST_T
        m.things[-1]["user_cause"] = CAUSE
        return si

    blast(W1[0], W1[1], (1, 0), W1_TAG)
    blast(W2[0], W2[1], (0, 1), W2_TAG)

    # K NOW and K THEN: one room at two times; the fixed clocked doorway in its east wall
    kt, tank = (KN[0], KN[1] + OFF, KN[2], KN[3] + OFF), (880, OFF + 256, 944, OFF + 320)
    t.now.room(B(*KN), floor=z, ceil=z + 160, light=180, color=KNOW)
    for b in tiles(kt, [tank]):                     # THEN cut round the tank
        m.sector(rect(*B(*b)), floor=z, ceil=z + 160, light=225, color=KTHEN)
    for c, colour in ((t.now, KNOW), (t.then, KTHEN)):
        c.frame(P(1040, 320), P(1040, 384), (1, 0), frame, z, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
    t.clocked(X + 1008, Y + 352, 0, frame=frame, n=n)
    m.thing(X + 800, Y + 176, PDOX_ROOM_T, args=(k, 0, 0, frame))
    # THEN: the tank (a glass case with the creature in it, small) and the feed valve on the south wall
    m.sector(rect(*B(*tank)), floor=z, ceil=z + 128, light=240, color=0xB0E0F0, ftex="AJTRIMF", ctex="AJTRIMF")
    for p, q in ((tank[0], tank[1]), (tank[2], tank[1])), ((tank[2], tank[1]), (tank[2], tank[3])), \
                ((tank[2], tank[3]), (tank[0], tank[3])), ((tank[0], tank[3]), (tank[0], tank[1])):
        m.line(P(*p), P(*q), blocking=True, blockeverything=True)          # glass: seen through, nothing passes
    ajartime.figure(m, *P(*mid((tank[0], tank[1]), (tank[2], tank[3]))), "standing", kind=16, angle=270, scale=0.45)
    t.lever(P(*VALVE[0]), P(*VALVE[1]), CAUSE)
    t.then.thing(X + 976, Y + 176, VALVE_T, id=CAUSE, args=(2, 0, 0, 0, 0))

    # the way on behind W2, out of the room's zones: the caller's
    if beyond:
        beyond(m)

    # the time doors, the box and the zones
    ajartime.hall_door(m, k, 1, P(*DOOR1[0]), P(*DOOR1[1]), (-1, 0), z, color=HALL)
    ajartime.hall_door(m, k, 2, P(128, 1248), P(128, 1312), (-1, 0), z, color=FAR)
    ajartime.hall_door(m, k, 3, P(880, 416), P(944, 416), (0, 1), z, color=KNOW)
    ajartime.hall_door(m, k, 4, T(880, 416), T(944, 416), (0, 1), z, color=KTHEN)
    m.sector(rect(*B(-400, 640, -208, 832)), floor=z, ceil=z + 160, light=210, color=BOX)
    ajartime.box_door(m, k, 1, P(-208, 704), P(-208, 768), (1, 0), z, color=BOX)
    ajartime.zone(m, k, 1, *B(-400, 640, -208, 832), grow=64)
    ajartime.anew(m, X - 398, Y + 736, 0)
    zone_now = B(-80, zone_y, 1120, 1648)       # H, the cell, F, W2's opening, W1, K NOW, the stubs (not the way on)
    zone_then = B(760, OFF + 140, 1120, OFF + 500)
    for zz in (zone_now, zone_then):
        ajartime.zone(m, k, 0, *zz, goes=True)
    assert zone_now[3] == Y + W2[0][1] + 16, "the way on behind W2 begins where the room's zone ends"
    lb = B(*limbo)
    for zz in (zone_now, zone_then, B(-400 - 64, 640 - 64, -208 + 64, 832 + 64)):
        assert lb[2] <= zz[0] or zz[2] <= lb[0] or lb[3] <= zz[1] or zz[3] <= lb[1], f"{name}: the creature's limbo lies in a zone"

    # no dead end: from every place a time door on foot (the cell joined to H and F, as it is while the creature is
    # starved, the only time a player is in it; W1, open only after a rocket while it is fed, not counted: H and K each
    # have their own)
    regions = {"H": B(*H), "cell": B(*CELL), "F": B(*F), "Kn": B(*KN), "Kt": B(*kt)}
    ajartime.on_foot(name, regions, [("cell", "H", True), ("cell", "F", True), ("Kn", "Kt", True)],
                     {"H": [P(0, 736)], "F": [P(128, 1280)], "Kn": [P(912, 416)], "Kt": [T(912, 416)]})
    ajartime.covers(m, name, first, regions, zone=zone_now)
    ajartime.covers(m, name + " THEN", first, regions, zone=zone_then)
    asserts(landing, drop)
    if look:                                    # MAP34's look board (tools/look34.py: the group "spec"); the lab gives none
        look.spec(first, at, z)
    return {"zones": [zone_now, B(-400, 640, -208, 832)], "then": zone_then, "regions": regions, "w2": (P(*W2[0]), P(*W2[1])),
            "home": P(*HOME), "landing": P(*landing)}


# === sight: what the creature sees from the cell ================================
# Its eye (82.5 over the floor, as the engine's sight) wherever it can stand in the cell: 96 wide less its radius
# 40 a side, and between the mouths less its radius (the mouths block it).
EYES = [(x, y, 82.5) for x in (HOME[0] - 8, HOME[0], HOME[0] + 8) for y in (HOME[1] - 8, HOME[1], HOME[1] + 8)]
SPACES = [b + (0, 192) for b in H_TILES + F_TILES + [PATCH1, PATCH2, CELL]]


def seen_from_all(q):
    return all(ajartime.seen(SPACES, e, q) for e in EYES)


def hidden_from_all(q):
    return not any(ajartime.seen(SPACES, e, q) for e in EYES)


def strip(p, half=32, z=32):
    """Points of a place 2 x `half` wide across the creature's view at p."""
    vx, vy = p[0] - HOME[0], p[1] - HOME[1]
    n = math.hypot(vx, vy)
    return [(p[0] - vy / n * s, p[1] + vx / n * s, z) for s in range(-half, half + 1, 8)]


for name, (a, b), bait, inward in (("W1", W1, BAIT1, (-2, 0)), ("W2", W2, BAIT2, (0, -2))):
    ends = [(a[0] + inward[0] + (b[0] - a[0]) / 96 * 2, a[1] + inward[1] + (b[1] - a[1]) / 96 * 2, 48),
            (b[0] + inward[0] - (b[0] - a[0]) / 96 * 2, b[1] + inward[1] - (b[1] - a[1]) / 96 * 2, 48)]
    for q in ends + [(bait[0], bait[1], 32), (bait[0], bait[1], 56)]:
        assert seen_from_all(q), f"{name}: the creature does not see {q} from every place in the cell"
    assert abs(math.hypot(bait[0] - mid(a, b)[0], bait[1] - mid(a, b)[1]) - 200) < 1
    # its floor patch: centred on the creature's line to the shutter's middle (within the rounding to whole units)
    (mx, my), patch = mid(a, b), PATCH1 if name == "W1" else PATCH2
    cx, cy = (patch[0] + patch[2]) / 2, (patch[1] + patch[3]) / 2
    ux, uy = mx - HOME[0], my - HOME[1]
    assert abs((cx - HOME[0]) * uy - (cy - HOME[1]) * ux) / math.hypot(ux, uy) < 1, f"{name}'s patch is off the line"
    assert 0 < (cx - HOME[0]) * ux + (cy - HOME[1]) * uy < ux * ux + uy * uy and patch[2] - patch[0] == 64
for name, pillar, place in (("P1", P1, HIDE1), ("P2", P2, START)):
    assert all(hidden_from_all(q) for q in strip(place)), f"{name} does not hide a place 64 wide at {place}"
    assert not (pillar[0] - 16 < place[0] < pillar[2] + 16 and pillar[1] - 16 < place[1] < pillar[3] + 16)
# the box's door (H's time door 1) and the way out of it: out of the creature's sight
for q in [(8, DOOR1[0][1] + s, z) for s in range(0, 65, 16) for z in (8, 56)] + [(40, 736, 32)]:
    assert hidden_from_all(q), f"the creature sees the box's door at {q}"
assert math.hypot(HIDE1[0] - BAIT1[0], HIDE1[1] - BAIT1[1]) <= 120, "the bait's hiding place is far from its spot"


# The way to W1's spot under cover: from the start to P1's hiding place, and from there to the spot, the way that
# walks least in the creature's sight (a grid of 16 over H, the player's radius 16 clear of the walls and the
# pillars; a place is in its sight when any of its eyes sees the player's middle). P2 stands where that open stretch
# is about shortest (PLAN.md, the specimen lab: every place of a 64 square pillar in H tried on a grid of 32, P1 kept;
# the least, 225, wants it half before the cell's mouth; here 247, against 684 with P2 before the start). The way
# goes up H's west side in P2's shadow, round P2, along the north wall past the mouth (the open stretch), and down
# the east wall behind P1.
def covered_way(a, b, step=16, r=16):
    """(the stretch in sight, the whole length, its turns) of the most covered way on foot from a to b in H."""
    import heapq
    pillars = [P1, P2]
    free = lambda x, y: not any(p[0] - r < x < p[2] + r and p[1] - r < y < p[3] + r for p in pillars)
    pts = [(x, y) for x in range(H[0] + r, H[2] - r + 1, step) for y in range(H[1] + r, H[3] - r + 1, step) if free(x, y)]
    seen = {p: any(ajartime.seen(SPACES, e, (p[0], p[1], 32)) for e in EYES) for p in pts}
    near = lambda q: min(pts, key=lambda p: math.hypot(p[0] - q[0], p[1] - q[1]))
    a, b = near(a), near(b)
    best, todo, back = {a: (0.0, 0.0)}, [(0.0, 0.0, a)], {}
    while todo:
        o, n, p = heapq.heappop(todo)
        if p == b:
            way = [b]
            while way[-1] != a:
                way.append(back[way[-1]])
            way.reverse()
            turns = [way[0]] + [q for i, q in enumerate(way[1:-1], 1)
                                if (q[0] - way[i - 1][0], q[1] - way[i - 1][1]) != (way[i + 1][0] - q[0], way[i + 1][1] - q[1])] + [way[-1]]
            return o, n, [(q, seen[q]) for q in turns]
        if best[p][0] < o:
            continue
        for dx in (-step, 0, step):
            for dy in (-step, 0, step):
                q = (p[0] + dx, p[1] + dy)
                if q == p or q not in seen or (dx and dy and ((p[0] + dx, p[1]) not in seen or (p[0], p[1] + dy) not in seen)):
                    continue
                d = math.hypot(dx, dy)
                oq = o + d * (seen[p] + seen[q]) / 2 + d * 1e-6
                if oq < best.get(q, (1e18,))[0]:
                    best[q] = (oq, n + d)
                    back[q] = p
                    heapq.heappush(todo, (oq, n + d, q))
    raise AssertionError(f"no way on foot from {a} to {b}")


WAY1 = covered_way(START, HIDE1)
WAY2 = covered_way(HIDE1, BAIT1)
assert WAY1[0] <= OPEN_TO_HIDE1, f"the way from the start to P1 walks {WAY1[0]:.0f} in the creature's sight"
COVER = (f"start to P1's hiding place: {WAY1[0]:.0f} of {WAY1[1]:.0f} in its sight; on to W1's spot: "
         f"{WAY2[0]:.0f} of {WAY2[1]:.0f}")
# the cell holds the creature (radius 40) with room to turn, and lets a player (48 wide) through
assert CELL[2] - CELL[0] >= 2 * 40 + 16 and CELL[2] - CELL[0] >= 48


# === one body cannot: the search ==============================================
def search(w1_whole_at_starve=True):
    """Every state one body reaches from the start in one go: (place, setting, W1 opened, W2 opened). The
    creature lives while the setting is 0 (fed): then the cell is shut, and a rocket of its opens a shutter the
    player baits it at; a shutter is open while the setting is 0 and a rocket opened it in this go (rule 4:
    `w1_whole_at_starve` False leaves W1 open at the throw, to show that the rule is what stops one body).
    The valve is in K (NOW and THEN are one place here: the fixed clocked doorway)."""
    start = ("H", 0, False, False)
    seen, todo = {start}, [start]
    while todo:
        p, s, w1, w2 = todo.pop()
        open1 = w1 and (s == 0 or not w1_whole_at_starve)
        nxt = []
        if p == "H" and s == 0:
            nxt.append(("H", s, True, w2))                  # the bait: W1 opened
        if p == "H" and open1:
            nxt.append(("K", s, w1, w2))
        if p == "K" and open1:
            nxt.append(("H", s, w1, w2))
        if p == "K":
            nxt.append(("K", 1 - s, w1, w2))                # the valve
        if p in ("H", "F") and s == 1:
            nxt.append(("F" if p == "H" else "H", s, w1, w2))   # through the cell, starved
        if p == "F" and s == 0:
            nxt.append(("F", s, w1, True))                  # the bait: W2 opened
        if p == "F" and s == 0 and w2:
            nxt.append(("OUT", s, w1, w2))
        for q in nxt:
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


ONE = search()
assert not any(p in ("F", "OUT") for p, *_ in ONE), "one body reaches F"
assert any(p == "F" for p, *_ in search(False)), "without W1 whole at the throw one body would reach F"
SEARCH = f"one body: {len(ONE)} states, F never reached (with W1 left open at the throw it would be)"



def asserts(landing=START, drop=None):
    """What holds of the room wherever it stands (its own coordinates): the rules above (sight, the covered way from
    the start, the search: checked once, at import) and, for a room come into elsewhere, that the place first stood
    on is out of the creature's sight as the lab's start is (P2's shadow), the covered way from there to P1 no
    more open than the lab's, and the way in (`drop`, x1..x2 of H's south wall) unseen. Returns the covered way."""
    if landing == START and drop is None:
        return WAY1
    assert all(hidden_from_all(q) for q in strip(landing)), f"the creature sees the landing {landing}"
    if drop:
        for x in range(drop[0] + 8, drop[1] - 7, 16):
            for zz in (8, 56):
                assert hidden_from_all((x, 8, zz)), f"the creature sees the way in at {(x, 8, zz)}"
    way = covered_way(landing, HIDE1)
    assert way[0] <= OPEN_TO_HIDE1, f"the way from the landing to P1 walks {way[0]:.0f} in the creature's sight"
    return way


# === the lab: the room alone, the start in H, the exit behind W2 ===============
t = Times(m, off=(0, OFF), at=(64, 400))        # THEN if y > 2448


def exit_way(m):
    m.sector(rect(288, 1648, 480, 1744), floor=0, ceil=128, light=200, color=OUT)
    m.sector(rect(288, 1744, 480, 1808), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
    m.line((288, 1744), (480, 1744), special=243, playercross=True)
    m.line((288, 1808), (480, 1808), mid="AJEXIT", exact=True)


ROOM = spec_room(m, t, K, start=START, beyond=exit_way)
ZONE_NOW, ZONE_THEN, REGIONS = ROOM["zones"][0], ROOM["then"], ROOM["regions"]

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(OFF > 400 + OFF / 2 > y for y in (ZONE_NOW[3], 1808)), "a NOW room lies past half the shift"

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--lines"]:
        print(SEARCH, "| BAIT1", BAIT1, "BAIT2", BAIT2, "|", COVER)
    elif sys.argv[1:] == ["--way"]:
        print(WAY1[2], WAY2[2])
    else:
        sys.stdout.write(m.textmap())
