"""The square with the bus is one place (PLAN.md, "The square with the bus is one place: the reference, and what each
map is brought to", 2026-12-13; task square-now): what MAP22's square (tools/map_dayreturn.py, both times) and MAP10's
(tools/map_hinges10.py, NOW) share, in MAP22's NOW coordinates (the bus's south-west corner at (-400, 0), the square's
south fence at y -640). Every function takes the map `m` and a copy `cp` of the place: an object with dx, dy, P(p) (a
point in NOW's coordinates put at the copy's), sector(), line(), cut(), thing() taking NOW's coordinates
(map_dayreturn.At; Here below for a map with one copy at (0, 0)).
"""
import re

from udmf import _clockwise, rect

# =================================================================================================================
# THE TABLE: THEN -> NOW (task square-now, 2026-12-13; PLAN.md, "The square NOW: the same place forty years on"). The
# reference's area (MAP22's square THEN) wall for wall and thing for thing forty years on: each picture THEN and the
# picture NOW wears in its place. For the other maps' builders (MAP28, MAP29, MAP30) and tools/squarecheck.py: import
# square22 (it imports nothing of a map). A THEN name here is as the built map writes it: MAP22's look THEN (look22's
# slots, AJJ<look><slot><n>: now_of() reads any look and any n), the new bus's livery E, the depot's AJBD?0, and the
# pictures named outright. Where NOW has more than one picture for one THEN picture, all are given, the plain one first,
# and PIECES says where each other one stands.
# =================================================================================================================
TABLE = [   # (what, THEN, NOW (one or more), where NOW's comes from)
    # --- the square's own walls and floors: MAP22's look THEN (tools/look22.py, gfx_look22_1.py: forty years younger),
    # NOW MAP10's square (tools/gfx_square.py), as MAP10 and MAP22 NOW wear it
    ("the fence's panels (every panel whole THEN)", "slot QF", ("AJQF", "AJQFA", "AJQFB"),
     "gfx_square: NOW's panels, a poster's remains (AJQFA) and a corner knocked out (AJQFB) at PIECES"),
    ("the museum's side of the square, its porch's walls", "slot MS", ("AJQM", "AJQMP"), "gfx_square"),
    ("the museum's side with a window", "slot MW", ("AJQMA",), "gfx_square"),
    ("a bench's side", "slot BE", ("AJQBE",), "gfx_square (as MAP30 NOW's lane benches)"),
    ("the museum's canopy's edge (MUSEUM)", "slot MF", ("AJQMF",), "gfx_square"),
    ("the shelter's sheet steel", "slot SS", ("AJQS",), "gfx_square"),
    ("the kiosk's front", "slot KS", ("AJQK",), "gfx_square"),
    ("the shelter's canopy's edge (BUS STOP)", "slot SF", ("AJQSF",), "gfx_square"),
    ("the kiosk's canopy's edge (PRESS)", "slot KF", ("AJQKF",), "gfx_square"),
    ("the depot's brick under its porch", "slot DB", ("AJQB",), "gfx_square"),
    ("the depot's porch's edge (DEPOT)", "slot DF", ("AJQDF",), "gfx_square"),
    ("the first-aid post's shutter box and plate FIRST AID", "slot FQ", ("AJ22FQN",), "gfx_dayreturn (MAP22 NOW's)"),
    ("the first-aid post's handle", "slot HQ", ("AJ22HQN",), "gfx_dayreturn (MAP22 NOW's)"),
    ("the kiosk's shutter's handle, KIOSK", "slot KL", ("AJ22KLN",), "gfx_dayreturn (MAP22 NOW's)"),
    ("asphalt (the square, the lane, the pockets; the High Street's carriageway)", "flat AS", ("AJQAS",),
     "gfx_square"),
    ("paving slabs (the stop's strips, the shelter; the forecourt, the pavements)", "flat PV", ("AJQPV",), "gfx_square"),
    ("a bench's top", "flat BE", ("AJQBE",), "gfx_square"),
    ("under a canopy, and every house's soffit over its foot", "flat SC", ("AJQSC",), "gfx_square"),
    # --- what hangs on the walls THEN (look22's pictures, AJJ<look>P<nn>): NOW what is left
    ("the notice on the square's south fence (x -192..-128)", "AJJ1P00", ("AJQFA",), "MAP22 NOW's poster piece"),
    ("the bill on the lane's north fence (x -448..-384)", "AJJ1P01", ("AJQFA",), "MAP22 NOW's poster piece"),
    ("the hotel's bill on the lane's north fence (x 256..320)", "AJJ1P02", ("AJQFA",), "MAP22 NOW's poster piece"),
    ("the museum's bill on the east pocket's end (x 640, y 64..128)", "AJJ1P03", ("AJQFA",), "MAP22 NOW's poster piece"),
    ("the kiosk's paper on its shut front (x -384..-320)", "AJJ1P07", ("AJQK",), "the kiosk's front, bare"),
    ("the shelter's timetable (MAP28's sheet, x 448..512 of its back wall)", "AJ28DT2", ("AJQSA",),
     "gfx_square: the stop's sign, what is left NOW"),
    # --- MAP22's own fixtures (tools/gfx_dayreturn.py: each THEN and forty years on)
    ("the gateway's stone piers (no lintel at either time)", "AJ22GP", ("AJ22GPN",), "gfx_dayreturn"),
    ("the depot's bus gate's leaf", "AJ22GS", ("AJ22GSN",), "gfx_dayreturn"),
    ("a roll shutter (the kiosk's, the first-aid post's)", "AJ22FS", ("AJ22FSN",), "gfx_dayreturn"),
    ("the iron gate between the piers", "AJ8XG", ("AJQF",),
     "NOW the opening closed by a fence panel as high as the fence (MAP30 NOW: that panel torn down)"),
    # --- the houses round the square (MAP29's fronts; MAP30's NOW wears the same) and the depot's range (gfx_depot)
    ("the houses over the south side and the west pocket (MAP29's south houses)", "AJ29QW", ("AJ29QW",),
     "the same picture (MAP30 NOW's)"),
    ("the houses over the east side (MAP09's)", "AJ9XS", ("AJ9XS",), "the same picture (MAP30 NOW's)"),
    ("the museum's upper storeys", "AJ29QM", ("AJ29QMN", "AJ29QMB", "AJ29QMC"),
     "NEW, gfx_secondfix.museum_upper_now: the windows dead (N), the lower boarded and the upper broken (B), the upper "
     "boarded (C), laid by place (MUSEUM_BAYS)"),
    ("the depot's range: its bays, the name BUS DEPOT, the porch's bay's front and side", "AJBD?0", ("AJBD?",),
     "gfx_depot NOW (the same names without the 0)"),
    # --- the bus: the new one THEN (livery E), the old one NOW (B), each a block
    ("the bus's panels, ends, corners", "AJEUS*", ("AJBUS*",), "gfx_bus (the old bus)"),
    ("the plates over and beside the doors", "AJEN4, AJ28BP<n>, AJ28BTP", ("AJBN<n>",),
     "gfx_bus; the level's (squarecheck RULES, plates)"),
    # --- the forecourt and the High Street seen over the gateway (MAP22's builder, map_dayreturn THE GATE AND THE HIGH
    # STREET): MAP30 NOW's street wears the same fronts
    ("the street's fronts: MAP08's and MAP09's houses, the store, its blinds, the exchange, its window, porch, sign, "
     "its shut door, the kerbs", "AJ8XS AJ9XS AJ8Y3 AJ29W1 AJ29W2 AJ9Y1 AJ9YB1 AJ9YP1 AJ29S2 AJHDOR AJ28DKB",
     ("(the same)",), "the same pictures (MAP30 NOW's street)"),
    ("the first-aid post on the forecourt's west front", "AJ29FA", ("AJ8XS",),
     "gone: the houses' front as MAP30 NOW has it there"),
    ("the forecourt's fence, its bench (body and slats): the slots QF and BE, the flat BE (above)", "-",
     ("AJQF", "AJQBE"), "gfx_square"),
    # --- the sky
    ("the sky (THEN by a transfer, AJ22SKY / the look's AJJ1SKY)", "AJJ1SKY", ("SKY1",),
     "the map's own sky, Doom's brown (MAP10's and MAP22's NOW)"),
]
# the same at both times (nothing to change): the trim, the frames' and doors' things, the museum's door (AJQMD1) and its
# porch's ceiling (AJBOARD), the kiosk's door (AJBOLT) and bars (AJWIN), the gate's piers' tops (AJTRIMF)
SAME = ("AJTRIM", "AJTRIMF", "AJARCH", "AJBOLT", "AJWIN", "AJQMD1", "AJBOARD", "AJFRAME")
# NOW's pieces where a THEN picture has more than one NOW picture (in NOW's coordinates: the line, the picture)
PIECES = {
    ((-192, -640), (-128, -640)): "AJQFA",           # the square's south fence (THEN the notice)
    ((-64, -640), (0, -640)): "AJQFB",               # ... a corner knocked out (THEN a plain panel)
    ((-448, 448), (-384, 448)): "AJQFA",             # the lane's north fence, west (THEN the bill)
    ((256, 448), (320, 448)): "AJQFA",               # ... east (THEN the hotel's bill)
    ((-128, 448), (-64, 448)): "AJQFB",              # ... a corner knocked out
    ((640, 64), (640, 128)): "AJQFA",                # the east pocket's end (THEN the museum's bill)
    ((-640, 256), (-640, 320)): "AJQFB",             # the west end of the lane
    ((-512, -576), (-512, -512)): "AJQMA",           # the museum's side: its two windows
    ((-512, -256), (-512, -192)): "AJQMA",
}
# the museum's upper storeys NOW (AJ29QM's place): by the bay, a bay the 64 from a multiple of 64 along the front
MUSEUM_BAYS = "NNBNCNNBNNC"
# the dressing things: THEN's kind -> NOW's (None: gone NOW; no NOW map has them)
THINGS = {
    2028: 2028,             # Doom's lamp: NOW lit, its pool on the ground round it (pools())
    20220: None,            # AjarTownTub, planted (by the benches, by the museum's door): gone
    20221: None,            # AjarTownBin, a litter bin: gone
    20222: 20222,           # AjarTownStand: THEN the look's post, its clock going; NOW args 4, MAP10's frame D, stopped
}
STAND_NOW_ARGS = (4,)       # (the stop's post at (208, -232) and the street clock by the gate at (160, -688))
GONE = ("the planted tubs at (-476, -456), (-476, -280), (0, -384), (0, 320)",
        "the litter bins at (-216, -384), (208, -384), (-216, 320), (216, 320)",
        "the iron gate's bars between the piers (a fence panel NOW)",
        "the first-aid post on the forecourt's west front (AJ29FA)")

_SLOT = re.compile(r"^AJJ\d([A-Z]{2})[0-9A-Z]$")
_PIC = re.compile(r"^AJJ\dP[0-9A-Z]{2}$")


def now_of(then):
    """The NOW pictures (a tuple, the plain one first) that stand where THEN shows `then`, or None if the table has no
    row for it (then it is the same at both times, or not of the square)."""
    if then in ("AJ29QW", "AJ9XS") or then in SAME:
        return (then,)
    for what, t, n, src in TABLE:
        names = t.split()
        if then in names and n != ("(the same)",):
            return n
        if then in names:
            return (then,)
    g = _SLOT.match(then)
    if g and not _PIC.match(then):
        for what, t, n, src in TABLE:
            if t in (f"slot {g.group(1)}", f"flat {g.group(1)}"):
                return n
    if then == "AJJ1AS" or re.match(r"^AJJ\d(AS|PV|BE|SC)$", then):
        kind = then[4:]
        return {"AS": ("AJQAS",), "PV": ("AJQPV",), "BE": ("AJQBE",), "SC": ("AJQSC",)}[kind]
    if re.match(r"^AJBD[ABCSPQ]0$", then):
        return (then[:-1],)
    if re.match(r"^AJEUS", then):
        return ("AJBUS" + then[5:],)
    if re.match(r"^AJE?N\d$|^AJ28B(P\d|TP)$", then):
        return ("AJBN*",)
    return None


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
