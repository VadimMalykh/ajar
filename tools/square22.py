"""The square with the bus is one place (PLAN.md, "The square with the bus is one place: the reference, and what each
map is brought to", 2026-12-13; task square-now): what MAP22's square (tools/map_dayreturn.py, both times) and MAP10's
(tools/map_hinges10.py, NOW) share, in MAP22's NOW coordinates (the bus's south-west corner at (-400, 0), the square's
south fence at y -640). Every function takes the map `m` and a copy `cp` of the place: an object with dx, dy, P(p) (a
point in NOW's coordinates put at the copy's), sector(), line(), cut(), thing() taking NOW's coordinates
(map_dayreturn.At; Here below for a map with one copy at (0, 0)).
"""
from udmf import _clockwise, rect


class Here:
    """The place at the map's own coordinates (MAP10): cp for the functions here."""

    def __init__(self, m, dx=0, dy=0):
        self.m, self.dx, self.dy = m, dx, dy

    def P(self, p):
        return (p[0] + self.dx, p[1] + self.dy)

    def sector(self, poly, **k):
        return self.m.sector([self.P(p) for p in poly], **k)

    def line(self, a, b, **k):
        self.m.line(self.P(a), self.P(b), **k)

    def cut(self, *pts):
        self.m.cut(*(self.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        self.m.thing(x + self.dx, y + self.dy, type, **k)


# =================================================================================================================
# THE BENCHES: every bench a body (PLAN.md, the reference's changes: "Every bench is a body as MAP30's lane benches are
# (seat 16, ends 28, back 44; tools/map_asyouwere.py), not a slab 16 high"). Each faces the bus: the two in the square
# (south of the bus) their backs along their south edge, the two in the lane (north of it) along their north edge
# =================================================================================================================
BENCHES = [((-192, -400, -64, -368), "S"), ((64, -400, 192, -368), "S"),       # in the square, facing the bus
           ((-192, 304, -64, 336), "N"), ((64, 304, 192, 336), "N")]           # in the lane, facing the bus
SEAT_H, END_H, BACK_H, BACK_D, END_W = 16, 28, 44, 8, 8


def bench_parts(box, back):
    """The four parts of a bench in `box` with its back along side `back` ("N" or "S"): (rect, floor)."""
    x1, y1, x2, y2 = box
    if back == "S":
        return [((x1, y1, x2, y1 + BACK_D), BACK_H), ((x1 + END_W, y1 + BACK_D, x2 - END_W, y2), SEAT_H),
                ((x1, y1 + BACK_D, x1 + END_W, y2), END_H), ((x2 - END_W, y1 + BACK_D, x2, y2), END_H)]
    return [((x1, y2 - BACK_D, x2, y2), BACK_H), ((x1 + END_W, y1, x2 - END_W, y2 - BACK_D), SEAT_H),
            ((x1, y1, x1 + END_W, y2 - BACK_D), END_H), ((x2 - END_W, y1, x2, y2 - BACK_D), END_H)]


def bench_bodies(m, cp, side=None):
    """Each bench of BENCHES at the copy cp, laid as a slab (a sector exactly its box), made a body: the slab's sector
    becomes its back, and the seat and the two ends are added; each part keeps the slab's properties but its floor
    (and its sides `side`, when given: THEN's look names its picture itself)."""
    boxes = {}
    for i, poly in enumerate(m.polys):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        if len(poly) == 4:
            boxes[(min(xs), min(ys), max(xs), max(ys))] = i
    for box, back in BENCHES:
        x1, y1 = cp.P(box[:2])
        x2, y2 = cp.P(box[2:])
        i = boxes.get((x1, y1, x2, y2))
        assert i is not None and m.sectors[i]["floor"] == SEAT_H, f"no bench's slab at {box} (+{cp.dx}, {cp.dy})"
        base = dict(m.sectors[i])
        if side:
            base["side"] = side
        for k, ((a, b, c, d), floor) in enumerate(bench_parts((x1, y1, x2, y2), back)):
            poly = _clockwise([tuple(v) for v in rect(a, b, c, d)])
            props = dict(base, floor=floor)
            if k == 0:
                m.polys[i], m.sectors[i] = poly, props
            else:
                m.polys.append(poly)
                m.sectors.append(props)
