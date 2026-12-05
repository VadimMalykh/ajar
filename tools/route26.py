"""A way on foot through The Citadel (Doom II's MAP19, MAP26's piece T) from the alcove behind id's start (sector 180,
where the third doorway's far end, 253, comes in) to the courtyard (39) in front of the second doorway (152, in id's
line 404), for a body 32 wide, with no key: PLAN.md, "Owed", MAP26's skull-locked doors. Run by hand; not part of the
build. Its waypoints are pasted into src/zscript/map26.zs (Map26Test, MODE=11), which walks them in the level.

  python3 tools/route26.py [doom2.wad]          (or IWAD=...; default /iwad/doom2.wad: in docker, as tools/smoke.sh)

What it takes from MAP26 (tools/map_anydoor.py, citadel()): the exit building's sectors (T_GONE) are gone, their lines
to the rest walls; the alcove's ceiling 136; the keys and the things of multiplayer alone taken out; monsters are not
in the way (the test removes them). id's other things that block (pillars, torches, barrels, trees) stand where id has
them, on every skill. Doors: id's keyless manual doors (on USE, the line's back sector) count as open (to the lowest
ceiling round them less 4, as Doom opens them) and are listed, to be opened by USE; key-locked doors are walls; doors
and lifts worked by switches or by walking over a line stand as id left them.

The body: Doom's box, 16 from the centre each way; it stands where no line it touches blocks (one-sided, or flagged
blocking), where the opening over it (the lowest ceiling less the highest floor of the sectors it touches) is 56 at
least; it steps up 24 at most, drops any height. A grid of 16, A* with a cost for coming within 24 of a wall or a step
(the margin), for damaging floors and for crossing a line with a special that walking sets off (lifts, teleports:
listed if the way needs one), then straightened into waypoints whose legs keep the centre 20 from walls where they can.
A door is entered only through a door line of its own, from that line's front (Doom uses no line from behind). Each
door gets a waypoint 40 in front of its line: the test stops there, faces the line and presses USE.

With no way by plain doors alone, each of id's keyless switches whose work the search can reckon with (a floor lowered,
a door opened: SWITCH_FX) and that the player reaches is pressed in turn, from 40 in front of it, and the shortest way
through one is given (as id's MAP19 needs: switch 1205 lowers the block in the south gate's passage)."""
import bisect
import heapq
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classic  # noqa: E402

GONE = (10, 11, 12, 13, 14, 15, 16, 17, 18)      # map_anydoor.T_GONE
ALCOVE, ALCOVE_CEIL = 180, 136                    # map_anydoor.T_ALCOVE, T_ALCOVE_CEIL
COURT_LINE, COURT_AT, COURT_W = 404, 128, 128     # map_anydoor.T_COURT_WAY: the second doorway's mouth in line 404
COURT = 39
START = (464, -2232)                              # the alcove's mouth: 16 in front of its back wall (line 2, y -2256)
GOAL_OUT = 64                                     # the goal: this far in front of the doorway's middle
GRID = 16
OFF = 0.5                                         # the grid's cells off id's whole numbers: no centre lies on a line
R = 16                                            # Doom's player: radius 16, height 56, steps 24
HEIGHT, STEP = 56, 24
MARGIN = 24                                       # a cell whose box of this radius is not clear costs more
LEG_R = 20                                        # a straightened leg keeps its centre this far from walls

MANUAL = {1, 26, 27, 28, 31, 32, 33, 34, 117, 118}            # doors on USE, moving the line's back sector
LOCKED = {26, 27, 28, 32, 33, 34, 99, 133, 134, 135, 136, 137}
WALK = {2, 3, 4, 5, 6, 8, 10, 12, 13, 16, 17, 19, 22, 25, 30, 35, 36, 37, 38, 39, 40, 44, 52, 53, 54, 56, 57, 58, 59,
        100, 104, 108, 109, 110, 119, 121, 124, 125, 130, 141,                                   # W1
        72, 73, 74, 75, 76, 77, 79, 80, 81, 82, 83, 84, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 105, 106,
        107, 120, 126, 128, 129}                                                                 # WR
TELE = {39, 97, 125, 126}
LIFT = {10, 21, 62, 88, 120, 121, 122, 123}
DAMAGE = {4, 5, 7, 11, 16}                        # sector types that hurt
# things that block a player, with their radius (Doom's decorations that are solid)
SOLID = {2035: 10, 70: 16, 54: 32, **{t: 16 for t in (25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 36, 37, 41, 42, 43, 44,
                                                       45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57, 72, 73, 74, 75,
                                                       76, 77, 78, 85, 86, 2028)}}
KEYS = {5, 6, 13, 38, 39, 40}


def load(path):
    verts, lines, sides, sectors, things = classic.read_map(classic.Wad(path).map("MAP19"))
    for l in lines:
        l["fs"] = sides[l["front"]]["sector"]
        l["bs"] = None if l["back"] == 0xFFFF else sides[l["back"]]["sector"]
        if l["fs"] in GONE and l["bs"] in GONE:
            l["gone"] = True
        elif l["fs"] in GONE or l["bs"] in GONE:      # made a wall facing the kept side (Piece.trim)
            l["fs"], l["bs"] = (l["bs"], None) if l["fs"] in GONE else (l["fs"], None)
            l["walled"] = True
    lines = [dict(l, i=i) for i, l in enumerate(lines)]
    lines = [l for l in lines if not l.get("gone")]
    sectors = [dict(s) for s in sectors]
    sectors[ALCOVE]["ceil"] = ALCOVE_CEIL
    return verts, lines, sectors, things


class Level:
    def __init__(self, path):
        self.verts, self.lines, self.sectors, self.things = load(path)
        self.byi = {l["i"]: l for l in self.lines}
        self.rows = {}
        nb = {}
        for l in self.lines:
            if l["bs"] is not None:
                nb.setdefault(l["fs"], set()).add(l["bs"])
                nb.setdefault(l["bs"], set()).add(l["fs"])
        # doors: the back sector of a manual door line; open to the lowest ceiling round it less 4
        self.door = {}                    # sector -> [door lines]
        self.locked = set()
        for l in self.lines:
            if l["special"] in MANUAL and l["bs"] is not None:
                self.door.setdefault(l["bs"], []).append(l["i"])
        self.ceil = [s["ceil"] for s in self.sectors]
        for s, ls in self.door.items():
            if all(self.byi[i]["special"] in LOCKED for i in ls):
                self.locked.add(s)        # a wall
            else:
                self.ceil[s] = min(self.sectors[n]["ceil"] for n in nb[s]) - 4
        self.floor = [s["floor"] for s in self.sectors]
        self.solid = [(t["x"], t["y"], SOLID[t["type"]], i) for i, t in enumerate(self.things)
                      if t["type"] in SOLID and not t["flags"] & 16]
        xs = [self.verts[l[k]][0] for l in self.lines for k in ("v1", "v2")]
        ys = [self.verts[l[k]][1] for l in self.lines for k in ("v1", "v2")]
        self.box = (min(xs), min(ys), max(xs), max(ys))
        # lines by blocks of 128
        self.blocks = {}
        for l in self.lines:
            (x1, y1), (x2, y2) = self.verts[l["v1"]], self.verts[l["v2"]]
            for bx in range(int(min(x1, x2) // 128), int(max(x1, x2) // 128) + 1):
                for by in range(int(min(y1, y2) // 128), int(max(y1, y2) // 128) + 1):
                    self.blocks.setdefault((bx, by), []).append(l)

    def seg(self, l):
        return self.verts[l["v1"]], self.verts[l["v2"]]

    def near(self, x1, y1, x2, y2):
        seen = set()
        for bx in range(int(x1 // 128), int(x2 // 128) + 1):
            for by in range(int(y1 // 128), int(y2 // 128) + 1):
                for l in self.blocks.get((bx, by), ()):
                    if l["i"] not in seen:
                        seen.add(l["i"])
                        yield l

    def row(self, y):
        """The lines a row at y crosses, west to east: (x, line), kept."""
        if y not in self.rows:
            out = []
            for l in self.lines:
                (ax, ay), (bx, by) = self.seg(l)
                if (ay > y) != (by > y):
                    out.append((ax + (y - ay) * (bx - ax) / (by - ay), l["i"]))
            out.sort()
            self.rows[y] = ([x for x, _ in out], [self.byi[i] for _, i in out])
        return self.rows[y]

    def sector_at(self, x, y):
        """The sector of (x, y): by the nearest line a ray to the east meets, or None in the void."""
        xs, ls = self.row(y)
        k = bisect.bisect_left(xs, x)
        if k == len(xs):
            return None
        hit = ls[k]
        (ax, ay), (bx, by) = self.seg(hit)
        right = (bx - ax) * (y - ay) - (by - ay) * (x - ax) < 0
        return hit["fs"] if right else hit["bs"]

    def stand(self, x, y, r, sec=None):
        """Where a body of radius r stands at (x, y): (floor, ceiling), or None where it cannot (a wall, a thing, too
        low); and the special lines its box touches."""
        if sec is None:
            sec = self.sector_at(x, y)
        if sec is None or sec in self.locked:
            return None
        fl, ce = self.floor[sec], self.ceil[sec]
        for l in self.near(x - r, y - r, x + r, y + r):
            (ax, ay), (bx, by) = self.seg(l)
            if not box_hits(ax, ay, bx, by, x - r, y - r, x + r, y + r):
                continue
            if l["bs"] is None or l["flags"] & 1 or l["fs"] in self.locked or l["bs"] in self.locked:
                return None
            fl = max(fl, self.floor[l["fs"]], self.floor[l["bs"]])
            ce = min(ce, self.ceil[l["fs"]], self.ceil[l["bs"]])
        if ce - fl < HEIGHT:
            return None
        for tx, ty, tr, _ in self.solid:
            if abs(tx - x) < tr + r and abs(ty - y) < tr + r:
                return None
        return fl, ce

    def crossed(self, x1, y1, x2, y2):
        """The lines the centre's way from (x1, y1) to (x2, y2) crosses."""
        out = []
        for l in self.near(min(x1, x2) - 1, min(y1, y2) - 1, max(x1, x2) + 1, max(y1, y2) + 1):
            (ax, ay), (bx, by) = self.seg(l)
            if seg_cross(x1, y1, x2, y2, ax, ay, bx, by):
                out.append(l)
        return out


def box_hits(ax, ay, bx, by, x1, y1, x2, y2):
    """Does the segment a-b touch the box's inside (Liang-Barsky)?"""
    t0, t1 = 0.0, 1.0
    dx, dy = bx - ax, by - ay
    for p, q in ((-dx, ax - x1), (dx, x2 - ax), (-dy, ay - y1), (dy, y2 - ay)):
        if p == 0:
            if q <= 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 >= t1:
                return False
    return True


def seg_cross(x1, y1, x2, y2, ax, ay, bx, by):
    def side(px, py, qx, qy, rx, ry):
        return (qx - px) * (ry - py) - (qy - py) * (rx - px)
    d1, d2 = side(ax, ay, bx, by, x1, y1), side(ax, ay, bx, by, x2, y2)
    d3, d4 = side(x1, y1, x2, y2, ax, ay), side(x1, y1, x2, y2, bx, by)
    return d1 * d2 < 0 and d3 * d4 < 0


def goal_of(lv):
    l = lv.byi[COURT_LINE]
    (ax, ay), (bx, by) = lv.seg(l)
    n = math.hypot(bx - ax, by - ay)
    d = ((bx - ax) / n, (by - ay) / n)
    out = (-d[1], d[0])           # the room is on the line's right... (cut_place: out = (-d.y, d.x) is behind it)
    mid = (ax + d[0] * (COURT_AT + COURT_W / 2), ay + d[1] * (COURT_AT + COURT_W / 2))
    front = (-out[0], -out[1])
    return mid, front


def search(lv, start, goal):
    """A* over the grid from start to goal: the cells of the way, or None (and the cells reached). With no goal, the
    cost of every cell reached."""
    x0, y0, x1, y1 = lv.box
    cell = {}

    def info(c):
        if c not in cell:
            x, y = c[0] * GRID + OFF, c[1] * GRID + OFF
            sec = lv.sector_at(x, y)
            st = lv.stand(x, y, R, sec)
            wide = lv.stand(x, y, MARGIN, sec) if st else None
            cell[c] = (sec, st, wide is not None and wide[0] == st[0])
        return cell[c]

    s = (round((start[0] - OFF) / GRID), round((start[1] - OFF) / GRID))
    g = (round((goal[0] - OFF) / GRID), round((goal[1] - OFF) / GRID)) if goal else None
    assert info(s)[1], ("the start is not clear", start)
    assert not g or info(g)[1], ("the goal is not clear", goal)
    best = {s: 0.0}
    prev = {s: None}
    todo = [(0.0, s)]
    while todo:
        f, c = heapq.heappop(todo)
        if c == g:
            break
        cost = best[c]
        sec, st, wide = info(c)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            n = (c[0] + dx, c[1] + dy)
            if not (x0 <= n[0] * GRID <= x1 and y0 <= n[1] * GRID <= y1):
                continue
            nsec, nst, nwide = info(n)
            if not nst or nst[0] - st[0] > STEP:
                continue
            step = GRID * math.hypot(dx, dy)
            k = 1.0 if nwide else 4.0
            if lv.sectors[nsec]["special"] in DAMAGE:
                k += 20.0
            extra = 0.0
            px, py = c[0] * GRID + OFF, c[1] * GRID + OFF
            shut = False
            for l in lv.crossed(px, py, n[0] * GRID + OFF, n[1] * GRID + OFF):
                # into a door's sector only through a door line of its own, from that line's front (Doom uses no line
                # from behind)
                (ax, ay), (bx, by) = lv.seg(l)
                front = (bx - ax) * (py - ay) - (by - ay) * (px - ax) < 0
                into = l["bs"] if front else l["fs"]
                if into in lv.door and not (front and l["special"] in MANUAL and l["special"] not in LOCKED):
                    shut = True
                if l["special"] in TELE:
                    extra += 1e6
                elif l["special"] in WALK:
                    extra += 5e4
            if shut:
                continue
            if nsec in lv.door:
                extra += 8.0
            nc = cost + step * k + extra
            if nc < best.get(n, 1e18):
                best[n] = nc
                prev[n] = c
                heapq.heappush(todo, (nc + (GRID * math.hypot(n[0] - g[0], n[1] - g[1]) if g else 0), n))
    if g is None:
        return best, cell
    if g not in prev:
        return None, {c: v for c, v in cell.items() if c in prev}
    path = []
    c = g
    while c is not None:
        path.append(c)
        c = prev[c]
    return path[::-1], cell


def clear_leg(lv, a, b, r, allow):
    """A straight leg from a to b: every 4 the body of radius r stands, never steps up more than 24, crosses no line
    with a special but those in `allow`."""
    n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 4))
    last = None
    for k in range(n + 1):
        x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
        st = lv.stand(x, y, r)
        if not st:
            return False
        if last is not None and st[0] - last > STEP:
            return False
        last = st[0]
    for l in lv.crossed(a[0], a[1], b[0], b[1]):
        if l["special"] and l["i"] not in allow:
            return False
    return True


def plan(lv, start, goal):
    """The way from start to goal as the level stands: its waypoints [(point, door line or None)], the grid's points,
    the doors on it, the other special lines it crosses; or None."""
    cells, _ = search(lv, start, goal)
    if not cells:
        return None
    pts = [(c[0] * GRID + OFF, c[1] * GRID + OFF) for c in cells]
    pts[0], pts[-1] = start, goal
    doors, specials = [], []
    for k in range(len(pts) - 1):
        for l in lv.crossed(*pts[k], *pts[k + 1]):
            if l["special"] in MANUAL:
                # a door is used from its front side: the one the way comes from
                (ax, ay), (bx, by) = lv.seg(l)
                x, y = pts[k]
                if (bx - ax) * (y - ay) - (by - ay) * (x - ax) < 0 and l["bs"] in lv.door:
                    doors.append((k, l))
            elif l["special"]:
                specials.append((k, l))
    # the way cut at each door: 40 in front of its line (at its middle if the body fits there, else where the way
    # crosses it), on the way's side
    marks = []
    for k, l in doors:
        (ax, ay), (bx, by) = lv.seg(l)
        n = math.hypot(bx - ax, by - ay)
        nx, ny = (by - ay) / n, -(bx - ax) / n               # the front's normal (Doom: the right side)
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        den = (x2 - x1) * (by - ay) - (y2 - y1) * (bx - ax)
        t = ((ax - x1) * (by - ay) - (ay - y1) * (bx - ax)) / den
        cx, cy = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        u = ((cx - ax) * (bx - ax) + (cy - ay) * (by - ay)) / n
        if abs(u - n / 2) < n / 2 - R:
            u = n / 2
        marks.append((k, (ax + (bx - ax) * u / n + nx * 40, ay + (by - ay) * u / n + ny * 40), l))
    # each stretch between marks straightened (a leg may cross the lines of the doors on the way, both faces: they
    # are open by then)
    allow = {l["i"] for _, _, d in marks for l in lv.lines if l["special"] in MANUAL and d["bs"] in (l["fs"], l["bs"])}
    way = [(start, None)]
    stops = [(0, start, None)] + marks + [(len(pts) - 1, goal, None)]
    for (k0, p0, _), (k1, p1, door) in zip(stops, stops[1:]):
        seq = [p0] + pts[k0 + 1:k1 + 1] + [p1]
        i = 0
        while i < len(seq) - 1:
            j = len(seq) - 1
            while j > i + 1 and not (clear_leg(lv, seq[i], seq[j], LEG_R, allow) or
                                     (j == i + 2 and clear_leg(lv, seq[i], seq[j], R, allow))):
                j -= 1
            if not clear_leg(lv, seq[i], seq[j], R, allow):
                print(f"  (a leg the grid gives that is not clear: {seq[i]} -> {seq[j]})")
            way.append((seq[j], door if j == len(seq) - 1 else None))
            i = j
    length = sum(math.hypot(b[0][0] - a[0][0], b[0][1] - a[0][1]) for a, b in zip(way, way[1:]))
    return dict(way=way, pts=pts, doors=doors, specials=specials, length=length)


# id's switches whose work the search can reckon with: (what it does, S1 or SR)
SWITCH_FX = {23: "lowest", 60: "lowest", 102: "highest", 45: "highest", 71: "highest+8", 70: "highest+8",
             29: "door", 63: "door", 103: "door", 61: "door", 111: "door", 114: "door", 112: "door", 115: "door"}


def neighbours(lv, s):
    return {l["bs"] if l["fs"] == s else l["fs"] for l in lv.lines if l["bs"] is not None and s in (l["fs"], l["bs"])} - {s}


def press(lv, l):
    """A switch's work on the level (its tag's sectors); what it did, in words."""
    fx = SWITCH_FX[l["special"]]
    done = []
    for s, sec in enumerate(lv.sectors):
        if sec["tag"] != l["tag"]:
            continue
        nf = [lv.floor[n] for n in neighbours(lv, s)]
        was = (lv.floor[s], lv.ceil[s])
        if fx == "lowest":
            lv.floor[s] = min(nf + [lv.floor[s]])
        elif fx.startswith("highest"):
            lv.floor[s] = max(nf) + (8 if fx.endswith("8") else 0)
        else:
            lv.ceil[s] = min(lv.sectors[n]["ceil"] for n in neighbours(lv, s)) - 4
        done.append(f"sector {s}: floor {was[0]} -> {lv.floor[s]}, ceiling {was[1]} -> {lv.ceil[s]}")
    return "; ".join(done)


def switch_spot(lv, l):
    """Where a player stands to press switch line l: 40 in front of its middle."""
    (ax, ay), (bx, by) = lv.seg(l)
    n = math.hypot(bx - ax, by - ay)
    return ((ax + bx) / 2 + (by - ay) / n * 40, (ay + by) / 2 - (bx - ax) / n * 40)


def show(lv, legs, goal):
    """The waypoints of the legs (each ends at a switch but the last), what is on the way, and the array for the test."""
    print("\nwaypoints (id's own coordinates; 'USE n': stop, face line n, press USE):")
    rows, length, k = [], 0.0, 0
    for leg, switch in legs:
        for i, (p, door) in enumerate(leg["way"]):
            if rows and i == 0:
                continue                                      # (the switch's spot, already there)
            if rows:
                length += math.hypot(p[0] - rows[-1][0], p[1] - rows[-1][1])
            use = door or (switch if i == len(leg["way"]) - 1 else None)
            st = lv.stand(*p, R)
            text = ""
            mx = my = 0
            if use:
                (ax, ay), (bx, by) = lv.seg(use)
                mx, my = (ax + bx) / 2, (ay + by) / 2
                kind = "door" if use is door else "SWITCH"
                text = (f"  USE {use['i']} ({kind}, special {use['special']}, tag {use['tag']}, its middle ({mx:.0f}, "
                        f"{my:.0f}){', door sector ' + str(use['bs']) if use is door else ''})")
            print(f"  {k:2d} ({p[0]:7.1f}, {p[1]:7.1f})  sector {lv.sector_at(*p):3d} floor {st[0] if st else '?'}{text}"
                  f"  {length:6.0f} walked")
            rows.append((p[0], p[1], 0 if not use else use["i"] if use is door else -use["i"], mx, my))
            k += 1
    print(f"\nthe length: {length:.0f}")
    for leg, switch in legs:
        for _, l in leg["doors"]:
            s = l["bs"]
            print(f"door: line {l['i']} special {l['special']}{' (LOCKED)' if l['special'] in LOCKED else ''}, door sector "
                  f"{s}, floor {lv.floor[s]}, opens to {lv.ceil[s]}")
        if switch:
            print(f"switch: line {switch['i']} special {switch['special']} tag {switch['tag']}")
        print("other lines with a special the way crosses:", [(l["i"], l["special"]) for _, l in leg["specials"]] or "none")
        # along the waypoints' legs, every 4
        samples = []
        for (a, _), (b, _) in zip(leg["way"], leg["way"][1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 4))
            samples += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
        hurt = sorted({lv.sector_at(*p) for p in samples if lv.sectors[lv.sector_at(*p)]["special"] in DAMAGE})
        print("damaging floors on the way:", hurt or "none")
        secs = []
        for p in samples:
            s = lv.sector_at(*p)
            if not secs or secs[-1] != s:
                secs.append(s)
        print("sectors in order:", " ".join(f"{s}({lv.floor[s]})" for s in secs))
        drops = []
        for a, b in zip(samples, samples[1:]):
            fa, fb = lv.stand(*a, R), lv.stand(*b, R)
            if fa and fb and fa[0] - fb[0] > STEP:
                drops.append(((round(b[0]), round(b[1])), fa[0], fb[0]))
        print("drops of more than 24 (no way back up there):", drops or "none")
    print("\nfor map26.zs (x, y, the line to USE there: + a door, - a switch, 0 none; that line's middle: id's own):")
    for x, y, u, mx, my in rows:
        print(f"\t{x:.0f}, {y:.0f}, {u}, {mx:.0f}, {my:.0f},")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("IWAD", "/iwad/doom2.wad")
    lv = Level(path)
    mid, front = goal_of(lv)
    goal = (mid[0] + front[0] * GOAL_OUT, mid[1] + front[1] * GOAL_OUT)
    print(f"the second doorway's mouth in line {COURT_LINE}: middle ({mid[0]:.0f}, {mid[1]:.0f}), the courtyard to "
          f"({front[0]:.0f}, {front[1]:.0f}); the goal {GOAL_OUT} in front: ({goal[0]:.0f}, {goal[1]:.0f}), sector "
          f"{lv.sector_at(*goal)}")
    print(f"the start ({START[0]}, {START[1]}): sector {lv.sector_at(*START)}")
    print("key-locked lines left in the piece:", [l["i"] for l in lv.lines if l["special"] in LOCKED] or "none",
          "(id's three are the exit building's, gone)")
    r = plan(lv, START, goal)
    if r:
        print("a way with plain doors alone")
        show(lv, [(r, None)], goal)
        return 0
    reached, cell = search(lv, START, None)
    print("NO WAY on foot with plain doors alone; sectors reached:", sorted({cell[c][0] for c in reached}))
    best = None
    for l in lv.lines:
        if l["special"] not in SWITCH_FX or not l["tag"]:
            continue
        p = switch_spot(lv, l)
        c = (round((p[0] - OFF) / GRID), round((p[1] - OFF) / GRID))
        if c not in reached or not lv.stand(*p, R):
            continue
        keep = (list(lv.floor), list(lv.ceil))
        what = press(lv, l)
        r2 = plan(lv, p, goal)
        lv.floor, lv.ceil = keep
        print(f"  switch {l['i']} (special {l['special']}, tag {l['tag']}: {what}): "
              f"{'the courtyard reached, ' + str(round(r2['length'])) + ' from it' if r2 else 'no way on'}")
        if r2 and (best is None or reached[c] + r2["length"] < best[0]):
            best = (reached[c] + r2["length"], l, p)
    if not best:
        print("NO WAY with one of id's keyless switches either")
        return 1
    _, l, p = best
    print(f"the way needs id's switch {l['i']} (special {l['special']}, S{'R' if l['special'] in (60, 45, 70, 63, 61, 114, 115) else '1'}, "
          f"tag {l['tag']}), pressed from ({p[0]:.0f}, {p[1]:.0f})")
    a = plan(lv, START, p)
    print("what it does:", press(lv, l))
    b = plan(lv, p, goal)
    show(lv, [(a, l), (b, None)], goal)
    return 0


if __name__ == "__main__":
    sys.exit(main())
