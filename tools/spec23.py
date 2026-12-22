"""MAP23's keepers' specimen room THEN: its furniture (PLAN.md, "MAP23: the keepers' specimen room"). The doorway, the
corridor and the stand-in room are tools/map_sleepingdogs.py's (section 8); the classic package's room, the study cut
from MAP27, is tools/map_parts.py's level23; the pictures are tools/gfx_spec23.py's and tools/gfx_study27.py's.

furnish() puts the same things into either room, at the very places they had in MAP27's study before the finds were
moved out of it (tools/eve27.py's study27 until 2026-12-21, commit d62a7d9b: ROW, TABLE, DESK are its numbers): the eight
plinths and pallets with their tags, the finds' table with its cards 9 to 11, the page on the desk. All places are in
MAP10's coordinates (id's Refueling Base, whose room it is) and go into the map by AT. Filled are 1 to 3 (ROSIE's
collar, DUKE's horn, TINY's prints, each with its card on the plinth's front) and 11 (the skull under its bell); every
other plinth, pallet and card stands bare."""
import math

AT = (-1408, 1280)                  # MAP10's (0, 0) in NOW's coordinates of MAP23 (both multiples of 64: a part's flats)
MOUTH = ((256, -704), (256, -576))  # the way in: the study's id's line 516, in the room's east wall
# the plain package's room (the stand-in), MAP10's coordinates: Ajar's own plain rectangle, 320 by 688, one floor
ROOM = (-64, -720, 256, -32)

FACE = 270                          # the plinths' fronts: south, to the way in
ROW = (("plinth", 208, -575), ("plinth", 96, -575), ("plinth", -16, -575),
       ("plinth", 40, -463), ("plinth", 152, -463),
       ("plinth", 28, -351), ("pallet", 160, -351),
       ("pallet", -16, -232))       # places 1 to 8
TABLE = (240, -232, 180)            # the finds' table: its middle, facing west
TABLE_BLOCKS = ((-50, -17, 17, 50), 16)
DESK, PAGE = (200, -110), (12, -2)  # G10's bare desk's middle; the page on it, along it and out of its middle line


class _Walls:
    """eve27.Dress's piece for walls of our own (map_parts._Walls, with an offset): each wall() a line a-b in MAP10's
    coordinates, its front side (into the room) on its right."""

    def __init__(self, dx, dy):
        self.dx, self.dy = dx, dy
        self.verts, self.lines, self.things = [], [], []

    def wall(self, a, b):
        self.verts += [(p[0] + self.dx, p[1] + self.dy) for p in (a, b)]
        self.lines.append(dict(v1=len(self.verts) - 2, v2=len(self.verts) - 1))
        return len(self.lines) - 1


def _art(key):
    """(args, height) of a part for study27.zs: gfx_spec23's or gfx_study27's."""
    import gfx_spec23 as G
    import gfx_study27 as S
    if key in G.PART_OF:
        i = G.PART_OF[key]
        s = G.PARTS[i][3]
        return (G.FIRST + i, s), G.draw(key).h * s / 100
    return ((S.index(key), S.scale(key)) if S.scale(key) else (S.index(key),)), S.height(key)


def _put(d, kind, key, x, y, z=0, angle=0, extra=()):
    import gfx_study27 as S
    args, h = _art(key)
    args = tuple(args) + (0,) * (2 - len(args)) + tuple(extra)
    t = dict(x=float(round(x + d.p.dx, 1)), y=float(round(y + d.p.dy, 1)), type=S.EDNUMS[kind],
             angle=int(round(angle)) % 360)
    t.update({f"arg{i}": a for i, a in enumerate(args) if a})
    if z:
        t["height"] = float(round(z, 1))
    d.p.things.append(t)
    d.placed.append(dict(row="SPEC", key=key, kind=kind, x=x, y=y, z=z, r=0, h=h, why=None))


def _box(d, x, y, W, D, H, top, front, back, end, z=0, face=FACE):
    """A box standing at (x, y), facing `face` (eve27._box): its top lying at z + H, its sides upright, each 0.5 inside its
    edge. Returns P(u, v): along the front and out of it."""
    a = math.radians(face)
    nx, ny = round(math.cos(a), 9), round(math.sin(a), 9)
    tx, ty = -ny, nx
    at_ = math.degrees(math.atan2(ty, tx))

    def P(u, v):
        return x + tx * u + nx * v, y + ty * u + ny * v
    _put(d, "flat", top, *P(0, 0), z + H, face)
    _put(d, "wall", front, *P(0, D / 2 - 0.5), z, face)
    _put(d, "wall", back, *P(0, -D / 2 + 0.5), z, face + 180)
    for s in (-1, 1):
        _put(d, "wall", end, *P(s * (W / 2 - 0.5), 0), z, at_ if s > 0 else at_ + 180)
    return P


def _row(d):
    import gfx_eve27body as Bd
    import gfx_spec23 as G
    import gfx_study27 as S
    for n, (kind, x, y) in enumerate(ROW, 1):
        # what stands on the plinth: at the plinth's very middle and before its top in the list. The engine paints sprites
        # back to front by their middles' distance, without depth: of two at one place the later in the list is painted
        # first, so this one is over the plinth's top from every side (a unit behind it, its foot went under the top)
        if n == 1:
            _put(d, "free", "collar", x, y, S.PLINTH_H, FACE)
        elif n == 2:
            _put(d, "free", "horn", x, y, S.PLINTH_H, FACE)
        elif n == 3:
            _box(d, x, y, G.SLAB_W, G.SLAB_D, G.SLAB_H, "print_top", "print_front", "print_back", "print_end",
                 z=S.PLINTH_H + G.REST_H - 1)
            _box(d, x, y, G.REST_W, G.REST_D, G.REST_H, "rest_top", "rest_side", "rest_side", "rest_end", z=S.PLINTH_H)
        if kind == "pallet":
            P = _box(d, x, y, S.PALLET_W, S.PALLET_D, S.PALLET_H, "pallet_top", "pallet_side", "pallet_side", "pallet_end")
            for u in (-24, 0, 24):
                d.put(None, "solid", *P(u, 0), 0, 16)
            depth, top = S.PALLET_D, S.PALLET_H
        else:
            P = _box(d, x, y, S.PLINTH_W, S.PLINTH_W, S.PLINTH_H, "plinth_top", "plinth_side", "plinth_side", "plinth_side")
            d.put(None, "solid", x, y, 0, S.PLINTH_W // 2)
            depth, top = S.PLINTH_W, S.PLINTH_H
        _put(d, "wall", f"tag{n}", *P(0, depth / 2 - 2), top, FACE)
        if n in G.CARD_TEXT:
            h = _art(f"card{n}")[1]
            _put(d, "wall", f"card{n}", *P(0, depth / 2 + 0.3), (top - h) / 2, FACE)
    x, y, face = TABLE
    P = _box(d, x, y, S.FT_W, S.FT_D, S.FT_H, "ft_top", "ft_front", "ft_back", "ft_end", face=face)
    us, r = TABLE_BLOCKS
    for u in us:
        d.put(None, "solid", *P(u, 0), 0, r)
    i = S.FIND_OF["lostsoul"]                                        # its card is 11, the last from the left as seen
    _put(d, "free", "lostsoul", *P((i - (len(S.FINDS) - 1) / 2) * S.FT_STEP, 1), S.FT_H, face)
    _put(d, "log", "page", DESK[0] + PAGE[0], DESK[1] + PAGE[1], Bd.DESK_H + 0.5, 270, extra=(1,))      # (1: MAP23's pages)


def _g10(d):
    """The control room's furniture as MAP27's study has it (eve27.g10), against the stand-in's own walls: in the classic
    package it comes with the part."""
    import eve27 as E
    x1, y1, x2, y2 = ROOM
    west, east = d.p.wall((x1, y1), (x1, y2)), d.p.wall((x2, y2), (x2, MOUTH[1][1]))
    kept = len(E.BODIES)
    E.furn(d, "switchboard", west, -468 - y1)
    E.sign(d, "recorder", west, -588 - y1)
    E.furn(d, "cabinet", east, y2 + 384)
    E.furn(d, "cabinet", east, y2 + 470)
    E.furn(d, "deskbare", xy=DESK, angle=270)
    d.wall("plate_control", west, -224 - y1, z=120)
    del E.BODIES[kept:]


WAY = 24                            # half the clear width the player is to have everywhere (48)


def _walked(placed, y1):
    """Every place's front, the table's cards and the page are reached from the mouth with WAY clear on every side, among the
    furniture's solid blocks and the room's walls (a grid of 4; both rooms are x -64..256 there; y1: the south wall)."""
    x1, x2, y2 = ROOM[0], ROOM[2], DESK[1]
    solid = [(t["x"], t["y"], t["r"] + WAY) for t in placed if t["kind"] == "solid"]

    def free(x, y):
        return x1 + WAY <= x <= x2 - WAY and y1 + WAY <= y <= y2 and \
            not any(abs(x - sx) < r and abs(y - sy) < r for sx, sy, r in solid)
    todo = [(MOUTH[0][0] - WAY, -640)]
    seen = set(todo)
    while todo:
        x, y = todo.pop()
        for q in ((x + 4, y), (x - 4, y), (x, y + 4), (x, y - 4)):
            if q not in seen and free(*q):
                seen.add(q)
                todo.append(q)
    spots = [(f"place {n}", x, y - (20 if k == "plinth" else 16)) for n, (k, x, y) in enumerate(ROW, 1)]
    spots += [("the table", TABLE[0] - 16, TABLE[1]), ("the page", DESK[0] + PAGE[0], DESK[1] - 13)]
    far = [w for w, x, y in spots if not any(math.hypot(x - a, y - b) <= WAY + 6 for a, b in seen)]
    assert not far, ("not reached with 48 clear", far)


def furnish(m, off, stand_in):
    """The specimen room's things into the map m (a udmf.Map), THEN lying `off` from NOW. `stand_in`: the plain package's
    room, the control room's furniture too. Returns what was placed (eve27.Dress.placed, MAP10's coordinates)."""
    import eve27 as E
    d = E.Dress(_Walls(AT[0] + off[0], AT[1] + off[1]))
    d.row = "SPEC"
    if stand_in:
        _g10(d)
    _row(d)
    if stand_in:                                                     # (the study's own G10 stands at the same places)
        _walked(d.placed, ROOM[1])
    for t in d.p.things:
        more = {"height": t["height"]} if "height" in t else {}
        m.thing(t["x"], t["y"], t["type"], angle=t["angle"], args=tuple(t.get(f"arg{i}", 0) for i in range(5)), **more)
    return d.placed
