"""MAP28's dressing of parts 1 to 3 (PLAN.md, "MAP28: the dressing of parts 1 to 3 (built 2026-12-11)"): the helpers
the generators share (tools/map_return.py, map_return_hill.py, map_return_depot.py, and MAP22's corner in
tools/map_dayreturn.py). The pictures are tools/gfx_return_dress.py's (AJ28A...).

Light by lamps, in steps (glow()): a lamp's pool is a set of rings, each a feature for ajarmap.shaped carrying a note of
its own (d_g<n>), and once the room is laid every piece takes the brightest of the rings over it (lit()), so that two
pools that overlap never cut each other. The steps are small (at most 12), so that no band shows on a wall.

The door rest as a body (rest_features(), rest_controls()): MAP28's door rests (night.zs NightStand: the 13th's and the
15th's in the wing's corridor, the yard's THEN) and MAP22's corner under the fitters' tag were a rail and trestles drawn
on one flat card (AJNSTR, the night lab's) or three wall sprites (town.zs Map22Stand, gone). Now: two trestles of four
legs each (sectors, solid to the rail's top), a rail on the front legs and a head and a stretcher between each trestle's
legs (3D floors, Sector_Set3dFloor, solid: their control sectors off the map), drawn timber (AJ28ALG legs, AJ28ART the
rail's face, AJ28ARF its top and the legs' ends). It stands behind the rail's line a-b (the stand's USE line in MAP28,
unchanged), in the `depth` behind it; the strip of 2 next to the line is open, so that nothing of it is in that line's
two sectors. A door leans against the rail where it leaned against the card, its place and facing unchanged.
"""
import math

import ajarmap

# --- light in steps ---------------------------------------------------------------------------------------------------
_glows = [0]


def glow(spot, rings, box=None, eight=False):
    """Features: the rings of one lamp at `spot`, each (half-size, light), the light absolute; clipped to `box`. A
    ring is a square (half-size an int) or a rectangle given as (x1, y1, x2, y2) about nothing (absolute).
    `eight`: the squares are regular octagons (their corners cut by an even number, so that with a lamp on even
    coordinates every point of every ring, and where two lamps' rings cross, is on whole units), clipped to `box`.
    Lay them with ajarmap.shaped(..., settle=dress28.brightest)."""
    _glows[0] += 1
    key = f"d_g{_glows[0]}"
    out = []
    for r, light in rings:
        if eight and not isinstance(r, tuple):
            shape = _clip(ajarmap.octagon(spot[0] - r, spot[1] - r, spot[0] + r, spot[1] + r, 2 * round(r * 0.2929)), box)
            if shape:
                out.append((shape, {key: light}))
            continue
        if isinstance(r, tuple):
            x1, y1, x2, y2 = r
        else:
            x1, y1, x2, y2 = spot[0] - r, spot[1] - r, spot[0] + r, spot[1] + r
        if box:
            x1, y1, x2, y2 = max(x1, box[0]), max(y1, box[1]), min(x2, box[2]), min(y2, box[3])
        if x1 < x2 and y1 < y2:
            out.append(((x1, y1, x2, y2), {key: light}))
    return out


def _clip(poly, box):
    """The convex polygon `poly` inside `box` (None: all of it), or None. (Its slants run at 45 degrees: a cut along x
    or y at a whole unit meets them at whole units.)"""
    if not box:
        return poly
    for axis, edge, sign in ((0, box[0], 1), (1, box[1], 1), (0, box[2], -1), (1, box[3], -1)):
        out = []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            dp, dq = (p[axis] - edge) * sign, (q[axis] - edge) * sign
            if dp >= 0:
                out.append(p)
            if dp * dq < 0:
                num, den = dp * (q[1 - axis] - p[1 - axis]), dp - dq
                assert num % den == 0, (p, q, edge)
                v = p[1 - axis] + num // den
                out.append((edge, v) if axis == 0 else (v, edge))
        poly = [p for i, p in enumerate(out) if p != out[i - 1]]
        if len(poly) < 3:
            return None
    return poly


def fall(size, light, base, core=16, step=4):
    """The rings of an even fall of light: from `size` (half-wide, the first ring `step` over `base`) in to `core` (at
    `light`), the light `step` a ring: [(half-size, light)] for glow(). At 4 a ring no step reads from standing height
    (a pool in steps of 12 showed as its squares: "MAP28: the dressing of parts 1 to 3", left)."""
    n = max(2, round((light - base) / step))
    return [(round(size - (size - core) * k / (n - 1)), round(base + (light - base) * (k + 1) / n)) for k in range(n)]


def brightest(props):
    """A piece's properties with the notes d_g<n> settled (lit(), for one piece): ajarmap.shaped's `settle`."""
    vals = [v for k, v in props.items() if k.startswith("d_g") and isinstance(v, int)]
    out = {k: v for k, v in props.items() if not (k.startswith("d_g") and isinstance(v, int))}
    if vals:
        out["light"] = max([out["light"]] + vals)
    return out


def lit(m, first, floor_light=None):
    """Every sector made since `first`: its light the brightest of its notes d_g<n> (and its own); `floor_light`, if
    given, is the least light any of them keeps."""
    for s in m.sectors[first:]:
        vals = [v for k, v in s.items() if k.startswith("d_g") and isinstance(v, int)]
        if vals:
            s["light"] = max([s["light"]] + vals)
        if floor_light is not None:
            s["light"] = max(s["light"], floor_light)


def rings(base, steps, size, step=12):
    """`steps` rings about a lamp, the outermost `size` half-wide, each 12 brighter and 16 narrower inward (as given)."""
    return [(size - 16 * k, base + step * (k + 1)) for k in range(steps)]


# --- a room that is there already, lit again (2026-12-26, "MAP28: the walk's mends") --------------------------------------
def on_edge(poly, p):
    """Whether the point p lies on the outline of `poly`."""
    return any(min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
               and (b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0])
               for a, b in zip(poly, poly[1:] + poly[:1]))


def _within(poly, x, y):
    hit = False
    for (x1, y1), (x2, y2) in zip(poly[-1:] + poly[:-1], poly):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            hit = not hit
    return hit


class _Pieces:
    """Stands in for the map in ajarmap.shaped(): keeps the pieces."""
    def __init__(self):
        self.out = []

    def sector(self, poly, **props):
        self.out.append((poly, props["light"]))


STRIP = 16                              # the floor before a line with a special keeps one light, this deep


def relight(m, indices, zones, lamps):
    """The sectors `indices` of the map, laid already (an excerpt's), lit again: `zones` [(rectangle, light)] the least
    light in a rectangle, `lamps` [(spot, rings)] the lamps' pools (glow()'s octagons, the spots on even coordinates),
    both absolute; a piece takes the brightest over it, never less than it had. A pool stays in the zones: it reaches no
    room outside them. Each sector is cut along the rings into pieces of one light, its first piece keeping its number,
    the rest added at the end: call it once the fights are placed. Left alone: a sector with a tag or a special, one a
    line's back= names, one shut, one with slanting walls. A line with a special (a frame's mouth, a door) is not cut:
    the STRIP before it keeps one light. The pictures on the walls run on over the cuts (whole_pictures()), and a line
    faces the way it faced."""
    backs = {v.get("back") for v in m.lineprops.values() if v.get("back") is not None}
    specials = [tuple(k) for k, v in m.lineprops.items() if len(k) == 2 and v.get("special")]
    before = [list(p) for p in m.polys]
    split = {}                                             # {a sector cut: (its outline, where its new pieces begin)}
    for i in indices:
        poly, sec = m.polys[i], m.sectors[i]
        if any(p[0] != q[0] and p[1] != q[1] for p, q in zip(poly, poly[1:] + poly[:1])):
            continue
        if sec["id"] or sec["special"] or i in backs or sec["ceil"] <= sec["floor"] or sec.get("lift"):
            continue
        x1, y1, x2, y2 = min(p[0] for p in poly), min(p[1] for p in poly), max(p[0] for p in poly), max(p[1] for p in poly)
        near = [(z, li) for z, li in zones if z[0] < x2 and x1 < z[2] and z[1] < y2 and y1 < z[3]]
        if not near:
            continue
        xs, ys = {p[0] for p in poly}, {p[1] for p in poly}
        strips = []
        for p, q in specials:
            if on_edge(poly, p) and on_edge(poly, q):
                a, b, c, d = min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1])
                box = (max(x1, a - STRIP * (a == c)), max(y1, b - STRIP * (b == d)), min(x2, c + STRIP * (a == c)),
                       min(y2, d + STRIP * (b == d)))
                strips.append(box)
                xs |= {box[0], box[2]}
                ys |= {box[1], box[3]}
        for z, _ in near:                                  # (the zones' own edges: a pool ends there)
            xs |= {v for v in (z[0], z[2]) if x1 < v < x2}
            ys |= {v for v in (z[1], z[3]) if y1 < v < y2}
        xs, ys = sorted(xs), sorted(ys)
        cells = []
        for a, c in zip(xs, xs[1:]):
            for b, d in zip(ys, ys[1:]):
                if not _within(poly, (a + c) / 2, (b + d) / 2):
                    continue
                over = [li for z, li in near if z[0] <= a and c <= z[2] and z[1] <= b and d <= z[3]]
                if not over:
                    cells.append(((a, b, c, d), sec["light"], False))
                    continue
                strip = any(s[0] <= a and c <= s[2] and s[1] <= b and d <= s[3] for s in strips)
                cells.append(((a, b, c, d), max([sec["light"]] + over), not strip))
        pieces = []
        for (a, b, c, d), light, cut in cells:
            pool = [(spot, rings) for spot, rings in lamps if light < max(v for _, v in rings)
                    and any(spot[0] - r < c and a < spot[0] + r and spot[1] - r < d and b < spot[1] + r for r, _ in rings)]
            if light == sec["light"] and not any(z[0] <= a and c <= z[2] and z[1] <= b and d <= z[3] for z, _ in near):
                pool = []
            if not pool or not cut:
                for spot, rings in pool:                   # (one light: the brightest ring over its middle)
                    away = max(abs(spot[0] - (a + c) / 2), abs(spot[1] - (b + d) / 2))
                    light = max([light] + [v for r, v in rings if away <= r])
                pieces.append(([(a, b), (a, d), (c, d), (c, b)], light))
                continue
            feats = [f for spot, rings in pool for f in glow(spot, rings, (a, b, c, d), eight=True)]
            got = _Pieces()
            ajarmap.shaped(got, (a, b, c, d), feats, settle=brightest, light=light)
            pieces += got.out
        lights = {li for _, li in pieces}
        if len(lights) == 1:
            sec["light"] = lights.pop()
            continue
        split[i] = (list(poly), len(m.sectors))
        import udmf
        for k, (piece, light) in enumerate(pieces):
            piece = udmf._clockwise(list(piece))
            if k == 0:
                m.polys[i], sec["light"] = piece, light
            else:
                m.polys.append(piece)
                m.sectors.append(dict(sec, light=light))
    # Which of a two-sided line's sectors it faces is the one declared first (unless back= says): a line on the outline
    # of a sector cut above, whose front was that sector, now faces its other one where a new piece (declared last)
    # meets it: frame 131's mouth (special 130) and the waiting room's door (12) did so at the station. Each such line
    # is given back= its other sector, so that it faces the room's floor as before.
    new = {j for i, (_, c0) in split.items() for j in range(c0, len(m.sectors))} | set(split)
    for key, val in m.lineprops.items():
        if len(key) != 2:
            continue
        p, q = tuple(key)
        for i, (outline, _) in split.items():              # (the line may run along more than the one sector's side)
            for p1, q1 in ((p, q), (q, p)):
                if not runs_back(outline, p1, q1):
                    continue
                others = [j for j in range(len(before)) if j not in new and runs_back(m.polys[j], q1, p1)]
                if len(others) > 1 and not val.get("special"):
                    continue                               # (a long front over several rooms: its two sides look the same)
                assert len(others) <= 1, (key, others)
                if others and others[0] > i and val.get("back") != others[0]:
                    assert val.get("back") is None or val["back"] not in new, (key, val)
                    val["back"] = others[0]
    whole_pictures(m, [outline for outline, _ in split.values()], before)
    return split


def runs_back(poly, p, q):
    """Whether an edge of `poly` runs along a part of p-q the other way (its sector is the other side of that wall)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if any(dx * (v[1] - p[1]) != dy * (v[0] - p[0]) for v in (a, b)):
            continue
        ta, tb = (((v[0] - p[0]) * dx + (v[1] - p[1]) * dy) / (dx * dx + dy * dy) for v in (a, b))
        if tb < ta and ta > 0 and tb < 1:
            return True
    return False


def whole_pictures(m, outlines, before):
    """The walls round rooms that were cut (`outlines`: as they were before the cut; `before`: every sector's then): a
    picture that is not laid by the world (udmf's align) would begin anew at every cut, so it is laid from its wall's
    own end over all the pieces (exact)."""
    boxes = [(min(p[0] for p in poly), min(p[1] for p in poly), max(p[0] for p in poly), max(p[1] for p in poly))
             for poly in before]
    lines = [k for k in m.lineprops if len(k) == 2]
    # a piece of a wall takes the first line found that holds it (udmf's props_for): of two lines on one wall (a window in
    # a long front) the shorter must be found first, now that the window's own line is cut as well
    cut = sorted((k for k in lines if any(on_edge(o, p) and on_edge(o, q) for o in outlines for p, q in [tuple(k)])),
                 key=lambda k: math.dist(*k))
    props = {k: m.lineprops[k] for k in cut}
    props.update(m.lineprops)
    m.lineprops.clear()
    m.lineprops.update(props)
    for outline in outlines:
        for a, b in zip(outline, outline[1:] + outline[:1]):
            key = frozenset((a, b))
            for k in lines:                                # what has a picture of its own there
                if not (ajarmap._on(key, *k) or ajarmap._on(k, a, b)):
                    continue
                val = m.lineprops[k]
                own = [val[t] for t in ("mid", "lower", "upper") if val.get(t)]
                if "exact" not in val and "fit" not in val and own and not any(t in m.align for t in own):
                    val["exact"] = "lower"
            lo, hi = (min(a[0], b[0]), min(a[1], b[1])), (max(a[0], b[0]), max(a[1], b[1]))
            for j, (x1, y1, x2, y2) in enumerate(boxes):   # a step or a body on either side: its own edge, whole
                if x1 > hi[0] or x2 < lo[0] or y1 > hi[1] or y2 < lo[1] or m.sectors[j]["side"] in m.align:
                    continue
                poly = before[j]
                for p, q in zip(poly, poly[1:] + poly[:1]):
                    edge = frozenset((p, q))
                    if edge in m.lineprops or not (ajarmap._on(key, p, q) or ajarmap._on(edge, a, b)):
                        continue
                    if not any(k != j and bx1 <= max(p[0], q[0]) and min(p[0], q[0]) <= bx2 and by1 <= max(p[1], q[1])
                               and min(p[1], q[1]) <= by2 and runs_back(before[k], p, q)
                               for k, (bx1, by1, bx2, by2) in enumerate(boxes)):
                        continue                           # (the room's wall behind it: nothing on its other side)
                    there = [k for k in lines if ajarmap._on(k, p, q) or ajarmap._on(edge, *k)]
                    if not there:
                        m.line(p, q, exact="lower")
                    for k in there:                        # (a line there without a picture: the sector's own is seen)
                        if not any(m.lineprops[k].get(t) for t in ("mid", "lower", "upper", "exact", "fit")):
                            m.lineprops[k]["exact"] = "lower"


# --- the door rest ----------------------------------------------------------------------------------------------------
REST_RAIL = (52, 60)            # the rail and the trestles' heads: over the floor (under it 52: nobody walks under)
REST_STRETCHER = (22, 28)       # the stretchers between each trestle's legs
REST_LEG = 60                   # the legs, solid from the floor to the rail's top
LEG_SIDE, RAIL_FACE, STRETCHER_FACE, WOOD_END = "AJ28ALG", "AJ28ART", "AJ28ARS", "AJ28ARF"


def rest_features(a, b, depth, floor, tags, front=2):
    """The rest's body behind the rail line a-b (along x, the body to its north, +y), `depth` deep (to the wall behind):
    features for ajarmap.fitted / shaped in the same coordinates. `tags` (rail, stretcher): the sector tags of its 3D
    floors (rest_controls). The front legs under the rail's ends, the back legs against the wall; between the trestles
    behind the rail the floor as it was (shut in by the rail and the heads). `front`: the open strip before the rail
    (2: the door leaning on the rail is where it leaned on the card; MAP22's 5, where a test stands close)."""
    (x1, y0), (x2, yb) = a, b
    assert y0 == yb and x2 - x1 >= 64 and depth >= front + 13, (a, b, depth)
    rail, stretch = tags
    D = depth
    leg = dict(floor=floor + REST_LEG, side=LEG_SIDE, ftex=WOOD_END, id=0, raw={})
    f, r = front, min(6, D - front - 8)                                        # the rail's front, its depth
    feats = [((x1, y0 + f, x2, y0 + f + r), dict(id=rail))]                    # the rail, on the front legs
    for u1, u2 in ((x1 + 1, x1 + 7), (x2 - 7, x2 - 1)):                         # each trestle: its head and stretcher
        feats.append(((u1, y0 + f + r, u2, y0 + D - 6), dict(id=rail, raw=dict(moreids=str(stretch)))))
        for v1, v2 in ((f, f + r), (D - 6, D)):                                 # ... its four legs
            feats.append(((u1, y0 + v1, u2, y0 + v2), leg))
    return feats


def rest(c, a, b, depth, floor, tags, back=0, front=2, more=(), **room):
    """The rest laid in its notch (x a..b, y from the rail line `depth` deep, and `back` more behind the back legs: a
    strip of floor that keeps the wall behind in one piece, a picture on it whole) of copy c: the notch's room `room`
    (ajarmap.shaped, the notch its box) with the body's features (`more`: further ones, laid over them)."""
    box = (a[0], a[1], b[0], a[1] + depth + back)
    ajarmap.shaped(c, box, rest_features(a, b, depth, floor, tags, front) + list(more), floor=floor, **room)


def rest_controls(m, at, tags, light, floor):
    """The rest's two 3D floors (a rest on `floor`): a control sector each, 64 square, at `at` and 96 north of it (in
    the map's own coordinates), off the map (Sector_Set3dFloor(tag, solid, no light under, opaque) on its west line,
    every line dontdraw). The rail's and the heads' faces AJ28ART (the control sector's walls), the stretchers'
    AJ28ARS, top and bottom AJ28ARF."""
    for k, (tag, (lo, hi), face) in enumerate(zip(tags, (REST_RAIL, REST_STRETCHER), (RAIL_FACE, STRETCHER_FACE))):
        x, y = at[0], at[1] + 96 * k
        m.sector([(x, y), (x + 64, y), (x + 64, y + 64), (x, y + 64)], floor=floor + lo, ceil=floor + hi, light=light,
                 wall=face, ftex=WOOD_END, ctex=WOOD_END)
        m.line((x, y), (x, y + 64), special=160, args=(tag, 1, 1, 255), dontdraw=True)
        for p, q in (((x, y + 64), (x + 64, y + 64)), ((x + 64, y + 64), (x + 64, y)), ((x + 64, y), (x, y))):
            m.line(p, q, dontdraw=True)
