"""MAP28, stage 2 (the hill; tools/map_return_hill.py names them): the pictures part 2 needs that MAP07's look
(tools/gfx_observatory.py) and the night lab (tools/gfx_night.py) do not already have. Called from gfx_return.make.
  AJNG<f>, AJNS<f>, AJNO<f>  the stop's clock at the hours the night lab has no face for, frames after its fourteen
                             (FACES_MORE; night.zs AjarNight.FACES lists the same hours in the same order): O 23.45, P 22.00
  AJNPG0, AJNQG0             the porters' hour plate (night.zs PLATES[6]): PORTERS, FIRST 22.00, LAST 5.00; THEN, NOW
  AJ28HBA                    THEN: the barrier across the deck's south end (a mid texture, 224 by 80 at two pixels a
                             unit: 112 by 40), striped boards on two posts, the notice: FOOTBRIDGE CONDEMNED, BLASTING
                             ON THE 16TH, CHARGES LAID. KEEP OFF. (the Institute's notice manner, gfx_longrun.notice)
  AJ28HBB                    ... its back, seen from the deck (set by map28hill.zs Map28Blast)
  AJ28HBX, AJ28HBT, AJ28HWR  THEN: the blasting box's sides (a lower) and lid (a flat), the firing cable (a flat)
  AJBP A, B                  the box's plunger (map28hill.zs Map28Plunger): up, pushed down
  AJBW A, B                  NOW: the barrier's notice forty years on at the deck's south end, on its board fallen
                             from the east post (Map28Board): its face (the post at the left, seen from the hillside)
                             and its back (the post at the right, seen from the deck); no board at the knoll end
  (the bridge's lever AJ28HLV of the first version is gone: Vadim, 2026-12-08)
  AJ28HGA                    the bridge's gate THEN, 112 by 96, a mid texture: steel bars, a cross rail, the lock box
  AJ28HWD                    NOW: the wood between the building's wings behind the knoll, AJ7XN under a day sky (wood_by_day)
  AJ28HWK                    (flat) the deck's wreck NOW, forty years in the ravine: rotten grey planks, gaps, moss
                             (the deck's sectors' user_wreck: night.zs NightDeck lays it when NOW's deck lands)
  AJ28HTR, AJ28HTN           the deck's sides while it stands (its parapets' `side`), THEN new timber, NOW grey: 64 by
                             168, rows 0..40 the parapet's boarding (z 40..0), 40..50 the deck's edge beam, 50..168 the
                             trestle under it (posts on every 64 of the deck's length, cross-braces over dark); on each
                             post the charge tied under the beam, the cable along it (NOW rusted, slack)
  AJ28HP1, AJ28HPL, AJ28HP2  the low road's portal THEN in the ravine's east end wall (x 800): the south wall piece
                             (y 2400..2448, 48 wide), the lintel over the mouth (y 2448..2544, 96, an upper laid from
                             the ravine's sky at 512), the north piece (2544..2592, 48); 640 high, row r at z 512 - r:
                             MAP07's rock (AJ7XR) down to z 0, under it dressed stone jambs round the mouth (z 0..-128)
                             and the lintel (z 0..-32) with the plate DEPOT and an arrow (64 by 24, MAP07's midnight
                             blue and gilt). One drawing of 192 columns, column m at y 2592 - m, cut in three
  AJ28HQ2, AJ28HQM           NOW: what shows of it forty years on north of the path's top step (portal_now; 160 high,
                             lower textures laid from the strip's 32): the north jamb (48) and the mouth's north end
                             (32), the stones weathered, cracked, mossed, a quoin fallen out, the mouth packed with the
                             fall up to the lintel, the plate hanging by its north fixing, rusted
  AJ28HRB                    (flat) NOW: the rubble of the fall before the mouth (rubble_flat)
THE GOODS CELLAR (2026-12-10, map_return_hill.cellar; hoist()): THEN painted steel and new wood, NOW forty years of rust and
rot. On MAP07's rock (AJ7XR) where a picture stands on a wall:
  AJ28HCB, AJ28HCR           the hoist's car: its barred sides (a mid texture, 64 by 96, see-through), THEN / NOW
  AJ28HCP, AJ28HCQ           ... its plated sides (opaque, 64 by 96: the stub behind the frame), THEN / NOW
  AJ28HLG, AJ28HLN           over the car's mouth (the mouth line's upper, hung from the landing's ceiling): the
                             landing's shaft gate, a trellis (what shows while the car is below), THEN / NOW
  AJ28HCL                    THEN: the call button in the landing's north wall (32 by 96 on the rock): a steel box, the
                             black button, CALL
  AJ28HNS                    THEN: the enamel notice beside it (48 by 96 on the rock): GOODS HOIST, RETURNS TO THE
                             CELLAR, NO RIDING
  AJ28HRK, AJ28HRN           a rack's side (64 by 72): steel uprights, three shelves of the porters' goods; NOW bent,
                             empty, rusted
  AJ28HKS, AJ28HKN, AJ28HKF  a crate's side THEN / NOW (64 by 64: planks, battens, the stencil PORTERS), its lid (a flat)
  AJ28HLF, AJ28HLR           (flats) the landing's floor: steel tread plate in the porters' paint, THEN; NOW the same
                             fallen, dust, rust and cracks (the slabs' tops)
  AJ28HBE                    the raw break on the fallen slabs' sides (64 by 64): the plate's edge torn along the top,
                             broken concrete under it, rebar ends bent out
"""
import math
import random

import gfx
import gfx_night as GN
import map_night
from gfx import Img, unpng, shade, text


def mix(a, b, t):
    return tuple(int(p + (q - p) * t) for p, q in zip(a, b))

FACES_MORE = [23 * 60 + 45, 22 * 60]            # 23.45 (every clock THEN starts there), 22.00 (PORTERS' first)
PORTERS = ("PORTERS", "22.00", "5.00")           # night.zs PLATES[6]
PLATE = 6


# --- the bridge is blown, not levered (Vadim, 2026-12-08: "It's very non-realistic"; the blasting box) -----------------
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))     # (no text of the game had K or a stop)
gfx.DIGITS.setdefault(".", ("00000", "00000", "00000", "00000", "00100"))
NOTICE_LINES = [("FOOTBRIDGE CONDEMNED", "r"), ("BLASTING ON THE 16TH", "b"), ("CHARGES LAID. KEEP OFF.", "r")]
RED, BLUE, CARD = (196, 36, 30), (36, 64, 140), (248, 248, 244)        # the Institute's notice (gfx_longrun.notice)


def card(now=False, seed=2850):
    """The notice in the Institute's manner (gfx_longrun.notice): a white card, a red rim, a blue band at the top, the
    three lines in red, blue, red; 146 by 40 at two pixels a unit. NOW forty years on: yellowed, the ink faded, stained,
    a corner gone, the letters there to be read with effort."""
    r = random.Random(seed)
    w, h = 146, 40
    im = Img(w, h, (0, 0, 0, 0))
    paper = (196, 184, 140) if now else CARD
    red, blue = ((150, 96, 80), (96, 104, 124)) if now else (RED, BLUE)
    im.rect(0, 0, w, h, paper)
    im.frame(0, 0, w, h, red, 1)
    im.rect(2, 2, w - 2, 4, blue)
    for k, (line, c) in enumerate(NOTICE_LINES):
        tw = len(line) * 6 - 1
        text(im, line, (w - tw) // 2, 8 + k * 10, red if c == "r" else blue, 1)
    if now:
        for _ in range(900):                                          # the weather: stains, the ink flaking
            x, y = r.randrange(w), r.randrange(h)
            p = im.px[y * w + x]
            im.set(x, y, shade(p[:3], r.uniform(0.72, 1.06)))
        for _ in range(9):
            x, y = r.randrange(w), r.randrange(h)
            im.disc(x, y, r.uniform(2, 5), shade((150, 128, 90), r.uniform(0.8, 1.05)))
        for y in range(h - 12, h):                                    # its bottom right corner torn away
            for x in range(w - 22 + (h - y) * 2, w):
                im.set(x, y, (0, 0, 0, 0))
    return im


def stripes(im, x1, y1, x2, y2, now=False):
    """A barrier's board: red and white bands on the slant."""
    a, b = ((150, 70, 58), (176, 170, 150)) if now else ((200, 34, 28), (240, 238, 230))
    for y in range(y1, y2):
        for x in range(x1, x2):
            im.set(x, y, a if ((x + y) // 10) % 2 else b)
    im.rect(x1, y2 - 1, x2, y2, shade(a, 0.4))


def barrier(back=False):
    """THEN: the striped barrier across the deck's south end (a mid texture, 112 by 40 at two pixels a unit: 224 by 80),
    two posts, two boards, the notice card wired to them in the middle; see-through between. `back`: from the deck's
    side, the card's blank back."""
    w, h = 224, 80
    im = Img(w, h, (0, 0, 0, 0))
    post, dark = (110, 112, 118), (52, 54, 60)
    for x in (6, w - 16):                                             # the posts, galvanised, on the deck's edge
        im.rect(x, 0, x + 10, h, post)
        im.rect(x + 8, 0, x + 10, h, dark)
        im.rect(x - 2, 0, x + 12, 3, dark)
    stripes(im, 0, 6, w, 22)                                          # the top board, the lower rail
    stripes(im, 0, 54, w, 64)
    c = card()
    if back:
        c.rect(0, 0, c.w, c.h, (214, 212, 204))
        c.frame(0, 0, c.w, c.h, (150, 148, 140), 1)
    cx, cy = (w - c.w) // 2, 16
    im.rect(cx + 2, cy + 2, cx + c.w + 2, cy + c.h + 2, (30, 30, 30))  # its shadow
    for y in range(c.h):
        for x in range(c.w):
            if c.px[y * c.w + x][3]:
                im.set(cx + x, cy + y, c.px[y * c.w + x])
    for x in (cx + 6, cx + c.w - 7):                                  # the wire it is tied on with
        im.rect(x, cy - 2, x + 1, cy + 1, (60, 60, 64))
    return im


def board(back=False):
    """NOW: the barrier's notice forty years on at the deck's south end (map_return_hill.BOARD_AT), on its board, fallen
    from the barrier's east post: seen from the hillside (its face, south) the post stands at the left, the board's left
    end still nailed to it, its right end down on the ground, so that it lies east of the deck's mouth (a wall sprite,
    map28hill.zs Map28Board: 208 by 112 at two pixels a unit, its foot the ground; the post at x 7..19, the sprite's
    left edge). `back`: seen from behind (the deck), the board's grey back, the post at the right. Drawn with the post
    at the right and mirrored for the face (the board with its card mirrored first, so that the notice reads)."""
    r = random.Random(2851)
    w, h = 208, 112
    im = Img(w, h, (0, 0, 0, 0))
    bw, bh = 160, 64                                                 # the board, flat, before it is turned
    flat = Img(bw, bh, (0, 0, 0, 0))
    grey = (112, 108, 98)
    for y in range(0, bh, 16):                                       # three boards, weathered grey, a gap between
        base = shade(grey, r.uniform(0.82, 1.02))
        for yy in range(y, min(bh, y + 15)):
            for x in range(bw):
                c = shade(base, r.uniform(0.9, 1.06))
                if r.random() < 0.05:
                    c = shade((74, 86, 60), r.uniform(0.8, 1.1))     # lichen
                flat.set(x, yy, c)
    if not back:
        c = card(now=True)
        cx, cy = (bw - c.w) // 2, 12
        for y in range(c.h):
            for x in range(c.w):
                if c.px[y * c.w + x][3]:
                    flat.set(cx + x, cy + y, c.px[y * c.w + x])
    if not back:                                                     # (mirrored again with the whole below: reads)
        flat.px = [flat.px[y * bw + (bw - 1 - x)] for y in range(bh) for x in range(bw)]
    for x in (6, bw - 10):                                           # the batten's nails, rust run down
        for y in (6, 38):
            flat.rect(x, y, x + 3, y + 3, (110, 64, 40))
            flat.rect(x, y + 3, x + 1, y + 8, (96, 62, 44))
    post = (88, 80, 66)
    px = w - 20                                                      # the post standing, grey, split at its top
    im.rect(px, 4, px + 12, h, post)
    im.rect(px + 9, 4, px + 12, h, shade(post, 0.6))
    im.rect(px, 4, px + 12, 7, shade(post, 1.25))
    # the board turned down to the left by `tilt`: its top right corner by the post's top, its bottom left on the ground
    tilt = math.radians(15)
    ox, oy = px + 4, 6                                               # where its top right corner hangs
    cs, sn = math.cos(tilt), math.sin(tilt)
    for y in range(h):
        for x in range(w):
            dx, dy = x - ox, y - oy                                  # back into the board's own coordinates (s along it
            s, v = -dx * cs + dy * sn, dx * sn + dy * cs             # leftward from its right end, v down across it)
            bx, by = int(round(bw - 1 - s)), int(round(v))
            if 0 <= bx < bw and 0 <= by < bh and flat.px[by * bw + bx][3]:
                im.set(x, y, flat.px[by * bw + bx])
    im.rect(px - 2, 10, px + 6, 14, (96, 62, 44))                   # the nail that holds it, rusted
    if not back:
        im.px = [im.px[y * w + (w - 1 - x)] for y in range(h) for x in range(w)]
    return im


def steps_gate(rusted=False):
    """The iron gate across the head of the court's steps (map_return_hill.court, a middle texture 64 by 96 standing on the
    landing): a post at each end, bars with spear heads, two rails, a lock box with its chain. THEN black paint; NOW (rusted
    shut) red-brown rust, flaking, the chain seized, a bar bent."""
    r = random.Random(2856 + rusted)
    w, h = 64, 96
    im = Img(w, h, (0, 0, 0, 0))
    iron, dark = ((112, 66, 42), (66, 40, 28)) if rusted else ((44, 46, 50), (20, 21, 24))
    hi = (150, 92, 58) if rusted else (84, 88, 96)

    def col(c):
        return shade(c, r.uniform(0.8, 1.15)) if rusted else c

    for x in range(7, w - 7, 7):                                     # the bars
        bend = 2 if rusted and x == 28 else 0
        for y in range(6, h):
            dx = bend if 40 < y < 70 else 0
            im.set(x + dx, y, col(iron))
            im.set(x + dx + 1, y, col(hi))
            im.set(x + dx + 2, y, col(dark))
        im.disc(x + 1, 4, 2, col(iron))                              # their spear heads
        im.set(x + 1, 1, col(iron))
    for y in (16, 62):                                               # the two rails
        for x in range(0, w):
            for yy in range(y, y + 5):
                im.set(x, yy, col(hi if yy == y else iron))
            im.set(x, y + 5, col(dark))
    for x0 in (0, w - 6):                                            # the posts
        for y in range(0, h):
            for x in range(x0, x0 + 6):
                im.set(x, y, col(dark if x in (x0, x0 + 5) else iron))
        im.rect(x0 - 1 if x0 else 0, 0, x0 + 7 if x0 + 7 <= w else w, 3, col(hi))
    # the lock box on the closing side, by the post (in the middle until 2026-12-25: from the top step it hung before his
    # eyes and hid the roof behind), its keyhole, the chain round the closing post
    lx = w - 20
    im.rect(lx, 38, lx + 12, 56, col(dark))
    im.frame(lx, 38, lx + 12, 56, col(hi), 1)
    im.rect(lx + 5, 44, lx + 7, 50, (10, 10, 12))
    chain = (120, 74, 46) if rusted else (90, 92, 98)
    for k in range(5):
        im.rect(lx - 2 + k * 4, 58 + (k % 2), lx + k * 4, 61 + (k % 2), col(chain))
    if rusted:
        for _ in range(120):                                         # rust flaking, runs down the bars
            x, y = r.randrange(w), r.randrange(h)
            p = im.px[y * w + x]
            if p[3]:
                im.set(x, y, shade((140, 84, 50), r.uniform(0.6, 1.2)))
    return im


def stile_door(out, nailed=False, open_=False):
    """The stile's door in the court's west wall (map_return_hill.garden, STILE): the lower of the recess's back, 64 by
    152 laid from the wall's top: the garden wall's coping and a course of it over the doorway (AJ28HGW's rows 0..24),
    a stone lintel, under it a plain door of vertical oak boards, two ledges and a brace, black strap hinges, a ring
    handle, 128 high. NOW forty years on, nailed up (as gfx.boarded nails an old door): the boards grey, three planks
    nailed across. `open_`: MAP07's (map_hinges7.garden_wall, AJ28HSO), the same doorway as he goes through it: a door in
    two leaves, the upper (64 high) shut in the frame, the lower standing open; the picture's lower middle, 48 by 64, is
    the hole and is never drawn, beside it the doorposts."""
    g = garden_wall(out)
    im = Img(64, 152)
    for y in range(152):
        im.px[y * 64:(y + 1) * 64] = [list(p) for p in g.px[y * 64:(y + 1) * 64]]
    r = random.Random(2857)
    im.rect(0, 18, 64, 24, (196, 186, 164))                          # the lintel
    im.rect(0, 23, 64, 24, (120, 112, 98))
    oak = (100, 96, 88) if nailed else (118, 78, 44)
    for k in range(8):                                               # the boards
        b = shade(oak, r.uniform(0.88, 1.05))
        for y in range(24, 152):
            for x in range(k * 8, k * 8 + 8):
                im.set(x, y, shade(b, r.uniform(0.93, 1.05)))
        im.rect(k * 8, 24, k * 8 + 1, 152, shade(oak, 0.45))
    if open_:
        return stile_open(im, oak)
    for y in (44, 128):                                              # the ledges
        im.rect(2, y, 62, y + 8, shade(oak, 1.08))
        im.rect(2, y + 7, 62, y + 8, shade(oak, 0.5))
    for t in range(-2, 3):                                           # the brace between them
        for y in range(52, 128):
            x = int(6 + 52 * (128 - y) / 76) + t
            im.set(x, y, shade(oak, 0.95 if t < 2 else 0.55))
    iron = (40, 38, 36) if not nailed else (98, 64, 42)
    for y in (46, 130):                                              # the strap hinges (on the left)
        im.rect(0, y + 1, 30, y + 5, iron)
        im.disc(30, y + 3, 2.2, iron)
    im.disc(52, 92, 3.5, iron)                                       # the ring handle
    im.disc(52, 92, 2, shade(oak, 0.9))
    im.rect(51, 86, 54, 89, iron)
    if nailed:
        for _ in range(500):                                         # the weather
            x, y = r.randrange(64), r.randrange(24, 152)
            im.set(x, y, shade(im.px[y * 64 + x][:3], r.uniform(0.75, 1.08)))
        for k, y in enumerate((152 - 84, 152 - 56, 152 - 26)):       # three planks nailed across (gfx.boarded's)
            wood = shade((150, 118, 78), r.uniform(0.7, 0.86))
            tilt = r.choice((-3, -2, 2, 3))
            for x in range(64):
                top = y + round(tilt * (x - 32) / 32)
                for yy in range(top, top + 13):
                    edge = yy in (top, top + 12)
                    grain = 0.9 if (yy - top) in (4, 8) and (x + k * 7) % 23 > 3 else 1
                    im.set(x, yy, shade(wood, 0.6 if edge else grain))
                im.set(x, top + 13, shade(tuple(im.px[min(151, top + 13) * 64 + x][:3]), 0.6))
            for nx in (5, 58):
                ny = y + round(tilt * (nx - 32) / 32) + 6
                im.disc(nx, ny - 3, 1, (110, 64, 40))
                im.disc(nx, ny + 3, 1, (110, 64, 40))
    return im


def plunger(down):
    """The blasting box's handle (a sprite standing on the box's top, turning to the eye): a T-handle on its rod, a collar
    where it goes into the box; pushed down, only the handle over the collar. 40 by 40 at two pixels a unit."""
    w, h = 40, 40
    im = Img(w, h, (0, 0, 0, 0))
    steel, dark, grip = (150, 152, 158), (70, 72, 78), (46, 36, 30)
    top = 26 if down else 2
    im.rect(18, top + 6, 22, h - 4, steel)                           # the rod
    im.rect(21, top + 6, 22, h - 4, dark)
    im.rect(2, top, w - 2, top + 7, grip)                            # the T-handle, its grips worn
    im.rect(2, top, w - 2, top + 2, (96, 84, 72))
    im.rect(2, top, 4, top + 7, (30, 24, 20))
    im.rect(w - 4, top, w - 2, top + 7, (30, 24, 20))
    im.rect(12, h - 4, 28, h, dark)                                  # the collar on the box's top
    im.rect(12, h - 4, 28, h - 3, steel)
    return im


def box_side(now=False):
    """The blasting box's sides (a lower, 64 by 24, laid from its top, 20 high): oak, dovetailed corners, a brass plate,
    a red band stencilled DANGER-red, the terminals on it. NOW (Vadim, 2026-12-09: the same box at the same place forty
    years on): the oak gone grey and split, the band a faded brown-red, the brass green, the terminals rusted away, rust
    run down from them, moss at its foot."""
    r = random.Random(2852)
    w, h = 64, 24
    oak = (112, 104, 92) if now else (124, 86, 48)
    band, brass, term = ((120, 70, 56), (96, 128, 104), (110, 66, 40)) if now else ((176, 40, 30), (196, 168, 84),
                                                                                  (220, 220, 210))
    im = Img(w, h, oak)
    for y in range(h):
        for x in range(w):
            im.set(x, y, shade(oak, r.uniform(0.86, 1.06) * (0.92 if (y // 6) % 2 else 1.0)))
    im.rect(0, 0, w, 2, shade(oak, 1.25))                             # the lid's edge
    im.rect(0, 2, w, 3, shade(oak, 0.5))
    im.rect(0, 9, w, 13, band)                                        # the red band
    for x in range(0, w, 24):
        im.rect(x, 0, x + 1, h, shade(oak, 0.55))                     # the corners (the box is 24 a side)
        im.rect(x + 9, 15, x + 15, 19, brass)                         # the brass plate
        im.rect(x + 4, 10, x + 6, 12, term)                           # two terminals on the band
        im.rect(x + 18, 10, x + 20, 12, term)
    if now:
        for x in range(0, w, 24):                                     # rust run down from the terminals
            for tx in (x + 4, x + 18):
                for y in range(12, 12 + r.randrange(4, 9)):
                    im.set(tx + r.randrange(0, 2), y, shade((118, 70, 44), r.uniform(0.8, 1.1)))
        for _ in range(5):                                            # splits in the boards
            x, y = r.randrange(w), r.randrange(3, 9)
            im.rect(x, y, min(w, x + r.randrange(6, 14)), y + 1, shade(oak, 0.45))
        for _ in range(60):                                           # moss and grime at its foot
            im.set(r.randrange(w), r.randrange(h - 5, h), shade((70, 92, 52), r.uniform(0.7, 1.15)))
    return im


def box_top(now=False):
    """The box's lid (a flat, 64 by 64): oak boards with a hinge strip. NOW grey, split, lichen on it, and where the
    plunger was (the box's middle, world (100, 2144): column 36, row 32 of the flat) only its collar, rusted, the rod
    and the handle gone, a dark hole in it."""
    r = random.Random(2853)
    base = (112, 106, 96) if now else (132, 92, 52)
    im = Img(64, 64, (124, 86, 48))
    for y in range(64):
        for x in range(64):
            c = shade(base, r.uniform(0.86, 1.06) * (0.9 if (x // 8) % 2 else 1.0))
            if now and r.random() < 0.05:
                c = shade((84, 100, 66), r.uniform(0.8, 1.1))         # lichen
            im.set(x, y, c)
    for x in range(0, 64, 24):
        im.rect(x, 0, x + 1, 64, (70, 48, 28) if not now else (62, 58, 52))
    if now:
        im.disc(36, 32, 4.5, (104, 62, 38))                           # the collar, rusted
        im.disc(36, 32, 3.2, (128, 76, 44))
        im.disc(36, 32, 1.6, (24, 20, 18))                            # the hole where the rod went
        for _ in range(4):
            x = r.randrange(64)
            im.rect(x, 0, x + 1, 64, shade(base, 0.5))                # the boards split
    return im


def wire_flat():
    """The firing cable lying on the ground (a flat): black rubber, a dull sheen."""
    r = random.Random(2854)
    im = Img(64, 64, (22, 22, 24))
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade((30, 30, 34), r.uniform(0.7, 1.3)))
    return im


def gate():
    """The steel gate across the deck's knoll end, as a mid texture (see-through between its bars)."""
    w, h = 112, 96
    im = Img(w, h, (0, 0, 0, 0))
    steel, dark, rust = (96, 102, 110), (50, 54, 60), (120, 80, 50)
    for x in range(2, w - 2, 10):                                 # the bars
        im.rect(x, 4, x + 3, h, steel)
        im.rect(x + 2, 4, x + 3, h, dark)
        im.disc(x + 1, 3, 2, steel)                               # their spear heads
    for y in (14, 58):                                            # two rails across
        im.rect(0, y, w, y + 6, steel)
        im.rect(0, y + 5, w, y + 6, dark)
    im.rect(0, 4, 3, h, dark)                                     # the posts at either end
    im.rect(w - 3, 4, w, h, dark)
    im.rect(w // 2 - 7, 44, w // 2 + 7, 64, (70, 72, 78))         # the lock box, its keyhole
    im.frame(w // 2 - 7, 44, w // 2 + 7, 64, dark, 1)
    im.rect(w // 2 - 1, 50, w // 2 + 1, 57, (20, 20, 22))
    im.rect(w // 2 - 12, 66, w // 2 + 12, 70, rust)               # the chain under it
    return im


def wreck():
    """The deck NOW, forty years in the ravine (a flat, 64 by 64): its planks as THEN's deck lays them (FLAT5_2: along y,
    the way across), five long boards to the 64, gone grey; butt joints, a board rotted through here and there (the
    ravine's rock under it, the ends ragged), open gaps between them with moss in them, rust where the nails were on the
    two joists (rows 14 and 46). It wraps both ways."""
    r = random.Random(2841)
    im = Img(64, 64, (34, 36, 32))                                 # the ravine's floor under the deck
    for _ in range(64 * 8):
        im.set(r.randrange(64), r.randrange(64), shade((60, 62, 56), r.uniform(0.6, 1.2)))
    MOSS = (70, 96, 50)

    def moss(x, y, n):
        for _ in range(n):
            im.set((x + r.randrange(-2, 3)) % 64, (y + r.randrange(-3, 4)) % 64, shade(MOSS, r.uniform(0.7, 1.2)))

    x0 = 0
    for k, w in enumerate((13, 13, 12, 13, 13)):
        base = shade((118, 114, 104), r.uniform(0.74, 1.04))
        gone = set()                                               # rows rotted through
        if k in (1, 4):
            g0, n = r.randrange(64), r.randrange(9, 16)
            gone = {(g0 + i) % 64 for i in range(n)}
        joint = r.randrange(64)
        streak = [r.uniform(0.88, 1.06) for _ in range(w)]         # the grain: a shade a column, opened by the weather
        for y in range(64):
            if y in gone:
                continue
            for i in range(1, w):                                  # (column 0 the gap to the next board)
                c = shade(base, streak[i] * r.uniform(0.94, 1.05))
                if i in (1, w - 1):
                    c = shade(c, 0.78)                             # its edges, worn round
                if r.random() < 0.04:
                    c = shade((86, 76, 60), r.uniform(0.8, 1.1))   # rot
                im.set(x0 + i, y, c)
            if y == joint:
                im.rect(x0 + 1, y, x0 + w, y + 1, shade(base, 0.45))   # a butt joint
        for y in sorted(gone):                                     # the ragged ends where it rotted through
            for e in ((y - 1) % 64, (y + 1) % 64):
                if e not in gone:
                    for i in range(1, w):
                        if r.random() < 0.5:
                            im.set(x0 + i, e, (34, 36, 32))
            if r.random() < 0.3:
                moss(x0 + r.randrange(1, w), y, 6)
        for jy in (14, 46):                                        # rust where the nails were, on the joists
            if jy not in gone:
                for nx in (x0 + 3, x0 + w - 3):
                    im.set(nx, jy, (112, 66, 40))
                    im.set(nx, jy + 1, (84, 52, 34))
        for _ in range(3):                                         # moss in the gap beside it
            moss(x0, r.randrange(64), 8)
        x0 += w
    return im


def trestle(now):
    """The deck's side while it stands, 64 by 168 (its parapet's `side`: laid from the parapet's top, z 40): the boarded
    parapet, the deck's edge beam, the trestle under it; a post on each edge (two halves: one post on every 64 of the
    deck's length), cross-braces between over the dark under the deck. THEN new timber, NOW forty years grey."""
    r = random.Random(2842 + now)
    wood = (124, 120, 110) if now else (152, 106, 62)
    dark = (22, 22, 20) if now else (20, 16, 12)
    im = Img(64, 168, dark)
    for y in range(50, 168):                                       # the rock under the deck, dim between the members
        for x in range(64):
            if r.random() < 0.25:
                im.set(x, y, shade((48, 48, 46), r.uniform(0.7, 1.1)))

    def timber(x1, y1, x2, y2, f=1.0):
        for y in range(y1, y2):
            for x in range(x1, x2):
                c = shade(wood, f * r.uniform(0.9, 1.06))
                if now and r.random() < 0.06:
                    c = shade((70, 74, 66), r.uniform(0.8, 1.1))   # weather streaks
                im.set(x, y, c)

    for k, y in enumerate(range(4, 40, 9)):                        # the parapet's boards
        timber(0, y, 64, y + 8, 0.96 if k % 2 else 1.0)
        im.rect(0, y + 8, 64, y + 9, shade(wood, 0.45))
    timber(0, 0, 64, 4, 1.12)                                      # its cap rail
    im.rect(0, 3, 64, 4, shade(wood, 0.5))
    timber(0, 40, 64, 50, 0.7)                                     # the deck's edge beam, its bolts
    for x in range(8, 64, 16):
        im.disc(x, 45, 1, (110, 70, 44) if now else (70, 70, 74))
    for t in range(-2, 3):                                         # the cross-braces, one each way
        for y in range(54, 160):
            f = (y - 54) / 106
            for x in (int(6 + 52 * f) + t, int(58 - 52 * f) + t):
                im.set(x, y, shade(wood, 0.78 if t < 2 else 0.5))
    timber(0, 102, 64, 108, 0.84)                                  # the waling across
    im.rect(0, 108, 64, 109, shade(wood, 0.45))
    for x0, x1 in ((0, 6), (58, 64)):                              # the posts (half a post each side of the seam)
        timber(x0, 40, x1, 168, 0.92)
    im.rect(5, 50, 6, 168, shade(wood, 0.5))
    im.rect(58, 50, 59, 168, shade(wood, 0.5))
    timber(0, 160, 64, 168, 0.66)                                  # the sill on the ravine's floor
    if now:                                                        # moss at the foot and on the beam
        for _ in range(90):
            im.set(r.randrange(64), r.randrange(146, 168), shade((66, 92, 48), r.uniform(0.7, 1.2)))
        for _ in range(30):
            im.set(r.randrange(64), r.randrange(44, 50), shade((66, 92, 48), r.uniform(0.7, 1.2)))
    # the charges (2026-12-08: the footbridge is condemned and wired, to be blown on the 16th): a bundle of sticks tied
    # to each post (at the seam, half a bundle each side) under the edge beam, the firing cable along the beam's foot
    # and down to each; NOW forty years on, the sticks gone brown and grey, the bands rusted, the cable slack
    stick = (120, 92, 70) if now else (176, 52, 40)
    for x in range(-6, 6):
        for y in range(56, 76):
            c = shade(stick, (0.7 if x % 3 == 2 else 1.0) * r.uniform(0.88, 1.06))
            if now and r.random() < 0.2:
                c = shade((92, 90, 80), r.uniform(0.8, 1.1))
            im.set(x % 64, y, c)
        for y in (59, 71):                                         # the two bands round it
            im.set(x % 64, y, (110, 60, 36) if now else (40, 40, 44))
            im.set(x % 64, y + 1, (90, 52, 34) if now else (30, 30, 34))
    cable = (30, 28, 26) if now else (16, 16, 18)
    for x in range(64):
        sag = int(5 * math.sin(math.pi * x / 64)) if now else 0   # NOW hanging slack between the posts
        im.set(x, 51 + sag, cable)
    for y in range(51, 57):                                        # down to the bundle's cap
        im.set(1, y, cable)
    for y in range(110, 168):                                      # darker towards the foot
        for x in range(64):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], 1 - 0.3 * (y - 110) / 58)
    for y in range(168):                                           # the same from either side
        for x in range(1, 32):
            im.px[y * 64 + 64 - x] = list(im.px[y * 64 + x])
    return im


def stile_open(im, oak):
    """stile_door's boards made a door in two leaves with the lower one open: the upper leaf's ledges, brace, hinges and
    ring in rows 24..88, its foot rail, the doorposts either side of the hole under it."""
    for y in (34, 74):
        im.rect(8, y, 56, y + 7, shade(oak, 1.08))
        im.rect(8, y + 6, 56, y + 7, shade(oak, 0.5))
    for t in range(-2, 3):
        for y in range(41, 74):
            im.set(int(12 + 38 * (74 - y) / 33) + t, y, shade(oak, 0.95 if t < 2 else 0.55))
    iron = (40, 38, 36)
    for y in (35, 75):
        im.rect(8, y + 1, 32, y + 5, iron)
        im.disc(32, y + 3, 2.2, iron)
    im.disc(50, 60, 3.5, iron)
    im.disc(50, 60, 2, shade(oak, 0.9))
    im.rect(49, 54, 52, 57, iron)
    im.rect(8, 84, 56, 88, shade(oak, 0.72))                         # the leaf's foot, and the dark under it
    im.rect(8, 87, 56, 88, shade(oak, 0.35))
    im.rect(8, 88, 56, 152, (14, 13, 12))                            # (the hole)
    for x in (0, 56):                                                # the doorposts, from the lintel to the ground
        for y in range(24, 152):
            for u in range(8):
                k = 0.45 if u in (0, 7) else 1.12 if u == 1 else 0.92 + 0.05 * ((y * 5 + u * 3) % 7 == 0)
                im.set(x + u, y, shade(oak, k))
        im.rect(x, 146, x + 8, 152, (120, 112, 98))                  # their stone feet
    return im


GILT, MIDN, STONE = (204, 168, 84), (28, 36, 76), (206, 190, 160)      # MAP07's (gfx_observatory: GILT, MIDN, TRAV)


def garden_wall(out):
    """MAP07's garden wall as a wall alone (map_return_hill.backdrop): AJ7G3's rows 360..512, its coping and the wall
    under it, 152 high (MAP07 lays the picture from the sky's 512 down to the lawn)."""
    g = unpng(out["textures/AJ7G3.png"])
    assert (g.w, g.h) == (64, 640)
    im = Img(64, 152)
    for y in range(152):
        im.px[y * 64:(y + 1) * 64] = [list(p) for p in g.px[(360 + y) * 64:(361 + y) * 64]]
    return im


def wood_end(out):
    """The last 32 of the wood west of the knoll, where it ends on the ravine's bank (map_return_hill.backdrop): 32 by
    128, AJ7XT's last 32 columns (the piece north of it starts again at AJ7XT's first) thinning out to the left (the
    south, seen from the knoll): two small firs of their own over a foot that ends, then nothing."""
    t = unpng(out["textures/AJ7XT.png"])
    assert (t.w, t.h) == (256, 128)
    im = Img(32, 128, (0, 0, 0, 0))
    for y in range(128):
        for x in range(20, 32):
            im.px[y * 32 + x] = list(t.px[y * 256 + 224 + x])
    r = random.Random(2846)
    for cx, top, c in ((15, 64, (16, 32, 26)), (7, 90, (19, 38, 31))):
        w = 0.0
        for y in range(top, 128):
            w = min(7, w + r.choice((0.0, 0.2, 0.34)))
            jag = int(w) - (y % 7) // 2
            for x in range(cx - jag, cx + jag + 1):
                im.set(x, y, c)
    for x in range(3, 20):                                         # their feet (AJ7XT's), lower to the end
        for y in range(112 + (x * 7 % 5) + (20 - x) // 2, 128):
            im.set(x, y, (12, 24, 20))
    return im


def wood_end_west(out):
    """AJ28HTW: wood_end mirrored, the wood thinning out to the right (map_return_hill.garden: the treetops over the
    garden wall where it turns the corner behind the hill's west horizon end at its west end, seen from the hillside)."""
    e = wood_end(out)
    im = Img(32, 128, (0, 0, 0, 0))
    im.px = [list(e.px[y * 32 + (31 - x)]) for y in range(128) for x in range(32)]
    return im


def wood_corner(out):
    """AJ28HTB: a dark bush on the garden wall by the building's corner (map_hinges7.garden_wall), 64 by 32, AJ7XT's own
    greens, its crest as AJ7XT's hedge and falling away to the right (north): nothing is seen through it."""
    t = unpng(out["textures/AJ7XT.png"])
    im = Img(64, 32, (0, 0, 0, 0))
    r = random.Random(2871)
    for x in range(64):
        top = int((0 if x < 28 else (x - 28) * 0.62) + (0, 2, 1, 3, 0, 2, 4, 1)[x % 8] * 0.8)
        for y in range(top, 32):
            c = t.px[(127 - r.randrange(9)) * 256 + (x * 5 + y * 3) % 256][:3]
            im.set(x, y, shade(c, 1.15 if y < top + 2 else r.uniform(0.85, 1.05)))
    return im


def skylight_now(out):
    """AJ28HSK (flat, and the skylight's low sides): the observatory roof's skylights NOW (map_return_hill.roof), forty years
    after anybody cleaned them and with no light under them: AJ7FS's four by four panes in their frame, the glass
    grey-green under dirt washed down into each pane's corners, two panes gone (the dark under them, a shard left in the
    putty), one cracked, moss along the bars."""
    g = unpng(out["textures/AJ7FS3.png"])
    r = random.Random(2861)
    im = Img(64, 64)
    glass = [[sum(g.px[y * 64 + x][:3]) > 520 for x in range(64)] for y in range(64)]
    gone = {(1, 1): (0, 1), (2, 3): (1, 0)}                            # (pane: the corner its shard is left in)
    for y in range(64):
        for x in range(64):
            pane, u, v = (x // 16, y // 16), x % 16, y % 16
            if not glass[y][x]:
                c = shade(g.px[y * 64 + x][:3], r.uniform(0.42, 0.6))  # the frame, its paint gone grey
                if r.random() < 0.18:
                    c = (52, 66, 34)                                   # moss on it
            elif pane in gone:
                sx, sy = gone[pane]
                du, dv = (15 - u if sx else u), (15 - v if sy else v)
                c = (66, 74, 72) if du + dv < 9 and du * 2 + dv < 14 else shade((14, 15, 16), r.uniform(0.7, 1.2))
            else:
                edge = min(u - 1, v - 1, 15 - u, 15 - v)
                dirt = 1 - 0.09 * max(0, 4 - edge) - 0.05 * (v / 15)   # washed into the edges, more at the foot
                c = shade((78, 86, 82), dirt * r.uniform(0.93, 1.06))
                if edge < 1 and r.random() < 0.4:
                    c = (50, 62, 36)
            im.set(x, y, c)
    for k in range(13):                                                # the cracked pane
        im.set(33 + k, 3 + k * 2 // 3 + (k % 3 == 0), (128, 136, 134))
        if k > 5:
            im.set(39 + (k - 5) // 2, 8 - (k - 5) // 2 + 1, (118, 126, 124))
    return im


COUNTRY_W, COUNTRY_H = 512, 136 + 96                                   # (map_return_hill.COUNTRY over the wood's -96)


def country_by_day():
    """AJ28HCY and AJ28HCZ: the country west of the hill by day, forty years on (map_return_hill.country_by_day): AJ7XH's
    land seen from higher up: a far range in haze, fields and hedges on a nearer slope, a wooded rise in front of it, its
    firs' tips against the fields. 512 wide (it begins again every 512), in two pictures: the lower laid down from the
    hills' foot line, the 64 over it the far range's skyline, see-through above it."""
    w, h = COUNTRY_W, COUNTRY_H + 64
    r = random.Random(2862)
    im = Img(w, h, (0, 0, 0, 0))

    def line(base, waves):                                             # a skyline that meets itself at 512
        return [base + sum(a * math.sin(2 * math.pi * (n * x / w + f)) for a, n, f in waves) for x in range(w)]
    far = line(34, ((11, 1, 0.1), (6, 3, 0.4), (3, 5, 0.75), (1.2, 11, 0.2)))
    mid = line(74, ((8, 2, 0.6), (5, 3, 0.05), (1.5, 9, 0.5)))
    near = line(116, ((9, 1, 0.45), (6, 4, 0.3), (2, 7, 0.9)))
    tips = [0] * w                                                     # the near rise's firs
    x = 0
    while x < w:
        top, half = r.randrange(5, 15), r.randrange(3, 6)
        for d in range(-half, half + 1):
            tips[(x + d) % w] = max(tips[(x + d) % w], top - abs(d) * top // (half + 1))
        x += r.randrange(3, 8)
    fields = [(r.randrange(w), r.randrange(4, 40), r.randrange(26, 70), r.randrange(4, 9), r.uniform(0.86, 1.16))
              for _ in range(34)]
    for x in range(w):
        for y in range(h):
            if y >= near[x] - tips[x]:
                d = y - near[x]
                c = mix((58, 60, 48), (26, 32, 27), max(0, min(1, d / 70)))
                c = shade(c, r.uniform(0.86, 1.1) * (0.92 if (x * 5 + y * 3) % 11 < 4 else 1))
            elif y >= mid[x]:
                d = y - mid[x]
                c = mix((104, 90, 68), (88, 80, 58), min(1, d / 44))
                for fx, fy, fw, fh, k in fields:
                    u, v = (x - fx) % w, d - fy - ((x - fx) % w) * 0.06
                    if u < fw and 0 <= v < fh:
                        c = shade((92, 84, 58) if v >= 1 else (62, 60, 44), k if v >= 1 else 1)   # its hedge along the top
                c = shade(c, r.uniform(0.97, 1.03))
            elif y >= far[x]:
                c = mix((112, 90, 72), (124, 102, 80), min(1, (y - far[x]) / 40))
                c = shade(c, r.uniform(0.985, 1.015))
            else:
                continue
            im.set(x, y, c)
    top, low = Img(w, 64, (0, 0, 0, 0)), Img(w, COUNTRY_H)
    top.px = [list(p) for p in im.px[:w * 64]]
    low.px = [list(p) for p in im.px[w * 64:]]
    return low, top


def wood_by_day(out):
    """AJ28HWD: the wood between the building's wings behind the knoll NOW (map_return_hill.piece): AJ7XN, whose tips stand
    against a painted night sky, with that sky painted as the day's (SKY1's browns, a lighter haze down behind the
    tips; its clouds drawn here). The firs, the trunks and the rock are AJ7XN's own, so it is the same wood at both times."""
    im = unpng(out["textures/AJ7XN.png"])
    r = random.Random(2863)
    nets = [(cx, cy, [[r.random() for _ in range(64 // cx)] for _ in range(512 // cy + 2)], a)
            for cx, cy, a in ((64, 26, 0.4), (32, 12, 0.35), (16, 5, 0.25))]

    def cloud(x, y):                                                   # it meets itself at 64
        v = 0
        for cx, cy, net, a in nets:
            i, j, f, g = x // cx, y // cy, x % cx / cx, y % cy / cy
            f, g, n = f * f * (3 - 2 * f), g * g * (3 - 2 * g), 64 // cx
            v += a * ((net[j][i] * (1 - f) + net[j][(i + 1) % n] * f) * (1 - g)
                      + (net[j + 1][i] * (1 - f) + net[j + 1][(i + 1) % n] * f) * g)
        return v
    for y in range(512):
        for x in range(im.w):
            c = im.px[y * im.w + x][:3]
            if c[2] > c[1]:                                            # the night sky (the wood is green all over)
                haze = min(1, y / 110)
                im.set(x, y, mix(mix((92, 68, 44), (174, 136, 100), cloud(x, y)), (168, 134, 102), 0.8 * haze))
    return im


def portal(out):
    """The low road's portal (see the docstring): 192 by 640, column m at y 2592 - m (the ravine's side of x 800 is laid
    from north to south), row r at z 512 - r. Returns the three pieces: P2 (m 0..48), PL (48..144), P1 (144..192)."""
    im = portal_image(out)
    w, h = im.w, im.h
    pieces = []
    for m1, m2 in ((0, 48), (48, 144), (144, 192)):
        p = Img(m2 - m1, h)
        for y in range(h):
            p.px[y * p.w:(y + 1) * p.w] = [list(q) for q in im.px[y * w + m1:y * w + m2]]
        pieces.append(p)
    return pieces


def portal_image(out):
    """portal()'s drawing whole, 192 by 640."""
    rock = unpng(out["textures/AJ7XR.png"])
    w, h = 192, 640
    im = Img(w, h)
    for y in range(h):
        for m in range(w):                                         # AJ7XR as the map lays it there (Map.align)
            im.px[y * w + m] = list(rock.px[(y % rock.h) * rock.w + (m + 32) % 64])
    r = random.Random(2843)

    def block(x1, y1, x2, y2):
        c = shade(STONE, r.uniform(0.88, 1.02))
        for y in range(y1, y2):
            for x in range(x1, x2):
                im.set(x, y, shade(c, r.uniform(0.96, 1.03)))
        im.rect(x1, y1, x2, y1 + 1, shade(STONE, 1.12))            # its arris, catching the light
        im.rect(x1, y2 - 1, x2, y2, shade(STONE, 0.5))             # the joints
        im.rect(x2 - 1, y1, x2, y2, shade(STONE, 0.6))
        im.rect(x1, y1, x1 + 1, y2, shade(STONE, 0.7))

    z0 = 512                                                       # the row of z 0, the ravine's rim
    for k, y in enumerate(range(z0 + 32, h - 14, 16)):             # the jambs: quoins, long and short by turns
        n = 34 if k % 2 else 22
        block(48 - n, y, 48, y + 16)                               # north of the mouth
        block(144, y, 144 + n, y + 16)                             # south of it
    block(8, h - 14, 48, h)                                        # the plinths
    block(144, h - 14, 184, h)
    for x1, x2 in ((12, 64), (64, 128), (128, 180)):               # the lintel: three stones
        block(x1, z0, x2, z0 + 32)
    im.rect(48, z0 + 31, 144, z0 + 32, shade(STONE, 0.35))         # its soffit's shadow line
    im.rect(4, z0 - 6, 188, z0, shade(STONE, 1.04))                # the cornice over it
    im.rect(4, z0 - 6, 188, z0 - 5, shade(STONE, 1.18))
    im.rect(4, z0 - 1, 188, z0, shade(STONE, 0.45))
    # the plate, 64 by 24: DEPOT, and an arrow pointing on into the low road; midnight blue enamel, gilt letters and rim
    px, py = 64, z0 + 4
    im.rect(px, py, px + 64, py + 24, MIDN)
    im.frame(px, py, px + 64, py + 24, GILT, 1)
    im.frame(px + 1, py + 1, px + 63, py + 23, shade(MIDN, 0.6), 1)
    text(im, "DEPOT", px + 3, py + 3, GILT, 2)
    cx = px + 32
    im.rect(cx - 1, py + 17, cx + 2, py + 22, GILT)                # the arrow: straight on
    for k in range(4):
        im.rect(cx - k, py + 14 + k, cx + k + 1, py + 15 + k, GILT)
    return im


PORTAL_NOW_W = 80               # NOW only m 0..80 shows (y 2592..2512): south of it the path's top step is the slide


def portal_now(out):
    """NOW: what is left of the low road's portal forty years on (map_return_hill.NOW_PORTAL; Vadim's note of 2026-12-18:
    "looks strange why it's just solid wall there even though later we have hole there"). portal()'s drawing, column m
    as there (y 2592 - m), row y at z 32 - y: a lower texture on x 800, laid from the strip's 32 behind the end wall
    down to the ravine's floor (160). THEN's stones where THEN has them, weathered grey, cracked, mossed in their joints
    and at the foot, dirt run down from the cornice; one quoin of the north jamb fallen out (its hollow; it lies in the
    heap before the mouth), the cornice broken off where the slide took it. The mouth packed with the fall, rock and
    earth up to the lintel's soffit with dark gaps under it. The DEPOT plate hangs by its north fixing, rusted, its
    place on the lintel paler with a rust run from the fixing. Returns AJ28HQ2 (m 0..48: the north jamb) and AJ28HQM
    (48..80: the mouth's north end and the lintel over it); m 80..192 lies under the slide."""
    from gfx_bus import mix
    rock = unpng(out["textures/AJ7XR.png"])
    then = portal_image(out)
    W, H, Z = then.w, 160, 480                                     # THEN's row of z 32
    r = random.Random(2880)
    im = Img(W, H)
    stone = set()
    for y in range(H):
        for m in range(W):
            t = then.px[(Z + y) * W + m]
            if t[:3] != rock.px[((Z + y) % rock.h) * rock.w + (m + 32) % 64][:3]:
                stone.add((m, y))
                im.px[y * W + m] = list(t)
            else:                                                  # the rock laid as NOW's lower is (from z 32)
                im.px[y * W + m] = list(rock.px[(y % rock.h) * rock.w + (m + 32) % 64])
    plate = (64, 36, 128, 60)                                      # THEN's plate (m, y): its place on the lintel
    sheet = Img(64, 24)
    for y in range(24):
        for x in range(64):
            sheet.px[y * 64 + x] = list(then.px[(Z + 36 + y) * W + 64 + x])
    mouth = (48, 64, 144, H)                                       # under the lintel's soffit
    # the stones weathered: greyed and darkened, the plate's place less so; dirt run down from the cornice
    for (m, y) in sorted(stone):
        c = im.px[y * W + m][:3]
        if plate[0] <= m < plate[2] and plate[1] <= y < plate[3]:
            c = shade(STONE, r.uniform(0.9, 0.97))                 # under the plate forty years: the stone as it was
            im.px[y * W + m] = list(mix(c, (124, 118, 106), 0.18)) + [255]
        else:
            im.px[y * W + m] = list(shade(mix(c, (112, 108, 100), 0.5), r.uniform(0.92, 1.04))) + [255]
    for _ in range(16):
        m, n = r.randrange(4, PORTAL_NOW_W), r.randint(10, 60)
        for y in range(26, 26 + n):
            if (m, y) in stone:
                c = im.px[y * W + m][:3]
                im.set(m, y, shade(c, 0.78 + 0.2 * (y - 26) / n))
    for _ in range(2):                                             # rust run from the plate's fixings
        m0 = (66, 126)[_]
        for y in range(40, 40 + r.randint(14, 22)):
            for m in (m0, m0 + 1):
                if (m, y) in stone:
                    im.set(m, y, mix(im.px[y * W + m][:3], RUST, 0.55 - 0.02 * (y - 40)))
        im.rect(m0, 37, m0 + 2, 39, (40, 30, 24))                  # the fixing's hole
    # cracks through the stones, the lintel's north stone across
    def crack(m, y, n, dm, dy):
        for _ in range(n):
            if (m, y) in stone:
                im.set(m, y, shade(im.px[y * W + m][:3], 0.5))
            m += dm if r.random() < 0.7 else 0
            y += dy if r.random() < 0.7 else r.choice((-1, 0, 1))
    crack(24, 33, 30, 1, 1)
    for _ in range(4):
        crack(r.randrange(14, 48), r.randrange(66, 150), r.randint(6, 14), r.choice((-1, 1)), 1)
    # the cornice broken off where the slide came down, and chipped
    for m in range(70, W):
        for y in range(26, 32):
            im.px[y * W + m] = list(rock.px[(y % rock.h) * rock.w + (m + 32) % 64])
            stone.discard((m, y))
    for m in range(30, 38):
        for y in range(26, 26 + r.randint(2, 5)):
            im.set(m, y, shade((70, 66, 60), r.uniform(0.8, 1.0)))
    # one quoin of the north jamb fallen out (THEN's third block, m 26..48, y 96..112): its hollow
    for y in range(96, 112):
        for m in range(26, 48):
            d = min(m - 26, 47 - m, y - 96, 111 - y)
            im.set(m, y, shade((30, 27, 24), 0.7 + 0.12 * min(d, 3) + r.uniform(-0.05, 0.05)))
            stone.discard((m, y))
    for m in range(27, 47):                                        # what crumbled into its floor
        for y in range(110 - r.randint(0, 2), 112):
            im.set(m, y, shade(EARTH_NOW, r.uniform(0.7, 1.0)))
    # the mouth packed with the fall: earth and rock to a ragged top under the soffit, dark gaps over it
    x1, y1, x2, y2 = mouth
    top = [y1 + 3 + int(5 * abs(math.sin(m * 0.37)) + r.randint(0, 4)) for m in range(x1, x2)]
    for m in range(x1, x2):
        for y in range(y1, y2):
            if y < top[m - x1]:
                im.set(m, y, shade((14, 12, 12), r.uniform(0.8, 1.3)))
            else:
                im.set(m, y, shade(EARTH_NOW, r.uniform(0.75, 1.05) * (0.7 if y - top[m - x1] < 2 else 1)))
    for _ in range(70):                                            # the stones in it, more toward the foot
        cx, cy = r.randrange(x1 - 2, x2 + 2), y1 + int((y2 - y1) * r.random() ** 0.7)
        rx, ry = r.randint(3, 8), r.randint(2, 6)
        g = shade((84, 82, 80), r.uniform(0.75, 1.2))
        for y in range(cy - ry, cy + ry + 1):
            for m in range(cx - rx, cx + rx + 1):
                if not (x1 <= m < x2 and y1 <= y < y2) or y < top[m - x1] + 1:
                    continue
                if ((m - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    f = 1.15 if y < cy - ry * 0.4 else 0.7 if y > cy + ry * 0.5 else 1.0
                    im.set(m, y, shade(g, f * r.uniform(0.94, 1.04)))
    for m in range(x1, x2):                                        # the soffit's shadow on the fill's top
        im.set(m, top[m - x1], shade((40, 36, 30), r.uniform(0.8, 1.1)))
    # moss: in the joints under each stone's top, along the foot, in patches
    for (m, y) in sorted(stone):
        if not (0 <= m < W and 0 <= y < H):
            continue
        above = (m, y - 1) in stone
        if (not above and r.random() < 0.3) or (y > 140 and r.random() < 0.22):
            im.set(m, y, shade(MOSS_NOW, r.uniform(0.8, 1.15)))
    for _ in range(9):
        cx, cy = r.randrange(0, PORTAL_NOW_W), r.randrange(60, H)
        for _ in range(r.randint(6, 16)):
            m, y = cx + r.randint(-3, 3), cy + r.randint(-2, 2)
            if (m, y) in stone:
                im.set(m, y, shade(MOSS_NOW, r.uniform(0.75, 1.1)))
    for m in range(0, PORTAL_NOW_W):                               # earth come down over the foot
        for y in range(H - r.randint(2, 7), H):
            im.set(m, y, shade(EARTH_NOW, r.uniform(0.7, 1.0)))
    # the plate, hanging by its north fixing (m 66, y 38): turned a quarter down, rusted, its shadow on what is behind
    hang = Img(24, 64, (0, 0, 0, 0))
    for y in range(64):
        for x in range(24):
            hang.px[y * 24 + x] = list(sheet.px[(23 - x) * 64 + y])
    hang = rusted(hang, 2881, 0.12)
    px0, py0 = 66 - 23, 38
    for y in range(64):
        for x in range(24):
            if hang.px[y * 24 + x][3]:
                m, yy = px0 + x + 2, py0 + y + 2
                if 0 <= yy < H:
                    im.set(m, yy, shade(im.px[yy * W + m][:3], 0.45))
    for y in range(64):
        lean = y // 32                                              # (hanging a hair off plumb)
        for x in range(24):
            p = hang.px[y * 24 + x]
            if p[3]:
                im.set(px0 + x + lean, py0 + y, p[:3])
    im.rect(65, 37, 68, 40, (92, 58, 36))                          # the fixing that holds it
    pieces = []
    for m1, m2 in ((0, 48), (48, PORTAL_NOW_W)):
        p = Img(m2 - m1, H)
        for y in range(H):
            p.px[y * p.w:(y + 1) * p.w] = [list(q) for q in im.px[y * W + m1:y * W + m2]]
        pieces.append(p)
    return pieces


EARTH_NOW, MOSS_NOW = (96, 78, 58), (72, 98, 52)


def rubble_flat():
    """AJ28HRB (64 by 64, wrapping): the fall before the mouth NOW, on the ravine's floor: chips of the rock and of the
    portal's dressed stone (weathered) in earth, a weed or two."""
    from gfx_bus import mix
    r = random.Random(2882)
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade(EARTH_NOW, r.uniform(0.7, 1.0)))
    for _ in range(46):
        cx, cy, rx, ry = r.randrange(64), r.randrange(64), r.randint(2, 6), r.randint(2, 5)
        g = shade((84, 82, 80), r.uniform(0.75, 1.2)) if r.random() < 0.8 else mix(STONE, (112, 108, 100), 0.42)
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    f = 1.12 if y < cy - ry * 0.4 else 0.72 if y > cy + ry * 0.5 else 1.0
                    im.set(x % 64, y % 64, shade(g, f * r.uniform(0.94, 1.04)))
    for _ in range(5):
        x, y = r.randrange(64), r.randrange(64)
        for _ in range(r.randint(4, 8)):
            im.set((x + r.randint(-2, 2)) % 64, (y + r.randint(-2, 2)) % 64, shade(MOSS_NOW, r.uniform(0.8, 1.2)))
    return im


# --- the goods cellar (map_return_hill.cellar) ------------------------------------------------------------------------
STEEL = (96, 108, 100)          # the porters' green-grey paint
RUST = (122, 74, 44)


def rusted(im, seed, amount=0.35):
    """NOW: the paint gone to rust in patches (about `amount` of the picture), the paint left dulled; transparent pixels
    stay so, and the dark between the paint."""
    r = random.Random(seed)
    w, h = im.w, im.h
    spots = [(r.uniform(0, w), r.uniform(0, h), r.uniform(3, 9)) for _ in range(int(amount * w * h / 60))]
    for y in range(h):
        for x in range(w):
            p = im.px[y * w + x]
            if not p[3] or sum(p[:3]) < 120:                         # the dark between (the shaft, a rack's back)
                continue
            near = min(((x - sx) ** 2 + (y - sy) ** 2) / (sr * sr) for sx, sy, sr in spots) if spots else 9
            if near < 1 + r.uniform(-0.3, 0.3):
                im.set(x, y, shade(RUST, r.uniform(0.75, 1.1) * (0.8 + 0.2 * near)))
            else:
                im.set(x, y, shade(p[:3], 0.8))
    return im


def cage_bars(now=False):
    """The car's barred side: a frame, rails at top, middle and foot, upright bars every 8; see-through between."""
    w, h = 64, 96
    im = Img(w, h, (0, 0, 0, 0))
    paint, dark, hi = STEEL, shade(STEEL, 0.55), shade(STEEL, 1.3)
    for x in range(3, w, 8):
        im.rect(x, 0, x + 2, h, paint)
        im.rect(x + 1, 0, x + 2, h, dark)
    for y in (0, 46, h - 6):
        im.rect(0, y, w, y + 6, paint)
        im.rect(0, y, w, y + 1, hi)
        im.rect(0, y + 5, w, y + 6, dark)
    for x in (0, w - 3):
        im.rect(x, 0, x + 3, h, dark)
    return rusted(im, 2871, 0.45) if now else im


def cage_plate(now=False):
    """The car's plated side: riveted steel panels in the porters' paint, a stencilled number."""
    w, h = 64, 96
    im = Img(w, h, STEEL)
    im.noise(4, 2872)
    dark, hi = shade(STEEL, 0.55), shade(STEEL, 1.3)
    for x in (0, 31, 63):
        im.rect(x, 0, x + 1, h, dark)
    for y in (0, 47, 95):
        im.rect(0, y, w, y + 1, dark)
    for x in range(4, w, 9):
        for y in (3, 44, 50, 92):
            im.set(x, y, hi)
            im.set(x + 1, y + 1, dark)
    text(im, "7", 44, 60, (230, 226, 200), 2)
    return rusted(im, 2873, 0.5) if now else im


def rock_wall(out, w, h):
    """MAP07's rock (AJ7XR) as a wall `w` by `h` laid from its top (as the line's own texture would be)."""
    rock = unpng(out["textures/AJ7XR.png"])
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(rock.px[(y % rock.h) * rock.w + x % rock.w])
    return im


def landing_gate(out, now=False):
    """The landing's shaft gate over the car's mouth (the mouth line's upper, hung from the landing's ceiling): the steel
    lintel, and under it a trellis before the dark shaft, which is what shows as the car goes down and while it is
    below."""
    w, h = 64, 160
    im = Img(w, h, (14, 14, 16))
    im.rect(0, 0, w, 6, shade(STEEL, 0.6))                          # the lintel
    im.rect(0, 0, w, 1, shade(STEEL, 1.2))
    for k in range(-8, 12):                                          # the trellis
        for y in range(6, h):
            for x0 in (k * 12 + (y - 6) // 2, k * 12 - (y - 6) // 2 + 70):
                if 0 <= x0 < w:
                    im.set(x0, y, STEEL)
    for x in (0, 31, 62):
        im.rect(x, 6, x + 2, h, shade(STEEL, 0.8))
    return rusted(im, 2874, 0.3) if now else im


def call_button(out):
    """THEN: the hoist's call button in the landing's wall (32 by 96 on the rock, the road's 96 from its floor to its
    ceiling): a steel box at hand height (rows 28..64: 68 to 32 over the floor), CALL, the black button."""
    im = rock_wall(out, 32, 96)
    im.rect(4, 28, 28, 64, shade(STEEL, 0.6))
    im.rect(5, 29, 27, 63, STEEL)
    text(im, "CALL", 4, 32, (236, 232, 216), 1)
    im.disc(16, 50, 6, (24, 22, 22))
    im.disc(15, 49, 2, (90, 86, 80))
    return im


def hoist_notice(out):
    """THEN: the enamel notice beside the button (48 by 96 on the rock): GOODS HOIST (on the blue band), RETURNS TO THE
    CELLAR, NO RIDING (red)."""
    im = rock_wall(out, 48, 96)
    blue, white, red = (40, 60, 120), (236, 232, 216), (180, 36, 30)
    im.rect(1, 14, 47, 74, shade(white, 0.7))
    im.rect(2, 15, 46, 73, white)
    im.rect(2, 15, 46, 30, blue)
    rows = (("GOODS", 16, white), ("HOIST", 23, white), ("RETURNS", 33, blue), ("TO THE", 40, blue),
            ("CELLAR", 47, blue), ("NO", 58, red), ("RIDING", 65, red))
    for t_, y, c in rows:
        text(im, t_, 24 - (len(t_) * 6 - 1) // 2, y, c, 1)
    return im


def rack(now=False):
    """A rack's side (64 by 72): steel uprights, three shelves of the porters' goods (parcels, sacks, tins); NOW bent,
    the shelves bare but for rot, rusted."""
    r = random.Random(2875 + now)
    w, h = 64, 72
    im = Img(w, h, (20, 18, 16))
    frame = STEEL if not now else shade(RUST, 0.8)
    for y in (0, 23, 46, 69):
        im.rect(0, y, w, y + 3, frame)
    for x in (0, 31, 61):
        im.rect(x, 0, x + 3, h, frame)
    goods = [(150, 120, 80), (120, 100, 70), (90, 110, 120), (160, 150, 120), (110, 70, 50)]
    for y0 in (3, 26, 49):
        x = 4
        while x < w - 6:
            gw = r.randint(6, 13)
            gh = r.randint(10, 19)
            if not now:
                c = r.choice(goods)
                im.rect(x, y0 + 20 - gh, min(x + gw, w - 3), y0 + 20, c)
                im.rect(x, y0 + 20 - gh, min(x + gw, w - 3), y0 + 21 - gh, shade(c, 1.25))
                im.rect(min(x + gw, w - 3) - 1, y0 + 20 - gh, min(x + gw, w - 3), y0 + 20, shade(c, 0.6))
            elif r.random() < 0.25:
                im.rect(x, y0 + 16, min(x + gw, w - 3), y0 + 20, shade((80, 66, 50), r.uniform(0.6, 1)))
            x += gw + r.randint(1, 3)
    return rusted(im, 2876, 0.25) if now else im


def crate_side(now=False):
    """A crate's side (64 by 64): planks, battens round the edge and across, the stencil PORTERS."""
    r = random.Random(2877 + now)
    wood = (150, 112, 70) if not now else (92, 80, 62)
    im = Img(64, 64, wood)
    for y in range(0, 64, 16):
        im.rect(0, y, 64, y + 1, shade(wood, 0.6))
    for _ in range(300):
        x, y = r.randrange(64), r.randrange(64)
        im.set(x, y, shade(wood, r.uniform(0.8, 1.15)))
    bat = shade(wood, 0.8)
    for a, b, c, d in ((0, 0, 64, 6), (0, 58, 64, 64), (0, 0, 6, 64), (58, 0, 64, 64)):
        im.rect(a, b, c, d, bat)
    for k in range(6, 58):
        im.rect(k, k - 2, k + 1, k + 2, bat)
    text(im, "PORTERS", 11, 28, (40, 34, 28) if not now else (60, 54, 44), 1)
    if now:
        for _ in range(160):
            im.set(r.randrange(64), r.randrange(64), shade((60, 70, 50), r.uniform(0.6, 1.1)))
    return im


def crate_top():
    im = Img(64, 64, (140, 104, 64))
    im.noise(10, 2879)
    for x in range(0, 64, 16):
        im.rect(x, 0, x + 1, 64, (96, 70, 40))
    return im


def tread(now=False):
    """The landing's floor: steel tread plate (raised diamonds in rows, offset), plate seams every 32; NOW dusty,
    rusted in patches, cracked across."""
    r = random.Random(2880 + now)
    base = shade(STEEL, 0.9)
    im = Img(64, 64, base)
    im.noise(5, 2881)
    for row, y in enumerate(range(4, 64, 8)):
        for x in range(4 + (row % 2) * 8, 64, 16):
            for k in range(-3, 4):
                im.set(x + k, y + k // 2, shade(STEEL, 1.25))
                im.set(x + k, y + k // 2 + 1, shade(STEEL, 0.6))
    for v in (0, 32):
        im.rect(v, 0, v + 1, 64, shade(STEEL, 0.5))
        im.rect(0, v, 64, v + 1, shade(STEEL, 0.5))
    if now:
        rusted(im, 2882, 0.4)
        for _ in range(500):                                         # dust
            x, y = r.randrange(64), r.randrange(64)
            im.set(x, y, shade((110, 100, 84), r.uniform(0.8, 1.15)))
        x, y = 0, r.randrange(20, 44)                                # a crack across
        while x < 64:
            im.set(x, y, (24, 22, 20))
            im.set(x, y + 1, (40, 36, 32))
            x += 1
            y = max(1, min(62, y + r.choice((-1, 0, 0, 1))))
    return im


def broken_edge():
    """The raw break on a fallen slab's side: along the top the plate's torn edge, under it grey concrete with its
    stones, cracks, and the rebar's rusted ends bent out of it."""
    r = random.Random(2883)
    im = Img(64, 64, (112, 110, 104))
    for _ in range(900):
        x, y = r.randrange(64), r.randrange(64)
        im.set(x, y, shade((112, 110, 104), r.uniform(0.7, 1.2)))
    for _ in range(60):                                              # the stones in it
        im.disc(r.randrange(64), r.randrange(6, 64), r.choice((1, 1, 2)), shade((128, 120, 108), r.uniform(0.7, 1.1)))
    for x in range(64):                                              # the plate's torn edge
        h = 3 + r.choice((0, 0, 1, 2))
        im.rect(x, 0, x + 1, h, shade(RUST, r.uniform(0.6, 1.0)))
    for x0 in (9, 30, 51):                                           # rebar ends
        y = 12 + r.randrange(10)
        for k in range(10):
            im.set(x0 + k // 3, y + k, shade(RUST, 0.8))
            im.set(x0 + k // 3 + 1, y + k, shade(RUST, 0.5))
    for _ in range(3):                                               # cracks
        x, y = r.randrange(64), 6
        while y < 64:
            im.set(x, y, (40, 38, 36))
            y += 1
            x = max(0, min(63, x + r.choice((-1, 0, 1))))
    return im


def hoist(out):
    out["flats/AJ28HLF.png"] = tread().png()
    out["flats/AJ28HLR.png"] = tread(True).png()
    out["textures/AJ28HBE.png"] = broken_edge().png()
    out["textures/AJ28HCB.png"] = cage_bars().png()
    out["textures/AJ28HCR.png"] = cage_bars(True).png()
    out["textures/AJ28HCP.png"] = cage_plate().png()
    out["textures/AJ28HCQ.png"] = cage_plate(True).png()
    out["textures/AJ28HLG.png"] = landing_gate(out).png()
    out["textures/AJ28HLN.png"] = landing_gate(out, True).png()
    out["textures/AJ28HCL.png"] = call_button(out).png()
    out["textures/AJ28HNS.png"] = hoist_notice(out).png()
    out["textures/AJ28HRK.png"] = rack().png()
    out["textures/AJ28HRN.png"] = rack(True).png()
    out["textures/AJ28HKS.png"] = crate_side().png()
    out["textures/AJ28HKN.png"] = crate_side(True).png()
    out["flats/AJ28HKF.png"] = crate_top().png()


def make(out):
    assert map_night.HOURS == [20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430], \
        "night.zs AjarNight.FACES: the night lab's fourteen hours, then FACES_MORE"
    for k, v in enumerate(FACES_MORE):
        L = chr(65 + len(map_night.HOURS) + k)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    GN.FONT.setdefault("P", "110101110100100")                    # (the night lab's letters had no P)
    L = chr(65 + PLATE)
    out[f"sprites/AJNP{L}0.png"] = GN.plate(*PORTERS, False).png(grab=(30, 24))
    out[f"sprites/AJNQ{L}0.png"] = GN.plate(*PORTERS, True).png(grab=(30, 24))
    out["textures/AJ28HBA.png"] = barrier().png()                       # the bridge's blasting (THEN; NOW the board)
    out["textures/AJ28HBB.png"] = barrier(True).png()
    out["textures/AJ28HBX.png"] = box_side().png()
    out["flats/AJ28HBT.png"] = box_top().png()
    out["textures/AJ28HBN.png"] = box_side(True).png()                 # NOW: the same box, rusted, no handle
    out["flats/AJ28HBU.png"] = box_top(True).png()
    out["textures/AJ28HSG.png"] = steps_gate().png()                  # the court (map_return_hill.court, garden)
    out["textures/AJ28HSR.png"] = steps_gate(True).png()
    out["textures/AJ28HSD.png"] = stile_door(out).png()
    out["textures/AJ28HSB.png"] = stile_door(out, True).png()
    out["textures/AJ28HSO.png"] = stile_door(out, open_=True).png()   # MAP07's (map_hinges7.garden_wall)
    out["textures/AJ28HTB.png"] = wood_corner(out).png()
    out["textures/AJ28HTW.png"] = wood_end_west(out).png()
    out["flats/AJ28HSK.png"] = out["textures/AJ28HSK.png"] = skylight_now(out).png()      # the roof NOW, the country by day
    out["textures/AJ28HWD.png"] = wood_by_day(out).png()               # the wood between the building's wings NOW
    out["textures/AJ28HCY.png"], out["textures/AJ28HCZ.png"] = (im.png() for im in country_by_day())
    out["flats/AJ28HWR.png"] = wire_flat().png()
    out["sprites/AJBPA0.png"] = plunger(False).png(grab=(20, 40))     # map28hill.zs Map28Plunger (scale 0.5)
    out["sprites/AJBPB0.png"] = plunger(True).png(grab=(20, 40))
    out["sprites/AJBWA0.png"] = board().png(grab=(104, 112))          # Map28Board (scale 0.5): its face, its back (NOW)
    out["sprites/AJBWB0.png"] = board(True).png(grab=(104, 112))
    out["textures/AJ28HGA.png"] = gate().png()
    out["textures/AJ28HGW.png"] = garden_wall(out).png()              # map_return_hill.backdrop
    out["textures/AJ28HTE.png"] = wood_end(out).png()
    out["flats/AJ28HWK.png"] = wreck().png()
    out["textures/AJ28HTR.png"] = trestle(False).png()
    out["textures/AJ28HTN.png"] = trestle(True).png()
    for name, im in zip(("AJ28HP2", "AJ28HPL", "AJ28HP1"), portal(out)):
        out[f"textures/{name}.png"] = im.png()
    for name, im in zip(("AJ28HQ2", "AJ28HQM"), portal_now(out)):    # NOW (map_return_hill.NOW_PORTAL)
        out[f"textures/{name}.png"] = im.png()
    out["flats/AJ28HRB.png"] = rubble_flat().png()
    hoist(out)                                                            # the goods cellar
