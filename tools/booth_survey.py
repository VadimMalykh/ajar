"""The control booth trial's survey (map BOOTH, tools/map_booth.py; PLAN.md, "The control booth trial (built
2026-12-10)"). Pure geometry, no engine: python3 tools/booth_survey.py

Both ORANGE leaves hang side by side in the test wall, frames 121 (x -72..-8) and 122 (x 8..72); their portal lines
are 16 behind the wall's face (y 1040). The engine joins the two lines so that the wall is a half-turn about M = (0,
1040), the point midway: a ray that crosses 121's portal line at x = -p goes on from 122's at x = +p, heading back. An
eye at (e, Y) aiming at the portal point -p comes back along x(z) = p + (e + p) z / d, d = 1040 - Y, z the depth south
of the portal line (the brief's formula, its "wall" the portal line). Here each ray is followed exactly: from the
eye out through the firing slit (it must pass y 768 and 776 within x -32..32, else it stops on the booth's own north
pane or the slit's sides), into the recess (the frame's sides, y 1024..1040), through the portal line, half-turned,
out of the other recess, and back south to the first thing that stops a shot: the booth's panes and the slit's lines,
the machine, the booth's door (shut in the fight), the hall's walls (the south wall y 0: the pens' shutter shut). The
rail (y 768) stops no shot.

  eye places   x every 4 from -32 to 32, y 752, 736 and 704 (51)
  entry points every 1 unit across both openings at the wall's face (x -71..-9 and 9..71)
  the hall     cells of 16 x 16 in the hall proper (stepped: y 448..768 x -176..176, y 0..448 x -224..224; round the
               machine, the booth and its door); a cell is seen if some ray passes through it; a parking cell is one
               not seen from whose middle some eye place is in straight sight (the panes pass sight; the machine, the
               shut door and the walls stop it): where a monster could stand and shoot at him out of the pair's reach.
               `--first-shape`: the same for the first shape (x -384..384 all through), for the record
  monsters     radius 20, 30, 48: touching the booth's east pane every 16 of its length, touching the machine's east
               face every 32, in the middle of the east aisle every 64, in the outer corners (the rail's end, the
               step); hit if some ray passes within its radius
               before it stops; from how many eye places. The west side the same (the door's sector in the way).
  his shots    (for MODE 2e, boothtest.zs) from x -32, 0, 32 at y 752 at the face points x = -12, -40, -68 (121) and
               12, 40, 68 (122): where the ray crosses y 720 and y 512 or where it stops

`--map11`: the same for MAP11's hall (tools/map_institute1.py: the trial's hall moved by (400, 1680); here in the
trial's coordinates, x = MAP11's x - 400, y = MAP11's y - 1680), with what MAP11 puts round it, each a gap in the
hall's walls when open and its own floor: the company's pens west of the south part (the shutter its whole west wall,
x -240..-224, the pens x -560..-240, y 0..448), the arch-vile's closet east of it (shutter x 224..240, closet x
240..368, y 160..288), the gate to the night room in the north part's west wall (y 480..544; its passage x -400..-192:
its far end and the neck into the night room counted as a wall), the door with locks 1 and 2 in the south wall (x
80..144: open, its recess y -16..0, the corridor beyond counted as a wall). Two states: the fight's (the pens and the
closet open, the door held shut, the gate shut) and all open. Parking cells and coverage of each part, by the same
rules.

The parking cells above are those no thin ray crosses. Two more questions (2026-12-11, MAP11's place by the booth's
door; PLAN.md, "The place by the booth's door, mended"):
  the bot's plan  (printed with the survey, BOOTH's and MAP11's fight state) the places in his sight where a body of
               radius 20 fits, and those the bot of the counted fights never fires at from any of its 36 eye places:
               the trial's plan (aimed at the middle, round margins: boothtest.zs Reach) and MAP11's (by boxes, off the
               middle and, a missile, off the body's box too: BoxReach, ReachBody), shotgun, rocket and plasma margins
  --engine LOG the engine's own rays (boothtest.zs: BOOTH MODE 6, MAP11 MODE 11; with --map11 for MAP11's log): every
               ray of the 36 eye places by hitscan, rocket and plasma ball, where each stopped and on what; at the
               places asked about (x -72 and 72, y 560, 600, 640, 660) which of the survey's rays meet a body of radius
               20 there in the engine and what stops the rest; and the places in his sight that no ray of each kind
               meets (a missile meets a body when their boxes overlap). `--maps` draws them.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_booth as B

FACE, PORTAL, TRACK = B.WALL_Y, B.PORTAL_Y, B.TRACK_Y
STUB_END = PORTAL + (PORTAL - FACE)          # (the continuation in the first recess's stub = the way out of the other)
S1, S2 = B.SLIT
SLIT_N = TRACK + B.SLIT_DEEP
BX1, BY1, BX2, BY2 = B.BOOTH
MY1, MY2 = B.MACHINE[1], B.MACHINE[3]
DX1, DY1, DX2, DY2 = B.DOOR
EYES = [(x, y) for y in (752, 736, 704) for x in range(-32, 33, 4)]
ENTRIES = [x for x in range(-71, -8)] + [x for x in range(9, 72)]
CELL = 16

# the hall's shape: half widths of the north part (STEP..768, and the track) and of the south part (0..STEP); setup()
NW, SW, STEP = B.NW, B.SW, B.STEP_Y
HX1, HY1, HX2 = -SW, 0, SW
WALLS = []
STOPS = []
# what stops sight from a cell of the hall to an eye in the booth (the panes and the rail do not; the door is shut)
SIGHT_STOPS = []


EXTRAS = []                 # (name, (x1, y1, x2, y2)): floor round the hall proper (MAP11), counted on its own


def setup(nw, sw, step):
    """The hall's shape: (176, 224, 448) as built; (384, 384, 448) the first shape, for the record."""
    global NW, SW, STEP, HX1, HX2, WALLS, STOPS, SIGHT_STOPS, EXTRAS
    NW, SW, STEP = nw, sw, step
    HX1, HX2 = -SW, SW
    WALLS = [((-SW, 0), (-SW, STEP)), ((-SW, STEP), (-NW, STEP)), ((-NW, STEP), (-NW, FACE)),
             ((SW, 0), (SW, STEP)), ((SW, STEP), (NW, STEP)), ((NW, STEP), (NW, FACE)), ((-SW, 0), (SW, 0))]
    EXTRAS = []
    STOPS = BOOTH_STOPS + [(a, b, "wall") for a, b in WALLS]
    SIGHT_STOPS = [(a, b) for a, b, w in BOOTH_STOPS if w in ("machine", "door")] + WALLS


# MAP11 round the hall, in the trial's coordinates (map_institute1.py: OX, OY = 400, 1680)
M11_DOOR = (80, 144)                         # the door with locks 1 and 2, x; its recess y -16..0
M11_PENS = (-560, 0, -240, 448)              # the pens ...
M11_SHUTTER = (0, 192)                       # ... and their shutter (x -240..-224) in the south part's west wall, y
M11_CLOSET = (224, 96, 288, 224)             # the arch-vile's closet and its shutter's sector (x 224..240)
M11_GATE = (480, 544)                        # the gate's mouth in the north part's west wall, y
M11_PASSAGE = (-400, 480, -176, 544)         # its passage and the gate's sector (x -192..-176)


def setup11(door=False, pens=True, closet=True, gate=False):
    """MAP11's hall: the trial's shape (176, 224, 448) with what is open round it."""
    global NW, SW, STEP, HX1, HX2, WALLS, STOPS, SIGHT_STOPS, EXTRAS
    NW, SW, STEP = B.NW, B.SW, B.STEP_Y
    HX1, HX2 = -SW, SW
    WALLS = [((-SW, STEP), (-NW, STEP)), ((SW, STEP), (NW, STEP)), ((NW, STEP), (NW, FACE))]
    EXTRAS = []
    d1, d2 = M11_DOOR
    if door:
        WALLS += [((-SW, 0), (d1, 0)), ((d2, 0), (SW, 0)), ((d1, -16), (d1, 0)), ((d2, -16), (d2, 0)),
                  ((d1, -16), (d2, -16))]
        EXTRAS.append(("the door's recess", (d1, -16, d2, 0)))
    else:
        WALLS += [((-SW, 0), (SW, 0))]
    px1, py1, px2, py2 = M11_PENS
    a, b = M11_SHUTTER
    if pens:
        WALLS += [((-SW, 0), (-SW, a)), ((-SW, b), (-SW, STEP)), ((-SW, a), (px2, a)), ((-SW, b), (px2, b)),
                  ((px2, py1), (px2, a)), ((px2, b), (px2, py2)),
                  ((px1, py1), (px1, py2)), ((px1, py1), (px2, py1)), ((px1, py2), (px2, py2))]
        EXTRAS.append(("the pens", M11_PENS))
        EXTRAS.append(("the pens' shutter", (px2, a, -SW, b)))
    else:
        WALLS += [((-SW, 0), (-SW, STEP))]
    cx1, cy1, cx2, cy2 = M11_CLOSET
    if closet:
        WALLS += [((SW, 0), (SW, cy1)), ((SW, cy2), (SW, STEP)), ((cx1, cy1), (cx2, cy1)), ((cx1, cy2), (cx2, cy2)),
                  ((cx2, cy1), (cx2, cy2))]
        EXTRAS.append(("the closet", M11_CLOSET))
    else:
        WALLS += [((SW, 0), (SW, STEP))]
    g1, g2 = M11_GATE
    qx1, qy1, qx2, qy2 = M11_PASSAGE
    if gate:
        WALLS += [((-NW, STEP), (-NW, g1)), ((-NW, g2), (-NW, FACE)), ((qx1, qy1), (qx2, qy1)), ((qx1, qy2), (qx2, qy2)),
                  ((qx1, qy1), (qx1, qy2))]
        EXTRAS.append(("the gate's passage", M11_PASSAGE))
    else:
        WALLS += [((-NW, STEP), (-NW, FACE))]
    STOPS = BOOTH_STOPS + [(a, b, "wall") for a, b in WALLS]
    SIGHT_STOPS = [(a, b) for a, b, w in BOOTH_STOPS if w in ("machine", "door")] + WALLS


# what stops a returned shot: (a, b, what)
BOOTH_STOPS = [
    ((BX1, TRACK), (S1, TRACK), "pane"), ((S2, TRACK), (BX2, TRACK), "pane"),         # the booth's north panes
    ((S1, SLIT_N), (S2, SLIT_N), "slit"),                                              # the slit's mouth: into the booth
    ((S1, TRACK), (S1, SLIT_N), "pane"), ((S2, TRACK), (S2, SLIT_N), "pane"),          # (its sides)
    ((BX1, BY1), (BX1, BY2), "pane"), ((BX2, BY1), (BX2, BY2), "pane"),                # the side panes
    ((BX1, MY1), (BX1, MY2), "machine"), ((BX2, MY1), (BX2, MY2), "machine"), ((BX1, MY1), (BX2, MY1), "machine"),
    ((DX1, DY1), (DX1, DY2), "door"), ((DX1, DY1), (DX2, DY1), "door"), ((DX1, DY2), (DX2, DY2), "door"),
]
setup(NW, SW, STEP)


def x_at(p, d, y):
    return p[0] + d[0] * (y - p[1]) / d[1]


def leaf_of(x):
    for n, (a, b) in B.FRAMES.items():
        if a < x < b:
            return n
    return 0


def cast(eye, xf, margin=0.0):
    """The ray from `eye` aimed at the face point (xf, 1024). Returns (fate, start, direction, end): fate "out" (it
    stops on the booth's own north pane or the slit's side on the way out), "jamb" (on a recess's side), or the
    thing the returned ray stops on; start the returned ray's point at the face, end where it stops. `margin`: a
    missile's radius, kept clear of every edge on the way out."""
    d = (xf - eye[0], FACE - eye[1])
    for y in (TRACK, SLIT_N):
        if not (S1 + margin <= x_at(eye, d, y) <= S2 - margin):
            return "out", None, d, None
    n = leaf_of(xf)
    a, b = B.FRAMES[n]
    for y in (FACE, PORTAL, STUB_END):
        if not (a + margin <= x_at(eye, d, y) <= b - margin):
            return "jamb", None, d, None
    xp = x_at(eye, d, PORTAL)
    back = (-d[0], -d[1])                       # the half-turn about (0, PORTAL)
    start = (-xp + back[0] * (FACE - PORTAL) / back[1], FACE)
    best, what = 1e9, "none"
    for p, q, w in STOPS:
        t = hit(start, back, p, q, ends=(w == "wall"))       # (the hall's corners: a wall's end stops a ray too)
        if t is not None and t < best:
            best, what = t, w
    end = (start[0] + back[0] * best, start[1] + back[1] * best)
    return what, start, back, end


def hit(o, d, p, q, ends=False):
    """The parameter t > 0 where o + t d meets the segment p-q, or None; through an end point only with `ends`."""
    ex, ey = q[0] - p[0], q[1] - p[1]
    den = d[0] * ey - d[1] * ex
    if abs(den) < 1e-12:
        return None
    t = ((p[0] - o[0]) * ey - (p[1] - o[1]) * ex) / den
    u = ((p[0] - o[0]) * d[1] - (p[1] - o[1]) * d[0]) / den
    if ends:
        return t if t > 1e-9 and -1e-9 <= u <= 1 + 1e-9 else None
    return t if t > 1e-9 and 1e-6 < u < 1 - 1e-6 else None      # (a ray through an end point grazes it)


def half_width(y):
    return SW if y < STEP else NW


def in_hall(x, y):
    if not (HY1 <= y <= TRACK and abs(x) <= half_width(y)):
        return False
    if BX1 <= x <= BX2 and MY1 <= y <= BY2:
        return False
    if DX1 <= x <= DX2 and DY1 <= y <= DY2:
        return False
    return True


def seg_dist(c, s, e):
    vx, vy = e[0] - s[0], e[1] - s[1]
    L = vx * vx + vy * vy
    t = 0 if L == 0 else max(0, min(1, ((c[0] - s[0]) * vx + (c[1] - s[1]) * vy) / L))
    return math.hypot(s[0] + vx * t - c[0], s[1] + vy * t - c[1])


def rays():
    out = []
    for eye in EYES:
        for xf in ENTRIES:
            out.append((eye, xf) + cast(eye, xf))
    return out


def survey():
    all_rays = rays()
    fates = {}
    seen = set()
    back = []
    for eye, xf, what, s, d, e in all_rays:
        fates[what] = fates.get(what, 0) + 1
        if s is None:
            continue
        back.append((eye, s, e, what))
        L = math.hypot(e[0] - s[0], e[1] - s[1])
        n = int(L / 2) + 1
        for i in range(n + 1):
            x, y = s[0] + (e[0] - s[0]) * i / n, s[1] + (e[1] - s[1]) * i / n
            if in_hall(x, y):
                seen.add((int((x - HX1) // CELL), int((y - HY1) // CELL)))
    cols, rows = (HX2 - HX1) // CELL, TRACK // CELL
    hall = {(i, j) for i in range(cols) for j in range(rows)
            if in_hall(HX1 + i * CELL + CELL / 2, HY1 + j * CELL + CELL / 2)}
    extra_seen = {name: set() for name, _ in EXTRAS}
    for eye, s, e, what in back:
        if not EXTRAS:
            break
        L = math.hypot(e[0] - s[0], e[1] - s[1])
        n = int(L / 2) + 1
        for i in range(n + 1):
            x, y = s[0] + (e[0] - s[0]) * i / n, s[1] + (e[1] - s[1]) * i / n
            for name, (x1, y1, x2, y2) in EXTRAS:
                if x1 < x < x2 and y1 < y < y2:
                    extra_seen[name].add((int((x - x1) // CELL), int((y - y1) // CELL)))
    global EXTRA_REPORT
    EXTRA_REPORT = []
    for name, (x1, y1, x2, y2) in EXTRAS:
        cells = {(i, j) for i in range(int((x2 - x1) // CELL)) for j in range(int((y2 - y1) // CELL))}
        sn = extra_seen[name] & cells
        pk = sorted((x1 + i * CELL + CELL / 2, y1 + j * CELL + CELL / 2) for (i, j) in cells - sn
                    if sees_booth((x1 + i * CELL + CELL / 2, y1 + j * CELL + CELL / 2)))
        EXTRA_REPORT.append((name, len(cells), len(sn), pk))
    seen &= hall
    parking = {(i, j) for (i, j) in hall - seen if sees_booth((HX1 + i * CELL + CELL / 2, HY1 + j * CELL + CELL / 2))}
    lines = []
    for j in reversed(range(rows)):
        row = ""
        for i in range(cols):
            cx, cy = HX1 + i * CELL + CELL / 2, HY1 + j * CELL + CELL / 2
            if (i, j) in hall:
                row += "o" if (i, j) in seen else ("P" if (i, j) in parking else ".")
            elif BX1 <= cx <= BX2 and BY1 <= cy <= BY2:
                row += "B"
            elif DX1 <= cx <= DX2 and DY1 <= cy <= DY2:
                row += "D"
            elif BX1 <= cx <= BX2 and MY1 <= cy <= MY2:
                row += "#"
            else:
                row += " "
        lines.append(row)
    return all_rays, fates, back, hall, seen, parking, lines


def sees_booth(c):
    """Is some eye place in straight sight from c (the panes pass sight; the machine, the shut door and the walls
    stop it)?"""
    for eye in EYES:
        d = (eye[0] - c[0], eye[1] - c[1])
        if all(hit_seg(c, d, p, q) is None for p, q in SIGHT_STOPS):
            return True
    return False


def hit_seg(o, d, p, q):
    """As hit(), within the segment o .. o + d; a solid's corner stops sight too."""
    t = hit(o, d, p, q, ends=True)
    return t if t is not None and t < 1 else None


def can_hit(back, c, r):
    """The eye places from which some returned ray passes within r of c before it stops."""
    eyes = set()
    for eye, s, e, what in back:
        if seg_dist(c, s, e) <= r:
            eyes.add(eye)
    return eyes


def places(side):
    """(name, centre, radius) for the table: touching the booth's pane, the machine's face, the aisle's middle."""
    out = []
    sg = 1 if side == "east" else -1
    for r in (20, 30, 48):
        for y in range(BY1, BY2 + 1, 16):
            out.append(("pane", (sg * (BX2 + r), min(y, TRACK - r)), r))
        for y in range(MY1, MY2 + 1, 32):
            out.append(("machine", (sg * (BX2 + r), y), r))
        for y in range(0, TRACK + 1, 64):
            yy = max(r, min(y, TRACK - r))
            out.append(("aisle", (sg * (BX2 + half_width(yy)) / 2, yy), r))
        # the outer corners: at the rail's end, at the step (north of it and south of it)
        out.append(("railend", (sg * (NW - r), TRACK - r), r))
        out.append(("step N", (sg * (NW - r), STEP + r), r))
        out.append(("step S", (sg * (SW - r), STEP - r), r))
    seen, uniq = set(), []
    for o in out:
        if (o[1], o[2]) not in seen:
            seen.add((o[1], o[2]))
            uniq.append(o)
    return uniq


def his_shots():
    """MODE 2e's predictions: (eye x, face x, fate, x at y 720, x at y 512, where it stops)."""
    out = []
    for ex in (-32, 0, 32):
        for p in (12, 40, 68):
            for sg in (-1, 1):
                xf = sg * p
                what, s, d, e = cast((ex, 752), xf)
                if s is None:
                    stop = (x_at((ex, 752), d, TRACK), TRACK) if what == "out" else None
                    out.append((ex, xf, what, None, None, stop))
                    continue
                at = {}
                for y in (720, 512):
                    at[y] = x_at(s, d, y) if e[1] <= y else None
                out.append((ex, xf, what, at[720], at[512], e))
    return out


EXTRA_REPORT = []


def main11():
    for title, state in (("the fight: the pens and the closet open, the door with locks 1 and 2 held shut, the gate shut",
                          dict(door=False, pens=True, closet=True, gate=False)),
                         ("all open: the door's recess, the pens, the closet, the gate's passage",
                          dict(door=True, pens=True, closet=True, gate=True)),
                         ("all shut (before HALL LIVE)", dict(door=False, pens=False, closet=False, gate=False))):
        setup11(**state)
        all_rays, fates, back, hall, seen, parking, lines = survey()
        print(f"MAP11 survey ({title}), in the trial's coordinates (MAP11's x - 400, y - 1680):")
        print("  where they stop: " + ", ".join(f"{k} {v}" for k, v in sorted(fates.items(), key=lambda kv: -kv[1])))
        print(f"  the hall proper: {len(hall)} cells of {CELL}; seen {len(seen)} ({100 * len(seen) / len(hall):.1f}%); "
              f"parking cells {len(parking)}"
              + (": " + ", ".join(f"({HX1 + i * CELL + CELL // 2},{j * CELL + CELL // 2})" for i, j in sorted(parking))
                 if parking else ""))
        for name, n, sn, pk in EXTRA_REPORT:
            print(f"  {name}: {n} cells; seen {sn} ({100 * sn / n:.1f}%); parking {len(pk)}"
                  + (": " + ", ".join(f"({x:.0f},{y:.0f})" for x, y in pk) if pk else ""))
        for row in lines:
            print("    " + row)
        if state["pens"] and not state["door"]:
            plan_report()


# --- the bot's plan (boothtest.zs: Reach, BoxReach, ReachBody) -----------------------------------------------------------
# The bot of the counted fights stands at 36 eye places (x every 8 from -32 to 32, y 704, 720, 736, 752) and fires only
# along a line it has worked out: the trial's (BOOTH; MAP11's until 2026-12-11) aims at the middle of a body and wants
# the missile's radius + 1 (rocket 12, plasma 14, shotgun 0) clear of every edge by round distance; MAP11's since
# 2026-12-11 keeps a missile's square clear of every line (each line widened into a rectangle) and aims at the middle,
# else at points of the body's box off the middle (half its radius less 2, then all of it, eight ways), else (a
# missile) at points off the box where the missile's box still overlaps it (half and all of r + m - 2 across). A place in his
# sight that the plan reaches from no eye place is a place where a monster stands and the bot never fires at it.
PLAN_EYES = [(x, y) for y in (704, 720, 736, 752) for x in range(-32, 33, 8)]
PLAN_MARGINS = {"shotgun": 0, "rocket": 12, "plasma": 14}
PAIR_SEGS = [((-B.NW, FACE), (-72, FACE)), ((-8, FACE), (8, FACE)), ((72, FACE), (B.NW, FACE))] + \
    [((x, FACE), (x, STUB_END)) for x in (-72, -8, 8, 72)]


def plan_stops():
    """The bot's obstacles (boothtest.zs Obstacles(): the trial's hall in both maps): (a, b, kind)."""
    walls = [((-B.SW, 0), (-B.SW, B.STEP_Y)), ((-B.SW, B.STEP_Y), (-B.NW, B.STEP_Y)), ((-B.NW, B.STEP_Y), (-B.NW, FACE)),
             ((B.SW, 0), (B.SW, B.STEP_Y)), ((B.SW, B.STEP_Y), (B.NW, B.STEP_Y)), ((B.NW, B.STEP_Y), (B.NW, FACE)),
             ((-B.SW, 0), (B.SW, 0))]
    return BOOTH_STOPS + [(a, b, "wall") for a, b in walls]


def _segseg(a, b, p, q):
    d = (b[0] - a[0], b[1] - a[1])
    t = hit(a, d, p, q)
    if t is not None and t <= 1:
        return 0.0
    return min(seg_dist(a, p, q), seg_dist(b, p, q), seg_dist(p, a, b), seg_dist(q, a, b))


def reach_round(eye, q, m, stops):
    """The trial's Reach: aimed at the image of q, m clear of every edge (round)."""
    d = (-q[0] - eye[0], 2 * PORTAL - q[1] - eye[1])
    if d[1] <= 0:
        return False
    for y in (TRACK, SLIT_N):
        if not (S1 + m <= x_at(eye, d, y) <= S2 - m):
            return False
    xf = x_at(eye, d, FACE)
    n = 121 if -72 + m < xf < -8 - m else 122 if 8 + m < xf < 72 - m else 0
    if not n:
        return False
    a, b = B.FRAMES[n]
    for y in (PORTAL, STUB_END):
        if not (a + m < x_at(eye, d, y) < b - m):
            return False
    xp = x_at(eye, d, PORTAL)
    s = (-xp + (-d[0]) * (FACE - PORTAL) / (-d[1]), FACE)
    return all(_segseg(s, q, p1, p2) >= max(m, 0.01) for p1, p2, w in stops)


def reach_box(eye, q, m, stops):
    """MAP11's BoxReach: the missile's square (half side m) clear of every line, out to the portal line and back."""
    d = (-q[0] - eye[0], 2 * PORTAL - q[1] - eye[1])
    if d[1] <= 0:
        return False
    m = max(m, 0.5)
    t = (PORTAL - eye[1]) / d[1]
    pp = (eye[0] + d[0] * t, PORTAL)
    for a, b, out in ((eye, pp, True), ((-pp[0], PORTAL), q, False)):
        for p1, p2, w in stops + [(u, v, "pair") for u, v in PAIR_SEGS]:
            if out and w == "slit":
                continue
            x1, x2 = sorted((p1[0], p2[0]))
            y1, y2 = sorted((p1[1], p2[1]))
            if seg_rect(a, b, x1 - m, y1 - m, x2 + m, y2 + m):
                return False
    return True


def seg_rect(a, b, x1, y1, x2, y2):
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x1), (dx, x2 - a[0]), (-dy, a[1] - y1), (dy, y2 - a[1])):
        if abs(p) < 1e-12:
            if q <= 0:
                return False
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 >= t1:
            return False
    return True


def plan_eyes(q, m, box, r=20, first=False):
    """The eye places from which the plan fires at a body of radius r at q: the trial's (box False) or MAP11's.
    `first`: stop at the first one found."""
    stops = plan_stops()
    pts = [q] if not box else [q] + [(q[0] + i * (r - 2) * k / 2, q[1] + j * (r - 2) * k / 2) for k in (1, 2)
                                     for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
    if box and m > 0:           # (a missile: points off the body's box, where the two boxes still overlap)
        o = r + m - 2
        pts += [(q[0] + i * o / 2, q[1] + j * o / 2) for i in range(-2, 3) for j in range(-2, 3) if abs(i) == 2 or abs(j) == 2]
    out = []
    for e in PLAN_EYES:
        if any((reach_box if box else reach_round)(e, p, m, stops) for p in pts):
            out.append(e)
            if first:
                break
    return out


def plan_report(names=("the trial's plan (at the middle, round margins)", "MAP11's plan (by boxes, off the middle too)")):
    """Places in his sight where a body of radius 20 fits, and from how many eye places each plan fires at it; the
    places it never fires at (parking by the plan)."""
    cols, rows = (HX2 - HX1) // CELL, TRACK // CELL
    places = [(HX1 + i * CELL + CELL / 2, HY1 + j * CELL + CELL / 2) for j in range(rows) for i in range(cols)]
    places = [q for q in places if in_hall(*q) and body_fits(q) and sees_booth(q)]
    print(f"  the bot's plan: {len(places)} places in his sight where a body of radius 20 fits (cell middles)")
    for box, name in ((False, names[0]), (True, names[1])):
        for wn, m in PLAN_MARGINS.items():
            unmet = [q for q in places if not plan_eyes(q, m, box, first=True)]
            print(f"    {name}, {wn} (margin {m}): fires at none of them from any eye place: {len(unmet)}"
                  + (": " + " ".join(f"({x:.0f},{y:.0f})" for x, y in unmet) if unmet else ""))
    for q in ((-72, 560), (-72, 600), (-72, 640), (-72, 660), (72, 560), (72, 600), (72, 640), (72, 660)):
        print(f"    ({q[0]},{q[1]}): eye places, the trial's plan / MAP11's: "
              + ", ".join(f"{wn} {len(plan_eyes(q, m, False))} / {len(plan_eyes(q, m, True))}" for wn, m in PLAN_MARGINS.items()))


# --- the engine's rays (boothtest.zs: BOOTH MODE 6, MAP11 MODE 11) ------------------------------------------------------
KIND_NAME = {0: "hitscan", 1: "rocket", 2: "plasma"}
KIND_RADIUS = {0: 0, 1: 11, 2: 13}           # a rocket's and a plasma ball's radius: a missile meets a body when their
                                             # boxes overlap; a trace when it crosses the body's box


def read_engine(path):
    """The log's ray lines: (kind, eye, face x, back, end, what, sample)."""
    out = []
    for line in open(path, errors="replace"):
        if not line.startswith("AJARTEST ray "):
            continue
        f = line.split()
        k, ex, ey, xf, back = int(f[2]), float(f[3]), float(f[4]), int(f[5]), int(f[6])
        end = (float(f[7]), float(f[8]))
        what = f[10]
        sample = None if float(f[11]) > 9000 else (float(f[11]), float(f[12]))
        out.append((k, (ex, ey), xf, back, end, what, sample))
    return out


def back_line(eye, xf):
    """The returned leg by the half-turn: its first point at the face and its heading."""
    d = (xf - eye[0], FACE - eye[1])
    xp = x_at(eye, d, PORTAL)
    back = (-d[0], -d[1])
    return (-xp + back[0] * (FACE - PORTAL) / back[1], FACE), back


def seg_box(s, e, q, h):
    """Does the segment s-e pass through the square of half side h round q (Liang-Barsky)?"""
    t0, t1 = 0.0, 1.0
    dx, dy = e[0] - s[0], e[1] - s[1]
    for p, qq in ((-dx, s[0] - (q[0] - h)), (dx, (q[0] + h) - s[0]), (-dy, s[1] - (q[1] - h)), (dy, (q[1] + h) - s[1])):
        if abs(p) < 1e-12:
            if qq < 0:
                return False
            continue
        t = qq / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def body_fits(q, r=20):
    """A body of radius r can stand with its middle at q (its box clear of the walls, the machine, the booth, the door)."""
    return all(in_hall(q[0] + a * r, q[1] + b * r) for a in (-1, 0, 1) for b in (-1, 0, 1))


def engine_report(path):
    rays = read_engine(path)
    legs = {0: [], 1: [], 2: []}
    worst = 0.0
    for k, eye, xf, back, end, what, sample in rays:
        if not back:
            continue
        s, d = back_line(eye, xf)
        if sample:
            n = math.hypot(*d)
            worst = max(worst, abs((sample[0] - s[0]) * d[1] - (sample[1] - s[1]) * d[0]) / n)
        legs[k].append((eye, xf, s, end, what))
    print(f"engine rays: {len(rays)} ({', '.join(f'{KIND_NAME[k]} {sum(1 for r in rays if r[0] == k)}' for k in legs)}); "
          f"came back: {', '.join(f'{KIND_NAME[k]} {len(v)}' for k, v in legs.items())}; the engine's returned legs off "
          f"the half-turn's line by at most {worst:.2f}")
    for k in legs:
        stops = {}
        for r in rays:
            if r[0] == k:
                key = ("back: " if r[3] else "out: ") + r[5]
                stops[key] = stops.get(key, 0) + 1
        print(f"  {KIND_NAME[k]}: where they stop: " + ", ".join(f"{w} {n}" for w, n in sorted(stops.items(), key=lambda kv: -kv[1])[:12]))
    eyes = sorted({r[1] for r in rays})
    print("  the places asked about (a body of radius 20): survey rays from these eye places within 20 of its middle; "
          "the engine's, by kind: met / stopped before it (on what); eye places from which some engine ray meets it")
    for qx in (-72, 72):
        for qy in (560, 600, 640, 660):
            q = (qx, qy)
            sv = {}
            for eye in eyes:
                for xf in ENTRIES:
                    what, st, d, e = cast(eye, xf)
                    if st is not None and seg_dist(q, st, e) <= 20:
                        sv[(eye, xf)] = what
            print(f"    ({qx},{qy}) sees him {sees_booth(q)}; the survey: {len(sv)} rays from {len({e for e, _ in sv})} eye places")
            for k in legs:
                h = 20 + KIND_RADIUS[k]
                by = {(eye, xf): (st, end, what) for eye, xf, st, end, what in legs[k]}
                met, stopped = 0, {}
                for key in sv:
                    if key in by and seg_box(by[key][0], by[key][1], q, h):
                        met += 1
                    else:
                        w = by[key][2] if key in by else "out: " + next(r[5] for r in rays if r[0] == k and r[1] == key[0] and r[2] == key[1])
                        stopped[w] = stopped.get(w, 0) + 1
                meyes = {eye for eye, xf, st, end, what in legs[k] if seg_box(st, end, q, h)}
                print(f"      {KIND_NAME[k]:7s}: met {met}, stopped {sum(stopped.values())}"
                      + (" (" + ", ".join(f"{w} {n}" for w, n in sorted(stopped.items(), key=lambda kv: -kv[1])) + ")" if stopped else "")
                      + f"; met from {len(meyes)} eye places in all")
    # every place in the hall proper where a body of radius 20 fits: met by some engine ray of the kind?
    cols, rows = (HX2 - HX1) // CELL, TRACK // CELL
    for k in legs:
        h = 20 + KIND_RADIUS[k]
        park, fit, lines = [], 0, []
        for j in reversed(range(rows)):
            row = ""
            for i in range(cols):
                q = (HX1 + i * CELL + CELL / 2, HY1 + j * CELL + CELL / 2)
                if not in_hall(*q):
                    row += " "
                    continue
                if not body_fits(q):
                    row += ","
                    continue
                fit += 1
                met = any(seg_box(st, end, q, h) for eye, xf, st, end, what in legs[k])
                if met:
                    row += "o"
                elif sees_booth(q):
                    row += "P"
                    park.append(q)
                else:
                    row += "."
            lines.append(row)
        print(f"  {KIND_NAME[k]}: places where a body of radius 20 fits {fit}; in his sight and met by no {KIND_NAME[k]}: "
              f"{len(park)}" + (": " + " ".join(f"({x:.0f},{y:.0f})" for x, y in park) if park else ""))
        if "--maps" in sys.argv:
            for row in lines:
                print("    " + row)


def main():
    if "--engine" in sys.argv:
        if "--map11" in sys.argv:
            setup11()
        return engine_report(sys.argv[sys.argv.index("--engine") + 1])
    if "--map11" in sys.argv:
        return main11()
    if "--first-shape" in sys.argv:
        setup(384, 384, STEP)
        print("(the first shape: the hall 768 wide all through)")
    all_rays, fates, back, hall, seen, parking, lines = survey()
    print(f"BOOTH survey: {len(EYES)} eye places x {len(ENTRIES)} entry points = {len(all_rays)} rays")
    print("  where they stop: " + ", ".join(f"{k} {v}" for k, v in sorted(fates.items(), key=lambda kv: -kv[1])))
    print(f"  (out: on the booth's own north pane or the slit's side, going out; jamb: on a recess's side; pane, slit,"
          f" machine, door, wall: the returned ray's first stop)")
    print(f"  the hall proper: {len(hall)} cells of {CELL}; seen {len(seen)} ({100 * len(seen) / len(hall):.1f}%)")
    print(f"  parking cells (not crossed by a returned ray, the booth's inside in straight sight from the middle): {len(parking)}")
    print(f"  map (north up, y 768 at the top, y 0 at the bottom, x {HX1} at the left; o seen, . not seen, P parking, # the"
          " machine, B the booth, D its door, blank outside the hall):")
    for row in lines:
        print("    " + row)
    plan_report()
    for side in ("east", "west"):
        print(f"  monsters on the {side} side: can some returned ray hit it, from how many of the {len(EYES)} eye places")
        for name, c, r in places(side):
            eyes = can_hit(back, c, r)
            print(f"    r {r:2d} {name:8s} at ({c[0]:5.0f},{c[1]:4.0f}): {'HIT' if eyes else 'no '} {len(eyes):2d}"
                  + (f"  (eye y {sorted({e[1] for e in eyes})})" if eyes else ""))
    print("  his shots (MODE 2e): from (x, 752) at the face point; x at y 720 and y 512 of the returned line, or where it stops")
    for ex, xf, what, a, b, stop in his_shots():
        fa = f"{a:7.1f}" if a is not None else "     - "
        fb = f"{b:7.1f}" if b is not None else "     - "
        st = f"({stop[0]:.1f},{stop[1]:.1f})" if stop else "-"
        print(f"    eye {ex:3d} face {xf:4d}: {what:7s} y720 {fa} y512 {fb}  stops at {st}")


if __name__ == "__main__":
    main()
