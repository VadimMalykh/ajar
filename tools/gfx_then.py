"""The then and now lab's own pictures (map THEN, tools/map_then.py).

  AJTHL2, AJTHL3   a lever on the lab wall of MAP11's look 2 (Thaw, THEN) and
                   look 3 (Post Box, NOW), 256 high, the lever at hand height
                   from the floor (lay it with dontpegbottom); both switches
  AJTHD3           the same place NOW where a fixture's lever was: its plate
                   rusted, the lever gone, two bolt holes (does nothing)
MAP21 (tools/map_longrun.py):
  AJCKTR, AJCKTF   the trim of a frame that takes only the clocked door: ivory
                   bands with a clock face in each 64 (wall and flat)
  AJTHK2, AJTHK3   the machine desk's panel, 64 by 40 (the desk's lower face):
                   then two key switches marked 1 and 2 and a lamp; now
                   smashed, the switches torn out
The clocked door is gfx.py's (door(CLOCKED)); the hatch's steps' faces are MAP17's crates (AJDSTOR); the heap's
crates are their own (heap(), below: AJ21H*); a burnt hole's edges are Doom's ASHWALL2.
"""
import math
import random

from gfx import Img, levers, lever, unpng, shade, text

IVORY, BRASS, INK = (226, 218, 196), (190, 150, 70), (40, 34, 30)


def make(out):
    walls = {n: unpng(out[f"textures/AJILA{n}.png"]) for n in (2, 3)}
    levers(out, "AJTHL2", walls[2], 256)
    levers(out, "AJTHL3", walls[3], 256)
    out["textures/AJTHD3.png"] = dead_lever(walls[3], 256).png()


def dead_lever(wall, h):
    """Where a lever was, on `wall` tiled down to `h` rows (as gfx.lever): its plate rusted, lamp and lever gone."""
    dead = lever(wall, False, h)
    cy = h - 52
    rust, dark = (112, 70, 40), (34, 26, 20)
    rnd = random.Random(77)
    for y in range(cy - 26, cy + 24):                            # the plate, rusted over, lamp and lever gone
        for x in range(18, 46):
            dead.set(x, y, shade(rust, rnd.uniform(0.75, 1.15)))
    for y in (cy - 20, cy + 18):
        dead.disc(32, y, 2, dark)                                # where the bolts were
    dead.rect(30, cy - 8, 34, cy + 10, shade(rust, 0.6))         # a scar where the slot was
    return dead


def clock_trim():
    """MAP21: the trim of a frame that takes only the clocked door."""
    im = Img(64, 64, IVORY)
    im.noise(4, 2110)
    for y in range(0, 64, 32):
        im.rect(0, y, 64, y + 2, shade(BRASS, 0.6))
        im.rect(0, y + 2, 64, y + 3, shade(BRASS, 1.2))
        im.disc(31.5, y + 16, 11, shade(BRASS, 0.7))
        im.disc(31.5, y + 16, 9, (244, 238, 222))
        for k in range(12):                                     # the hours
            a = k * math.pi / 6
            im.set(round(31.5 + 7 * math.cos(a)), round(y + 16 + 7 * math.sin(a)), INK)
        im.rect(31, y + 9, 33, y + 17, INK)                     # ten to two
        im.rect(32, y + 15, 38, y + 17, INK)
    return im


def desk_panel(live):
    """MAP21: the machine desk's lower face, 64 by 40. Then: two key switches
    (1 and 2) and a lamp between them; now: smashed."""
    im = Img(64, 40, (150, 156, 160) if live else (78, 74, 66))
    im.noise(5 if live else 12, 2120 + live)
    im.frame(0, 0, 64, 40, (84, 86, 90), 2)
    rnd = random.Random(2130)
    if live:
        for cx, n in ((16, 1), (48, 2)):
            im.disc(cx, 22, 7, (60, 62, 66))
            im.disc(cx, 22, 5, (200, 196, 170))
            im.rect(cx - 1, 16, cx + 1, 28, (40, 40, 44))      # the key's slot
            for k in range(n):                                  # its number as dots
                im.disc(cx - 3 * (n - 1) + 6 * k, 7, 1, INK)
        im.disc(32, 22, 3, (200, 60, 40))                       # the lamp
    else:
        for cx in (16, 48):
            im.disc(cx, 22, 7, (24, 20, 18))                    # holes where the switches were
            for _ in range(14):
                im.set(cx + rnd.randint(-9, 9), 22 + rnd.randint(-9, 9), (40, 34, 28))
        for x in range(4, 60):                                  # a crack across it
            im.set(x, 12 + (x * 7 // 13) % 9, (30, 26, 22))
    return im


def make_longrun(out):
    import gfx
    if gfx.CLOCKDOOR:                                            # the look chosen (tools/gfx_clockdoor.py: 3, the game's)
        import gfx_clockdoor
        tr, fl = gfx_clockdoor.trim(gfx.CLOCKDOOR)
    else:
        tr = fl = clock_trim()
    out["textures/AJCKTR.png"] = tr.png()
    out["flats/AJCKTF.png"] = fl.png()
    out["textures/AJTHK2.png"] = desk_panel(True).png()
    out["textures/AJTHK3.png"] = desk_panel(False).png()
    causes(out)
    pocket(out)
    heap(out)


# === MAP21: the pocket is the corridor (PLAN.md, "MAP21: the pocket is the corridor") ======================
#   AJ21GRW          NOW: the night grille's wreck across the corridor at y 640, a middle texture 192 by 256
#                    laid from the ceiling (216): stubs of its rails in both walls, stubs of its bars at the
#                    ceiling, a piece of its top rail hanging; the rest gone (THEN the grille is AJGRIL, its
#                    rails at 30 to 34 over the floor and every 64 up, its bars every 16 from 6)
#   AJ21GB1, AJ21GB2 NOW: the corridor's floor (look 3) with bars of the grille lying on it (64 grid)
#   AJ21TRW          NOW: the turnstile's wreck, 48 by 64, laid from the rubble in its opening: the post, its
#                    arms bent and broken
#   AJ21KN, AJ21NL   THEN: the corridor's ceiling at night (look 2's tile, its tube out); the same with a night
#                    lamp, lit, at the tile's corner (laid at x 1376..1440: the lamp on the corridor's middle)
TARNISH, VERDI = (150, 116, 50), (92, 124, 100)


def _bar(im, pts, w=2, c=TARNISH, rnd=None):
    """A brass bar along the points `pts`, w either side of its line, shaded, tarnished."""
    rnd = rnd or random.Random(2200)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(abs(x2 - x1), abs(y2 - y1), 1) * 2
        for k in range(n + 1):
            x, y = x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n
            for d in range(-w, w + 1):
                f = 1.15 - 0.25 * abs(d) / w if d < w else 0.55          # lit on one edge, a dark edge
                px, py = (round(x + d), round(y)) if abs(y2 - y1) > abs(x2 - x1) else (round(x), round(y + d))
                im.set(px, py, shade(VERDI if rnd.random() < 0.08 else c, f * rnd.uniform(0.88, 1.08)))


def _grille_wreck():
    """The night grille NOW, 192 by 256, row 0 at the ceiling: THEN's grille (AJGRIL: its bars every 16 from 6, set in
    the floor and the ceiling; its rails 30 to 34 over the floor and every 64 up, set in the walls), broken through.
    Every piece left is held (Vadim, 2026-12-16, image13: "some parts of this broken grid are just hanging in the air"):
    a bar stands in the floor or hangs from the ceiling, a rail's piece is set in a wall or joined to such a bar, with
    a collar where they cross; a few bent. Near the walls more is left (two or three bars a side, the rails between
    them and the wall); the middle, 96 wide, is open from the bars' stubs at the floor to those at the ceiling."""
    im = Img(192, 256, (0, 0, 0, 0))
    rnd = random.Random(2201)
    rails = (32, 96, 160, 224)                                   # the rails' middles (rows: 256 less the height)
    joints = []

    def bar(x, y0, y1, bend=0):
        """Bar x (its middle) from row y0 (the floor 255 or the ceiling 0) to y1, its last third bent by `bend`."""
        k = y0 + (y1 - y0) * 2 // 3
        _bar(im, [(x, y0), (x, k), (x + bend, y1)], 2, rnd=rnd)
        for r in rails:
            if min(y0, k) <= r <= max(y0, k):
                joints.append((x, r))

    def rail(r, x0, x1, droop=0):
        """A piece of rail r from x0 (a wall, or a bar it is joined to) to x1, its loose end drooping by `droop`."""
        _bar(im, [(x0, r), (x0 + (x1 - x0) * 3 // 4, r + droop // 3), (x1, r + droop)], 2, rnd=rnd)

    # the west side: bars 8 and 24 left standing and hanging, the rails between them and the wall
    bar(8, 255, 140)                                             # from the floor past the second rail
    bar(8, 0, 74, -3)                                            # from the ceiling past the top rail
    bar(24, 255, 196, 6)                                         # past the bottom rail, its top bent
    bar(24, 0, 46, 5)
    bar(40, 255, 236)                                            # stubs
    bar(40, 0, 22)
    rail(224, 0, 36, 5)                                          # the bottom rail: the wall, 8 and 24, a broken end
    rail(160, 0, 18, 4)                                          # the second: the wall and 8
    rail(96, 0, 14, 6)                                           # the third: in the wall only
    rail(32, 0, 34, 7)                                           # the top: the wall, 8 and 24
    # the east side: bars 184, 168 and 152
    bar(184, 255, 120, 2)
    bar(184, 0, 60)
    bar(168, 255, 210, -7)
    bar(168, 0, 52, -4)
    bar(152, 255, 242)
    bar(152, 0, 30, -6)
    rail(224, 191, 160, 6)                                       # the wall, 184 and 168, a broken end
    rail(160, 191, 176, 5)                                       # the wall and 184
    rail(96, 191, 180, 4)                                        # in the wall only
    rail(32, 191, 160, 8)                                        # the wall, 184 and 168
    # the middle, broken through: stubs at the floor, short ones at the ceiling, and a piece of the top rail
    # hanging from the two bars that still reach it, one end bent down
    for x, lo, hi in ((56, 244, 18), (72, 0, 26), (88, 248, 40), (104, 240, 40), (120, 246, 14), (136, 0, 24)):
        if lo:
            bar(x, 255, lo, rnd.choice((-2, 2)))
        if hi:
            bar(x, 0, hi, rnd.choice((-3, 3)) if hi < 40 else 0)
    rail(32, 88, 104)
    _bar(im, [(104, 32), (122, 34), (138, 46), (144, 62)], 2, rnd=rnd)   # past 104 it hangs down, bent
    for x, r in joints:                                          # a collar where a bar holds a rail
        if any(im.px[r * 192 + min(191, max(0, x + d))][3] for d in (-5, 5)):
            im.disc(x, r, 3, shade(TARNISH, 0.7))
            im.disc(x - 0.5, r - 0.5, 1.5, shade(TARNISH, 1.25))
    return im


def _floor_bars(k):
    from gfx_institute import floors
    base = floors(3)["FC"]
    im = Img(64, 64)
    im.px = [list(p) for p in base.px]
    rnd = random.Random(2210 + k)
    shadow = (40, 32, 24)
    lines = ([[(6, 52), (58, 16)], [(10, 6), (24, 28), (30, 60)]] if k == 1 else
             [[(4, 40), (32, 37), (60, 32)], [(18, 37), (16, 28)], [(46, 34), (48, 44)], [(12, 8), (52, 20)]])
    for pts in lines:                                            # a shadow under each, then the bar
        _bar(im, [(x + 1, y + 2) for x, y in pts], 2, shadow, rnd)
        _bar(im, pts, 2, rnd=rnd)
    return im


def _turnstile_wreck():
    im = Img(48, 64, (0, 0, 0, 0))
    rnd = random.Random(2220)
    steel = (128, 124, 116)
    for y in range(14, 64):                                      # the post, against the north side
        for x in range(40, 47):
            im.set(x, y, shade(RUST if rnd.random() < 0.3 else steel, (1.15 if x < 43 else 0.7) * rnd.uniform(0.85, 1.05)))
    im.disc(42, 16, 6, shade(steel, 0.9))                        # its head, the arms' hub
    im.disc(42, 16, 3, shade(RUST, 0.8))
    _bar(im, [(38, 18), (20, 22), (4, 34)], 2, steel, rnd)       # an arm bent down across the opening
    _bar(im, [(38, 20), (26, 40), (14, 60)], 2, steel, rnd)      # one wrenched to the floor
    _bar(im, [(40, 12), (32, 6)], 2, steel, rnd)                 # the third broken off short
    for _ in range(18):
        x, y = rnd.randint(0, 47), rnd.randint(0, 63)
        if im.px[y * 48 + x][3]:
            im.set(x, y, shade(RUST, rnd.uniform(0.7, 1.1)))
    return im


def _night_ceiling(lamp):
    from gfx_institute import ceiling
    im = ceiling(2, "C")
    im.rect(8, 28, 56, 36, (150, 152, 150))                      # the tube out
    if lamp:                                                     # a small round lamp at the corner, lit
        for cx in (0, 64):
            for cy in (0, 64):
                im.disc(cx - 0.5, cy - 0.5, 8, (120, 110, 84))
                im.disc(cx - 0.5, cy - 0.5, 6, (255, 236, 170))
                im.disc(cx - 0.5, cy - 0.5, 3, (255, 252, 230))
    return im


def pocket(out):
    out["textures/AJ21GRW.png"] = _grille_wreck().png()
    out["flats/AJ21GB1.png"] = _floor_bars(1).png()
    out["flats/AJ21GB2.png"] = _floor_bars(2).png()
    out["textures/AJ21TRW.png"] = _turnstile_wreck().png()
    out["flats/AJ21KN.png"] = _night_ceiling(False).png()
    out["flats/AJ21NL.png"] = _night_ceiling(True).png()


# === MAP21: the causes made readable (PLAN.md, "MAP21: the causes made readable") ===================
# Plain first versions, in the rooms' looks (the apparatus is restyled later).
#   AJ21Lnn(N)       a cause's lever THEN with its name plate over it (VALVE, BELT, BEAM), both states;
#   AJ21Dnn          the same NOW: the plate faded, the lever gone (AJTHD3's rust);
#   AJ21Unn(U)       the goods lift's levers THEN, plate LIFT: up in the cause's setting 0, down in 1, kept so by
#                    then.zs (Levers); AJ21CP2(U), AJ21CP3 the lever on the car's own post; AJ21RL3 its rail NOW
#   AJ21Fnn          NOW: the goods-in flap in the bay's west wall, shut, rusted (laid from the floor)
#   AJ21Pnn          the pit's west wall behind the pipe, 512 high: the strap plates that hold it at its
#                    flanges' heights (24, 88, 152 under the ceiling); NOW rusted, a rust run under its mouth
#                    (232 under the ceiling). The pipe itself is real (PLAN.md, "MAP21: the pipe is real"):
#   AJ21PF2, AJ21PF3 THEN, NOW: its eight faces, one texture 80 by 232 laid round them, shaded round
#   AJ21PM2, AJ21PM3 THEN, NOW: its open end seen from below (a flat): the rim, the bore dark
#   AJ21Bnn          the plan board on optics' north wall, 192 wide: the room as one faces it, the
#                    emitter (OFF) in the middle, A left, B top, C right (THEN's targets sit on it)
#   AJ21Snn          optics: a wall's letter (A, B, C) on a plate over where the beam strikes it
#   (nn: map_longrun.PICTURES, each laid as the wall around it)
#   AJ21FLP          THEN: the flap's strips (a middle texture, see through), 64 by 40
#   AJ21RAL, AJ21RAW THEN: the hatch's rail, posts and a bar / the bar only over the belt's end
#                    (middle textures, 256 high, laid from the ceiling at 216: the bar 34 to 40 over the
#                    bay's floor, over a crate's lid)
#   AJ21BT3, AJ21CT3, AJ21CS3   NOW: the belt rusted: its bed, its curbs' tops, their sides
#   sprites AJXS (the stream, 8 by 64, four frames), AJXP (the wet patch, flat), AJXW (the emitter's wreck)
RUST, RUST_D = (124, 70, 38), (70, 40, 24)


def _plated(look, part, shift, words):
    """The wall with a name plate where a lever's plate goes over it (rows 160 to 171)."""
    from gfx_institute import on_wall, plate
    im = on_wall(look, part, 64, shift)
    plate(im, words, 32, 160, look)
    if look == 3:                                                # faded NOW
        rnd = random.Random(2140 + len(words))
        for _ in range(60):
            x, y = rnd.randint(26 - 3 * len(words), 38 + 3 * len(words)), rnd.randint(160, 171)
            p = im.px[y * 64 + x]
            im.set(x, y, shade(p[:3], rnd.uniform(0.8, 0.95)))
    return im


def _dead(wall):
    """AJTHD3's dead lever, on `wall`."""
    dead = lever(wall, False, 256)
    cy = 256 - 52
    rnd = random.Random(77)
    for y in range(cy - 26, cy + 24):
        for x in range(18, 46):
            dead.set(x, y, shade(RUST, rnd.uniform(0.75, 1.15)))
    for y in (cy - 20, cy + 18):
        dead.disc(32, y, 2, (34, 26, 20))
    dead.rect(30, cy - 8, 34, cy + 10, shade(RUST, 0.6))
    return dead


def _flap(look, part, shift):
    """NOW: the goods-in flap, shut: a steel shutter 40 high at the wall's foot, rusted."""
    from gfx_institute import on_wall
    im = on_wall(look, part, 64, shift)
    rnd = random.Random(2150)
    top = 256 - 40
    for y in range(top, 256):
        for x in range(64):
            im.set(x, y, shade((96, 88, 80) if (y - top) % 8 else (60, 54, 48), rnd.uniform(0.85, 1.1)))
    im.rect(0, top - 3, 64, top, (60, 56, 52))                   # its lintel
    for _ in range(26):                                          # rust
        x, y = rnd.randint(0, 63), rnd.randint(top, 255)
        im.disc(x, y, rnd.uniform(1, 2.5), shade(RUST, rnd.uniform(0.8, 1.2)))
    return im


PIPE_PAINT = (96, 122, 112)                 # the pipe THEN (NOW: RUST)
PIPE_BANDS = (24, 88, 152)                  # the flanges' rows under the ceiling (on the pipe and its plates)


def _pipe(look, part, shift):
    """The wall behind the pipe on the pit's west wall (the pipe itself is the map's: AJ21PFn, AJ21PMn): what holds
    it, a dark strap plate 28 wide and 4 high at each flange's height, a bolt at each end, centred behind the pipe
    (x 32); NOW rusted, with a rust run down the wall under the mouth (232 under the ceiling, z -16)."""
    from gfx_institute import on_wall
    w = on_wall(look, part, 64, shift)
    im = Img(64, 512)
    im.px = [list(w.px[(y % w.h) * 64 + x]) for y in range(512) for x in range(64)]
    now = look == 3
    rnd = random.Random(2160 + look)
    plate = (58, 58, 60)
    for y in PIPE_BANDS:
        for yy in range(y, y + 4):
            for x in range(18, 46):
                im.set(x, yy, shade(RUST if now and rnd.random() < 0.6 else plate,
                                    rnd.uniform(0.75, 1.1) if now else (1.2 if yy == y else 0.8 if yy == y + 3 else 1)))
        im.rect(18, y + 4, 46, y + 5, shade(tuple(im.px[(y + 4) * 64 + 32][:3]), 0.65))      # its shadow on the wall
        for x in (19, 43):                                       # the bolts
            im.rect(x, y + 1, x + 2, y + 3, shade(RUST, 1.25) if now else (120, 116, 108))
            im.set(x + 1, y + 2, (30, 28, 26))
    if now:                                                      # rust run down the wall under the mouth
        for k in range(5):
            x = 28 + k * 2 + rnd.randint(-1, 1)
            for y in range(236, 236 + rnd.randint(20, 70)):
                im.set(x, y, shade(RUST, rnd.uniform(0.6, 1.0)))
    return im


def _pipe_lit(x):
    """How lit the pipe's texture column x is (round it: 0 the face toward the room, east)."""
    ang = math.radians(4.5 * (x + 0.5) - 22.5)
    return 0.42 + 0.68 * (0.5 + 0.5 * math.cos(ang)) ** 1.3


def _pipe_faces(look):
    """The pipe's eight faces (AJ21PF2 THEN, AJ21PF3 NOW), the upper textures of its octagon: 80 wide, a face 10,
    laid round the pipe counter-clockwise from the face toward the room (east, x 0 to 10) by x offset
    (map_longrun.pipe_hook), 232 high from the room's ceiling (row 0) to the mouth (row 231). Shaded round: the light
    from the room's side, the face toward the room brightest, those toward the wall darkest. Flange bands at
    PIPE_BANDS, the collar the last rows over the mouth, its top edge bright."""
    now = look == 3
    c = RUST if now else PIPE_PAINT
    rnd = random.Random(2165 + look)
    im = Img(80, 232)
    blots = [(rnd.uniform(0, 80), rnd.uniform(0, 232), rnd.uniform(1.5, 4), rnd.uniform(0.8, 0.92)) for _ in range(70)] if now else []
    for x in range(80):
        lit = _pipe_lit(x)
        for y in range(232):
            f = lit
            if now:                                              # mottled with rust
                f *= rnd.uniform(0.82, 1.12)
                for bx, by, br, bf in blots:
                    if min(abs(x - bx), 80 - abs(x - bx)) ** 2 + (y - by) ** 2 < br * br:
                        f *= bf
                        break
            for b in PIPE_BANDS:                                 # a flange: its top edge lit, its foot in shadow
                if b <= y < b + 4:
                    f *= 1.3 if y == b else 0.6 if y == b + 3 else 1.08
            if y >= 221:                                         # the collar, the last 11 rows
                f *= 1.4 if y == 221 else 0.65 if y == 231 else 1.05
            elif y == 220:
                f *= 0.7                                         # the pipe's shadow line over it
            im.set(x, y, shade(c, f))
    for b in PIPE_BANDS:                                         # the flanges' bolts, one a face
        for k in range(8):
            x = 10 * k + 5
            im.set(x, b + 1, shade(c, _pipe_lit(x) * 1.45))
            im.set(x, b + 2, shade(c, 0.35))
    return im


def _pipe_mouth(look):
    """The pipe's ceiling, its open end seen from below (AJ21PM2 THEN, AJ21PM3 NOW): the rim in the pipe's colour and
    the bore, 14 across, dark. The pipe's centre (592, 1248) is at the flat's (16, 32) at both times (THEN is 8192
    north, a multiple of 64): the flat is laid by world position."""
    now = look == 3
    c = RUST if now else PIPE_PAINT
    rnd = random.Random(2167 + look)
    im = Img(64, 64, shade(c, 0.6))
    for y in range(64):
        for x in range(64):
            dx, dy = x + 0.5 - 16, y + 0.5 - 32
            d = math.hypot(dx, dy)
            if d < 5:
                im.set(x, y, (10, 10, 10))                       # the bore, deep
            elif d < 7:
                im.set(x, y, shade(c, 0.18 + 0.05 * (d - 5)))    # its inside wall, in the dark
            else:
                f = (0.75 + 0.3 * dx / max(d, 1)) * (1.15 if d < 8 else 1)       # the rim, lit from the room
                im.set(x, y, shade(c, f * (rnd.uniform(0.8, 1.12) if now else 1)))
    return im


def _board(look, part, shift):
    """The plan board, 192 wide: the room as one faces it from the south wall's frame. Texture x is world
    x - 1472, row 216 - z: A (x 32, row 144), C (160, 144), B (108, 80), OFF (84, 144) are where the
    targets sit (map_longrun.BOARD_TARGETS)."""
    from gfx_institute import on_wall
    im = on_wall(look, part, 192, shift)
    now = look == 3
    ground, ink = ((196, 188, 158), (112, 100, 88)) if now else ((236, 236, 228), (40, 70, 130))
    im.rect(4, 32, 188, 230, shade(ground, 0.55))                # its frame
    im.rect(6, 34, 186, 228, ground)
    im.frame(31, 79, 162, 210, ink, 2)                           # the room
    im.disc(96, 144, 5, ink)                                     # the emitter
    for (x1, y1), (x2, y2) in (((90, 144), (34, 144)), ((102, 144), (159, 144)), ((96, 138), (96, 82))):
        n = max(abs(x2 - x1), abs(y2 - y1))
        for k in range(0, n, 4):                                 # its beams, dotted
            im.set(x1 + (x2 - x1) * k // n, y1 + (y2 - y1) * k // n, ink)
    text(im, "A", 10, 139, ink, 2)
    text(im, "C", 172, 139, ink, 2)
    text(im, "B", 83, 75, ink, 2)
    text(im, "OFF", 79, 160, ink, 2)
    text(im, "BEAM", 73, 40, ink, 2)
    if now:
        rnd = random.Random(2170)
        for _ in range(40):
            im.disc(rnd.randint(8, 184), rnd.randint(36, 226), rnd.uniform(2, 6), shade(ground, rnd.uniform(0.75, 0.9)))
        im.noise(10, 2171)
    return im


def _letter(look, part, shift, words):
    """Optics: a wall's letter on MAP11's plate, large, just over where the beam strikes it (laid from the
    ceiling at 216: its foot at row 158, z 58, over a burnt hole's head at 56)."""
    from gfx_institute import on_wall, plate
    im = on_wall(look, part, 64, shift)
    plate(im, words, 32, 137, look, 3)
    return im


def _rail(posts):
    """A middle texture 64 by 256, laid from the ceiling (216): a bar at rows 216 to 222 (z 0 to -6, 34 to
    40 over the bay's floor) and, with `posts`, a post at each end down to the floor."""
    im = Img(64, 256, (0, 0, 0, 0))
    steel, dark = (200, 170, 40), (120, 96, 20)
    im.rect(0, 216, 64, 222, steel)
    im.rect(0, 221, 64, 222, dark)
    for x in range(0, 64, 16):                                   # hazard stripes on the bar
        im.rect(x, 216, x + 6, 221, (40, 36, 30))
    if posts:
        for x in (0, 60):
            im.rect(x, 216, x + 4, 256, (150, 150, 150))
            im.rect(x + 3, 216, x + 4, 256, (90, 90, 90))
    return im


def _rail_rusted():
    """AJ21RL3: the goods lift's rail NOW: AJ21RAL's, rusted through, its paint gone, a gap in the bar."""
    im = _rail(True)
    rnd = random.Random(2186)
    for i, p in enumerate(im.px):
        if p[3]:
            f = rnd.uniform(0.6, 1.1) * (0.6 if i // 64 in (221, 255) else 1)
            im.px[i] = list(shade(RUST if rnd.random() < 0.7 else RUST_D, f)) + [255]
    im.rect(30, 214, 40, 224, (0, 0, 0, 0))
    return im


def _car_post(live, on):
    """AJ21CP2, CP2U, CP3: the face of the post on the goods lift's car, 64 by 56: a steel plate with the lever on it,
    up or down THEN; NOW rusted, the lever gone (the levers' own pictures: gfx.lever, _dead)."""
    rnd = random.Random(2187)
    wall = Img(64, 64, (150, 156, 160) if live else (96, 84, 74))
    wall.noise(4 if live else 12, 2188)
    full = lever(wall, on, 256) if live else _dead(wall)
    im = Img(64, 56)
    for y in range(56):
        for x in range(64):
            im.set(x, y, tuple(full.px[(y + 176) * 64 + x][:3]))
    im.frame(0, 0, 64, 56, (70, 74, 78) if live else RUST_D, 2)
    if not live:
        for _ in range(16):
            im.disc(rnd.randint(2, 61), rnd.randint(2, 53), rnd.uniform(1, 3), shade(RUST, rnd.uniform(0.6, 1.1)))
    return im


def lift_leaves(out):
    """The goods lift's two leaves (gfx_opendoor_machine.lift_leaf: the ones MAP25 and MAP28 show shut) as they stand open
    on MAP21's landing: AJ21GL and AJ21GR, the pull at the picture's left or right, AJ21GE their edges and backs; with
    a 3 the same NOW, forty years on: dust, rust from the ribs and rivets, the glass blind."""
    from gfx_longrun import ruin
    from gfx_opendoor_machine import lift_leaf
    edge = Img(64, 108, (108, 115, 124))
    edge.noise(3, 2623)
    for nm, im in (("AJ21GL", lift_leaf("L")), ("AJ21GR", lift_leaf("R")), ("AJ21GE", edge)):
        out[f"textures/{nm}.png"] = im.png()
        rnd = random.Random(nm)
        ruin(im, len(nm) + ord(nm[-1]))
        for _ in range(im.w * 2):                                 # rust: blooms along the ribs and up from the foot
            x = rnd.randrange(im.w)
            y = min(107, max(0, int(rnd.choice((12, 56, 96, 104)) + rnd.gauss(2, 5))))
            im.disc(x, y, rnd.uniform(0.6, 2.4), shade(RUST if rnd.random() < 0.6 else RUST_D, rnd.uniform(0.6, 1.1)))
        out[f"textures/{nm}3.png"] = im.png()


def causes(out):
    import gfx
    lift_leaves(out)
    import map_longrun
    from gfx import levers
    from gfx_institute import on_wall
    for (kind, look, part, shift, words), nm in map_longrun.PICTURES.items():
        if kind == "L":
            levers(out, nm, _plated(look, part, shift, words), 256)
        elif kind == "U":                                        # a lever the game keeps at its cause's setting:
            wall = _plated(look, part, shift, words)             # NAME up, NAMEU down (then.zs, Levers)
            out[f"textures/{nm}.png"] = lever(wall, False, 256).png()
            out[f"textures/{nm}U.png"] = lever(wall, True, 256).png()
            gfx.PICTURE_SWITCHES.extend((nm, nm + "U"))
        elif kind == "D":
            out[f"textures/{nm}.png"] = _dead(_plated(look, part, shift, words)).png()
        elif kind == "F":
            out[f"textures/{nm}.png"] = _flap(look, part, shift).png()
        elif kind == "P":
            out[f"textures/{nm}.png"] = _pipe(look, part, shift).png()
        elif kind == "B":
            out[f"textures/{nm}.png"] = _board(look, part, shift).png()
        elif kind == "S":
            out[f"textures/{nm}.png"] = _letter(look, part, shift, words).png()
    strips = Img(64, 40, (0, 0, 0, 0))                           # the flap THEN: strips of dark rubber
    for x in range(1, 64, 8):
        strips.rect(x, 0, x + 6, 40, (34, 36, 40, 220))
        strips.rect(x, 0, x + 1, 40, (70, 72, 78, 220))
    strips.rect(0, 0, 64, 3, (90, 90, 96))
    out["textures/AJ21FLP.png"] = strips.png()
    for look in (2, 3):                                          # the pipe in the pit, THEN and NOW
        out[f"textures/AJ21PF{look}.png"] = _pipe_faces(look).png()
        out[f"flats/AJ21PM{look}.png"] = _pipe_mouth(look).png()
    out["textures/AJ21RAL.png"] = _rail(True).png()
    out["textures/AJ21RAW.png"] = _rail(False).png()
    out["textures/AJ21RL3.png"] = _rail_rusted().png()           # the goods lift: its rail NOW, the lever on the car
    for nm, live, on in (("AJ21CP2", True, False), ("AJ21CP2U", True, True), ("AJ21CP3", False, False)):
        out[f"textures/{nm}.png"] = _car_post(live, on).png()
    gfx.PICTURE_SWITCHES.extend(("AJ21CP2", "AJ21CP2U"))
    rnd = random.Random(2180)
    bed = Img(64, 64, RUST_D)                                    # the belt NOW: its slats, rusted
    for y in range(0, 64, 8):
        bed.rect(0, y, 64, y + 6, RUST)
    bed.noise(14, 2181)
    for _ in range(30):
        bed.disc(rnd.randint(0, 63), rnd.randint(0, 63), rnd.uniform(1, 3), shade(RUST_D, rnd.uniform(0.7, 1.1)))
    out["flats/AJ21BT3.png"] = bed.png()
    top = Img(64, 64, (92, 80, 70))
    top.noise(16, 2182)
    out["flats/AJ21CT3.png"] = top.png()
    side = Img(64, 16, (86, 74, 64))
    side.rect(0, 0, 64, 2, (110, 96, 84))
    side.noise(14, 2183)
    out["textures/AJ21CS3.png"] = side.png()
    for k in range(4):                                           # the stream: a thin fall of water, four frames
        s = Img(8, 64, (0, 0, 0, 0))
        r = random.Random(2190 + k)
        for y in range(64):
            for x in range(1, 7):
                v = 0.5 + 0.5 * math.sin((y + 16 * k) * 0.45 + x * 1.7) * r.uniform(0.6, 1)
                s.set(x, y, (int(150 + 90 * v), int(180 + 70 * v), 255, int(110 + 100 * v) if 2 <= x <= 5 else 70))
        out[f"sprites/AJXS{'ABCD'[k]}0.png"] = s.png(grab=(4, 64))
    patch = Img(48, 48, (0, 0, 0, 0))                            # where it lands THEN: wet
    r = random.Random(2195)
    for _ in range(26):
        patch.disc(24 + r.randint(-12, 12), 24 + r.randint(-12, 12), r.uniform(4, 9), (30, 40, 48, 120))
    patch.disc(24, 24, 7, (24, 34, 44, 170))
    out["sprites/AJXPA0.png"] = patch.png(grab=(24, 24))
    import gfx_institute2
    wreck = gfx_institute2.emitter_lamp()                        # NOW: the emitter's wreck, rusted, its lens broken
    r = random.Random(2196)
    for i, p in enumerate(wreck.px):
        if p[3]:
            g = (p[0] + p[1] + p[2]) / 3 / 140
            wreck.px[i] = list(shade(RUST if r.random() < 0.55 else (88, 84, 78), g * r.uniform(0.7, 1.05))) + [255]
    wreck.disc(15, 18, 5, (22, 20, 18))
    for _ in range(6):
        wreck.set(15 + r.randint(-4, 4), 18 + r.randint(-4, 4), (120, 116, 110))
    wreck.rect(11, 2, 19, 6, (0, 0, 0, 0))                       # the handle gone
    out["sprites/AJXWA0.png"] = wreck.png(grab=(15, 58))


# === MAP21: the heap is a pile (tools/heap21.py; Vadim, 2026-12-16, image1) ==================================
#   AJ21HS0..HS4     a crate's side, as wide as the crate's edge (S 32, M 48, L 64 and 48, E 48), 128 high, laid from
#                    the crate's top down: the crate (its height), then shadow (dark boards)
#   AJ21HL0..HL3     a crate's lid (flats), drawn in the flat's top left corner as big as the crate (S 32 by 32, M
#                    48 by 48, L 64 by 48, E 48 by 48), laid from the crate's corner (then.zs, Flat: user_raisedlay)
#   AJ21HB1, HB2     the lids of an M and an L broken open: boards gone, the straw packed in it, a board fallen in
#   AJ21HLG, HSG     a narrow gap between crates: dark boards in shadow (a flat and a side, laid as they come)
# Plywood and pine as the goods crates on the belt (gfx_dispatch.crate) and the steps' (AJDSTOR), forty years of
# dust on every top: lids grey with it, the sides' upper edges too, cobweb in a corner or two.
WOOD, WOOD_D, DUST, STRAW, IRON = (172, 128, 78), (96, 66, 38), (150, 144, 132), (204, 176, 98), (66, 60, 56)


def _dusty(c, f):
    return tuple(int(a + (b - a) * f) for a, b in zip(c, DUST))


def _crate_face(w, h, seed, boards=True):
    """A crate's side w by h: boards across (or plywood), battens round its edge and up its middle, an iron corner at
    each corner; dust on its top edge and running down."""
    rnd = random.Random(seed)
    im = Img(w, h, WOOD)
    bh = 8 if h <= 32 else 10
    for y in range(h):
        board = y // bh
        tone = 1 + 0.07 * ((board * 37 + seed) % 3 - 1)
        for x in range(w):
            g = tone * (1 + 0.05 * math.sin(x * 0.9 + board * 2.1 + seed) + rnd.uniform(-0.05, 0.05))
            im.set(x, y, shade(WOOD, g))
        if boards and y % bh == bh - 1:
            im.rect(0, y, w, y + 1, shade(WOOD, 0.55))
    bat = shade(WOOD, 0.62)
    for x1, x2 in ((0, 3), (w - 3, w)) + (((w // 2 - 2, w // 2 + 1),) if w >= 48 else ()):
        im.rect(x1, 0, x2, h, bat)
        im.rect(x1, 0, x1 + 1, h, shade(WOOD, 0.8))
    im.rect(0, 0, w, 3, bat)
    im.rect(0, h - 3, w, h, bat)
    im.rect(0, h - 1, w, h, shade(WOOD, 0.4))
    for x in (0, w - 5):
        for y in (0, h - 5):
            im.rect(x, y, x + 5, y + 5, IRON)
            im.set(x + 2, y + 2, (120, 112, 100))
    for x in range(w):                                          # dust on its top edge, and running down a little
        for y in range(0, 2 + rnd.randint(0, 2)):
            p = im.px[y * w + x]
            im.set(x, y, _dusty(p[:3], 0.55 - 0.12 * y))
    for _ in range(w // 8):
        x, y0 = rnd.randrange(w), rnd.randrange(3, max(4, h // 2))
        for y in range(y0, min(h, y0 + rnd.randint(3, 9))):
            p = im.px[y * w + x]
            im.set(x, y, _dusty(p[:3], 0.25))
    return im


def _crate_side(w, h, seed):
    """AJ21HS*: the crate (w by h) from its top, then shadow under it to 128 (the dark boards of _between: what is
    seen of the pile under a crate, between others; a crate on the bay's floor shows its height and no more:
    tools/heap21.py, looks)."""
    im = _between(seed + 11, 128, w)
    top = _crate_face(w, h, seed)
    for y in range(h):
        for x in range(w):
            im.set(x, y, top.px[y * w + x][:3])
    im.rect(0, h, w, h + 2, (14, 10, 7))                        # the shadow right under it
    return im


def _crate_lid(w, d, seed, broken=False):
    """AJ21HL* / HB*: the lid w by d in the flat's top left corner: boards along w, battens round it, iron corners,
    grey with dust; broken: two boards gone, straw in the crate, a board fallen in across."""
    rnd = random.Random(seed)
    im = Img(64, 64, (40, 32, 24))
    bw = 8 if d <= 32 else 12
    for y in range(d):
        board = y // bw
        for x in range(w):
            g = 1 + 0.06 * ((board * 29 + seed) % 3 - 1) + 0.05 * math.sin(x * 0.7 + board) + rnd.uniform(-0.05, 0.05)
            im.set(x, y, _dusty(shade(WOOD, g), 0.52 + rnd.uniform(-0.06, 0.06)))
        if y % bw == bw - 1:
            im.rect(0, y, w, y + 1, _dusty(shade(WOOD, 0.5), 0.35))
    bat = _dusty(shade(WOOD, 0.66), 0.45)
    im.rect(0, 0, w, 3, bat)
    im.rect(0, d - 3, w, d, bat)
    im.rect(0, 0, 3, d, bat)
    im.rect(w - 3, 0, w, d, bat)
    for x in (0, w - 5):
        for y in (0, d - 5):
            im.rect(x, y, x + 5, y + 5, _dusty(IRON, 0.3))
            im.set(x + 2, y + 2, (120, 112, 100))
    if broken:
        y1, y2 = bw, min(d - 3, 3 * bw)                          # the second and third boards gone
        for y in range(y1, y2):
            for x in range(3, w - 3):
                im.set(x, y, (52, 40, 26) if rnd.random() < 0.6 else (36, 28, 20))
        for _ in range(w * 3):                                  # the straw packed in it
            x, y = rnd.uniform(3, w - 4), rnd.uniform(y1, y2 - 1)
            a, n = rnd.uniform(0, math.pi), rnd.randint(3, 7)
            c = shade(STRAW, rnd.uniform(0.55, 1.05))
            for t in range(n):
                px, py = round(x + t * math.cos(a)), round(y + t * math.sin(a))
                if 3 <= px < w - 3 and y1 <= py < y2:
                    im.set(px, py, c)
        for x in range(3, w - 3):                               # the boards' broken ends, splintered
            for y0, sgn in ((y1, 1), (y2 - 1, -1)):
                for t in range(rnd.randint(0, 3)):
                    im.set(x, y0 + sgn * t, _dusty(shade(WOOD, 0.9), 0.4))
        bx = w // 3                                             # a board fallen in across the hole, at a slant
        for t in range(y2 - y1 + 6):
            for k in range(6):
                im.set(bx + t // 2 + k, y1 - 3 + t, shade(WOOD, 0.85 if k else 0.55))
    if seed % 3 == 0:                                           # a cobweb in a corner
        for r in range(4, 12, 3):
            for t in range(0, 90, 6):
                a = math.radians(t)
                im.set(3 + round(r * math.cos(a)), 3 + round(r * math.sin(a)), (190, 188, 182))
        for t in range(0, 91, 30):
            for r in range(12):
                a = math.radians(t)
                im.set(3 + round(r * math.cos(a)), 3 + round(r * math.sin(a)), (176, 174, 168))
    return im


def _between(seed, h, w=64):
    """AJ21HLG (h 64, a flat) and AJ21HSG (h 128): a narrow gap between crates, in shadow: dark boards and no more
    (Vadim's session, 2026-12-16: a picture of a heap of crates on a flat face reads as camouflage, not as crates)."""
    rnd = random.Random(seed)
    im = Img(w, h, (26, 20, 14))
    x = 0
    while x < w:                                                # boards across, each its own dark tone
        bw = rnd.choice((8, 10, 12))
        tone = rnd.uniform(0.17, 0.24)
        for xx in range(x, min(w, x + bw)):
            for y in range(h):
                im.set(xx, y, shade(WOOD, tone * (1 + 0.08 * math.sin(y * 0.5 + xx) + rnd.uniform(-0.05, 0.05))))
        im.rect(x, 0, x + 1, h, (10, 8, 6))                     # the joint
        x += bw
    return im


def heap(out):
    from heap21 import KINDS
    S, M, L, E = (KINDS[k]["size"] + (KINDS[k]["h"],) for k in "SMLE")
    out["textures/AJ21HS0.png"] = _crate_side(S[0], S[2], 2301).png()
    out["textures/AJ21HS1.png"] = _crate_side(M[0], M[2], 2302).png()
    out["textures/AJ21HS2.png"] = _crate_side(L[0], L[2], 2303).png()
    out["textures/AJ21HS3.png"] = _crate_side(L[1], L[2], 2304).png()
    out["textures/AJ21HS4.png"] = _crate_side(E[0], E[2], 2305).png()
    for n, (w, d, _) in enumerate((S, M, L, E)):
        out[f"flats/AJ21HL{n}.png"] = _crate_lid(w, d, 2310 + n).png()
    out["flats/AJ21HB1.png"] = _crate_lid(M[0], M[1], 2321, broken=True).png()
    out["flats/AJ21HB2.png"] = _crate_lid(L[0], L[1], 2322, broken=True).png()
    out["flats/AJ21HLG.png"] = _between(2330, 64).png()
    out["textures/AJ21HSG.png"] = _between(2331, 128).png()
