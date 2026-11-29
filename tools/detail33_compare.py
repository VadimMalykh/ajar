"""MAP33's detail against the level without it: nothing that plays moved (tools/detail33.py).

    python3 tools/detail33_compare.py build/plain.pk3 build/detail.pk3 [build/base.pk3]

plain.pk3 is built with AJAR_DETAIL=0 (the look as it is), detail.pk3 with the detail.
1. Every map but MAP33 is the same, byte for byte, in the two builds.
2. The things: the plain level's, every field, in order; after them only decoration (AjarDecor33, 20235).
3. The lines with a special: each of the plain level's is in the detail's, the same ends, flags, special,
   arguments and id; the detail's other lines with a special are only its 3D floors' (Sector_Set3dFloor, 160, on
   control sectors that touch nothing of the plain level).
4. The lines that stop: every piece of a plain line with blocking, blockmonsters, blockplayers or blockeverything
   keeps that flag; a wall of the plain level (one-sided) that the detail opens leads only to a floor 32 or more
   higher, or is blocking and blockmonsters (a rim beyond a yard's wall).
5. On a grid of 16 over the plain level's sectors: the sector there has the same tag, special and floor, and its
   ceiling is the same or lower, by no more than leaves 176 over the floor where there were 192 or more and 104
   where there were 128 to 192 (none lower where there were less). Allowed, and counted:
     - inside a heap's or bank's first tier (the coal yard, the stack court): the floor higher, finer tiers;
     - a sky ceiling raised over a lift strip (within 8 of a wall of the plain level, sky in both);
     - the chimney's plinth ring (16 wide round its shaft, 32 high, its sky to 1100).
With a third build (the plain level from before the detail): MAP33's TEXTMAP of the first build is that one's,
byte for byte (AJAR_DETAIL=0 changes nothing).
"""
import collections
import math
import re
import struct
import sys
import zipfile


def lumps(wad):
    n, off = struct.unpack("<4xii", wad[:12])
    out = {}
    for i in range(n):
        p, s, nm = struct.unpack("<ii8s", wad[off + 16 * i: off + 16 * i + 16])
        out[nm.rstrip(b"\0").decode()] = wad[p:p + s]
    return out


def maps(pk3):
    with zipfile.ZipFile(pk3) as z:
        return {n[5:-4]: z.read(n) for n in z.namelist() if n.startswith("maps/") and n.endswith(".wad")}


BLOCK = re.compile(r"(\w+)\s*\{([^}]*)\}", re.S)
FIELD = re.compile(r"(\w+)\s*=\s*(\"[^\"]*\"|[^;]+);")


def parse(textmap):
    out = collections.defaultdict(list)
    for kind, body in BLOCK.findall(textmap.decode()):
        out[kind].append({k: v.strip() for k, v in FIELD.findall(body)})
    return out


DECOR_T = "20235"
STOPS = ("blocking", "blockmonsters", "blockplayers", "blockeverything")
CHIMNEY = (5504, 4224, 192, 208)                        # its shaft's corner radius, the ring's
COAL_YARD = (256, 3712, 1920, 4992)
HEAP_FLOORS = (32, 72, 104)                             # the heaps' tiers (the plain level's)
STEP = 16


class Plan:
    """A map's sectors as polygons of their lines (any form), found by a point."""

    def __init__(self, m):
        self.m = m
        V = [(float(v["x"]), float(v["y"])) for v in m["vertex"]]
        Sd = m["sidedef"]
        self.V = V
        segs = collections.defaultdict(list)
        self.lines = []
        for ld in m["linedef"]:
            a, b = V[int(ld["v1"])], V[int(ld["v2"])]
            fs = int(Sd[int(ld["sidefront"])]["sector"])
            bs = int(Sd[int(ld["sideback"])]["sector"]) if "sideback" in ld else None
            self.lines.append((a, b, fs, bs, ld))
            if fs != bs:
                segs[fs].append((a, b))
                if bs is not None:
                    segs[bs].append((a, b))
        self.segs = segs
        self.cells = collections.defaultdict(list)
        self.box = {}
        for s, ss in segs.items():
            xs = [p[0] for e in ss for p in e]
            ys = [p[1] for e in ss for p in e]
            bx = (min(xs), min(ys), max(xs), max(ys))
            self.box[s] = bx
            for cx in range(int(bx[0] // 256), int(bx[2] // 256) + 1):
                for cy in range(int(bx[1] // 256), int(bx[3] // 256) + 1):
                    self.cells[cx, cy].append(s)

    def at(self, x, y):
        for s in self.cells.get((int(x // 256), int(y // 256)), ()):
            b = self.box[s]
            if not (b[0] <= x <= b[2] and b[1] <= y <= b[3]):
                continue
            n = False
            for (ax, ay), (bx, by) in self.segs[s]:
                if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                    n = not n
            if n:
                return s
        return None


def num(s, k, d=0.0):
    return float(s.get(k, d))


def dist_seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def compare(plain, detail):
    P, D = parse(plain), parse(detail)
    res, ok = [], True

    # 2. the things
    n = len(P["thing"])
    extra = D["thing"][n:]
    if D["thing"][:n] != P["thing"] or any(t.get("type") != DECOR_T for t in extra):
        ok = False
        res.append(f"THINGS DIFFER ({n} plain, {len(D['thing'])} detail)")
    else:
        kinds = collections.Counter(t.get("arg0", "0") for t in extra)
        res.append(f"things the same, in order: {n}; after them {len(extra)} decoration sprites (AjarDecor33: "
                   + ", ".join(f"frame {k} x{v}" for k, v in sorted(kinds.items())) + ")")

    pp, pd = Plan(P), Plan(D)

    # 3. the lines with a special
    def key(a, b, ld):
        ends = tuple(sorted((a, b)))
        return ends, tuple(sorted((k, v) for k, v in ld.items() if k not in ("v1", "v2", "sidefront", "sideback")))
    dspec = collections.Counter(key(a, b, ld) for a, b, fs, bs, ld in pd.lines if "special" in ld)
    pspec = collections.Counter(key(a, b, ld) for a, b, fs, bs, ld in pp.lines if "special" in ld)
    missing = pspec - dspec
    more = dspec - pspec
    bad_more = [k for k in more if dict(k[1]).get("special") != "160"
                or any(pp.at(*p) is not None for p in k[0])]
    if missing or bad_more:
        ok = False
        res.append(f"LINES WITH A SPECIAL DIFFER: {sum(missing.values())} of the plain level's not in the detail "
                   f"(e.g. {list(missing)[:2]}), {len(bad_more)} others more (e.g. {bad_more[:2]})")
    else:
        res.append(f"lines with a special the same: {sum(pspec.values())}; more: {sum(more.values())} "
                   f"(Sector_Set3dFloor, on the 3D floors' control sectors off the map)")

    # 4. the lines that stop
    dsec, psec = D["sector"], P["sector"]
    bad_stop, opened, opened_ok = [], 0, 0
    for a, b, fs, bs, ld in pp.lines:
        flags = [f for f in STOPS if ld.get(f) == "true"]
        if bs is not None and not flags:
            continue
        dx, dy = b[0] - a[0], b[1] - a[1]
        n2 = dx * dx + dy * dy
        for c, d, fs2, bs2, ld2 in pd.lines:
            if min(c[0], d[0]) > max(a[0], b[0]) or max(c[0], d[0]) < min(a[0], b[0]) or \
                    min(c[1], d[1]) > max(a[1], b[1]) or max(c[1], d[1]) < min(a[1], b[1]):
                continue
            if any(abs(dx * (v[1] - a[1]) - dy * (v[0] - a[0])) > 1e-6 * n2 ** 0.5 for v in (c, d)):
                continue
            t1 = ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / n2
            t2 = ((d[0] - a[0]) * dx + (d[1] - a[1]) * dy) / n2
            if max(t1, t2) <= 1e-9 or min(t1, t2) >= 1 - 1e-9:
                continue
            if bs is not None:
                if any(ld2.get(f) != "true" for f in flags):
                    bad_stop.append((a, b, "flags"))
                continue
            if bs2 is None:
                continue
            opened += 1
            f1, f2 = num(dsec[fs2], "heightfloor"), num(dsec[bs2], "heightfloor")
            if abs(f1 - f2) >= 32 or (ld2.get("blocking") == "true" and ld2.get("blockmonsters") == "true"):
                opened_ok += 1
            else:
                bad_stop.append((a, b, c, d, f1, f2))
    if bad_stop:
        ok = False
        res.append(f"LINES THAT STOP DIFFER: {len(bad_stop)} (e.g. {bad_stop[:3]})")
    else:
        res.append(f"lines that stop the same: every piece keeps its flags; {opened} pieces of plain walls opened "
                   f"by the detail, each to a floor 32 or more higher or blocking and closed to monsters")

    # 5. the grid
    walls = [(a, b) for a, b, fs, bs, ld in pp.lines if bs is None]
    wcells = collections.defaultdict(list)
    for a, b in walls:
        for cx in range(int((min(a[0], b[0]) - 16) // 128), int((max(a[0], b[0]) + 16) // 128) + 1):
            for cy in range(int((min(a[1], b[1]) - 16) // 128), int((max(a[1], b[1]) + 16) // 128) + 1):
                wcells[cx, cy].append((a, b))

    def near_wall(x, y, d=8.5):
        return any(dist_seg((x, y), a, b) <= d for a, b in wcells.get((int(x // 128), int(y // 128)), ()))

    xs = [v[0] for v in pp.V]
    ys = [v[1] for v in pp.V]
    counts = collections.Counter()
    bad = []
    sky = "\"F_SKY1\""
    ring_r = CHIMNEY[3] * math.cos(math.pi / 16)          # (the ring's inner side: a 16-gon of corner radius 208)
    x = math.floor(min(xs) / STEP) * STEP + STEP / 2
    while x < max(xs):
        y = math.floor(min(ys) / STEP) * STEP + STEP / 2
        while y < max(ys):
            i = pp.at(x, y)
            if i is None:
                y += STEP
                continue
            counts["points"] += 1
            j = pd.at(x, y)
            if j is None:
                bad.append((x, y, "no sector in the detail"))
                y += STEP
                continue
            a, b = psec[i], dsec[j]
            fa, fb = num(a, "heightfloor"), num(b, "heightfloor")
            ca, cb = num(a, "heightceiling"), num(b, "heightceiling")
            same = a.get("id", "0") == b.get("id", "0") and a.get("special", "0") == b.get("special", "0")
            plinth = math.hypot(x - CHIMNEY[0], y - CHIMNEY[1]) <= CHIMNEY[3] + 1
            if not same:
                bad.append((x, y, "tag or special", a.get("id"), b.get("id")))
            elif plinth and fb == fa + 32 and a.get("textureceiling") == sky == b.get("textureceiling"):
                counts["the chimney's plinth ring"] += 1
            elif fb != fa:
                yard = COAL_YARD[0] < x < COAL_YARD[2] and COAL_YARD[1] < y < COAL_YARD[3]
                if yard and fa in HEAP_FLOORS and 32 <= fb <= 112 and a.get("texturefloor") == b.get("texturefloor"):
                    counts["inside a heap's first tier, finer tiers of coal"] += 1
                else:
                    bad.append((x, y, "floor", fa, fb))
            elif cb > ca:
                if a.get("textureceiling") == sky == b.get("textureceiling") and near_wall(x, y):
                    counts["a sky ceiling raised over a lift strip"] += 1
                else:
                    bad.append((x, y, "ceiling higher", ca, cb))
            elif cb < ca:
                h = ca - fa
                least = 176 if h >= 192 else 104 if h >= 128 else h
                if cb - fb >= least:
                    counts["a ceiling lower (a beam, a rib, a pipe, a duct)"] += 1
                else:
                    bad.append((x, y, "ceiling too low", fa, ca, cb))
            else:
                counts["the same"] += 1
            y += STEP
        x += STEP
    if bad:
        ok = False
        res.append(f"THE GRID DIFFERS at {len(bad)} of {counts['points']} points, e.g. " + "; ".join(map(str, bad[:6])))
    else:
        res.append(f"the grid of {STEP} over the plain level: {counts['points']} points, each the same tag, special "
                   f"and floor, its ceiling the same or lower within the rule")
    for k, v in counts.most_common():
        if k != "points":
            res.append(f"    {k}: {v}")
    return ok, res


def main():
    if sys.argv[1].endswith(".txt"):          # (two TEXTMAPs of MAP33 alone: a quick look while working)
        good, res = compare(open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read())
        print("\n".join("    " + r for r in res))
        sys.exit(0 if good else 1)
    a, b = maps(sys.argv[1]), maps(sys.argv[2])
    ok = True
    others = [n for n in a if n != "MAP33"]
    same = [n for n in others if a[n] == b.get(n)]
    if len(same) != len(others) or set(a) != set(b):
        ok = False
        print("OTHER MAPS DIFFER:", sorted(set(others) - set(same)), sorted(set(a) ^ set(b)))
    else:
        print(f"every other map the same, byte for byte: {len(others)}")
    pa, pb = lumps(a["MAP33"])["TEXTMAP"], lumps(b["MAP33"])["TEXTMAP"]
    if len(sys.argv) > 3:
        base = lumps(maps(sys.argv[3])["MAP33"])["TEXTMAP"]
        if base == pa:
            print(f"MAP33 without the detail: its TEXTMAP is the earlier build's, byte for byte ({len(pa)} bytes)")
        else:
            ok = False
            print("MAP33 WITHOUT THE DETAIL DIFFERS FROM THE EARLIER BUILD")
    good, res = compare(pa, pb)
    print("MAP33, the detail against the level without it:")
    print("\n".join("    " + r for r in res))
    ok = ok and good
    print("nothing that plays moved" if ok else "DIFFERENCES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
