"""The first secret level: "This Is Where We Came In" (MAP31), reached by
MAP10's secret way out.

A cinema with three halls, and no door to carry. Each hall is a fight that is
too much for one go. In its walls are time doors (a clock on them): through
one, the player is in a box behind glass, before the fight began, and watches
it from its start with their earlier self in it. When it comes to the moment
they left, the box's door opens onto the door they left by, and they go on
from there. That is the first hall. In the second and third the box's door
is open at once: the fight begins again, and they fight it beside their
earlier selves (time.zs, "the open fight"). Three boxes to a hall, each used
once; what is in a box is all that a trip gives. See src/zscript/time.zs and tools/ajartime.py.

- Where you leave is where you come back, with whatever was after you a step
  away; and what was right behind you comes into the box with you.
- From a box the whole hall is seen from above: what comes in later and
  where. For cover a hall has pillars and banks of raked seats (sheer at the
  back and sides). In the great hall one bank has an arrow on its top, at a
  piece of wall that opens: the level's secret.
- Each fight has something to remember it by, that is seen again from the
  box: hall 1 an arch-vile and then two more (the answers are in its boxes:
  rocket launcher, BFG), hall 2 a cyberdemon early.
- A hall is entered by a step down that cannot be climbed, and left by a
  steel door that opens when nothing in it is left alive.
- When all three are won the last way out leads back to the first hall, to
  a seat: the lights go down, a screen comes down, and on it are the
  player's deaths (time.zs, "the reel"). The seat is in fact in the
  screening room, a copy of hall 1's front off the map, so that what is
  played in hall 1 for the camera is not seen round the seat.
"""
import os

import ajarmap
import ajartime
from udmf import Map, rect

m = Map()
# The cinema's look (gfx_cinema.py): 1 Palace (the 1930s), 2 Kino (the 1960s),
# 3 Fleapit (the 1980s); AJAR_CINEMA=0 is the level in the plain textures it
# was built in. Vadim chose 3 (2026-11-18). A look changes textures, flats and
# light, furnishes the foyer and puts rows of seats in the halls (low steps
# that everything walks over); nothing in a hall or a box moves.
LOOK = int(os.environ.get("AJAR_CINEMA") or "3")


HALL = 0                    # the hall being built: it wears its own colour (gfx_cinema.hall_name)


def tx(part, hall=None):
    return gfx_cinema.hall_name(f"AJY{part}{LOOK}", HALL if hall is None else hall)


def dress(**parts):
    """Sector properties for the look: wall="H" is the look's texture H."""
    return {k: tx(v) for k, v in parts.items()} if LOOK else {}


def over(a, b, part, **k):
    """The wall over (and under) the opening a-b carries on as the look's
    wall `part`, in line with the wall beside it."""
    if LOOK:
        m.line(a, b, upper=tx(part), dontpegtop=True, **k)


if LOOK:
    import gfx_cinema
    m.align |= gfx_cinema.ALIGNED
    m.own_sides |= {tx("BS", k) for k in (1, 2, 3)}      # a stepped block's sides are seats' backs, whole on every tier
BOXF = 64                   # a box's floor above its hall's
UP = 32                     # the way into a hall, above its floor
SEAT, BACK = 12, 24         # a row of seats: its seats and their backs. Nothing is more than a step (24)
ROW, PITCH = 32, 96         # a row is 32 deep (20 of seat, 12 of back), one every 96


def rows(k, x, y, w, h):
    """The seats of hall k, facing the screen (south): two banks either side
    of a middle aisle 128 wide, 96 from the walls, the first row 192 from the
    screen. In look 3 some seats are gone. As fitted()'s features."""
    import random
    rnd = random.Random(31 + k)
    out = []
    for ry in range(192, h - 96 - ROW + 1, PITCH):
        for x1, x2 in ((96, w // 2 - 64), (w // 2 + 64, w - 96)):
            gone = set()
            if LOOK == 3 and rnd.random() < 0.45:
                at = rnd.randrange(x1, x2, 32)
                gone = {at + 32 * i for i in range(rnd.randrange(1, 4))}
            for sx in range(x1, x2, 32):
                if sx not in gone:
                    out.append(((x + sx, y + ry, x + sx + 32, y + ry + 20),
                                dict(floor=SEAT, **dress(ftex="SF", side="SS"))))
                    out.append(((x + sx, y + ry + 20, x + sx + 32, y + ry + ROW),
                                dict(floor=BACK, **dress(ftex="SF", side="SB"))))
    return out


# How many times over a hall's monsters are (Vadim, once the open fights were
# a pure demo: twice in the second hall, three times in the last). Each spot
# below is one monster; the others of it stand beside it, clear of walls,
# pillars, banks and each other (flush()), and a wave comes when that many
# times as many are left.
TIMES = {1: 1, 2: 2, 3: 3}
RADIUS = {3001: 20, 9: 20, 65: 20, 3002: 30, 58: 30, 3005: 31, 71: 31, 69: 24, 3003: 24, 66: 20, 64: 20,
          67: 48, 68: 64, 16: 40}
HALLS = {}
asked = []


def cue(k, wave, when, kind, *spots, **look):
    asked.append((k, wave, when, kind, spots, look))


def flush():
    """Place what cue() was asked for."""
    import math
    taken = {}
    for k, wave, when, kind, spots, look in asked:
        taken.setdefault((k, wave), []).extend((x, y, RADIUS[kind]) for x, y in spots)
    for k, wave, when, kind, spots, look in asked:
        hall, r, there = HALLS[k], RADIUS[kind], taken[(k, wave)]

        def free(x, y):
            if not (hall.x + r + 24 <= x <= hall.x + hall.w - r - 24 and hall.y + 140 + r <= y <= hall.y + hall.h - r - 24):
                return False
            if any(a - r - 8 < x < c + r + 8 and b - r - 8 < y < d + r + 8 for a, b, c, d in hall.solid):
                return False
            # (things are square: clear along x or along y)
            return all(max(abs(x - ox), abs(y - oy)) >= r + orr + 8 for ox, oy, orr in there)

        out = list(spots)
        for x, y in spots:
            for _ in range(TIMES[k] - 1):
                step = 2 * r + 24
                for ring in range(1, 12):
                    got = next(((x + round(math.cos(math.radians(a)) * step * ring), y + round(math.sin(math.radians(a)) * step * ring))
                                for a in range(0, 360, 45)
                                if free(x + round(math.cos(math.radians(a)) * step * ring),
                                        y + round(math.sin(math.radians(a)) * step * ring))), None)
                    if got:
                        break
                assert got, (k, wave, kind, x, y)
                there.append((*got, r))
                out.append(got)
        ajartime.cue(m, k, wave, when * TIMES[k], kind, *out, **look)


def first(k, kind, *at):
    """The monsters hall k's fight begins with. The hall is empty until the
    screen has counted down; then they come in, facing the way in."""
    cue(k, 1, 0, kind, *at, angle=270)


ARROW = dress(side="BS", ftex="BA") if LOOK else dict(ftex="AJARROW")


def pillar(x, y):
    """A square pillar to the ceiling, 64 by 64, in the hall's wall (Hall()
    makes it so): cover, and plainly part of the building."""
    return [((x, y, x + 64, y + 64), dict(pillar=True))]


def platform(x, y, arrow=False):
    """A bank of raked seats, 192 square, rising away from the screen: three
    rows, each 24 higher than the one before, with a walk behind each, and a
    plain rim either side. Every step is 12, so everything walks up it from
    the front; its back and sides are sheer (72 at the back): cover. From a
    box its top is seen. `arrow`: the middle of the top row is a bare patch
    with the arrow on it."""
    out = []
    for i in range(3):
        base, ya = 24 * i, y + 64 * i
        out.append(((x, ya, x + 192, ya + 64), dict(floor=base + 24, **dress(side="BS"))))        # the rim, the walk
        for sx in range(x + 32, x + 160, 32):
            if arrow and i == 2 and x + 64 <= sx < x + 128:
                continue
            out.append(((sx, ya, sx + 32, ya + 20), dict(floor=base + SEAT, **dress(ftex="SF", side="SS"))))
            out.append(((sx, ya + 20, sx + 32, ya + ROW), dict(floor=base + BACK, **dress(ftex="SF", side="SB"))))
    if arrow:
        out.append(((x + 64, y + 128, x + 128, y + 192), dict(floor=72, **ARROW)))
    return out


def spots(kind, *at):
    for x, y in at:
        m.thing(x, y, kind)


def front(k, x, y, w, h, blocks, ceil, light, tag, *, upto=None, screen=False):
    """Hall k's floor as fitted() lays it, x, y its south-west corner: with
    a look the bands of light the screen throws before it and the rows of
    seats, and its pillars and banks (`blocks`, relative to the corner, in
    its colour); every sector tagged `tag`. `upto`: only the part of it so
    far north of its south wall, a wall of its own there (the screening
    room); what reaches past it is cut off there. `screen`: the big screen
    for the reel before the way in (time.zs): a slice 8 deep and 512 wide,
    sector tag REEL_TAG, whose ceiling comes down; its north face is the
    camera's view, AJREEL. Returns the hall's light (the lights down)."""
    cx = x + w // 2
    W = "G" if ceil > 256 else "H"                  # the hall's wall is as tall as the hall
    seats = []
    if LOOK:
        # the lights are down: the hall is dark but for what the screen
        # throws on the floor before it; then the seats
        light = gfx_cinema.LIGHT[LOOK] - (gfx_cinema.HALL_DIM.get(k, 0) if LOOK == gfx_cinema.HALL_LOOK else 0)
        seats = [((x, y, x + w, y + 96), dict(light=light + 40)),
                 ((x, y + 96, x + w, y + 192), dict(light=light + 20))] + rows(k, x, y, w, h)
    if screen:
        seats = seats + [((cx - 256, y, cx + 256, y + 8), dict(id=ajartime.REEL_TAG))]
        m.line((cx - 256, y + 8), (cx + 256, y + 8), upper="AJREEL", exact=True, lit=255)
    feats = seats + [((x + a, y + b, x + c, y + d), dict(floor=ceil, **dress(side=W)) if look.get("pillar") else look)
                     for (a, b, c, d), look in blocks]
    top = y + h
    if upto is not None:
        top = y + upto
        feats = [((a, b, c, min(d, top)), look) for (a, b, c, d), look in feats if b < top]
    ajarmap.fitted(m, (x, y, x + w, top), feats, ceil=ceil, light=light, id=tag, **dress(wall=W, ftex="HF", ctex="HC"))
    return light


def way_in(cx, y, ceil, *, deep=320, screen_id=0):
    """The way into a hall whose south wall is at y: a step down (from a
    corridor `deep` long), and over it the screen, lit, on which time.zs
    counts down (line id `screen_id`: with it, the hall has a show)."""
    m.sector(rect(cx - 128, y - deep, cx + 128, y), floor=UP, ceil=160, light=170,
             **dress(wall="W", side="SP", ftex="FF", ctex="FC"))
    if LOOK:
        m.line((cx - 128, y), (cx + 128, y), upper=tx("R0" if ceil > 256 else "Q0"), exact=True, lit=255,
               **({"id": screen_id} if screen_id else {}))


class Hall:
    def __init__(self, k, x, y, w, h, blocks, *, ceil=256, light=190, last=False, open=False):
        global HALL
        self.k, self.x, self.y, self.w, self.h = k, x, y, w, h
        HALLS[k] = self
        HALL = k
        if LOOK:                                        # its pillars and banks were made before it: in its colour
            blocks = [(r, {p: gfx_cinema.hall_name(v, k) if isinstance(v, str) else v for p, v in look.items()})
                      for r, look in blocks]
        self.solid = [(x + a, y + b, x + c, y + d) for (a, b, c, d), _ in blocks]      # pillars and banks
        self.blocks, self.ceil, self.light = blocks, ceil, light       # for screening_room()
        cx, cy = self.cx, self.cy = x + w // 2, y + h // 2
        W = "G" if ceil > 256 else "H"                  # the hall's wall is as tall as the hall
        # (the big screen and the seat for the reel are not here but in the
        # screening room, a copy of hall 1's front: screening_room())
        light = front(k, x, y, w, h, blocks, ceil, light, ajartime.show_tag(k))
        ajartime.zone(m, k, 0, x, y, x + w, y + h, grow=72, open=open)
        # the way in: a step down; over it the screen, lit; time.zs counts down on it
        way_in(cx, y, ceil, screen_id=ajartime.show_tag(k))
        ajartime.zone(m, k, 0, cx - 128, y - 128, cx + 128, y)
        # the time doors
        # the time doors: in a look their surround is dark, and so is a
        # lintel in the wall over them
        dark = dict(trim=(tx("TT"), tx("TT"))) if LOOK else {}
        ajartime.hall_door(m, k, 1, (x, y + 96), (x, y + 160), (-1, 0), 0, **dark)
        ajartime.hall_door(m, k, 2, (x + w, y + h - 160), (x + w, y + h - 96), (1, 0), 0, **dark)
        ajartime.hall_door(m, k, 3, (x + 96, y + h), (x + 160, y + h), (0, 1), 0, **dark)
        over((x, y + 96), (x, y + 160), "T" + W)
        over((x + w, y + h - 160), (x + w, y + h - 96), "T" + W)
        over((x + 96, y + h), (x + 160, y + h), "T" + W)
        # the boxes: west, north, east. Each is (its middle, the way from the
        # hall to its back, the way along its glass)
        self.box = {}
        for n, (bx, by, u) in enumerate(((x - 136, cy, (-1, 0)), (cx, y + h + 136, (0, 1)), (x + w + 136, cy, (1, 0))), 1):
            v = (-u[1], u[0])
            self.box[n] = (bx, by, u, v)
            hw, hh = (120, 112) if u[0] else (112, 120)
            m.sector(rect(bx - hw, by - hh, bx + hw, by + hh), floor=BOXF, ceil=BOXF + 128, light=210,
                     **dress(wall="B", ftex="BF", ctex="BC"))
            g = (bx - u[0] * 136, by - u[1] * 136)
            ga, gb = (g[0] - v[0] * 80, g[1] - v[1] * 80), (g[0] + v[0] * 80, g[1] + v[1] * 80)
            ajartime.glass(m, ga, gb, u, BOXF, **(dict(trim=(tx("GT"), tx("GT"))) if LOOK else {}))
            d = (bx + u[0] * 120, by + u[1] * 120)
            da, db = (d[0] - v[0] * 32, d[1] - v[1] * 32), (d[0] + v[0] * 32, d[1] + v[1] * 32)
            ajartime.box_door(m, k, n, da, db, u, BOXF, **dark)
            if open:
                # beside the glass, plates that wind the fight as it is played:
                # back on the left of one who looks out, on on the right
                for side in (-1, 1):
                    ajartime.wind(m, bx - u[0] * 118 + v[0] * 96 * side, by - u[1] * 118 + v[1] * 96 * side,
                                  {(-1, 0): 180, (0, 1): 90, (1, 0): 0}[u], side > 0)
            if LOOK:
                # the wall under and over the glass is the hall's on the
                # hall's side and the box's on the box's; the glass has a
                # frame, and is clear inside it
                over(ga, gb, W, lower=tx(W), dontpegbottom=True)
                ia, ib = (ga[0] + u[0] * 16, ga[1] + u[1] * 16), (gb[0] + u[0] * 16, gb[1] + u[1] * 16)
                # (the first hall's north box, whose glass faces the way in, has the cracked, taped pane: look 3's GX)
                pane = "GX" if LOOK == 3 and k == 1 and n == 2 else "GL"
                over(ia, ib, "B", lower=tx("B"), dontpegbottom=True, mid=tx(pane), midboth=True)
                over(da, db, "B")
            # the zone: the box, its glass, and the recess and stub of its door
            lo = (bx - u[0] * 135 - abs(v[0]) * 112, by - u[1] * 135 - abs(v[1]) * 112)
            hi = (bx + u[0] * 190 + abs(v[0]) * 112, by + u[1] * 190 + abs(v[1]) * 112)
            ajartime.zone(m, k, n, min(lo[0], hi[0]), min(lo[1], hi[1]), max(lo[0], hi[0]), max(lo[1], hi[1]))
        if open:
            # and in the hall, either side of the way in (for one who comes back
            # to the fight on foot, from a box left over from an earlier one)
            ajartime.wind(m, cx + 176, y + 2, 90, False)
            ajartime.wind(m, cx - 176, y + 2, 90, True)
        # the way on: a steel door in the north wall, shut until the fight is won
        a, b = (x + w - 192, y + h), (x + w - 128, y + h)
        c, d = (a[0], a[1] + 16), (b[0], b[1] + 16)
        m.sector([a, b, d, c], floor=0, ceil=0, light=160, wall="AJBOLT", ftex="AJTRIMF", ctex="AJTRIMF",
                 id=3090 + 100 * k)
        m.line(a, b, exact=True)
        m.line(c, d, exact=True)
        if LOOK:                                        # the door is let into the wall of each side
            m.line(a, b, upper=tx("D" + W))
            m.line(c, d, upper=tx("DL"))
        for p, q in ((a, c), (b, d)):
            m.line(p, q, mid="AJTRIM", dontpegbottom=True)
        m.sector(rect(x + w - 256, y + h + 16, x + w - 64, y + h + 208), ceil=128, light=180,
                 **dress(wall="L", ftex="LF", ctex="LC"))
        self.on = ((x + w - 192, y + h + 208), (x + w - 128, y + h + 208))        # the lobby's north wall
        if LOOK and not last:                           # over the way on: the next hall's name
            m.line(*self.on, upper=f"AJYN{LOOK}{k + 1}")
        if LOOK and k > 1:                              # the arch you come in by
            over((cx - 32, y - 320), (cx + 32, y - 320), "W")
        if last:
            m.cut(*self.on)
            # the way out leads back to the first hall (as the player sees it:
            # to the screening room), for the reel; the level ends after it
            m.line(*self.on, special=70, args=(ajartime.REEL_TAG,), playeruse=True, repeatspecial=True, mid="AJEXIT", exact=True)
        HALL = 0

    def at(self, *pts):
        return [(self.x + a, self.y + b) for a, b in pts]

    def spot(self, n, u, v):
        """A place in box n: u from its middle towards its back, v along its glass."""
        bx, by, du, dv = self.box[n]
        return bx + du[0] * u + dv[0] * v, by + du[1] * u + dv[1] * v

    def stock(self, n, *kinds):
        """Things in box n, from the back corners forward."""
        for kind, (u, v) in zip(kinds, ((70, -85), (70, 85), (20, -90), (-30, -90), (-75, -90), (-75, 90))):
            m.thing(*self.spot(n, u, v), kind)

    def more(self, n, *kinds):
        """More for box n, on the floor in its middle."""
        for kind, (u, v) in zip(kinds, ((20, -40), (20, 0), (20, 40), (-30, -40), (-30, 0), (-30, 40))):
            m.thing(*self.spot(n, u, v), kind)


# === the foyer and the small hall ==========================================
# The halls are big, and a fight is short and thick: its monsters come in
# kinds, each kind in its own part of the hall, and the next wave comes while
# half of the last is still alive, so that they are in each other's fire and
# fight each other. (A fight that is long is long to watch again from a box.)
h1 = Hall(1, -192, 0, 1152, 960, pillar(256, 352) + pillar(832, 352) + platform(192, 576) + platform(768, 576))


# === the screening room: where the reel is watched =========================
# Vadim (2026-11-22): in the reel, a clip of hall 1 had its monsters walking
# round the seat, as if the demo played in the room. The engine cannot show a
# thing to a camera and hide it from the player, so the player does not sit
# in hall 1: the last way out leads here, to a copy of hall 1's front far
# north of everything (in no zone of time.zs: no fight, box or lobby is near),
# and hall 1 itself is only filmed. From the seat, looking at the screen, it
# is hall 1: its floor, rows, bands of light and pillars, its walls and
# ceiling in its colour, the way in with the step down (a corridor that ends
# in a wall, where hall 1's leads to the foyer: it is behind the screen once
# that is down) and the screen over it as a won fight leaves it, time door 1
# shut in the west wall (its dark surround and lintel; no portal, no line
# id). It has no zone, no time door, no box, no glass and nothing of a
# show: only its sectors' tag REEL_ROOM, whose lights the reel puts down
# (time.zs), and the reel's screen and seat. Its lines are not on the map.
ROOM_DY = 4096      # how far north of hall 1 (a multiple of 64: walls and flats lie as there)
ROOM_DEEP = 448     # how much of hall 1's front: the seat is 420 from the screen, a wall 28 behind it
ROOM = set()        # its sectors


def screening_room(h, dy):
    global HALL
    HALL = h.k
    first = len(m.sectors)
    x, y, w = h.x, h.y + dy, h.w
    cx = x + w // 2
    W = "G" if h.ceil > 256 else "H"
    front(h.k, x, y, w, h.h, h.blocks, h.ceil, h.light, ajartime.REEL_ROOM, upto=ROOM_DEEP, screen=True)
    m.thing(cx, y + 420, 14, angle=270, id=ajartime.REEL_TAG)        # where the last way out leads: a seat for it
    way_in(cx, y, h.ceil)
    # time door 1, shut, as ajartime.hall_door makes it but for the portal:
    # a recess 16 deep in the door's surround, the door's face at its back
    a, b = (x, y + 96), (x, y + 160)
    c, d = (x - ajarmap.DEPTH, y + 96), (x - ajarmap.DEPTH, y + 160)
    trim, flat = (tx("TT"), tx("TT")) if LOOK else (f"AJTR{ajartime.TIME}", f"AJTF{ajartime.TIME}")
    m.sector([a, b, d, c], floor=0, ceil=ajarmap.DOOR_H, light=176, wall=trim, ftex=flat, ctex=flat)
    m.line(c, d, mid=f"AJDR{ajartime.TIME}")
    over(a, b, "T" + W)
    HALL = 0
    ROOM.update(range(first, len(m.sectors)))


def unmapped(ld, sides, a, b, si, other, tex):
    """The screening room's lines are not drawn on the automap."""
    if si in ROOM or other in ROOM:
        ld["dontdraw"] = True


screening_room(h1, ROOM_DY)
m.line_hook = unmapped
if LOOK:
    # the foyer: a runner from the street doors to the way in, lamps, the box
    # office (shut) on the west wall, a bench on the east, posters of the
    # town's other places; north of the box office one of a place not seen yet, COMING SOON (PG, 2026-12-26: MAP25's
    # machine hall; PLAN.md, "The seen-early props")
    ajarmap.fitted(m, (64, -768, 704, -320),
                   [((352, -768, 416, -320), dress(ftex="RG"))] +
                   [((x, y, x + 64, y + 64), dress(ctex="FL")) for x in (192, 512) for y in (-640, -512)] +
                   [((64, -656, 96, -528), dict(floor=UP + 40, **dress(ftex="CT", side="CS"))),
                    ((672, -640, 704, -512), dict(floor=UP + 16, **dress(ftex="BE", side="BE")))],
                   floor=UP, ceil=192, light=200, **dress(wall="F", ftex="FF", ctex="FC"))
    for a, b, part in (((64, -656), (64, -528), "BO"), ((320, -768), (448, -768), "ST"),
                       ((96, -320), (160, -320), "PA"), ((160, -320), (224, -320), "PB"),
                       ((544, -320), (608, -320), "PC"), ((608, -320), (672, -320), "PD"),
                       ((704, -496), (704, -432), "PE"), ((704, -432), (704, -368), "PF"),
                       ((64, -448), (64, -384), "PG")):
        m.cut(a, b)
        m.line(a, b, mid=tx(part), exact=True)
    m.line((256, -320), (512, -320), upper=f"AJYN{LOOK}1", exact=True)
else:
    m.sector(rect(64, -768, 704, -320), floor=UP, ceil=192, light=200)
m.thing(384, -640, 1, angle=90)
spots(2001, (300, -480))                    # shotgun
spots(2002, (468, -480))                    # chaingun
spots(2049, (300, -430), (340, -430))       # boxes of shells
spots(2048, (468, -430), (428, -430))       # boxes of bullets
spots(2018, (384, -400))                    # armour
first(1, 3001, *h1.at((112, 860), (184, 860), (256, 860), (112, 790), (184, 790), (256, 790)))       # imps, north-west
first(1, 9, *h1.at((1040, 860), (968, 860), (896, 860), (1040, 790)))                               # shotgun guys, north-east
first(1, 3002, *h1.at((480, 560), (672, 560), (480, 460), (672, 460)))                              # demons, the middle
first(1, 65, *h1.at((100, 480), (1052, 480)))                                                       # a chaingunner at each side
first(1, 3005, *h1.at((576, 700), (576, 300)))
# What the fight is remembered by, and seen again from a box: an arch-vile
# comes while the first monsters are still about (it raises them), and there
# is nothing in the player's hands for it: the rocket launcher is in the first
# box. With it come hell knights down the west side and revenants down the
# east, across the hall from each other. Then two more arch-viles: the BFG is
# in the second box.
cue(1, 2, 10, 64, *h1.at((576, 860)), angle=270, always=True)
cue(1, 2, 10, 69, *h1.at((120, 300), (120, 400), (120, 600)))
cue(1, 2, 10, 66, *h1.at((1032, 300), (1032, 400), (1032, 600)), angle=180)
cue(1, 3, 6, 64, *h1.at((200, 200), (952, 200)), always=True)
cue(1, 3, 6, 67, *h1.at((400, 860), (752, 860)), angle=270)
cue(1, 3, 6, 3005, *h1.at((576, 500), (400, 400), (752, 400)))
h1.stock(1, 2003, 2046, 2046, 2012, 2049, 2048)
h1.stock(2, 2006, 17, 2012, 2012, 2046, 2049)
h1.stock(3, 2012, 2012, 2046, 17, 2049, 2011)
# armour in every box (Vadim: he came out of the boxes too weak; the
# ammunition was right, but for a few more cells): green armour, and a cell
# pack from where the BFG is
h1.more(1, 2018)
h1.more(2, 2018, 17)
h1.more(3, 2018, 17)

# === the second hall ========================================================
h2 = Hall(2, 2752, 0, 1536, 1216, pillar(384, 352) + pillar(1088, 352) + platform(320, 736) + platform(1024, 736),
          open=True)        # the box's door is open from the start: the fight is fought again, beside oneself
ajarmap.doorway(m, 1, h1.on[0], h1.on[1], (0, 1), 0,
                (h2.cx - 32, -320), (h2.cx + 32, -320), (0, -1), UP)
spots(82, (h2.cx, -200))                    # super shotgun
spots(2049, (h2.cx - 60, -200), (h2.cx + 60, -200))
spots(2048, (h2.cx - 60, -150))
spots(2012, (h2.cx + 60, -150))
# for having come through a fight: a megasphere, and something for the
# rocket launcher and the BFG that hall 1's boxes gave
spots(83, (h2.cx, -100))
spots(2046, (h2.cx - 60, -100))
spots(17, (h2.cx + 60, -100))
first(2, 3001, *h2.at(*[(200 + 160 * i, 1080) for i in range(8)]))                                  # imps along the far wall
first(2, 65, *h2.at((120, 608), (1416, 608), (120, 300), (1416, 300)))                              # chaingunners down the sides
first(2, 69, *h2.at((600, 900), (936, 900), (600, 760), (936, 760)))                                # hell knights, the middle
first(2, 66, *h2.at((200, 800), (200, 900), (300, 800), (300, 900)))                                # revenants, the west
first(2, 3005, *h2.at((768, 500), (600, 400), (936, 400), (768, 300)))
first(2, 3002, *h2.at((500, 250), (1036, 250), (650, 250), (886, 250)))
# remembered by: a cyberdemon in the middle of the hall, in the thick of them
cue(2, 2, 14, 16, *h2.at((768, 608)), angle=270, always=True)
cue(2, 2, 14, 67, *h2.at((1300, 800), (1300, 950), (1300, 500)), angle=180)             # mancubi, the east
cue(2, 2, 14, 68, *h2.at((220, 200), (1316, 200)), angle=90)
cue(2, 3, 8, 64, *h2.at((768, 1080)), angle=270, always=True)
cue(2, 3, 8, 3003, *h2.at((500, 608), (1036, 608), (768, 900)), angle=270)
cue(2, 3, 8, 71, *h2.at((768, 300)))
cue(2, 3, 8, 66, *h2.at((1300, 1000), (1300, 1100), (1200, 1100)), angle=180)
h2.stock(1, 2012, 2012, 2049, 2046, 2046)
h2.stock(2, 2012, 2012, 2049, 2046, 2011)
h2.stock(3, 2012, 2012, 2049, 2046, 2011, 17)
# (what was in the boxes' cupboards lies on the floor now: the room keys are gone)
h2.more(1, 2018, 17, 2046, 17)
h2.more(2, 2018, 17, 17, 2013)
h2.more(3, 2018, 17)

# === the great hall: the arrow, the wall that opens ==========================
h3 = Hall(3, 5696, 0, 1920, 1472, pillar(448, 352) + pillar(1408, 352) + pillar(1216, 704) +
          platform(384, 992) + platform(1344, 992) + platform(320, 576, arrow=True),
          ceil=288, last=True, open=True)       # an open fight, as hall 2 is
ajarmap.doorway(m, 2, h2.on[0], h2.on[1], (0, 1), 0,
                (h3.cx - 32, -320), (h3.cx + 32, -320), (0, -1), UP)
spots(2004, (h3.cx, -200))                  # plasma rifle
spots(17, (h3.cx - 60, -200))
spots(2046, (h3.cx + 60, -200))
spots(2049, (h3.cx - 60, -150))
spots(2012, (h3.cx + 60, -150))
spots(83, (h3.cx, -150))                    # megasphere (it was blue armour)
spots(2046, (h3.cx - 60, -100))
spots(17, (h3.cx + 60, -100))
# (Vadim: more rockets for this one) four more boxes by the way in, and two
# more in each of its boxes
spots(2046, (h3.cx - 100, -250), (h3.cx + 100, -250), (h3.cx - 100, -150), (h3.cx + 100, -150))
spots(8, (h3.cx, -250))                     # a backpack (Vadim, 2026-11-19)
# the wall the arrow points at: straight south of its block. It opens with
# USE, from the hall only; behind it the level's one secret.
sx = h3.x + 384
a, b = (sx, 0), (sx + 64, 0)
c, d = (sx, -16), (sx + 64, -16)
m.sector([a, b, d, c], floor=0, ceil=0, light=160, ftex="AJTRIMF", ctex="AJTRIMF", id=3399)
m.line(a, b, special=11, args=(3399, 32), playeruse=True, exact=True)
for p, q in ((a, c), (b, d)):
    m.line(p, q, mid="AJTRIM", dontpegbottom=True)
m.sector(rect(sx - 32, -144, sx + 96, -16), ceil=128, light=220, special=1024, **dress(wall="C", ftex="LF", ctex="LC"))
if LOOK:                                    # shut, it is the wall of each side
    m.line(a, b, upper=tx("G", 3))
    m.line(c, d, upper=tx("C"))
spots(83, (sx + 32, -80))                   # megasphere (the BFG is in hall 1's second box now)
spots(17, (sx, -110), (sx + 64, -110))
first(3, 3001, *h3.at(*[(160 + 170 * i, 1360) for i in range(10)]))                                 # imps along the far wall
first(3, 65, *h3.at((120, 736), (1800, 736), (120, 400), (1800, 400), (120, 1100), (1800, 1100)))   # chaingunners down the sides
first(3, 66, *h3.at((700, 1000), (1220, 1000), (700, 900), (1220, 900)))
first(3, 3005, *h3.at((960, 600), (760, 500), (1160, 500), (860, 350), (1060, 350)))
first(3, 69, *h3.at((800, 1200), (1120, 1200), (800, 1100), (1120, 1100)))
first(3, 67, *h3.at((300, 900), (1620, 900)))
cue(3, 2, 16, 68, *h3.at((250, 250), (1670, 250), (960, 250)), angle=90)
cue(3, 2, 16, 69, *h3.at((250, 1250), (350, 1250), (250, 1150)))
cue(3, 2, 16, 58, *h3.at((860, 160), (1060, 160), (860, 1300), (1060, 1300), (960, 480)))
cue(3, 2, 16, 71, *h3.at((960, 900)))
cue(3, 3, 10, 3003, *h3.at((600, 600), (1320, 600), (960, 1250), (960, 400)), angle=270)
cue(3, 3, 10, 64, *h3.at((200, 736), (1720, 736)), always=True)
cue(3, 3, 10, 66, *h3.at((1620, 1250), (1720, 1250), (1620, 1150)), angle=180)
# remembered by: two cyberdemons at once, with whatever is left around them
cue(3, 4, 6, 16, *h3.at((760, 736), (1100, 736)), angle=270, always=True)
cue(3, 4, 6, 3001, *h3.at((200, 1300), (1720, 1300), (200, 160), (1720, 160)))
h3.stock(1, 2012, 2012, 17, 2046, 2011)
h3.stock(2, 2012, 2012, 17, 2046, 2049, 2011)
h3.stock(3, 2012, 2012, 17, 2046, 2049, 2011)
h3.more(1, 2018, 17, 17, 2013, 2046, 2046)
h3.more(2, 2018, 17, 2019, 17, 2046, 2046)
h3.more(3, 2018, 17, 2046, 2046)
flush()

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap())
