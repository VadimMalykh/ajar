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
    ("a bench's top (the other stop's slab benches)", "flat BE", ("AJQBE",), "gfx_square"),
    # --- the benches as bodies, each face its own picture (gfx_secondfix.bench_faces; lay_bench): THEN fresh park
    # green on black iron, NOW the paint peeled to grey wood, a plank cracked, one bare, rust on the iron
    ("a bench's back, its rear face (128 long: the square's, the lane's)", "AJ22BR", ("AJ22BRN",), "gfx_secondfix"),
    ("a bench's back, its front over the seat and the armrests", "AJ22BF", ("AJ22BFN",), "gfx_secondfix"),
    ("a bench's front line: the armrests' ends, the seat's front plank", "AJ22BS", ("AJ22BSN",), "gfx_secondfix"),
    ("a bench's end, the back on its right as seen", "AJ22BE", ("AJ22BEN",), "gfx_secondfix"),
    ("a bench's end, the back on its left as seen", "AJ22BL", ("AJ22BLN",), "gfx_secondfix"),
    ("an armrest's inner side", "AJ22BI", ("AJ22BIN",), "gfx_secondfix"),
    ("a bench's planks (the seat, the back's top)", "AJ22BT", ("AJ22BTN",), "gfx_secondfix"),
    ("an armrest's top (iron)", "AJ22BK", ("AJ22BKN",), "gfx_secondfix"),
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
    # --- the depot's wall (task notes-square: tools/gfx_squarefix.py): YELLOW's canopy's pier, its coping on the yard's
    # face and its ends, and on the lane's side over the fence (the bus gate's passage NOW: GATE_NOW, the trim THEN)
    ("YELLOW's canopy's pier: its coping (the yard's face, its ends)", "AJQPC0", ("AJQPC",), "gfx_squarefix"),
    ("YELLOW's canopy's pier: its coping over the fence", "AJQPL0", ("AJQPL",), "gfx_squarefix"),
    ("YELLOW's canopy's posts (MAP10, MAP22, MAP28: where the yard is entered)", "AJQPP0", ("AJQPP",), "gfx_squarefix"),
    ("the depot's porch's posts on the lane (every map with the porch; task notes-porch-30)", "AJQPD0", ("AJQPD",),
     "gfx_squarefix (MAP30 AFTER: after30's AJ30AQPD)"),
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
    ("the depot's range over the fence's two ends: a wing's end, a bay (task depot-fence)", "AJBD?0", ("AJBD?",),
     "gfx_depot NOW (the same names without the 0)"),
    ("the garage and its wings round the yard, seen over the fence (task depot-fence)", "AJBG?0",
     ("AJBG?",), "gfx_depot.garage NOW (the same names without the 0)"),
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
    ("the forecourt's fence: the slot QF (above); no bench on the forecourt since 2026-12-16", "-",
     ("AJQF",), "gfx_square"),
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
        "the litter bins at (-216, -384), (80, -384), (-216, 320), (216, 320)",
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
    if re.match(r"^AJBD[ABCSPQ]0$|^AJBG[NWE]0$", then):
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

    def __getattr__(self, k):
        return getattr(self.__dict__["m"], k)


# =================================================================================================================
# THE BENCHES: every bench a body, each face its own picture. Each faces the bus: the two in the square (south of the
# bus) their backs along their south edge, the two in the lane (north of it) along their north edge; the forecourt's
# (street()) faces the gate. The body's heights are the place's, for every map's bench of the square (MAP10, 22, 28,
# 29, 30 take them from here): seat 16, armrests 24, back 32 (2026-12-13: the back first at 44 stood over the
# player's eye, 41, and hid the square; 44 and 28 were MAP30's lane benches, tools/map_asyouwere.py)
# =================================================================================================================
# The square's east bench stands with its end against the first-aid post's wall (x 224), and the bin at its other end,
# (80, -384): 32 west of there until 2026-12-23, the gap between them no way for him and leading nowhere, the bin in it.
BENCHES = [((-192, -400, -64, -368), "S"), ((96, -400, 224, -368), "S"),       # in the square, facing the bus
           ((-192, 304, -64, 336), "N"), ((64, 304, 192, 336), "N")]           # in the lane, facing the bus
BENCH_SEAT_H, BENCH_END_H, BENCH_BACK_H = 16, 24, 32    # the seat, the armrests (the ends), the back
BENCH_BACK_D, BENCH_END_W = 8, 8                        # the back's depth, the ends' width
SEAT_H, END_H, BACK_H, BACK_D, END_W = BENCH_SEAT_H, BENCH_END_H, BENCH_BACK_H, BENCH_BACK_D, BENCH_END_W
# The pictures (tools/gfx_secondfix.py, bench_faces(now): drawn for these sizes, a bench 128 long and 32 deep),
# THEN's names; NOW's end in N (the table). R the back's rear face, F the back's front over the seat and the armrests,
# S the front line (the armrests' ends and the seat's front plank), E / L an end with the back on its right / left
# as seen, I an armrest's inner side; flats T the planks (the seat, the back's top), K the iron (the armrests' tops).
BENCH_LONG = {128: "B"}                  # (112, "C": the forecourt's bench facing MAP29's gate, gone 2026-12-16)


def bench_pics(length, now):
    """The bench's pictures for a bench `length` long at a time: {face: name}."""
    c, n = BENCH_LONG[length], "N" if now else ""
    return dict(rear=f"AJ22{c}R{n}", front=f"AJ22{c}F{n}", edge=f"AJ22{c}S{n}", end_r=f"AJ22BE{n}",
                end_l=f"AJ22BL{n}", arm=f"AJ22BI{n}", plank=f"AJ22BT{n}", iron=f"AJ22BK{n}")


def bench_parts(box, back):
    """The four parts of a bench in `box` with its back along side `back` ("N" or "S"): (rect, floor), the back
    first, then the seat and the two ends."""
    x1, y1, x2, y2 = box
    if back == "S":
        return [((x1, y1, x2, y1 + BACK_D), BACK_H), ((x1 + END_W, y1 + BACK_D, x2 - END_W, y2), SEAT_H),
                ((x1, y1 + BACK_D, x1 + END_W, y2), END_H), ((x2 - END_W, y1 + BACK_D, x2, y2), END_H)]
    return [((x1, y2 - BACK_D, x2, y2), BACK_H), ((x1 + END_W, y1, x2 - END_W, y2 - BACK_D), SEAT_H),
            ((x1, y1, x1 + END_W, y2 - BACK_D), END_H), ((x2 - END_W, y1, x2, y2 - BACK_D), END_H)]


def lay_bench(m, box, back, *, now):
    """The pictures of a bench body (bench_parts' four sectors, already made, in the map's coordinates) at a time
    (False THEN, True NOW): every face one picture laid exactly (a step's lower texture, cut pieces offset into it),
    the planks on the seat and the back's top, the iron on the armrests. For any map's bench of the square:
    square22.lay_bench(m, (x1, y1, x2, y2), "S" or "N", now=...), 128 or 112 long, 32 deep."""
    x1, y1, x2, y2 = box
    p = bench_pics(x2 - x1, now)
    assert y2 - y1 == BACK_D + 24, f"a bench {y2 - y1} deep at {box}: the pictures are drawn for 32"
    # each part one sector, or several (a map that lays its ground as a grid, MAP28's fitted(), or cuts it along the
    # lamps' pools afterwards, MAP30's square_pools): every piece inside the part takes its flat
    parts = bench_parts(box, back)
    found = {r: [] for r, f in parts}
    for i, poly in enumerate(m.polys):
        if len(poly) == 4:
            xs, ys = [v[0] for v in poly], [v[1] for v in poly]
            if xs[0] < x1 or xs[0] > x2 or ys[0] < y1 or ys[0] > y2:
                continue
            q = (min(xs), min(ys), max(xs), max(ys))
            for r in found:
                if r[0] <= q[0] and q[2] <= r[2] and r[1] <= q[1] and q[3] <= r[3]:
                    found[r].append((i, (q[2] - q[0]) * (q[3] - q[1])))
    for k, (r, floor) in enumerate(parts):
        got = found[r]
        assert sum(a for i, a in got) == (r[2] - r[0]) * (r[3] - r[1]) and all(
            m.sectors[i]["floor"] == floor for i, a in got), f"no bench's part {r} at {floor} (bench {box})"
        for i, a in got:
            m.sectors[i]["ftex"] = p["iron"] if k >= 2 else p["plank"]
    south = back == "S"
    yb, yi, yf = (y1, y1 + BACK_D, y2) if south else (y2, y2 - BACK_D, y1)
    m.line((x1, yb), (x2, yb), lower=p["rear"], exact="lower")
    m.line((x1, yi), (x2, yi), lower=p["front"], exact="lower")
    m.line((x1, yf), (x2, yf), lower=p["edge"], exact="lower")
    # an end seen from outside: the west end from the west has the north on its left, the east end the south; none where
    # the bench stands against a wall (no ground beyond it: the wall there keeps its own pictures)
    boxes = [(min(v[0] for v in q), min(v[1] for v in q), max(v[0] for v in q), max(v[1] for v in q)) for q in m.polys]
    if any(b[2] == x1 and b[1] < y2 and b[3] > y1 for b in boxes):
        m.line((x1, y1), (x1, y2), lower=p["end_r"] if south else p["end_l"], exact="lower")
    if any(b[0] == x2 and b[1] < y2 and b[3] > y1 for b in boxes):
        m.line((x2, y1), (x2, y2), lower=p["end_l"] if south else p["end_r"], exact="lower")
    for x in (x1 + END_W, x2 - END_W):
        m.line((x, min(yi, yf)), (x, max(yi, yf)), lower=p["arm"], exact="lower")


def bench_bodies(m, cp, *, now):
    """Each bench of BENCHES at the copy cp, laid as a slab (a sector exactly its box, at the seat's height), made a
    body: the slab's sector becomes its back, and the seat and the two ends are added, each part with the slab's
    properties but its floor; then (the square's look, LOOK) its pictures at the time `now` (lay_bench)."""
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
        for k, ((a, b, c, d), floor) in enumerate(bench_parts((x1, y1, x2, y2), back)):
            poly = _clockwise([tuple(v) for v in rect(a, b, c, d)])
            props = dict(base, floor=floor)
            if k == 0:
                m.polys[i], m.sectors[i] = poly, props
            else:
                m.polys.append(poly)
                m.sectors.append(props)
        if LOOK:
            lay_bench(m, (x1, y1, x2, y2), back, now=now)


# =================================================================================================================
# THE PLACE'S PIECES (MAP10's plan: tools/map_hinges10.py, map_dayreturn.py's square at both times), for a copy cp
# =================================================================================================================
import os                                                               # noqa: E402

import ajarmap                                                          # noqa: E402

LOOK = (os.environ.get("AJAR_SQUARE") or "1") != "0"                    # MAP10's AJAR_SQUARE (map_hinges10.LOOK)
FENCE, BRICK = ("AJQF", "AJQB") if LOOK else ("AJBRICK", "AJBRICK")
SQUARE = dict(ceil=ajarmap.BUS_H, ctex="F_SKY1", wall=FENCE)
SEAT = dict(ftex="AJQBE", side="AJQBE", floor=16) if LOOK else dict(ftex="AJSOFA", side="AJSOFA", floor=16)
PAVE = dict(ftex="AJQAS" if LOOK else "AJ4F1")
STOP = dict(ftex="AJQPV" if LOOK else "AJ4F1")
LAMP = 2028
SKY_LOW, SKY_TOP = ajarmap.BUS_H, 512   # the low sky everything is first laid under; the open air over the place
RING = 8
TIMETABLE_THEN = "AJ28DT2"              # THEN the shelter's timetable (MAP28's sheet); NOW what is left: the stop's sign
LAMPS = [(-480, -176), (192, -80), (-480, -608), (192, -608), (480, -80), (-616, 424), (616, 424),
         (-256, 424), (288, 424)]       # at both times (the last two THEN MAP28's and MAP29's, since task square-now)
BUS_BOX = (-400, 0, 400, ajarmap.BUS_H)  # the bus's footprint


def Q(name):
    """A texture of the square's look, or nothing (MAP10's plain AJAR_SQUARE=0)."""
    return name if LOOK else None


def low(floor=0, wall=None, ctex=None):
    return dict(dict(ceil=floor + 128, ctex=ctex if LOOK and ctex else "AJBOARD"), **(dict(wall=wall) if LOOK and wall else {}))


def porch(cp, box, tex, sides, peg=True):
    x1, y1, x2, y2 = box
    ends = dict(S=((x1, y1), (x2, y1)), E=((x2, y1), (x2, y2)), N=((x2, y2), (x1, y2)), W=((x1, y2), (x1, y1)))
    for side in sides if tex else ():
        cp.line(*ends[side], upper=tex, **(dict(dontpegtop=True) if peg else dict(exact=True)))


# the depot's porch over the wicket's foot on the lane's side: its edge (DEPOT) on its front (S, 96 wide) and its two
# ends (E, W, 64 deep), the sides of its roof's 3D floor (roof_over). The picture is 96 wide (gfx_square.DEPOT_FASCIA_W):
# whole on the front, and on each end laid from 16 in (udmf headcol: a 3D floor's side takes the line's middle x
# offset), so that every face shows one whole DEPOT in its middle (task notes-square, 2026-12-16: a 64 picture read
# DEPOT and then a cut "DEP" on the front)
DEPOT_PORCH = (416, 384, 512, 448)
DEPOT_FASCIA_END = 16


def depot_fascia(cp, tex):
    """The depot's porch's edge `tex` on its front and its ends (cp's time, its line() in NOW's coordinates)."""
    x1, y1, x2, y2 = DEPOT_PORCH
    assert (x2 - x1, y2 - y1) == (96, 64) and (x2 - x1 - 64) // 2 == DEPOT_FASCIA_END
    cp.line((x1, y1), (x2, y1), upper=tex, exact=True)
    for a, b in (((x2, y1), (x2, y2)), ((x1, y2), (x1, y1))):
        cp.line(a, b, upper=tex, exact=True, headcol=DEPOT_FASCIA_END)


def pieces(cp, fixed, starts, axis, tex, **k):
    for s in starts if tex else ():
        a, b = ((s, fixed), (s + 64, fixed)) if axis == "x" else ((fixed, s), (fixed, s + 64))
        cp.cut(a, b)
        cp.line(a, b, mid=tex, **k)


def ground(m, cp, *, now, light, livery):
    """The square, the shelter, the pockets, the lane, the bus's two faces and its ends (MAP10's plan, each
    time's pictures; THEN's look is put on by look22 afterwards). Everything open is laid under the low sky (SKY_LOW):
    finish() raises it. The bus a block (ajarmap.bus(block=)): its faces' strips laid low too. Returns the doors'
    mouths, (south face 1..6, north face 7, 8)."""
    L = light
    ajarmap.fitted(cp, (-512, -640, 224, -48), [
        ((-448, -640, -256, -576), low(wall="AJQK", ctex="AJQSC")),              # before the kiosk: its canopy
        ((-512, -432, -448, -304), low(wall="AJQMP")),                           # before the museum's door
        ((-192, -400, -64, -368), SEAT), ((96, -400, 224, -368), SEAT),          # (bodies: bench_bodies())
    ], floor=0, light=L, **PAVE, **SQUARE)
    porch(cp, (-448, -640, -256, -576), Q("AJQKF"), "NEW", peg=False)
    porch(cp, (-512, -432, -448, -304), Q("AJQMF"), "NES", peg=False)
    for a, b in (((-512, -640), (-512, -432)), ((-512, -304), (-512, -128))):    # the museum's side of the square
        cp.cut(a, b)
        if LOOK:
            cp.line(a, b, mid="AJQM")
    pieces(cp, -512, (-576, -256), "y", Q("AJQMA"))
    pieces(cp, -640, (-192,), "x", Q("AJQFA"))
    # (x 64..128 until 2026-12-11: the gateway stands there now; NOW the piece at -64 is on MAP29's two-sided fence,
    # gateway(); THEN a plain panel there)
    # the shelter, its roof, the route board's wall; THEN its timetable
    shelter = low(wall="AJQS", ctex="AJQSC")
    ajarmap.fitted(cp, (224, -208, 512, -48), [
        ((256, -208, 512, -144), shelter),
        ((448, -208, 512, -48), shelter),
    ], floor=0, light=L + 10, **STOP, **SQUARE)
    if LOOK:
        for a, b in (((256, -144), (448, -144)), ((256, -208), (256, -144)), ((448, -144), (448, -48)), ((448, -48), (512, -48))):
            cp.line(a, b, upper="AJQSF", exact=True)
        pieces(cp, -208, (448,), "x", "AJQSA" if now else TIMETABLE_THEN)
    # the bus stands free: past its two ends and along the lane behind it
    ajarmap.fitted(cp, (-640, -48, -400, 192), [], floor=0, light=L, **PAVE, **SQUARE)
    ajarmap.fitted(cp, (400, -48, 640, 192), [], floor=0, light=L, **PAVE, **SQUARE)
    ajarmap.fitted(cp, (-640, 192, 640, 448), [
        ((416, 384, 512, 448), low(wall=Q("AJQB"))),                             # under the depot's gate
        ((-192, 304, -64, 336), SEAT), ((64, 304, 192, 336), SEAT),
    ], floor=0, light=L, **PAVE, **SQUARE)
    if LOOK:
        depot_fascia(cp, "AJQDF")
    pieces(cp, 448, (-448, 256), "x", Q("AJQFA"))
    pieces(cp, 448, (-128,), "x", Q("AJQFB"))
    pieces(cp, 640, (64,), "y", Q("AJQFA"))
    pieces(cp, -640, (256,), "y", Q("AJQFB"))
    # the bus a true block (as MAP30's since task map30-square2; NOW too since task square-now): its faces' strips laid
    # under the low sky as the square's ground, so that raise_square_sky() raises them with it
    k1 = len(m.sectors)
    south = ajarmap.bus(cp, -400, 0, face=1, floor=0, first=1, free=True, livery=livery, light=L + 20, **STOP,
                        block=SKY_TOP)
    k2 = len(m.sectors)
    north = ajarmap.bus(cp, -400, 144, face=-1, floor=0, first=7, slots=(4, 1), free=True, livery=livery,
                        light=L + 20, **STOP, block=SKY_TOP)
    for k in (k1, k2):
        m.sectors[k]["ceil"] = SKY_LOW
    ajarmap.bus_ends(cp, -400, 0, livery=livery, block=True)
    return south + north


def lamps(cp):
    """The square's lamps (LAMPS), at both times."""
    for x, y in LAMPS:
        cp.thing(x, y, LAMP, angle=0)


# --- the gateway and the street seen over it (map_dayreturn, THE GATE AND THE HIGH STREET) ---------------------
GATE = (48, 176)                        # the gate's x (MAP29's 2224..2352)
GATE_Y, GATE_BACK = -640, -656          # the square's south side; the passage's far end, where the gate stands
HS = dict(WF=-128, EF=224, CW=(-48, 144), FORE_S=-960, END=-1856, CROSS=(-2048, -1856), CROSS_X=(-320, 416))
GATE_PIERS = ((32, 48), (176, HS["EF"]))    # each a stone body the fence's height, under the sky (no lintel)
PIER_TOP = SKY_LOW
GATE_STONE = {False: "AJ22GP", True: "AJ22GPN"}         # by now: THEN's stone, weathered NOW (gfx_dayreturn.gateway)
GATE_BARS = "AJ8XG"                     # THEN MAP29's (MAP08's) iron gate, 160 high, shut for good
GATE_PANEL = "AJQF"                     # NOW the opening closed by a fence panel, as high as the fence (the table)
HS_PAVE = 8
HS_LOOK = {False: dict(asphalt="AJJ1AS", slabs="AJJ1PV", soffit="AJJ1SC", kerb="AJ28DKB", fence="AJJ1QF0",
                       seat="AJJ1BE", seat_side="AJJ1BE0"),          # MAP22's look 1, as MAP28 and MAP29 write it
           True: dict(asphalt="AJQAS", slabs="AJQPV", soffit="AJQSC", kerb="AJ28DKB", fence="AJQF",
                      seat="AJQBE", seat_side="AJQBE")}               # NOW: the table (MAP30 NOW's street)
HOUSES_W, HOUSES_E = "AJ8XS", "AJ9XS"   # MAP29's fronts: MAP08's houses (shops, shut), MAP09's (doors as pictures)
STORE_FRONT, BLIND, BLIND_SLOT = "AJ8Y3", "AJ29W1", "AJ29W2"    # the department store (MAP08's look 3), blinds down
EXCH, EXCH_WIN, EXCH_PORCH, EXCH_SIGN = "AJ9Y1", "AJ9YB1", "AJ9YP1", "AJ29S2"     # the telephone exchange (MAP09's)
FIRST_AID_FRONT = {False: "AJ29FA", True: HOUSES_W}     # MAP29's first-aid post on the forecourt's west wall; NOW gone
EXCH_PORCH_BOX = (224, -1616, 256, -1488)
EXCH_DOOR = (-1584, -1520)
# (GATE_BENCH (56, -880, 168, -848), MAP29's bench facing north to the gate, where the night was waited out until the
# fourth version: gone from the forecourt at every time and in every map's view of it, 2026-12-16, Vadim: "I think we
# now don't need this bench?")
STREET_CLOCK = (160, -688)              # the street clock on its post, by the gate's east end, in sight through it
STAND_T = 20222                         # town.zs AjarTownStand: args 1 look 1's post, its clock going at 11.40 (THEN);
STAND_ARGS = {False: (1,), True: STAND_NOW_ARGS}  # NOW 4, MAP10's frame D, stopped at a quarter to twelve
HS_LAMPS = [(-104, -904), (28, -856), (-104, -1124), (-104, -1584), (200, -1344), (200, -1824)]
ALIGN = {HOUSES_W, HOUSES_E, STORE_FRONT, BLIND, BLIND_SLOT, EXCH, EXCH_WIN, "AJ29QW", "AJ29QM", "AJ29QMN",
         "AJ29QMB", "AJ29QMC"}          # laid by their place (m.align)


def gateway(m, cp, *, now, light):
    """The gateway in the square's south side, the same at both times (the session's decision, 2026-12-13: the same
    piers everywhere, no lintel, the street open to the sky over it): the forecourt runs on to the square's side (y
    GATE_Y) under the street's sky; along that line MAP29's fence, a body GATE_BACK..GATE_Y deep, from the street's west front
    to the west pier; the two piers stone bodies the fence's height under the sky, the east one running on to the
    street's east front, their faces on the square's side blocking; the passage between them open to the sky. At its
    far end (GATE_BACK) THEN the iron gate, shut for good; NOW the opening closed by a fence panel as high as the
    fence (the gate gone; MAP30 NOW has that panel torn down, its level's state). NOW the fence's piece x -64..0 has a
    corner knocked out (MAP22 NOW's, MAP10's)."""
    L, stone = light, GATE_STONE[now]
    (p1, p2), (q1, q2) = GATE_PIERS
    wf, look = HS["WF"], HS_LOOK[now]
    street_sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=L)
    cp.cut((wf, GATE_Y), (p1, GATE_Y), (GATE[0], GATE_Y), (GATE[1], GATE_Y), (q2, GATE_Y))
    # (a body since 2026-12-16, the piers' depth and height: until then a middle texture across the line at GATE_Y, which
    # stopped him and the monsters and let sight, shots and fireballs through: Vadim, "monsters can shoot me through the
    # fence")
    cp.sector(rect(wf, GATE_BACK, p1, GATE_Y), floor=PIER_TOP, ftex="AJTRIMF", wall=HOUSES_W, side=look["fence"],
              **street_sky)
    pier = dict(street_sky, floor=PIER_TOP, ftex="AJTRIMF", wall=stone, side=stone)
    cp.sector(rect(p1, GATE_BACK, p2, GATE_Y), **pier)
    cp.sector(rect(q1, GATE_BACK, q2, GATE_Y), **pier)
    cp.sector(rect(GATE[0], GATE_BACK, GATE[1], GATE_Y), floor=0, ftex=look["slabs"], wall=HOUSES_W, **street_sky)
    # the piers' faces on the square's side; the east one's in two pieces, its first 16 and the rest (the bench's end cut
    # it there until 2026-12-23), each one picture whatever of the square's grid crosses it: the same in every map
    cp.cut((q1 + 16, GATE_Y))
    for x1, x2 in ((p1, p2), (q1, q1 + 16), (q1 + 16, q2)):
        cp.line((x1, GATE_Y), (x2, GATE_Y), lower=stone, blocking=True, exact="lower")
    for x in GATE:              # their returns to the passage, pegged as the faces: the stone is not the passage's
        cp.line((x, GATE_BACK), (x, GATE_Y), lower=stone)   # wall, so `carried` does not hang it from the passage's sky
    if now:                     # NOW's panels laid by their place (gfx_square.ALIGNED), the piece with its corner out
        cp.cut((-64, GATE_Y), (0, GATE_Y))
        for a, b, tex in ((wf, -64, look["fence"]), (-64, 0, "AJQFB"), (0, p1, look["fence"])):
            cp.line((a, GATE_Y), (b, GATE_Y), lower=tex, blocking=True)
    else:
        cp.line((wf, GATE_Y), (p1, GATE_Y), lower=look["fence"], blocking=True, exact="lower")
    # (the gate's closing line, the bars THEN, the panel NOW, is street()'s, after the forecourt behind it)


def gate_fence(m, si, other):
    """Whether the line between sectors si and other is a side of the gateway's fence (gateway(): a body): its panels
    are laid from its top, not carried down from the street's sky (map_hinges10.carried, map_dayreturn.carried)."""
    return any(s["ftex"] == "AJTRIMF" and s["floor"] == PIER_TOP and s["side"] in {k["fence"] for k in HS_LOOK.values()}
               for s in (m.sectors[si], m.sectors[other]))


def high_front(m, cp, x, y1, y2, tex, windows=()):
    """A run of a front at x from y1 to y2 (NOW's coordinates) in `tex`, the pieces starting at `windows` (y,
    texture) 64 long in theirs (map_secondfix.front)."""
    cur = y1
    for y, w in sorted(windows):
        assert cur <= y and y + 64 <= y2 and (y % 64 == 0 or w not in m.align), (x, y1, y2, y)
        if cur < y:
            cp.cut((x, cur), (x, y))
            cp.line((x, cur), (x, y), mid=tex)
        cp.cut((x, y), (x, y + 64))
        cp.line((x, y), (x, y + 64), mid=w)
        cur = y + 64
    if cur < y2:
        cp.cut((x, cur), (x, y2))
        cp.line((x, cur), (x, y2), mid=tex)


def street(m, cp, *, now, light):
    """Behind the gateway, seen over it and never entered (the street is not walked in MAP22 or MAP10): MAP29's
    forecourt and the High Street's first 896, at each time in that time's pictures (the table): the slabs, the
    lamps (no bench since 2026-12-16), the street clock on its post by the gate's east end, the carriageway between
    kerbed pavements, the fronts to 512 under the sky at 512 in MAP29's order (the department store and MAP08's houses
    west, MAP09's houses and the telephone exchange east), and the far end closed by a cross street's far side. The
    street's doorways are shut or plain front. No frame, no door, no pick-up, no monster, nothing that sounds."""
    m.align |= ALIGN
    look = HS_LOOK[now]
    WF, EF, (CW1, CW2), FORE_S, END = HS["WF"], HS["EF"], HS["CW"], HS["FORE_S"], HS["END"]
    (XS1, XS2), (CS1, CS2) = HS["CROSS_X"], HS["CROSS"]
    sky = dict(ceil=SKY_TOP, ctex="F_SKY1", light=light)
    ajarmap.shaped(cp, (WF, FORE_S, EF, GATE_BACK), [], floor=0, ftex=look["slabs"], wall=look["fence"], **sky)
    ajarmap.shaped(cp, (WF, END, EF, FORE_S), [((CW1, END, CW2, FORE_S), dict(floor=0, ftex=look["asphalt"]))],
                   floor=HS_PAVE, ftex=look["slabs"], side=look["kerb"], wall=HOUSES_W, **sky)
    ajarmap.shaped(cp, (XS1, CS1, XS2, CS2), [
        ((XS1, CS2 - 32, CW1, CS2), dict(floor=HS_PAVE, ftex=look["slabs"])),
        ((CW2, CS2 - 32, XS2, CS2), dict(floor=HS_PAVE, ftex=look["slabs"])),
        ((XS1, CS1, XS2, CS1 + 32), dict(floor=HS_PAVE, ftex=look["slabs"]))],
        floor=0, ftex=look["asphalt"], side=look["kerb"], wall=HOUSES_W, **sky)
    # the gate's closing line: THEN MAP29's bars (laid from the ground, 160 high), NOW the fence's panel
    fence = dict(midboth=True, blocking=True, dontpegbottom=True)
    if now:
        cp.line((GATE[0], GATE_BACK), (GATE[1], GATE_BACK), mid=GATE_PANEL, **fence)
    else:
        cp.line((GATE[0], GATE_BACK), (GATE[1], GATE_BACK), mid=GATE_BARS, exact=True, **fence)
    px1, py1, px2, py2 = EXCH_PORCH_BOX         # the exchange's porch, its shut door in a reveal, its sign
    cp.sector(rect(*EXCH_PORCH_BOX), floor=HS_PAVE, ceil=128, light=light - 16, wall=EXCH_PORCH, ftex=look["slabs"],
              ctex=look["soffit"])
    cp.line((EF, py1), (EF, py2), upper=EXCH, dontpegtop=True)
    cp.sector(rect(px2, EXCH_DOOR[0], px2 + 4, EXCH_DOOR[1]), floor=HS_PAVE, ceil=HS_PAVE + 96, light=light - 40,
              wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    cp.line((px2, EXCH_DOOR[0]), (px2, EXCH_DOOR[1]), upper=EXCH_PORCH, dontpegtop=True)
    cp.line((px2 + 4, EXCH_DOOR[0]), (px2 + 4, EXCH_DOOR[1]), mid="AJHDOR")
    cp.cut((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]))
    cp.line((EF, EXCH_DOOR[0]), (EF, EXCH_DOOR[1]), mid=EXCH_SIGN, upper=EXCH, dontpegtop=True)
    # the fronts, in MAP29's order from the gate south (to the square's side: the forecourt's north part, the east pier)
    high_front(m, cp, WF, FORE_S, GATE_Y, HOUSES_W, windows=() if now else ((-848, FIRST_AID_FRONT[now]),))   # (NOW
                                                    # the first-aid post gone: the houses' front along it, the table)
    high_front(m, cp, WF, END, FORE_S, STORE_FRONT, windows=((-1792, BLIND_SLOT), (-1664, BLIND), (-1536, BLIND),
                                                              (-1152, BLIND_SLOT), (-1024, BLIND)))
    high_front(m, cp, EF, -1360, GATE_Y, HOUSES_E)
    high_front(m, cp, EF, -1488, -1360, EXCH, windows=((-1472, EXCH_WIN),))
    high_front(m, cp, EF, END, -1616, EXCH, windows=((-1792, EXCH_WIN), (-1728, EXCH_WIN)))
    for a, z, tex in (((XS1, CS2), (WF, CS2), STORE_FRONT), ((EF, CS2), (XS2, CS2), EXCH),
                      ((XS1, CS1), (XS1, CS2), HOUSES_W), ((XS2, CS1), (XS2, CS2), HOUSES_E),
                      ((XS1, CS1), (XS2, CS1), HOUSES_W)):
        cp.line(a, z, mid=tex)
    for x, y in HS_LAMPS:
        cp.thing(x, y, LAMP)
    cp.thing(*STREET_CLOCK, STAND_T, angle=90, args=STAND_ARGS[now])


# =================================================================================================================
# HOUSES ROUND THE SQUARE, THE BUS A BLOCK (task map22-square2 THEN, task square-now NOW and MAP10; MAP30's since
# task map30-square2): the square's open ground, its pockets, the strips round the bus and the lane go up to SKY_TOP,
# and along each of their edges with no open ground at SKY_TOP beyond it a closing strip RING deep keeps the low sky;
# those strips are the houses' feet (no sky, a soffit at SKY_LOW), and each edge of a foot on open ground carries the
# house's front from SKY_LOW to SKY_TOP, top-pegged; each house's outer corner closed. The kiosk stands under a storey,
# the museum's porch is its entrance bay, the shelter and the depot's porch are arcades. No house over the street's
# mouth. sky_rule() asserts it.
# =================================================================================================================
SOFFIT = "AJQSC" if LOOK else "AJBOARD"     # the feet's soffit (THEN the look's AJJ1SC over it, look22)
SQUARE_BOX = (-640, GATE_BACK, 640, 448)    # the square with its pockets, the strips round the bus, the lane, and the
                                            # street's mouth before the square's side
MUSEUM_NOW = "AJ29QM?"                  # NOW the museum's storeys by the bay (MUSEUM_BAYS: AJ29QMN, B, C)
HOUSES = [("south", (-504, GATE_Y, HS["WF"], -568), {False: "AJ29QW", True: "AJ29QW"}),
          ("museum", (-640, GATE_Y, -440, -40), {False: "AJ29QM", True: MUSEUM_NOW}),
          # (no house on the north: the fence alone, task depot-fence; until then the depot's range on a foot)
          ("west", (-640, -40, -600, 448), {False: "AJ29QW", True: "AJ29QW"}),
          ("east", (HS["EF"] - RING, GATE_Y, 640, 448), {False: HOUSES_E, True: HOUSES_E})]


def bbox(poly):
    xs, ys = [v[0] for v in poly], [v[1] for v in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_rect(poly):
    x1, y1, x2, y2 = bbox(poly)
    return {(x1, y1), (x1, y2), (x2, y1), (x2, y2)} <= set(map(tuple, poly)) and \
        all(v[0] in (x1, x2) or v[1] in (y1, y2) for v in poly)


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def at(box, cp):
    return (box[0] + cp.dx, box[1] + cp.dy, box[2] + cp.dx, box[3] + cp.dy)


def open_top(m, j):
    s = m.sectors[j]
    return s["ctex"] == "F_SKY1" and s["ceil"] == SKY_TOP


def split_rect(m, i, xs, ys, mark):
    """Sector i (a rectangle) cut along xs and ys (each including its own edges); mark(c1, d1, c2, d2, props) may
    change a piece's props. The first piece keeps the sector's place, the others go at the end. Returns the new
    sectors' (index, box)."""
    base, first, out = dict(m.sectors[i]), True, []
    for c1, c2 in zip(xs, xs[1:]):
        for d1, d2 in zip(ys, ys[1:]):
            props = dict(base)
            mark(c1, d1, c2, d2, props)
            poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
            if first:
                m.polys[i], m.sectors[i], first = poly, props, False
                out.append((i, (c1, d1, c2, d2)))
            else:
                m.polys.append(poly)
                m.sectors.append(props)
                out.append((len(m.sectors) - 1, (c1, d1, c2, d2)))
    return out


def raise_square_sky(m, cp):
    """The square's open ground (cp's time) up to SKY_TOP, its closing strips RING deep at SKY_LOW (map_asyouwere's,
    map_secondfix's)."""
    box = at(SQUARE_BOX, cp)
    low_ = [i for i, s in enumerate(m.sectors) if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW
            and inside(bbox(m.polys[i]), box)]
    for i in low_:
        assert is_rect(m.polys[i]), f"the square (+{cp.dx}, {cp.dy}): a sector that is not a rectangle {m.polys[i]}"
        m.sectors[i]["ceil"] = SKY_TOP
    on = {}                                 # open ground at SKY_TOP: the edges it lies on, by line
    for j, (poly, s) in enumerate(zip(m.polys, m.sectors)):
        if s["ctex"] != "F_SKY1" or s["ceil"] != SKY_TOP:
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if a[0] == b[0]:
                on.setdefault(("v", a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), j))
            elif a[1] == b[1]:
                on.setdefault(("h", a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), j))

    def gaps(key, s, e, own):
        cov = sorted((max(s, u), min(e, v)) for u, v, j in on.get(key, ()) if j != own and u < e and v > s)
        out, p = [], s
        for u, v in cov:
            if u > p:
                out.append((p, u))
            p = max(p, v)
        if p < e:
            out.append((p, e))
        return out

    n = 0
    for i in low_:
        x1, y1, x2, y2 = bbox(m.polys[i])
        rings = [(x1, u, min(x1 + RING, x2), v) for u, v in gaps(("v", x1), y1, y2, i)]
        rings += [(max(x2 - RING, x1), u, x2, v) for u, v in gaps(("v", x2), y1, y2, i)]
        rings += [(u, y1, v, min(y1 + RING, y2)) for u, v in gaps(("h", y1), x1, x2, i)]
        rings += [(u, max(y2 - RING, y1), v, y2) for u, v in gaps(("h", y2), x1, x2, i)]
        if not rings:
            continue
        xs = sorted({x1, x2} | {c for r in rings for c in (r[0], r[2])})
        ys = sorted({y1, y2} | {c for r in rings for c in (r[1], r[3])})

        def mark(c1, d1, c2, d2, props):
            nonlocal n
            if any(r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3] for r in rings):
                props["ceil"] = SKY_LOW
                n += 1
        split_rect(m, i, xs, ys, mark)
    return len(low_), n


def square_rects(m, cp):
    box = at(SQUARE_BOX, cp)
    return {i: bbox(p) for i, p in enumerate(m.polys) if inside(bbox(p), box)}


def beside(rects, i):
    """What lies across each side of rectangle i: [(side, j, the shared part's ends)] (map_secondfix's)."""
    x1, y1, x2, y2 = rects[i]
    out = []
    for j, (u1, v1, u2, v2) in rects.items():
        if j == i:
            continue
        for hit, mine, lo, hi in ((u2 == x1, "W", max(y1, v1), min(y2, v2)), (u1 == x2, "E", max(y1, v1), min(y2, v2)),
                                  (v2 == y1, "S", max(x1, u1), min(x2, u2)), (v1 == y2, "N", max(x1, u1), min(x2, u2))):
            if hit and lo < hi:
                x = {"W": x1, "E": x2}.get(mine)
                y = {"S": y1, "N": y2}.get(mine)
                out.append((mine, j, ((x, lo), (x, hi)) if x is not None else ((lo, y), (hi, y))))
    return out


def props_at(m, a, b):
    """The properties the line a-b is written with (udmf Map.parts' props_for)."""
    p = m.lineprops.get(frozenset((a, b)))
    if p is not None:
        return p
    for key, val in m.lineprops.items():
        if ajarmap._on(key, a, b):
            return dict(val, whole=tuple(key)) if val.get("exact") else val
    return {}


def front_over(m, a, b, tex, cp=None):
    """The front `tex` from a house's foot (SKY_LOW) to the sky's edge (SKY_TOP) on the line a-b, top-pegged. MUSEUM_NOW:
    the museum's storeys NOW, by the bay (MUSEUM_BAYS), the line cut at every 64 of its coordinate; the bay counted in
    the common frame (cp: a copy's offset, task square-29: MAP29 NOW's at + (2176, 8896))."""
    for key in m.lineprops:
        if key != frozenset((a, b)) and len(key) == 2 and all(ajarmap._on(frozenset((a, b)), v, v) for v in key):
            raise ValueError(f"the square: a house's front {a}-{b}: the line {tuple(key)} lies inside it")
    if tex != MUSEUM_NOW:
        m.lineprops[frozenset((a, b))] = dict(props_at(m, a, b), upper=tex, dontpegtop=True)
        return
    base = props_at(m, a, b)
    horiz = a[1] == b[1]
    lo, hi = sorted((a[0], b[0]) if horiz else (a[1], b[1]))
    pt = (lambda u: (u, a[1])) if horiz else (lambda u: (a[0], u))
    cuts = sorted({lo, hi} | set(range(lo - lo % 64 + 64, hi, 64)))
    for u, v in zip(cuts, cuts[1:]):
        m.cut(pt(u), pt(v))
        off = (0 if cp is None else cp.dx if horiz else cp.dy)
        bay = MUSEUM_BAYS[((u - off) // 64) % len(MUSEUM_BAYS)]
        m.lineprops[frozenset((pt(u), pt(v)))] = dict(base, upper=f"AJ29QM{bay}", dontpegtop=True)


def front_covers(m, a, b, names):
    """The edge a-b is covered end to end by lines whose upper is one of `names`, top-pegged."""
    horiz = a[1] == b[1]
    c, lo, hi = (a[1], min(a[0], b[0]), max(a[0], b[0])) if horiz else (a[0], min(a[1], b[1]), max(a[1], b[1]))
    got = 0
    for k, v in m.lineprops.items():
        if len(k) != 2:
            continue
        p1, p2 = tuple(k)
        if horiz and p1[1] == p2[1] == c:
            u1, u2 = sorted((p1[0], p2[0]))
        elif not horiz and p1[0] == p2[0] == c:
            u1, u2 = sorted((p1[1], p2[1]))
        else:
            continue
        if min(u2, hi) > max(u1, lo):
            assert v.get("upper") in names and v.get("dontpegtop"), \
                f"the square's sky rule: the front at {tuple(k)} is not one of {sorted(names)} ({v})"
            got += min(u2, hi) - max(u1, lo)
    assert got == hi - lo, f"the square's sky rule: the front at {a}-{b} not whole ({got} of {hi - lo})"


def houses(m, cp, *, now):
    """The closing strips in the houses' boxes become their feet (a soffit at SKY_LOW), their outer corners closed,
    and every edge of a foot on open ground at SKY_TOP gets the house's front (map_asyouwere's, map_secondfix's).
    Returns the feet and the fronts."""
    rects = square_rects(m, cp)
    boxes = [(name, at(box, cp), tex[now]) for name, box, tex in HOUSES]
    foot = {}
    for i, b in rects.items():
        s = m.sectors[i]
        if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW:
            for name, box, tex in boxes:
                if inside(b, box):
                    foot[i] = (name, tex)
                    break
    feet = [rects[i] for i in foot]

    def covered(x1, y1, x2, y2):            # a foot along the whole of this side
        return any(g[0] <= x1 and x2 <= g[2] and g[1] <= y1 and y2 <= g[3] for g in feet)
    corners = []
    for i, house in list(foot.items()):
        x1, y1, x2, y2 = rects[i]
        if x2 - x1 <= RING:
            ends = [((x1, y2, x2, y2 + RING), "EW"), ((x1, y1 - RING, x2, y1), "EW")]
        else:
            ends = [((x2, y1, x2 + RING, y2), "NS"), ((x1 - RING, y1, x1, y2), "NS")]
        for q, across in ends:
            sides = [(q[2], q[1], q[2], q[3]), (q[0], q[1], q[0], q[3])] if across == "EW" else \
                [(q[0], q[3], q[2], q[3]), (q[0], q[1], q[2], q[1])]
            if q[2] - q[0] == RING and q[3] - q[1] == RING and any(covered(*sd) for sd in sides) \
                    and q not in [c for c, h in corners]:
                corners.append((q, house))
    for q, house in corners:
        hits = [j for j, b in rects.items() if open_top(m, j) and j not in foot and inside(q, b)
                and not inside(b, at(BUS_BOX, cp))]
        if not hits:
            continue
        j = hits[0]
        x1, y1, x2, y2 = rects[j]
        for k, r in split_rect(m, j, sorted({x1, x2, q[0], q[2]}), sorted({y1, y2, q[1], q[3]}), lambda *a: None):
            rects[k] = r
            if r == q:
                foot[k] = house
    for i, (name, tex) in foot.items():
        m.sectors[i].update(ceil=SKY_LOW, ctex=SOFFIT, d_house=name)
    fronts = []
    for i, (name, tex) in sorted(foot.items()):
        for side, j, (a, b) in beside(rects, i):
            if open_top(m, j):
                front_over(m, a, b, tex, cp)
                fronts.append((a, b, tex))
    return foot, fronts


# =================================================================================================================
# THE DEPOT'S SIDE OF THE SQUARE: THE FENCE ALONE (task depot-fence, 2026-12-13; PLAN.md, "The depot's side of the
# square: the fence alone"). Vadim in MAP22's lane and yard by day: "Do we need this wall with windows above bus
# depot?", "When we go to other side it's just wall", "Maybe for bus depot side just fence will be enough as it was
# before?", "It's of course for the all maps where we see this place". The lane's north side is the fence alone, 144
# high, under the open sky, at every time in every map: no house's foot over it, no range on it. The fence stands on
# the depot's wall (y 448..544, BAND_BOX), its top at the fence's 144 under the sky at 512 (band()); in it the bus
# gate (its leaf a floor, gate_leaf()), the wicket and YELLOW's far side open to the sky (their heads 3D floors where
# they were lower than the fence). Behind it the depot's yard as it is (MAP22, MAP10, MAP28: entered) or the same yard
# as scenery (MAP29, MAP30: standin_yard(), never entered), closed by the depot's own buildings seen the same from
# the lane, the square and the yard (the session's decision, Claude on Fable): the garage on the north (y 992) and
# its two wings west and east (x -640..-512, 512..640), to 512, their fronts the range's pictures (tools/gfx_depot.py:
# the bays, BUS DEPOT over the garage's three bays with doors) over a ground storey (GROUND_TOP) with a stone course,
# whatever is drawn on the yard's walls kept on that storey (garage()); the wings' ends over the fence's last 120 at
# each end the range's bay (depot_front). The houses at the lane's ends carry their side on to the wings (x +-632).
# Flyers and walkers keep to the side of the fence they are on: every line of the wall's top blocks monsters, floaters
# and sound (sound crosses two such lines: none from the lane into the yard but by the gate and the wicket, as before).
# =================================================================================================================
FENCE_TOP = ajarmap.BUS_H               # the fence's top, the wall's top under the sky (144)
BAND_BOX = (-632, 448, 632, 544)        # the depot's wall under the fence, between the houses' sides at the lane's ends
YARD_BOX = (-512, 544, 512, 992)        # the yard
YARD_D = 48                             # its ground
WINGS = ((-640, 544, -512, 992), (512, 544, 640, 992))     # the garage's wings (solid: their faces are the walls)
DEPOT_PHASE = -2176                     # the range's piers at every 128 of x as MAP30's (gfx_depot, ajarmap.depot_front)
GROUND_TOP, COURSE_TOP = 168, 176       # the garage's ground storey from the yard's 48, the stone course over it
# the yard's three faces, each from its left as it is looked at from the yard (gfx_depot.garage_faces draws them)
FACES = {"N": ((-512, 992), (512, 992)), "W": ((-512, 544), (-512, 992)), "E": ((512, 992), (512, 544))}
# what is drawn on the yard's walls (MAP22, MAP28; the plain names a map writes, THEN before MAP22's look and as MAP28
# writes them): face, from, to (along the face from its left, as FACES), the names THEN and NOW it wears on the
# garage's ground storey (gfx_depot.garage_dressing draws them)
DRESSED = {"AJ22HD": ("E", 192, 256, "AJBHHD0"), "AJJ1HD0": ("E", 192, 256, "AJBHHD0"),
           "AJ22HDN": ("E", 192, 256, "AJBHHDN"),
           "AJ22FD": ("E", 256, 320, "AJBHFD0"), "AJJ1FD0": ("E", 256, 320, "AJBHFD0"),
           "AJ22FDN": ("E", 256, 320, "AJBHFDN"),
           "AJ22P4": ("N", 704, 832, "AJBHDP0"),
           "AJ22CS": ("N", 400, 448, "AJBHCS0"), "AJ22CSN": ("N", 400, 448, "AJBHCSN"),      # the crew's doorway
           "bays": ("W", 64, 192, "AJBHBY0"), "nosmoke": ("E", 320, 384, "AJBHNS0")}
# the depot's first-aid post (MAP22 at both times, MAP28's night of the 13th): its niche's mouth and its handle on the
# yard's east wall, between the wing's door (y 804..844) and NO SMOKING (y 608..672). Until 2026-12-25 it was on the
# north wall, handle x 64..128, niche 128..192: PINK's room's fire stair hangs there (tools/pinkstair22.py)
DEPOT_POST = ((512, 736), (512, 672))
DEPOT_POST_HANDLE = ((512, 800), (512, 736))
BRICK_LOOK, BRICK_LOOK_Y = "AJJ1DB0", 16   # MAP22's look's brick of the yard (F 48; drawn for 48..144, 96 high) as
                                            # MAP28, MAP29 and MAP30 lay it by day: from the sky's 512 down 16, as the
                                            # look's hook lays it in MAP22 (its top row at the fence's 144)
# YELLOW's canopy's pier (task notes-square, 2026-12-16; Vadim in MAP22's yard, of the canopy over YELLOW's frame:
# "this thing above yellow door just hanging in the air"): the canopy (x -64..64, y 544..608, a roof from the wall's top
# at 144 to 160) met the wall only along the wall's top edge. Over the doorway the wall rises the roof's width, through
# its whole thickness, to the roof's top: a coping 16 high on the wall (a solid 3D floor from the wall's top, band()),
# so that the roof comes out of masonry; over the doorway's head (YELLOW's reveal) the same mass, where the sky showed
# between the head and the roof. In every map, whether its yard has YELLOW or not: the pier is seen from the lane over
# the fence's top. Its faces are the coping's picture (pier_face(), gfx_squarefix), its top the wall's top
CANOPY_PIER = (-64, 448, 64, 544)
CANOPY_PIER_TOP = ajarmap.BUS_H + 16


def pier_face(t, lane=False):
    """The pier's coping at the time `t` ("0" by day, "" forty years on); `lane`: its face over the fence."""
    return f"AJQP{'L' if lane else 'C'}{t}"


# YELLOW's canopy's posts (task notes-square, 2026-12-16, the second round: with the pier the roof still stood out 64
# from the wall with nothing under its outer edge, and Vadim's "just hanging in the air" still held from the yard). Two
# posts, one under each outer corner, 8 square and set 4 in from the canopy's two edges, from the yard's ground to the
# canopy's underside (FENCE_TOP), steel in the canopy's grey (gfx_squarefix.post: AJQPP0 by day, AJQPP rusted forty
# years on). Each is a sector whose floor is the canopy's underside under the canopy's own 3D floor (roof_over takes
# it with the rest): it blocks as a wall, its faces the lower of its four lines. Between them 104 (x -52..52) before
# YELLOW's mouth (x -32..32); from each post 52 to the wall (y 544..596) and 4 to the canopy's end (x 60..64), and the
# yard's next bodies (the buses, from y 736) far off. Only where a map has the canopy (its yard entered: MAP10, MAP22 at
# both times, MAP28 THEN): MAP29's and MAP30's yards are scenery (standin_yard), the canopy not built.
CANOPY = (-64, 544, 64, 608)
CANOPY_POSTS = ((-60, 596, -52, 604), (52, 596, 60, 604))
POST_H = 96                             # the canopy's posts' height (its underside at 144 over the yard's 48)


def post_face(t):
    """A canopy post's face at the time `t` ("0" by day, "" forty years on)."""
    return f"AJQPP{t}"


# The depot's porch's posts (Vadim, 2026-12-18, MAP22 THEN in the lane under the porch with DEPOT on its edge: "we fixed
# the similar thing for yellow door exit, but here it's again, this thing above window is just hanging in the air now").
# The porch (DEPOT_PORCH, a roof from 128 to the fence's top at 144, its back on the fence's face) stands out 64 from the
# fence with nothing under its outer edge. Two posts as the canopy's, one under each outer corner, 8 square and set 4 in
# from the porch's ends and its front, from the lane's ground (0) to the porch's underside (128): the same steel post at
# each time, drawn for its 128 (gfx_squarefix.post: AJQPD0 by day, AJQPD forty years on; MAP30 AFTER's by after30's
# table). Under the porch the lane's ground; the wicket's sill (48) is in the fence at x 432..496, behind the posts' line.
# Between them 72 (x 428..500), from each post 52 to the fence (y 396..448), 4 to the porch's end and its front. In every
# map and time with the porch (MAP10 NOW, MAP22 THEN and NOW, MAP28 THEN, MAP29 THEN and NOW, MAP30 at its four times):
# call porch_posts() before the porch's roof_over()
PORCH_BOTTOM = 128                      # the porch's underside over the lane's ground (its roof 128..FENCE_TOP)
PORCH_POSTS = ((420, 388, 428, 396), (500, 388, 508, 396))
PORCH_POST_H = PORCH_BOTTOM             # (the lane's ground at 0 under it)
PORCH_POST_PHASE = 4                    # every post's side at 4 (mod 8) in the map: its picture laid by its place


def porch_post_face(t):
    """A porch post's face at the time `t` ("0" by day, "" forty years on): 8 by PORCH_POST_H."""
    return f"AJQPD{t}"


def porch_posts(m, cp, t, bottom=PORCH_BOTTOM):
    """The depot's porch's posts in cp's copy (cp's time `t`). Call before roof_over() of DEPOT_PORCH from `bottom`.
    The porch is one sector or two (cut at x 504 in MAP28's and MAP29's THEN, and NOW by the pools of lamplight
    afterwards): the east post's faces are then two pieces each. So their picture is laid by its place in the world
    (m.align): every face of the posts starts at 4 (mod 8) in its own direction, and the picture is drawn with its
    columns turned round by that (gfx_squarefix.PORCH_POST_PHASE), so that each piece shows its own part of it."""
    assert bottom == PORCH_BOTTOM, ("the porch's underside", bottom)
    assert all((v + cp.dx * (k % 2 == 0) + cp.dy * (k % 2)) % 8 == PORCH_POST_PHASE
               for p in PORCH_POSTS for k, v in enumerate(p)), ("the porch's posts off the picture's phase", cp.dx, cp.dy)
    m.align.add(porch_post_face(t))
    floors = posts_under(m, cp, DEPOT_PORCH, PORCH_POSTS, bottom, porch_post_face(t), what="the depot's porch")
    assert {bottom - f for f in floors} == {PORCH_POST_H}, ("the porch's underside over the lane's ground", floors)


def canopy_posts(m, cp, t):
    """The canopy's posts in cp's copy: each sector under the canopy (inside CANOPY, its ceiling FENCE_TOP: one
    rectangle, or more where a map's grid cuts it) cut along the posts' sides, the two cells of CANOPY_POSTS made the
    posts. Call before roof_over() of the canopy."""
    floors = posts_under(m, cp, CANOPY, CANOPY_POSTS, FENCE_TOP, post_face(t), what="the canopy")
    assert {FENCE_TOP - f for f in floors} == {POST_H}, ("the canopy's underside over the yard's ground", floors)


def posts_under(m, cp, box, posts, bottom, face, *, what):
    """Posts under a roof in cp's copy (YELLOW's canopy, the depot's porch): each sector inside `box` whose ceiling is
    the roof's underside `bottom` (one rectangle, or more where a map's grid cuts it) cut along the posts' sides, the
    cells inside the rectangles `posts` made posts: their floor at `bottom` (a body to the roof's underside, which
    roof_over() then takes with the rest), their faces `face` (the lower of each line round them, top-pegged at
    `bottom`, so that the picture's row 0 is under the roof and its foot on the ground). A post a map's grid cuts is
    two cells or more. The picture must be as high as the post (`face`'s height is the caller's: it is drawn for it)."""
    got = [i for i, b in sectors_in(m, box, cp).items() if m.sectors[i]["ceil"] == bottom]
    area = sum((b[2] - b[0]) * (b[3] - b[1]) for b in map(bbox, (m.polys[i] for i in got)))
    assert got and all(is_rect(m.polys[i]) for i in got) and area == (box[2] - box[0]) * (box[3] - box[1]), \
        (what, cp.dx, cp.dy, [(bbox(m.polys[k]), m.sectors[k]["ceil"]) for k in got])
    gx = {v for r in posts for v in (r[0], r[2])}
    gy = {v for r in posts for v in (r[1], r[3])}
    made = []
    floors = set()
    for i in got:
        s = m.sectors[i]
        floors.add(s["floor"])
        m.cut(*m.polys[i])                                  # (its corners and whatever lay on its sides stay)
        x1, y1, x2, y2 = (v - d for v, d in zip(bbox(m.polys[i]), (cp.dx, cp.dy, cp.dx, cp.dy)))
        xs = sorted({x1, x2} | {v for v in gx if x1 < v < x2})
        ys = sorted({y1, y2} | {v for v in gy if y1 < v < y2})
        cells = [(a, b, c, d) for a, c in zip(xs, xs[1:]) for b, d in zip(ys, ys[1:])]
        for k, r in enumerate(cells):
            poly = _clockwise([tuple(v) for v in rect(*at(r, cp))])
            sec = dict(s, raw=dict(s["raw"]))
            if any(inside(r, p) for p in posts):
                assert s["floor"] < bottom, (what, "a post's ground over the roof's underside", r, s["floor"])
                sec.update(floor=bottom, side=face, ftex="AJTRIMF")
                made.append(r)
            if k == 0:                                      # (the first in the sector's place, the rest after all)
                m.polys[i], m.sectors[i] = poly, sec
            else:
                m.polys.append(poly)
                m.sectors.append(sec)
            m.cut(*poly)                                    # (the walls round it split at its corners)
    for p in posts:                                         # each post whole, of its cells
        cover = sum((r[2] - r[0]) * (r[3] - r[1]) for r in made if inside(r, p))
        assert cover == (p[2] - p[0]) * (p[3] - p[1]), (what, "a post not whole", cp.dx, cp.dy, p, made)
    return floors


YELLOW_STUB = 72                        # YELLOW's far side's stub behind its portal line (ajarmap.recess stub=; STUB 48
                                        # until task depot-fence): with the wall under the fence round it at 144 its
                                        # walls are two-sided, and a demon or a cacodemon coming through from a frame
                                        # (its box 63 past the line: doorprobe.zs mode 16) was held by its back at 48;
                                        # 72 leaves the wall's top 8 deep between it and the lane's fence (y 448..456)
DEPOT_POST_TOP = 96                     # the depot's first-aid post's niche: its top over the ground (MAP22's 120 until
                                        # task depot-fence: the plate over it is on the ground storey, under 168)
BRICKS = ("AJQB", "AJJ1DB0", "AJBRICK")  # the yard's plain brick, as the maps write it


def face_name(face, t):
    """The garage's face `face` ("N", "W", "E") at the time `t` ("0" by day, "" forty years on)."""
    return f"AJBG{face}{t}"


def at_line(m, cp, a, b):
    """The keys of m.lineprops lying on the edge a-b (cp's common frame), with their props."""
    A, B = cp.P(a), cp.P(b)
    return [(k, v) for k, v in m.lineprops.items() if len(k) == 2 and all(ajarmap._on(frozenset((A, B)), q, q) for q in k)]


def roof3d(m, sectors, bottom, top, *, tag, control, light, under="AJBOARD", over="AJTRIMF", sides=None):
    """A roof under the open sky (the depot's porch, YELLOW's canopy, a squeeze's head): each of `sectors` gets the
    sky at SKY_TOP and the tag of a solid 3D floor from `bottom` to `top` (Sector_Set3dFloor(tag, 1, 1 + 16, 255), as
    ajarmap.bus_body's heads: its sides each line's upper texture, no light effects); its control sector at `control`
    (64 square, off the map). `sides`: the upper of every line round them that has none (the roof's edge)."""
    for i in sectors:
        s = m.sectors[i]
        ids = str(s["raw"].get("moreids", "")).split()
        s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(tag)]))
        s.update(ceil=SKY_TOP, ctex="F_SKY1", lift=0)
        if sides:
            poly = m.polys[i]
            for a, b in zip(poly, poly[1:] + poly[:1]):
                q = props_at(m, a, b)
                if not q.get("upper"):
                    m.line(a, b, upper=sides)
    cx, cy = control
    m.sector(rect(cx, cy, cx + 64, cy + 64), floor=bottom, ceil=top, light=light, wall=sides or "AJTRIM", ftex=under,
             ctex=over)
    m.line((cx, cy), (cx, cy + 64), special=160, args=(tag, 1, 1 + 16, 255))


def roof_over(m, cp, box, bottom, top, *, tag, control, light, under="AJBOARD", over="AJTRIMF", sides=None):
    """roof3d() over every sector inside `box` (cp's time) whose ceiling is `bottom` (a porch, a canopy). Returns
    them."""
    got = [i for i, b in sectors_in(m, box, cp).items() if m.sectors[i]["ceil"] == bottom]
    assert got, f"no roof to make at {box} (+{cp.dx}, {cp.dy}) from {bottom}"
    roof3d(m, got, bottom, top, tag=tag, control=control, light=light, under=under, over=over, sides=sides)
    return got


def sectors_in(m, box, cp):
    """The sectors inside `box` (cp's common frame): {index: bbox}."""
    bx = at(box, cp)
    return {i: bbox(p) for i, p in enumerate(m.polys) if inside(bbox(p), bx)}


def band(m, cp, *, fence, brick, top, west, east, t, light, low=(), leaf=(), porch=None, porch_brick=None,
         entered=True, tags=None, control=None):
    """The depot's wall under the fence (BAND_BOX, cp's time): every part of it no sector of the gate, the wicket or
    YELLOW's far side holds is a sector of the wall's top, its floor at FENCE_TOP under the sky at SKY_TOP (its own
    flat `top`); what is in it opened to the sky: the sectors in the boxes `low` (YELLOW's stub and reveal) under the
    sky at their own ceiling (the door's head), the boxes `leaf` left to the map (the gate's leaf), every other one
    under the sky at SKY_TOP, its head a 3D floor where it was lower than the fence (tags from tags[0], control
    sectors from `control`: a squeeze's), a closed one the wall's top. Each line of the wall's top: on the lane's side
    the fence (`fence`; the pieces with a picture keep it, as their lower; `porch_brick` under the depot's porch,
    `porch` its x), on the yard's side the yard's brick (`brick`, laid from the yard's sky), on a passage's side its own
    wall; the ends at x +-632 the houses' sides (`west`, `east`), over the yard's corners the wings' ends (the range's
    bay, `t`). Every one blocks monsters, floaters and sound; with `entered` False (the yard never entered) the
    fence's whole line too. Returns (the wall's sectors, the next free tag)."""
    have = sectors_in(m, BAND_BOX, cp)
    bx = at(BAND_BOX, cp)
    for p in m.polys:
        b = bbox(p)
        assert inside(b, bx) or b[2] <= bx[0] or b[0] >= bx[2] or b[3] <= bx[1] or b[1] >= bx[3], \
            f"the depot's wall (+{cp.dx}, {cp.dy}): a sector across its edge {b}"
    tag = tags[0] if tags else 0
    lows = [at(b, cp) for b in low]
    leaves = [at(b, cp) for b in leaf]
    heads, closed = {}, []
    for i, b in have.items():
        assert is_rect(m.polys[i]), f"the depot's wall (+{cp.dx}, {cp.dy}): a sector that is not a rectangle {b}"
        s = m.sectors[i]
        if any(inside(b, x) for x in leaves):
            continue
        if any(inside(b, x) for x in lows):
            s["ctex"] = "F_SKY1"
            continue
        if s["floor"] >= s["ceil"]:
            s.update(floor=FENCE_TOP, ceil=SKY_TOP, ctex="F_SKY1", ftex=top, side=s["wall"])
            closed.append(i)
            continue
        if s["ceil"] < FENCE_TOP:
            heads.setdefault((s["ceil"], s["ctex"], s["wall"]), []).append(i)
        s.update(ceil=SKY_TOP, ctex="F_SKY1")
    for k, ((c, flat, wall), idx) in enumerate(sorted(heads.items())):
        assert tags and tag < tags[1], f"the depot's wall: a head from {c} with no tag for it"
        roof3d(m, idx, c, FENCE_TOP, tag=tag, control=(control[0], control[1] + 96 * k), light=light, under=flat,
               sides=wall)
        tag += 1
    x1, y1, x2, y2 = at(BAND_BOX, cp)
    pb = at(CANOPY_PIER, cp)
    for i, b in have.items():
        assert inside(b, pb) or b[2] <= pb[0] or b[0] >= pb[2] or b[3] <= pb[1] or b[1] >= pb[3], \
            f"the depot's wall (+{cp.dx}, {cp.dy}): a sector across the pier's edge {b}"
    xs = sorted({x1, x2, pb[0], pb[2]} | {c for b in have.values() for c in (b[0], b[2]) if x1 < c < x2})
    ys = sorted({y1, y2} | {c for b in have.values() for c in (b[1], b[3]) if y1 < c < y2})
    rects = []
    for c1, c2 in zip(ys, ys[1:]):
        row = []
        for u1, u2 in zip(xs, xs[1:]):
            free = not any(b[0] <= u1 and u2 <= b[2] and b[1] <= c1 and c2 <= b[3] for b in have.values())
            if free and row and row[-1][2] == u1 and u1 not in (pb[0], pb[2]):    # (the pier's cells its own)
                row[-1][2] = u2
            elif free:
                row.append([u1, c1, u2, c2])
        rects += [tuple(r) for r in row]
    first = len(m.sectors)
    for r in rects:
        m.sector(rect(*r), floor=FENCE_TOP, ceil=SKY_TOP, ctex="F_SKY1", ftex=top, wall=fence, side=fence, light=light)
    band_ids = set(range(first, len(m.sectors))) | set(closed)
    stop = dict(blockmonsters=True, blockfloaters=True, blocksound=True)
    lane_y, yard_y = cp.P((0, 448))[1], cp.P((0, 544))[1]
    px = (cp.P((porch[0], 0))[0], cp.P((porch[1], 0))[0]) if porch else None

    def mark(a, b, replace=None, lane=False, **props):
        """The edge a-b (the map's coordinates) of the wall's top: its pieces keep their pictures, as lowers (but for a
        piece of the plain `replace`: the fence's under the porch is the porch's brick, as MAP22's). `lane`: the
        fence's face from the lane, its lowers pegged to the fence's top (a one-sided piece's dontpegbottom goes: as a
        lower it would hang the picture from the lane's sky)."""
        key = frozenset((a, b))
        # a line of another thing's that runs on past the edge (YELLOW's canopy's south side along the yard's wall): its
        # part on the edge gets a key of its own, so that the edge's pictures are laid there and not that line's
        ax = 0 if a[1] == b[1] else 1 if a[0] == b[0] else None
        if ax is not None:
            lo, hi = sorted((a[ax], b[ax]))
            for k, v in list(m.lineprops.items()):
                if len(k) != 2:
                    continue
                q1, q2 = tuple(k)
                if q1[1 - ax] != a[1 - ax] or q2[1 - ax] != a[1 - ax] or q1[ax] == q2[ax]:
                    continue
                klo, khi = sorted((q1[ax], q2[ax]))
                o1, o2 = max(lo, klo), min(hi, khi)
                if o1 < o2 and not (lo <= klo and khi <= hi) and not (klo <= lo and hi <= khi):
                    e1, e2 = list(a), list(a)
                    e1[ax], e2[ax] = o1, o2
                    e1, e2 = tuple(e1), tuple(e2)
                    m.cut(e1, e2)
                    m.lineprops.setdefault(frozenset((e1, e2)), {k2: v2 for k2, v2 in v.items() if k2 != "exact"})
        own = [(k, v) for k, v in m.lineprops.items() if len(k) == 2 and k != key and
               all(ajarmap._on(key, q, q) for q in k)]
        for k, v in own:
            if "mid" in v:
                if "lower" not in v:
                    v["lower"] = v["mid"]
                del v["mid"]
                v.pop("midboth", None)
            v.update(stop)
            if lane:
                v.pop("dontpegbottom", None)
            if replace is not None and v.get("lower") == replace and "lower" in props:
                v["lower"] = props["lower"]
            for f in ("lower", "dontpegbottom", "back", "lowery"):
                if f in props and f not in v:
                    v[f] = props[f]
        p = m.lineprops.setdefault(key, {})
        if "mid" in p:
            if "lower" not in p:
                p["lower"] = p["mid"]
            del p["mid"]
            p.pop("midboth", None)
        if lane:
            p.pop("dontpegbottom", None)
        for f, val in props.items():
            p.setdefault(f, val)
        p.update(stop)

    for k, i in enumerate(sorted(band_ids)):
        bx1, by1, bx2, by2 = bbox(m.polys[i])
        for a, b in (((bx1, by1), (bx2, by1)), ((bx2, by1), (bx2, by2)), ((bx2, by2), (bx1, by2)),
                     ((bx1, by2), (bx1, by1))):
            if a[1] == b[1] == lane_y:                              # the fence, from the lane
                lo, hi = sorted((a[0], b[0]))
                if px and lo < px[1] and hi > px[0]:
                    for u, v in ((lo, max(lo, px[0])), (max(lo, px[0]), min(hi, px[1])), (min(hi, px[1]), hi)):
                        if u < v:
                            m.cut((u, lane_y), (v, lane_y))
                            under = px[0] <= u and v <= px[1]
                            mark((u, lane_y), (v, lane_y), replace=fence if under else None, lane=True,
                                 lower=porch_brick if under else fence)
                else:
                    mark(a, b, lane=True, lower=fence)
            elif a[1] == b[1] == yard_y:                            # the yard's south wall, or a wing's end
                lo, hi = sorted((a[0], b[0]))
                yx1, yx2 = cp.P((YARD_BOX[0], 0))[0], cp.P((YARD_BOX[2], 0))[0]
                for u, v in ((lo, max(lo, yx1)), (max(lo, yx1), min(hi, yx2)), (min(hi, yx2), hi)):
                    if u >= v:
                        continue
                    m.cut((u, yard_y), (v, yard_y))
                    if yx1 <= u and v <= yx2:
                        mark((u, yard_y), (v, yard_y), lower=brick, dontpegbottom=True, back=i,
                             **({"lowery": BRICK_LOOK_Y} if brick == BRICK_LOOK else {}))
                    else:                                           # a wing's end over the fence's last 120
                        ajarmap.depot_front(m, (u, yard_y), (v, yard_y), t=t, phase=DEPOT_PHASE + cp.dx, part="mid")
                        for kk, vv in at_line(m, Here(m), (u, yard_y), (v, yard_y)):
                            vv.update(stop)
            elif a[0] == b[0] and a[0] in (x1, x2):                 # a house's side at the lane's end
                m.line(a, b, mid=west if a[0] == x1 else east, **stop)
            else:                                                   # a passage's side: its own wall, from its floor
                mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
                nx, ny = (b[1] - a[1]), -(b[0] - a[0])
                n = (nx * nx + ny * ny) ** 0.5
                j = sector_at(m, (mx + nx / n, my + ny / n))
                j = j if j is not None and j != i else sector_at(m, (mx - nx / n, my - ny / n))
                mark(a, b, lower=m.sectors[j]["wall"] if j is not None and j != i else fence)
    if not entered:                                                 # the fence's whole line holds a flyer
        for k, v in at_line(m, cp, (BAND_BOX[0], 448), (BAND_BOX[2], 448)):
            v.update(stop)
        m.line(cp.P((BAND_BOX[0], 448)), cp.P((BAND_BOX[2], 448)), **stop)
    # the pier over YELLOW's canopy (CANOPY_PIER): the wall's cells in it and YELLOW's reveal (the `low` box's sector
    # on the yard's face, its ceiling the door's head) take a solid 3D floor from the wall's top to CANOPY_PIER_TOP, its
    # sides the coping (the upper of each line round them), its top the wall's top, its bottom over the doorway the
    # head's trim: no sky between the door's head and the canopy. As ajarmap.bus_body's door places: the stub behind
    # the portal line keeps its ceiling (and its sky) at the door's head, so that the portal stays as high as the door
    pier = [i for i in band_ids if inside(bbox(m.polys[i]), pb)]
    reveal = [i for i, b in have.items() if any(inside(b, x) for x in lows) and inside(b, pb)
              and yard_y in (b[1], b[3]) and m.sectors[i]["ceil"] == FENCE_TOP]
    assert pier, f"the depot's wall (+{cp.dx}, {cp.dy}): no cell of it under the pier"
    assert len(reveal) <= 1, f"the depot's wall (+{cp.dx}, {cp.dy}): YELLOW's reveal not one sector {reveal}"
    assert tags and tag < tags[1], f"the depot's wall (+{cp.dx}, {cp.dy}): no tag for the pier ({tag}, {tags})"
    m.cut((pb[0], lane_y), (pb[2], lane_y))                         # its face over the fence: the fence's concrete
    m.line((pb[0], lane_y), (pb[2], lane_y), upper=pier_face(t, lane=True))
    roof3d(m, pier + reveal, FENCE_TOP, CANOPY_PIER_TOP, tag=tag, control=(control[0], control[1] + 96 * len(heads)),
           light=light, under="AJTRIMF", over=top, sides=pier_face(t))
    tag += 1
    return sorted(band_ids), tag


def gate_leaf(m, cp, *, leaf, light, shut=True, open_at=None, tag=0, cause_floors=None, ftex=None, channel=None):
    """The bus gate's leaf (x 128..256, y 448..464; task depot-fence: until then a ceiling, a column of the sky under
    the open sky over it) its floor, as MAP28's blinds since the squares' join: shut at the fence's top under the sky,
    open sunk to the ground; its face blocks USE (a shut leaf no lower than the fence). `cause_floors` (shut, open):
    a long cause's sector (tag) moves it (ajarthen.heights, hold: it does not come up under anything); else it stands
    shut, or at `open_at`. Its channels (x 128, 256) the trim. `ftex`, `channel`: its top and its channels' faces; by
    default the trim's, and NOW's (the leaf the rusted AJ22GSN) GATE_NOW's: its top rusted through, its channels the
    broken concrete of the jambs. Returns its sector."""
    now = leaf == "AJ22GSN"
    ftex = ftex or (GATE_NOW["leaf"] if now else "AJTRIMF")
    channel = channel or (GATE_NOW["jamb"] if now else "AJTRIM")
    import ajarthen
    gx1, gx2 = DGATE
    raw = dict(ajarthen.heights(floors=cause_floors, hold=True), user_leaf=1) if cause_floors else {}   # (then.zs:
    # user_leaf, it sounds as the leaf it was: open going down, close and thud coming up to shut)
    floor = FENCE_TOP if shut else (open_at or 0)
    i = cp.sector(rect(gx1, 448, gx2, 464), floor=floor, ceil=SKY_TOP, ctex="F_SKY1", light=light, wall=leaf,
                  side=leaf, ftex=ftex, id=tag, raw=raw)
    cp.line((gx1, 448), (gx2, 448), lower=leaf, blockuse=True, exact="lower")     # (one picture, whatever cuts it)
    for x in DGATE:
        cp.line((x, 448), (x, 464), lower=channel)
    return i


# The bus gate's passage NOW (task notes-square, 2026-12-16; Vadim in MAP22 NOW, of the opening and its steps: opened
# THEN and left so for forty years, it looked new): its jambs the wall's concrete broken back, the steps worn, cracked,
# moss and grass in their joints, the dirt washed in at the foot (gfx_squarefix). THEN the trim's clean steel stays
GATE_NOW = dict(jamb="AJ22GJN", riser="AJ22GRN", tread="AJ22GTN", foot="AJ22GDN", leaf="AJ22GKN")
GATE_STEPS = ((464, 480, 16), (480, 496, 32), (496, 544, YARD_D))      # the passage's steps: y1, y2, the floor


def gate_steps(cp, *, light, ceil, now):
    """The three steps behind the bus gate's leaf, in the wall's thickness, up to the yard's ground (MAP22's, and
    MAP10's behind its shut leaf): THEN the trim, NOW as forty years left them (GATE_NOW). Their jambs are the lowers
    of the wall's cells beside them (band(): a passage's side its own wall), each laid from the wall's top."""
    gx1, gx2 = DGATE
    for k, (y1, y2, f) in enumerate(GATE_STEPS):                    # (NOW the lowest, at the leaf's foot, dirt)
        cp.sector(rect(gx1, y1, gx2, y2), floor=f, ceil=ceil, light=light,
                  wall=GATE_NOW["jamb"] if now else "AJTRIM",
                  ftex=GATE_NOW["foot" if k == 0 else "tread"] if now else "AJTRIMF", ctex="AJTRIMF")
    if now:
        for y in (480, 496):                                        # the risers
            cp.line((gx1, y), (gx2, y), lower=GATE_NOW["riser"])
        for x in DGATE:                                             # the jambs, laid by their place along the wall
            cp.line((x, 464), (x, 544), lower=GATE_NOW["jamb"], exact=True)


def standin_yard(m, cp, *, t, light, floor_flat):
    """The yard where no map enters it (MAP29, MAP30): MAP22's yard as scenery, its ground at YARD_D under the sky at
    SKY_TOP, its three faces the garage's and its wings' (garage()). Nothing in it: no line of it is seen from below
    GROUND_TOP (from the lane over the fence the wings' faces from about 183 up, the garage's from about 330), so its
    buses, benches, lamps and what hangs on its walls are left out."""
    x1, y1, x2, y2 = at((-640, 544, 640, 992), cp)
    for p in m.polys:
        b = bbox(p)
        assert b[2] <= x1 or b[0] >= x2 or b[3] <= y1 or b[1] >= y2, \
            f"the depot's yard as scenery (+{cp.dx}, {cp.dy}): a sector of the map's own in its place {b}"
    i = cp.sector(rect(*YARD_BOX), floor=YARD_D, ceil=SKY_TOP, ctex="F_SKY1", light=light, wall=face_name("N", t),
                  ftex=floor_flat)
    garage(m, cp, t=t)
    return i


def garage(m, cp, *, t):
    """The yard's three faces the garage's (north) and its wings' (west, east), from the yard's ground to the sky at
    SKY_TOP: each face one picture (face_name, laid along it by its place: whole=); what is drawn on the yard's walls
    (DRESSED, by its plain name) on the ground storey, each its own picture laid exact; the brick over and under an
    opening in a face (a niche, a hole, a cache) the face's picture as its upper and lower. Once every sector on the
    faces is made. Returns the pieces dressed."""
    dressed = []
    if t == "0":                # by day the look's bay board on the west wing and NO SMOKING on the east (MAP22's THEN look
        for kind in ("bays", "nosmoke"):            # drew them on the depot's walls; since task depot-fence on its wings)
            f, s0, e0, nm = DRESSED[kind]
            a, b = FACES[f]
            ux, uy = (b[0] - a[0]) / abs(b[0] - a[0] + b[1] - a[1]), (b[1] - a[1]) / abs(b[0] - a[0] + b[1] - a[1])
            p0, p1 = (a[0] + ux * s0, a[1] + uy * s0), (a[0] + ux * e0, a[1] + uy * e0)
            cp.cut(p0, p1)
            cp.line(p0, p1, mid=nm, exact=True)
            dressed.append((f, s0, e0, nm))
    for face, (a, b) in FACES.items():
        name = face_name(face, t)
        A, B = cp.P(a), cp.P(b)
        whole = (A, B)
        key = frozenset((A, B))

        def along(q):
            return abs(q[0] - A[0]) + abs(q[1] - A[1])
        nx, ny = -(B[1] - A[1]), B[0] - A[0]
        n = (nx * nx + ny * ny) ** 0.5
        nx, ny = nx / n, ny / n                                 # the face's outside (the yard on its right)
        for k, v in at_line(m, cp, a, b):
            lo, hi = sorted(along(q) for q in k)
            if all(v.get(part) is None for part in ("mid", "upper", "lower")):
                # a piece with props of its own but no picture (MAP28's notch of the stand, its mouth): the face's
                (u, w) = tuple(k)                               # as every other piece's below
                if sector_at(m, ((u[0] + w[0]) / 2 + nx, (u[1] + w[1]) / 2 + ny)) is None:
                    v.update(mid=name, whole=whole)
                else:
                    v.update(upper=name, lower=name, whole=whole, dontpegtop=True, dontpegbottom=True)
                continue
            for part in ("mid", "upper", "lower"):
                tex = v.get(part)
                if tex is None:
                    continue
                d = DRESSED.get(tex)
                if d:
                    f, s0, e0, nm = d
                    assert f == face and (s0, e0) == (lo, hi), f"the garage: {tex} at {face} {lo}..{hi}, not {s0}..{e0}"
                    v[part] = nm
                    v["exact"] = True
                    v.pop("whole", None)
                    dressed.append((face, lo, hi, nm))
                elif tex in BRICKS:
                    v[part] = name
                    v.pop("exact", None)
                    v["whole"] = whole
                else:
                    continue
                if part == "upper":
                    v["dontpegtop"] = True
                if part == "lower":
                    v["dontpegbottom"] = True
        # every other piece of the face: one-sided, the face as its middle; two-sided, as its upper and lower
        for poly in m.polys:
            for p, q in zip(poly, poly[1:] + poly[:1]):
                e = frozenset((p, q))
                if p == q or not ajarmap._on(key, p, q) or e in m.lineprops or \
                        any(len(k) == 2 and k != key and ajarmap._on(k, p, q) for k in m.lineprops):
                    continue
                # (by its pieces between the corners of what lies behind it: an edge of the yard's sector can run
                # past a niche into blind wall, MAP28's notch of the stand; two-sided there, one-sided beside it)
                cuts = sorted({p, q} | {c for other in m.polys for c in other if ajarmap._on(e, c, c)},
                              key=lambda c: abs(c[0] - p[0]) + abs(c[1] - p[1]))
                for u, w in zip(cuts, cuts[1:]):
                    if len(cuts) > 2 and (frozenset((u, w)) in m.lineprops or any(
                            len(k) == 2 and k != key and ajarmap._on(k, u, w) for k in m.lineprops)):
                        continue                                # (a piece that has its own: the FD door's)
                    mx, my = (u[0] + w[0]) / 2, (u[1] + w[1]) / 2
                    if sector_at(m, (mx + nx, my + ny)) is None:
                        m.line(u, w, mid=name, whole=whole)
                    else:
                        m.line(u, w, upper=name, lower=name, whole=whole, dontpegtop=True, dontpegbottom=True)
    return dressed


POOLS = ((112, 25), (80, 50), (48, 80))     # MAP10's pools of lamplight (map_return_square.POOLS): half-width, + light


def pools(m, cp, base):
    """NOW the pools of lamplight round every lamp (LAMPS) on the open ground (as MAP29's NOW and MAP30's lane): each
    open-air sector of the place cut along the pools' edges, each piece in a pool lit base + its step, never darker
    than it was."""
    box = at(SQUARE_BOX, cp)
    rings = [((x - d + cp.dx, y - d + cp.dy, x + d + cp.dx, y + d + cp.dy), base + up)
             for d, up in POOLS for x, y in LAMPS]
    todo = [i for i, p in enumerate(m.polys) if open_top(m, i) and inside(bbox(p), box)
            and not m.sectors[i].get("d_bus") and is_rect(p)]
    keep = front_lights(m, cp)
    n = 0
    for i in todo:
        x1, y1, x2, y2 = bbox(m.polys[i])
        mine = [(r, lt) for r, lt in rings if r[0] < x2 and r[2] > x1 and r[1] < y2 and r[3] > y1]
        if not mine:
            continue
        xs = sorted({x1, x2} | {c for r, lt in mine for c in (r[0], r[2]) if x1 < c < x2})
        ys = sorted({y1, y2} | {c for r, lt in mine for c in (r[1], r[3]) if y1 < c < y2})

        def mark(c1, d1, c2, d2, props):
            nonlocal n
            lit = [lt for r, lt in mine if r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3]]
            if lit and max(lit) > props["light"]:
                props["light"] = min(255, max(lit))
                n += 1
        split_rect(m, i, xs, ys, mark)
    keep_front_lights(m, keep)
    return n


def front_lights(m, cp):
    """Before the pools: a pool lights the ground, not the fronts over it. Every house's front on the open ground
    (cp's time) keeps the light it had (the ground's before the pools), top to bottom, with no step at a pool's edge
    (2026-12-13: the depot's front NOW stood in bands of 150 to 230 under the lane's two lamps; MAP30 NOW the same
    until the squares' join, its own pools calling this too). Returns {line: light} for keep_front_lights()."""
    rects = square_rects(m, cp)
    keep = {}
    for f, b in rects.items():
        if not m.sectors[f].get("d_house"):
            continue
        for side, j, (a, b2) in beside(rects, f):
            if open_top(m, j):
                for key in front_keys(m, a, b2):
                    keep.setdefault(key, m.sectors[j]["light"])
    return keep


def keep_front_lights(m, keep):
    """After the pools: each front of front_lights() lit as it was (the line's own light, udmf `lit`)."""
    for key, lt in keep.items():
        m.lineprops[key].setdefault("lit", lt)


def front_keys(m, a, b):
    """The written lines with a top-pegged upper (a front) that lie on the edge a-b and overlap it."""
    horiz = a[1] == b[1]
    c, lo, hi = (a[1], min(a[0], b[0]), max(a[0], b[0])) if horiz else (a[0], min(a[1], b[1]), max(a[1], b[1]))
    out = []
    for k, v in m.lineprops.items():
        if len(k) != 2 or not (v.get("upper") and v.get("dontpegtop")):
            continue
        p1, p2 = tuple(k)
        if horiz and p1[1] == p2[1] == c:
            u1, u2 = sorted((p1[0], p2[0]))
        elif not horiz and p1[0] == p2[0] == c:
            u1, u2 = sorted((p1[1], p2[1]))
        else:
            continue
        if min(u2, hi) > max(u1, lo):
            out.append(k)
    return out


def block_bus(m, cp, *, tag, control, livery):
    """The bus a block at the copy cp: its body and the door rooms' heads (ajarmap.bus_body), once every room in its
    footprint is made; each door room's head recorded (d_head: from its old ceiling to the roof) for look22's hook."""
    rooms = {i: s["ceil"] for i, (p, s) in enumerate(zip(m.polys, m.sectors)) if inside(bbox(p), at(BUS_BOX, cp))}
    nxt = ajarmap.bus_body(m, *cp.P(BUS_BOX[:2]), sky=SKY_TOP, tag=tag, control=control, livery=livery)
    for i, c in rooms.items():
        if m.sectors[i].get("d_bus") == "room":
            m.sectors[i]["d_head"] = (c, ajarmap.BUS_H)
            stone_down(m, i)
    return nxt


def stone_down(m, i):
    """A door room's back once the bus is a block: a middle picture there (MAP22 NOW's Doom stone in a door that was
    a way THEN, map_dayreturn.stone) hangs in the line's opening, and with the body's top at BUS_H behind it and the
    room's sky at SKY_TOP that opening is over the roof: the stone stood on the bus as a tall dark box (seen from the
    square over the bus, 2026-12-13). It goes to the lower instead: the room's side of the back, from the body's top
    down, under the room's head."""
    poly = m.polys[i]
    for a, b in zip(poly, poly[1:] + poly[:1]):
        key = frozenset((tuple(a), tuple(b)))
        props = m.lineprops.get(key)
        if not props or not props.get("mid") or "special" in props:
            continue
        (ax, ay), (bx, by) = a, b
        n = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
        mx, my, ux, uy = (ax + bx) / 2, (ay + by) / 2, -(by - ay) / n / 2, (bx - ax) / n / 2
        across = [j for j in (sector_at(m, (mx + ux, my + uy)), sector_at(m, (mx - ux, my - uy))) if j != i]
        if across and across[0] is not None and m.sectors[across[0]].get("d_bus") == "body":
            props["lower"] = props.pop("mid")
            props.pop("midboth", None)


def sky_rule(m, cp, *, now):
    """The square's open air (MAP30's sky rule, map_asyouwere.sky_rule, for this square at either time): no sky in the
    square's box lower than SKY_TOP, but the stubs behind the bus's doors (their portal as high as the door, their
    ceiling the sky at the door's height, inside the bus); every closing strip a house's foot (SKY_LOW under the
    soffit, at most RING across, inside its house's box), every edge of a foot on open ground at SKY_TOP with its
    house's front, top-pegged; each house there; the bus a block: its footprint the body (its floor BUS_H under the
    sky at SKY_TOP) and the door rooms (the sky at SKY_TOP, a 3D floor's tag for their heads); nothing blocking across
    the lane (y 192) or across the pockets, the pockets whole, at the ground's height; between the street's fronts no
    house over the street's mouth, the returns carrying their fronts, the fence from the west front to the west pier,
    the iron gate (THEN) or the fence panel (NOW) between the piers. Returns the bus's sectors, the feet, the fronts."""
    rects = square_rects(m, cp)
    lows, feet = 0, []
    for i, b in rects.items():
        s = m.sectors[i]
        if s.get("d_house"):
            box = at({name: box for name, box, tex in HOUSES}[s["d_house"]], cp)
            assert s["ceil"] == SKY_LOW and s["ctex"] == SOFFIT and min(b[2] - b[0], b[3] - b[1]) <= RING \
                and inside(b, box), f"the square's sky rule: a house's foot that is not one: {b} {s['ceil']} {s['ctex']}"
            feet.append(i)
            continue
        if inside(b, at(BUS_BOX, cp)):
            if s.get("d_bus_stub"):
                ok = s["ctex"] == "F_SKY1" and s["ceil"] == s["floor"] + ajarmap.DOOR_H
            elif s.get("d_bus") == "body":
                ok = open_top(m, i) and s["floor"] == ajarmap.BUS_H
            else:
                ok = s.get("d_bus") == "room" and open_top(m, i) and str(s["raw"].get("moreids", "")).split()
            assert ok, f"the square's sky rule: the bus is no block at {b}: {s.get('d_bus')} {s['floor']} {s['ceil']}"
            lows += 1
            continue
        assert s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP, \
            f"the square's sky rule: an open-air sector under a sky at {s['ceil']} where a house should stand: {b}"
    for name, box, tex in HOUSES:
        assert any(m.sectors[i]["d_house"] == name for i in feet), f"the square's sky rule: no house on the {name} side"
    n = 0
    for i in feet:
        tex = {name: tex[now] for name, box, tex in HOUSES}[m.sectors[i]["d_house"]]
        for side, j, (a, b) in beside(rects, i):
            if open_top(m, j):
                if tex == MUSEUM_NOW:
                    front_covers(m, a, b, {f"AJ29QM{v}" for v in set(MUSEUM_BAYS)})
                else:
                    p = props_at(m, a, b)
                    assert p.get("upper") == tex and p.get("dontpegtop"), \
                        f"the square's sky rule: a house's foot {rects[i]} borders open ground at {a}-{b} with no front ({p})"
                n += 1
    lane_y, (px1, px2) = 192 + cp.dy, (-640 + cp.dx, 640 + cp.dx)
    across = [k for k, v in m.lineprops.items() if v.get("blocking") and len(k) == 2
              and all(q[1] == lane_y and px1 <= q[0] <= px2 for q in k)]
    assert not across, f"the square's sky rule: something blocking across the lane: {across}"
    for box in ((-640, -48, -400, 192), (400, -48, 640, 192)):      # the pockets past the bus's ends, whole
        bx = at(box, cp)
        part = [r for r in rects.values() if inside(r, bx)]
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in part) == (bx[2] - bx[0]) * (bx[3] - bx[1]) and \
            all(m.sectors[i]["floor"] == 0 for i, r in rects.items() if inside(r, bx)), \
            f"the square's sky rule: a pocket not whole {box}"
    wf, ef = HS["WF"], HS["EF"]
    box = at((wf, GATE_BACK, ef - RING, GATE_Y + 32), cp)
    for i, p in enumerate(m.polys):
        b = bbox(p)
        if inside(b, box):
            s = m.sectors[i]
            assert open_top(m, i) and not s.get("d_house"), \
                f"the square's sky rule: over the street's mouth a house's foot, a soffit or a low sky {b} {s['ceil']}"
    for (a, b), tex in ((((wf, GATE_Y), (wf, GATE_Y + RING)), "AJ29QW"), (((ef - RING, GATE_Y), (ef, GATE_Y)), HOUSES_E)):
        p = props_at(m, cp.P(a), cp.P(b))
        assert p.get("upper") == tex and p.get("dontpegtop"), f"the square's sky rule: no return at {a}-{b} ({p})"
    fence = HS_LOOK[now]["fence"]
    runs = ((wf, -64, fence), (-64, 0, "AJQFB"), (0, GATE_PIERS[0][0], fence)) if now else \
        ((wf, GATE_PIERS[0][0], fence),)
    for (a, b), tex, part in [(((u, GATE_Y), (v, GATE_Y)), tx, "lower") for u, v, tx in runs] + \
            [(((GATE[0], GATE_BACK), (GATE[1], GATE_BACK)), GATE_PANEL if now else GATE_BARS, "mid")]:
        p = m.lineprops.get(frozenset((cp.P(a), cp.P(b))), {})
        assert p.get(part) == tex and p.get("blocking"), f"the square's sky rule: no fence or gate at {a}-{b} ({p})"
    return lows, len(feet), n


def finish(m, cp, *, now, livery, tag, control, light):
    """Once every room of the place is made (the bus's door rooms among them) and the depot's wall under the fence
    (band(): open ground under the sky, so no house's foot runs along the lane's north side): the bus a block, the sky
    raised, the houses round the square, NOW the lamps' pools, and the sky rule asserted. Returns (counts, the next
    free tag of the bus's heads)."""
    sides = special_sides(m, cp)
    nxt = block_bus(m, cp, tag=tag, control=control, livery=livery)
    counts = raise_square_sky(m, cp)
    feet, fronts = houses(m, cp, now=now)
    lit = pools(m, cp, light) if now else 0
    keep_fronts(m, sides)
    counts += sky_rule(m, cp, now=now) + (lit,)
    return counts, nxt


def sector_at(m, p):
    """The sector whose polygon holds the point p (not on an edge), or None."""
    x, y = p
    for i, poly in enumerate(m.polys):
        x1, y1, x2, y2 = bbox(poly)
        if not (x1 < x < x2 and y1 < y < y2):
            continue
        hit = False
        for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
            if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay):
                hit = not hit
        if hit:
            return i
    return None


def special_sides(m, cp):
    """Every line with a special in or at the square's box (cp's time), with a point just off its middle on its front
    side and one on its back. udmf faces a line's front to whichever of its two sectors was declared first; the
    splits of finish() (the sky's strips, NOW the pools) put pieces of the open ground at the end of the list, and a
    use line between the square and a room (a frame's line in the bus's doors: Use works from the front only) would
    turn round. keep_fronts() turns it back."""
    x1, y1, x2, y2 = at(SQUARE_BOX, cp)
    out = []
    for key, props in m.lineprops.items():
        if "special" not in props or "back" in props:
            continue
        (ax, ay), (bx, by) = sorted(key)
        if not all(x1 - 64 <= x <= x2 + 64 and y1 - 64 <= y <= y2 + 64 for x, y in ((ax, ay), (bx, by))):
            continue
        n = ((by - ay) ** 2 + (bx - ax) ** 2) ** 0.5
        mx, my, ux, uy = (ax + bx) / 2, (ay + by) / 2, -(by - ay) / n / 2, (bx - ax) / n / 2
        s1, s2 = sector_at(m, (mx + ux, my + uy)), sector_at(m, (mx - ux, my - uy))
        if s1 is None or s2 is None or s1 == s2:
            continue
        front, back = ((mx + ux, my + uy), (mx - ux, my - uy)) if s1 < s2 else ((mx - ux, my - uy), (mx + ux, my + uy))
        out.append((key, front, back))
    return out


def keep_fronts(m, sides):
    """Each line of special_sides() whose front would now face its back's side gets back=<that sector>."""
    for key, front, back in sides:
        f, b = sector_at(m, front), sector_at(m, back)
        if f is not None and b is not None and f > b:
            m.lineprops[key]["back"] = b


# =================================================================================================================
# MAP22'S FIXTURES AS NOW FINDS THEM, STANDING STILL (for a map with no THEN: MAP10). MAP22 works them at two times
# (map_dayreturn: the kiosk's shutter's handle, the stop's first-aid post, the depot's bus gate, each a long cause);
# NOW they are where THEN left them, and a map with no THEN has them as MAP22 NOW starts: the kiosk's handle dead on the
# fence piece east of the canopy, the first-aid post's niche open with its shutter rusted away to a stub under the box
# (empty: what MAP22 keeps in it is MAP22's), the depot's bus gate's leaf down in its channels (since task depot-fence
# a floor at the fence's top under the open sky: gate_leaf()). Nothing moves, nothing is used.
# =================================================================================================================
KIOSK_HANDLE = ((-256, -640), (-192, -640))
POST = ((224, -320), (224, -256), (1, 0), ((224, -384), (224, -320)))   # the stop's: its mouth a-b, into, its handle
POST_SILL, POST_TOP = 40, 120
DGATE = (128, 256)


def fixtures_now(m, cp, *, light):
    if not LOOK:
        return
    m.align |= {"AJ22FQN"}
    cp.cut(*KIOSK_HANDLE)
    cp.line(*KIOSK_HANDLE, mid="AJ22KLN", exact=True)
    a, b, out, handle = POST

    def at(p, d):
        return (p[0] + out[0] * d, p[1] + out[1] * d)
    nook = dict(floor=POST_SILL, light=light - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    cp.sector([a, b, at(b, 4), at(a, 4)], ceil=POST_TOP, wall="AJTRIM", **nook)
    cp.sector([at(a, 4), at(b, 4), at(b, 12), at(a, 12)], ceil=POST_TOP - 8, wall="AJ22FSN", **nook)
    cp.sector([at(a, 12), at(b, 12), at(b, 32), at(a, 32)], ceil=POST_TOP, wall="AJTRIM", **nook)
    for p in (a, b):
        cp.line(at(p, 4), at(p, 12), mid="AJTRIM")
    cp.line(a, b, upper="AJ22FQN", lower=FENCE, dontpegtop=True, dontpegbottom=True)
    cp.cut(*handle)
    cp.line(*handle, mid="AJ22HQN", exact=True)
    gate_leaf(m, cp, leaf="AJ22GSN", light=light, shut=True)           # its leaf down: a floor at the fence's top
