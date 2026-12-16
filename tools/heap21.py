"""MAP21's heap of crates in the goods bay (tools/map_longrun.py, section 5; PLAN.md, "MAP21: the heap is a pile").

Vadim, 2026-12-16, image1: "we turn on transporter in the past and boxes arranged soo accurately? Can we make it more
realistic, so they are here, but in more mess?" Until then the heap was three straight terraces of equal boxes over
the hatch. It is the same heap at the same place doing the same job (the belt: a cause; then.zs moves the sectors
tagged HEAP between their floors standing, setting 0, and running, setting 1), but a pile: crates of four kinds
(the belt's own goods crate, a bigger one, a long low one and a tall one) lying at angles to each other, with
uneven tops; a front course at the belt's end, one sunk between others, two broken open, a few rolled away round
the foot on the bay's floor. Every crate that shows a side to the bay's floor is a whole crate over it (its top
the floor and its height); between crates only narrow gaps in shadow, low and dark (no picture of crates on any
flat face: the session's look at the first version, 2026-12-16).

  CRATES       the crates: (kind, its centre, the angle of its first edge, its top running, broken open)
  lay(c, ...)  the sectors NOW (the copy c), in the region REGION: each face of the drawing (tools/arrange.py)
               takes, running, the top of the highest crate over it (or, between crates, a narrow gap GAP_DOWN
               under the lowest crate it touches, or the bay's floor outside the hatch), and standing what
               was there before: the hatch's three steps down (STAIR) inside the hatch, the bay's floor outside it
  hook(m)      the crates' pictures on the lines (udmf's line_hook): a crate's side is one picture laid from its
               corner (the kind's face), a lid one flat laid from its corner (lid_raw); then.zs's Flat shows both
               while the floor stands raised, and the steps' faces again when it is down
  check()      the model of the walk (asserted at every build): running, a body 48 wide climbs from the bay's floor to
               the gallery by steps of 24 at most and back; standing it does not; nowhere a body 32 wide gets in
               that it cannot get out of; at both states every place is within a step of some place 48 wide; one
               way up by steps of CLIMB (22) at most; looks(): whole crates over the floor, no gap wider than GAP_MAX
"""
import math

import arrange

LOW = -40                                  # the bay's floor
GALLERY = 56                               # the gallery's floor, east of x 2032
GALLERY_X2 = 2160                          # its east wall
HATCH = (1840, 1088, 2032, 1216)           # the hatch, the heap's place since it was built
REGION = (1840, 1088, 2032, 1376)          # what lay() lays: the hatch and the bay's floor north of it (the heap's foot),
                                           # to the bay's own lines (map_longrun: no new cut through the bay's walls)
STAIR = [(1840, -64), (1904, -88), (1968, -112)]      # standing: the hatch's steps down (x from, floor), to the cellar
GAP_DOWN = 24                              # a gap between crates: this far under the lowest crate it touches (shadow)
GAP_MAX = 20                               # ... and no square this wide fits in it (not a hole one could step into)
STEP = 24                                  # Doom's step
CLIMB = 22                                 # the way up: one by steps of this at most
COURSE = 32                                # a crate seen from the bay's floor ends on a whole crate there

# kinds: footprint (along the first edge, across it), height, lid flat, face pictures (first edge's, the other's)
KINDS = {
    "S": dict(size=(32, 32), h=32, lid="AJ21HL0", face=("AJ21HS0", "AJ21HS0")),       # the belt's goods crate
    "M": dict(size=(48, 48), h=40, lid="AJ21HL1", face=("AJ21HS1", "AJ21HS1")),
    "L": dict(size=(64, 48), h=24, lid="AJ21HL2", face=("AJ21HS2", "AJ21HS3")),       # long and low
    "E": dict(size=(48, 48), h=64, lid="AJ21HL3", face=("AJ21HS4", "AJ21HS4")),       # a tall one
}
BROKEN = {"M": "AJ21HB1", "L": "AJ21HB2"}  # a lid broken open: boards gone, the straw in it
GAP_LID, GAP_FACE = "AJ21HLG", "AJ21HSG"   # a narrow gap between crates: dark boards in shadow
FLOOR_SIDE = "AJDSTOR"                     # the hatch's steps' faces standing (as before: crates' sides)

# The crates: kind, centre, angle (degrees, of the first edge), top running, broken open. Where two overlap, the
# higher top is the one seen.
CRATES = [
    # the front course at the belt's end, on the hatch's west edge: goods crates and a long low one, each a whole
    # crate over the bay's floor, standing out unevenly; the first against the south wall
    ("S", (1864, 1108), 9, LOW + 32, False),
    ("L", (1869, 1161), 86, LOW + 24, False),
    ("S", (1861, 1205), -11, LOW + 32, False),
    # the second (0 to 4)
    ("L", (1918, 1119), 8, 2, True),
    ("M", (1911, 1176), 20, 4, False),
    ("M", (1892, 1220), -8, LOW + 40, False),    # over the hatch's north edge: on the floor there
    # the third (12 to 20)
    ("M", (1964, 1117), 5, 20, False),
    ("M", (1962, 1204), 11, LOW + 40, False),      # over the north edge, lower than its neighbours
    ("S", (1958, 1166), -34, 12, False),          # sunk between its neighbours
    # the top, along the gallery's edge (34 and 38: a step of 22 at most onto the gallery at 56)
    ("L", (2002, 1125), 95, 38, False),
    ("M", (1996, 1183), -11, 34, True),
    ("E", (2001, 1232), 11, LOW + 64, False),     # a tall one, over the north edge against the gallery's foot
    # round the foot on the bay's floor
    ("L", (1884, 1254), -6, LOW + 24, False),
    ("S", (1937, 1346), -39, LOW + 32, False),
]
# (the places and angles moved by a few units from a first drawing so that no corner and no crossing lies within
# 2 of a line it is not on (the crates' sides, the hatch's): no sector thinner than that; the goods crate rolled
# furthest lies clear of the others and of the gallery's foot, where it made a nook a body 32 wide could stand in
# and one 48 wide not)


def corners(kind, c, ang):
    """The crate's four corners (integers), counter-clockwise from the one its pictures are laid from: the first edge
    runs along `ang` from it, the second across."""
    w, d = KINDS[kind]["size"]
    f = math.radians(ang)
    u, v = (math.cos(f), math.sin(f)), (-math.sin(f), math.cos(f))
    o = (c[0] - u[0] * w / 2 - v[0] * d / 2, c[1] - u[1] * w / 2 - v[1] * d / 2)
    P = lambda a, b: (round(o[0] + a * u[0] + b * v[0]), round(o[1] + a * u[1] + b * v[1]))
    return [P(0, 0), P(w, 0), P(w, d), P(0, d)]


def lid_raw(corner, ang):
    """UDMF fields (then.zs's user_raised*) that lay a 64 flat with its texel (0, 0) at `corner` and its u along
    `ang`, v along ang - 90 (GZDoom's flats: tried in a test map, 2026-12-16): a lid drawn from the flat's top left
    corner lies on the crate. The crate's corners are counter-clockwise, so the lid is laid from its far corner,
    the second edge's end (u along the first edge, v back across)."""
    f = math.radians(ang)
    ox = -(math.cos(f) * corner[0] + math.sin(f) * corner[1])
    oy = -(math.sin(f) * corner[0] - math.cos(f) * corner[1])
    return dict(user_raisedrot=float(round((-ang) % 360, 4)), user_raisedx=float(round(ox % 64, 4)),
                user_raisedy=float(round(oy % 64, 4)))


class Heap:
    def __init__(self):
        self.crates = []
        for kind, c, ang, top, broken in CRATES:
            self.crates.append(dict(kind=kind, ang=ang, top=top, broken=broken, poly=corners(kind, c, ang)))
        x1, y1, x2, y2 = REGION
        segs = [((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))]
        segs += [((x, HATCH[1]), (x, HATCH[3])) for x, _ in STAIR[1:]]      # the steps' edges standing
        segs += [((x1, HATCH[3]), (x2, HATCH[3]))]                          # the hatch's north edge
        for k in self.crates:
            p = k["poly"]
            for a in p:
                assert x1 + 2 <= a[0] <= x2 - 2 and y1 + 2 <= a[1] <= y2 - 2, f"a crate's corner {a} out of the region"
            segs += list(zip(p, p[1:] + p[:1]))
        self.faces = []
        for poly in arrange.faces(segs):
            votes = {}
            for q in arrange.probe(poly):
                over = [i for i, k in enumerate(self.crates) if arrange.inside(q, k["poly"])]
                top = max(over, key=lambda i: (self.crates[i]["top"], i)) if over else -1
                votes[top] = votes.get(top, 0) + 1
            owner = max(votes, key=votes.get)
            cx = sum(p[0] for p in poly) / len(poly)
            q = arrange.probe(poly)[0]
            in_hatch = q[1] < HATCH[3]
            stand = next(f for x, f in reversed(STAIR) if q[0] >= x) if in_hatch else LOW
            self.faces.append(dict(poly=poly, owner=owner, hatch=in_hatch, stand=stand))
        # running: a crate's top; between crates in the hatch a narrow gap in shadow, GAP_DOWN under the lowest
        # crate it touches (Vadim's session, 2026-12-16: no picture of crates on a flat face); outside the hatch the
        # bay's floor
        for f in self.faces:
            if f["owner"] >= 0:
                f["run"] = self.crates[f["owner"]]["top"]
        edges = {}
        for i, f in enumerate(self.faces):
            p = f["poly"]
            for a, b in zip(p, p[1:] + p[:1]):
                edges.setdefault(frozenset((a, b)), []).append(i)
        self.near = {i: set() for i in range(len(self.faces))}
        for fs in edges.values():
            for i in fs:
                self.near[i].update(j for j in fs if j != i)
        for i, f in enumerate(self.faces):
            if f["owner"] >= 0:
                continue
            if not f["hatch"]:
                f["run"] = LOW
                continue
            tops = [self.faces[j]["run"] for j in self.near[i] if self.faces[j]["owner"] >= 0]
            f["run"] = max(LOW, min(tops, default=LOW) - GAP_DOWN)

    # --- the sectors -----------------------------------------------------------------------------------------
    def lay(self, c, tag, **base):
        """The faces as sectors in copy c (NOW), the moving ones tagged `tag` (the cause's), on the room's look `base`
        (its ftex is the floor standing). Then hook(c.m) gives the crates' sides."""
        self.sector_of = {}
        for i, f in enumerate(self.faces):
            props = dict(base, floor=f["stand"], side=FLOOR_SIDE if f["hatch"] else base.get("side", base.get("wall")))
            if f["run"] != f["stand"]:
                k = self.crates[f["owner"]] if f["owner"] >= 0 else None
                if k:
                    lid = BROKEN[k["kind"]] if k["broken"] else KINDS[k["kind"]]["lid"]
                    lay = lid_raw(k["poly"][3], k["ang"])
                else:
                    lid, lay = GAP_LID, dict(user_raisedrot=0.0, user_raisedx=0.0, user_raisedy=0.0)
                props.update(id=tag, raw=dict(base.get("raw", {}), user_floors=1, user_f0=f["stand"],
                                              user_f1=f["run"], user_raised=lid, user_raisedlay=1, **lay))
            self.sector_of[c.sector(f["poly"], **props)] = i
        return self

    def run_of(self, m, si):
        return self.faces[self.sector_of[si]]["run"] if si in self.sector_of else m.sectors[si]["floor"]

    def hook(self, m):
        """udmf's line_hook for the heap's lines (chained before the one m has): each side that faces a step up to
        a crate while the belt has run shows that crate's side, laid from the crate's corner as seen from the side
        (user_raisedbottom, user_raisedbx: then.zs, Flat), and what it showed before when the heap is down
        (user_standbottom, user_standbx)."""
        before = m.line_hook

        def hook(ld, sides, a, b, si, other, given):
            if before:
                before(ld, sides, a, b, si, other, given)
            if other is None or (si not in self.sector_of and other not in self.sector_of):
                return
            for key, mine, theirs, start, end in (("sidefront", si, other, a, b), ("sideback", other, si, b, a)):
                sd = sides[ld[key]]
                if self.run_of(m, theirs) <= self.run_of(m, mine):
                    continue
                if theirs not in self.sector_of:
                    continue                                    # (the gallery's own side, as ever)
                fo = self.faces[self.sector_of[theirs]]
                if fo["owner"] < 0:
                    tex, u = GAP_FACE, 0.0
                else:
                    tex, u = self.face(fo["owner"], start, end)
                stand_tex, stand_u = sd.get("texturebottom", "-"), float(sd.get("offsetx_bottom", 0.0))
                if (tex, u) == (stand_tex, stand_u):
                    continue
                sd.update(user_raisedbottom=tex, user_raisedbx=u, user_standbottom=stand_tex, user_standbx=stand_u)
        m.line_hook = hook

    def face(self, n, start, end):
        """Crate n's side on the line start-end (seen from the side that runs start to end, start on its left): the
        picture and its offset, from the crate's corner on the left as seen."""
        k = self.crates[n]
        p, kind = k["poly"], KINDS[k["kind"]]
        best = None
        for e in range(4):
            e1, e2 = p[e], p[(e + 1) % 4]
            ln = math.dist(e1, e2)
            dev = max(abs((e2[0] - e1[0]) * (q[1] - e1[1]) - (e2[1] - e1[1]) * (q[0] - e1[0])) / ln for q in (start, end))
            if best is None or dev < best[0]:
                best = (dev, e, e1, e2)
        dev, e, e1, e2 = best
        assert dev < 0.5, f"crate {n}'s side off its edge by {dev}"
        d = (e2[0] - e1[0], e2[1] - e1[1])
        o = e1 if (end[0] - start[0]) * d[0] + (end[1] - start[1]) * d[1] > 0 else e2
        return kind["face"][e % 2], round(math.dist(o, start), 3)

    # --- the model ---------------------------------------------------------------------------------------------
    def floors(self, running, grid=4):
        """The floor over the region and a margin of the bay round it, on a grid: {(x, y): floor} of cells' middles."""
        x1, y1, x2, y2 = REGION
        out = {}
        for gy in range(y1 - 64, y2 + 64, grid):
            for gx in range(x1 - 64, x2 + 128, grid):
                p = (gx + grid / 2, gy + grid / 2)
                if gx >= x2:
                    out[gx, gy] = GALLERY if gy < 1440 and gx < GALLERY_X2 else None
                elif gy < y1:
                    out[gx, gy] = None                                            # the south wall (and the cellar)
                elif x1 <= gx < x2 and y1 <= gy < y2:
                    f = next(f for f in self.faces if arrange.inside(p, f["poly"]))
                    out[gx, gy] = f["run"] if running else f["stand"]
                elif gx < x1 and 1120 <= gy < 1216:
                    out[gx, gy] = LOW if 1136 <= gy < 1200 else LOW + 16           # the belt: its bed and curbs
                else:
                    out[gx, gy] = LOW
        return out

    def walk(self, running, r, grid=4, step=STEP):
        """Where a body of half-width r stands (the highest floor under it) and which of those it reaches from the
        bay's floor west of the heap by steps of `step` at most (drops any)."""
        fl = self.floors(running, grid)
        k = r // grid
        stand = {}
        for (gx, gy) in fl:
            vals = [fl.get((gx + dx * grid, gy + dy * grid), None) for dx in range(-k, k) for dy in range(-k, k)]
            if any(v is None for v in vals):
                continue
            stand[gx, gy] = max(vals)
        start = (REGION[0] - 40 - (REGION[0] - 40) % grid, REGION[3] + 24 - (REGION[3] + 24) % grid)
        seen, todo = {start}, [start]
        while todo:
            p = todo.pop()
            for d in ((grid, 0), (-grid, 0), (0, grid), (0, -grid)):
                q = (p[0] + d[0], p[1] + d[1])
                if q in stand and q not in seen and stand[q] - stand[p] <= step:
                    seen.add(q)
                    todo.append(q)
        return stand, seen

    def check(self):
        """The model's verdict: a list of what fails (empty: all holds)."""
        bad = []
        for running in (True, False):
            st48, got48 = self.walk(running, 24)
            st32, got32 = self.walk(running, 16)
            up48 = any(st48[p] == GALLERY and p[0] < REGION[2] + 24 for p in got48)
            up32 = any(st32[p] == GALLERY for p in got32)
            if running and not up48:
                bad.append("running: no way 48 wide up to the gallery")
            if running:
                _, got22 = self.walk(True, 24, step=CLIMB)
                if not any(st48[p] == GALLERY for p in got22):
                    bad.append(f"running: no way 48 wide up by steps of {CLIMB} at most")
            if not running and up32:
                bad.append("standing: a way up to the gallery")
            # back down: from every place the narrow body gets to in the region, the bay's floor again (reversed walk)
            back = {p for p in st32 if st32[p] == LOW and not (REGION[0] <= p[0] < REGION[2] and REGION[1] <= p[1] < REGION[3])}
            todo = list(back)
            while todo:
                p = todo.pop()
                for d in ((4, 0), (-4, 0), (0, 4), (0, -4)):
                    q = (p[0] + d[0], p[1] + d[1])
                    if q in st32 and q not in back and st32[p] - st32[q] <= STEP:
                        back.add(q)
                        todo.append(q)
            stuck = [p for p in got32 if p not in back and st32[p] != GALLERY and p[0] < REGION[2]]
            if stuck and running:
                bad.append(f"running: stuck at {len(stuck)} places, e.g. {stuck[:3]} at {st32[stuck[0]]}")
            # slots: a narrow body's place with no wide one within 8 at a step of it
            slots = [p for p in got32 if REGION[0] <= p[0] < REGION[2] and REGION[1] <= p[1] < REGION[3] and not any(
                (p[0] + dx, p[1] + dy) in st48 and abs(st48[p[0] + dx, p[1] + dy] - st32[p]) <= STEP
                for dx in range(-8, 9, 4) for dy in range(-8, 9, 4))]
            if slots:
                bad.append(f"{'running' if running else 'standing'}: {len(slots)} slot places, e.g. {slots[:4]}")
        bad += self.looks()
        return bad

    def looks(self):
        """What the pile must look like: every crate that shows a side to the bay's floor (outside the hatch, or at
        the belt's end) ends on a whole crate there (its top over the floor its height and whole courses); no gap
        between crates in the hatch is wider than GAP_MAX (a grid of 2: no square GAP_MAX wide in it)."""
        bad = []
        x1, y1, x2, y2 = HATCH
        for n, k in enumerate(self.crates):
            out = any(q[1] > y2 + 1 or q[0] < x1 + 8 for q in k["poly"])
            h = KINDS[k["kind"]]["h"]
            if out and (k["top"] - LOW < h or (k["top"] - LOW - h) % COURSE):
                bad.append(f"crate {n} ({k['kind']}) seen from the floor: top {k['top']} is no whole crate over {LOW}")
        free = set()
        for gy in range(y1, y2, 2):
            for gx in range(x1, x2, 2):
                p = (gx + 1, gy + 1)
                if not any(arrange.inside(p, k["poly"]) for k in self.crates):
                    free.add((gx, gy))
        w = GAP_MAX // 2
        holes = [(gx, gy) for (gx, gy) in free
                 if all((gx + 2 * a, gy + 2 * b) in free for a in range(w) for b in range(w))]
        if holes:
            bad.append(f"{len(holes)} gaps wider than {GAP_MAX}, e.g. {sorted(holes)[:4]}")
        return bad

    def picture(self, running, scale=2):
        """A plan of the floors (gfx Img), lighter higher; crates outlined."""
        from gfx import Img
        x1, y1, x2, y2 = REGION
        fl = self.floors(running, 2)
        im = Img((x2 - x1 + 128) // 2 * scale, (y2 - y1 + 128) // 2 * scale, (0, 0, 0))
        for (gx, gy), v in fl.items():
            if v is None:
                continue
            g = max(0, min(255, int((v + 120) * 1.4)))
            X, Y = (gx - x1 + 64) // 2 * scale, (y2 + 64 - gy) // 2 * scale - scale
            im.rect(X, Y, X + scale, Y + scale, (g, g, int(g * 0.8)))
        return im


if __name__ == "__main__":
    import sys
    h = Heap()
    print(len(h.faces), "faces;", sum(1 for f in h.faces if f["owner"] < 0), "between crates")
    for f in h.faces:
        sh = min(math.dist(a, b) for a, b in zip(f["poly"], f["poly"][1:] + f["poly"][:1]))
        if arrange.area(f["poly"]) < 24 or sh < 2:
            print("small face: area %.1f, shortest edge %.2f, at %s" % (arrange.area(f["poly"]), sh, f["poly"][0]))
    for line in h.check() or ["the model holds"]:
        print(line)
    if len(sys.argv) > 1:
        open(sys.argv[1], "wb").write(h.picture(True).png())
        if len(sys.argv) > 2:
            open(sys.argv[2], "wb").write(h.picture(False).png())


# --- the walks the tests take (map21.zs, LongRunTest: modes 1 and 9) ------------------------------------------------
# Up the heap while the belt has run, by two lines: from the bay's floor west of it (over the belt's end) and from
# the bay's floor north of it; and the walk all round its foot on the bay's floor. Each leg is straight; walk_ok()
# proves each leg on the model (a body 48 wide, steps of 24 at most, every place of the leg one it stands on).
CLIMB_WEST = [(1800, 1260), (1820, 1200), (1860, 1150), (1900, 1140), (1944, 1140), (2000, 1140), (2096, 1140)]
CLIMB_NORTH = [(1856, 1340), (1880, 1290), (1880, 1240), (1912, 1200), (1950, 1192), (2000, 1196), (2096, 1196)]
ROUND_FOOT = [(1800, 1150), (1800, 1260), (1830, 1304), (1900, 1304), (1990, 1300)]


def walk_ok(heap, legs, running=True, r=24, up_only=False):
    """Whether a body of half-width r walks the legs (points) in order on the model, both ways if not up_only;
    returns (ok, the floors met at the points, what fails)."""
    stand, _ = heap.walk(running, r)
    def at(p):
        return (int(p[0]) - int(p[0]) % 4, int(p[1]) - int(p[1]) % 4)
    floors, bad = [], []
    for a, b in zip(legs, legs[1:]):
        n = max(1, int(math.dist(a, b) / 2))
        prev = None
        for k in range(n + 1):
            p = at((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
            if p not in stand:
                bad.append(f"{p}: no room for the body")
                break
            if prev is not None and abs(stand[p] - stand[prev]) > STEP and (not up_only or stand[p] > stand[prev]):
                bad.append(f"{prev}->{p}: a step of {stand[p] - stand[prev]}")
            prev = p
    floors = [stand.get(at(p)) for p in legs]
    return not bad, floors, bad
