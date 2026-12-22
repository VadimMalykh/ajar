"""MAP30's theatre (MAP03) and hotel (MAP02) AFTER, eighty years on (tools/ruin30.py lays them; PLAN.md, "MAP30: the
theatre and the hotel AFTER", "Stage 2 as built"). Each picture is made from the place's own (tools/gfx.py's MAP03 and
MAP02 looks) by the old hall's way (gfx_oldhall: weather, plaster fallen to brick in patches, cracks); where a place
breaks off into Doom's, a composite (TEXTURES) of the IWAD's wall and the aged wall broken off over it.

The theatre (AJ30T*)
  AJ30TA, TB, TD    the house's walls (AJ3H1A 512 high, H1B 320, H1D 160) 512 wide: the damask dulled and dusty, damp
                    from the roof, soot, the plaster fallen to the brick in ragged patches, cracks, the panels chipped.
  AJ30TFA, TFB, TFC the tiers' fronts (AJ3T1A, T1B, T1C) the same.
  AJ30TZB, TZD       TEXTURES, 128 wide: the house's walls at the break (x 384..512): MARBLE1, the aged wall
                    broken off over it along a ragged line, brick in a band behind the line, the bricks there or gone
                    whole (patches AJ30TZBO, AJ30TZDO). The tiers' fronts stand whole across the break.
  AJ30TXW, TXD, TXS, TXG, TXU, TXL   backstage: the corridor, the dressing rooms, the star's, the green room, under
                    the stage, the flies (512; the two low ones 256).
  AJ30TXM, TXN      the dressing tables' mirrors (AJ3XM, XN), 256: four mirrors, every bulb dead, the glass dull, one
                    cracked, one broken out to its backing board.
  AJ30TK            the curtain (AJ3K1) 512 by 384: faded, slit, its lower part torn to rags with the dark behind them.
  AJ30TS            the seats' velvet (AJ3S1) worn, torn to the stuffing, 128.     AJ30TW  the stage's front (AJWOOD).
  AJ30TRL           the tiers' railing (AJRAIL) 256 by 32: the gilt gone dark, balusters gone, a length broken out.
  AJ30TM, TC, TR, TL, TBD, TXF   flats: the carpet worn, the ceiling stained with laths showing, the runner, its lamps
                    dead, the stage's boards warped and split with a few gone dark, the backstage floor.
  AJ30TU, AJ30TV    the rubble (a flat; its face 128 by 64): brick, plaster, damask, gilt, slate, timber.
  AJ30TKW, TKR, TKT, TKS   fallen blocks: of the house's wall (its side, damask over the panel), of the roof (slates,
                    boarding, joists, the ceiling's plaster and its gilt moulding under them), their tops.
  AJ30TE            the roof's edge round the hole, seen from under it, 128 by 64: slates, boarding, the joists'
                    broken ends, the laths, the ceiling's plaster lip.
  AJ30TMG, AJ30TMF  TEXTURES: the tunnels' mouths: the green room's wall broken ragged round the mouth over Doom's stone;
                    the foyer's (Doom's GSTONE1) broken ragged round it.
The hotel (AJ30Q*)
  AJ30QL, QM, QH, QW, QT   the lobby's, the balcony's, the hall's, the rooms' walls and the baths' tiles (AJ2L1, M1, H1,
                    W1, T1) aged as the theatre's.
  AJ30QY            the key rack (AJ2Y1) on the aged wall, most keys gone.    AJ30QZ  the clock (AJ2Z1) stopped at 11.45.
  AJ30QP1, QP5      the two pictures (AJ2P11, P15) dulled, askew, their glass cracked.
  AJ30QZN, QZS, QYN, QYS   TEXTURES: the hall's and rooms 103/104's walls at the break: PANEL7 / PANEL9, the aged wall
                    broken off over it.
  AJ30QD1..QD6      TEXTURES: the hall's wall beside each room's doorway with a small brass plate, 101..106 (on the
                    aged wall east of the break, on Doom's PANEL7 west of it).
  AJ30QMF, AJ30QMK  TEXTURES: the mouths at the front doors (the lobby's wall broken round it over Doom's stone) and in
                    the kitchen's wall (Doom's WOODMET1 broken round it).     AJ30QMD  what is left of the front doors'
                    frame, and the boards once nailed over it, 128 by 128 (a middle texture).
  AJ30QF, QR, QC, QB, QQ, QS, QN, QK   flats: the chequered floor dulled, tiles cracked and gone; the runner worn to its
                    threads; the rooms' carpet; the baths' tiles; the quilts; the seats; the tablecloths; the steel.
Every patch of the place's own picture is drawn here; the IWAD's (MARBLE1, GSTONE1, PANEL7, PANEL9, WOODMET1, STONE2) is
named in TEXTURES only."""
import math
import random

from gfx import Img, unpng, shade, digit, BRASS
import gfx_oldhall as O
import gfx_after30 as A
import ruin30 as R

DUST = O.DUST
BRICK = O.BRICK
PLASTER = O.PLASTER
SOOT = (30, 28, 26)
DARK = (16, 14, 13)                     # what is behind the curtain, in a hole
SLATE = (70, 76, 86)
TIMBER = (92, 70, 48)
GILT = (150, 120, 60)
DAMASK = (110, 34, 36)


def src(out, name):
    for d in ("textures", "flats", "patches"):
        if f"{d}/{name}.png" in out:
            return unpng(out[f"{d}/{name}.png"])
    raise KeyError(name)


def tile(base, w, h=None):
    h = h or base.h
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(base.px[(y % base.h) * base.w + x % base.w])
    return im


def crop(im, x0, w):
    return O.crop(im, x0 % im.w, w)


def transparent(w, h):
    im = Img(w, h)
    im.px = [[0, 0, 0, 0] for _ in range(w * h)]
    return im


# --- aged walls -----------------------------------------------------------------------------------------------------
def aged(base, seed, w=512, n=None, dado=None, damp=None, soot=0.35, size=1.0, clear=()):
    """base (64 wide) across w, eighty years on: weathered (dull, dust, damp from the top with its tide line, soot), the
    plaster fallen to the brick in n ragged patches (by the picture's size), long cracks."""
    h = base.h
    im = O.tile_x(base, w) if w != 512 else O.tile_x(base, 512)
    damp = damp or (min(40, h // 4), min(90, h // 2))
    O.weather(im, seed, w, dado=dado, damp=damp, soot=soot)
    rnd = random.Random(seed)
    n = n if n is not None else max(2, round(w * h / 24000))
    ps = []
    for k in range(n):
        ry = min(h * 0.3, rnd.uniform(0.05, 0.14) * h * size + 5)
        rx = ry * rnd.uniform(0.7, 1.5)
        cy = rnd.uniform(min(ry + 2, h / 2), max(h - ry - 2, h / 2))
        cx = rnd.uniform(0, w)
        if any(abs(O.wrapd(cx, (a + b) / 2, w)) < (b - a) / 2 + rx * 1.3 + 4 for a, b in clear):
            continue                                          # where a thing hangs on this wall (MAP02's lobby)
        ps.append(O.Patch(cx, cy, rx, ry, seed + 100 + k, w))
    O.fall(im, ps, seed + 7, w)

    def avoid(x, y):
        return any(p.sd(x, y) < 6 for p in ps)
    for k in range(max(2, w // 160)):                        # a few long cracks, not a net of them
        O.crack(im, rnd.randrange(w), rnd.randrange(0, max(1, h // 3)), min(110, rnd.randrange(h // 5, h // 2 + 2)),
                seed + 300 + k, w, avoid=avoid)
    return im


# --- the break: the aged wall broken off over Doom's -------------------------------------------------------------------
def break_over(wide, x0, w, seed, aged_left, course=6, length=16):
    """The overlay of a break piece w wide: the aged picture `wide` from its column x0 on the aged side, its plaster
    (paper, paint) broken off along a ragged line that wanders across the piece, the brick behind it in a band whose
    end goes by whole bricks (each brick there or gone), nothing beyond (the composite's Doom's wall)."""
    h = wide.h
    im = transparent(w, h)

    def edge(y):                                    # the plaster's edge, counted from the aged side
        t = y / h
        return w * (0.5 - 0.16 * math.sin(2.3 * t + seed % 7)) + w * 0.2 * (O.fbm(0, y, seed, 0, 12, 3) - 0.5) * 2 \
            + w * 0.06 * (O.fbm(0, y, seed + 9, 0, 3, 2) - 0.5) * 2

    for y in range(h):
        e = edge(y)
        row = y // course
        off = (length // 2) * (row % 2)
        ec = edge(row * course + course // 2)
        for i in range(w):
            x = i if aged_left else w - 1 - i
            if i < e:
                c = O.get(wide, (x0 + x) % wide.w, y)
                if i > e - 1.5:
                    c = shade(c, 0.78)                  # the plaster's broken face, a little in shadow
                O.put(im, x, y, c)
                continue
            col = (i + off) // length
            mid = col * length - off + length / 2
            reach = ec + 6 + 26 * O.h32(col, row, seed, 41) ** 1.4
            if mid < reach:                            # a whole brick of the backing still there
                c = O.brick_at(i, y, seed + 5, course, length)
                if i < e + 3:
                    c = shade(c, 0.55)                  # in the shadow of the plaster's edge
                O.put(im, x, y, c)
    return im


def iwad_tiles(name, tw, th, w, h, shift=0):
    """Patches of the IWAD's `name` (tw by th) over a w by h composite, its column 0 at `shift` of it."""
    s = shift % tw
    return [(name, x, y) for y in range(0, h, th) for x in range(-s if s else 0, w, tw)]


# --- the mouths: a wall broken ragged round a tunnel's mouth ----------------------------------------------------------
def mouth_patches(w, h, c1, c2, r1, seed):
    """Patches (gfx_oldhall.Patch) whose union is the break round an opening of columns c1..c2, rows r1..h."""
    rnd = random.Random(seed)
    cx = (c1 + c2) / 2
    out = [O.Patch(cx, (r1 + h) / 2 + 4, (c2 - c1) / 2 + 16, (h - r1) / 2 + 20, seed, 4096)]
    for k in range(3):
        out.append(O.Patch(rnd.uniform(c1 - 4, c2 + 4), r1 + rnd.uniform(-6, 10), rnd.uniform(12, 22),
                           rnd.uniform(8, 16), seed + 10 + k, 4096))
    for side in (c1, c2):
        out.append(O.Patch(side + rnd.uniform(-6, 6), rnd.uniform(r1 + 20, h - 10), rnd.uniform(10, 18),
                           rnd.uniform(14, 26), seed + 20 + side, 4096))
    return out


def mouth_own(wall, w, c1, c2, r1, seed):
    """The overlay for an own wall: the aged wall `wall` (w wide) with the hole through it (alpha 0: Doom's stone)."""
    im = Img(w, wall.h)
    im.px = [list(p) for p in wall.px]
    A.hole(im, mouth_patches(w, wall.h, c1, c2, r1, seed), seed, brick=True)
    return im


def mouth_doom(w, h, c1, c2, r1, seed):
    """The overlay for one of Doom's walls: only the break's edge and the wall's thickness in shadow inside it, drawn
    over the IWAD's wall (outside the break: nothing)."""
    mark = (5, 250, 5)
    im = Img(w, h, mark)
    A.hole(im, mouth_patches(w, h, c1, c2, r1, seed), seed, brick=False)
    for y in range(h):
        for x in range(w):
            p = im.px[y * w + x]
            if p[3] == 0:
                # inside the break: the wall's thickness in shade, the stone behind it in the dark
                im.px[y * w + x] = list(shade(A.HOLE_DEPTH, 0.6 + 0.35 * O.h32(x // 3, y // 3, seed, 51))) + [255]
            elif p[1] > 150 and p[0] < 20:
                im.px[y * w + x] = [0, 0, 0, 0]
            elif p[1] > 100 and p[0] < 20:
                # a block kept at the break, darkened by hole(): its broken face
                im.px[y * w + x] = list(shade(A.HOLE_DEPTH, 1.25 + 0.3 * O.h32(x, y, seed, 52))) + [255]
    return im


def door_remnant(seed):
    """AJ30QMD: what is left of the front doors' frame (128 by 128, a middle texture: alpha 0 between): the two jambs
    broken off at different heights, a stub of the head, and the boards once nailed across the doors: one still
    nailed high on the left jamb and hanging down across the corner, two short ends on the right jamb."""
    im = transparent(128, 128)
    rnd = random.Random(seed)
    wood = (84, 58, 38)

    def plank(x, y, c):
        if 0 <= x < 128 and 0 <= y < 128:
            O.put(im, x, y, c)
    for jx, top in ((0, 26), (120, 58)):                        # the jambs: 8 wide, broken off at `top`
        for y in range(128):
            for x in range(jx, jx + 8):
                broken = y < top + int(6 * O.fbm(x, 0, seed + jx, 0, 4, 2))
                if broken:
                    continue
                c = shade(wood, 0.75 + 0.3 * O.fbm(x, y, seed + 3, 0, 9, 2))
                if x in (jx, jx + 7):
                    c = shade(c, 0.7)
                plank(x, y, c)
    for x in range(0, 30):                                      # the head's stub over the left jamb, splintered
        for y in range(0, 7 + (3 if x < 10 else 0) - x // 6):
            plank(x, y, shade(wood, 0.8 + 0.2 * O.h32(x, y, seed)))
    # the boards: (x0, y0, angle, length, width)
    for x0, y0, ang, n, wd in ((4, 34, 0.62, 70, 12), (122, 70, 2.9, 22, 11), (124, 96, 3.3, 16, 11)):
        ca, sa = math.cos(ang), math.sin(ang)
        for t2 in range(2 * n):                                 # in half steps: no pixel of it left out
            for k2 in range(2 * wd):
                t, k = t2 // 2, k2 // 2
                x = int(round(x0 + t2 / 2 * ca - (k2 / 2 - wd / 2) * sa))
                y = int(round(y0 + t2 / 2 * sa + (k2 / 2 - wd / 2) * ca))
                if t > n - 6 and O.h32(t, k, seed, 9) < (t - (n - 6)) / 6:
                    continue                                    # its splintered end
                c = shade((126, 98, 66), 0.75 + 0.25 * O.fbm(t, k, seed + 7, 0, 14, 2))
                if k in (0, wd - 1):
                    c = shade(c, 0.66)
                plank(x, y, c)
        for k in (3, wd - 4):                                   # its nails, rusted
            plank(int(round(x0 + 3 * ca - (k - wd / 2) * sa)), int(round(y0 + 3 * sa + (k - wd / 2) * ca)), (70, 40, 26))
    return im


# --- the furniture of the walls ----------------------------------------------------------------------------------------
def best_phase(pic, base):
    """The column of base (64 wide) that pic's column 0 was drawn over (the most pixels alike)."""
    best, at = -1, 0
    for ph in range(base.w):
        n = sum(1 for y in range(0, pic.h, 3) for x in range(0, pic.w, 3)
                if O.get(pic, x, y) == O.get(base, (x + ph) % base.w, y))
        if n > best:
            best, at = n, ph
    return at


def on_aged(pic, base, aged_wall, u0, seed, edit=None):
    """MAP02's picture `pic` drawn on its wall `base` made into the same on the aged wall: where pic is its wall, the
    aged wall's columns from u0 (as the hook lays it there); the rest (the thing on the wall) dulled and dusty, then
    `edit`(im, mask) for what happened to it."""
    ph = best_phase(pic, base)
    im = crop(aged_wall, u0, pic.w)
    mask = [[O.get(pic, x, y) != O.get(base, (x + ph) % base.w, y) for x in range(pic.w)] for y in range(pic.h)]
    for row in mask:                                    # the thing is whole: each row filled from its first to its last
        xs = [x for x, v in enumerate(row) if v]
        if len(xs) > 2:
            for x in range(xs[0], xs[-1] + 1):
                row[x] = True
    for y in range(pic.h):
        for x in range(pic.w):
            if mask[y][x]:
                c = O.get(pic, x, y)
                g = sum(c) / 3
                c = O.mix(O.mix(c, (g, g, g), 0.25), DUST, 0.16)
                O.put(im, x, y, shade(c, 0.78 + 0.16 * O.fbm(x, y, seed, 0, 12, 2)))
    if edit:
        edit(im, mask)
    return im


def rack_edit(seed):
    def edit(im, mask):
        """Most keys gone from their hooks: a key is a light thing on the rack's dark board; seven in ten go, a hook
        left in their place."""
        board = [(x, y) for y in range(im.h) for x in range(im.w) if mask[y][x]]
        dark = [p for p in board if sum(O.get(im, *p)) < 150]
        if not dark:
            return
        bx1, bx2 = min(p[0] for p in dark), max(p[0] for p in dark)
        by1, by2 = min(p[1] for p in dark), max(p[1] for p in dark)
        bg = shade((40, 30, 22), 0.9)
        for y in range(by1, by2 + 1):
            for x in range(bx1, bx2 + 1):
                c = O.get(im, x, y)
                cell = (x // 16, y // 20)
                if sum(c) > 330 and mask[y][x] and O.h32(cell[0], cell[1], seed) < 0.72:
                    O.put(im, x, y, shade(bg, 0.85 + 0.2 * O.h32(x, y, seed)))
    return edit


def clock_edit(seed):
    def edit(im, mask):
        """Stopped at 11.45: the face yellowed, the hands at a quarter to twelve, the glass cracked."""
        face = [(x, y) for y in range(im.h) for x in range(im.w) if mask[y][x] and sum(O.get(im, x, y)) > 420]
        if not face:
            return
        cx = (min(p[0] for p in face) + max(p[0] for p in face)) / 2
        cy = (min(p[1] for p in face) + max(p[1] for p in face)) / 2
        r = (max(p[0] for p in face) - min(p[0] for p in face)) / 2
        paper = (198, 184, 150)
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, y - cy)
                if d < r * 0.8:
                    O.put(im, x, y, shade(paper, 0.82 + 0.12 * O.fbm(x, y, seed, 0, 6, 2)))
                    a = math.atan2(x - cx, cy - y) * 6 / math.pi
                    if abs(a - round(a)) < 0.12 and d > r * 0.62:
                        O.put(im, x, y, (60, 52, 40))                       # the hour marks
        for frac, length, wd in ((11.75 / 12, 0.45, 1.6), (45 / 60, 0.7, 1.0)):
            ang = frac * 2 * math.pi
            for t in range(int(r * length * 4)):
                s = t / 4
                x, y = cx + s * math.sin(ang), cy - s * math.cos(ang)
                for k in range(-1, 2):
                    if abs(k) <= wd - 0.6 or k == 0:
                        O.put(im, int(round(x + k * math.cos(ang))), int(round(y + k * math.sin(ang))), (28, 24, 20))
        rnd = random.Random(seed)
        ox, oy = cx + r * 0.3, cy - r * 0.25
        for k in range(5):                                                  # the glass's cracks from one knock
            a = rnd.uniform(0, 2 * math.pi)
            for t in range(2, int(r)):
                x, y = int(round(ox + t * math.cos(a))), int(round(oy + t * math.sin(a)))
                if math.hypot(x - cx, y - cy) < r * 0.9:
                    O.put(im, x, y, O.mix(O.get(im, x, y), (230, 232, 236), 0.6))
    return edit


def picture_edit(seed, askew):
    def edit(im, mask):
        """The picture hangs askew (turned about its hook), its glass cracked, the gilt gone dark."""
        pts = [(x, y) for y in range(im.h) for x in range(im.w) if mask[y][x]]
        if not pts:
            return
        x1, x2 = min(p[0] for p in pts), max(p[0] for p in pts)
        y1, y2 = min(p[1] for p in pts), max(p[1] for p in pts)
        old = {(x, y): O.get(im, x, y) for x, y in pts}
        hx, hy = (x1 + x2) / 2, y1 - 6
        ca, sa = math.cos(askew), math.sin(askew)
        wall = {}
        for y in range(y1 - 4, y2 + 6):
            for x in range(x1 - 6, x2 + 7):
                if 0 <= x < im.w and 0 <= y < im.h and (x, y) not in old:
                    wall[(x, y)] = O.get(im, x, y)
        for (x, y) in pts:                                   # the wall behind first: the nearest wall pixel's row
            src_ = next((wall[(xx, y)] for xx in (x1 - 2, x2 + 2, x1 - 4, x2 + 4) if (xx, y) in wall), None)
            if src_:
                O.put(im, x, y, src_)
        for y in range(y1 - 4, y2 + 6):
            for x in range(x1 - 6, x2 + 7):
                sx = hx + (x - hx) * ca + (y - hy) * sa
                sy = hy + (y - hy) * ca - (x - hx) * sa
                p = (int(round(sx)), int(round(sy)))
                if p in old and 0 <= x < im.w and 0 <= y < im.h:
                    c = old[p]
                    if c[0] > 130 and c[1] > 100 and c[2] < 90:
                        c = O.mix(c, (88, 70, 40), 0.5)        # the gilt gone dark
                    O.put(im, x, y, c)
        for x in range(x1, x2 + 1):                           # its shadow on the wall under its lower edge
            y = int(round(y2 + 1 + (x - hx) * math.tan(askew)))
            if 0 <= y < im.h and (x, y) in wall:
                O.put(im, x, y, shade(O.get(im, x, y), 0.6))
        rnd = random.Random(seed)
        gx, gy = (x1 + x2) / 2 + rnd.uniform(-4, 4), (y1 + y2) / 2 + rnd.uniform(-8, 0)
        for k in range(6):
            a = rnd.uniform(0, 2 * math.pi)
            for t in range(3, 30):
                x, y = int(round(gx + t * math.cos(a))), int(round(gy + t * math.sin(a)))
                if x1 + 6 <= x <= x2 - 6 and y1 + 6 <= y <= y2 - 6:
                    O.put(im, x, y, O.mix(O.get(im, x, y), (210, 214, 220), 0.5))
    return edit


def mirrors(base, seed):
    """AJ30TXM / TXN: four of the dressing table's mirrors (64 each): every bulb dead, the glass dull; one cracked, one
    broken out to its backing board, one with bulbs gone from their sockets."""
    out = Img(256, base.h)
    for k in range(4):
        for y in range(base.h):
            for x in range(64):
                c = O.get(base, x, y)
                g = sum(c) / 3
                bulb = c[0] > 200 and c[1] > 180 and c[2] < 200 and g > 190
                glass = c[2] > c[0] + 20 and c[2] > 120
                if bulb:
                    c = (78, 74, 64) if not (k == 3 and O.h32(x // 6, y // 6, seed) < 0.5) else (20, 18, 16)
                elif glass:
                    c = O.mix(c, (120, 124, 120), 0.45)
                    c = shade(c, 0.72 + 0.12 * O.fbm(x + 64 * k, y, seed, 256, 10, 2))
                    if k == 2:
                        c = shade((52, 40, 30), 0.8 + 0.3 * O.fbm(x, y, seed + 2, 0, 5, 2))   # its backing board
                        if O.h32(x // 3, y // 3, seed, 3) < 0.12:
                            c = (150, 156, 160)                                           # a shard left in it
                else:
                    c = O.mix(O.mix(c, (g, g, g), 0.25), DUST, 0.18)
                    c = shade(c, 0.8 + 0.15 * O.fbm(x + 64 * k, y, seed + 1, 256, 14, 2))
                O.put(out, x + 64 * k, y, c)
    rnd = random.Random(seed)
    ox, oy = 64 + 30, base.h // 2
    for n in range(7):                                       # the cracked one
        a = rnd.uniform(0, 2 * math.pi)
        for t in range(2, 30):
            x, y = int(round(ox + t * math.cos(a))), int(round(oy + t * math.sin(a)))
            if 64 <= x < 128 and 0 <= y < base.h:
                c = O.get(base, x - 64, y)
                if c[2] > c[0] + 20 and c[2] > 120:
                    O.put(out, x, y, (190, 196, 200))
    return out


def curtain(base, seed):
    """AJ30TK: the curtain (AJ3K1) eighty years on, 512 wide: faded to a dull brown red, dust in its folds, slit, its
    lower part torn to rags hanging from it, the dark behind them; the fringe gone but for scraps."""
    W, h = 512, base.h
    im = O.tile_x(base, W)
    rnd = random.Random(seed)
    rag_top = [int(h * 0.58 + h * 0.16 * O.fbm(x, 0, seed, W, 70, 3)) for x in range(W)]
    rags = []                                                 # (x1, x2, end row)
    x = 0
    while x < W:
        wd = rnd.randrange(5, 15)
        rags.append((x, x + wd, h - rnd.choice((0, 0, rnd.randrange(10, 60), rnd.randrange(40, 120)))))
        x += wd + rnd.choice((0, 0, 1, rnd.randrange(2, 6)))
    slits = [(rnd.randrange(W), rnd.randrange(50, int(h * 0.45)), rnd.randrange(30, 110), rnd.uniform(2, 5))
             for _ in range(5)]
    for x in range(W):
        rag = next(((a, b, e) for a, b, e in rags if a <= x < b), None)
        for y in range(h):
            c = O.get(im, x, y)
            c = O.mix(c, (96, 52, 44), 0.42)                   # faded
            c = O.mix(c, DUST, 0.12 + 0.18 * O.fbm(x, y, seed + 1, W, 30, 3))
            if y < 30:
                c = shade(c, 0.8)                              # soot under the pelmet
            c = shade(c, 0.82 + 0.22 * O.fbm(x, y, seed + 2, W, 12, 2))
            gone = False
            if y > rag_top[x]:
                if rag is None or y > rag[2] - int(6 * O.h32(x, seed)):
                    gone = True
                elif x in (rag[0], rag[1] - 1):
                    c = shade(c, 0.55)                         # the rag's frayed side
            for sx, sy, n, sw in slits:                         # a tear: wider in its middle, its edges frayed
                if sy <= y < sy + n:
                    d = abs(O.wrapd(x, sx + int(3 * math.sin(y / 13)), W))
                    half = sw * math.sin(math.pi * (y - sy) / n) + 0.5
                    if d < half:
                        gone = True
                    elif d < half + 1.5:
                        c = shade(c, 0.62)
            if gone:
                c = shade(DARK, 0.8 + 0.4 * O.h32(x // 2, y // 2, seed, 3))
            O.put(im, x, y, c)
    return im


def railing(base, seed):
    """AJ30TRL: the railing (AJRAIL, alpha between the balusters) 256 wide: the gilt dark, dusty; balusters gone here
    and there; a length broken out of it (its rail's ends snapped)."""
    W, h = 256, base.h
    im = O.tile_x(base, W)
    rnd = random.Random(seed)
    gap = (rnd.randrange(60, 120), rnd.randrange(150, 200))
    for x in range(W):
        col_gone = O.h32(x // 8, seed) < 0.22
        for y in range(h):
            p = im.px[y * W + x]
            if p[3] == 0:
                continue
            c = O.mix(tuple(p[:3]), (96, 78, 48), 0.5)
            c = shade(O.mix(c, DUST, 0.2), 0.75 + 0.2 * O.fbm(x, y, seed, W, 8, 2))
            if gap[0] + int(4 * O.h32(y, seed)) <= x < gap[1] - int(4 * O.h32(y, seed, 2)) or (col_gone and y > 6):
                im.px[y * W + x] = [0, 0, 0, 0]
                continue
            O.put(im, x, y, c)
    return im


# --- flats ------------------------------------------------------------------------------------------------------------
def aged_flat(base, seed, N=128, dull=0.25, stain=0.4, dark=0.85):
    im = tile(base, N, N)
    for y in range(N):
        for x in range(N):
            c = O.get(im, x, y)
            g = sum(c) / 3
            c = O.mix(O.mix(c, (g, g, g), dull), DUST, 0.14)
            m = O.fbm(x, y, seed, N, 40, 3, N)
            c = O.mix(c, (74, 64, 50), stain * max(0, m - 0.45))
            c = shade(c, dark * (0.86 + 0.22 * O.fbm(x, y, seed + 1, N, 10, 2, N)))
            O.put(im, x, y, c)
    return im


def worn(im, seed, threads=None, holes=3, under=(60, 46, 34)):
    """A carpet worn: paler where it was walked, threadbare (the weave's grid) in patches, holed to what is under it."""
    N = im.w
    rnd = random.Random(seed)
    hs = [(rnd.randrange(N), rnd.randrange(im.h), rnd.uniform(3, 8)) for _ in range(holes)]
    for y in range(im.h):
        for x in range(N):
            c = O.get(im, x, y)
            w = O.fbm(x, y, seed + 5, N, 30, 3, im.h)
            if w > 0.55:
                c = O.mix(c, (150, 130, 110), (w - 0.55) * 1.2)
                if threads and w > 0.62 and (x % 3 == 0 or y % 3 == 0):
                    c = O.mix(c, threads, 0.5)
            for hx, hy, hr in hs:
                d = math.hypot(O.wrapd(x, hx, N), O.wrapd(y, hy, im.h))
                if d < hr:
                    c = shade(under, 0.8 + 0.3 * O.h32(x, y, seed))
                elif d < hr + 1.5:
                    c = shade(c, 0.7)
            O.put(im, x, y, c)
    return im


def chequer(base, seed, N=128, cell=32):
    """The chequered floor dulled, tiles cracked, chipped, a few gone to the mortar bed."""
    im = aged_flat(base, seed, N, dull=0.3, stain=0.5)
    rnd = random.Random(seed)
    n = N // cell
    for ty in range(n):
        for tx in range(n):
            X1, Y1 = tx * cell, ty * cell
            r = rnd.random()
            if r < 0.12:                                       # gone
                for y in range(Y1, Y1 + cell):
                    for x in range(X1, X1 + cell):
                        c = shade((96, 88, 76), 0.75 + 0.3 * O.fbm(x, y, seed + 9, N, 5, 2, N))
                        if y < Y1 + 2 or x < X1 + 2:
                            c = shade(c, 0.6)
                        O.put(im, x, y, c)
            elif r < 0.45:                                     # cracked
                fx, fy = X1 + rnd.uniform(2, cell - 2), float(Y1)
                a = math.pi / 2 + rnd.uniform(-0.8, 0.8)
                while Y1 <= fy < Y1 + cell and X1 <= fx < X1 + cell:
                    O.put(im, int(fx), int(fy), shade(O.get(im, int(fx), int(fy)), 0.45))
                    a += rnd.uniform(-0.3, 0.3)
                    fx += math.cos(a)
                    fy += math.sin(a)
            if rnd.random() < 0.3:                             # a chipped corner
                cx, cy = rnd.choice(((X1, Y1), (X1 + cell - 1, Y1), (X1, Y1 + cell - 1), (X1 + cell - 1, Y1 + cell - 1)))
                for y in range(cy - 4, cy + 5):
                    for x in range(cx - 4, cx + 5):
                        if X1 <= x < X1 + cell and Y1 <= y < Y1 + cell and abs(x - cx) + abs(y - cy) < 4 + 2 * O.h32(x, y, seed):
                            O.put(im, x, y, (90, 82, 70))
    return im


def boards(base, seed, N=128, along_x=True, gone=0.08):
    """The stage's boards (AJBOARD, along x) warped, split, gapped, a few gone dark down to the joists."""
    im = aged_flat(base, seed, N, dull=0.2, stain=0.35, dark=0.82)
    rnd = random.Random(seed)
    bw = 16
    for b in range(N // bw):
        for seg in range(N // 64):
            x1, x2 = seg * 64 + rnd.randrange(0, 8), seg * 64 + 64 - rnd.randrange(0, 8)
            r = rnd.random()
            warp = rnd.uniform(-0.18, 0.18)
            for y in range(b * bw, b * bw + bw):
                for x in range(x1, x2):
                    X, Y = (x, y) if along_x else (y, x)
                    c = O.get(im, X, Y)
                    t = (y - b * bw) / bw
                    if r < gone:                               # gone: the dark under the stage, a joist across
                        c = shade((34, 26, 18), 0.8 + 0.3 * O.h32(x // 4, y // 3, seed)) if (x % 48) > 6 else (58, 42, 28)
                    else:
                        c = shade(c, 1 + warp * (t - 0.5) * 2)  # warped: lit on one side, shaded on the other
                        if r < 0.3 and abs(y - (b * bw + 6 + int(3 * math.sin(x / 11)))) < 1:
                            c = shade(c, 0.4)                  # split along it
                    O.put(im, X, Y, c)
    return im


def ceiling_flat(base, seed):
    """The theatre's ceiling (AJ3C1) stained, cracked, a piece of its plaster down to the laths."""
    im = aged_flat(base, seed, 128, dull=0.3, stain=0.7, dark=0.78)
    rnd = random.Random(seed)
    ps = [O.Patch(rnd.uniform(0, 128), rnd.uniform(16, 112), 14, 10, seed + 3, 128)]
    for y in range(128):
        for x in range(128):
            d = min(p.sd(x, y) for p in ps)
            if d < 0:
                c = (78, 60, 42) if (y % 6) < 4 else (24, 20, 18)   # laths, the dark between them
                O.put(im, x, y, shade(c, 0.85 + 0.2 * O.h32(x, y, seed)))
            elif d < 2:
                O.put(im, x, y, shade(PLASTER, 0.75))
    for k in range(3):
        O.crack(im, rnd.randrange(128), rnd.randrange(128), 60, seed + 20 + k, 128, down=False)
    return im


def dead_lamp(base, seed):
    """AJ30TL: the runner's lamp (AJ3L1) dead: its round glass dark and grimed, a crack across it."""
    im = aged_flat(base, seed, 64, dull=0.3, stain=0.4, dark=0.8)
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - 31.5, y - 31.5)
            if d < 10:
                c = shade((78, 74, 64), 0.75 + 0.3 * O.fbm(x, y, seed, 64, 6, 2, 64))
                if abs((x - 31.5) * 0.4 - (y - 31.5) + 2) < 0.6:
                    c = (40, 38, 34)
                O.put(im, x, y, c)
            elif d < 11.5:
                O.put(im, x, y, shade(GILT, 0.6))
    return im


def steel(base, seed):
    im = aged_flat(base, seed, 128, dull=0.1, stain=0.2, dark=0.8)
    rnd = random.Random(seed)
    for _ in range(14):
        cx, cy, r = rnd.randrange(128), rnd.randrange(128), rnd.uniform(2, 7)
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                d = math.hypot(x - cx, y - cy)
                if d < r * (0.7 + 0.5 * O.h32(x, y, seed)):
                    O.put(im, x % 128, y % 128, O.mix(O.get(im, x % 128, y % 128), (110, 60, 30), 0.6 * (1 - d / r)))
    return im


# --- rubble, fallen blocks, the roof's edge -----------------------------------------------------------------------------
THEATRE_BITS = [BRICK, BRICK, BRICK, (128, 60, 44), (128, 60, 44), PLASTER, DAMASK, (176, 164, 136), GILT, SLATE, TIMBER,
                TIMBER, (130, 120, 104), (130, 120, 104)]


def lumps(im, seed, n, kinds, rmin, rmax):
    N, H = im.w, im.h
    rnd = random.Random(seed)
    for _ in range(n):
        cx, cy = rnd.randrange(N), rnd.randrange(H)
        c = shade(O.mix(rnd.choice(kinds), DUST, 0.45), 0.78)
        r = rnd.uniform(rmin, rmax)
        ang = rnd.uniform(0, math.pi)
        ex = rnd.uniform(0.45, 1)
        sides = rnd.randrange(4, 7)
        for yy in range(int(cy - r) - 1, int(cy + r) + 2):
            for xx in range(int(cx - r) - 1, int(cx + r) + 2):
                dx, dy = O.wrapd(xx, cx, N), O.wrapd(yy, cy, H)
                u = dx * math.cos(ang) + dy * math.sin(ang)
                v = (-dx * math.sin(ang) + dy * math.cos(ang)) / ex
                a = math.atan2(v, u)
                lim = r * math.cos(math.pi / sides) / math.cos((a % (2 * math.pi / sides)) - math.pi / sides)
                d = math.hypot(u, v)
                if d < lim:
                    lit = 1.15 if dy < -r * 0.3 else 0.75 if dy > r * 0.4 else 1.0
                    O.put(im, xx % N, yy % H, shade(c, lit * (0.85 + 0.2 * O.h32(xx, yy, seed))))
                elif d < lim + 1.3 and dy > 0:
                    O.put(im, xx % N, yy % H, shade(O.get(im, xx % N, yy % H), 0.6))


def rubble_top(seed):
    im = Img(128, 128)
    for y in range(128):
        for x in range(128):
            O.put(im, x, y, shade((92, 84, 72), 0.75 + 0.3 * O.fbm(x, y, seed, 128, 12, 3, 128)))
    lumps(im, seed + 1, 70, THEATRE_BITS, 3, 9)
    lumps(im, seed + 2, 90, THEATRE_BITS, 1.5, 3.5)
    return im


def rubble_face(seed):
    im = Img(128, 64)
    rnd = random.Random(seed)
    for y in range(64):
        for x in range(128):
            O.put(im, x, y, shade((66, 58, 50), 0.7 + 0.3 * O.fbm(x, y, seed, 128, 10, 2, 64)))
    for _ in range(120):
        cx, cy = rnd.randrange(128), rnd.randrange(64)
        w, h = rnd.randrange(5, 18), rnd.randrange(3, 8)
        c = shade(O.mix(rnd.choice(THEATRE_BITS), DUST, 0.45), 0.74)
        sl = rnd.uniform(-0.3, 0.3)
        for yy in range(cy, cy + h):
            for xx in range(cx, cx + w):
                if O.h32(xx, yy, seed) < 0.06:
                    continue
                f = 1.15 if yy == cy else 0.68 if yy == cy + h - 1 else 0.95
                O.put(im, (xx + int(sl * (yy - cy))) % 128, yy % 64, shade(c, f * (0.85 + 0.2 * O.h32(xx, yy, seed, 2))))
    return im


def wall_block_side(wall, seed):
    """AJ30TKW: the side of a fallen piece of the house's wall, 128 by 64: its broken top (brick, lit), the damask, the
    gilt rail, the cream panel, brick at its broken foot."""
    im = Img(128, 64)
    for y in range(64):
        for x in range(128):
            top = 3 + int(4 * O.fbm(x, 0, seed, 128, 12, 2))
            foot = 46 + int(10 * O.fbm(x, 5, seed + 1, 128, 14, 2))
            if y < top:
                c = shade(PLASTER, 1.05) if y == top - 1 else O.brick_at(x, y, seed)
            elif y < foot:
                c = O.get(wall, (x + 200) % wall.w, 330 + y)        # rows 333..: the damask's foot, the rail, the panel
            else:
                c = O.brick_at(x, y, seed + 2)
            O.put(im, x, y, shade(O.mix(c, DUST, 0.15), 0.85 + 0.2 * O.fbm(x, y, seed + 3, 128, 20, 3)))
    O.crack(im, 30, 4, 50, seed + 9, 128)
    O.crack(im, 96, 2, 40, seed + 10, 128)
    return im


def roof_block_side(seed):
    """AJ30TKR: the side of a fallen piece of the roof, 128 by 64: slates in courses, the boarding, the joists in section
    (the dark between them), the laths, the ceiling's plaster with its gilt moulding, broken at the foot."""
    im = Img(128, 64)
    rnd = random.Random(seed)
    joists = sorted(rnd.sample(range(4, 120, 6), 5))
    for y in range(64):
        for x in range(128):
            if y < 12:
                c = shade(SLATE, (0.75 if y % 4 == 3 else 0.95) * (0.85 + 0.25 * O.h32(x // 14, y // 4, seed)))
            elif y < 16:
                c = shade(TIMBER, 0.8 + 0.2 * O.fbm(x, y, seed, 128, 8, 2))         # the boarding
            elif y < 36:
                j = any(jx <= x < jx + 8 for jx in joists)
                c = shade(TIMBER, 0.9 + 0.2 * O.fbm(x, y, seed + 1, 128, 6, 2)) if j else shade(DARK, 1.2)
            elif y < 40:
                c = (84, 64, 44) if (x // 3) % 2 else (40, 32, 26)                    # laths
            elif y < 50:
                c = shade(PLASTER, 0.82 + 0.15 * O.fbm(x, y, seed + 2, 128, 10, 2))
                if 44 <= y < 47:
                    c = shade(GILT, 0.8)                                               # the moulding
            else:
                c = shade(PLASTER, 0.6) if O.fbm(x, y, seed + 4, 128, 6, 2) > 0.5 else shade(DARK, 1.6)
            O.put(im, x, y, shade(O.mix(c, DUST, 0.12), 0.9))
    return im


def block_top(seed):
    """AJ30TKT: the top of a fallen piece of wall: its broken brick, mortar, a rind of plaster, dust."""
    im = Img(128, 128)
    for y in range(128):
        for x in range(128):
            c = O.brick_at(x + int(6 * O.fbm(x, y, seed, 128, 30, 2, 128)), y, seed, 8, 22)
            if O.fbm(x, y, seed + 1, 128, 24, 3, 128) > 0.62:
                c = O.mix(c, PLASTER, 0.6)
            O.put(im, x, y, shade(O.mix(c, DUST, 0.3), 0.85))
    lumps(im, seed + 2, 40, THEATRE_BITS, 1.5, 4)
    return im


def slates(seed):
    """AJ30TKS: slates in courses (the roof's block's top), cracked, some slipped, moss and dust."""
    im = Img(128, 128)
    rnd = random.Random(seed)
    for y in range(128):
        row = y // 16
        off = 12 * (row % 2)
        for x in range(128):
            col = (x + off) // 24
            k = O.h32(col, row, seed)
            c = shade(SLATE, 0.75 + 0.3 * k)
            if (y % 16) > 12 or (x + off) % 24 == 0:
                c = shade(c, 0.55)
            if O.h32(col, row, seed, 2) < 0.08:
                c = shade(TIMBER, 0.6)                    # a slate gone: the boarding under it
            if O.fbm(x, y, seed + 3, 128, 14, 2, 128) > 0.72:
                c = O.mix(c, (70, 82, 46), 0.35)          # moss
            O.put(im, x, y, c)
    for k in range(4):
        O.crack(im, rnd.randrange(128), rnd.randrange(128), 30, seed + 20 + k, 128)
    return im


def roof_edge(seed):
    """AJ30TE: the roof's broken edge round the hole, seen from under it (an upper 64 high): the slates' ends, the
    boarding, the joists' snapped ends with the dark between them, the laths, the ceiling's plaster lip (its gilt line)
    broken unevenly."""
    im = Img(128, 64)
    rnd = random.Random(seed)
    joists = [(x, rnd.randrange(16, 26)) for x in range(6, 128, 22)]
    lip = [56 - int(10 * O.fbm(x, 0, seed, 128, 10, 3)) for x in range(128)]
    for y in range(64):
        for x in range(128):
            if y < 10:
                c = shade(SLATE, 0.7 + 0.25 * O.h32(x // 10, y // 3, seed))
            elif y < 15:
                c = shade(TIMBER, 0.75)
            elif y < 46:
                jo = next(((jx, n) for jx, n in joists if jx <= x < jx + 9), None)
                if jo and y < 15 + jo[1] + 6:
                    c = shade(TIMBER, 0.85 + 0.25 * O.fbm(x, y, seed + 1, 128, 5, 2))
                    if x == jo[0] or y > 15 + jo[1] + 3:
                        c = shade(c, 0.6)                        # its splintered end
                else:
                    c = shade(DARK, 1.0 + 0.6 * O.fbm(x, y, seed + 2, 128, 8, 2))
            elif y < lip[x]:
                c = (86, 66, 46) if (x // 3) % 2 else (34, 28, 24)
            else:
                c = shade(PLASTER, 0.78 + 0.15 * O.fbm(x, y, seed + 3, 128, 8, 2))
                if y == lip[x]:
                    c = shade(c, 1.1)
                if y in (60, 61):
                    c = shade(GILT, 0.75)
            O.put(im, x, y, shade(O.mix(c, DUST, 0.1), 0.92))
    return im


# --- plates ---------------------------------------------------------------------------------------------------------
PLATE = (32, 16)                                    # a room number's brass plate, by the doorway, 32 by 16


def plate(n, seed):
    """A room's number on a small brass plate, tarnished, three digits in black, two screws."""
    w, h = PLATE
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            c = O.mix(BRASS, (96, 88, 56), 0.35 + 0.3 * O.fbm(x, y, seed, 0, 6, 2))
            if x in (0, w - 1) or y in (0, h - 1):
                c = shade(c, 0.6)
            elif y == 1:
                c = shade(c, 1.15)
            O.put(im, x, y, c)
    for k, ch in enumerate(str(n)):
        digit(im, ch, 5 + k * 8, 3, (26, 22, 16), 2)
    for sx in (2, w - 3):
        O.put(im, sx, h // 2, (60, 52, 30))
    return im


# --- the whole --------------------------------------------------------------------------------------------------------
# (name, source, dado rows, the number of patches; None: by the picture's size)
T_WALLS = [("AJ30TA", "AJ3H1A", (388, 452)), ("AJ30TB", "AJ3H1B", (256, 316)), ("AJ30TD", "AJ3H1D", (116, 156)),
           ("AJ30TFA", "AJ3T1A", (100, 126)), ("AJ30TFB", "AJ3T1B", (186, 222)), ("AJ30TFC", "AJ3T1C", (240, 292)),
           ("AJ30TXW", "AJ3XW", (80, 126)), ("AJ30TXD", "AJ3XD", (76, 110)), ("AJ30TXS", "AJ3XS", (76, 110)),
           ("AJ30TXG", "AJ3XG", (76, 110))]
T_LOW = [("AJ30TXU", "AJ3XU"), ("AJ30TXL", "AJ3XL")]
H_WALLS = [("AJ30QL", "AJ2L1", (280, 334)), ("AJ30QM", "AJ2M1", (164, 222)), ("AJ30QH", "AJ2H1", (92, 126)),
           ("AJ30QW", "AJ2W1", (88, 110))]
# the columns of AJ30QL where the lobby's things hang (the key rack, the clock, the two pictures): no plaster falls there
LOBBY_THINGS = ((48, 208), (320, 384), (352, 416), (96, 160))
# the breaks: name, the aged picture, its first column, aged on the left?, the IWAD's wall (name, w, h) behind
BREAKS = [("AJ30TZB", "AJ30TB", 384, False, ("MARBLE1", 128, 128)), ("AJ30TZD", "AJ30TD", 0, True, ("MARBLE1", 128, 128)),
          ("AJ30QZN", "AJ30QH", 256, False, ("PANEL7", 64, 128)), ("AJ30QZS", "AJ30QH", 192, True, ("PANEL7", 64, 128)),
          ("AJ30QYN", "AJ30QW", 320, False, ("PANEL9", 64, 128)), ("AJ30QYS", "AJ30QW", 128, True, ("PANEL9", 64, 128))]
# the room numbers' plates: (name, number, the aged hall's first column or None: Doom's PANEL7)
PLATES = [("AJ30QD1", 101, 320), ("AJ30QD2", 102, 128), ("AJ30QD3", 103, 384), ("AJ30QD4", 104, 64),
          ("AJ30QD5", 105, None), ("AJ30QD6", 106, None)]
# the mouths: name, w, the wall (aged name or IWAD (name, w, h)), its first column, the opening's columns and top row
MOUTHS = [("AJ30TMG", 192, "AJ30TXG", 2256, (64, 128), 24), ("AJ30TMF", 160, ("GSTONE1", 256, 128), 80, (64, 128), 88),
          ("AJ30QMF", 160, "AJ30QL", -160, (16, 144), 208), ("AJ30QMK", 192, ("WOODMET1", 64, 128), -1760, (64, 128), 40)]


def make(out):
    tex = ["\n// MAP30's theatre and hotel AFTER (tools/gfx_places30.py): the places' own walls eighty years on, broken off "
           "over Doom's (the IWAD's MARBLE1, PANEL7, PANEL9, GSTONE1, WOODMET1, STONE2)\n"]
    walls = {}
    for k, (name, base, dado) in enumerate(T_WALLS + H_WALLS):
        walls[name] = aged(src(out, base), 5100 + k, 512, dado=dado, clear=LOBBY_THINGS if name == "AJ30QL" else ())
        out[f"textures/{name}.png"] = walls[name].png()
    for k, (name, base) in enumerate(T_LOW):
        im = aged(src(out, base), 5150 + k, 256, n=3, damp=(10, 24), size=1.4)
        out[f"textures/{name}.png"] = im.png()
    out["textures/AJ30QT.png"] = aged(src(out, "AJ2T1"), 5160, 256, n=2, damp=(16, 40)).png()
    out["textures/AJ30TK.png"] = curtain(src(out, "AJ3K1"), 5170).png()
    out["textures/AJ30TXM.png"] = mirrors(src(out, "AJ3XM"), 5171).png()
    out["textures/AJ30TXN.png"] = mirrors(src(out, "AJ3XN"), 5172).png()
    out["textures/AJ30TRL.png"] = railing(src(out, "AJRAIL"), 5173).png()
    # the lobby's things on the aged wall (MAP02's exact pictures: their columns of the wall, as ruin30's hook lays it)
    ql, l1 = walls["AJ30QL"], src(out, "AJ2L1")
    out["textures/AJ30QY.png"] = on_aged(src(out, "AJ2Y1"), l1, ql, 48, 5180, rack_edit(5180)).png()
    out["textures/AJ30QZ.png"] = on_aged(src(out, "AJ2Z1"), l1, ql, 320, 5181, clock_edit(5181)).png()
    out["textures/AJ30QP1.png"] = on_aged(src(out, "AJ2P11"), l1, ql, -160, 5182, picture_edit(5182, 0.06)).png()
    out["textures/AJ30QP5.png"] = on_aged(src(out, "AJ2P15"), l1, ql, -416, 5183, picture_edit(5183, -0.09)).png()
    # the breaks
    for k, (name, wide, x0, left, (iw, tw, th)) in enumerate(BREAKS):
        w = 128 if tw == 128 else 64
        over = break_over(walls[wide], x0, w, 5200 + k, left)
        out[f"patches/{name}O.png"] = over.png()
        tex.append(O.composite(name, w, over.h, iwad_tiles(iw, tw, th, w, over.h) + [(f"{name}O", 0, 0)]))
    # the room numbers
    for k, (name, n, col) in enumerate(PLATES):
        out[f"patches/{name}O.png"] = plate(n, 5300 + k).png()
        base = [("AJ30QH", -col, 0)] if col is not None else iwad_tiles("PANEL7", 64, 128, 64, 128)
        tex.append(O.composite(name, 64, 128, base + [(f"{name}O", 16, 46)]))
    # the mouths
    for k, (name, w, wall, u0, (c1, c2), r1, ) in enumerate(MOUTHS):
        if isinstance(wall, str):
            over = mouth_own(crop(walls[wall], u0, w), w, c1, c2, r1, 5400 + k)
            base = iwad_tiles("STONE2", 128, 128, w, over.h)
        else:
            iw, tw, th = wall
            h = {"AJ30TMF": 176, "AJ30QMK": 128}[name]
            over = mouth_doom(w, h, c1, c2, r1, 5400 + k)
            base = iwad_tiles(iw, tw, th, w, h, u0)
        out[f"patches/{name}O.png"] = over.png()
        tex.append(O.composite(name, w, over.h, base + [(f"{name}O", 0, 0)]))
    out["textures/AJ30QMD.png"] = door_remnant(5410).png()
    # flats
    F = "flats/"
    out[F + "AJ30TS.png"] = worn(aged_flat(src(out, "AJ3S1"), 5500), 5500, threads=(150, 120, 100), holes=4,
                                 under=(170, 156, 120)).png()      # (the stuffing)
    out[F + "AJ30TW.png"] = boards(src(out, "AJWOOD"), 5501, along_x=False, gone=0.03).png()
    out[F + "AJ30TBD.png"] = boards(src(out, "AJBOARD"), 5502, N=256, gone=0.025).png()
    out[F + "AJ30TM.png"] = worn(aged_flat(src(out, "AJ3M1"), 5503), 5503, holes=2).png()
    out[F + "AJ30TC.png"] = ceiling_flat(src(out, "AJ3C1"), 5504).png()
    out[F + "AJ30TR.png"] = worn(aged_flat(src(out, "AJ3R1"), 5505), 5505, threads=(150, 110, 90), holes=2).png()
    out[F + "AJ30TL.png"] = dead_lamp(src(out, "AJ3L1"), 5506).png()
    out[F + "AJ30TXF.png"] = aged_flat(src(out, "AJ3XF"), 5507, stain=0.6).png()
    out[F + "AJ30TU.png"] = rubble_top(5508).png()
    out["textures/AJ30TV.png"] = rubble_face(5509).png()
    out["textures/AJ30TKW.png"] = wall_block_side(walls["AJ30TA"], 5510).png()
    out["textures/AJ30TKR.png"] = roof_block_side(5511).png()
    out[F + "AJ30TKT.png"] = block_top(5512).png()
    out[F + "AJ30TKS.png"] = slates(5513).png()
    out["textures/AJ30TE.png"] = roof_edge(5514).png()
    out[F + "AJ30QF.png"] = chequer(src(out, "AJ2F1"), 5520).png()
    out[F + "AJ30QR.png"] = worn(aged_flat(src(out, "AJ2R1"), 5521), 5521, threads=(170, 150, 120), holes=3).png()
    out[F + "AJ30QC.png"] = worn(aged_flat(src(out, "AJ2C1"), 5522), 5522, holes=1).png()
    out[F + "AJ30QB.png"] = chequer(src(out, "AJ2B1"), 5523, cell=16).png()
    out[F + "AJ30QQ.png"] = worn(aged_flat(src(out, "AJ2Q1"), 5524, stain=0.6), 5524, holes=3).png()
    out[F + "AJ30QS.png"] = worn(aged_flat(src(out, "AJ2S1"), 5525), 5525, holes=1).png()
    out[F + "AJ30QN.png"] = aged_flat(src(out, "AJCLOTH"), 5526, dull=0.2, stain=1.0, dark=0.62).png()
    out[F + "AJ30QK.png"] = steel(src(out, "AJSTEEL"), 5527).png()
    import gfx_sidetrace                                        # the side frames' trace, and the gallery's doorway's stone
    gfx_sidetrace.make_after(out, walls["AJ30QM"], aged_flat(src(out, "AJARCH"), 5528, N=64))
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + "".join(tex).encode()
    assert set(R.WIDE) >= {n for n, *_ in T_WALLS + H_WALLS}
