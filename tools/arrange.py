"""Polygons laid over one another, as sectors: the planar arrangement of a set of segments (crates' outlines, a
region's edges, lines a later state must cut along), its faces as simple polygons that share their edges exactly.

  faces(segments) -> [polygon, ...], each a list of points (floats, the same float wherever two faces meet), the
                     region's outer face left out; every face counter-clockwise (y up).
  inside(p, poly)  -> whether point p lies inside the polygon (any simple polygon, either way round).
  probe(poly)      -> points just inside the face, one by each of its edges (to ask what covers it).

Intersections are found exactly (fractions), so a point where two outlines cross is the same point in both, and
no face is thinner than what the segments make. A part of the drawing not joined to the rest (a crate standing
alone in the middle) is joined to it by a line along x through it, out to the drawing's edges, so that no face has
a hole; the ends of that line outside the drawing are loose and dropped.
Used by tools/heap21.py (MAP21's heap of crates)."""
from fractions import Fraction as Fr
import math


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _meet(p, q, r, s):
    """Where segment p-q meets segment r-s: a list of points (none, one, or the two ends of a shared stretch)."""
    d1 = (q[0] - p[0], q[1] - p[1])
    d2 = (s[0] - r[0], s[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if den == 0:
        if _cross(p, q, r) != 0:
            return []
        # collinear: the ends of each that lie on the other
        out = []
        for a, (b, c) in ((r, (p, q)), (s, (p, q)), (p, (r, s)), (q, (r, s))):
            if min(b[0], c[0]) <= a[0] <= max(b[0], c[0]) and min(b[1], c[1]) <= a[1] <= max(b[1], c[1]):
                out.append(a)
        return out
    t = Fr((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0], den)
    u = Fr((r[0] - p[0]) * d1[1] - (r[1] - p[1]) * d1[0], den)
    if 0 <= t <= 1 and 0 <= u <= 1:
        return [(p[0] + t * d1[0], p[1] + t * d1[1])]
    return []


def _proper(p, q, r, s):
    """Whether segments p-q and r-s cross anywhere but at a shared end."""
    pts = _meet(p, q, r, s)
    return any(x not in (p, q) or x not in (r, s) for x in pts)


def faces(segments):
    segs = [(tuple(map(Fr, a)), tuple(map(Fr, b))) for a, b in segments if tuple(a) != tuple(b)]
    while True:
        on = [set([a, b]) for a, b in segs]
        for i in range(len(segs)):
            for j in range(i + 1, len(segs)):
                for x in _meet(*segs[i], *segs[j]):
                    on[i].add(x)
                    on[j].add(x)
        edges = set()
        for (a, b), pts in zip(segs, on):
            d = (b[0] - a[0], b[1] - a[1])
            ordered = sorted(pts, key=lambda x: (x[0] - a[0]) * d[0] + (x[1] - a[1]) * d[1])
            for u, v in zip(ordered, ordered[1:]):
                if u != v:
                    edges.add((min(u, v), max(u, v)))
        nb = {}
        for u, v in edges:
            nb.setdefault(u, set()).add(v)
            nb.setdefault(v, set()).add(u)
        # loose ends (an outline that stops) make no face: off with them
        loose = [v for v in nb if len(nb[v]) < 2]
        while loose:
            v = loose.pop()
            for w in nb.pop(v, ()):
                nb[w].discard(v)
                if len(nb[w]) < 2:
                    loose.append(w)
        # the parts (a part standing alone is joined to the rest below)
        comp, parts = {}, []
        for v in nb:
            if v in comp:
                continue
            todo, part = [v], []
            comp[v] = len(parts)
            while todo:
                x = todo.pop()
                part.append(x)
                for y in nb[x]:
                    if y not in comp:
                        comp[y] = len(parts)
                        todo.append(y)
            parts.append(part)
        if len(parts) <= 1:
            break
        # a part standing alone: a line along x through its lowest point, out to the drawing's edges both ways,
        # splits the face around it in two (one segment to it would leave a slit, the face's edge run both ways)
        parts.sort(key=len, reverse=True)
        lone = min(parts[1], key=lambda v: (v[1], v[0]))
        xs = [v[0] for v in nb]
        segs.append(((min(xs) - 1, lone[1]), (max(xs) + 1, lone[1])))
    # the faces: walk each edge with the face on its left, turning as far right as can be at each point
    order = {v: sorted(ws, key=lambda w: math.atan2(w[1] - v[1], w[0] - v[0])) for v, ws in nb.items()}
    seen, out = set(), []
    for u in nb:
        for v in nb[u]:
            if (u, v) in seen:
                continue
            cyc, a, b = [], u, v
            while (a, b) not in seen:
                seen.add((a, b))
                cyc.append(a)
                ws = order[b]
                k = ws.index(a)
                a, b = b, ws[k - 1]                     # the next one clockwise from where we came from
            area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(cyc, cyc[1:] + cyc[:1]))
            if area > 0:
                out.append([(float(x), float(y)) for x, y in cyc])
    return out


def inside(p, poly):
    x, y = p
    n, ins = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            ins = not ins
    return ins


def probe(poly, d=0.75):
    """Points d inside a counter-clockwise face, one beside the middle of each of its edges longer than 2 d."""
    out = []
    if d > 0.05 and not any(math.dist(a, b) > 2 * d for a, b in zip(poly, poly[1:] + poly[:1])):
        return probe(poly, d / 4)
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        ln = math.hypot(x2 - x1, y2 - y1)
        if ln <= 2 * d:
            continue
        out.append(((x1 + x2) / 2 - (y2 - y1) / ln * d, (y1 + y2) / 2 + (x2 - x1) / ln * d))
    return out


def area(poly):
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1])) / 2
