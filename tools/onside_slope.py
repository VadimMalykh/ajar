"""The room on its side for a place whose walls slant (the side lab, step 2: Entryway's first hall, map SIDEE,
tools/map_sidee.py; PLAN.md, "The side lab, step 2"). tools/onside.py turns a place of axis-aligned boxes; this turns
any Doom place (its sectors any polygons), about the x axis only (onside.Turn, axis "x", any k):

    info = onside_slope.turned(recs, turn, control=(x, y), tags=3000)

`recs` (verts, lines, sides, sectors) are UDMF records as tools/classic.py's records() gives them (every sector in
them is turned). The copy comes back as records in info["records"] (an island: classic.py puts it in as a piece).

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
from above), so its texel at (x, y) is baked from the point of the plane above (x, y). A wall's picture is laid
from its front sector's ceiling's texture height (the sector's heightceiling field, which GZDoom keeps for that
beside the plane equation): each cell gets the highest point of its ceiling there.
"""
import math
import struct

import onside

PREFIX = "AJSE"
JOBS = []
_count = [0]
EPS = 1e-6


def _name():
    n = "%s%04d" % (PREFIX, _count[0])
    _count[0] += 1
    return n


class Plane:
    """z = a x + c in T-space: the face of U's line `line`, `up` 1 facing up in T (a floor), -1 down; `un` the U
    normal of that face (into the open side)."""
    __slots__ = ("a", "c", "line", "up", "un")

    def __init__(self, a, c, line, up, un):
        self.a, self.c, self.line, self.up, self.un = a, c, line, up, un

    def at(self, x):
        return self.a * x + self.c

    def key(self):
        return (round(self.a, 9), round(self.c, 4), self.up)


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


# --- the IWAD's pictures -------------------------------------------------------------------------------------------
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
        else:
            raise SystemExit(f"onside_slope: no texture or flat {name} in the IWAD")
        self.memo[name] = (w, h, px)
        return self.memo[name]


# --- the copy ------------------------------------------------------------------------------------------------------
def turned(recs, turn, *, control, tags, name="T"):
    assert turn.axis == "x", "onside_slope turns about the x axis only"
    verts, lines, sides, secs = recs
    look = LookL(recs)
    dx, y0dz = turn.t[0], turn.t[2]

    def ends(ld):
        a, b = verts[ld["v1"]], verts[ld["v2"]]
        return float(a[0]), float(a[1]), float(b[0]), float(b[1])

    xs = sorted({float(v[0]) for v in verts})
    zs = sorted({float(s["heightfloor"]) for s in secs} | {float(s["heightceiling"]) for s in secs})
    cells = {}
    for i in range(len(xs) - 1):
        xa, xb = xs[i], xs[i + 1]
        xm = (xa + xb) / 2
        cross = []
        for li, ld in enumerate(lines):
            ax, ay, bx, by = ends(ld)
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
        for j in range(len(zs) - 1):
            z1, z2 = zs[j], zs[j + 1]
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

            def plane(ln, up):
                _, m, b0, li, _, _ = ln
                # U y = m x + b0  ->  T z = y0 + dz - y, T x = x + dx
                nrm = math.hypot(m, 1)
                un = (m / nrm, -1 / nrm) if up == 1 else (-m / nrm, 1 / nrm)
                return Plane(-m, y0dz - b0 + m * dx, li, up, un)
            tiv, tseg = [], []
            for lo, hi, regs in reversed(ivs):        # T z ascending = U y descending
                tiv.append((plane(hi, 1), plane(lo, -1)))
                for rlo, rhi, light in reversed(regs):
                    tseg.append((plane(rhi, 1), plane(rlo, -1), light))
            segs = []                                  # touching spans of one light joined
            for sg in tseg:
                if segs and segs[-1][2] == sg[2] and segs[-1][1].key()[:2] == sg[0].key()[:2]:
                    segs[-1] = (segs[-1][0], sg[1], sg[2])
                else:
                    segs.append(sg)
            cells[(i, j)] = dict(rect=(xa + dx, z1 + turn.t[1], xb + dx, z2 + turn.t[1]), ivs=tiv, segs=segs,
                                 light=segs[-1][2], mixed=len({sg[2] for sg in segs}) > 1)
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
        JOBS.append((g["name"], "flat", dict(look=look, turn=turn, box=(bx1, by1, bx2, by2), plane=g["plane"],
                                              rects=g["rects"])))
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
        turn.flat_scale(d, "floor", g_f["pan"])
        turn.flat_scale(d, "ceiling", g_c["pan"])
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
        JOBS.append((nm, "col", dict(look=look, turn=turn, start=start, along=along, normal=normal, top=top,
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

    nx, nyb = len(xs), len(zs)
    for i in range(nx):                     # lines along y at T x = xs[i] + dx
        X = xs[i] + dx
        for j in range(nyb - 1):
            w, e = (i - 1, j) if (i - 1, j) in cells else None, (i, j) if (i, j) in cells else None
            if not (w or e):
                continue
            a, b = (X, zs[j] + turn.t[1]), (X, zs[j + 1] + turn.t[1])
            L = zs[j + 1] - zs[j]
            if e:
                ld = dict(v1=vi(a), v2=vi(b))
                rsides.append(side_for(e, w, a, (0, 1), (1, 0, 0), L, [X])); ld["sidefront"] = len(rsides) - 1
                if w:
                    rsides.append(side_for(w, e, b, (0, -1), (-1, 0, 0), L, [X])); ld["sideback"] = len(rsides) - 1
            else:
                ld = dict(v1=vi(b), v2=vi(a))
                rsides.append(side_for(w, None, b, (0, -1), (-1, 0, 0), L, [X])); ld["sidefront"] = len(rsides) - 1
            rlines.append(ld)
    for j in range(nyb):                    # lines along x at T y = zs[j] + dy
        Y = zs[j] + turn.t[1]
        for i in range(nx - 1):
            s, n = (i, j - 1) if (i, j - 1) in cells else None, (i, j) if (i, j) in cells else None
            if not (s or n):
                continue
            x1, x2 = xs[i] + dx, xs[i + 1] + dx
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
        turn.flat_scale(d, "floor", gb["pan"])
        turn.flat_scale(d, "ceiling", gt["pan"])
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
        look, turn = d["look"], d["turn"]
        look.sizes = sizes
        if kind == "flat":
            bx1, by1, bx2, by2 = d["box"]
            w, h = int(round(bx2 - bx1)), int(round(by2 - by1))
            pl = d["plane"]
            n = (pl.un[0], pl.un[1], 0.0)
            pts = []
            for j in range(h):
                ty = by2 - j - 0.5
                for i in range(w):
                    tx = bx1 + i + 0.5
                    pts.append((tx, ty, pl.at(tx)))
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
