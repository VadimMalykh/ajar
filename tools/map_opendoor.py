"""MAP25 "Open Door Policy": MAP=MAP25 ./run.sh (PLAN.md, "MAP25 "Open Door Policy": the first version, as decided",
and "... the first playable version (built 2026-11-29)").

The institute's long corridor, NOW and THEN (forty years earlier, 6144 east: tools/ajarthen.py, Times(old=True)), cut
NOW into regions of the leak (src/zscript/leak.zs; the numbers, the graph and the check are tools/puzzle25.py). A
region is Doom's NOW while a chain of doors open THEN joins it to the source: Doom II's Entryway, which the corridor
runs into at its north end (tools/classic.py sews the two together in build/ajar-classic.pk3; in ajar.pk3 alone a
room of Doom's stone stands where Entryway is). Untaken it is the institute as it is NOW (MAP11's look 3, Post Box).

South to north (y grows north): the hall (the start; the clocked door, GREEN), fire door D1, the spine's eight
stretches A..H, 1152 each, a fire door between each two (D2..D8), D9 into the source (held open THEN by the
machine's cables: it cannot be shut). Off the spine, each behind a fire door of its own: W1 (A, west: the
dispensary, the blue card), E1 (A, east: the specimen room, sealed NOW, an ordinary doorway THEN; the red skull),
E2 (C, east: its strongroom behind a Doom door, RED), W3 (D, west: the stair wing; its stair up to the floor
above, U1..U4, behind DU1), E3 (D, east: the reading rooms; the duct's south hatch), W4 (E, west: laboratories),
E4 (F, east: the canteen; the duct's north hatch), the stores (G, east: their closet behind a Doom door, BLUE), the
north stair (G, west: its lower flight gone NOW; DU2 at its head into U4), the porter's lodge off the hall. Beyond
Entryway, north of its green corridor: the yellow door, DN, the night room (BLUE's far side, the brass frame, which
Doom's stone covers while the room is taken). The duct between the two hatches (Level.duct; PLAN.md, "MAP25: the
duct, a service duct") is a service duct in MAP11's pump room, with two pipe runs as sectors and its own light.

build(classic) makes the map; `m` is the one ajar.pk3 has (classic False: the stand-in for Entryway).
"""
import os
import ajarmap
import ajarthen
import puzzle25 as P
from ajarmap import RED, BLUE, GREEN, far_id
from ajarthen import (Times, NOW, THEN, LB, CO, LA, AR, FL, FC, FA, FR, KL, KC, KA, Part, heights, leak, DOOMS,
                      THEN_ID, HELD_CABLES, ADOPTED)
from udmf import Map

OFF = (6144, 0)                     # THEN is NOW shifted by this (Times: a point east of x 2976 is THEN)
CEIL, OPEN = 192, 188               # the spine's and the wings' ceiling; a fire door open (4 under it)
UP, UCEIL = 256, 416                # the floor above: its floor and ceiling
LEDGE = 56                          # Entryway's ledge, its green corridor, the night room: the floor
SPINE = (-224, 32)                  # the spine's west and east walls (256 wide, centre -96)
DOOR = (-160, -32)                  # a fire door across the spine (128 wide)
L = 1152                            # a stretch's length
Y0 = -9008                          # A's south end (D1 is 16 south of it)
STRETCH = {r: (Y0 + (L + 16) * k, Y0 + (L + 16) * k + L) for k, r in enumerate(P.STRETCHES)}
HALL_BOX = (-736, -9792, 544, -9024)
U_BOX = (-1520, -1264)              # the floor above, x
U_Y = [-5504, -4644, -4628, -3768, -3752, -2892, -2876, -2016]      # U1..U4: south, north ends (doors between)
NIGHT = (192, 2016)                 # the night room's south-west corner (ajarmap.way_home: 320 by 256)
BRASS_TAG = 499                     # (the night room's region tag: the stone over the brass frame)
HELD_TID = 89                       # D9's AjarLeakHeld
LEAF_TAG = 300                      # + the fire door's number in P.FIRE's order: its leaf THEN
REGION_TAG = 400                    # + a region's number: its sectors that stand differently taken

# --- the looks: NOW (MAP11's look 3) as built; taken, Doom's (the IWAD's textures by name) -----------------------------
PU, FP, KP, KQ = Part("PU"), Part("FP"), Part("KP"), Part("KQ")     # MAP11's pump room: wall (192 high), floor,
                                                                    # ceiling, the ceiling where its lamp is
STYLE = {"hall": dict(wall=LB, ftex=FL, ctex=KL), "spine": dict(wall=CO, ftex=FC, ctex=KC),
         "wing": dict(wall=LA, ftex=FA, ctex=KA), "store": dict(wall=AR, ftex=FR, ctex=KA),
         "duct": dict(wall=PU, ftex=FP, ctex=KP)}
# the duct's own art (tools/gfx_opendoor.py): its stairwells' wall, 256 high (MAP11's pump room wall is 192 and the
# stairs are up to 240: rows 0..164 are AJIPU<n>'s, below them its lower band goes on), THEN and NOW; a dead lamp NOW
DUCT_TALL = {2: "AJDUW2", 3: "AJDUW3"}
DUCT_DEAD = "AJDUKD3"
DOOMLOOK = {   # region -> {part: Doom's}; nearer the source, more of Entryway's own
    P.HALL: {LB: "STARTAN3", FL: "FLOOR4_8", KL: "CEIL3_5"},
    P.A: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"}, P.B: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"},
    P.C: {CO: "STARGR1", FC: "FLOOR4_8", KC: "CEIL3_5"}, P.D: {CO: "STARGR1", FC: "FLOOR5_1", KC: "CEIL5_1"},
    P.E: {CO: "BROWN1", FC: "FLOOR5_1", KC: "CEIL5_1"}, P.F: {CO: "BROWN1", FC: "FLOOR0_1", KC: "CEIL3_3"},
    P.G: {CO: "TEKGREN2", FC: "FLOOR3_3", KC: "GRNLITE1"}, P.H: {CO: "TEKGREN2", FC: "FLOOR3_3", KC: "GRNLITE1"},
    P.W1: {LA: "GRAY1", FA: "FLOOR0_1", KA: "CEIL3_3"}, P.E1: {LA: "GRAY4", FA: "FLAT14", KA: "CEIL1_1"},
    P.E2: {LA: "BROWNGRN", FA: "FLOOR0_3", KA: "CEIL5_2"}, P.W3: {LA: "STARTAN2", FA: "FLOOR4_8", KA: "CEIL3_5"},
    P.E3: {LA: "BROWN96", FA: "FLOOR5_2", KA: "CEIL5_1"}, P.W4: {LA: "TEKWALL4", FA: "FLOOR1_1", KA: "TLITE6_4"},
    P.E4: {LA: "CEMENT2", FA: "FLAT5_4", KA: "CEIL3_3"}, P.ST: {AR: "SUPPORT3", FR: "FLAT20", KA: "CEIL5_2"},
    P.NS: {LA: "STONE2", FA: "FLAT1", KA: "CEIL3_3"}, P.LODGE: {LA: "BROWN1", FA: "FLOOR5_1", KA: "CEIL5_1"},
    P.U1: {CO: "STONE2", FC: "FLAT5_4", KC: "CEIL3_3"}, P.U2: {CO: "STONE2", FC: "FLAT5_4", KC: "CEIL3_3"},
    P.U3: {CO: "STONE3", FC: "FLAT5_4", KC: "CEIL3_3"}, P.U4: {CO: "STONE3", FC: "FLAT5_4", KC: "CEIL3_3"},
    P.DUCT: {PU: "SUPPORT3", FP: "FLOOR4_8", KP: "CEIL5_2", KQ: "CEIL5_2", DUCT_TALL[3]: "SUPPORT3",
             DUCT_DEAD: "CEIL5_2"},
    P.NIGHT: {"AJXW2": "STONE2", "AJXG2": "FLOOR0_1", "AJXR2": "FLOOR0_1", "AJXC2": "CEIL3_3", "AJXR2L": "CEIL3_3"},
    P.SRC: {CO: "STARTAN3", FC: "FLOOR4_8", KC: "CEIL3_5"},
}
LOCKTRIM = {0: "DOORTRAK", 129: "DOORRED", 130: "DOORBLU", 131: "DOORYEL"}
LIGHT = {"now": 136, "then": 216, "doom": 176}
# the duct (Level.duct): lower than the rest; along the crawl a lamp every other cell, its pool brighter
DUCT_LIGHT = {"then": 160, "then_pool": 208, "now": 112, "now_pool": 144, "then_stair": 176, "now_stair": 120}
DUCT_DEAD_CELLS = (8, 18)                       # the crawl's cells (of 64, from the south) whose lamp is dead NOW


class DuctPlace:
    """Where the duct is: everything of it (Level.duct, look25's pictures and Doom's spots there, the tour's views in
    map25.zs by hand) is laid in the duct's own coordinates (u, v) and put in the level by this. u runs across, from
    the bore's wall (u 0) to the main's (u 128: the main and the Doom door's closet are on this wall); v runs north,
    from the south end of the south landing (v 0) to the north end of the north one (v 2256). `origin` is the level
    point of the bore's wall at v 0; `side` +1 puts the main's wall east of the bore's (x grows with u), -1 west (the
    duct mirrored east-west). The hatches HS and HN are in the bore's wall. Along v (the same at any place):
      0..128      the south landing (floor 0), HS in its wall at u -16..0
      128..320    eight steps of 24, each 16 down (the last, 296..320, at the crawl's floor -128)
      320..1936   the crawl (CRAWL_V), cells of 64 from its south mouth (the last one 16)
      1936..2128  eight steps up; 2128..2256 the north landing, HN in its wall at u 0..-16
    Across: the small bore u 0..16 (BORE_U), the walk 16..104, the main 104..128 (MAIN_U); the Doom door's mouth at
    u 128, v 1100..1164, the closet u 176..304, v 1068..1196. The lamps' flat (KQ: its lamp at the flat's corners)
    is panned to have its lamp at u 64 and in each lamp cell's middle (today's place: no x panning, y 32)."""
    W, LEN = 128, 2256
    CRAWL_V = (320, 1936)
    BORE_U, MAIN_U = 16, 104
    DOOR_V, CLOSET = (1100, 1164), (176, 1068, 304, 1196)

    def __init__(self, origin, side):
        self.origin, self.side = origin, side

    def x(self, u):
        return self.origin[0] + (u if self.side > 0 else self.W - u)

    def p(self, u, v):
        return (self.x(u), self.origin[1] + v)

    def y(self, v):
        return self.origin[1] + v

    def box(self, u0, v0, u1, v1):
        xa, xb = sorted((self.x(u0), self.x(u1)))
        return (xa, self.y(v0), xb, self.y(v1))

    def out(self, du):
        """A direction across the duct (+1: toward the main's wall) in the level."""
        return (du * self.side, 0)

    def lamp_pan(self):
        """The lamp flat's panning (x, y) for a lamp at u 64 and in the middle of the crawl's cells. Today's place
        gives (0, 32), which was looked at; elsewhere it assumes a flat's texture is read at (x + x panning, -y + y
        panning), not tried: look at the lamps after a move."""
        return ((-self.x(64)) % 64, (self.y(self.CRAWL_V[0]) + 32) % 64)


DUCT = DuctPlace((1024, -4800), 1)              # today's: x 1024..1152, y -4800..-2544, the main on the east wall
PRECACHE = sorted({v for d in DOOMLOOK.values() for v in d.values()} | set(LOCKTRIM.values())
                  | {"DOOR3", "NUKAGE1", "NUKAGE2", "NUKAGE3", "FLAT20"})


def cuts(lo, hi, step):
    n = max(1, round((hi - lo) / step))
    return [lo] + [lo + round((hi - lo) * i / n / 8) * 8 for i in range(1, n)] + [hi]


NOTICES = {}            # texture name -> (look, part, shift, label): gfx_opendoor draws them
LABEL = {P.W1: "DISPENSARY", P.E2: "RECORDS", P.W3: "STAIRS", P.E3: "READING", P.W4: "LABS", P.E4: "CANTEEN",
         P.ST: "STORES", P.NS: "STAIRS", P.DUCT: "DUCT", P.SRC: "MACHINE", P.NIGHT: "NIGHT ROOM"}


def notice_name(look, part, shift, label):
    key = (look, part, shift, label)
    for name, k in NOTICES.items():
        if k == key:
            return name
    name = f"AJ5N{len(NOTICES):03d}"
    NOTICES[name] = key
    return name


class Level:
    def __init__(self, classic):
        self.classic = classic
        self.m = m = Map()
        import gfx_institute
        m.align |= gfx_institute.ALIGNED
        self.t = Times(m, off=OFF, at=(-96, -9440), old=True)
        self.looks = {r: self.t.look(d) for r, d in DOOMLOOK.items()}
        self.notes = {}                                  # region -> the notices on its walls NOW (and their parts)

    # --- helpers ----------------------------------------------------------------------------------------------------
    def leakraw(self, region, light=None, **k):
        return leak(region, self.looks.get(region, ""), LIGHT["doom"] if light is None else light, **k)

    def area(self, box, region, kind, *, ceil=CEIL, floor=0, step=192, only=None, now=None, then=None, lamps=True):
        """A room of `region` at both times (or `only` one), cut into a grid of about `step`; every other cell
        of every other row a pool of lamp light."""
        xs, ys = cuts(box[0], box[2], step), cuts(box[1], box[3], step)
        made = []
        for i in range(len(xs) - 1):
            for j in range(len(ys) - 1):
                lit = lamps and i % 2 == 1 and j % 2 == 1
                nw = dict(light=LIGHT["now"] + (24 if lit else 0),
                          raw=self.leakraw(region, LIGHT["doom"] + (32 if lit else 0)))
                nw.update(now or {})
                th = dict(light=LIGHT["then"] + (16 if lit else 0))
                th.update(then or {})
                made += self.t.room((xs[i], ys[j], xs[i + 1], ys[j + 1]), floor=floor, ceil=ceil,
                                    **STYLE[kind], now=nw, then=th, only=only)
        return made

    def tagged(self, region, build):
        """Runs build() and puts the sectors it made NOW (a frame's or a far side's recess and stub) in `region`."""
        first = len(self.m.sectors)
        build()
        for s, poly in zip(self.m.sectors[first:], self.m.polys[first:]):
            if all(p[0] < 2976 for p in poly):
                s["raw"]["user_leak"] = region

    def frame(self, n, a, b, out, floor=0):
        self.tagged(P.FRAMES[n], lambda: self.t.frame(a, b, out, n, floor=floor))

    def far(self, colour, a, b, out, floor=0):
        self.tagged(P.FAR[colour], lambda: self.t.far(a, b, out, colour, floor=floor))

    def fire(self, name, a, b, out, *, floor=0, high=OPEN, at=None):
        tid, ra, rb, start = P.FIRE[name]
        k = list(P.FIRE).index(name)
        self.t.fire_door(a, b, out, tid, LEAF_TAG + k, floor=floor, high=high, start=start, at=at,
                         held=(HELD_TID, HELD_CABLES) if name in P.HELD else None)
        self.notices(name, a, b, out)

    def notices(self, name, a, b, out):
        """The fire door's notice (gfx_opendoor) on the wall beside it, on each face where there is one: the 64 of
        wall past its mouth's end b, at both times; on the corridor's face of a door that leads off it, the name of
        what is beyond."""
        tid, ra, rb, start = P.FIRE[name]
        d = ((b[0] - a[0]) // max(abs(b[0] - a[0]), 1), (b[1] - a[1]) // max(abs(b[1] - a[1]), 1))
        faces = ((b, ra, rb), ((b[0] + out[0] * 16, b[1] + out[1] * 16), rb, ra))
        for p, here, there in faces:
            q = (p[0] + d[0] * 64, p[1] + d[1] * 64)
            self.t.cut(q)
            wall = None
            def on(u, v, w):                     # w on the segment u-v (axis-aligned walls)
                return (min(u[0], v[0]) <= w[0] <= max(u[0], v[0]) and min(u[1], v[1]) <= w[1] <= max(u[1], v[1])
                        and (u[0] == v[0] == w[0] or u[1] == v[1] == w[1]))
            for sec, poly in zip(self.m.sectors, self.m.polys):
                if any(on(poly[i - 1], poly[i], p) and on(poly[i - 1], poly[i], q) for i in range(len(poly))):
                    wall = sec.get("wall")
                    break
            if not (isinstance(wall, str) and wall.startswith("AJI") and wall.endswith("3")):
                continue
            part = wall[3:5]
            shift = min(p[d[0] == 0], q[d[0] == 0]) % 64
            label = LABEL.get(there) if here in P.STRETCHES and there not in P.STRETCHES else None
            for c in (self.t.now, self.t.then):
                tex = notice_name(c.look, part, shift, label)
                c.line(p, q, mid=tex)
                if c.now:
                    self.notes.setdefault(here, set()).add((tex, part))

    def doom_door(self, a, b, out, region, lock, *, floor=0, beyond=None, then=True, kind="spine"):
        """A Doom door in a wall of `region` (a-b its mouth on the room's side, `out` through it, 48 deep: an
        alcove of 32 and the leaf), there only while the region is taken: untaken the alcove is shut to the wall
        (its ceiling on its floor) and shows nothing, no lock. `lock`: Doom's lock (129 red, 130 blue, 131 yellow,
        0 none). The alcove's ceiling moves with the region's tag. THEN (`then`) the wall is plain. `kind`: the
        STYLE the alcove wears (the room's: shut, its wall is what the room shows at the mouth). For the duct
        ("duct") the mouth is upper-unpegged too, so that the shut alcove's face is laid from the room's ceiling
        as the walls either side of it are (the duct's own reason: the secret is not to show)."""
        m, t = self.m, self.t
        def p(q, d):
            return (q[0] + out[0] * d, q[1] + out[1] * d)
        look = self.t.look(dict(DOOMLOOK.get(region, {}), AJTRIM=LOCKTRIM[lock]))
        leaflook = self.t.look({CO: "DOOR3", "AJTRIM": LOCKTRIM[lock], "AJTRIMF": "FLAT20"})
        al = t.now.sector([a, b, p(b, 32), p(a, 32)], floor=floor, ceil=floor, **STYLE[kind],
                          light=LIGHT["now"], id=REGION_TAG + region,
                          raw=dict(leak(region, look, 160), **heights(ceils=(floor, floor + 72), hold=True)))
        if kind == "duct":
            t.now.line(a, b, dontpegtop=True)
        for q in (a, b):
            t.now.line(q, p(q, 32), mid="AJTRIM", dontpegbottom=True)
        leaf = t.now.sector([p(a, 32), p(b, 32), p(b, 48), p(a, 48)], floor=floor, ceil=floor, wall=CO,
                            ftex="AJTRIMF", ctex="AJTRIMF", light=160, raw=leak(region, leaflook, doom=True))
        if lock:
            t.now.line(p(a, 32), p(b, 32), special=13, args=(0, 24, 150, lock), playeruse=True, repeatspecial=True,
                       exact=True, back=leaf)
        else:
            t.now.line(p(a, 32), p(b, 32), special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True,
                       exact=True, back=leaf)
        t.now.line(p(a, 48), p(b, 48), special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True,
                   exact=True, back=leaf)
        for q in (a, b):
            t.now.line(p(q, 32), p(q, 48), mid="AJTRIM", dontpegbottom=True)
        return al

    def duct(self):
        """The service duct (P.DUCT), from E3 (HS) north to E4 (HN), 128 down in the middle, at both times in MAP11's
        pump room (STYLE["duct"]: AJIPU, 192 high; THEN concrete with a painted pipe band, NOW whitewashed brick over
        tar). All of it is laid from DUCT (a DuctPlace: its origin and side; the numbers below are its u and v).
        Each end a landing (floor 0) and eight steps of 16 down, their ceiling 112, light THEN 176 / NOW 120, no
        lamps; the steps' walls (up to 240 high) the duct's tall wall (DUCT_TALL). Between them the crawl (v 320..
        1936; today y -4480..-2864), floor -128, ceiling -16, cut along its length into cells of 64 (the last 16 a
        cell of its own) and across into three strips:
          the small bore  u 0..16 (today x 1024..1040), its floor 16 up: a pipe on the floor; it runs on over the
                          south stair's last step (which is at the crawl's floor) into the riser of the step above
                          it, and at the north end into the first step's;
          the walk        u 16..104;
          the main        u 104..128 (today x 1128..1152), its ceiling 24 down: a pipe under the ceiling (its walls
                          laid from the crawl's ceiling: lift -24); it ends in the walls over the two mouths, which
                          are laid from the stairwells' ceiling (upper-unpegged).
        Every other cell a lamp over the walk (KQ, panned so that its lamp is the cell's middle: DuctPlace.lamp_pan)
        and a pool of light across the three strips: THEN 160 / 208, NOW 112 / 144, two lamps dead NOW
        (DUCT_DEAD_CELLS: their flat DUCT_DEAD, no pool); taken LIGHT["doom"], +32 in every lamp's cell. In the
        main's wall, under the main, the Doom door to Doom's closet (the duct's secret). The plain level's pipes wear
        the duct's wall and flats; tools/look25.py paints them (self.duct_pipes: sector -> "main" or "bore", both
        times; self.duct_faces: the main's face to the walk, NOW's coordinates)."""
        t, d = self.t, DUCT
        D = DUCT_LIGHT
        W, (c0, c1) = d.W, d.CRAWL_V
        st = STYLE["duct"]
        self.m.align |= set(DUCT_TALL.values())
        self.duct_pipes = {}
        self.duct_faces = {"main": [(d.p(d.MAIN_U, c0), d.p(d.MAIN_U, c1))]}
        xpan, ypan = d.lamp_pan()
        pan = dict({"xpanningceiling": float(xpan)} if xpan else {}, **({"ypanningceiling": float(ypan)} if ypan else {}))

        def stair(v0, v1, floor, u0=0, u1=W, tall=True, pipe=None):
            box = d.box(u0, v0, u1, v1)
            made = t.room(box, floor=floor, ceil=112, **st, now=dict(light=D["now_stair"], raw=self.leakraw(P.DUCT)),
                          then=dict(light=D["then_stair"]))
            if tall:
                for u in (u for u in (0, W) if u in (u0, u1)):
                    t.line(d.p(u, v0), d.p(u, v1), now=dict(mid=DUCT_TALL[3]), then=dict(mid=DUCT_TALL[2]))
            if pipe:
                self.duct_pipes.update((si, pipe) for si in made)

        stair(0, 128, 0, tall=False)                                 # the south landing, HS in the bore's wall
        self.fire("HS", d.p(-16, 0), d.p(-16, 128), d.out(1), high=108, at=d.p(-48, 64))
        for i in range(7):
            stair(128 + 24 * i, 152 + 24 * i, -16 * (i + 1))
        stair(c0 - 24, c0, -112, u1=d.BORE_U, pipe="bore")            # the last step: the small bore on it
        stair(c0 - 24, c0, -128, u0=d.BORE_U)
        vs = list(range(c0, c1, 64)) + [c1]
        for j, (va, vb) in enumerate(zip(vs, vs[1:])):
            lamp = j % 2 == 0 and vb - va == 64
            dead = lamp and j in DUCT_DEAD_CELLS
            for ua, ub, kind in ((0, d.BORE_U, "bore"), (d.BORE_U, d.MAIN_U, "walk"), (d.MAIN_U, W, "main")):
                k = dict(st, floor=-112 if kind == "bore" else -128, ceil=-40 if kind == "main" else -16)
                if kind == "main":
                    k["lift"] = -24
                walk_lamp = kind == "walk" and lamp
                if walk_lamp:
                    k["ctex"] = KQ
                nw = dict(light=D["now_pool"] if lamp and not dead else D["now"],
                          raw=dict(self.leakraw(P.DUCT, LIGHT["doom"] + (32 if lamp else 0)), **(pan if walk_lamp else {})))
                if walk_lamp and dead:
                    nw["ctex"] = DUCT_DEAD
                th = dict(light=D["then_pool"] if lamp else D["then"], raw=dict(pan if walk_lamp else {}))
                made = t.room(d.box(ua, va, ub, vb), **k, now=nw, then=th)
                if kind != "walk":
                    self.duct_pipes.update((si, kind) for si in made)
        for v in (c0, c1):                                           # the walls over the mouths
            t.line(d.p(0, v), d.p(W, v), dontpegtop=True)
        # off the crawl, under the main, Doom's only: a closet behind a Doom door (no lock), the duct's secret
        self.doom_door(d.p(W, d.DOOR_V[0]), d.p(W, d.DOOR_V[1]), d.out(1), P.DUCT, 0, floor=-128, kind="duct")
        self.area(d.box(*d.CLOSET), P.DUCT, "duct", floor=-128, ceil=-32, step=128, only=NOW, lamps=False,
                  now=dict(special=1024))
        for i in range(8):
            stair(c1 + 24 * i, c1 + 24 * (i + 1), -128 + 16 * (i + 1))
        stair(c1 + 192, d.LEN, 0, tall=False)                        # the north landing, HN in the bore's wall
        self.fire("HN", d.p(0, c1 + 192), d.p(0, d.LEN), d.out(-1), high=108, at=d.p(32, c1 + 256))

    # --- the building -----------------------------------------------------------------------------------------------
    def build(self):
        m, t = self.m, self.t
        x0, x1 = SPINE
        # the hall: the start
        self.area(HALL_BOX, P.HALL, "hall", ceil=256, step=256)
        self.fire("D1", (DOOR[0], HALL_BOX[3]), (DOOR[1], HALL_BOX[3]), (0, 1), at=(-96, -9056))
        self.frame(101, (-480, HALL_BOX[1]), (-416, HALL_BOX[1]), (0, -1))
        self.frame(102, (HALL_BOX[0], -9440), (HALL_BOX[0], -9376), (-1, 0))
        self.far(GREEN, (256, HALL_BOX[1]), (320, HALL_BOX[1]), (0, -1))
        # the porter's lodge: THEN an ordinary doorway in the hall's east wall, NOW the wall (as E1); its closet
        # a Doom door (no lock): the secret, for a lodge given away with GREEN (hung THEN in 118, the hall taken)
        t.room((544, -9472, 560, -9344), floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
               only=THEN)
        self.area((560, -9600, 944, -9216), P.LODGE, "wing", ceil=160, step=192)
        self.frame(118, (944, -9440), (944, -9376), (1, 0))
        self.doom_door((720, -9216), (784, -9216), (0, 1), P.LODGE, 0)
        self.area((688, -9168, 816, -9040), P.LODGE, "wing", ceil=96, step=128, only=NOW, lamps=False,
                  now=dict(special=1024))                                        # the secret: Doom's closet
        # the spine
        for r in P.STRETCHES:
            y0, y1 = STRETCH[r]
            for xa, xb in ((x0, DOOR[0]), DOOR, (DOOR[1], x1)):
                self.area((xa, y0, xb, y1), r, "spine", step=128)
        doors = ["D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9"]
        for r, name in zip(P.STRETCHES, doors):
            y = STRETCH[r][1]
            self.fire(name, (DOOR[0], y), (DOOR[1], y), (0, 1), at=(-96, y - 32))
        self.frame(103, (x1, -7300), (x1, -7236), (1, 0))
        self.frame(104, (x0, -5472), (x0, -5408), (-1, 0))
        self.frame(105, (x1, -3136), (x1, -3072), (1, 0))
        self.frame(106, (x0, -600), (x0, -536), (-1, 0))
        self.far(RED, (x1, -400), (x1, -336), (1, 0))
        # the wings: (region, box, fire door, its mouth's y (west and east walls) or x)
        def wing(region, box, name, y, west, kind="wing", step=160, ceil=CEIL):
            self.area(box, region, kind, step=step, ceil=ceil)
            x = x0 if west else x1
            self.fire(name, (x, y - 64), (x, y + 64), (-1, 0) if west else (1, 0),
                      at=(x + (32 if west else -32), y + 96))
        wing(P.W1, (-1008, -8768, -240, -8096), "FW1", -8432, True)
        self.frame(107, (-1008, -8464), (-1008, -8400), (-1, 0))
        wing(P.E2, (48, -6400, 944, -5776), "FE2", -6088, False)
        self.frame(108, (480, -5776), (544, -5776), (0, 1))
        wing(P.W3, (-1120, -5376, -240, -4480), "FW3", -4928, True)
        self.frame(109, (-700, -4480), (-636, -4480), (0, 1))
        wing(P.E3, (48, -5376, 1008, -4480), "FE3", -4928, False)
        self.frame(110, (500, -5376), (564, -5376), (0, -1))
        wing(P.W4, (-1120, -4208, -240, -3312), "FW4", -3760, True)
        self.frame(111, (-1120, -3792), (-1120, -3728), (-1, 0))
        wing(P.E4, (48, -3000, 1008, -2200), "FE4", -2608, False)
        self.frame(112, (500, -2200), (564, -2200), (0, 1))
        wing(P.ST, (48, -1800, 752, -1100), "FST", -1448, False, kind="store")
        self.frame(113, (300, -1800), (364, -1800), (0, -1))
        wing(P.NS, (-1264, -1872, -240, -1104), "FNS", -1448, True)
        self.frame(114, (-800, -1104), (-736, -1104), (0, 1))
        # E1, the specimen room: no fire door; THEN an ordinary doorway from A, NOW the wall
        self.area((48, -8640, 688, -8096), P.E1, "wing", step=160)
        t.room((32, -8432, 48, -8304), floor=0, ceil=128, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
               only=THEN)
        self.frame(115, (688, -8400), (688, -8336), (1, 0))
        self.frame(116, (336, -8640), (400, -8640), (0, -1))
        # E2's strongroom: a Doom door (the blue card) in its east wall
        self.doom_door((944, -6120), (944, -6056), (1, 0), P.E2, 130)
        self.area((992, -6280, 1248, -5896), P.E2, "store", step=128, only=NOW, ceil=128)
        # the stores' closet: a Doom door (the red skull)
        self.doom_door((752, -1480), (752, -1416), (1, 0), P.ST, 129)
        self.area((800, -1600, 1056, -1296), P.ST, "store", step=128, only=NOW, ceil=128)
        # W3's stair: whole while W3 is not taken; taken, a pit of nukage 16 deep (its steps are the region's tag)
        for i in range(16):
            y = -5312 + 32 * i
            z = 16 * (i + 1)
            t.room((-1248, y, -1120, y + 32), floor=z, ceil=UCEIL, **STYLE["wing"],
                   now=dict(light=LIGHT["now"], id=REGION_TAG + P.W3,
                            raw=dict(self.leakraw(P.W3, damage=5), **heights(floors=(z, -16)),
                                     user_look=self.t.look(dict(DOOMLOOK[P.W3], **{FA: "NUKAGE1"})))),
                   then=dict(light=LIGHT["then"]))
        self.area((-1248, -5376, -1120, -5312), P.W3, "wing", step=128, lamps=False)       # the stair's foot
        self.area((-1248, -4800, -1120, -4672), P.W3, "wing", floor=UP, ceil=UCEIL, step=128, lamps=False)
        self.fire("DU1", (-1248, -4800), (-1248, -4672), (-1, 0), floor=UP, high=UCEIL - 4, at=(-1184, -4736))
        # the floor above: U1..U4, fire doors between
        names = ["DUa", "DUb", "DUc"]
        for k, r in enumerate((P.U1, P.U2, P.U3, P.U4)):
            ya, yb = U_Y[2 * k], U_Y[2 * k + 1]
            self.area((U_BOX[0], ya, U_BOX[1], yb), r, "spine", floor=UP, ceil=UCEIL, step=192)
            if k < 3:
                self.fire(names[k], (-1456, yb), (-1328, yb), (0, 1), floor=UP, high=UCEIL - 4, at=(-1392, yb - 32))
        # the north stair: its head (DU2 from U4), its upper flight, a landing, its lower flight (THEN only)
        self.fire("DU2", (-1456, -2016), (-1328, -2016), (0, 1), floor=UP, high=UCEIL - 4, at=(-1392, -2048))
        self.area((-1520, -2000, -1264, -1872), P.NS, "wing", floor=UP, ceil=UCEIL, step=128, lamps=False)
        for i in range(8):
            y = -1872 + 32 * i
            self.area((-1392, y, -1264, y + 32), P.NS, "wing", floor=UP - 16 * (i + 1), ceil=UCEIL, step=128,
                      lamps=False)
        self.area((-1392, -1616, -1264, -1488), P.NS, "wing", floor=128, ceil=UCEIL, step=128, lamps=False)
        for i in range(8):
            y = -1488 + 32 * i
            z = 128 - 16 * (i + 1)
            self.area((-1392, y, -1264, y + 32), P.NS, "wing", floor=0, ceil=UCEIL, step=128, lamps=False,
                      then=dict(floor=z))
        # the duct: from E3 (HS) north to E4 (HN), 128 down in the middle
        self.duct()
        # beyond D9: the vestibule, seven steps up to the ledge's floor, the throat (Entryway's line 1 at its end)
        self.area((x0, 336, x1, 384), P.SRC, "spine", step=256, lamps=False)
        for i in range(7):
            y = 384 + 24 * i
            self.area((x0, y, x1, y + 24), P.SRC, "spine", floor=8 * (i + 1), step=256, lamps=False)
        self.area((x0, 552, x1, 576), P.SRC, "spine", floor=LEDGE, step=256, lamps=False)
        self.area((-128, 576, -64, 704), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 104, step=128, lamps=False)
        if not self.classic:
            # Entryway's stand-in: a room of Doom's stone, the throat at its south end, the passage at its north
            m.sector([(-192, 704), (-192, 1664), (448, 1664), (448, 704)], floor=LEDGE, ceil=LEDGE + 200,
                     light=176, wall="STONE2", ftex="FLOOR0_1", ctex="CEIL3_3", raw=leak(P.SRC))
        # THEN: the anteroom where Entryway is NOW
        t.then.room((-192, 704, 448, 1664), floor=LEDGE, ceil=LEDGE + 200, **STYLE["hall"], light=LIGHT["then"])
        # the passage north from Entryway's green corridor (its line 302): the yellow door, DN, the night room
        self.area((320, 1664, 384, 1728), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False)
        self.area((288, 1728, 416, 1856), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False)
        self.yellow_door((288, 1856), (416, 1856))
        self.area((288, 1872, 416, 2000), P.SRC, "spine", floor=LEDGE, ceil=LEDGE + 128, step=128, lamps=False)
        self.fire("DN", (288, 2000), (416, 2000), (0, 1), floor=LEDGE, high=LEDGE + 124, at=(352, 1968))
        self.night_room()
        # the regions, limbo
        spots = {P.HALL: (-96, -9400), P.LODGE: (752, -9408), P.W1: (-624, -8432), P.E1: (368, -8368),
                 P.E2: (496, -6088), P.W3: (-680, -4928), P.E3: (528, -4928), P.W4: (-680, -3760),
                 P.E4: (528, -2600), P.ST: (400, -1450), P.NS: (-752, -1488), P.DUCT: DUCT.p(64, 1200),
                 P.NIGHT: (272, 2144), P.SRC: (-96, 360),
                 **{r: (-96, (STRETCH[r][0] + STRETCH[r][1]) // 2) for r in P.STRETCHES},
                 **{r: (-1392, (U_Y[2 * k] + U_Y[2 * k + 1]) // 2) for k, r in enumerate((P.U1, P.U2, P.U3, P.U4))}}
        assert set(spots) == set(P.REGIONS), set(P.REGIONS) ^ set(spots)
        self.region_spots = list(spots.values())
        tags = {P.W3, P.E2, P.ST, P.LODGE, P.DUCT}
        for n, (x, y) in spots.items():
            t.region(n, x, y, source=n in P.SOURCES, tag=BRASS_TAG if n == P.NIGHT else REGION_TAG + n if n in tags else 0)
        t.limbo((2200, -10000, 2712, -9488), ceil=128, wall=CO, ftex=FC, ctex=KC)

    def yellow_door(self, a, b):
        """NOW a Doom door across the passage, Entryway's yellow card's (131), in the source (always Doom's); THEN
        an open doorway."""
        m, t = self.m, self.t
        c, d = (a[0], a[1] + 16), (b[0], b[1] + 16)
        leaf = t.now.sector([a, c, d, b], floor=LEDGE, ceil=LEDGE, wall="DOORYEL", ftex="FLAT20", ctex="FLAT20",
                            light=176, raw=leak(P.SRC, doom=True))
        t.now.line(a, b, special=13, args=(0, 24, 150, 131), playeruse=True, repeatspecial=True, exact=True,
                   back=leaf, upper="DOORYEL")
        t.now.line(c, d, special=12, args=(0, 24, 150), playeruse=True, repeatspecial=True, exact=True, back=leaf,
                   upper="DOORYEL")
        for p, q in ((a, c), (b, d)):
            t.now.line(p, q, mid="DOORTRAK", dontpegbottom=True)
        t.then.room((a[0], a[1], b[0], b[1] + 16), floor=LEDGE, ceil=LEDGE + 128, wall="AJTRIM", ftex="AJTRIMF",
                    ctex="AJTRIMF", light=LIGHT["then"])

    def night_room(self):
        """NOW ajarmap.way_home's room (BLUE's far side, the brass frame 117, BLUE's alone), in region NIGHT; the 64
        of runner before the brass frame Doom's stone while the room is taken. THEN the same room, plain, BLUE's
        far side's copy THEN (222) in its west end and the wall where the brass frame is NOW."""
        m, t = self.m, self.t
        x, y = NIGHT
        cover = dict(id=BRASS_TAG, raw=dict(leak(P.NIGHT, self.looks[P.NIGHT], 96),
                                            **heights(ceils=(LEDGE + 160, LEDGE), hold=True)))
        self.tagged(P.NIGHT, lambda: ajarmap.way_home(m, x, y, BLUE, only=True, floor=LEDGE, frame=P.BRASS,
                                                         cover=cover))
        for s in m.sectors[-40:]:
            if s.get("raw", {}).get("user_leak") == P.NIGHT and "user_look" not in s["raw"]:
                s["raw"].update(user_look=self.looks[P.NIGHT], user_dlight=144)
        X, Y = t.then.P((x, y))
        ajarmap.room(m, [X, X + 320], [Y, Y + 96, Y + 160, Y + 256], lambda i, j: j == 1, ceil=LEDGE + 160,
                     light=200, wall="AJXW2", ftex="AJXG2", rug="AJXR2", ctex="AJXC2", floor=LEDGE)
        t.used(far_id(BLUE) + THEN_ID, "BLUE's far side THEN")
        ajarmap.recess(m, (X, Y + 96), (X, Y + 160), (-1, 0), LEDGE, far_id(BLUE) + THEN_ID, far_id(BLUE),
                       far_colour=BLUE)

    def notice_looks(self):
        """A region taken: its notices are Doom's wall too (they are walls of its sectors: the look names them)."""
        for s in self.m.sectors:
            raw = s.get("raw") or {}
            r = raw.get("user_leak")
            if r in self.notes and raw.get("user_look"):
                doom = DOOMLOOK.get(r, {})
                extra = " ".join(f"{tex}={doom[Part]}" for tex, part in sorted(self.notes[r])
                                 for Part in doom if isinstance(Part, ajarthen.Part) and Part == part)
                if extra and extra not in raw["user_look"]:
                    raw["user_look"] = raw["user_look"] + " " + extra

    def tenants(self):
        """Doom's monsters and supplies, each a thing of its region (tid DOOMS: there while the region is taken), and
        the key ambushes; then the budget, by region (budget.reckon): its supplies' damage at least 1.6 times its
        tenants' hit points at every skill."""
        import budget
        m, t = self.m, self.t
        avoid = [(-96, -9600), (-448, -9700), (288, -9700), (1120, -6088), (928, -1448), *KEYSPOT.values(),
                 *self.region_spots, *((NIGHT[0] + cx, NIGHT[1] + cy) for cx in (32, 288) for cy in (48, 208))]
        self.region_of = {}                              # thing index -> region (the budget)
        def put(region, x, y, type, **k):
            self.region_of[len(m.things)] = region
            t.now.thing(x, y, type, id=DOOMS, **k)
        for region, (boxes, mix, weapon) in TENANTS.items():
            kinds = [k for k, n in mix for _ in range(n)]
            area = sum((b[2] - b[0]) * (b[3] - b[1]) for b in boxes)
            share = [round(len(kinds) * (b[2] - b[0]) * (b[3] - b[1]) / area) for b in boxes]
            share[0] += len(kinds) - sum(share)
            mons, rest = [], []
            for k, (b, n) in enumerate(zip(boxes, share)):
                sp = spread(b, 2 * n + (8 if k == 0 else 1), avoid=avoid)
                mons += sp[0:2 * n:2]
                rest += sp[1:2 * n:2] + sp[2 * n:]
            placed = []
            for kind in sorted(kinds, key=lambda k: -RADIUS.get(k, 20)):
                r = RADIUS.get(kind, 20)
                spot = next(p for p in mons + rest if all(max(abs(p[0] - a), abs(p[1] - b)) > r + rb + 8
                                                        for a, b, rb in placed))
                (mons if spot in mons else rest).remove(spot)
                placed.append((*spot, r))
                put(region, *spot, kind, angle=270 if region in P.STRETCHES else 90)
            rest = mons + rest
            if weapon:
                put(region, *rest.pop(), weapon)
            hp = sum(budget.HP[k] for k in kinds) + sum(budget.HP[k] for name, (r, mx) in AMBUSHES.items()
                                                         if r == region for k, n in mx for _ in range(n))
            have = sum(budget.DMG[budget.DROP[k][0]] * budget.DROP[k][1] for k in kinds if k in budget.DROP)
            items, i = [], 0
            while have < RATIO * hp:
                kind = SUPPLY[TIER.get(region, 2)][i % 3]
                items.append(kind)
                a, v = budget.AMMO[kind]
                have += budget.DMG[a] * v
                i += 1
            items += [2012] * max(1, hp // 500) + [2011] * (hp // 400)
            assert len(items) <= len(rest), (region, len(items), len(rest))
            for kind, (x, y) in zip(items, rest):
                put(region, x, y, kind)
        # the key ambushes
        for name, (region, mix) in AMBUSHES.items():
            kinds = [k for k, n in mix for _ in range(n)]
            boxes = TENANTS[region][0]
            for kind, (x, y) in zip(kinds, spread(boxes[0], len(kinds), margin=96, step=128, avoid=avoid)[::-1]):
                i = m.ambushers = getattr(m, "ambushers", -1) + 1
                self.region_of[len(m.things)] = region
                m.thing(x, y, ajarmap.AMBUSH_T, angle=90, id=ADOPTED, args=(AMBUSH_KEY, kind, 0, 0, P.KEYS[name][0]),
                        skill=1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)
        # the hall's own (not Doom's: there at every time): a shotgun, shells, a green armour
        for x, y, kind in ((-160, -9500, 2001), (-32, -9500, 2049), (64, -9500, 2015), (-224, -9500, 2015)):
            m.thing(x, y, kind)

    def budget(self):
        import budget
        m = self.m
        skills = m._skills()
        out, worst = [], {}
        for region in TENANTS:
            idx = [i for i, r in self.region_of.items() if r == region]
            if region == P.HALL:
                idx += [i for i, th in enumerate(m.things) if th["type"] in (2001, 2049, 2015) and "id" not in th]
            for level in (1, 2, 3, 4):
                r = budget.reckon([m.things[i] for i in idx], [skills[i] for i in idx], level)
                ratio = r["dmg"] / max(r["hp"], 1)
                assert ratio >= 1.6, (P.REGIONS[region], level, r)
                worst[level] = min(worst.get(level, 99), ratio)
        totals = {lv: budget.reckon(m.things, skills, lv) for lv in (1, 2, 3, 4)}
        self.monsters = {lv: sum(r["monsters"].values()) for lv, r in totals.items()}
        out.append("    MAP25 budget by region (" + str(len(TENANTS)) + " regions with tenants): the least ammunition "
                   "to hit points, " + ", ".join(f"skill {lv} x{w:.2f}" for lv, w in worst.items()))
        out.append("    MAP25 monsters (with the key ambushes): " + ", ".join(f"skill {lv} {n}" for lv, n in self.monsters.items()))
        return out

    def things(self):
        m, t = self.m, self.t
        m.thing(-96, -9600, 1, angle=90)                                 # the start, in the hall
        t.clocked(-448, -9700, 90)
        ajarmap.door(m, GREEN, 288, -9700, angle=90)
        ajarmap.door(m, RED, 1120, -6088, angle=180)                     # in E2's strongroom
        ajarmap.door(m, BLUE, 928, -1448, angle=180)                     # in the stores' closet
        t.now.thing(720, -9104, 2023, id=DOOMS)                         # the lodge's secret: a berserk pack, ...
        t.now.thing(784, -9104, 2019, id=DOOMS)                         # ... a blue armour
        t.now.thing(*DUCT.p(240, 1132), 2013, id=DOOMS)                 # the duct's: a soul sphere, in its closet
        t.now.thing(-1184, -4768, 2023, id=DOOMS)                       # W3's landing, taken: a berserk pack at the
                                                                         # edge, before the drop into the pit
        for name, (num, place) in P.KEYS.items():
            x, y = KEYSPOT[name]
            t.now.thing(x, y, num, id=DOOMS)


KEYSPOT = {"blue card": (-700, -8432), "yellow card": (-1392, -3320), "red skull": (400, -8300)}

# --- tenants and supplies -----------------------------------------------------------------------------------------------
ZOM, SGT, IMP, PINK, SPEC, CG, HK, BARON, REV, CACO, MANC, ARACH = 3004, 9, 3001, 3002, 58, 65, 69, 3003, 66, 3005, 67, 68
RADIUS = {PINK: 30, SPEC: 30, HK: 24, BARON: 24, CACO: 31, MANC: 48, ARACH: 64}
_S = lambda r: (SPINE[0], STRETCH[r][0] + 96, SPINE[1], STRETCH[r][1] - 96)
_U = lambda k: (U_BOX[0], U_Y[2 * k], U_BOX[1], U_Y[2 * k + 1])
# region -> (the boxes its tenants and its supplies stand in, its tenants at skill 3 (thinned below it), the weapon
# that is Doom's there): more and harder towards the source
TENANTS = {
    P.HALL: ([HALL_BOX], [(ZOM, 4), (SGT, 2)], None),
    P.LODGE: ([(560, -9600, 944, -9216)], [(IMP, 2)], None),
    P.A: ([_S(P.A)], [(ZOM, 8), (SGT, 4), (IMP, 2)], None),
    P.W1: ([(-1008, -8768, -240, -8096)], [(ZOM, 4), (IMP, 4), (SGT, 2)], 2002),
    P.E1: ([(48, -8640, 688, -8096)], [(IMP, 3), (PINK, 2)], None),
    P.B: ([_S(P.B)], [(ZOM, 8), (SGT, 4), (IMP, 4)], None),
    P.C: ([_S(P.C)], [(SGT, 4), (IMP, 6), (PINK, 2)], None),
    P.E2: ([(48, -6400, 944, -5776), (992, -6280, 1248, -5896)], [(IMP, 4), (SGT, 3), (CG, 2), (PINK, 2)], 82),
    P.D: ([_S(P.D)], [(ZOM, 2), (SGT, 4), (IMP, 6), (PINK, 3), (SPEC, 2)], None),
    P.W3: ([(-1120, -5376, -240, -4480)], [(IMP, 6), (CACO, 2)], None),
    P.E3: ([(48, -5376, 1008, -4480)], [(IMP, 4), (CG, 3), (REV, 2)], 2003),
    P.DUCT: ([DUCT.box(0, DuctPlace.CRAWL_V[0], DuctPlace.W, DuctPlace.CRAWL_V[1])], [(PINK, 4), (SPEC, 2)], None),
    P.E: ([_S(P.E)], [(CG, 4), (IMP, 6), (PINK, 2), (HK, 2)], None),
    P.W4: ([(-1120, -4208, -240, -3312)], [(IMP, 5), (REV, 2), (CACO, 2)], None),
    P.E4: ([(48, -3000, 1008, -2200)], [(CG, 4), (IMP, 4), (MANC, 1), (REV, 2)], 2004),
    P.F: ([_S(P.F)], [(CG, 4), (IMP, 4), (HK, 2), (CACO, 2)], None),
    P.U1: ([_U(0)], [(IMP, 4), (SGT, 2)], None), P.U2: ([_U(1)], [(IMP, 4), (PINK, 2)], None),
    P.U3: ([_U(2)], [(IMP, 3), (SPEC, 2), (HK, 1)], None), P.U4: ([_U(3)], [(IMP, 4), (CG, 2)], None),
    P.G: ([_S(P.G)], [(CG, 4), (IMP, 6), (REV, 2), (MANC, 1)], None),
    P.ST: ([(48, -1800, 752, -1100)], [(IMP, 4), (HK, 2)], None),
    P.NS: ([(-1264, -1872, -240, -1104)], [(IMP, 4), (CACO, 2), (ARACH, 1)], None),
    P.H: ([_S(P.H)], [(CG, 4), (IMP, 6), (HK, 2), (BARON, 1), (REV, 2)], None),
    P.NIGHT: ([(192, 2016, 512, 2272)], [(SGT, 2)], None),
}
# Doom's keys bring more (AjarAmbush cause 67: args[4] the key's editor number; tid ADOPTED: a tenant of where it comes)
AMBUSH_KEY = 67
AMBUSHES = {"blue card": (P.W1, [(IMP, 4), (SGT, 2)]), "yellow card": (P.U3, [(SPEC, 2), (IMP, 2)]),
            "red skull": (P.E1, [(HK, 1), (IMP, 2)])}
# supplies, by tier (the stretches' order): what fills a region's ammunition to RATIO times its tenants' hit points
SUPPLY = {0: (2049, 2048, 2008), 1: (2049, 2048, 2046), 2: (2049, 2046, 17)}
RATIO = 2.0
TIER = {**{r: 0 for r in (P.HALL, P.LODGE, P.A, P.W1, P.E1, P.B, P.C, P.E2)},
        **{r: 1 for r in (P.D, P.W3, P.E3, P.DUCT, P.E, P.W4, P.U1, P.U2)}}


def spread(box, n, margin=64, step=64, avoid=()):
    """n spots spread over the box (a lattice `step` apart, `margin` in from its walls), none within 72 of `avoid`."""
    def axis(lo, hi):
        if hi - lo < 2 * margin:
            return [(lo + hi) // 2]
        k = max(1, (hi - lo - 2 * margin) // step)
        return [lo + margin + (hi - lo - 2 * margin) * i // k for i in range(k + 1)]
    pts = [(x, y) for y in axis(box[1], box[3]) for x in axis(box[0], box[2])
           if all(abs(x - a) > 72 or abs(y - b) > 72 for a, b in avoid)]
    if len(pts) < n and step > 32:
        return spread(box, n, margin, step - 16, avoid)
    assert len(pts) >= n, (box, n, len(pts))
    return [pts[(i * len(pts)) // n] for i in range(n)] if n else []


def build(classic=False):
    """The level (Level: its map .m); classic: no stand-in for Entryway (tools/classic.py sews Entryway in)."""
    lv = Level(classic)
    lv.build()
    lv.things()
    lv.notice_looks()
    lv.tenants()
    lv.budgeted = lv.budget()
    problems = ajarthen.check_ids(lv.m)
    assert not problems, problems
    # the look (tools/look25.py; AJAR_LOOK25: 0 the plain level, and look25 is not even imported)
    if (os.environ.get("AJAR_LOOK25") or "mix").strip() != "0":
        import look25
        look25.dress(lv)
    return lv


_lv = build()
m = _lv.m
MEASURE = P.check() + _lv.budgeted
if getattr(_lv, "LOOKSPEC", None):
    import look25
    MEASURE.append("    " + _lv.MEASURE_LOOK)
    MEASURE += ["      " + n for n in look25.NOTES]
    MAPINFO = look25.mapinfo(_lv.LOOKSPEC)
_xs = [x for poly in m.polys for x, y in poly if x < 2976]
_ys = [y for poly in m.polys for x, y in poly if x < 2976]
MEASURE.append(f"    MAP25: {len(m.sectors)} sectors, {len(m.things)} things; NOW {max(_xs) - min(_xs)} x {max(_ys) - min(_ys)}"
               f" (without Entryway), {len(P.REGIONS)} regions of 30")

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
