"""What the two side frames of MAP22's hotel THEN (tools/side22.py lobby(), tools/onside_lobby.py) have left in the hotel
forty years on: MAP02 and its copies in MAP10 and MAP30 (PLAN.md, "MAP02, MAP10, MAP30: the side frames' trace").
Nothing of it works or is a thing: a floor and a wall (Vadim, 2026-12-22: "let's leave some trace of side frames there,
but not functional"). The numbers are MAP02's; the pictures are tools/gfx_sidetrace.py's (the hotel's look 1 only).

  floor(m)        frame A, lying in the lobby's floor: its steel rim still in the floor, the hole poured full. Into
                  MAP02's own map, after everything else and after map_hinges2.THEN is taken (what MAP22 and SIDE3 lift:
                  THEN the frames themselves are there). ajarmap.excerpt brings it to MAP10 and MAP30.
  over(m)         frame B, standing in the gallery's back wall: the doorway to the garden stands in its opening; over it
                  the frame's lintel, the jambs' top and the brick between. MAP02: the upper face of the doorway's mouth.
  room(m)         room 106 (the locked guest room where BLUE leans): the lying frame of its carpet (tools/side22.py) as frame
                  A's trace, and the niche over the bed's head, empty, its wood dull and dusty (PLAN.md, "MAP02: room 106's
                  trace of the lying frame").
  blind(m, ...)   the same in a copy, where excerpt() leaves the doorway out: its mouth as a shallow recess, no way on.
"""
import ajarmap
import map_hinges2 as mh2
from udmf import rect

A = (352, 266.4, 416, 420)              # onside_lobby.py's frames (it asserts that these are its own: importing it here
B = (96, 160)                           # would make its modules before MAP02 is done)
WALL_Y, GZ = 576, 112
ON = mh2.LOOK == "1"                    # (the pictures are drawn on the first look's wall)
RIM = 4                                 # the steel's width seen in the floor and in the wall
FILL_W, FILL_H = 64, 160                # AJ2VF1 in units (128 by 320 pixels). MAP10's and MAP30's copies are moved by
                                        # whole multiples of both, so the panning below holds there as it stands
HOLE = (-1144, -84, -1080, 69.6)        # room 106's lying frame and niche: side22.py's HOLE and NICHE in MAP02 (it asserts
NICHE = (-1036, -140, -996, -112)       # that they are its own)
NICHE_Z = (60, 104)
MOUTH = ((B[0], WALL_Y), (B[1], WALL_Y))


def floor(m):
    """Frame A's trace. The two sectors of the lobby's floor it lies across keep their numbers (MAP30 names MAP02's
    sectors by number) and their outer edges uncut: each gets a notch of A's outline. The rim and the filling, three
    sectors, come after all the others."""
    if not ON:
        return
    x1, y1, x2, y2 = A
    n = len(m.sectors)

    def find(box):
        return next(i for i, p in enumerate(m.polys) if set(p) == set(rect(*box)))
    south, north = find((288, 256, 512, 408)), find((288, 408, 512, 448))
    assert all(m.sectors[i]["floor"] == 0 and m.sectors[i]["ftex"] == mh2.LOBBY["ftex"] for i in (south, north))
    m.polys[south] = [(288, 256), (288, 408), (x1, 408), (x1, y1), (x2, y1), (x2, 408), (512, 408), (512, 256)]
    m.polys[north] = [(288, 408), (288, 448), (512, 448), (512, 408), (x2, 408), (x2, y2), (x1, y2), (x1, 408)]
    base = m.sectors[south]
    assert base == m.sectors[north]
    _poured(m, A, base)
    assert len(m.sectors) == n + 3


def _poured(m, box, base):
    """The rim and the filling in the hole `box` left in a floor whose sector is `base`: three sectors."""
    x1, y1, x2, y2 = box
    a1, b1, a2, b2 = x1 + RIM, y1 + RIM, x2 - RIM, y2 - RIM
    mid = (x1 + x2) / 2
    for x, a in ((x1, a1), (x2, a2)):
        m.polys.append(_clockwise([(x, y1), (x, y2), (mid, y2), (mid, b2), (a, b2), (a, b1), (mid, b1), (mid, y1)]))
        m.sectors.append(dict(base, ftex="AJTRIMF"))
    m.polys.append(rect(a1, b1, a2, b2))
    m.sectors.append(dict(base, ftex="AJ2VF1", raw=dict(base["raw"], xscalefloor=2.0, yscalefloor=2.0,
                                                        xpanningfloor=float(-a1 % FILL_W),
                                                        ypanningfloor=float(b2 % FILL_H))))


def room(m):
    """Room 106's trace. Its floor's three cells along the hole keep their numbers and their outer edges uncut, as in
    floor(): the end ones get a notch, the middle one, cut through, its west part; its east part, the rim, the filling and
    the niche, five sectors, come after all the others."""
    if not ON:
        return
    x1, y1, x2, y2 = HOLE
    n = len(m.sectors)

    def find(box):
        return next(i for i, p in enumerate(m.polys) if set(p) == set(rect(*box)))
    w, e = -1248, -1056                                 # the floor west of the bed (the pillow's row, the quilt's, the rest)
    low, mid, high = find((w, -88, e, -64)), find((w, -64, e, 48)), find((w, 48, e, 144))
    base = m.sectors[mid]
    assert base["floor"] == 0 and base["ftex"] == mh2.ROOM["ftex"] and base == m.sectors[low] == m.sectors[high]
    m.polys[low] = [(w, -88), (w, -64), (x1, -64), (x1, y1), (x2, y1), (x2, -64), (e, -64), (e, -88)]
    m.polys[high] = [(w, 48), (w, 144), (e, 144), (e, 48), (x2, 48), (x2, y2), (x1, y2), (x1, 48)]
    m.polys[mid] = rect(w, -64, x1, 48)
    m.polys.append(rect(x2, -64, e, 48))
    m.sectors.append(dict(base))
    _poured(m, HOLE, base)
    # the niche: side22.py's; the wallpaper under it hangs from the ceiling as the wall's beside it, the 8 over it are its
    # wood (as THEN)
    nx1, ny1, nx2, ny2 = NICHE
    m.sector(rect(*NICHE), floor=NICHE_Z[0], ceil=NICHE_Z[1], light=base["light"], wall="AJ2VNW", ftex="AJ2VNF",
             ctex="AJ2VNC", side=base["wall"])
    m.line((nx1, ny2), (nx2, ny2), dontpegtop=True, dontpegbottom=True)
    assert len(m.sectors) == n + 5


def _clockwise(poly):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    return poly if area < 0 else poly[::-1]


def over(m, dx=0, dy=0):
    """Frame B's trace over the doorway's mouth: the picture is 128 high, from the doorway's top to the ceiling."""
    if not ON:
        return
    assert mh2.TALL - (GZ + ajarmap.DOOR_H) == 128
    m.line(*((x + dx, y + dy) for x, y in MOUTH), upper="AJ2VW1")


def blind(m, dx, dy, light, dark, jamb=None):
    """The doorway in a copy of the lobby moved by (dx, dy): its recess as deep as MAP02's before the portal's line,
    its stone at `light`, a stone back at `dark` (not black: it is to be seen that there is no way on); the gallery is scenery there, out of reach, and its monsters stay out of it. Returns
    the sector's number (None with another look). `jamb`: the two jambs' own light, where the gallery is so dark that
    their pale stone (east and west walls, which Doom draws lighter) would stand out as two lines."""
    assert dx % FILL_W == 0 and dy % FILL_H == 0, ("the poured floor's picture would shift", dx, dy)
    if not ON:
        return None
    (x1, y), (x2, _) = ((p[0] + dx, p[1] + dy) for p in MOUTH)
    y2 = y + ajarmap.DEPTH
    i = m.sector(rect(x1, y, x2, y2), floor=GZ, ceil=GZ + ajarmap.DOOR_H, light=light, wall="AJARCH", ftex="AJARCHF",
                 ctex="AJARCHF")
    over(m, dx, dy)
    m.line((x1, y), (x2, y), blockmonsters=True)
    m.line((x1, y2), (x2, y2), lit=dark)
    if jamb is not None:
        for x in (x1, x2):
            m.line((x, y), (x, y2), lit=jamb)
    return i
