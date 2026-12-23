"""The bench machine's body: a rig of the clock department's as a small brother of Machine 7 (the machine of MAP21's hall,
tools/map_longrun.py, and of MAP25's), for any map: body(). Blocks, not a picture on a wall: two towers (Machine 7's
wings) that stand out WING from the wall, 24 further than the mouth between them, lower than the room; between them the
head, up to the ceiling, with the rig's plate; under it the mouth, BACK deep to the wall. Every face its own picture
(tools/gfx_rig_body.py, AJRG...). MAP23's stock rigs 3 to 5 stand on it (tools/map_sleepingdogs.py, rig(); PLAN.md,
"MAP23: the keepers' story and the stock rigs"); so do MAP28's rig 2, a low hatch over a plinth (size "H"), and the check
frame beside it, no machine but an instrument round a doorway (size "C"; tools/check_frame.py; PLAN.md, "MAP28: the check
frame and rig 2, as built").
"""
import gfx_rig_body as pictures                                         # noqa: F401  (PLATES: the rigs that have a plate)

NAME = "AJRG"
WING, BACK = 48, 24                         # the towers' depth from the wall, the mouth's
SIZES = {"S": dict(mouth=64, high=96, tower=32, top=128),               # for what is up to 64 wide and 96 high
         "B": dict(mouth=128, high=128, tower=40, top=160),
         # rig 2: a hatch 64 by 56 over a sill of 24, deeper wings, the head 80 high (the plate, the tag under it)
         "H": dict(mouth=64, high=80, tower=32, top=128, wing=56, back=24),
         # the check frame: 8 of wall each side of the frame's 64, two posts 24 deep, the head 16
         "C": dict(mouth=80, high=96, tower=32, top=128, wing=24, back=16)}
HEAD = 64                                   # the head's picture: the room is the mouth's height and this (H: 80)


class Body:
    """What body() made, for the map: P(u, v) a point (u along the front to the right as one looks at the mouth, v out
    from the wall), box(u1, v1, u2, v2) a rectangle of them, half the mouth's half width, all the whole body's box,
    features for the room's fit(), mouth the mouth's sector."""

    def __init__(self, at, out, size):
        self.at, self.out, self.size = at, out, dict(SIZES[size])
        self.half = self.size["mouth"] // 2
        self.wide = self.half + self.size["tower"]
        self.wing, self.back = self.size.get("wing", WING), self.size.get("back", BACK)
        self.all = self.box(-self.wide, 0, self.wide, self.wing)
        self.features, self.mouth = [], None

    def P(self, u, v):
        (x, y), (ox, oy) = self.at, self.out
        return x - oy * u + ox * v, y + ox * u + oy * v

    def box(self, u1, v1, u2, v2):
        (a, b), (c, d) = self.P(u1, v1), self.P(u2, v2)
        return min(a, c), min(b, d), max(a, c), max(b, d)


def body(c, at, out, plate, *, size="S", dead=False, shut=None, floor=0, light=200, lit=None, ftex="AJTRIMF",
         ctex="AJTRIMF", raw=None, state=None, bare=0):
    """A rig's body in the copy `c` (ajarthen.Copy; or a udmf.Map with its room()) with its back's middle at `at` on a wall
    that faces `out` ((1, 0), (-1, 0), (0, 1) or (0, -1): the way the mouth looks); the room round it is `floor` and
    floor + the mouth's height + 64 high (S 160, B 192).
      plate  the number of the plate over the mouth: a key of gfx_rig_body.PLATES (its size must be `size`)
      size   "S": the mouth 64 by 96, towers 32 wide and 128 high; "B": 128 by 128, 40 and 160
      dead   the pictures: False new, True forty years on (rusted, its lamps out)
      shut   the mouth closed by the rusted shutter, 8 in from its front (default: as `dead`); else it is open to the
             wall, where the map puts what is in it (a throat, a frame's recess) from P(-half, 0) to P(half, 0)
      state  the pictures' last letter where it is neither new nor forty years on (rig 2's "O", stood down; the check
             frame's day, "5" or "3"); default by `dead`
      bare   the towers' fronts taken off: each tower a back 8 deep and before it a base this high, open over it
      light, ftex, ctex, raw   the mouth's sector's; lit: the pictures' own light (a dead machine in a dark room)
    A low hatch in place of the mouth: a sill in the rig's PLATES entry (rig 2's 24: an opening 64 by 56); the
    mouth's sector then stands on it, a panel of its own (AJRGF<plate>) under it.
    The map cuts the room round it with the returned Body's features in its fit(): the towers (raised sectors, marked
    d_rig=1) and the mouth's place, where the room has none (None)."""
    assert pictures.PLATES[plate][0] == size, (plate, size)
    b, sill = Body(at, out, size), (*pictures.PLATES[plate], 0)[4]
    s, T = b.size, state or ("N" if dead else "T")
    WING, BACK = b.wing, b.back
    shut = dead if shut is None else shut
    h, w, P = b.half, b.wide, b.P

    def tex(part):
        return f"{NAME}{part}{size}{T}"
    more = dict(lit=lit) if lit else {}
    top = dict(floor=floor + s["top"], ftex=ftex, d_rig=1)
    b.features = [(b.box(-w, 0, -h, WING), top), (b.box(h, 0, w, WING), top), (b.box(-h, 0, h, BACK), None)]
    if bare:
        b.features += [(b.box(u, 8, u + s["tower"], WING), dict(floor=floor + bare)) for u in (-w, h)]
    b.mouth = c.room(b.box(-h, BACK - 8 if shut else 0, h, BACK), floor=floor + sill, ceil=floor + s["high"], light=light,
                     wall=tex("J"), ftex=ftex, ctex=ctex, **(dict(raw=raw) if raw else {}))
    if shut:
        c.line(P(-h, BACK - 8), P(h, BACK - 8), mid=tex("S"), exact=True, dontpegbottom=True, **more)
    c.line(P(-h, BACK), P(h, BACK), upper=f"{NAME}P{plate}{T}",
           **(dict(lower=f"{NAME}F{plate}{T}") if sill else {}), **more)
    for k, (part, u0, u1) in enumerate((("L", -w, -h), ("R", h, w))):
        if bare:
            c.line(P(u0, 8), P(u1, 8), lower=tex(part), exact="lower", **more)          # the back, seen in the open tower
            c.line(P(u0, WING), P(u1, WING), lower=tex("F"), exact="lower", **more)     # the base
        else:
            c.line(P(u0, WING), P(u1, WING), lower=tex(part), exact="lower", **more)
        inner, outer = (u1, u0) if k == 0 else (u0, u1)
        if bare:
            c.line(P(outer, 0), P(outer, 8), lower=tex("E"), exact="lower", **more)
            c.line(P(outer, 8), P(outer, WING), lower=tex("F"), exact="lower", **more)
        else:
            c.line(P(outer, 0), P(outer, WING), lower=tex("E"), exact="lower", **more)
        c.line(P(inner, BACK), P(inner, WING), lower=tex("F" if bare else "I"), exact="lower", **more)
        c.line(P(inner, BACK - 8 if shut else 0), P(inner, BACK), lower=tex("J"), upper=tex("H"), exact="lower", **more)
        if shut:                                                        # behind the shutter: solid; the head's side goes on
            c.line(P(inner, 0), P(inner, BACK - 8), mid=tex("H"), **more)
    return b
