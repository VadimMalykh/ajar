"""The clock department's test frame in the machine hall, west of Machine 7 (Vadim, 2026-12-23; PLAN.md, "MAP21: the
forty-year door in a test frame, a rough version" and "The test frame in MAP25 and MAP28 (the second stage)"): the
stand and its wreck, laid by the three maps that have the hall: tools/map_longrun.py (MAP21: the 14th's evening and
forty years on), tools/map_opendoor_machine.py (MAP25: the 15th, THEN; AFTER) and tools/map_return.py (MAP28: the held
15th; AFTER; none on the 13th, it was set up on the 14th).

Every number is the hall's own (its south-west corner (0, 0): MAP21's), laid by a post21.Spot as post21's pieces are.
The stand: free-standing on the hall's west floor, its mouth to the south as the machine's. A body of timber: two posts
and a lintel on feet, boarded in behind (the space behind the portal line that lets things through it), propped to the
ceiling over the mouth (the mouth's sector ends at the frame's head, so what is over it is a face up to the ceiling).
The frame in it is each map's own. The pictures: tools/gfx_testframe21.py ("N": forty years on, "R": eighty, in the open).
"""
import ajarmap
from post21 import MAP21, OVER
from udmf import rect

TF, TF_STUB = (224, 352, 288), 32                       # the mouth: x1, y, x2; the stub's depth
_x1, _y, _x2 = TF
_yb = _y + ajarmap.DEPTH + TF_STUB                      # the end of the stub, 400
FOOT = (_x1 - 16, _y - 24, _x2 + 16, _yb + 32)          # all it stands on: x 208..304, y 328..432
EMPTY = 172                                             # the frame's line id on the 15th, where it stands empty with no
                                                        # twin (MAP25 THEN, MAP28 SIDE; MAP21's pair is 102 / 122)
MOUTH = ((_x1, _y), (_x2, _y), (0, 1))


def stand(old=False, z=0):
    """The test frame's body in the hall (features for fit()), at one time, on a floor at z."""
    s = "N" if old else ""
    post = dict(floor=z + 144, side="AJ21TP" + s, ftex="AJ21TW" + s)
    board = dict(floor=z + 104, side="AJ21TS" + s, ftex="AJ21TW" + s)
    foot = dict(floor=z + 6, side="AJ21TW" + s, ftex="AJ21TW" + s)
    return ([((x, y, x + 16, y + 24), foot) for x in (_x1 - 16, _x2) for y in (_y - 24, _yb + 8)]
            + [((_x1 - 12, _y + 16, _x1, _yb), board), ((_x2, _y + 16, _x2 + 12, _yb), board)]
            + [((x, _y, x + 16, _y + 16), post) for x in (_x1 - 16, _x2)]
            + [((_x1 - 16, _yb, _x2 + 16, _yb + 8), post), ((_x1, _y, _x2, _yb), None)])


def faces(c, at=MAP21, old=False):
    """The faces over its mouth up to the ceiling (THEN the plate and the paper tag) and its back, in the copy c."""
    s, p = "N" if old else "", at.p
    c.line(p((_x1, _y)), p((_x2, _y)), upper="AJ21TF" + s, exact=True, **OVER)
    c.line(p((_x1, _yb)), p((_x2, _yb)), upper="AJ21TC" + s, exact=True, **OVER)
    for x in (_x1, _x2):
        for y1, y2 in ((_y, _y + 16), (_y + 16, _yb)):
            c.line(p((x, y1)), p((x, y2)), upper="AJ21TC" + s, **OVER)
    c.line(p((_x1 - 16, _yb + 8)), p((_x2 + 16, _yb + 8)), lower="AJ21TB" + s, exact="lower")     # TEST FRAME


# --- the wreck, eighty years on (MAP25 and MAP28 AFTER, the same in both) ---------------------------------------------
# The west front post still stands, broken off at two thirds; the east one snapped at its foot and lies back across the
# frame's floor, the lintel lies along the front feet with the plate on its face; the boards are a rotted heap, what is
# left of the west side's still nailed to the post. Everything but the post and those boards is under a step (24).
# (shape, height, side, the grain's direction or None: not a timber). Convex, whole numbers, later ones over earlier.
LINTEL = [(210, 332), (298, 340), (297, 354), (209, 346)]
FALLEN = [(282, 360), (290, 368), (228, 428), (220, 420)]
_SIDE, _LONG, _POST = "AJ21TWR", "AJ21TLR", "AJ21TPR"
WRECK = [(rect(*r), 5, _LONG, (0, 1)) for r in ((208, 328, 224, 352), (288, 328, 304, 352), (208, 408, 224, 432),
                                                         (288, 408, 304, 432))]                         # the feet
WRECK += [([(226, 368), (238, 364), (250, 412), (238, 415)], 4, _LONG, (12, 47)),                      # the boards
          ([(258, 358), (270, 356), (278, 404), (266, 406)], 7, _LONG, (8, 48)),
          ([(226, 376), (230, 365), (284, 384), (280, 395)], 9, _LONG, (54, 19)),
          ([(248, 406), (296, 392), (300, 404), (252, 418)], 6, _LONG, (48, -14)),
          ([(230, 420), (286, 414), (287, 424), (231, 430)], 10, _LONG, (56, -6)),
          (FALLEN, 13, _LONG, (62, -60)), (LINTEL, 17, _LONG, (88, 8))]
WRECK += [(rect(x, y, x + 8, y + 8), h, _POST, None)                                            # the stump
          for x, y, h in ((288, 352, 22), (296, 352, 15), (288, 360, 13), (296, 360, 20))]
WRECK += [(rect(x, y, x + 4, y + 8), h, _POST, None) for x, y, h in                             # the post
          ((208, 352, 92), (212, 352, 105), (216, 352, 112), (220, 352, 97),
           (208, 360, 84), (212, 360, 99), (216, 360, 108), (220, 360, 88))]
WRECK += [(rect(212, 368, 220, 384), 58, _SIDE, None), (rect(212, 384, 220, 393), 31, _SIDE, None)]
WEST_POST = (208, 352)
assert all(FOOT[0] <= x <= FOOT[2] and FOOT[1] <= y <= FOOT[3] for shape, *_ in WRECK for x, y in shape)


def pieces(box, feats):
    """The box cut by the convex shapes `feats` [(shape, props)], later ones over earlier: [(polygon, props or None)].
    A shape cuts only the pieces it lies in, and exactly (Fractions): ajarmap.shaped() lays a grid over the whole box."""
    out = [(rect(*box), None)]
    for shape, props in feats:
        inner = tuple(sum(v) / len(shape) for v in zip(*shape))
        new = []
        for poly, had in out:
            rest, cut = poly, []
            for a, b in zip(shape, shape[1:] + shape[:1]):
                keep = None
                for h in ajarmap._halves(rest, a, b):
                    if _same_side(h, inner, a, b):
                        keep = h
                    else:
                        cut.append((h, had))
                rest = keep
                if rest is None:
                    break
            new += [(poly, had)] if rest is None else cut + [(rest, props)]
        out = new
    return out


def _same_side(poly, q, a, b):
    def s(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    return sum(s(p) for p in poly) * s(q) > 0


def hole():
    """The place of the wreck in the hall (a feature for fit()): wreck() lays it all, the floor round it too."""
    return FOOT, None


def wreck(c, at, under, **hall):
    """The wreck in the copy c; `hall`: what fit() lays the hall's bare floor with (floor, ceil, wall, ftex,
    ctex...); `under`: the hall's features that run on beneath it (the cable ducts: (box, changes))."""
    from math import atan2, degrees
    z = hall["floor"]
    feats = []
    for (x1, y1, x2, y2), change in under:
        x1, y1, x2, y2 = max(x1, FOOT[0]), max(y1, FOOT[1]), min(x2, FOOT[2]), min(y2, FOOT[3])
        if x1 < x2 and y1 < y2:
            feats.append((rect(x1, y1, x2, y2), dict(change)))
    for shape, h, side, grain in WRECK:
        k = dict(floor=z + h, side=side, ftex="AJ21TGR")
        if grain:                                       # the flat's grain runs east; turned along the timber
            k["turn"] = round(-degrees(atan2(grain[1], grain[0])) % 180, 2)
        feats.append((shape, k))
    for poly, k in pieces(FOOT, feats):
        k = dict(k or {})
        turn = k.pop("turn", None)
        c.sector([at.p(p) for p in poly], **dict(hall, **k), **({"raw": {"rotationfloor": float(turn)}} if turn else {}))
    c.line(at.p(LINTEL[0]), at.p(LINTEL[1]), lower="AJ21TFR", exact="lower")      # the plate TEST FRAME, to the south
    x, y = WEST_POST
    for a, b in (((x, y), (x + 16, y)), ((x, y + 16), (x + 16, y + 16)), ((x, y), (x, y + 16)), ((x + 16, y), (x + 16, y + 16))):
        c.line(at.p(a), at.p(b), lower=_POST, exact="lower")                      # one timber round its splinters
