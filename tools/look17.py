"""MAP17's and MAP18's look board: the map's side (PLAN.md, "Look: MAP17 and MAP18, the board").

MAP17 (the goods dispatch) and MAP18 (the clock department) are two parts of one building of the
Institute and wear MAP11's look, Post Box (AJAR_INSTITUTE=3). Here each gets a look of its own, part
by part, from looks that cover both maps (so that MAP18 can be picked "as MAP17"):

  AJAR_LOOK17  for MAP17,   AJAR_LOOK18  for MAP18:
      0            the level as it is (Post Box as built; byte for byte: this module changes nothing)
      1, 2, 3      that look in every group (refused 2026-12-04: they replace the Institute's walls)
      4            "Its own things": Post Box kept, the level's own pictures and furniture in front of it
      unset, mix   the table MIX below (group -> 0..4; the game's build: 4 in every group)

A look changes textures and hangs pictures; it moves nothing. Every sector of the two maps is given
its place (PLACES17, and for MAP18 the areas of its measure, map_clockdept.W, renamed by AREA18,
with EXTRA18), each place its group (GROUPS). A look is a module, tools/gfx_look17_<n>.py, that says
for each place what its walls, floor, ceiling, step faces, furniture and pictures are (`PLACES`), and
draws them; tools/gfx_look17.py names and draws what the maps ask for. Here, at the end of each map's
generator (apply()), the map's own sectors get the look's flats, and the map's parts() is wrapped so
that every side showing one of MAP11's textures of Post Box (AJI<part>3, and the names over ways, the
door faces, MAP18's signs, MAP17's notes and MAP18's levers drawn on Post Box's walls) shows its place's
instead. What is not MAP11's (frames, far sides and their trim, glass, belts and curbs, crates, the
dispatcher's boards, the checkers' boards and lamps, the kiln and the machines, shutters, the night
rooms, the lift's buttons, the doorways' arches) is never touched, but for one thing: over the clock
tower's four fixed doorways, seen from the court, the arch's face (AJARCH, the upper) becomes the place's
"over" wall when the look has one (look 1: the tower's dial; as built it is the tower's own dial, AJCLKD3,
map_clockdept.TOWER_DIAL). The look's own pictures are hung by cutting a wall (a line split, no new sector).

A keeping look (KEEP = True in its module: look 4) keeps Post Box: where a place's spec gives no wall, floor or
ceil, those stay as built, and so do the names over ways, the door faces, the notes, the pictogram plates, the
levers and MAP11's own pictures; furniture sides and tops are redrawn only for the codes the spec lists. Its own
pictures are drawn over the wall that is cut, as built (its texture, at its height and its place along the wall:
_as_built), so that each stands on the Institute's wall as the wall around it does.
"""
import os

import gfx_look17 as GL

# group -> look: the level as built by `unset` or `mix` (0: as it is)
MIX = {
    "MAP17": dict(hall=4, press=4, kiln=4, label=4, wing=4),
    "MAP18": dict(yard=4, halls=4, ways=4, rooms=4, canteen=4, basement=4),
}
OVER = {"AJARCH"} | {f"AJCLKD{n}" for n in (1, 2, 3)}     # what is over the tower's doorways as built (the dial)
SWITCH = {"MAP17": "AJAR_LOOK17", "MAP18": "AJAR_LOOK18"}

# --- the places and the groups ------------------------------------------------------------------------
# MAP17: (place, box): a sector is in the first place whose box holds its middle
PLACES17 = [
    ("store", (-240, 128, 0, 384)),         # the store behind the hopper (and its mouth under the chute)
    ("hall", (0, 0, 640, 520)),             # the hall with the hopper (and its dispatcher's board's niche)
    ("press", (768, 0, 1600, 520)),         # the press hall, the cell
    ("kiln", (768, -448, 1600, -64)),
    ("label", (768, 576, 1600, 960)),       # labelling
    ("wing", (1728, -448, 2192, 960)),      # the dispatch wing and the bay (and the panels by the shutter)
    ("closet", (2192, -192, 2320, 0)),      # the two closets behind the panels
    ("closet", (2192, 128, 2288, 320)),
    ("way", (2192, 32, 2560, 128)),         # the way from the shutter to the night room
]
# MAP18: map_clockdept's areas (W.areas), renamed where a name is MAP17's or where several are one place
AREA18 = {"hall": "delay", "car-256": "car", "car0": "car", "car256": "car"}
EXTRA18 = [                                 # sectors in no area: (place, box), looked at before the areas
    ("cache", (2752, 1408, 2944, 1600)),    # the quick shutter's cache (map_clockdept.CACHE)
    ("sstore", (2592, 1648, 2880, 1904)),   # the steady shutter's store (STORE)
    ("hex", (5504, 3640, 5720, 3870)),      # the six-sided hall's two necks, out to its corridors
    ("hex", (6180, 3380, 6400, 3580)),
]
# MAP18: one-sided walls that are a place of their own (a wall on the box's edge, seen from the place)
LINES18 = [("tower", (3904, 2048, 4096, 2240), "court")]     # the clock tower's four faces, from the court

GROUPS = {
    "MAP17": {
        "hall": ["hall", "store"],
        "press": ["press"],
        "kiln": ["kiln"],
        "label": ["label"],
        "wing": ["wing", "closet", "way"],
    },
    "MAP18": {
        "yard": ["yard", "hut", "hutarchive", "court", "tower"],
        "halls": ["regulator", "delay", "stairhall", "foot", "flight", "head", "rotunda"],
        "ways": ["porch", "entrance", "cloak", "eastway", "ncorr", "spine", "courtway", "rotside", "stretch0", "stretch1",
                 "stretch2", "stretch3", "stretch4", "liftway", "rotway5792", "rotway6144", "gallery", "hexwest", "hexeast",
                 "car"],
        "rooms": ["nosize", "drawing", "workshop", "office0", "office1", "office2", "office3", "archive", "timekeepers",
                  "hex", "square", "orange"],
        "canteen": ["canteen", "kitchen", "steps"],
        "basement": ["cellar", "stores", "mid", "boiler", "cache", "sstore"],
    },
}
GROUP_OF = {mp: {p: g for g, ps in gs.items() for p in ps} for mp, gs in GROUPS.items()}


def looks(mapname):
    """group -> look number for this build (AJAR_LOOK17 / AJAR_LOOK18, else MIX)."""
    v = (os.environ.get(SWITCH[mapname]) or "mix").strip()
    if v == "mix":
        return dict(MIX[mapname])
    if v not in ("0", "1", "2", "3", "4"):
        raise SystemExit(f"{SWITCH[mapname]}={v}: 0, 1, 2, 3, 4 or mix")
    return {g: int(v) for g in GROUPS[mapname]}


def _inside(p, box):
    return box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]


def _in_poly(p, poly):
    n = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            n = not n
    return n


def _middle(poly):
    """A point inside the convex polygon (its vertices' mean)."""
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))


def places(m, mapname, areas=None):
    """Each sector's place (None: no place, e.g. a frame's recess, an opening's trim)."""
    out = []
    for poly in m.polys:
        c = _middle(poly)
        place = None
        boxes = PLACES17 if mapname == "MAP17" else EXTRA18
        for name, box in boxes:
            if _inside(c, box):
                place = name
                break
        if place is None and areas:
            for name, a in areas.items():
                if _in_poly(c, a["poly"]):
                    place = AREA18.get(name, name)
                    break
        out.append(place)
    return out


STATS = {}          # mapname -> the line the build prints


def _as_built(m, built, a, b, mapname, pid):
    """What the wall piece a-b (inside a one-sided line of MAP11's Post Box wall) shows as built, for a keeping look's
    picture: (texture, the picture's height, where in its 64 the texture stands at the piece's start along the line,
    the picture's first row and its rows from there to the floor). The picture texture is the wall's texture over
    and over down the piece (a whole number of times, at least the wall's height), so that, laid as the wall is
    (pegged to the ceiling, or with dontpegbottom to the floor), it shows what the wall did; the picture itself is
    drawn on the rows from the ceiling (as the wall stands under a strip of lights: `lift`) to the floor."""
    import gfx_institute as GI
    verts, lines, sides, sectors, _ = built
    for ld in lines:
        if "sideback" in ld:
            continue
        p, q = verts[ld["v1"]], verts[ld["v2"]]
        dx, dy = q[0] - p[0], q[1] - p[1]
        n2 = dx * dx + dy * dy
        if any(dx * (v[1] - p[1]) - dy * (v[0] - p[0]) for v in (a, b)):
            continue
        t = sorted(((v[0] - p[0]) * dx + (v[1] - p[1]) * dy) / n2 for v in (a, b))
        if not (t[0] >= 0 and t[1] <= 1):
            continue
        sd = sides[ld["sidefront"]]
        tex = sd.get("texturemiddle", "")
        c = GL.code(tex, tex[-1:] if tex[-1:].isdigit() else "x")
        if c not in GL.WALLS or tex not in m.align:
            raise SystemExit(f"{mapname}'s look: the picture {pid!r} at {a}-{b} is not on a wall of MAP11's ({tex})")
        th = GI.HEIGHT.get(c, 256)
        s = m.sectors[sd["sector"]]
        start = min((a, b), key=lambda v: (v[0] - p[0]) * dx + (v[1] - p[1]) * dy)
        end = b if start == a else a
        u = (start[0] if end[0] > start[0] else -start[0]) if start[1] == end[1] else \
            (start[1] if end[1] > start[1] else -start[1])
        high = s["ceil"] - s["floor"]
        ph = th * -(-high // th)
        if ld.get("dontpegbottom"):
            return tex, ph, u % 64, ph - high, high
        return tex, ph, u % 64, 0, high - s["lift"]
    raise SystemExit(f"{mapname}'s look: no one-sided wall holds the picture {pid!r} at {a}-{b}")


def apply(m, mapname, *, institute_look, notes=None, plates=None, areas=None):
    """Dress the map `m` (MAP17's or MAP18's) in the looks its groups are given. With every group 0,
    nothing is done (and nothing is drawn)."""
    lk = looks(mapname)
    per = ", ".join(f"{g} {lk[g]}" for g in GROUPS[mapname])
    if not any(lk.values()):
        STATS[mapname] = f"{mapname}'s look: {per} (as built: nothing dressed)"
        print("    " + STATS[mapname])
        return
    if institute_look not in (1, 2, 3):
        raise SystemExit(f"{SWITCH[mapname]}: the looks dress MAP11's look; AJAR_INSTITUTE={institute_look} has none")
    where = places(m, mapname, areas)
    group_of = GROUP_OF[mapname]
    look_of = [lk[group_of[p]] if p else 0 for p in where]
    names = GL.Names(mapname, institute_look, notes or {}, plates or {})
    # the place's wall height: the room's own (its floor to its ceiling, the lights' strips not counted), the
    # most of its floor by area
    heights = {}
    for i, s in enumerate(m.sectors):
        p = where[i]
        if p and GL.code(s["ftex"], institute_look, "F"):
            poly = m.polys[i]
            area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2
            h = s["ceil"] - s["floor"] - s["lift"]
            heights.setdefault(p, {}).setdefault(h, 0)
            heights[p][h] += area
    H = {p: max(sorted(hs.items()), key=lambda kv: kv[1])[0] for p, hs in heights.items()}
    # the look's own pictures, hung where it says (a line split)
    hung = 0
    built = None
    for n in sorted(set(look_of) - {0}):
        mod = GL.look(n)
        for a, b, pid, place in mod.HANG.get(mapname, ()):
            if lk[group_of[place]] != n:
                continue
            w = abs(a[0] - b[0]) + abs(a[1] - b[1])
            if getattr(mod, "KEEP", False):
                built = built or m.parts()             # (before any cut of the look's)
                name = names.picture_on(n, pid, w, *_as_built(m, built, a, b, mapname, pid))
            else:
                name = names.picture(n, mod, place, H[place], pid, w)
            m.cut(a, b)
            m.line(a, b, mid=name, exact=True)
            hung += 1
    # flats
    dressed = 0
    for i, s in enumerate(m.sectors):
        n, p = look_of[i], where[i]
        if not n:
            continue
        mod = GL.look(n)
        changed = False
        for k in ("ftex", "ctex"):
            new = names.flat(n, mod, p, s[k], ceiling=k == "ctex")
            if new:
                s[k] = new
                changed = True
        dressed += changed
    # walls: every side, by the place of its own sector
    line_places = LINES18 if mapname == "MAP18" else []
    orig = m.parts
    frozen = (len(m.sectors), len(m.things), len(m.lineprops), len(m.cuts))

    def convert():
        verts, lines, sides, sectors, things = orig()
        for ld in lines:
            for k in ("sidefront", "sideback"):
                if k not in ld:
                    continue
                sd = sides[ld[k]]
                si = sd["sector"]
                n, p = look_of[si], where[si]
                if not n:
                    continue
                h = H[p]
                a, b = verts[ld["v1"]], verts[ld["v2"]]
                mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                over = None
                for lp, box, of in line_places:
                    if p == of and _inside(mid, box) and lk[group_of[lp]] == n:
                        if "sideback" not in ld:
                            p = lp                   # the tower's own walls
                        elif mid[0] in (box[0], box[2]) or mid[1] in (box[1], box[3]):
                            over = lp                # the mouths of its doorways (on its faces): what is over them
                        break
                mod = GL.look(n)
                if over and sd.get("texturetop") in OVER and GL._spec(mod, over).get("over"):
                    sd["texturetop"] = GL._name(n, "W", (GL._spec(mod, over)["over"], h))
                    ld["dontpegtop"] = True
                    continue
                for part in ("top", "middle", "bottom"):
                    t = sd.get("texture" + part)
                    if not t:
                        continue
                    new, wall = names.side(n, mod, p, h, t, part, unpegged=bool(ld.get("dontpegbottom")))
                    if new:
                        sd["texture" + part] = new
                        if part == "top" and wall and not ld.get("dontpegtop"):
                            ld["dontpegtop"] = True          # a room's wall over a lower ceiling: laid from its own ceiling
        return verts, lines, sides, sectors, things

    cache = convert()
    import copy

    def parts():
        assert (len(m.sectors), len(m.things), len(m.lineprops), len(m.cuts)) == frozen, \
            f"{mapname} changed after its look was put on (look17.apply must come last)"
        return copy.deepcopy(cache)
    m.parts = parts
    names.check()
    STATS[mapname] = f"{mapname}'s look: {per}; {dressed} sectors dressed, {hung} pictures of its own"
    print("    " + STATS[mapname])
