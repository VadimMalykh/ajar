"""The room on its side for a place whose walls slant (the side lab, step 2: Entryway's first hall, map SIDEE,
tools/map_sidee.py; PLAN.md, "The side lab, step 2"). tools/onside.py turns a place of axis-aligned boxes; this turns
any Doom place (its sectors any polygons), about the x axis only (onside.Turn, axis "x", any k):

    info = onside_slope.turned(recs, turn, control=(x, y), tags=3000)

`recs` (verts, lines, sides, sectors) are UDMF records as tools/classic.py's records() gives them (every sector in
them is turned). The copy comes back as records in info["records"] (an island: classic.py puts it in as a piece).
turned(more=[(recs2, turn2)]) builds further parts into the same copy (a quarter turn about x either way, made like
`turn`); halfturned() turns a place half about x (sectors stay sectors, upside down); lying_frame() makes with them
the copies of a room with a lying frame in its floor (SIDEE: T with the standing frame's recess, U as the move has it
behind it, the pit), cut_hole() the hole in a classic Piece, anchors() the floor portal's lines. A level's generator
calls them as tools/map_sidee.py does (PLAN.md, "The side lab: the lying frame in Entryway's hall").

How. U's lines that are not along y cut the copy's x into strips (at every vertex's x); in a strip each line is
y = m x + b and they never cross, so the place between two of them is one sector (a trapezoid). The heights of the
sectors cut z into bands. A strip and a band is a cell of the copy: in T a rectangle in (x, y), and in z the open
places of U in that band (the trapezoids whose sector is open from the band's bottom to its top, neighbours joined)
are intervals bounded by U's lines: turned, planes z = a x + c, sloped along x where U's line slants. So a cell is a
sector with sloped floor and ceiling (UDMF plane equations), each gap between two intervals a solid 3D floor whose
control sector has the gap's two planes (GZDoom slopes a 3D floor with its control sector), and a place inside an
interval where the light changes (a slanting step of Entryway's stair) a non-solid, invisible 3D floor of that
plane (onside's light layers, sloped).

Pictures as onside's: every face baked, texel by texel, from what U shows there (LookL: Doom's rules for any
line), but from the IWAD's own textures and flats (IwadPics) into textures/AJSE0000 on (classic package only: they
are id's pictures). A sloped plane's picture is laid as GZDoom lays a flat on a slope: by x and y alone (projected
from above), so its texel at (x, y) is baked from the point of the plane above (x, y); a steep plane's gets as many
texels a unit of x as the slope is long there (fine(): 1 for a level plane, 5 for Entryway's slanting west and east
walls, FINE at most), its flat's xscale that much larger, or each texel would be drawn out along the slope (SIDEE until
2026-12-22: "smeared"). A wall's picture is laid
from its front sector's ceiling's texture height (the sector's heightceiling field, which GZDoom keeps for that
beside the plane equation): each cell gets the highest point of its ceiling there.
"""
import contextlib
import math
import struct

import onside

PREFIX = ["AJSE"]
JOBS = []
_count = {}
EPS = 1e-6
FINE = 8                        # a sloped plane's picture: at most this many texels a unit along the slope


def _name():
    k = _count[PREFIX[0]] = _count.get(PREFIX[0], -1) + 1
    return "%s%04d" % (PREFIX[0], k)


@contextlib.contextmanager
def names(prefix):
    """The pictures of the copies made inside this block are named <prefix>0000 on, counted on their own (as
    onside.names): MAP26's hall (AJSF) is made before SIDEE, whose AJSE numbers stay as they were."""
    was = PREFIX[0]
    PREFIX[0] = prefix
    try:
        yield
    finally:
        PREFIX[0] = was


def fine(pl):
    """The texels a unit of x of plane pl's picture: the length of its slope over a unit of x, rounded up."""
    return min(FINE, int(math.ceil(math.hypot(1.0, pl.a) - 1e-6)))


class Plane:
    """z = a x + c in T-space: the face of U's line `line`, `up` 1 facing up in T (a floor), -1 down; `un` the U
    normal of that face (into the open side); `part` the part of the copy it is of (turned(more=))."""
    __slots__ = ("a", "c", "line", "up", "un", "part")

    def __init__(self, a, c, line, up, un, part=0):
        self.a, self.c, self.line, self.up, self.un, self.part = a, c, line, up, un, part

    def at(self, x):
        return self.a * x + self.c

    def key(self):
        return (round(self.a, 9), round(self.c, 4), self.up, self.part)


class LookL(onside.Look):
    """onside.Look for any lines: the sector at a point by a ray, a wall by the line under the point."""

    def __init__(self, recs):
        self.verts, self.lines, self.sides, self.secs = recs
        self.L = []
        for i, ld in enumerate(self.lines):
            a, b = self.verts[ld["v1"]], self.verts[ld["v2"]]
            self.L.append((float(a[0]), float(a[1]), float(b[0]), float(b[1]), i))
        self.sizes = None

    def sector_at(self, x, y):
        best, sec = None, None
        for ax, ay, bx, by, i in self.L:
            if (ay > y) == (by > y):
                continue
            xi = ax + (y - ay) / (by - ay) * (bx - ax)
            if xi < x or (best is not None and xi >= best):
                continue
            ld = self.lines[i]
            # the point is west of the hit: the side whose normal points west
            rx = by - ay                       # the right (front) normal's x: (dy, -dx)
            k = "sidefront" if rx < 0 else "sideback"
            best = xi
            sec = self.sides[ld[k]]["sector"] if k in ld else None
        return sec

    def surface(self, p, n):
        return self._surface(p, n)

    def _surface(self, p, n):
        x, y, z = p
        if abs(n[0]) < 1e-9 and abs(n[1]) < 1e-9:
            s = self.sector_at(x, y)
            if s is None:
                return None
            sec = self.secs[s]
            part = "floor" if n[2] > 0 else "ceiling"
            if abs(sec["height" + part] - z) > 0.01:
                return None
            return ("flat", sec["texture" + part], sec.get("xpanning" + part, 0.0), sec.get("ypanning" + part, 0.0))
        for ax, ay, bx, by, i in self.L:
            dx, dy = bx - ax, by - ay
            L2 = dx * dx + dy * dy
            t = ((x - ax) * dx + (y - ay) * dy) / L2
            if t < -1e-6 or t > 1 + 1e-6:
                continue
            ln = math.sqrt(L2)
            dist = ((x - ax) * dy - (y - ay) * dx) / ln          # > 0: on the right (front)
            if abs(dist) > 0.05:
                continue
            rn = (dy / ln, -dx / ln)                              # the front's normal
            d = rn[0] * n[0] + rn[1] * n[1]
            if abs(d) < 0.999:
                continue
            k = "sidefront" if d > 0 else "sideback"
            ld = self.lines[i]
            if k not in ld:
                continue
            s = self.sides[ld[k]]["sector"]
            sec = self.secs[s]
            if not sec["heightfloor"] < z < sec["heightceiling"]:
                continue
            return self._wall(ld, k, s, z)
        return None


class LookYaw(LookL):
    """LookL for records turned by yaw90(): the pictures are looked up in the place as it lies in the level (its flats
    are laid by the map's own x and y), the points and normals asked for turned back into it."""

    def __init__(self, recs):
        verts, lines, sides, secs = recs
        super().__init__(([(y, -x) for x, y in verts], lines, sides, secs))

    def sample(self, p, n):
        return super().sample((p[1], -p[0], p[2]), (n[1], -n[0], n[2]))


def yaw90(recs):
    """Records turned a quarter about the vertical, (x, y) -> (-y, x): the place's east wall becomes the north one."""
    verts, lines, sides, secs = recs
    return [(-y, x) for x, y in verts], lines, sides, secs


# --- the IWAD's pictures -------------------------------------------------------------------------------------------
def _trim():
    import gfx
    return gfx.trim_img()


# Ajar's own pictures a copy may show (the lying frame's jambs and floor, SIDEE): made as the build makes them
AJAR_PICS = {"AJTRIM": _trim, "AJTRIMF": _trim}


class IwadPics:
    """Textures (patches composed) and flats of a Doom IWAD by name: get(name) -> (w, h, [(r, g, b, a)])."""

    def __init__(self, data):
        self.d = data
        n, at = struct.unpack_from("<ii", data, 4)
        self.dir = []
        for i in range(n):
            p, s, nm = struct.unpack_from("<ii8s", data, at + 16 * i)
            self.dir.append((nm.rstrip(b"\0").decode("latin1").upper(), p, s))
        self.lump = {}
        for nm, p, s in self.dir:
            self.lump.setdefault(nm, (p, s))
        p, _ = self.lump["PLAYPAL"]
        self.pal = [tuple(data[p + 3 * i:p + 3 * i + 3]) + (255,) for i in range(256)]
        p, _ = self.lump["PNAMES"]
        n = struct.unpack_from("<i", data, p)[0]
        self.pnames = [data[p + 4 + 8 * i:p + 12 + 8 * i].rstrip(b"\0").decode("latin1").upper() for i in range(n)]
        self.tex = {}
        for tl in ("TEXTURE1", "TEXTURE2"):
            if tl not in self.lump:
                continue
            p, _ = self.lump[tl]
            n = struct.unpack_from("<i", data, p)[0]
            for o in struct.unpack_from(f"<{n}i", data, p + 4):
                q = p + o
                nm = data[q:q + 8].rstrip(b"\0").decode("latin1").upper()
                w, h = struct.unpack_from("<hh", data, q + 12)
                pc = struct.unpack_from("<h", data, q + 20)[0]
                self.tex.setdefault(nm, (w, h, [struct.unpack_from("<hhh", data, q + 22 + 10 * j) for j in range(pc)]))
        self.flats = {}
        mode = False
        for nm, p, s in self.dir:
            if nm in ("F_START", "FF_START"):
                mode = True
            elif nm in ("F_END", "FF_END"):
                mode = False
            elif mode and s == 4096:
                self.flats.setdefault(nm, p)
        self.memo = {}

    def _patch(self, px, w, h, nm, ox, oy):
        p, _ = self.lump[nm]
        pw, ph = struct.unpack_from("<hh", self.d, p)
        cols = struct.unpack_from(f"<{pw}I", self.d, p + 8)
        for cx, c in enumerate(cols):
            x = ox + cx
            if not 0 <= x < w:
                continue
            q = p + c
            top = -1
            while self.d[q] != 255:
                t, ln = self.d[q], self.d[q + 1]
                top = t if t > top else top + t          # tall patches (DeePsea): a top not above the last adds to it
                for i in range(ln):
                    y = oy + top + i
                    if 0 <= y < h:
                        px[y * w + x] = self.pal[self.d[q + 3 + i]]
                q += ln + 4

    def get(self, name):
        name = name.upper()
        if name in self.memo:
            return self.memo[name]
        if name in self.tex:
            w, h, patches = self.tex[name]
            px = [(0, 0, 0, 255)] * (w * h)
            for ox, oy, pi in patches:
                self._patch(px, w, h, self.pnames[pi], ox, oy)
        elif name in self.flats:
            p = self.flats[name]
            w = h = 64
            px = [self.pal[b] for b in self.d[p:p + 4096]]
        elif name in AJAR_PICS:
            img = AJAR_PICS[name]()
            w, h, px = img.w, img.h, [tuple(c) for c in img.px]
        else:
            raise SystemExit(f"onside_slope: no texture or flat {name} in the IWAD")
        self.memo[name] = (w, h, px)
        return self.memo[name]


# --- the copy ------------------------------------------------------------------------------------------------------
def _about_x(turn):
    """(sz, sy) of a quarter turn about x: T-space y = sz U z + t1, z = sy U y + t2 (T's own: 1, -1; P's: -1, 1)."""
    R = turn.R
    assert tuple(R[0]) == (1, 0, 0) and R[1][0] == R[1][1] == R[2][0] == R[2][2] == 0, \
        f"onside_slope turns about the x axis only: {R}"
    sz, sy = R[1][2], R[2][1]
    assert sz == -sy and abs(sz) == 1, R
    return sz, sy


def turned(recs, turn, *, control, tags, name="T", more=(), looks=LookL):
    """`more`: further (recs, turn) parts built into the same copy (as onside.turned's), each turn a quarter about x
    either way made by onside.Turn.general(like=turn) (the same T-space and stretch); no cell may hold space of two
    parts (asserted); each face is baked from its own part. SIDEE's lying frame: T, and behind the frame in T's wall
    U as the move through it has it (P, T's own turn undone). `looks`: the class that looks the pictures up."""
    parts = []
    for pi, (rc, tn) in enumerate([(recs, turn)] + list(more)):
        assert tn.c == turn.c and tn.f == turn.f, f"onside_slope {name}: a part not made like the copy's turn"
        sz, sy = _about_x(tn)
        verts, lines, sides, secs = rc
        zs = sorted({float(s["heightfloor"]) for s in secs} | {float(s["heightceiling"]) for s in secs})
        parts.append(dict(recs=rc, turn=tn, look=looks(rc), sz=sz, sy=sy, zs=zs, t=tn.t,
                          xs={float(v[0]) + tn.t[0] for v in verts}))
    look, dx = parts[0]["look"], turn.t[0]

    def ends(verts, ld):
        a, b = verts[ld["v1"]], verts[ld["v2"]]
        return float(a[0]), float(a[1]), float(b[0]), float(b[1])

    xs = sorted(set().union(*(P["xs"] for P in parts)))
    ys = sorted({P["sz"] * z + P["t"][1] for P in parts for z in P["zs"]})      # T-space y: a part's U z
    cells = {}
    for i in range(len(xs) - 1):
        Xa, Xb = xs[i], xs[i + 1]
        for pi, P in enumerate(parts):
            verts, lines, sides, secs = P["recs"]
            t0, t1, t2, sz, sy = P["t"][0], P["t"][1], P["t"][2], P["sz"], P["sy"]
            xa, xb = Xa - t0, Xb - t0
            xm = (xa + xb) / 2
            cross = []
            for li, ld in enumerate(lines):
                ax, ay, bx, by = ends(verts, ld)
                if ax == bx or min(ax, bx) > xa + EPS or max(ax, bx) < xb - EPS:
                    continue
                m = (by - ay) / (bx - ax)
                b0 = ay - m * ax
                rn_y = -(bx - ax)                          # the front's normal (dy, -dx): its y
                above = ld.get("sidefront") if rn_y > 0 else ld.get("sideback")
                below = ld.get("sideback") if rn_y > 0 else ld.get("sidefront")
                cross.append((m * xm + b0, m, b0, li, None if above is None else sides[above]["sector"],
                              None if below is None else sides[below]["sector"]))
            cross.sort()
            regions = []                                   # (sector, lower line, upper line)
            for lo, hi in zip(cross, cross[1:]):
                s = lo[4]
                if s != hi[5]:
                    raise SystemExit(f"onside_slope {name}: between lines {lo[3]} and {hi[3]} at x {xm}: sector {s} "
                                     f"by one, {hi[5]} by the other")
                regions.append((s, lo, hi))

            def plane(ln, up):
                _, m, b0, li, _, _ = ln
                # U y = m x + b0  ->  T z = sy y + t2, T x = x + t0 (T's own turn: z = y0 + dz - y)
                nrm = math.hypot(m, 1)
                un = (up * sy * -m / nrm, up * sy / nrm)
                return Plane(sy * m, sy * (b0 - m * t0) + t2, li, up, un, pi)
            for j in range(len(ys) - 1):
                Y1, Y2 = ys[j], ys[j + 1]
                z1, z2 = (Y1 - t1, Y2 - t1) if sz == 1 else (t1 - Y2, t1 - Y1)
                if z1 < P["zs"][0] - EPS or z2 > P["zs"][-1] + EPS:
                    continue
                ivs, cur = [], None
                for s, lo, hi in regions:
                    op = s is not None and secs[s]["heightfloor"] <= z1 + EPS and secs[s]["heightceiling"] >= z2 - EPS
                    if op:
                        if cur is None:
                            cur = [lo, hi, [(lo, hi, secs[s]["lightlevel"])]]
                        else:
                            cur[1] = hi
                            cur[2].append((lo, hi, secs[s]["lightlevel"]))
                    elif cur is not None:
                        ivs.append(cur)
                        cur = None
                if cur is not None:
                    ivs.append(cur)
                if not ivs:
                    continue
                if (i, j) in cells:
                    raise SystemExit(f"onside_slope {name}: the cell {(Xa, Y1, Xb, Y2)} holds space of two parts")
                tiv, tseg = [], []
                if sy == -1:                               # T z ascending = U y descending
                    for lo, hi, regs in reversed(ivs):
                        tiv.append((plane(hi, 1), plane(lo, -1)))
                        for rlo, rhi, light in reversed(regs):
                            tseg.append((plane(rhi, 1), plane(rlo, -1), light))
                else:                                      # T z ascending = U y ascending
                    for lo, hi, regs in ivs:
                        tiv.append((plane(lo, 1), plane(hi, -1)))
                        for rlo, rhi, light in regs:
                            tseg.append((plane(rlo, 1), plane(rhi, -1), light))
                segs = []                                  # touching spans of one light joined
                for sg in tseg:
                    if segs and segs[-1][2] == sg[2] and segs[-1][1].key()[:2] == sg[0].key()[:2]:
                        segs[-1] = (segs[-1][0], sg[1], sg[2])
                    else:
                        segs.append(sg)
                cells[(i, j)] = dict(rect=(Xa, Y1, Xb, Y2), ivs=tiv, segs=segs, light=segs[-1][2],
                                     mixed=len({sg[2] for sg in segs}) > 1, part=pi)
    # --- the planes' pictures ----------------------------------------------------------------------------------------
    planes = {}

    def group(pl, rect):
        g = planes.setdefault(pl.key(), dict(rects=[], plane=pl))
        g["rects"].append(rect)
        return pl.key()

    for c in cells.values():
        ivs = c["ivs"]
        c["floor"] = group(ivs[0][0], c["rect"])
        c["ceil"] = group(ivs[-1][1], c["rect"])
        c["gaps"] = []
        for n, ((alo, ahi), (blo, bhi)) in enumerate(zip(ivs, ivs[1:])):
            c["gaps"].append(dict(lo=ahi, hi=blo, top=group(blo, c["rect"]), bottom=group(ahi, c["rect"])))
        for k, g in enumerate(c["gaps"]):
            g["slot"] = 16 if k == len(c["gaps"]) - 1 else 32
    for key, g in planes.items():
        bx1 = min(r[0] for r in g["rects"]); by1 = min(r[1] for r in g["rects"])
        bx2 = max(r[2] for r in g["rects"]); by2 = max(r[3] for r in g["rects"])
        w, h = int(round(bx2 - bx1)), int(round(by2 - by1))
        g["name"] = _name()
        g["pan"] = ((-bx1) % w, by2 % h)
        g["fine"] = fine(g["plane"])
        P = parts[g["plane"].part]
        JOBS.append((g["name"], "flat", dict(look=P["look"], turn=P["turn"], box=(bx1, by1, bx2, by2),
                                              plane=g["plane"], rects=g["rects"], fine=g["fine"])))

    def lay(d, part, g):
        """Sector fields: plane group g's picture laid on `part` (its texels along the slope: fine())."""
        turn.flat_scale(d, part, g["pan"])
        if g["fine"] != 1:
            d["xscale" + part] = d.get("xscale" + part, 1.0) * g["fine"]
    AX, AY, AZ = (lambda v: turn.A(0, v)), (lambda v: turn.A(1, v)), (lambda v: turn.A(2, v))

    def eq(pl):
        """The plane in T': z' = a' x' + c'."""
        x1, x2 = 0.0, 1000.0
        z1, z2 = AZ(pl.at(x1)), AZ(pl.at(x2))
        a = (z2 - z1) / (AX(x2) - AX(x1))
        return a, z1 - a * AX(x1)

    def put_plane(d, part, pl, texz):
        """Sector fields: `part` (floor, ceiling) on plane pl, its texture height texz (T-space)."""
        d["height" + part] = round(AZ(texz), 4)
        if abs(pl.a) < 1e-12:
            d["height" + part] = round(AZ(pl.c), 4)
            return
        a, c = eq(pl)
        u = math.hypot(a, 1.0)            # given as a unit normal: GZDoom makes (a, b, c) one long but leaves d as it is
        if part == "floor":
            d.update(floorplane_a=-a / u, floorplane_b=0.0, floorplane_c=1.0 / u, floorplane_d=-c / u)
        else:
            d.update(ceilingplane_a=a / u, ceilingplane_b=0.0, ceilingplane_c=-1.0 / u, ceilingplane_d=c / u)

    def texz(pl, x1, x2):
        return max(pl.at(x1), pl.at(x2))

    info = dict(name=name, cells=len(cells), planes=len(planes))
    # --- the 3D floors ---------------------------------------------------------------------------------------------
    controls, tag = {}, [tags]
    for c in cells.values():
        c["tags"] = []
        for g in c["gaps"]:
            if c["mixed"]:
                below = [sg for sg in c["segs"] if sg[1].key() == g["lo"].key()]
                lit = below[0][2] if below else c["light"]
            else:
                lit = c["light"]
            key = ("slab", g["lo"].key(), g["hi"].key(), g["slot"], lit, c["mixed"])
            if key not in controls:
                controls[key] = (tag[0], g)
                tag[0] += 1
            c["tags"].append(controls[key][0])
        for a, b in zip(c["segs"], c["segs"][1:]):
            if a[1].key()[:2] == b[0].key()[:2]:      # touching spans of two lights
                key = ("light", a[1].key(), a[2])
                if key not in controls:
                    controls[key] = (tag[0], a[1])
                    tag[0] += 1
                c["tags"].append(controls[key][0])
    info["controls"] = len(controls)
    # --- the records ---------------------------------------------------------------------------------------------
    rverts, vidx, rlines, rsides, rsecs = [], {}, [], [], []

    def vi(p, mapped=True):
        p = (float(AX(p[0]) if mapped else p[0]), float(AY(p[1]) if mapped else p[1]))
        if p not in vidx:
            vidx[p] = len(rverts)
            rverts.append(p)
        return vidx[p]

    sec_of = {}
    for k, c in sorted(cells.items()):
        x1, _, x2, _ = c["rect"]
        g_f, g_c = planes[c["floor"]], planes[c["ceil"]]
        c["texz"] = texz(c["ivs"][-1][1], x1, x2)
        d = dict(texturefloor=g_f["name"], textureceiling=g_c["name"], lightlevel=c["light"])
        put_plane(d, "floor", c["ivs"][0][0], min(c["ivs"][0][0].at(x1), c["ivs"][0][0].at(x2)))
        put_plane(d, "ceiling", c["ivs"][-1][1], c["texz"])
        lay(d, "floor", g_f)
        lay(d, "ceiling", g_c)
        if c["tags"]:
            d["id"] = c["tags"][0]
            if len(c["tags"]) > 1:
                d["moreids"] = " ".join(str(t) for t in c["tags"][1:])
        sec_of[k] = len(rsecs)
        rsecs.append(d)
    njobs = [0]

    def column(start, along, normal, top, height, length, k, other_k):
        nm = _name()
        njobs[0] += 1
        # the face: where cell k is open and the other cell (if any) is not, at each x (the planes slope along x)
        on = (cells[k]["ivs"], cells[other_k]["ivs"] if other_k is not None else ())
        P = parts[cells[k]["part"]]
        JOBS.append((nm, "col", dict(look=P["look"], turn=P["turn"], start=start, along=along, normal=normal, top=top,
                                     height=height, length=length, on=on)))
        return nm

    def side_for(k, other_k, start, along, normal, length, at):
        """The sidedef of cell k on a line whose other side is cell other_k (or None), its u laid from `start`; `at`:
        the T x where its planes are compared (one for a line along y, the ends and between for one along x)."""
        c = cells[k]
        top = c["texz"]
        bottom = min(c["ivs"][0][0].at(x) for x in at)
        sd = turn.side_scale(dict(sector=sec_of[k]), 0 if along[0] else 1)
        height = int(math.ceil(top - bottom - 1e-6))
        if other_k is None:
            sd["texturemiddle"] = column(start, along, normal, top, height, length, k, None)
            return sd
        o = cells[other_k]
        need, seen = False, set()
        for x in at:
            lo, hi = c["ivs"][0][0].at(x), c["ivs"][-1][1].at(x)
            olo, ohi = o["ivs"][0][0].at(x), o["ivs"][-1][1].at(x)
            if olo > lo + 1e-6 or ohi < hi - 1e-6:
                need = True
            for n, g in enumerate(o["gaps"]):
                glo, ghi = g["lo"].at(x), g["hi"].at(x)
                if any(min(ghi, b.at(x)) > max(glo, a.at(x)) + 1e-6 for a, b in c["ivs"]):
                    seen.add(n)
        seen = [o["gaps"][n] for n in sorted(seen)]
        up = [g for g in seen if g["slot"] == 16]
        down = [g for g in seen if g["slot"] == 32]
        if len(up) > 1 or len(down) > 1:
            raise SystemExit(f"onside_slope {name}: a side of cell {c['rect']} sees {len(up)} slabs through its upper "
                             f"and {len(down)} through its lower")
        if not (need or seen):
            return sd
        pic = column(start, along, normal, top, height, length, k, other_k)
        sd["texturetop"] = sd["texturebottom"] = pic
        if up:
            sd["offsety_mid"] = float(top - g_texz(up[0]))
        if down:
            if up:
                delta = g_texz(down[0]) - g_texz(up[0])
                if delta:
                    sd["texturebottom"] = column(start, along, normal, top + delta, height, length, k, other_k)
                    sd["offsety_bottom"] = float(delta)
            else:
                sd["offsety_mid"] = float(top - g_texz(down[0]))
        return sd

    def g_texz(g):
        return g["texz"]

    # a slab's top's texture height: the highest point of its top plane over all the cells that use it
    slab_top = {}
    for c in cells.values():
        x1, _, x2, _ = c["rect"]
        for g in c["gaps"]:
            kk = g["hi"].key()
            slab_top[kk] = max(slab_top.get(kk, -1e9), texz(g["hi"], x1, x2))
    for c in cells.values():
        for g in c["gaps"]:
            g["texz"] = slab_top[g["hi"].key()]

    nx, nyb = len(xs), len(ys)
    for i in range(nx):                     # lines along y at T x = xs[i]
        X = xs[i]
        for j in range(nyb - 1):
            w, e = (i - 1, j) if (i - 1, j) in cells else None, (i, j) if (i, j) in cells else None
            if not (w or e):
                continue
            a, b = (X, ys[j]), (X, ys[j + 1])
            L = ys[j + 1] - ys[j]
            if e:
                ld = dict(v1=vi(a), v2=vi(b))
                rsides.append(side_for(e, w, a, (0, 1), (1, 0, 0), L, [X])); ld["sidefront"] = len(rsides) - 1
                if w:
                    rsides.append(side_for(w, e, b, (0, -1), (-1, 0, 0), L, [X])); ld["sideback"] = len(rsides) - 1
            else:
                ld = dict(v1=vi(b), v2=vi(a))
                rsides.append(side_for(w, None, b, (0, -1), (-1, 0, 0), L, [X])); ld["sidefront"] = len(rsides) - 1
            rlines.append(ld)
    for j in range(nyb):                    # lines along x at T y = ys[j]
        Y = ys[j]
        for i in range(nx - 1):
            s, n = (i, j - 1) if (i, j - 1) in cells else None, (i, j) if (i, j) in cells else None
            if not (s or n):
                continue
            x1, x2 = xs[i], xs[i + 1]
            at = [x1 + (x2 - x1) * f for f in (0, 0.25, 0.5, 0.75, 1)]
            a, b = (x1, Y), (x2, Y)
            L = x2 - x1
            if s:
                ld = dict(v1=vi(a), v2=vi(b))
                rsides.append(side_for(s, n, a, (1, 0), (0, -1, 0), L, at)); ld["sidefront"] = len(rsides) - 1
                if n:
                    rsides.append(side_for(n, s, b, (-1, 0), (0, 1, 0), L, at)); ld["sideback"] = len(rsides) - 1
            else:
                ld = dict(v1=vi(b), v2=vi(a))
                rsides.append(side_for(n, None, b, (-1, 0), (0, 1, 0), L, at)); ld["sidefront"] = len(rsides) - 1
            rlines.append(ld)
    for ld in rlines:
        if "sideback" in ld:
            ld.update(twosided=True, dontpegtop=True, dontpegbottom=True)
        else:
            ld["blocking"] = True
    # the control sectors
    cx, cy = control
    for k, (key, (t, g)) in enumerate(sorted(controls.items(), key=lambda kv: kv[1][0])):
        x1, y1 = cx + 96 * k, cy
        sq = [(x1, y1), (x1, y1 + 64), (x1 + 64, y1 + 64), (x1 + 64, y1)]
        if key[0] == "light":
            pl = g
            d = dict(texturefloor="FLAT1", textureceiling="FLAT1", lightlevel=key[2])
            low = Plane(pl.a, pl.c - 0.01, pl.line, 1, pl.un)
            put_plane(d, "floor", low, low.c)
            put_plane(d, "ceiling", pl, pl.c)
            rsecs.append(d)
            si = len(rsecs) - 1
            for p, q in zip(sq, sq[1:] + sq[:1]):
                rsides.append(dict(sector=si, texturemiddle="FLAT1"))
                ld = dict(v1=vi(p, False), v2=vi(q, False), sidefront=len(rsides) - 1, blocking=True, dontdraw=True)
                if p == sq[0]:
                    ld.update(special=160, arg0=t, arg1=3, arg2=0, arg3=0)
                rlines.append(ld)
            info["lights"] = info.get("lights", 0) + 1
            continue
        _, _, _, slot, light, mixed = key
        gt, gb = planes[g["top"]], planes[g["bottom"]]
        d = dict(texturefloor=gb["name"], textureceiling=gt["name"], lightlevel=light)
        put_plane(d, "floor", g["lo"], g["lo"].c)
        put_plane(d, "ceiling", g["hi"], g["texz"])
        lay(d, "floor", gb)
        lay(d, "ceiling", gt)
        rsecs.append(d)
        si = len(rsecs) - 1
        for p, q in zip(sq, sq[1:] + sq[:1]):
            rsides.append(dict(sector=si, texturemiddle="FLAT1"))
            ld = dict(v1=vi(p, False), v2=vi(q, False), sidefront=len(rsides) - 1, blocking=True, dontdraw=True)
            if p == sq[0]:
                ld.update(special=160, arg0=t, arg1=1, arg2=(0 if mixed else 1) + slot, arg3=255)
            rlines.append(ld)
    allx = [c["rect"][0] for c in cells.values()] + [c["rect"][2] for c in cells.values()]
    ally = [c["rect"][1] for c in cells.values()] + [c["rect"][3] for c in cells.values()]
    info.update(sides=njobs[0], box=(AX(min(allx)), AY(min(ally)), AX(max(allx)), AY(max(ally))),
                records=(rverts, rlines, rsides, rsecs))
    return info


def halfturned(recs, *, yh, zsum, d, name="pit", axis="x"):
    """`recs` (as turned's) turned half about the x axis and moved: (x, y, z) -> (x + d[0], yh - y + d[1], zsum - z),
    upside down and mirrored north to south (SIDEE's pit: what lies beyond the lying frame in U's floor, T as the move's
    inverse has it). A half turn keeps walls walls and floors floors (a floor a ceiling), so every sector is copied as
    a sector, its lines the other way round; every face's picture is baked from what U shows there (as turned's), one
    picture for each plane's height and facing, one for each side seen. Returns info with the records (an island).
    `axis` "y": about the y axis, (x, y, z) -> (yh - x + d[0], y + d[1], zsum - z), mirrored west to east."""
    verts, lines, sides, secs = recs
    look = LookL(recs)
    if axis == "y":
        tn = onside.Turn.general(((-1, 0, 0), (0, 1, 0), (0, 0, -1)), (yh + d[0], d[1], zsum), k=1.0)
    else:
        tn = onside.Turn.general(((1, 0, 0), (0, -1, 0), (0, 0, -1)), (d[0], yh + d[1], zsum), k=1.0)

    def P(p):
        if axis == "y":
            return (float(yh - p[0] + d[0]), float(p[1] + d[1]))
        return (float(p[0] + d[0]), float(yh - p[1] + d[1]))
    rverts = [P(v) for v in verts]
    # each sector's box (U), by its lines
    boxes = {}
    for ld in lines:
        for k in ("sidefront", "sideback"):
            if k in ld:
                s = sides[ld[k]]["sector"]
                for v in (verts[ld["v1"]], verts[ld["v2"]]):
                    b = boxes.setdefault(s, [v[0], v[1], v[0], v[1]])
                    b[0], b[1], b[2], b[3] = min(b[0], v[0]), min(b[1], v[1]), max(b[2], v[0]), max(b[3], v[1])
    # the planes: (the pit's height, facing up 1 / down -1) -> U's sectors
    groups = {}
    for s, sec in enumerate(secs):
        groups.setdefault((zsum - sec["heightceiling"], 1), []).append(s)        # U's ceiling: the pit's floor
        groups.setdefault((zsum - sec["heightfloor"], -1), []).append(s)         # U's floor: the pit's ceiling
    pics = {}
    for (z, up), ss in sorted(groups.items()):
        ub = [boxes[s] for s in ss]
        (xa, ya), (xb, yb) = P((min(b[0] for b in ub), min(b[1] for b in ub))), P((max(b[2] for b in ub), max(b[3] for b in ub)))
        x1, x2, y1, y2 = min(xa, xb), max(xa, xb), min(ya, yb), max(ya, yb)
        w, h = int(round(x2 - x1)), int(round(y2 - y1))
        nm = _name()
        JOBS.append((nm, "flat", dict(look=look, turn=tn, box=(x1, y1, x2, y2), plane=Plane(0.0, z, None, up, None),
                                      n=(0.0, 0.0, -up), secs=set(ss))))
        pics[(z, up)] = (nm, ((-x1) % w, y2 % h))
    rsecs = []
    for s, sec in enumerate(secs):
        fl, ce = zsum - sec["heightceiling"], zsum - sec["heightfloor"]
        (fn, fp), (cn, cp) = pics[(fl, 1)], pics[(ce, -1)]
        rsecs.append(dict(heightfloor=fl, heightceiling=ce, texturefloor=fn, textureceiling=cn,
                          lightlevel=sec["lightlevel"], xpanningfloor=float(fp[0]), ypanningfloor=float(fp[1]),
                          xpanningceiling=float(cp[0]), ypanningceiling=float(cp[1])))
    rlines, rsides = [], []
    njobs = [0]

    def side(ld, k, other):
        """The pit's side k of U's line ld (its sector's whole height baked, laid from its ceiling down)."""
        s = sides[ld[k]]["sector"]
        sd = dict(sector=s)
        fl, ce = rsecs[s]["heightfloor"], rsecs[s]["heightceiling"]
        if other is not None:
            ofl, oce = rsecs[other]["heightfloor"], rsecs[other]["heightceiling"]
            if not (ofl > fl + 1e-6 or oce < ce - 1e-6):
                return sd
        a, b = rverts[ld["v1"]], rverts[ld["v2"]]          # (the pit's line runs b -> a: below)
        if k == "sidefront":
            start, end = b, a
        else:
            start, end = a, b
        L = math.hypot(end[0] - start[0], end[1] - start[1])
        along = ((end[0] - start[0]) / L, (end[1] - start[1]) / L)
        normal = (along[1], -along[0], 0.0)              # the right of the way the picture runs: into its sector
        top = ce
        on = ([(Plane(0.0, fl, None, 1, None), Plane(0.0, ce, None, -1, None))],
              [] if other is None else [(Plane(0.0, ofl, None, 1, None), Plane(0.0, oce, None, -1, None))])
        nm = _name()
        njobs[0] += 1
        JOBS.append((nm, "col", dict(look=look, turn=tn, start=start, along=along, normal=normal, top=top,
                                     height=int(math.ceil(ce - fl - 1e-6)), length=L, on=on)))
        if other is None:
            sd["texturemiddle"] = nm
        else:
            sd["texturetop"] = sd["texturebottom"] = nm
        return sd
    for ld in lines:
        f = ld["sidefront"]
        b = ld.get("sideback")
        sf, sb = sides[f]["sector"], None if b is None else sides[b]["sector"]
        nl = dict(v1=ld["v2"], v2=ld["v1"])                  # mirrored: the front stays on the right
        rsides.append(side(ld, "sidefront", sb)); nl["sidefront"] = len(rsides) - 1
        if b is not None:
            rsides.append(side(ld, "sideback", sf)); nl["sideback"] = len(rsides) - 1
            nl.update(twosided=True, dontpegtop=True, dontpegbottom=True)
        else:
            nl["blocking"] = True
        rlines.append(nl)
    xs = [v[0] for v in rverts]
    ys = [v[1] for v in rverts]
    return dict(name=name, sectors=len(rsecs), sides=njobs[0], planes=len(pics), box=(min(xs), min(ys), max(xs), max(ys)),
                records=(rverts, rlines, rsides, rsecs))


# --- the lying frame in a Doom room (SIDEE; PLAN.md, "The side lab: the lying frame in Entryway's hall") ----------
# As SIDE2's (tools/map_side2.py, onside.zs S5, S6), for any room of a classic piece turned about x with its back wall
# facing south at y0 (U's north wall: T's floor). The hole ff = (x1, y1, x2, y2) lies in a floor at `floor`: its jambs
# the frames' trim down to floor - 64, a visual floor portal there onto the pit. 16 under the floor is the move's plane
# (FZM); T's recess behind the standing frame is FE (48) deep in U's measure.
FE = 48


def cut_hole(p, sector, ff, floor, tag=0):
    """The lying frame's hole ff cut into sector `sector` of the classic Piece p (an island in it: refused when a line
    lies in or about it): a sector like it, its floor at `floor` (the frames' trim flat), its four edges the trim
    (AJTRIM, the lower texture), their fronts outward. Returns the hole's sector."""
    import classic
    x1, y1, x2, y2 = ff[0] + p.dx, ff[1] + p.dy, ff[2] + p.dx, ff[3] + p.dy
    for i, o in enumerate(p.lines):
        if o is not None and classic._clip(p.verts[o["v1"]], p.verts[o["v2"]], (x1 - 1, y1 - 1, x2 + 1, y2 + 1)):
            raise ValueError(f"{p.name}: the lying frame at {ff} meets line {i}")
    if p.sector_at(((x1 + x2) / 2, (y1 + y2) / 2)) != sector:
        raise ValueError(f"{p.name}: the lying frame at {ff} is not in sector {sector}")
    hs = len(p.sectors)
    p.sectors.append({k: v for k, v in p.sectors[sector].items() if k not in ("id", "moreids")})
    p.sectors[hs].update(heightfloor=floor, texturefloor="AJTRIMF")
    if tag:
        p.sectors[hs]["id"] = tag
    corners = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]       # anticlockwise: the right of each edge (its front) outward
    for k in range(4):
        p.sides.append(dict(sector=sector, texturebottom="AJTRIM"))
        p.sides.append(dict(sector=hs, texturebottom="AJTRIM"))
        p.lines.append(dict(v1=p.vertex(corners[k]), v2=p.vertex(corners[(k + 1) % 4]), sidefront=len(p.sides) - 2,
                            sideback=len(p.sides) - 1, twosided=True))
    p.notes.append(f"the lying frame's hole {ff} in sector {sector}, its floor {floor} (sector {hs})")
    return hs


def lying_frame(source, *, ff, floor, y0, dx, oy, k, dpit, control, tags, name, yaw=0):
    """The copies of a room with a lying frame in its floor: `source(hole)` gives U's records (turned()'s recs) with
    the hole cut to that height (None: no hole). T is the room turned a quarter about x (onside.Turn(y0, dx, oy, k)),
    U's floor its wall with the standing frame's recess in it (the hole cut to floor - FE: FE deep), and behind the
    frame's plane U as the move P has it (the hole cut to the move's plane): P is T's own turn undone, the hole's
    south end at the sill. The pit (what the hole's floor portal shows): T as P's inverse has it, the room turned half
    about x under the hole, built moved by dpit. Returns dict(T=info, pit=info, user=the AjarSideTurn's fields of the
    frame (onside.zs user_fx1.. user_dpy), fzm, ffloor): the caller cuts the real hole (cut_hole, floor `ffloor`, the
    portal's tag), places the two chunks, the portal's anchors (anchors()) and the AjarSideTurn thing.
    `yaw` 90: T's floor is the place's EAST wall and the frame's foot points there (MAP26's hall). `source`, `ff` and
    `dpit` are the level's as before; `y0` is the x of that wall (T's z 0). All is worked in a local frame, the place
    turned a quarter about the vertical ((x, y) -> (-y, x): yaw90()), T built in it as it is (T's x: the level's -y, + dx),
    the pit in the level's own; the fields are the local frame's (onside.zs, user_yaw 90)."""
    world, pit_d, looks = source, dpit, LookL
    if yaw:
        assert yaw == 90, yaw
        looks = LookYaw

        def source(hole):
            return yaw90(world(hole))
        ff = (-ff[3], ff[0], -ff[1], ff[2])
        dpit = (-dpit[1], dpit[0])
    fzm = floor - 16
    ffloor = fzm - FE
    user_fe = FE - floor                     # (onside.zs: T's frame plane is at oy - k fe, U's z -fe by T's own turn)
    fzs = (y0 - ff[3]) / k
    turn = onside.Turn(y0, dx, oy, k=k)
    pt = onside.Turn.general(((1, 0, 0), (0, 0, -1), (0, 1, 0)), (dx, oy - k * user_fe + k * fzm, fzs - ff[1] / k),
                             k=k, like=turn)
    T = turned(source(floor - FE), turn, control=control, tags=tags, name=name, more=[(source(fzm), pt)],
               looks=looks)
    pit = halfturned(world(None), yh=ff[1] + ff[3], zsum=fzm - user_fe, d=pit_d, name=name + " pit", axis="y" if yaw else "x")
    user = dict(user_fx1=float(ff[0]), user_fy1=float(ff[1]), user_fx2=float(ff[2]), user_fy2=float(ff[3]),
                user_fzm=float(fzm), user_fe=float(user_fe), user_fzs=float(fzs), user_dpx=float(dpit[0]),
                user_dpy=float(dpit[1]))
    if yaw:
        user["user_yaw"] = yaw
    return dict(T=T, pit=pit, user=user, fzm=fzm, ffloor=ffloor, turn=turn, pt=pt)


def anchors(m, at, dpit, tag):
    """The hole's visual floor portal (as map_side2's): the anchor line at `at` and the reference at at + dpit, in the
    udmf Map m (Sector_SetPortal: tag, type 0, plane 0 the floor, 0 the anchor / 1 the reference, alpha 0: the floor's
    own picture not drawn over it). The view moves by the reference's middle less the anchor's."""
    from udmf import rect
    for (ax, ay), which in ((at, 0), ((at[0] + dpit[0], at[1] + dpit[1]), 1)):
        m.sector(rect(ax, ay, ax + 64, ay + 64), floor=0, ceil=0, light=160, wall="FLAT1", ftex="FLAT1", ctex="FLAT1")
        m.line((ax, ay), (ax, ay + 64), special=57, args=(tag, 0, 0, which, 0))


# --- baking --------------------------------------------------------------------------------------------------------
def bake(pics):
    """Draws every picture JOBS asks for from `pics` (IwadPics): returns {"textures/NAME.png": bytes}."""
    onside.STATS.update(pictures=0, off=0, edge=0, holes=0, empty=0)
    sizes = {}

    class Sizes(dict):
        def __missing__(self, name):
            w, h, _ = pics.get(name)
            return (w, h)
    sizes = Sizes()
    out = {}
    for name, kind, d in JOBS:
        if kind == "made":                      # a picture made of the IWAD's (MAP26's hatch): d(pics) -> (w, h, texels)
            w, h, px = d(pics)
            out[f"textures/{name}.png"] = onside._png(w, h, [bytearray(b"".join(bytes(c) for c in px[j * w:(j + 1) * w])) for j in range(h)])
            continue
        look, turn = d["look"], d["turn"]
        look.sizes = sizes
        if kind == "flat":
            bx1, by1, bx2, by2 = d["box"]
            w, h = int(round(bx2 - bx1)), int(round(by2 - by1))
            pl = d["plane"]
            fn = d.get("fine", 1)
            w *= fn
            n = d.get("n") or (pl.un[0], pl.un[1], 0.0)
            pts = []
            for j in range(h):
                ty = by2 - j - 0.5
                for i in range(w):
                    tx = bx1 + (i + 0.5) / fn
                    pts.append((tx, ty, pl.at(tx)))
            if "secs" in d:                     # (halfturned: the face is where U's sectors of that plane lie)
                face = [look.sector_at(*turn.backT(p)[:2]) in d["secs"] for p in pts]
            else:
                face = [onside.in_rects(d["rects"], p[0], p[1]) for p in pts]
        else:
            w, h = int(round(d["length"])), int(round(d["height"]))
            n = turn.nback(*d["normal"])
            sx, sy = d["start"]
            ax, ay = d["along"]
            pts = [(sx + ax * (i + 0.5), sy + ay * (i + 0.5), d["top"] - j - 0.5) for j in range(h) for i in range(w)]
            ivs, oivs = d["on"]
            face = [any(a.at(p[0]) < p[2] < b.at(p[0]) for a, b in ivs) and
                    not any(a.at(p[0]) < p[2] < b.at(p[0]) for a, b in oivs) for p in pts]
        cols = []
        for p in pts:
            s = look.sample(turn.backT(p), n)
            if s is None:
                cols.append(None)
            else:
                tw, th, px = pics.get(s[0])
                cols.append(px[(int(math.floor(s[2])) % th) * tw + int(math.floor(s[1])) % tw])
        cols = onside.finish(w, h, cols, face)
        rows = [bytearray(b"".join(bytes(c) for c in cols[j * w:(j + 1) * w])) for j in range(h)]
        out[f"textures/{name}.png"] = onside._png(w, h, rows)
    st = onside.STATS
    print(f"onside_slope: {len(JOBS)} pictures baked; texels off the faces filled {st['off']}, at a face's edge "
          f"filled {st['edge']}, holes left MISSING {st['holes']}; pictures with no face (walls 0 high, left "
          f"transparent) {st['empty']}")
    return out
