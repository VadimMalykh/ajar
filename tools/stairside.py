"""The open side of a flight of steps is one wall (task stair-sides, 2026-12-25).

Vadim, on MAP28's court steps: "There're a lot of stairs across all maps like this ... I mean decoration of it's
side". The wall under a step (a two-sided line's lower texture) hangs from that step's own top, so along a flight's open
side every step began the picture again: its trim and courses stood at another height on each, little staggered ledges,
the side read as stacked blocks. level() lays the picture by height along the whole flight, from its highest step or
landing down (that one keeps what it shows), so that the courses run level through it and the steps only cut the wall.
The fronts of the steps are other lines and are not touched.

A picture with a band along its top (a cap: the tread's edge, a nosing) is named in CAPS (task stair-caps, 2026-12-26):
laid level alone it showed its band on the side at the top step only, while each step's front has it, so the band
stopped at the step's outer corner. Along a flight's side every lower step gets a picture made from it: the cap on the
step's own top edge, below it what the level run shows there. The picture's name says how it is made (cap_name), so the
builds make the ones the written maps name (cap_pictures: tools/build_gen.py, tools/classic.py), and nothing is kept
between the two. A flight its generator has laid level itself (MAP25's long stair, lower-unpegged) gets the caps too.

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
import re

RISE = (4, 24)          # a step's height
TREAD = 16              # and its depth, at the least (rubble and broken walls go in smaller pieces)

# The pictures with a band along their top that is a step's edge: name: (its rows, the picture's height). Not a course's
# joint in masonry or boards' and panels' edges where the wall only goes on. New ones at the end: a picture's place here is
# in the names of what is made from it.
CAPS = {
    "AJ6XP": (4, 64),       # the museum's stone (MAP06, MAP07, MAP28): a light edge, a dark line under it
    "AJ8PL3": (4, 64),      # the shopping centre's stone, night (MAP08): the same
    "AJISR3": (4, 64),      # the Institute's riser, look 3 (MAP19's dais): its nosing
    "AJILA2": (4, 256),     # the apparatus rooms' tiles, look 2 (MAP24's THEN, MAP25's): the metal strip over them
    "AJILB2": (6, 256),     # the lobby's boards, look 2 (the classic package's PIECE): the same
    "AJWOOD": (2, 64),      # boards (MAP25's stage): their dark edge
}
CAP_ROWS = 64               # a made picture is a multiple of this high
_CAP_NAME = re.compile(r"AJ_([A-Z])(\d{3})([1-9])")


def cap_name(tex, d, h):
    """The picture of a side `h` high whose top lies `d` under its flight's: `tex`'s cap, and under it `tex` from row d on."""
    return f"AJ_{chr(65 + list(CAPS).index(tex))}{d % CAPS[tex][1]:03d}{max(1, math.ceil(h / CAP_ROWS))}"


def cap_of(name):
    """(the picture, d, rows) of a cap_name(), or None."""
    k = _CAP_NAME.fullmatch(name)
    return k and (list(CAPS)[ord(k[1]) - 65], int(k[2]), int(k[3]) * CAP_ROWS)


def cap_names(text):
    """The made pictures a map (its TEXTMAP or wad, bytes) names."""
    return {k[1].decode() for k in re.finditer(b'"(' + _CAP_NAME.pattern.encode() + b')"', text)}


def cap_pictures(names, picture):
    """{name: Img}: the made pictures `names`. picture(tex) is the picture `tex`, an Img."""
    import gfx
    out = {}
    for name in sorted(names):
        tex, d, rows = cap_of(name)
        src, (cap, high) = picture(tex), CAPS[tex]
        if src.h != high:
            raise SystemExit(f"tools/stairside.py CAPS: {tex} is {src.h} high, not {high}")
        im = gfx.Img(src.w, rows)
        for y in range(rows):
            at = y if y < cap else (y + d) % high
            im.px[y * src.w:(y + 1) * src.w] = [list(p) for p in src.px[at * src.w:(at + 1) * src.w]]
        out[name] = im
    return out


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
            made = cap_of(tex)
            if made:                            # it shows what its picture shows laid d higher
                tex = made[0]
                ref += made[1]
            ref += sd.get("offsety_" + part, 0) + sd.get("offsety", 0)
            n = math.dist(a, b)
            out.append(dict(a=a, b=b, dir=(round((b[0] - a[0]) / n, 4), round((b[1] - a[1]) / n, 4)), tex=tex, part=part,
                            top=top, foot=foot, own=own, ref=ref, scaled="scaley_" + part in sd, made=bool(made), side=sd, line=li))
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
    "caps" (level, with the picture's cap on every step), "laid" (somebody has laid it) or "own" (named in own_sides)."""
    out = []
    for run in _chains(_pieces(verts, lines, sides, sectors)):
        for steps in _flights(run):
            ps = [p for st in steps for p in st]
            if any(_kept(p, own_sides) for p in ps):
                how = "own"
            elif any(p["made"] for p in ps):
                how = "caps" if len({p["ref"] % CAPS[p["tex"]][1] for p in ps}) == 1 else "laid"
            elif len({p["ref"] for p in ps}) == 1:
                how = "level"
            elif any(p["scaled"] or abs(p["ref"] - p["own"]) > 0.01 for p in ps):
                how = "laid"
            else:
                how = "hung"
            out.append((how, steps))
    return out


def level(verts, lines, sides, sectors, own_sides=()):
    """Lays the pictures of the sides (dicts, changed in place) by height along each flight; a picture of CAPS keeps its
    cap on every step (a made picture, hung from the step's top as the one it takes the place of). Returns the flights laid."""
    laid = []
    for how, steps in flights(verts, lines, sides, sectors, own_sides):
        ps = [p for st in steps for p in st]
        top = max(steps, key=lambda st: st[0]["top"])[0]["ref"]
        cap = ps[0]["tex"] in CAPS and ps[0]["part"] == "bottom" and not any(p["scaled"] for p in ps)
        if how != "hung" and not (how == "level" and cap):      # (level already, by its generator: the caps alone)
            continue
        for p in ps:
            to = top                            # the height its picture is to begin at
            if cap and (top - p["own"]) % CAPS[p["tex"]][1]:
                p["side"]["texturebottom"] = cap_name(p["tex"], int(top - p["own"]), p["top"] - p["foot"])
                to = p["own"]
            if p["ref"] != to:
                key = "offsety_" + p["part"]
                p["side"][key] = float(p["side"].get(key, 0.0) + to - p["ref"])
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
