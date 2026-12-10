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


def main():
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
