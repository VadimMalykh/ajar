"""The open side of a flight of steps is one wall (task stair-sides, 2026-12-25).

Vadim, on MAP28's court steps: "There're a lot of stairs across all maps like this ... I mean decoration of it's
side". The wall under a step (a two-sided line's lower texture) hangs from that step's own top, so along a flight's open
side every step began the picture again: its trim and courses stood at another height on each, little staggered ledges,
the side read as stacked blocks. level() lays the picture by height along the whole flight, from its highest step or
landing down (that one keeps what it shows), so that the courses run level through it and the steps only cut the wall.
The fronts of the steps are other lines and are not touched.

udmf.Map.textmap() calls it on every map as it is written, tools/classic.py records() on Ajar's own part of the joined
maps (id's pieces there are id's), so a new stair needs nothing. What is a flight: lines end to end on one straight line,
the same way round, with the same picture, whose tops go up (or down) step by step by the same rise (RISE, one more or
less for rounding; pieces of one height count as one step), three heights or more, the lowest no more than four rises
over the floor beside it, or two heights when the lowest stands one rise over it. Benches, seats and rubble have no such
even rise. The walls beside a flight shut in between them are the same thing when its ceiling goes up with the steps:
one-sided lines, two floors or more, whose picture hangs from a ceiling that rises with the floor. (A picture that
stands on the floor, lower-unpegged, has its foot to show on every step and is left: the picture house's hall.)

Left alone: a flight of which any line has been laid already (its picture does not begin at its own step's top: MAP20,
MAP22's and MAP24's looks, MAP33; or it is lower-unpegged, MAP25's W3 stair); and what the generator names in
Map.own_sides: a picture's name (one made to fit its step), or a stretch of wall ((x, y), (x, y)).

  python3 tools/stairside.py build/ajar.pk3 [MAP ...]     lists the flights and how each one's side is laid
"""
import math

RISE = (4, 24)          # a step's height
TREAD = 16              # and its depth, at the least (rubble and broken walls go in smaller pieces)


def _pieces(verts, lines, sides, sectors):
    """Every piece of wall a flight's side could be: dict(a, b, dir, tex, part, top: the height that goes in steps,
    foot: the floor beside it, ref: the height its picture begins at, own: the same if nobody had laid it, side)."""
    out = []
    for li, ld in enumerate(lines):
        two = "sideback" in ld
        for mine, other, v1, v2 in (("sidefront", "sideback", "v1", "v2"), ("sideback", "sidefront", "v2", "v1")):
            if mine not in ld:
                continue
            a, b = tuple(verts[int(ld[v1])]), tuple(verts[int(ld[v2])])
            sd = sides[int(ld[mine])]
            s = sectors[int(sd["sector"])]
            floor, ceil = s.get("heightfloor", 0), s.get("heightceiling", 0)
            unpegged = bool(ld.get("dontpegbottom"))
            if two:
                part, tex = "bottom", sd.get("texturebottom", "-")
                top, foot = sectors[int(sides[int(ld[other])]["sector"])].get("heightfloor", 0), floor
                if top <= foot:
                    continue
                own, ref = top, ceil if unpegged else top
            else:
                if unpegged:                    # it stands on the floor: see above
                    continue
                part, tex = "mid", sd.get("texturemiddle", "-")
                top = foot = floor
                if ceil <= floor:
                    continue
                own = ref = ceil
            if tex == "-":
                continue
            ref += sd.get("offsety_" + part, 0) + sd.get("offsety", 0)
            n = math.dist(a, b)
            out.append(dict(a=a, b=b, dir=(round((b[0] - a[0]) / n, 4), round((b[1] - a[1]) / n, 4)), tex=tex, part=part,
                            top=top, foot=foot, own=own, ref=ref, scaled="scaley_" + part in sd, side=sd, line=li))
    return out


def _chains(pieces):
    """The pieces end to end on one straight line, the same way round, with the same picture."""
    starts, ends = {}, set()
    for p in pieces:
        k = (p["dir"], p["tex"], p["part"])
        starts.setdefault((p["a"],) + k, p)
        ends.add((p["b"],) + k)
    for p in pieces:
        k = (p["dir"], p["tex"], p["part"])
        if (p["a"],) + k in ends:
            continue
        run = [p]
        while (run[-1]["b"],) + k in starts:
            run.append(starts[(run[-1]["b"],) + k])
        yield run


def _flights(run):
    """The stretches of a chain that go up or down step by step: lists of steps, each a list of its pieces."""
    steps, wall = [], run[0]["part"] == "mid"
    for p in run:                               # (a landing's wall that hangs lower farther on is not the flight's)
        if steps and steps[-1][0]["top"] == p["top"] and (not wall or steps[-1][0]["ref"] == p["ref"]):
            steps[-1].append(p)
        else:
            steps.append([p])

    def rise(i):                                # from step i to the next, None when that is no step of a flight
        d = steps[i + 1][0]["top"] - steps[i][0]["top"]
        if not RISE[0] <= abs(d) <= RISE[1]:
            return None
        if wall:                                # the ceiling it hangs from goes the same way, if not by as much
            up = steps[i + 1][0]["ref"] - steps[i][0]["ref"]
            if not RISE[0] <= abs(up) <= RISE[1] or (up > 0) != (d > 0):
                return None
        return d

    i = 0
    while i < len(steps) - 1:
        j, rises = i, []
        while j < len(steps) - 1:
            d = rise(j)
            if d is None or any((d > 0) != (r > 0) or abs(d - r) > 1 for r in rises):
                break
            rises.append(d)
            j += 1
        flight = steps[i:j + 1]
        i = max(j, i + 1)
        if not rises or any(sum(math.dist(p["a"], p["b"]) for p in st) < TREAD for st in flight):
            continue
        if wall:
            yield flight
            continue
        low = min(flight, key=lambda st: st[0]["top"])
        over = min(p["top"] - p["foot"] for p in low) / abs(rises[0])
        if over <= 4 if len(rises) >= 2 else over == 1 and len({p["foot"] for st in flight for p in st}) == 1:
            yield flight


def _kept(p, own_sides):
    for o in own_sides:
        if isinstance(o, str):
            if o == p["tex"]:
                return True
            continue
        (x1, y1), (x2, y2) = o
        if all((x2 - x1) * (y - y1) == (y2 - y1) * (x - x1) and min(x1, x2) <= x <= max(x1, x2)
               and min(y1, y2) <= y <= max(y1, y2) for x, y in (p["a"], p["b"])):
            return True
    return False


def flights(verts, lines, sides, sectors, own_sides=()):
    """[(how, steps)]: "hung" (each step's piece from its own top: what level() mends), "level" (nothing to do),
    "laid" (somebody has laid it) or "own" (named in own_sides)."""
    out = []
    for run in _chains(_pieces(verts, lines, sides, sectors)):
        for steps in _flights(run):
            ps = [p for st in steps for p in st]
            if any(_kept(p, own_sides) for p in ps):
                how = "own"
            elif len({p["ref"] for p in ps}) == 1:
                how = "level"
            elif any(p["scaled"] or abs(p["ref"] - p["own"]) > 0.01 for p in ps):
                how = "laid"
            else:
                how = "hung"
            out.append((how, steps))
    return out


def level(verts, lines, sides, sectors, own_sides=()):
    """Lays the pictures of the sides (dicts, changed in place) by height along each flight. Returns the flights laid."""
    laid = []
    for how, steps in flights(verts, lines, sides, sectors, own_sides):
        if how != "hung":
            continue
        top = max(steps, key=lambda st: st[0]["top"])[0]["ref"]
        for p in (p for st in steps for p in st):
            if p["ref"] != top:
                key = "offsety_" + p["part"]
                p["side"][key] = float(p["side"].get(key, 0.0) + top - p["ref"])
        laid.append(steps)
    return laid


def told(how, steps):
    ps = [p for st in steps for p in st]
    a, b = ps[0]["a"], ps[-1]["b"]
    head = f"{how:5} {ps[0]['tex']:8} ({a[0]:g}, {a[1]:g})-({b[0]:g}, {b[1]:g})"
    def row(values):
        return " ".join(map("{:g}".format, values))
    tops = row(st[0]["top"] for st in steps)
    if ps[0]["part"] == "mid":
        return f"{head} wall, {len(steps)} floors {tops}, hung from {row(st[0]['ref'] for st in steps)}"
    return f"{head} side, {len(steps)} heights {tops}, over {row(sorted({p['foot'] for p in ps}))}"


def main():
    import sys
    import zipfile
    import bandcheck
    with zipfile.ZipFile(sys.argv[1]) as z:
        for n in z.namelist():
            name = n[5:-4]
            if not n.startswith("maps/") or sys.argv[2:] and name not in sys.argv[2:]:
                continue
            t = bandcheck.parse(bandcheck.textmap(z.read(n)))
            verts = [(v["x"], v["y"]) for v in t["vertex"]]
            for how, steps in flights(verts, t["linedef"], t["sidedef"], t["sector"]):
                print(name, told(how, steps))


if __name__ == "__main__":
    main()
