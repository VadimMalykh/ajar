"""The specimen lab (map SPEC, "Ajar: the specimen lab"): MAP=SPEC ./run.sh

A rules lab for MAP34's room "the specimen" (PLAN.md, "MAP34: Vadim's choice of 2026-12-08", "The specimen lab (map
SPEC): what it has to show"; as built: "The specimen lab (built 2026-12-08)"). One room of goes in two times (a
paradox room: an AjarPdoxRoom, tools/map_pdox.py's rules), the fist only, plain colours, no look. The rules are
src/zscript/spec.zs, the tests src/zscript/spectest.zs (MAP=SPEC MODE=n tools/smoke.sh). THEN is NOW + (0, 4096).

NOW, from south to north:
  H     the hall, x 0..768, y 0..896, ceiling 192. The player starts at its south-west end, behind the pillar P2;
        two pillars 64 square (P1 by W1's bait spot, P2 before the start). Time door 1 in its west wall (out of the
        creature's sight), the box behind it.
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
P2 = (96, 160, 160, 224)            # the pillar before the start: it hides START
CELL = (336, 896, 432, 992)
F = (128, 992, 640, 1632)
KN = (784, 160, 1040, 416)
KT = (784, OFF + 160, 1040, OFF + 416)
TANK = (880, OFF + 256, 944, OFF + 320)         # the glass case THEN (the valve's room)
W1 = ((768, 192), (768, 384))       # its face on H's side
W2 = ((288, 1632), (480, 1632))     # its face on F's side
HOME = (384, 944)                   # where the creature stands, facing south (270)
START = (88, 64)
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


t = Times(m, off=(0, OFF), at=(64, 400))        # THEN if y > 2448

# === NOW: the hall, the cell, the far hall ====================================
first = len(m.polys)
H_TILES = tiles(H, [P1, P2])
for b in H_TILES:
    m.sector(rect(*b), floor=0, ceil=192, light=190, color=HALL)
m.sector(rect(*CELL), floor=0, ceil=192, light=150, color=CELL_C, wall="AJBOLT")
for y in (CELL[1], CELL[3]):        # the mouths: monsters never, the player while it lives (spec.zs)
    m.line((CELL[0], y), (CELL[2], y), id=CELL_LINES, blockmonsters=True, blockplayers=True)
m.sector(rect(*F), floor=0, ceil=192, light=190, color=FAR)
m.thing(*START, 1, angle=90)
m.thing(*HOME, SPECIMEN_T, angle=270, id=CREATURE)
m.thing(*mid((CELL[0], CELL[1]), (CELL[2], CELL[3])), CELL_T, args=(CAUSE, CELL_LINES, CREATURE, K))
m.thing(*SPHERE, SPHERE_T)
m.sector(rect(*LIMBO), floor=0, ceil=128, light=0, color=0x000000)     # kept aside: no line out of it


def blast(a, b, out, tag):
    """A blast shutter (spec.zs, AjarBlast): ajartime.shutter's sector and thing, its thing the lab's own, with the
    cause's tid (user_cause): opened by a rocket of the creature's, open only while the cause stands at fed."""
    si = ajartime.shutter(m, a, b, out, 0, tag, high=96)
    assert m.things[-1]["type"] == ajartime.SHUTTER_T
    m.things[-1]["type"] = BLAST_T
    m.things[-1]["user_cause"] = CAUSE
    return si


blast(W1[0], W1[1], (1, 0), W1_TAG)
blast(W2[0], W2[1], (0, 1), W2_TAG)

# K NOW and K THEN: one room at two times; the fixed clocked doorway in its east wall
t.now.room(KN, floor=0, ceil=160, light=180, color=KNOW)
for b in tiles(KT, [TANK]):                     # THEN cut round the tank
    m.sector(rect(*b), floor=0, ceil=160, light=225, color=KTHEN)
for c, colour in ((t.now, KNOW), (t.then, KTHEN)):
    c.frame((1040, 320), (1040, 384), (1, 0), FRAME, 0, only=CLOCK_ONLY, trim=CLOCK_TRIM, color=colour)
t.clocked(1008, 352, 0, frame=FRAME)
m.thing(800, 176, PDOX_ROOM_T, args=(K, 0, 0, FRAME))
# THEN: the tank (a glass case with the creature in it, small) and the feed valve on the south wall
m.sector(rect(*TANK), floor=0, ceil=128, light=240, color=0xB0E0F0, ftex="AJTRIMF", ctex="AJTRIMF")
for p, q in ((TANK[0], TANK[1]), (TANK[2], TANK[1])), ((TANK[2], TANK[1]), (TANK[2], TANK[3])), \
            ((TANK[2], TANK[3]), (TANK[0], TANK[3])), ((TANK[0], TANK[3]), (TANK[0], TANK[1])):
    m.line(p, q, blocking=True, blockeverything=True)          # glass: seen through, nothing passes
ajartime.figure(m, *mid((TANK[0], TANK[1]), (TANK[2], TANK[3])), "standing", kind=16, angle=270, scale=0.45)
t.lever(VALVE[0], VALVE[1], CAUSE)
t.then.thing(976, 176, VALVE_T, id=CAUSE, args=(2, 0, 0, 0, 0))

# the way on behind W2, out of the room's zones: the exit
m.sector(rect(288, 1648, 480, 1744), floor=0, ceil=128, light=200, color=OUT)
m.sector(rect(288, 1744, 480, 1808), floor=0, ceil=128, light=230, color=OUT, ftex="AJTRIMF")
m.line((288, 1744), (480, 1744), special=243, playercross=True)
m.line((288, 1808), (480, 1808), mid="AJEXIT", exact=True)

# the time doors, the box and the zones
ajartime.hall_door(m, K, 1, DOOR1[0], DOOR1[1], (-1, 0), 0, color=HALL)
ajartime.hall_door(m, K, 2, (128, 1248), (128, 1312), (-1, 0), 0, color=FAR)
ajartime.hall_door(m, K, 3, (880, 416), (944, 416), (0, 1), 0, color=KNOW)
ajartime.hall_door(m, K, 4, (880, OFF + 416), (944, OFF + 416), (0, 1), 0, color=KTHEN)
m.sector(rect(-400, 640, -208, 832), floor=0, ceil=160, light=210, color=BOX)
ajartime.box_door(m, K, 1, (-208, 704), (-208, 768), (1, 0), 0, color=BOX)
ajartime.zone(m, K, 1, -400, 640, -208, 832, grow=64)
ajartime.anew(m, -398, 736, 0)
ZONE_NOW = (-80, -16, 1120, 1648)       # H, the cell, F, W2's opening, W1, K NOW, the stubs (not the way on)
ZONE_THEN = (760, OFF + 140, 1120, OFF + 500)
for z in (ZONE_NOW, ZONE_THEN):
    ajartime.zone(m, K, 0, *z, goes=True)
assert ZONE_NOW[3] == W2[0][1] + 16, "the way on behind W2 begins where the room's zone ends"

# no dead end: from every place a time door on foot (the cell joined to H and F, as it is while the creature is
# starved, the only time a player is in it; W1, open only after a rocket while it is fed, not counted: H and K each
# have their own)
REGIONS = {"H": H, "cell": CELL, "F": F, "Kn": KN, "Kt": KT}
ajartime.on_foot("the specimen lab", REGIONS, [("cell", "H", True), ("cell", "F", True), ("Kn", "Kt", True)],
                 {"H": [(0, 736)], "F": [(128, 1280)], "Kn": [(912, 416)], "Kt": [(912, OFF + 416)]})
ajartime.covers(m, "the specimen lab", first, REGIONS, zone=ZONE_NOW)
ajartime.covers(m, "the specimen lab THEN", first, REGIONS, zone=ZONE_THEN)


# === sight: what the creature sees from the cell ================================
# Its eye (82.5 over the floor, as the engine's sight) wherever it can stand in the cell: 96 wide less its radius
# 40 a side, and between the mouths less its radius (the mouths block it).
EYES = [(x, y, 82.5) for x in (HOME[0] - 8, HOME[0], HOME[0] + 8) for y in (HOME[1] - 8, HOME[1], HOME[1] + 8)]
SPACES = [b + (0, 192) for b in H_TILES] + [CELL + (0, 192), F + (0, 192)]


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
for name, pillar, place in (("P1", P1, HIDE1), ("P2", P2, START)):
    assert all(hidden_from_all(q) for q in strip(place)), f"{name} does not hide a place 64 wide at {place}"
    assert not (pillar[0] - 16 < place[0] < pillar[2] + 16 and pillar[1] - 16 < place[1] < pillar[3] + 16)
# the box's door (H's time door 1) and the way out of it: out of the creature's sight
for q in [(8, DOOR1[0][1] + s, z) for s in range(0, 65, 16) for z in (8, 56)] + [(40, 736, 32)]:
    assert hidden_from_all(q), f"the creature sees the box's door at {q}"
assert math.hypot(HIDE1[0] - BAIT1[0], HIDE1[1] - BAIT1[1]) <= 120, "the bait's hiding place is far from its spot"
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

import ajarthen
assert not ajarthen.check_ids(m), ajarthen.check_ids(m)
assert all(OFF > 400 + OFF / 2 > y for y in (ZONE_NOW[3], 1808)), "a NOW room lies past half the shift"

if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--lines"]:
        print(SEARCH, "| BAIT1", BAIT1, "BAIT2", BAIT2)
    else:
        sys.stdout.write(m.textmap())
